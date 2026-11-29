# Full original Lobatto RMS at the retained M48, λ = 0.512 Newton state

The SciPy 1.17.0 collocation and Lobatto routines evaluated all 1,716 intervals of the retained third-Jacobian state. The largest normalized RMS residual was **0.6861225666429959**, on interval index 243 (zero based), with normalized radial coordinate from 0.119375 to 0.12. The original design tolerance is `2e-7`. The complete float64 array of interval residuals has SHA-256 `eda2081184fff7aadecb3c09a00b22ffb81d47ef1035b7184ab740815511a141`.

The calculation uses the literal state with SHA-256 `445dc0a1319fc609374c50c6bfd39b36dc15160795a79b758143e4a48623a883` and the four complete physical RHS arrays saved during the third Newton solve. For each call, all input node coordinates, state components, and normalized parameters from SciPy's actual collocation function and spline matched the SHA-256 fingerprint of their saved physical inputs. The RMS calculation used the original five-point Lobatto formula, including the spline derivatives at both interior quadrature points.

The original mesh rule selected 24 intervals for one inserted node and 1,686 for two. Six intervals required no insertion. If the outer solve receives this unmodified state after a local Newton return, its mesh rule gives `1717 + 24 + 2 × 1686 = 5113` nodes, below the 6,000-node ceiling. This calculation measured the base state while its line search was in progress. It left the working mesh intact.

From the repository root, replay with `python topics/visible-flex-held-10pct/scripts/resume_f9f458c8_mesh.py CANDIDATE_JSON ORIGINAL_LINE_SEARCH_DIRECTORY OUTPUT_DIRECTORY`. The complete residual check, original physical boundary tolerances, and geometry requirements still apply to any returned BVP.
