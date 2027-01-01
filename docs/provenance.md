# Provenance and verification

Reviewed public repository pages on 2026-10-25. This package paraphrases/adapts shared guidance; it does **not** claim to be an exact mirrored snapshot. No repository was modified or pushed.

- Solvers: https://github.com/KhwarizmiAnalytix/Solvers/blob/master/CLAUDE.md
- LinearAlgebra: https://github.com/KhwarizmiAnalytix/LinearAlgebra/blob/main/CLAUDE.md
- Memory: https://github.com/KhwarizmiAnalytix/Memory/blob/main/CLAUDE.md
- Parallel: https://github.com/KhwarizmiAnalytix/Parallel/blob/main/CLAUDE.md
- Logging: https://github.com/KhwarizmiAnalytix/Logging/blob/main/CLAUDE.md
- Common coding source: https://github.com/KhwarizmiAnalytix/LinearAlgebra/blob/main/.augment/rules/coding.md
- Builder source: https://github.com/KhwarizmiAnalytix/LinearAlgebra/blob/main/.augment/rules/builder.md
- Common project-build skill: https://github.com/KhwarizmiAnalytix/LinearAlgebra/blob/main/.claude/skills/project-build/SKILL.md

Verified recurring patterns: per-repo CLAUDE instructions, .augment rules and .claude skills; shared Python setup and optional Bazel setup; Testing/Cxx patterns; CMake colon formatting; C++ snake_case and builder conventions; preserve local APIs and dependencies.

New proposed, not verified existing policies: detailed specialized numerical, GPU, benchmark and scalar skills; installer behavior; plugin packaging. Scalars repository rules were not verified, so its profile is provisional.

Known differences: Logging README currently says embedded `add_subdirectory` is supported but complete installed `find_package(Logging CONFIG REQUIRED)` is *not*. Do not claim it works before fixing/testing. LinearAlgebra explicitly prohibits implicit host transfers for device-pointer GPU backends. Solvers includes a mix of native and optional third-party backends.

## Shared Python tool delivery (2026-10-27)

Version 0.2.0 keeps policy and workflow bodies in package resources and adds read-only `context` and `skill` commands. User setup registers thin runtime loaders, without generating project files. Existing policies and repository profiles have not been changed or reverified against upstream repositories for this delivery change.

Integration locations were checked against official documentation:

- Claude user rules: https://code.claude.com/docs/en/memory#user-level-rules
- Claude personal skills: https://code.claude.com/docs/en/skills
- Cursor user skills, including compatibility discovery from `~/.claude/skills/`: https://cursor.com/docs/skills
- Cursor User Rules: https://cursor.com/docs/rules

Cursor automatic baseline loading uses a one-time User Rule pasted into Settings. Setup prints and saves that text rather than depending on undocumented editor settings storage. No real user settings or consuming repositories were modified during implementation. Automated checks exercise temporary homes; live Claude Code and Cursor discovery remains unverified.

The requested public distribution name is `ai-enegennr`; the Python import remains `ai_engineering` and the console command remains `ai-engineering`. The PyPI JSON endpoint returned HTTP 404 for that name on 2026-10-27; this does not reserve the name or guarantee PyPI will accept it. The release workflow follows https://docs.pypi.org/trusted-publishers/using-a-publisher/ and requires the account owner to configure the corresponding publisher on PyPI.

## Bazel third-party ownership rule (2026-10-30)

Added to `rules/dependencies.md`, adapted from `docs/BAZEL_THIRD_PARTY_MIGRATION_PLAN.md` in the
Vectorization repository (local file, not yet published upstream at the time of this change):
each repo should own the Bazel overlay for the third-party dependencies it vendors, and consumers
should depend only on the owning sibling module, never redeclare a third-party repo they don't
vendor just to satisfy a sibling's transitive closure. The caveat about `override_*` directives
being root-module-only, and about repo-authored `ThirdParty/*.BUILD` overlays counting as "the
repo's own code" for the direct-reference check, came from applying the plan against the live
`MODULE.bazel` files in LinearAlgebra, Logging, Memory, Numericals, Parallel, Profiler, random,
Serialization, Solvers, Vectorization and Graph, not from the plan document itself.

## Enum constant naming (2026-12-07)

`rules/cpp-coding.md` now asks for `UPPER_CASE` enum constants instead of `snake_case`. This is
the repository owner's decision for every KhwarizmiAnalytix repository, recorded here as policy
rather than adapted from an upstream file. At the time of the change most repositories already
used `UPPER_CASE` (DateTime, Instruments, Market, Numericals, most of Solvers and
ParallelCommunicator), while Scalars' `.clang-tidy` required `lower_case`; the repositories'
`.clang-tidy` files are being aligned to `readability-identifier-naming` `UPPER_CASE` separately.

## Performance guidance for implementing agents (2026-12-07)

Added `rules/performance.md` and `skills/efficient-cpp/SKILL.md`, then narrowed both to three topics: vectorization, git submodules, and Profiler. PyTorch `aten/src/ATen/cpu/vec` and Eigen `Eigen/src/Core/arch` are the vectorization ceiling. Third-party code is a git submodule under the target's existing `ThirdParty/` or `third_party/` directory. Profiler stays on its default `PROFILER_BACKEND=KINETO` and attributes scopes; the target's benchmark median CPU time, with instrumentation off, is the accept number (ratio under 0.95 improved, above 1.05 regressed). The manuals were not copied.

`PROFILER_BACKEND` defaults to `KINETO` in the local Profiler `cmake/ProfilerOptions.cmake`. The rule tells a timed build to leave scope instrumentation off and to treat a hotspot table as attribution.

The Numericals profile was taken from the local `Numericals/CLAUDE.md`: namespace `numericals`, `NUMERICALS_*` exports, `include/` layout, tests under `Testing/Cxx/`, automatic differentiation limited to `docs/aad.md`, and CMake summary colons at column 24. It was not re-checked against the public GitHub page. Solvers, LinearAlgebra, Memory, Parallel, and Scalars now list the new skill and rule. Logging does not. The numerical plugin carries a byte-identical copy of the skill. Live editor discovery of the new skill registration is unverified until `ai-engineering setup --user` is run again.

## Assessment report requirement (2026-12-16)

Added to `rules/documentation.md` at the user's request: reviews, design exercises, audits, and other assessments must produce a Markdown report in the corresponding repository's `docs/` directory. Reports should capture scope, evidence, findings or conclusions, and recommendations or disposition as relevant, and remain separate from implementation changes unless source edits are requested. This is a user-requested shared policy, not a claim about existing repository practice.

## Pre-commit verification requirement (2026-12-07)

Added to `rules/testing.md` and `rules/build.md` at the user's explicit request:
before committing code, the complete configured lint suite, the affected build
with configured static-analysis tools enabled, and required tests must pass for
the staged code. Missing tools, skipped checks, and existing failures block the
commit. This is a user-requested policy, not a claim about existing upstream
repository enforcement. The workspace agent contract carries the same rule;
this documentation change does not install a Git hook.

## Khwarizmi Analytix Git workflow (2026-12-12)

Added an organization-wide policy to `rules/git-workflow.md` and included it in
every project profile. It sets `main` as the default working branch, prohibits
automatic branch creation or switching, and requires explicit user authorization
for branch creation, commits and pushes. The rule takes precedence over
conflicting project-level Git guidance. Context, setup and legacy installation
loaders document that precedence. This is a user-requested policy, not a claim
about upstream repository enforcement.

## Data layout rule (2026-12-20)

Added `rules/data-layout.md` at the user's explicit request and listed it in every profile:
CSV, TSV and JSON data files belong in the top-level `data/` directory beside `include/`.
Test fixtures, reference values and golden files stay under `Testing/` and are never moved to
`data/`; tool configuration and build outputs are also exempt. This is
a user-requested policy, not a convention verified in the upstream repositories. Applied in
the local Instruments checkout by moving `docs/instrument-fields.csv` to `data/`.

## Declaration and implementation file names (2026-12-30)

`rules/cpp-coding.md` now requires a function declared in `xxx.h` to be implemented in `xxx.cpp`
(or `xxx.cu`), except templates and `inline` or `constexpr` functions, which stay in the header.
This is the repository owner's decision for every project, recorded here as policy rather than
adapted from an upstream file. The prompting case was `market::forecasting_curve::aggregate`,
declared in `forecasting_curve.h` and implemented in `overnight_rate.cpp`. Existing code was not
audited for this rule.

## Separate valuation and AAD functions (2026-12-30)

`rules/cpp-coding.md` now requires, unless explicitly requested otherwise, that a differentiable
function `xxx` has an equivalent `xxx_aad` and that valuation and AAD are not mixed. This is the
repository owner's decision for every project, recorded here as policy rather than adapted from an
upstream file. The prompting case was `market::overnight_query`, which carried the adjoint buffer
and seed of `market::forecasting_curve::aggregate`. Existing code was not audited for this rule.

## Document answers to questions (2027-01-01)

`rules/documentation.md` now requires the answer to a user's question to be saved as Markdown under
`docs/` as well as given in the chat, updating an existing document on the same topic. This is the
repository owner's decision for every project and agent, recorded here as policy rather than
adapted from an upstream file.
