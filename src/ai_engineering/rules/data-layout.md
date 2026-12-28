# Data layout

- Keep CSV, TSV and JSON data files in the top-level `data/` directory beside `include/`, not under `docs/`, `src/`, `include/`, `Scripts/` or the repository root. Subdirectories of `data/` are fine.
- When moving a data file into `data/`, update every link and path that names it (README, docs, agent and editor rules, scripts, CMake, Bazel) in the same change.
- Exception, test data: test fixtures, reference values and golden files stay under the test tree with the tests and generators that use them (for example `Testing/Reference/`, `Testing/Python/golden/`). Do not move them to `data/`.
- Exception, tool files: configuration that must live where its tool looks (`CMakePresets.json`, `.editorconfig-checker.json`, `compile_commands.json`, lint and type-checker caches) and build outputs stay where they are.
