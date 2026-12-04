# Changelog

All notable changes to this project will be documented in this file.


## 0.3.0 - 2026-12-03

[8f3a08d...9d67601](https://github.com/andreesilvaa2007-max/ankor/compare/8f3a08dc0e1911848cd116790a8bb45cb76c0ad6...9d67601dc9b6a64b33bd98a401ccdf5851491366)

### Bug Fixes

- Explain a missing Compose plugin with the command that installs it ([0138295](https://github.com/andreesilvaa2007-max/ankor/commit/0138295413a1d035fa995992bde670502be58b19))
- Refuse to mount an empty folder when Docker cannot see the project ([d920bf7](https://github.com/andreesilvaa2007-max/ankor/commit/d920bf7200d9d10cea040c3e0d07bff8fbac5ebe))
- Explain a folder Docker cannot see, a user outside the docker group and Debian's missing Compose ([f95208f](https://github.com/andreesilvaa2007-max/ankor/commit/f95208f61892676e01006345bcae122f40cdf04d))
- Refuse to run as root ([a63165b](https://github.com/andreesilvaa2007-max/ankor/commit/a63165bea6d92a3e9898802c059c3da52e3b0075))

### Features

- Warn about rootless Docker and SELinux ([8b122e5](https://github.com/andreesilvaa2007-max/ankor/commit/8b122e5ce5b48b65c327df84fe5537a16a9c9d00))


## 0.2.1 - 2026-12-03

[4110f38...8f3a08d](https://github.com/andreesilvaa2007-max/ankor/compare/4110f385f5ba50771e6a792e5b4aefba82dd9bea...8f3a08dc0e1911848cd116790a8bb45cb76c0ad6)

### Bug Fixes

- Install Ankor in generated CI without the ANKOR_TOKEN secret ([3a61f45](https://github.com/andreesilvaa2007-max/ankor/commit/3a61f45ddc9bca859469aad525f8cb550fc1a811))


## 0.2.0 - 2026-11-30

[731b594...4110f38](https://github.com/andreesilvaa2007-max/ankor/compare/731b594b4cf2fe2f8246e090bff18427f89d6c68...4110f385f5ba50771e6a792e5b4aefba82dd9bea)

### Bug Fixes

- Protect Compose overrides, .env, .git and the Maven Wrapper; agent Git is read-only ([9cdf1d4](https://github.com/andreesilvaa2007-max/ankor/commit/9cdf1d4c5f9603d97f7501f35270e7bbfc39e91f))
- Always read compose.yaml only, never override files ([c948ae5](https://github.com/andreesilvaa2007-max/ankor/commit/c948ae5bf5d5d9788f3392833285cb6fc49aa17f))
- Tell task agents that Ankor makes the commits ([6d479e6](https://github.com/andreesilvaa2007-max/ankor/commit/6d479e63c1d51e47815cb28c1def9d76b545078e))
- Restore from saved contents, never through links, and stop when restoring fails ([cd4c856](https://github.com/andreesilvaa2007-max/ankor/commit/cd4c85629fc552e31219da576be54cbe40d8671c))
- Take paths literally in Git commands run during a task ([0bea744](https://github.com/andreesilvaa2007-max/ankor/commit/0bea744396fe2021b2f93216b0401b7cfd51f6e9))
- Never read pipes, devices or huge files on protected paths ([df8e586](https://github.com/andreesilvaa2007-max/ankor/commit/df8e58676f5f4e3531e33f9e57c545dc2163527a))
- Mount .ankor read-only for the agent and log attempts after restoring files ([5dda31e](https://github.com/andreesilvaa2007-max/ankor/commit/5dda31eb48a6e8d24bf94f1ddea95799adfb8a60))
- Describe large, linked and special files exactly and stop on unrestorable changes ([401f66e](https://github.com/andreesilvaa2007-max/ankor/commit/401f66e3d51083d692b614437c6cf5a3add32d9f))
- Stop the task on oversized protected files instead of reading them ([45e69a0](https://github.com/andreesilvaa2007-max/ankor/commit/45e69a0fe19719d1aaf74e08b4579924a03c5c71))
- Restore every file before reporting what could not be put back ([3cfb9ac](https://github.com/andreesilvaa2007-max/ankor/commit/3cfb9ac5dd2e3f51b18723ed3251679015dccb90))
- Accept only plain agent names, never paths ([254c0db](https://github.com/andreesilvaa2007-max/ankor/commit/254c0db4e599ea1f3715af76322688dec58d7067))
- Never start the container unless --agent, and hide remote credentials ([0f5f16d](https://github.com/andreesilvaa2007-max/ankor/commit/0f5f16db4428c5b4028b0360570e3aae2e82e766))
- Name the starting point through AGENTS.md in the --describe request ([6167570](https://github.com/andreesilvaa2007-max/ankor/commit/616757058e79f4afc09991525dc0d1a2bd3463b7))
- Point the task agent to the in-container checks instead of ankor check ([121eb6f](https://github.com/andreesilvaa2007-max/ankor/commit/121eb6f4bf084ba7b1e14eb948effbfdaa5b445b))
- Remove reserved trailers anywhere in the agent's commit message ([1597af8](https://github.com/andreesilvaa2007-max/ankor/commit/1597af871592a8b739341c91c76f0c513af904c2))

### Features

- Describe agents with adapters and add the Claude Code adapter ([84a738d](https://github.com/andreesilvaa2007-max/ankor/commit/84a738d91e9ba910762e4c15827c3e8cb6af374d))
- Let a pack name the formatter the task agent runs after edits ([d367f2d](https://github.com/andreesilvaa2007-max/ankor/commit/d367f2dfa462eba8909e9a00b45e4b5fbc85957a))
- Write the task agent's permissions and formatter hook ([771612c](https://github.com/andreesilvaa2007-max/ankor/commit/771612c772647e08ef114e97198aa32eb908d1a7))
- Add ankor agent login and ankor agent status ([73cda23](https://github.com/andreesilvaa2007-max/ankor/commit/73cda23c3a660de867c50af8bd953f181fc10b23))
- List the in-container check commands in AGENTS.md ([24cdc57](https://github.com/andreesilvaa2007-max/ankor/commit/24cdc573305a8802e427c145e082cf27df95d221))
- Stop commands that run longer than a timeout ([1cd82c1](https://github.com/andreesilvaa2007-max/ankor/commit/1cd82c1f0848a71a8d8e5aec3ca640266a34dbed))
- Pass container variables, mounts, a name and a timeout to runs ([3275a3c](https://github.com/andreesilvaa2007-max/ankor/commit/3275a3cd29a2f760ce650914165a47d369f610e3))
- Run Git without hooks and commit task changes with trailers ([d7f5e22](https://github.com/andreesilvaa2007-max/ankor/commit/d7f5e2242debc4ac2ce8fd9703da1d431a4ba0ed))
- Read an issue and open a pull request ([901965a](https://github.com/andreesilvaa2007-max/ankor/commit/901965a26b7b0e5ed44913380c515d6c68125279))
- Restore protected files the task agent changed ([729b6e6](https://github.com/andreesilvaa2007-max/ankor/commit/729b6e61c52533caf03bf082d6fa4893f704c4d6))
- Run the agent in attempts, verify with ankor check and keep or propose the result ([f33f451](https://github.com/andreesilvaa2007-max/ankor/commit/f33f4519de0eea1ec9c6272c9ef4f79a00260481))
- Add --describe, letting the agent write the described program ([df6ad4a](https://github.com/andreesilvaa2007-max/ankor/commit/df6ad4acf60e687124c990a9fbec16e5d0d4bde1))
- Diagnose the system, project, Git, agent and resources with fixes ([c9ae574](https://github.com/andreesilvaa2007-max/ankor/commit/c9ae5741ce16764e854e85d7004d0f4852954b1f))
- Run a pack's prepare commands before the first commit ([cf62fb0](https://github.com/andreesilvaa2007-max/ankor/commit/cf62fb0d821668755df98cc39eaf19c59ea5b553))
- Recognise the file and line of ruff, mypy, bandit and pytest errors ([b5babc6](https://github.com/andreesilvaa2007-max/ankor/commit/b5babc6cede57e25ff5c3701786f1d7ac2c69f4d))
- Add the pack's steps, profiles, development tools and starting test ([c0588cc](https://github.com/andreesilvaa2007-max/ankor/commit/c0588cc407a54ebf50638927adcbb7159d1b099b))
- Add the container environment with uv and volumes for the virtual environment ([cb47d18](https://github.com/andreesilvaa2007-max/ankor/commit/cb47d184b02adc0e05c067e71b4f5cd778f55d76))
- Add CI, release, Dependabot and Git hooks for Python projects ([119ae07](https://github.com/andreesilvaa2007-max/ankor/commit/119ae072f577952ca318fbebc6105abe928dbd5e))
- Add the agent, decision record, README and .gitignore files ([611c7f5](https://github.com/andreesilvaa2007-max/ankor/commit/611c7f5a7a7225289b31054ec5f1746e8f151ce4))
- Commit each attempt with the message the agent writes ([d0b2783](https://github.com/andreesilvaa2007-max/ankor/commit/d0b278332632d435c13ef3857b3e89bbf1003311))

### Refactor

- Let other commands run a task inside their own output ([38b84e4](https://github.com/andreesilvaa2007-max/ankor/commit/38b84e452c3c4c1f51742091ca5fba8c993293fc))


## 0.1.0 - 2026-11-30

### Bug Fixes

- Run the formatting and type hooks only before a commit ([0b14618](https://github.com/andreesilvaa2007-max/ankor/commit/0b146180e5b29affb6149bfa143f74c01b3cc57c))
- Explain generated settings without citing Ankor's ADRs ([3f63245](https://github.com/andreesilvaa2007-max/ankor/commit/3f63245f1e8a5474167e4c1d7c255e5f7d362c39))
- Avoid consecutive capitals in the generated class name ([ed100f0](https://github.com/andreesilvaa2007-max/ankor/commit/ed100f0d6ac7eda3a63a8f5dc70ba0e52498b937))
- Pin third-party actions to commit SHAs; setup-uv@v10 does not exist ([9225669](https://github.com/andreesilvaa2007-max/ankor/commit/92256690479f73daace6582969c7ecd3c610818b))

### Features

- Add the package entry points and version ([929f75b](https://github.com/andreesilvaa2007-max/ankor/commit/929f75b1d5686d7e208a3bb36fa1ff19a85f8923))
- Add the options shared by every command ([2c52834](https://github.com/andreesilvaa2007-max/ankor/commit/2c528343c2ffba11cc5551a07ddab9ed51a3a43a))
- Add the run command interface ([08bb73d](https://github.com/andreesilvaa2007-max/ankor/commit/08bb73d24563d3a1ae8e187df3d78adf8009d8e3))
- Add the command-line entry point with --version and run ([576edcc](https://github.com/andreesilvaa2007-max/ankor/commit/576edcccecbb04727b3268bd4dafcee1549c8eaf))
- Add AnkorError for failures the user can fix ([7f049be](https://github.com/andreesilvaa2007-max/ankor/commit/7f049be5a92b33087cab0787069dc66eb463ead7))
- Add the services package ([5fb659a](https://github.com/andreesilvaa2007-max/ankor/commit/5fb659a787659fd81ab29ac81dd9521473d38109))
- Run external commands with logging and timing ([bda1eea](https://github.com/andreesilvaa2007-max/ankor/commit/bda1eea195fcbbf8dd4c1c3132f6b1dbde7e224a))
- Show results as human text or a single JSON document ([bdccb77](https://github.com/andreesilvaa2007-max/ankor/commit/bdccb779710feea42f413c125e4c73ae10f1fd8b))
- Log to the terminal and to a per-run file ([41c03ff](https://github.com/andreesilvaa2007-max/ankor/commit/41c03ff31fe3c639830e697698685fcd5cd0276e))
- Add the models package ([3bcc6e4](https://github.com/andreesilvaa2007-max/ankor/commit/3bcc6e46388c31ed07f5480c196135ce066f7d0b))
- Validate pack.yaml steps, analysis profiles and coverage ([9473830](https://github.com/andreesilvaa2007-max/ankor/commit/94738305493258be3203374ba79662964f09d2ce))
- Validate the .ankor.yaml project configuration ([555de23](https://github.com/andreesilvaa2007-max/ankor/commit/555de23d01044fe6416199256235de1f68b9e8cc))
- Load YAML safely and report validation errors by field ([f71c60d](https://github.com/andreesilvaa2007-max/ankor/commit/f71c60dd72a873251f64e1fbfb7209efdef7e793))
- Discover bundled and user packs and load pack.yaml ([c980eb6](https://github.com/andreesilvaa2007-max/ankor/commit/c980eb68d7e956b4bea4d0f5c4e5195460f18699))
- Show expected errors as a message and exit with code 1 ([ff3c5bc](https://github.com/andreesilvaa2007-max/ankor/commit/ff3c5bca9bcdefc8048cdce6cf9ebce4e9c7aa12))
- Check commit messages against Conventional Commits in a commit-msg hook ([3d111f5](https://github.com/andreesilvaa2007-max/ankor/commit/3d111f5f78ae36e569c495b64e56431530e3ce11))
- Render a pack template folder into a new project ([2ce72c1](https://github.com/andreesilvaa2007-max/ankor/commit/2ce72c17121c057e46ea0054461190886fe74a9e))
- Initialise a repository on main and create the first commit ([89419af](https://github.com/andreesilvaa2007-max/ankor/commit/89419af0825083868988b1d421b14d274cab13ec))
- Ask for text, choices and percentages with defaults ([44446e0](https://github.com/andreesilvaa2007-max/ankor/commit/44446e0de06c6a5da297095ffdda4bdf2ba364d6))
- Write a validated model back to a YAML file ([d35d05e](https://github.com/andreesilvaa2007-max/ankor/commit/d35d05ec18fc79936d44817cfb9df6b4afa69fc1))
- Let a pack declare that it uses a package name ([ba94241](https://github.com/andreesilvaa2007-max/ankor/commit/ba942418d98e2bbebff01ff166a29c92477a3c9b))
- Add the Java pack with analysis profiles and check steps ([9729627](https://github.com/andreesilvaa2007-max/ankor/commit/9729627c8af4945d1e46dda9d9372354f5eeedb7))
- Add the sample program and its parameterised tests ([9f982f5](https://github.com/andreesilvaa2007-max/ankor/commit/9f982f514af84690360781ffc38e8328621fae25))
- Add the Maven build with JUnit 5, AssertJ and JaCoCo thresholds ([ab01825](https://github.com/andreesilvaa2007-max/ankor/commit/ab0182588d113e8e0dd376192b699e3701dd9b7f))
- Add the README and .gitignore templates ([82515b7](https://github.com/andreesilvaa2007-max/ankor/commit/82515b7d93366c02160f2e172f9b435a143a6050))
- Create a project from a pack, write .ankor.yaml and commit it ([27b0836](https://github.com/andreesilvaa2007-max/ankor/commit/27b0836c9778d214d03d5779207a5f3f15ea94ba))
- Add ankor new with its options ([fdebeb1](https://github.com/andreesilvaa2007-max/ankor/commit/fdebeb14895f3365723d371f55f9eb4ad73e811f))
- Guess the GitHub username from the noreply email or the GitHub CLI ([8c2b549](https://github.com/andreesilvaa2007-max/ankor/commit/8c2b549408383bd8fb95bb3dd2fa80a5b2a25b6e))
- Suggest io.github.<user>.<name> as the default Java package ([d9e00f7](https://github.com/andreesilvaa2007-max/ankor/commit/d9e00f7223c62ec46c9d0194c2320232a240b1b0))
- Add the Maven Wrapper pinned to Maven 3.10.2 ([1fb9666](https://github.com/andreesilvaa2007-max/ankor/commit/1fb966618aa4afef65159d94da3008ce738c6d12))
- Add the project image with Java 21, Git, Node.js and Claude Code ([6398ba3](https://github.com/andreesilvaa2007-max/ankor/commit/6398ba3b541e0862483aaad8a5206fe1a4994508))
- Add compose.yaml with the project, Maven cache and agent login volumes ([3bb62d3](https://github.com/andreesilvaa2007-max/ankor/commit/3bb62d369a6500ccfbdf3390b963d90f20dc783e))
- Add a devcontainer that reuses compose.yaml ([f88bdfd](https://github.com/andreesilvaa2007-max/ankor/commit/f88bdfd1db13759f28a1c13e390699e359ce4c50))
- Add the MIT, Apache 2.0 and GPL 3.0 texts from choosealicense.com ([486ec23](https://github.com/andreesilvaa2007-max/ankor/commit/486ec235ce0fe33b7379271c2c7e0599cf72e8b3))
- Fill in the licence text for a year and copyright holder ([5edc2c3](https://github.com/andreesilvaa2007-max/ankor/commit/5edc2c357ce2edea0ccb0711a02781e16283bebb))
- Read the author name from the Git configuration ([b3247cd](https://github.com/andreesilvaa2007-max/ankor/commit/b3247cd148306cff62835573e2356627287c74ed))
- Copy files listed in copy_only without rendering them ([7938fda](https://github.com/andreesilvaa2007-max/ankor/commit/7938fda5514dbdf0f4e55c84859a2388470cbcdf))
- Name the chosen licence in pom.xml and the README ([230e28f](https://github.com/andreesilvaa2007-max/ankor/commit/230e28f8e260bbee7f230d00e34888d58b9df684))
- Write LICENSE only when a licence is chosen ([fecc71a](https://github.com/andreesilvaa2007-max/ankor/commit/fecc71a2bcaf9947b0ce665bf55407dd88b89d8f))
- Show the full traceback of expected errors with --debug ([047797e](https://github.com/andreesilvaa2007-max/ankor/commit/047797ee18fd748fb44b5e661de20aca54695ab4))
- Pass the caller's user and group ids to the project container ([f5484a1](https://github.com/andreesilvaa2007-max/ankor/commit/f5484a133a8d778c3a40a64ccc97e961a3ed065e))
- Record the caller's user and group ids in the project's .env ([e96c5de](https://github.com/andreesilvaa2007-max/ankor/commit/e96c5dee595215d1efc80fb87dbe272f32f5a32f))
- Let the devcontainer adapt the dev user to whoever opens it ([22d6f8c](https://github.com/andreesilvaa2007-max/ankor/commit/22d6f8cf1cf3c4554701bf2590a211bf1d30468b))
- Derive a Java class name from the project name ([9a4ac5e](https://github.com/andreesilvaa2007-max/ankor/commit/9a4ac5e426369708a3c089ce3901a7b77023306f))
- Replace the Calculator sample with a minimal class named after the project ([b813b73](https://github.com/andreesilvaa2007-max/ankor/commit/b813b736be0f9f869b1de16cc3305cf3dda837d6))
- Add the static analysis plugins of the chosen profile to pom.xml ([e7328e3](https://github.com/andreesilvaa2007-max/ankor/commit/e7328e3d67463b39bb7356b6c60cc74383a93c6a))
- Run SpotBugs after compiling and add the LiquidJava check step ([73003fa](https://github.com/andreesilvaa2007-max/ankor/commit/73003fa02802f303c777141cf54247ce2314624e))
- Let a step fail when its output matches a pattern ([8ef7c05](https://github.com/andreesilvaa2007-max/ankor/commit/8ef7c052f99eb3f9b93c880b44200e5c70670698))
- Fail the LiquidJava step on its refinement error messages ([e30fb21](https://github.com/andreesilvaa2007-max/ankor/commit/e30fb2189bbcca444ede43355a06a39ca6d3e0b7))
- Add AGENTS.md with commands, rules and the active tools ([6171e0c](https://github.com/andreesilvaa2007-max/ankor/commit/6171e0c05589ceb451d0d65e9505ec92c71ab310))
- Add CLAUDE.md importing AGENTS.md ([6f8374e](https://github.com/andreesilvaa2007-max/ankor/commit/6f8374e181d53ea0a1298eaf249cbaf4f980d18a))
- Add the /check and /task commands and the ankor skill for Claude Code ([41ae93f](https://github.com/andreesilvaa2007-max/ankor/commit/41ae93f8d5ea5e28bfe36073edaf8a67354910be))
- Add the agent request template, copied without rendering ([c90d3d8](https://github.com/andreesilvaa2007-max/ankor/commit/c90d3d8bcd9a8142420b7922f6ba8b3026dc583e))
- Tell agents where the new project's AGENTS.md is ([5594cc1](https://github.com/andreesilvaa2007-max/ankor/commit/5594cc1163cde87b3ccaa01bbf176d7c14fafaec))
- Add a CI workflow that installs Ankor and runs ankor check ([6ac6455](https://github.com/andreesilvaa2007-max/ankor/commit/6ac64559f99af4a674247a06e5f2f52e77f4cf72))
- Add a release workflow that publishes the jar, its libraries and checksums ([b814bec](https://github.com/andreesilvaa2007-max/ankor/commit/b814bec86cad0d6586f0328c5994400bd8c74c05))
- Add weekly grouped Dependabot updates ([34db87d](https://github.com/andreesilvaa2007-max/ankor/commit/34db87d886a5f45f3ae389f72f0dae18e19b7b89))
- Add the pull request template and issue forms ([f3c46cc](https://github.com/andreesilvaa2007-max/ankor/commit/f3c46cca05ef63d79137bc4c225bfabd25640d3a))
- Run commands in the project container with the caller's ids ([c6f0200](https://github.com/andreesilvaa2007-max/ankor/commit/c6f0200d859a0e31475c5619ed88283ee97d4e9f))
- List the errors found by a failed step ([28ce30c](https://github.com/andreesilvaa2007-max/ankor/commit/28ce30cb535fbdc066f65c8b337fa4daa3d2526a))
- Run the pack's steps in dependency order and skip dependants of failures ([e4d3e43](https://github.com/andreesilvaa2007-max/ankor/commit/e4d3e43c2941b0ef694aa6312892ee5b2782456b))
- Add ankor check with --fast and --step ([93b3291](https://github.com/andreesilvaa2007-max/ankor/commit/93b3291dc886abef84f0fa807496b2b6a767f408))
- Pass the coverage thresholds and show Checkstyle and JaCoCo explanations ([5b62a69](https://github.com/andreesilvaa2007-max/ankor/commit/5b62a690dd2ac9a735b5cf252874de2921e45f13))
- Describe how a pack builds and runs its program ([e982b3e](https://github.com/andreesilvaa2007-max/ankor/commit/e982b3e917a08765abb593d40f9dd5ad77975f78))
- Build a jar with a fixed name and run it with java -jar ([5b92c9d](https://github.com/andreesilvaa2007-max/ankor/commit/5b92c9df6014566b51d176e0b715ee5798915ecd))
- Open a shell in the project container ([e823a63](https://github.com/andreesilvaa2007-max/ankor/commit/e823a63f8870600a35e3ec6b82bdef645e057318))
- Build the program and run it with the given arguments; add ankor shell to the CLI ([984adb9](https://github.com/andreesilvaa2007-max/ankor/commit/984adb98c2c3d80efffd57655d0c50b58785ba0f))
- Install a project's Git hooks with Ankor's own pre-commit ([c85c07f](https://github.com/andreesilvaa2007-max/ankor/commit/c85c07f7586d9bb33747616056c37d808d8628e8))
- Build a project's image with the caller's ids ([74c38d9](https://github.com/andreesilvaa2007-max/ankor/commit/74c38d94cd4dfcc11af0c8836de0a9ac859de867))
- Add pre-commit hooks for whitespace, secrets, commit messages and ankor check ([60d9f92](https://github.com/andreesilvaa2007-max/ankor/commit/60d9f9267443d25dda30b1036af82c2a01fe9589))
- Install the hooks, build the image and run a first check ([f576d35](https://github.com/andreesilvaa2007-max/ankor/commit/f576d358a3bf49fd7a27610d45f9e53452a36690))
- Send text to a command's standard input ([431c94e](https://github.com/andreesilvaa2007-max/ankor/commit/431c94e7a842a08f257f785e0449abae8e791293))
- Create a repository, push main and protect it with the GitHub CLI ([eb1f06d](https://github.com/andreesilvaa2007-max/ankor/commit/eb1f06dc20756f8686d4f8b5ebf56287e343ddff))
- Add --github and --public to publish the new project ([444d614](https://github.com/andreesilvaa2007-max/ankor/commit/444d614354d65fd7c604ca538af43f418709f923))

### Refactor

- Rename 0014-interaction-model-of-harness-new.md to 0014-interaction-model-of-ankor-new.md for Ankor ([eb3f13d](https://github.com/andreesilvaa2007-max/ankor/commit/eb3f13dacff00276e6fc7fdd293f45d3607d7412))
- Rename 0016-steps-of-harness-new.md to 0016-steps-of-ankor-new.md for Ankor ([55cb9d6](https://github.com/andreesilvaa2007-max/ankor/commit/55cb9d6e871622b1281ade9dc4abeb63355d4b93))
- Rename 0022-agents-invoking-harness-task.md to 0022-agents-invoking-ankor-task.md for Ankor ([d224733](https://github.com/andreesilvaa2007-max/ankor/commit/d224733ce85ee6950c81c5ea01641b37d0a7ddd6))
- Rename 0044-behaviour-of-harness-check.md to 0044-behaviour-of-ankor-check.md for Ankor ([33b356e](https://github.com/andreesilvaa2007-max/ankor/commit/33b356e8f1ad830b820b81896ef6dd649f73dd8d))
- Rename 0050-checks-performed-by-harness-doctor.md to 0050-checks-performed-by-ankor-doctor.md for Ankor ([c331fca](https://github.com/andreesilvaa2007-max/ankor/commit/c331fcafd6d739f3dfdd3f7ba60e3029308eb76d))
- Rename 0071-adopting-existing-projects-with-harness-init.md to 0071-adopting-existing-projects-with-ankor-init.md for Ankor ([9fa30c9](https://github.com/andreesilvaa2007-max/ankor/commit/9fa30c99878b1c3f4ebccd6b9b9e97c44c27398c))
- Rename harness-yaml.md to ankor-yaml.md for Ankor ([09dc3f8](https://github.com/andreesilvaa2007-max/ankor/commit/09dc3f8d6e897df69fca197791ade9c0e1a2b952))
- Rename harness-agent-settings.md to ankor-agent-settings.md for Ankor ([c966008](https://github.com/andreesilvaa2007-max/ankor/commit/c966008e6bcd0197173a56b3444ff74475a2ed24))
- Rename harness-generated-folders.md to ankor-generated-folders.md for Ankor ([80ffe8f](https://github.com/andreesilvaa2007-max/ankor/commit/80ffe8f6b8303e958a4e9449731e56beb20f323f))
- Rename harness-prompts.md to ankor-prompts.md for Ankor ([94d91f5](https://github.com/andreesilvaa2007-max/ankor/commit/94d91f591887c751e36206850640d0413ab66fc1))
- Rename harness-yaml.md to ankor-yaml.md for Ankor ([a10a388](https://github.com/andreesilvaa2007-max/ankor/commit/a10a388d52a9393ef2e1f14629bf403e2d420b63))
- Move the package folder to src/ankor ([35dbd93](https://github.com/andreesilvaa2007-max/ankor/commit/35dbd93cb20b042ccf7c0630ccfda962ca6d344c))
- Share project lookup and placeholders between commands ([d4693c7](https://github.com/andreesilvaa2007-max/ankor/commit/d4693c7e14957294e1e810353b09ac12f4eeab4c))
- Run the steps in a function ankor new can reuse ([e749ff8](https://github.com/andreesilvaa2007-max/ankor/commit/e749ff852a67573ae2dc466f30fb02cb028c9331))

<!-- generated by git-cliff -->
