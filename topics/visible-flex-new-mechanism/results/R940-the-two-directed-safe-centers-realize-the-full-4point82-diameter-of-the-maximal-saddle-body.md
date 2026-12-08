# The maximal visible initial saddle body has diameter exactly 4.82

Let $C=\Omega+\bar B_{.49}$ be the full initial maximal body with the fixed center cap $\bar B(M,1.92)$. The cap gives $\operatorname{diam} C\le4.82$. The continuous physical enclosures also give equality.

In the original fine directed center grid the spacing is $.02$, the axis has 195 entries, and the center index on each axis is 97. The stored mask certifies the two nodes $(129,33,33)$ and $(65,161,161)$ as admissible points of $\Omega$. They correspond to $M\pm(.64,-1.28,-1.28)$. Both satisfy every continuum hard-center condition. They are at distance $3.84$, so the two entire closed radius-$.49$ balls they generate attain the upper bound. In particular the thickness threshold for this specific body is exactly $.482$.

The computation recovered the previous 1,297,196 certified centers and 1,453,517 possible cubes. For each fixed pair of horizontal indices the first and last vertical indices include every farthest-pair possibility. For cubes of edge $h$ the squared farthest distance for two index triples $i,j$ is $h^2\sum_k(|i_k-j_k|+1)^2$; omit $+1$ for individual sites. A full dyadic bounding-box pair search with exact integer bounds gave squared grid diameter 36,864 for 44,002 true-safe column endpoints, and 38,187 for 46,084 possible-cube column endpoints, respectively. The first equals $192^2$. The analytic cap sharpens the second result to the same physical upper bound proved above.

The certificate used the previously computed whole-body fine archive 16114161956, SHA-256 `0e9480214892989b738f8a4d0f19c916fedae97d2fca1a5a962fe6ae5d64d747`. The independent diameter job was 147072949908 in run 47946414501. [Whole-body enclosure and original exterior test](../notes/2026-12-07-the-complete-initial-maximal-visible-saddle-body-and-its-first-global-exterior-check.md)

The diameter archive is 16116337399, SHA-256 `b57bae4be655d633865b26e347d05bd66e527c9474b580ce0a8b1d2d5e0d87bc`.
