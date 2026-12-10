# Continuous physical positions and true initial sleeve records

The two finite-motion words used the same frozen 57-by-192 material input and independent conforming atlases. These words are distinct from the exact thin-sleeve R1564 closure. Their pointwise tensors are derivatives of actual position fields. The explicit finite signed collar away from the hard edge has its own induced tensor. The true thin-sleeve theorem in R1564 uses the actual R1530 Cauchy solution.

## One continuous position on the frozen material

Source 1d356c539812a82c17adf4e7fb32ee575268f9a0 (18552 B), trigger ea79cd16eab2ab89dcc244ef3f24b2af4813008d, workflow 7d2c776baa307002025e396863306836dc12fb67, native 48498584598, all original numerical records c3054bfeb8f335325315c21eb66e2efcf793c699 (42016 B). Each material triangulation has exactly one boundary and Euler characteristic one. Initial and deformed derivatives are taken on the same charts. The 76- and 124-center words solved for physical positions at increments 1/64, 3/16 and 11/16, then evaluated the continuous family at every intervening midpoint. The central clock and spatial pose were free for the two interior times. The prescribed final clock was 8.5.

- continue_physical_movie (124, 15, 1), job 148986936832 (success). Actual pull 2026-12-10T07:46:55.275057541Z at 64a2148c2d16646457da578099e7451e86408696, three governing blobs unchanged. Independent whole-position maxima at the three genuine times 0.05230951, 0.94221249, 2.07735006 and at their intervening midpoints 0.03502848, 4.00185430, 64.89461467. Actual interior clocks 1, 1.
- continue_physical_movie (76, 12, 0), job 148986937147 (success). Actual pull 2026-12-10T07:46:53.869091334Z at 64a2148c2d16646457da578099e7451e86408696, three governing blobs unchanged. Independent whole-position maxima at the three genuine times 0.06782872, 1.68297924, 5.03844962 and at their intervening midpoints 0.04673314, 3.98829797, 65.70145864. Actual interior clocks 1, 1.

Validation used 8421 vertices and 16692 faces, with 204 vertices on the actual graph-parent seam and 148 on the collar-parent seam. Shared initial physical edge mismatch was below $6.24\,10^{-11}$. Zero-step derivative discrepancy was zero. The sampled initial curvature and support were below 5.076154 and above .49783 respectively. The actual central differentials at all three solved times agreed with the fixed initial material Gram to $6.3\,10^{-16}$; the true rim differential discrepancy was below $1.65\,10^{-10}$. Both full moving caps failed the uniform metric gate, with negative macro support at some samples. For a fixed physical displacement field $D_h$ the effect of a common new material position correction $U$ on the finite difference of the two Gram tensors is exactly $dD_h^TdU+dU^TdD_h$. Use all material regions and intermediate times when selecting the next initial $g$.

- 16379970127, osc-s4-continuous-position-1-48498584598-48498584598, 25884 B, sha256:d5b061a4dabb446f03d45f641a1712bc3b9468fefe23160039d633517fb245bc.
- 16379256393, osc-s4-continuous-position-0-48498584598-48498584598, 20585 B, sha256:f9fd1ca872c0590f14921faf7d361bbc0db62209215042e78f56a42cb47c084e.

## True initial generator and actual Cauchy sleeve

Run 48499654272, job 148990500687, source 74bb5227989ee64d8cb484f005221c5f041883d7 (6784 B), trigger 6fe92d43bdfb1ccae4aea786d57f7a2d2b3d533e, workflow 2c836d8a13625cea87a2c400d6bd8a3a47eb97d5. Full original scalar receipt d8ef7ffdb5377da473f8f64c33e3960bfed5c4fe (2228 B). Actual pull 2026-12-10T07:54:09.423809349Z at 60fc3ff3824abff830ec98c6cef463491907d369, three README blobs unchanged. The full continuous slope and angle domains were covered in the original one-word computation. No earlier motion fit was repeated. The exact positive margins, diameter, initial reach, local physical movie and remaining whole-g equation are given in R1564.

- 16378987412, osc-s4-true-initial-mixed-receiver-48499654272, 1659 B, sha256:83a470435376fe73c5ad2818049568427b4932359985af204ce849b73289b25e.
