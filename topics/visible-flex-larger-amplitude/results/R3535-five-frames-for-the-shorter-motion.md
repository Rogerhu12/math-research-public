# R3535. Five material meshes on the fixed cut interval

[Meshes](https://github.com/Rogerhu12/math-research-public/actions/runs/49147639533/artifacts/16690621005) · [Rebuild inputs](https://github.com/Rogerhu12/math-research-public/actions/runs/49147639533/artifacts/16690616395) · [Source](https://github.com/Rogerhu12/math-research-public/commit/76c296228788551f17baed90995379b72e8cad0e)

R3398's $W_4$ cut at $T=(.9943)_{64}$ as in R3523. Extract B-cut.zip from the mesh package of run 49147639533. Divide $0,1/4,1/2,3/4,T$ by $T$. Frames 0–3 are byte-identical to R3431. On its material rings evaluate R3523's off-support piece 25 at $T$ with 640-bit balls, taking hulls at ambiguous knots. Round to multiples of $2^{-44}$. Coordinate checks below $3\cdot10^{-14}$ give vertex error below $5.2\cdot10^{-14}$ on the new end. Vertex 9089 ends at first coordinate $.7137410211828978$.

Each PLY has 915479 bytes, 18306 vertices, 36608 faces. All five pass CGAL closure, orientation and self-intersection tests. For offline regeneration use Python 3.12, requirements.txt, C++17, CGAL, GMP, MPFR and run `bash REBUILD.sh`. SHA-256 for mesh download, inner zip, last frame and rebuild package

    9890d700d0747c0eaa7954742ab60539e2836b221031eae83a815304be4584d1
    9054dcdaef4d8bcd10ef129fed4a02f65853ceaedc07e845899cea1c70d1ddef
    11ded4eefd1306b4699151d4a087d9eb9b4eeca1ebb4b968fe9cff314fc34b3e
    92138fa8ad85cd99c95322805bb153a35123d1d6ad373e526c3bd000861fd575
