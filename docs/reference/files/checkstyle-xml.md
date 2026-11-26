# `config/checkstyle.xml`

> **Status:** implemented.

## What it is

Checkstyle coding-convention rules.

## Purpose

Holds the team's conventions (names, imports, Javadoc, common mistakes); formatting belongs to Spotless with google-java-format.

## Origin

Checkstyle's official `google_checks.xml` from Checkstyle 14.4.0 (`src/main/resources/google_checks.xml` at tag `checkstyle-14.4.0`), copied unchanged in one commit and then stripped of every formatting rule in the next: AnnotationLocation, ArrayBracketNoWhitespace, CommentsIndentation, CustomImportOrder, EmptyLineSeparator, FileTabCharacter, GenericWhitespace, GoogleRightCurly, Indentation, JavadocLeadingAsteriskAlign, JavadocMissingLeadingAsterisk, JavadocTagContinuationIndentation, LeftCurly, LineLength, MethodParamPad, MultilineCommentLeadingAsteriskPresence, NoLineWrap, NoWhitespaceBefore, NoWhitespaceBeforeCaseDefaultColon, OperatorWrap, ParenPad, RegexpSingleline, SeparatorWrap, SingleSpaceSeparator, TextBlockGoogleStyleFormatting, WhitespaceAfter, WhitespaceAround, WhitespaceBeforeEmptyBody. The file is copied into every project, so the team can enable Checkstyle later by adding it to `analysis.tools`.

The Google rules report warnings; `pom.xml` sets `violationSeverity` to `warning`, so any warning fails `ankor check`.

## Example

```xml
<!-- Minimal starting point: adapt to the team's conventions. No formatting rules. -->
<module name="Checker">
  <module name="TreeWalker">
    <module name="TypeName"/>
    <module name="MethodName"/>
    <module name="UnusedImports"/>
    <module name="MethodLength"><property name="max" value="60"/></module>
  </module>
</module>
```

## Ownership

- **Edited after generation by:** The team.
- **May the `ankor task` agent change it?** Yes.

## See also

- [ADR-0041](../../explanation/adr/0041-tool-conflicts-and-tested-combinations.md)
- [Checkstyle configuration](https://checkstyle.org/config.html) (official documentation)
- [Overview of generated files](../generated-project.md)
