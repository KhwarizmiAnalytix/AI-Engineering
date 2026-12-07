---
name: efficient-cpp
description: Vectorize like PyTorch or Eigen, add third-party code only as a git submodule, and attribute time with Profiler.
---

# Efficient C++

Read the target repository's instructions and public API first. The `performance` rule is the limit: vectorization, git submodules, and Profiler. PyTorch and Eigen are the ceiling for the first two.

## Vectorization

Match one of these, and stop:

- PyTorch CPU vectors: https://github.com/pytorch/pytorch/tree/main/aten/src/ATen/cpu/vec
- Eigen packets: https://gitlab.com/libeigen/eigen/-/tree/master/Eigen/src/Core/arch

When the target already depends on the Vectorization module, use `namespace vectorization` rather than a new SIMD path. Keep the scalar implementation. Do not vectorize a loop whose next iteration depends on the previous result. Do not add inline assembly, Highway, or another SIMD library.

Rebuild the hot translation unit with the target's Release flags plus `-Rpass=loop-vectorize`, `-Rpass-missed=loop-vectorize`, and `-Rpass-analysis=loop-vectorize`. A missed remark is a lead. Confirm the scalar and vector results agree within the target's error bound.

## Submodules

Add third-party source only as a git submodule under the target's existing `ThirdParty/` or `third_party/` directory:

```sh
git submodule add <url> <ThirdParty-or-third_party>/<name>
git submodule update --init <ThirdParty-or-third_party>/<name>
```

Do not copy the upstream files into the tree. Do not add a library beyond that submodule. The repo that vendors the submodule owns it; a consumer depends on that repo.

## Profiler

Link Profiler only when the target already has that option. Leave `PROFILER_BACKEND` at its default, `KINETO`. Wrap the hot region with the target's scope macro (`PROFILER_SCOPE`, or the target's alias such as `NUMERICALS_SCOPE`).

The hotspot table says which scope ran. It is not the accept number. Build the timed benchmark with profiler instrumentation off, run the target's benchmark binary for five repetitions, and compare median `cpu_time` on the same CPU. Under 0.95 of the baseline is an improvement. Over 1.05 is a regression. The target's tests must pass.
