# Original finite polar two-jet enclosure

The source is `scripts/r1884/cap_polynomial_shape.py`. Python 3.12, python-flint 0.8.0 and NumPy 2.2.6 were used with one BLAS thread. Inputs are the original R1872 archive 16517151383 (14,971,763 bytes, SHA256 edab86d22980b5a903b1f6930933881c67b07801a3db8b3f1e3ac862da5e70ff), member `whole-radial-cartesian-cap.npz`, and its exact binary position tensor. The parameters of the producer are fixed in source. Use `COEFFICIENT_JOB=1` with the input in `source-data/`, then put the resulting `enclosed-cap-jets.npz` in `coeff/` and use `SECTION=0` through `5` on the same coefficient set. The one coefficient job and all six time parts completed in the original Actions run 48779549454. The coefficient archive is an intermediate return. Each time part stores the cell bounds and per-jet truncation and interpolation allowances in `cap-polynomial-shape.json`.

| Original archive | ID | Bytes | SHA256 |
|---|---:|---:|---|
| entire-binary-cap-shape-0 | 16519559574 | 1233 | d67b69f95274b4d9a44dacb51e2e0da16d10da3093111fd0a0e0ca44bec770ff |
| entire-binary-cap-shape-1 | 16521820186 | 1245 | 480a093ff83c0cc1bd533a46a10a3799555ba044d3ece825d3cc5c7546c0904f |
| entire-binary-cap-shape-2 | 16519449891 | 1235 | e4846f85d6e3825a3fb8665bcc399410d4711581bb60968a7cfa875454012d2a |
| entire-binary-cap-shape-3 | 16521040598 | 1239 | 45e6d3782897ee84bc7bb1a86d8754c022645c73c04e44a078369e1c5087e16f |
| entire-binary-cap-shape-4 | 16519404657 | 1243 | cb592fc391e41e1f0dde931679f2f2628a55bfd5921adff18943bc1d89e10bf8 |
| entire-binary-cap-shape-5 | 16519429880 | 1245 | d5dd8694e339bd6fa6d91d5bf097373945166b7fbe6f0f02fbdce340307d9d41 |
| polar-shape-coefficients | 16520421285 | 16404510 | d3499f04e5a7e7b5b1f08f7ffd016d0d284294f4205eb185e9199bb02b77c874 |
