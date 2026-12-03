# Roadmap

Planning of the project's technical decisions and the submission checklist.

## Decisions

Decisions are numbered as in the decision plan; the number appears in the "Plan" column of the [ADR index](explanation/adr/README.md). Decisions 1–22 are recorded in ADR-0001 to ADR-0025.

**Git and process**
- [x] 23 Changelog → ADR-0026
- [x] 24 Branch protection and pull request review rules — deferred → ADR-0077
- [x] 24a Pull request merge method → ADR-0076
- [x] 25 Pull request and issue templates → ADR-0027
- [x] 26 Licence and visibility → ADR-0028

**Build and dependencies (Java pack)**
- [x] 27 Structure of the generated Java project → ADR-0029
- [x] 28 Java artifact format → ADR-0030
- [x] 29 Dependency updates → ADR-0031
- [x] 29b Policy when an update breaks the build → ADR-0032

**Testing**
- [x] 30 Java test framework and libraries → ADR-0033
- [x] 30b Who writes the tests → ADR-0034
- [x] 31 Test coverage → ADR-0035
- [x] 31b Setting coverage thresholds at project creation → ADR-0036
- [x] 32 Mutation testing → ADR-0037
- [x] 33 Testing the harness itself → ADR-0038

**Static analysis and quality**
- [x] 34 Java static analysis tools → ADR-0039
- [x] 34b Static analysis profiles → ADR-0040
- [x] 34c Tool conflicts and tested combinations → ADR-0041
- [x] 35 Python quality tools for the harness → ADR-0042
- [x] 36 Pre-commit hooks → ADR-0043
- [x] 37 Behaviour of `ankor check` → ADR-0044

**CI/CD**
- [x] 38a CI platform → ADR-0045
- [x] 38b CI workflows and jobs → ADR-0046
- [x] 39 CI caching → ADR-0047
- [x] 40 Releases of generated projects → ADR-0048
- [x] 41 Releasing and distributing the harness → ADR-0049

**Diagnostics**
- [x] 42 Checks performed by `ankor doctor` → ADR-0050
- [x] 43 Logging, verbose and debug modes → ADR-0051
- [x] 44 Profiling → ADR-0052
- [ ] 44b `ankor profile` — decide after the profiling lab session (30 Nov)

**Agent**
- [x] 45 Supported agents → ADR-0053
- [x] 46 Headless mode and task input → ADR-0054
- [x] 47 Attempt limit and task completion → ADR-0055
- [x] 48 Agent credentials in the container → ADR-0056
- [x] 49 Agent permissions → ADR-0057
- [x] 49b Agent access to environment configuration → ADR-0065
- [x] 50 Claude Code hooks → ADR-0058
- [x] 51 Content of `AGENTS.md` → ADR-0059
- [x] 52 Agent task records → ADR-0060
- [x] 53 Time and cost limits per task → ADR-0068

**Python pack and extensions**
- [x] 54 Minimal content of the Python pack → ADR-0069
- [x] 55 User pack directory → ADR-0070
- [x] 56 `ankor init` for existing projects → ADR-0071
- [x] 57 Additional commands (e.g. `ankor shell`) → ADR-0072
- [x] 58 Location of packs in the installed harness → ADR-0073
- [x] 63 Dogfooding: the harness manages its own repository → ADR-0075

**Documentation and organisation**
- [x] 59a Documentation language → ADR-0066
- [x] 59b Language of CLI messages, values and source code → ADR-0067
- [x] 60a Documentation of generated files → ADR-0061
- [x] 60b ADR template → ADR-0062
- [x] 60c README template → ADR-0063
- [x] 60d General documentation and architecture → ADR-0064
- [x] 60e Publish the documentation as a site (e.g. MkDocs) or keep Markdown only → ADR-0074
- [x] 61 Name of the tool — to be decided together → ADR-0078
- [x] 64 Git hooks for the harness repository → ADR-0079
- [x] 65 Verification of the task agent from the host → ADR-0080
- [x] 66 Security boundary of the task agent → ADR-0081
- [x] 67 Content of the Python pack → ADR-0082
- [x] 68 Documentation site built with Zensical → ADR-0083
- [x] 69 Publishing the harness on PyPI → ADR-0084

## Submission checklist

- [ ] All branches exist locally (`git branch -a`)
- [ ] All tags exist locally (`git tag`)
- [ ] The ZIP includes the `.git` folder and is created from a fresh clone (no backup copies, no stale references)
- [ ] Test in a clean folder: unzip, `git log --all --oneline`, `git tag`, install with uv, `ankor new demo --lang java --no-input`
- [ ] The README explains how to reproduce the setup on a machine with only Git, Docker and uv
