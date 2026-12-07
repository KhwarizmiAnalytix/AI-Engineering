# Testing and verification

- Read adjacent `Testing/Cxx/Test*.cpp` or `Test*.cxx` before adding cases. Match its test framework, discovery and naming.
- Test normal, boundary, invalid, degenerate, numerically difficult and concurrency cases as relevant.
- Use deterministic seeds and tolerances informed by conditioning, magnitude and floating-point type; never use a single arbitrary global tolerance.
- Verify CPU/GPU backends against a trusted reference and test backend-specific behavior.
- Review the diff and run relevant lint/static analysis after substantive changes. Report actual commands/results and unavailable tools.
- Respect Bazel package globs and required registration of new test directories.

## Before committing code

- Run the repository's complete configured lint suite, build the affected
  targets with configured static-analysis tools enabled, and run required tests.
- Commit only when lint, the build, static analysis, and required tests all
  pass for the code being committed. Ensure checked files match staged content;
  rerun affected checks after further code or configuration changes.
- A failed or skipped check, missing toolchain, or pre-existing failure blocks
  the commit. Fix the failure or report the blocker. Do not bypass hooks,
  disable checks, or weaken rules to obtain a pass.
- Record the exact commands and results; never report unrun checks as passing.
