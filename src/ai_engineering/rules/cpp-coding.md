# C++ coding standards

- Use `snake_case` for new functions, classes, and namespaces; use `snake_case_` for members, not `m_`. Prefer `kConstantName` for new constants unless the neighboring API differs.
- Name enum constants, scoped and unscoped, in `UPPER_CASE` (`enum class solver_status { CONVERGED, MAX_ITERATIONS };`). Enumerators that mirror an external API (for example a CUDA or CUPTI stand-in) keep the upstream spelling.
- Preserve existing API names; match surrounding code and the target's `.clang-format`, `.clang-tidy`, and language standard.
- New public headers should follow target project conventions (normally `.h` where established), and implementations may be `.cpp` or `.cu` as appropriate.
- A function declared in `xxx.h` is implemented in `xxx.cpp` (or `xxx.cu`), never in a differently named source file. This includes static and non-static member functions. Templates, `inline` and `constexpr` functions stay in the header. To group an implementation in another file, move its declaration to the matching header.
- Unless explicitly requested otherwise, do not mix valuation and AAD: every differentiable function `xxx` has an equivalent `xxx_aad`. `xxx` takes no adjoint buffer, adjoint seed or AAD flag; `xxx_aad` takes them and accumulates the adjoint. This includes internal helpers and data structures: a query or input struct shared by both carries no adjoint fields.
- Prefer return values/result types for expected failures; preserve published exception contracts and repo-specific logging integration.
- Include standard, external, and project headers in the repository's configured ordering; match local export macros.
- Use RAII and explicit ownership. Bare pointers are non-owning unless a low-level contract says otherwise.
- Validate sizes, ranges, status values, aliasing and thread-safety assumptions. Prefer condition variables over spinning unless measured and justified.
- Never change a proven public interface just to conform to these defaults.
