# Fix a dependency update that breaks the build

Dependabot opens a pull request every week with the minor and patch updates of each ecosystem grouped together; major updates come one by one. When its CI fails, follow these steps in order ([ADR-0032](../explanation/adr/0032-policy-when-an-update-breaks-the-build.md)).

1. Find the library at fault. A grouped pull request updates several libraries at once. On a branch, apply the new versions one at a time and run `ankor check` after each.
2. Let the agent try. Fetch the Dependabot branch (`git fetch origin`) and run, for example:

   ```sh
   ankor task "The update of jacoco-maven-plugin breaks the build; fix it" --branch dependabot/maven/...
   ```

3. Otherwise, fix it by hand using the library's changelog or migration guide, and push to the same branch.
4. As a last resort, keep the old version: comment `@dependabot ignore this major version` (or `minor`, `patch`) on the pull request and open an issue to come back to it.
