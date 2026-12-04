"""``ankor doctor``: diagnose what Ankor needs and suggest how to fix it (ADR-0050).

Checks are grouped:

* **system**: Docker installed and running, Docker Compose, Git, uv, and the
  GitHub CLI (only required when the project uses GitHub);
* **project** (when run inside one): ``.ankor.yaml`` valid, pack found, the
  project created by a compatible Ankor version, the image built;
* **git**: repository, hooks installed, remote, uncommitted changes;
* **agent**, only with ``--agent``: logged in inside the container (a missing
  login is only a warning: ``ankor task`` and ``--describe`` are then
  unavailable). Without the flag ``ankor doctor`` never starts a container;
* **resources**: free disk space and memory.

Each check reports ``ok``, ``warning`` or ``failed`` with a short explanation and,
when something is wrong, the command that fixes it. The exit code is 1 when a
check failed (warnings do not count), so scripts and agents can rely on it.
"""

import os
import shutil
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

from ankor import __version__
from ankor.commands.common import Project, open_project
from ankor.errors import AnkorError
from ankor.options import GlobalOptions
from ankor.services import docker
from ankor.services.agents import load_adapter
from ankor.services.git import has_changes, safe_git
from ankor.services.output import Output
from ankor.services.process import run_command

MIN_DISK_GB = 5  # images, Maven dependencies and builds
MIN_MEMORY_GB = 4  # the container is limited to 4 GB (compose.yaml)
GB = 1024**3
# "1" when SELinux is enforcing; missing when the system has no SELinux.
SELINUX_ENFORCE = Path("/sys/fs/selinux/enforce")


@dataclass(frozen=True)
class Finding:
    """The result of one check."""

    name: str
    status: str  # "ok", "warning" or "failed"
    details: str


def program_version(words: list[str]) -> str | None:
    """The first line a program prints, or None when it is missing or fails."""
    try:
        result = run_command(words)
    except AnkorError:  # not installed
        return None
    return result.stdout.strip().splitlines()[0] if result.ok and result.stdout.strip() else None


def system_checks(needs_github: bool) -> list[Finding]:
    """Programs Ankor runs on the host."""
    findings = []
    client = program_version(["docker", "--version"])
    if client is None:
        findings.append(
            Finding("docker", "failed", "not installed: https://docs.docker.com/engine/install/")
        )
    else:
        version = run_command(["docker", "version", "--format", "{{.Server.Version}}"])
        server = version.stdout.strip() if version.ok else None
        if server:
            findings.append(Finding("docker", "ok", f"running ({server})"))
        elif docker.mentions(version.stderr, docker.NO_PERMISSION):
            # Docker runs, but this user may not talk to it: restarting would not help.
            findings.append(
                Finding(
                    "docker",
                    "failed",
                    "no permission: sudo usermod -aG docker $USER, then log out and back in",
                )
            )
        else:
            findings.append(
                Finding(
                    "docker", "failed", "installed but not running: sudo systemctl start docker"
                )
            )
        if server:
            findings += docker_mode_checks()
        compose = program_version(["docker", "compose", "version", "--short"])
        findings.append(
            Finding("docker compose", "ok", compose)
            if compose
            else Finding(
                "docker compose",
                "failed",
                "missing: install the Compose plugin (Ubuntu: sudo apt install docker-compose-v2; "
                "Debian: Docker's own packages, https://docs.docker.com/engine/install/)",
            )
        )
    git = program_version(["git", "--version"])
    findings.append(Finding("git", "ok", git) if git else Finding("git", "failed", "not installed"))
    uv = program_version(["uv", "--version"])
    findings.append(
        Finding("uv", "ok", uv)
        if uv
        else Finding(
            "uv",
            "warning",
            "not found: needed to install and update Ankor (https://docs.astral.sh/uv/)",
        )
    )
    gh = program_version(["gh", "--version"])
    if gh:
        findings.append(Finding("gh", "ok", gh))
    else:
        level = "failed" if needs_github else "warning"
        findings.append(
            Finding(
                "gh",
                level,
                "not installed: needed for --github and pull requests (https://cli.github.com)",
            )
        )
    return findings


def docker_mode_checks() -> list[Finding]:
    """Docker setups where the project folder is visible but may not be writable.

    Rootless Docker maps the container's ``dev`` user to another id on the host,
    and SELinux (Fedora, RHEL) blocks containers from the project folder unless
    it is relabelled. Both are untested setups, reported as warnings.
    """
    findings = []
    options = program_version(["docker", "info", "--format", "{{json .SecurityOptions}}"])
    if options and "rootless" in options:
        findings.append(
            Finding(
                "docker mode",
                "warning",
                "rootless Docker: files written in the container may not belong to you "
                "(not tested with Ankor; see docs/explanation/limitations.md)",
            )
        )
    try:
        selinux = SELINUX_ENFORCE.read_text(encoding="utf-8").strip() == "1"
    except OSError:  # no SELinux on this system
        selinux = False
    if selinux:
        findings.append(
            Finding(
                "selinux",
                "warning",
                "SELinux is enforcing: the container may be denied the project folder "
                "(not tested with Ankor; see docs/explanation/limitations.md)",
            )
        )
    return findings


def project_checks(project: Project) -> list[Finding]:
    """The project's configuration, pack, version and image."""
    config = project.config
    findings = [
        Finding(".ankor.yaml", "ok", f"valid ({config.project.name}, pack {config.pack})"),
    ]
    created, running = config.ankor_version, __version__
    same_minor = created.split(".")[:2] == running.split(".")[:2]
    findings.append(
        Finding("ankor version", "ok", f"project {created}, installed {running}")
        if same_minor
        else Finding(
            "ankor version",
            "warning",
            f"project created by {created}, installed {running}: generated files may differ",
        )
    )
    image = f"ankor-{config.project.name.lower()}"
    built = run_command(["docker", "image", "inspect", image, "--format", "{{.Id}}"]).ok
    findings.append(
        Finding("image", "ok", image)
        if built
        else Finding(
            "image", "warning", f"{image} not built yet: docker compose build (or any ankor check)"
        )
    )
    return findings


def git_checks(path: Path) -> list[Finding]:
    """Repository, hooks, remote and pending changes."""
    if not (path / ".git").is_dir():
        return [Finding("git repository", "failed", "missing: git init, then commit the project")]
    findings = [Finding("git repository", "ok", str(path))]
    hook = path / ".git" / "hooks" / "pre-commit"
    installed = hook.is_file() and "pre-commit" in hook.read_text(encoding="utf-8", errors="ignore")
    findings.append(
        Finding("git hooks", "ok", "pre-commit, commit-msg, pre-push")
        if installed
        else Finding("git hooks", "warning", "not installed: pre-commit install")
    )
    remote = safe_git(path, "remote", "get-url", "origin", check=False)
    findings.append(
        Finding("remote", "ok", without_credentials(remote.stdout.strip()))
        if remote.ok
        else Finding("remote", "warning", "no origin remote: pull requests are not possible")
    )
    findings.append(
        Finding("changes", "warning", "uncommitted changes: ankor task needs a clean tree")
        if has_changes(path)
        else Finding("changes", "ok", "working tree clean")
    )
    return findings


def without_credentials(url: str) -> str:
    """A remote address without a user name or token, safe to show and to log.

    ``https://user:token@github.com/a/b`` becomes ``https://github.com/a/b``.
    Addresses that are not URLs (``git@github.com:a/b``) carry no secret.
    """
    parts = urlsplit(url)
    if parts.scheme and parts.hostname:
        host = parts.hostname + (f":{parts.port}" if parts.port else "")
        return urlunsplit((parts.scheme, host, parts.path, parts.query, parts.fragment))
    return url


def agent_checks(project: Project, image_built: bool) -> list[Finding]:
    """Whether the project's agent is logged in inside the container."""
    try:
        adapter = load_adapter(project.config.agent.name)
    except AnkorError as error:
        return [Finding("agent", "failed", error.message)]
    if not image_built:
        return [Finding("agent", "warning", "cannot check without the image")]
    status = docker.compose_run(project.path, adapter.status)
    if status.ok:
        return [Finding("agent", "ok", f"{adapter.name}: logged in")]
    return [
        Finding(
            "agent",
            "warning",
            f"{adapter.name} not logged in: ankor agent login (ankor task and --describe need it)",
        )
    ]


def resource_checks(path: Path) -> list[Finding]:
    """Free disk space where the project is, and total memory."""
    free = shutil.disk_usage(path).free / GB
    findings = [
        Finding("disk", "ok", f"{free:.0f} GB free")
        if free >= MIN_DISK_GB
        else Finding(
            "disk",
            "warning",
            f"only {free:.1f} GB free; images and builds need about {MIN_DISK_GB} GB",
        )
    ]
    try:
        memory = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / GB
    except (ValueError, OSError, AttributeError):  # not available on this system
        return findings
    findings.append(
        Finding("memory", "ok", f"{memory:.0f} GB")
        if memory >= MIN_MEMORY_GB
        else Finding(
            "memory", "warning", f"{memory:.1f} GB; the container may use up to {MIN_MEMORY_GB} GB"
        )
    )
    return findings


def run(
    options: GlobalOptions,
    start: Path = Path(),
    output: Output | None = None,
    check_agent: bool = False,
) -> int:
    """Run every check and report it; return 1 when a check failed.

    ``ankor doctor`` only reads: it never starts the project's container, whose
    ``compose.yaml`` may come from someone else's repository. ``--agent``
    (``check_agent``) asks for the agent's login, which needs the container.
    """
    output = output or Output(options)
    try:
        project: Project | None = open_project(start)
    except AnkorError:
        project = None  # outside a project: only the system and resources

    groups: list[tuple[str, Callable[[], list[Finding]]]] = [
        ("system", lambda: system_checks(bool(project and project.config.github.enabled))),
    ]
    if project is not None:
        groups += [
            ("project", lambda: project_checks(project)),
            ("git", lambda: git_checks(project.path)),
        ]
    groups.append(("resources", lambda: resource_checks(project.path if project else start)))

    findings: list[Finding] = []
    for group, check in groups:
        output.info(f"{group}:")
        for finding in check():
            findings.append(finding)
            output.step(finding.name, finding.status, details=finding.details)
    if project is not None:
        built = any(f.name == "image" and f.status == "ok" for f in findings)
        output.info("agent:")
        agent_findings = (
            agent_checks(project, built)
            if check_agent
            else [Finding("agent", "skipped", "run `ankor doctor --agent` or `ankor agent status`")]
        )
        for finding in agent_findings:
            findings.append(finding)
            output.step(finding.name, finding.status, details=finding.details)

    failed = [f.name for f in findings if f.status == "failed"]
    output.finish(ok=not failed, result={"failed": failed})
    return 1 if failed else 0
