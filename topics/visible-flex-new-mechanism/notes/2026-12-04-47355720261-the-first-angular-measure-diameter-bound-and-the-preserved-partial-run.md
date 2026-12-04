# First diameter bound for the whole positive-turn meridian class

Run [47355720261](https://github.com/Rogerhu12/math-research-public/actions/runs/47355720261), job 145119564210, completed a 32-cell positive-measure relaxation with free pole height, common material length, radius and two entire curvature distributions. For the registered shoulder and the two-plane and equatorial reflections, its integer dual gives

$$D\ge \frac{377789318629571617095680}{156411465523551106438971}>2.41535566.$$

The meridians pass through a single nondecreasing interval of headings from zero to their registered terminal angles. The necessary conditions allow coordinate changes of $10^{-5}$ per component, terminal heading changes of $10^{-4}$ radians, and a relative Gram error of $10^{-6}$. The bound uses antipodal reflected points along the curves. The LP was feasible in this relaxation.

The solver completed a second 32-cell case with height bounded by $5/4$. Its output filename contained the slash in the rational number, so that result could not be persisted. Both coarse solves were paid for. No result from that second solve is used here. The subsequent refinement omits the whole 32-cell level.

The trigger was `5a1d2c53dae28c57e94563d3e38a23ec4c2d3b26`, source `8c88789b7ce9e19252564e45fbf58cfc3c68baa7`, configuration `3d128b17fa1fc3f46c633e85bb5ea83ed77ff687` and workflow `254890778b45f24aa413aa32c6a01e8dbd454a79`. The retained five-row exact dual has SHA-256 `0a7654020f4d3c9eed294dd0b9d962b27e165b68407e16f1a3a7defdfde92d14`. The 2026-byte partial summary has SHA-256 `f34a9600de3ba9255a22d8ddbf21dde99e4eb57d240a574980b1a46fc6278bf3`. Archive 15851359650 is 2026 bytes, SHA-256 `738a6eeec12334f9c164c99879ba08ddb5640fd6d6dc82677e886cbf34d055bc`. Inner cost was 164,432,801 ns and inclusive outer time was 663,085,365 ns.
