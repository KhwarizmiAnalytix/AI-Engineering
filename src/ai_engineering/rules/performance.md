# Performance

Speed work stays inside three areas: vectorization, git submodules, and Profiler. PyTorch and Eigen are the ceiling. This rule does not override the target's instructions, public API, or numerical contract.

## Vectorization

- Follow PyTorch CPU kernels in `aten/src/ATen/cpu/vec`, or Eigen packet kernels in `Eigen/src/Core/arch`. Stop there.
- If the target already links the Vectorization module, call `namespace vectorization` instead of adding another SIMD layer.
- Keep a scalar path, and keep it inside the target's error bound. Leave a loop scalar when the next iteration depends on the previous one.
- Do not add inline assembly or another SIMD library.

## Submodules

- Third-party code enters as a git submodule in the directory the target already uses (`ThirdParty/` or `third_party/`). Initialize it with `git submodule update --init`.
- Do not copy an upstream tree into the repository, and do not add a dependency past that submodule.

## Profiler

- Where the target links Profiler, keep `PROFILER_BACKEND=KINETO`, which is the default. Use the target's existing scope macro.
- A hotspot table attributes scoped time. The timed build leaves that instrumentation off, and the target's own benchmark median CPU time is the accept number: five repetitions, same CPU, ratio under 0.95 is an improvement, above 1.05 is a regression. Target tests still have to pass.
