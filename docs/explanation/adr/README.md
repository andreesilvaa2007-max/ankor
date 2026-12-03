# Architecture decision records

Every significant technical decision is recorded in its own file using the **[MADR](https://adr.github.io/madr/)** (Markdown Any Decision Records) format: context and problem statement, decision drivers, considered options, decision outcome, consequences, confirmation, and the pros and cons of each option.

- **Template:** [`template.md`](template.md).
- **Statuses:** `proposed` → `accepted` (after review) → `deprecated` or `superseded by ADR-XXXX`. ADRs are never deleted; a revised decision is recorded in a new ADR that supersedes the old one.
- **New ADR:** copy the template and use the next number.
- The "Plan" column refers to the decision numbering in [`../../roadmap.md`](../../roadmap.md).

| ADR | Plan | Title | Status |
|---|---|---|---|
| [0001](0001-languages-of-generated-projects.md) | 1a | Languages of generated projects | Accepted |
| [0002](0002-type-of-generated-java-application.md) | 1b | Type of generated Java application | Accepted |
| [0003](0003-role-of-the-agent.md) | 2 | Role of the agent | Accepted |
| [0004](0004-implementation-language-of-the-harness.md) | 3 | Implementation language of the harness | Accepted |
| [0005](0005-command-line-library.md) | 4 | Command-line library | Accepted |
| [0006](0006-installation-and-dependency-management.md) | 5 | Installation and dependency management | Accepted |
| [0007](0007-python-version.md) | 6 | Python version | Accepted |
| [0008](0008-code-organisation.md) | 7 | Code organisation | Accepted |
| [0009](0009-pack-configuration-format.md) | 8 | Pack configuration format | Accepted |
| [0010](0010-pack-validation.md) | 9 | Pack validation | Accepted |
| [0011](0011-dependency-version-constraints-for-users.md) | 10 | Dependency version constraints for users | Accepted |
| [0012](0012-role-of-the-llm-in-project-creation.md) | 11a | Role of the LLM in project creation | Accepted |
| [0013](0013-template-engine.md) | 11b | Template engine | Accepted |
| [0014](0014-interaction-model-of-ankor-new.md) | 12 | Interaction model of `ankor new` | Accepted |
| [0015](0015-prompts-and-terminal-output.md) | 13 | Prompts and terminal output | Accepted |
| [0016](0016-steps-of-ankor-new.md) | 14 | Steps of `ankor new` | Accepted |
| [0017](0017-isolated-environment.md) | 15 | Isolated environment | Accepted |
| [0018](0018-base-image.md) | 16 | Base image | Accepted |
| [0019](0019-configurable-java-version.md) | 16b | Configurable Java version | Accepted |
| [0020](0020-docker-compose.md) | 17 | Docker Compose | Accepted |
| [0021](0021-branching-model.md) | 18 | Branching model | Accepted |
| [0022](0022-agents-invoking-ankor-task.md) | 19 | Agents invoking `ankor task` | Accepted |
| [0023](0023-how-agents-discover-and-use-the-harness.md) | 20 | How agents discover and use the harness | Accepted |
| [0024](0024-commit-messages.md) | 21 | Commit messages | Accepted |
| [0025](0025-versioning.md) | 22 | Versioning | Accepted |
| [0026](0026-changelog.md) | 23 | Changelog | Accepted |
| [0027](0027-pull-request-and-issue-templates.md) | 25 | Pull request and issue templates | Accepted |
| [0028](0028-licence-and-visibility.md) | 26 | Licence and visibility | Accepted |
| [0029](0029-structure-of-the-generated-java-project.md) | 27 | Structure of the generated Java project | Accepted |
| [0030](0030-java-artifact-format.md) | 28 | Java artifact format | Accepted |
| [0031](0031-dependency-updates.md) | 29 | Dependency updates | Accepted |
| [0032](0032-policy-when-an-update-breaks-the-build.md) | 29b | Policy when an update breaks the build | Accepted |
| [0033](0033-java-test-framework-and-libraries.md) | 30 | Java test framework and libraries | Accepted |
| [0034](0034-who-writes-the-tests.md) | 30b | Who writes the tests | Accepted |
| [0035](0035-test-coverage.md) | 31 | Test coverage | Accepted |
| [0036](0036-setting-coverage-thresholds-at-project-creation.md) | 31b | Setting coverage thresholds at project creation | Accepted |
| [0037](0037-mutation-testing.md) | 32 | Mutation testing | Accepted |
| [0038](0038-testing-the-harness-itself.md) | 33 | Testing the harness itself | Accepted |
| [0039](0039-java-static-analysis-tools.md) | 34 | Java static analysis tools | Accepted |
| [0040](0040-static-analysis-profiles.md) | 34b | Static analysis profiles | Accepted |
| [0041](0041-tool-conflicts-and-tested-combinations.md) | 34c | Tool conflicts and tested combinations | Accepted |
| [0042](0042-python-quality-tools-for-the-harness.md) | 35 | Python quality tools for the harness | Accepted |
| [0043](0043-pre-commit-hooks.md) | 36 | Pre-commit hooks | Accepted |
| [0044](0044-behaviour-of-ankor-check.md) | 37 | Behaviour of ankor check | Accepted |
| [0045](0045-ci-platform.md) | 38a | CI platform | Accepted |
| [0046](0046-ci-workflows-and-jobs.md) | 38b | CI workflows and jobs | Accepted |
| [0047](0047-ci-caching.md) | 39 | CI caching | Accepted |
| [0048](0048-releases-of-generated-projects.md) | 40 | Releases of generated projects | Accepted |
| [0049](0049-releasing-and-distributing-the-harness.md) | 41 | Releasing and distributing the harness | Superseded in part by 0084 |
| [0050](0050-checks-performed-by-ankor-doctor.md) | 42 | Checks performed by ankor doctor | Accepted |
| [0051](0051-logging-verbose-and-debug-modes.md) | 43 | Logging, verbose and debug modes | Accepted |
| [0052](0052-profiling.md) | 44 | Profiling | Accepted |
| [0053](0053-supported-agents.md) | 45 | Supported agents | Accepted |
| [0054](0054-headless-mode-and-task-input.md) | 46 | Headless mode and task input | Accepted |
| [0055](0055-attempt-limit-and-task-completion.md) | 47 | Attempt limit and task completion | Accepted |
| [0056](0056-agent-credentials-in-the-container.md) | 48 | Agent credentials in the container | Accepted |
| [0057](0057-agent-permissions.md) | 49 | Agent permissions | Superseded in part by 0081 |
| [0058](0058-claude-code-hooks.md) | 50 | Claude Code hooks | Superseded in part by 0080 |
| [0059](0059-content-of-agents-md.md) | 51 | Content of AGENTS.md | Accepted |
| [0060](0060-agent-task-records.md) | 52 | Agent task records | Accepted |
| [0061](0061-documentation-of-generated-files.md) | 60a | Documentation of generated files | Accepted |
| [0062](0062-adr-template.md) | 60b | ADR template | Accepted |
| [0063](0063-readme-template.md) | 60c | README template | Accepted |
| [0064](0064-general-documentation-and-architecture.md) | 60d | General documentation and architecture | Accepted |
| [0065](0065-agent-access-to-environment-configuration.md) | 49b | Agent access to environment configuration | Accepted |
| [0066](0066-documentation-language.md) | 59a | Documentation language | Accepted |
| [0067](0067-language-of-cli-messages-values-and-source-code.md) | 59b | Language of CLI messages, values and source code | Accepted |
| [0068](0068-time-and-cost-limits-per-task.md) | 53 | Time and cost limits per task | Accepted |
| [0069](0069-minimal-content-of-the-python-pack.md) | 54 | Minimal content of the Python pack | Superseded by 0082 |
| [0070](0070-user-pack-directory.md) | 55 | User pack directory | Accepted |
| [0071](0071-adopting-existing-projects-with-ankor-init.md) | 56 | Adopting existing projects with ankor init | Accepted |
| [0072](0072-additional-commands.md) | 57 | Additional commands | Accepted |
| [0073](0073-location-of-packs-in-the-installed-harness.md) | 58 | Location of packs in the installed harness | Accepted |
| [0074](0074-documentation-site.md) | 60e | Documentation site | Superseded by 0083 |
| [0075](0075-dogfooding-the-harness-manages-its-own-repository.md) | 63 | Dogfooding: the harness manages its own repository | Accepted |
| [0076](0076-pull-request-merge-method.md) | 24a | Pull request merge method | Accepted |
| [0077](0077-branch-protection-of-main.md) | 24 | Branch protection of main | Accepted |
| [0078](0078-product-name.md) | 61 | Product name | Accepted |
| [0079](0079-git-hooks-for-the-harness-repository.md) | 64 | Git hooks for the harness repository | Accepted |
| [0080](0080-verification-of-the-task-agent-from-the-host.md) | 65 | Verification of the task agent from the host | Accepted |
| [0081](0081-security-boundary-of-the-task-agent.md) | 66 | Security boundary of the task agent | Accepted |
| [0082](0082-content-of-the-python-pack.md) | 67 | Content of the Python pack | Accepted |
| [0083](0083-documentation-site-built-with-zensical.md) | 68 | Documentation site built with Zensical | Accepted |
| [0084](0084-publishing-the-harness-on-pypi.md) | 69 | Publishing the harness on PyPI | Accepted |
