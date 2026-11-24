# Architecture decision records

Every significant technical decision is recorded in its own file using the **[MADR](https://adr.github.io/madr/)** (Markdown Any Decision Records) format: context and problem statement, decision drivers, considered options, decision outcome, consequences, confirmation, and the pros and cons of each option.

- **Template:** [`template.md`](template.md).
- **Statuses:** `proposed` → `accepted` (after review) → `deprecated` or `superseded by ADR-XXXX`. ADRs are never deleted; a revised decision is recorded in a new ADR that supersedes the old one.
- **New ADR:** copy the template and use the next number.
- The "Plan" column refers to the decision numbering in [`../../roadmap.md`](../../roadmap.md).

| ADR | Plan | Title | Status |
|---|---|---|---|
| [0001](0001-languages-of-generated-projects.md) | 1a | Languages of generated projects | Proposed |
| [0002](0002-type-of-generated-java-application.md) | 1b | Type of generated Java application | Proposed |
| [0003](0003-role-of-the-agent.md) | 2 | Role of the agent | Proposed |
| [0004](0004-implementation-language-of-the-harness.md) | 3 | Implementation language of the harness | Proposed |
| [0005](0005-command-line-library.md) | 4 | Command-line library | Proposed |
| [0006](0006-installation-and-dependency-management.md) | 5 | Installation and dependency management | Proposed |
| [0007](0007-python-version.md) | 6 | Python version | Proposed |
| [0008](0008-code-organisation.md) | 7 | Code organisation | Proposed |
| [0009](0009-pack-configuration-format.md) | 8 | Pack configuration format | Proposed |
| [0010](0010-pack-validation.md) | 9 | Pack validation | Proposed |
| [0011](0011-dependency-version-constraints-for-users.md) | 10 | Dependency version constraints for users | Proposed |
| [0012](0012-role-of-the-llm-in-project-creation.md) | 11a | Role of the LLM in project creation | Proposed |
| [0013](0013-template-engine.md) | 11b | Template engine | Proposed |
| [0014](0014-interaction-model-of-harness-new.md) | 12 | Interaction model of `harness new` | Proposed |
| [0015](0015-prompts-and-terminal-output.md) | 13 | Prompts and terminal output | Proposed |
| [0016](0016-steps-of-harness-new.md) | 14 | Steps of `harness new` | Proposed |
| [0017](0017-isolated-environment.md) | 15 | Isolated environment | Proposed |
| [0018](0018-base-image.md) | 16 | Base image | Proposed |
| [0019](0019-configurable-java-version.md) | 16b | Configurable Java version | Proposed |
| [0020](0020-docker-compose.md) | 17 | Docker Compose | Proposed |
| [0021](0021-branching-model.md) | 18 | Branching model | Proposed |
| [0022](0022-agents-invoking-harness-task.md) | 19 | Agents invoking `harness task` | Proposed |
| [0023](0023-how-agents-discover-and-use-the-harness.md) | 20 | How agents discover and use the harness | Proposed |
| [0024](0024-commit-messages.md) | 21 | Commit messages | Proposed |
| [0025](0025-versioning.md) | 22 | Versioning | Proposed |
| [0026](0026-changelog.md) | 23 | Changelog | Proposed |
| [0027](0027-pull-request-and-issue-templates.md) | 25 | Pull request and issue templates | Proposed |
| [0028](0028-licence-and-visibility.md) | 26 | Licence and visibility | Proposed |
| [0029](0029-structure-of-the-generated-java-project.md) | 27 | Structure of the generated Java project | Proposed |
| [0030](0030-java-artifact-format.md) | 28 | Java artifact format | Proposed |
| [0031](0031-dependency-updates.md) | 29 | Dependency updates | Proposed |
| [0032](0032-policy-when-an-update-breaks-the-build.md) | 29b | Policy when an update breaks the build | Proposed |
| [0033](0033-java-test-framework-and-libraries.md) | 30 | Java test framework and libraries | Proposed |
| [0034](0034-who-writes-the-tests.md) | 30b | Who writes the tests | Proposed |
| [0035](0035-test-coverage.md) | 31 | Test coverage | Proposed |
| [0036](0036-setting-coverage-thresholds-at-project-creation.md) | 31b | Setting coverage thresholds at project creation | Proposed |
| [0037](0037-mutation-testing.md) | 32 | Mutation testing | Proposed |
| [0038](0038-testing-the-harness-itself.md) | 33 | Testing the harness itself | Proposed |
| [0039](0039-java-static-analysis-tools.md) | 34 | Java static analysis tools | Proposed |
| [0040](0040-static-analysis-profiles.md) | 34b | Static analysis profiles | Proposed |
| [0041](0041-tool-conflicts-and-tested-combinations.md) | 34c | Tool conflicts and tested combinations | Proposed |
| [0042](0042-python-quality-tools-for-the-harness.md) | 35 | Python quality tools for the harness | Proposed |
| [0043](0043-pre-commit-hooks.md) | 36 | Pre-commit hooks | Proposed |
| [0044](0044-behaviour-of-harness-check.md) | 37 | Behaviour of harness check | Proposed |
| [0045](0045-ci-platform.md) | 38a | CI platform | Proposed |
| [0046](0046-ci-workflows-and-jobs.md) | 38b | CI workflows and jobs | Proposed |
| [0047](0047-ci-caching.md) | 39 | CI caching | Proposed |
| [0048](0048-releases-of-generated-projects.md) | 40 | Releases of generated projects | Proposed |
| [0049](0049-releasing-and-distributing-the-harness.md) | 41 | Releasing and distributing the harness | Proposed |
| [0050](0050-checks-performed-by-harness-doctor.md) | 42 | Checks performed by harness doctor | Proposed |
| [0051](0051-logging-verbose-and-debug-modes.md) | 43 | Logging, verbose and debug modes | Proposed |
| [0052](0052-profiling.md) | 44 | Profiling | Proposed |
| [0053](0053-supported-agents.md) | 45 | Supported agents | Proposed |
| [0054](0054-headless-mode-and-task-input.md) | 46 | Headless mode and task input | Proposed |
| [0055](0055-attempt-limit-and-task-completion.md) | 47 | Attempt limit and task completion | Proposed |
| [0056](0056-agent-credentials-in-the-container.md) | 48 | Agent credentials in the container | Proposed |
| [0057](0057-agent-permissions.md) | 49 | Agent permissions | Proposed |
| [0058](0058-claude-code-hooks.md) | 50 | Claude Code hooks | Proposed |
| [0059](0059-content-of-agents-md.md) | 51 | Content of AGENTS.md | Proposed |
| [0060](0060-agent-task-records.md) | 52 | Agent task records | Proposed |
| [0061](0061-documentation-of-generated-files.md) | 60a | Documentation of generated files | Proposed |
| [0062](0062-adr-template.md) | 60b | ADR template | Proposed |
| [0063](0063-readme-template.md) | 60c | README template | Proposed |
| [0064](0064-general-documentation-and-architecture.md) | 60d | General documentation and architecture | Proposed |
| [0065](0065-agent-access-to-environment-configuration.md) | 49b | Agent access to environment configuration | Proposed |
| [0066](0066-documentation-language.md) | 59a | Documentation language | Proposed |
| [0067](0067-language-of-cli-messages-values-and-source-code.md) | 59b | Language of CLI messages, values and source code | Proposed |
| [0068](0068-time-and-cost-limits-per-task.md) | 53 | Time and cost limits per task | Proposed |
| [0069](0069-minimal-content-of-the-python-pack.md) | 54 | Minimal content of the Python pack | Proposed |
| [0070](0070-user-pack-directory.md) | 55 | User pack directory | Proposed |
| [0071](0071-adopting-existing-projects-with-harness-init.md) | 56 | Adopting existing projects with harness init | Proposed |
| [0072](0072-additional-commands.md) | 57 | Additional commands | Proposed |
| [0073](0073-location-of-packs-in-the-installed-harness.md) | 58 | Location of packs in the installed harness | Proposed |
| [0074](0074-documentation-site.md) | 60e | Documentation site | Proposed |
| [0075](0075-dogfooding-the-harness-manages-its-own-repository.md) | 63 | Dogfooding: the harness manages its own repository | Proposed |
| [0076](0076-pull-request-merge-method.md) | 24a | Pull request merge method | Proposed |
