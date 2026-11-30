"""Create a project's GitHub repository with the GitHub CLI (ADR-0016).

``ankor new --github`` uses the ``gh`` program, logged in as the person running
Ankor, to:

1. find their GitHub username (the repository's owner);
2. create the repository, private unless ``--public`` is given;
3. push ``main``;
4. protect ``main``: changes enter through pull requests, the CI job ``check``
   must pass, and ``main`` cannot be force-pushed or deleted. No approval is
   required, so a person working alone is not blocked.

GitHub only offers branch protection on private repositories to paid accounts;
on a free account the repository is still created and pushed, and the missing
protection is reported as a warning.
"""

import json
from pathlib import Path

from ankor.errors import AnkorError
from ankor.services.process import CommandResult, run_command

# The job of the generated .github/workflows/ci.yml that must pass before merging.
REQUIRED_CHECK = "check"
# Part of GitHub's answer when protection needs a paid plan.
NEEDS_PAID_PLAN = "Upgrade to GitHub Pro"


def gh(*args: str, cwd: Path | None = None, input_text: str | None = None) -> CommandResult:
    """Run ``gh <args>``; a missing ``gh`` becomes an AnkorError with a hint."""
    try:
        return run_command(["gh", *args], cwd=cwd, input_text=input_text)
    except AnkorError as error:
        raise AnkorError(
            "The GitHub CLI (gh) is not installed.",
            hint="Install it from https://cli.github.com and run `gh auth login`.",
        ) from error


def logged_in_user() -> str:
    """The GitHub username ``gh`` is logged in as; fails clearly if it is not."""
    result = gh("api", "user", "--jq", ".login")
    if not result.ok or not result.stdout.strip():
        raise AnkorError(
            "The GitHub CLI is not logged in.",
            hint="Run `gh auth login`, then try again.",
        )
    return result.stdout.strip()


def create_repository(project: Path, repo: str, *, public: bool) -> None:
    """Create ``repo`` (``owner/name``) on GitHub and add it as the ``origin`` remote.

    Nothing is pushed here: ``push_main`` does it, so the push can skip the
    project's pre-push hook (``ankor new`` runs the same check itself).
    """
    visibility = "--public" if public else "--private"
    result = gh(
        "repo", "create", repo, visibility, "--source", ".", "--remote", "origin", cwd=project
    )
    if not result.ok:
        raise AnkorError(
            f"Could not create the GitHub repository {repo}:\n{result.stderr.strip()}",
            hint="If a repository with that name already exists, choose another project name.",
        )


def push_main(project: Path) -> None:
    """Push ``main`` to ``origin`` and make it the upstream branch."""
    # `--no-verify` skips the pre-push hook (a full `ankor check`), because
    # `ankor new` runs that check itself right after.
    result = run_command(
        ["git", "-C", str(project), "push", "--quiet", "--no-verify", "-u", "origin", "main"]
    )
    if not result.ok:
        raise AnkorError(
            f"Could not push to GitHub:\n{result.stderr.strip()}",
            hint="Push later with `git push -u origin main`.",
        )


def protect_main(repo: str) -> bool:
    """Protect ``main``; return False when the account's plan does not allow it.

    The rules are sent as JSON to GitHub's branch protection API
    (``PUT /repos/{owner}/{repo}/branches/main/protection``).
    """
    rules = {
        # The CI job must pass on the latest commit before merging.
        "required_status_checks": {"strict": True, "contexts": [REQUIRED_CHECK]},
        "enforce_admins": False,
        # Pull requests are required, but no approval: one person can work alone.
        "required_pull_request_reviews": {"required_approving_review_count": 0},
        "restrictions": None,
        "allow_force_pushes": False,
        "allow_deletions": False,
    }
    result = gh(
        "api",
        "--method",
        "PUT",
        f"repos/{repo}/branches/main/protection",
        "--input",
        "-",  # read the JSON body from standard input
        input_text=json.dumps(rules),
    )
    if result.ok:
        return True
    if NEEDS_PAID_PLAN in result.stdout + result.stderr:
        return False
    raise AnkorError(
        f"Could not protect main on {repo}:\n{result.stderr.strip() or result.stdout.strip()}"
    )


def issue_text(number: int) -> str:
    """The title and body of issue ``number`` of the current repository (ADR-0054)."""
    result = gh(
        "issue", "view", str(number), "--json", "title,body", "--jq", '.title + "\n\n" + .body'
    )
    if not result.ok:
        raise AnkorError(f"Could not read issue #{number}:\n{result.stderr.strip()}")
    return result.stdout.strip() + f"\n\nCloses #{number}"


def create_pull_request(project: Path, *, branch: str, title: str, body: str, draft: bool) -> str:
    """Open a pull request from ``branch``; return its address."""
    words = ["pr", "create", "--head", branch, "--title", title, "--body", body]
    if draft:
        words.append("--draft")  # the check failed: a person must look first
    result = gh(*words, cwd=project)
    if not result.ok:
        raise AnkorError(
            f"Could not open the pull request:\n{result.stderr.strip()}",
            hint=f"The branch {branch} was pushed; open the pull request on GitHub.",
        )
    return result.stdout.strip()
