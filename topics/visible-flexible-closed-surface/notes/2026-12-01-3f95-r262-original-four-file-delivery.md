# Local delivery of the four original R262 files

The historical G12 coefficient archive and the original mesh writer produced the following four files locally. The delivery service accepted all four. The three mesh digests are byte-for-byte identical to the historical R262 digests, including their original binary32 vertices, oriented facets, material time and facet order.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| G12 coefficient archive | 837464 | `5778bee4c19c6f878e2039876a9b250e940b7b4d0d9f949b1982bf6cebf5a5b8` |
| Material time 0 | 4471284 | `35ae84ff330d0cdcfc7db6f241410f843c3221d175521df670847f50abf09aef` |
| Material time 1/4 | 4471284 | `6d94e6f957a050fbb9585cf985881c8225bec0b999507c63957f41ade2a70318` |
| Material time 1/2 | 4471284 | `e90790e3e31d669c81129b34d4ee73225b9a4130b6ff0cfec0447f0912d5778d` |

The position is the fourth genuinely accepted result of the original 25 inputs and the four original LAPACK stages. The three earlier coefficient digests are `b6425243454a6a019d06a729405b0ebdaa0dbbc68b73b7f62745b1587174be1c`, `201de8909dc707c7d91749d812585233d49120c076468e9f2aebe97271114aed` and `6aafee941eefdada991efa93316f89f9ddbdcd57f05c8bf33a51d19fe74e3d61`. The fourth training line search read all 244 batches and accepted the literal original direction at unit step and regularization $10^{-13}$, with true peak $5.376994763128501\times 10^{-10}$.

The exporter called the original closed-surface STL writer directly. It used 216 angular slots, 64 prefix radial divisions and 32 suffix divisions. Every file has 44,714 distinct vertices, 134,136 undirected edges, 89,424 triangular facets and Euler characteristic two. The writer read back every binary file, checked opposite incidences at each edge, connectivity and use of every vertex, and checked 3,458 fixed material vertices. The preliminary writer record was separately identified as a mesh-input binding of the accepted position. The scientific family and full historical R262 metric certificate are attached to the unchanged coefficient archive. Its historical reach-to-diameter ratio does not meet the subsequent 0.1 requirement.

The mesh manifest digest was `8d1d386052dce8f3b4cb8e1728d7e2d7db522f3c1b32c70a5fdf8bc0e8856487`. The checked local writer log digest was `d38724d81abe21237af9d2599b0d40dbc430ccb542e6680877340221b8bf9000`. The four successful private delivery receipts are retained by the user, with combined record digest `d9501da8b4eedee31051e1a49de67df9b7d2560b481a7551b8206748c849e23c`. The independent original command on public run 46525913985, job 142226935790, previously reproduced the same four original coefficient identities and three mesh identities. The distinct local reconstruction beginning with final coefficient `1a6ab817…` retains its own outputs and certificate.
