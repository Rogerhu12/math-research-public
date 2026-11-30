# R937. Restricted curvature and double-normal products on the thirty-four-step shape

The five accepted spatial corrections from the common twenty-nine-step parent determine the shape in this calculation. For $r=9/100$, outward interval arithmetic proves $-g/r\preceq II\preceq g/r$ on a positive-width material rectangle around **each of five** previously selected curvature labels. The full rectangles, in radial parameter and angular turns, are

| Radial interval | Angular interval |
| --- | --- |
| $[796751041/14627635200,796764991/14627635200]$ | $[172411/327680,172421/327680]$ |
| $[801215681/14627635200,801229631/14627635200]$ | $[172411/327680,172421/327680]$ |
| $[50573734109/1040187392000,50573741859/1040187392000]$ | $[2743074161/5494538240,2743075471/5494538240]$ |
| $[107275127165181834887/134027124910545960960,107275159119738517127/134027124910545960960]$ | $[42466673/171704320,42467983/171704320]$ |
| $[199182529/3656908800,199196479/3656908800]$ | $[42779/81920,42789/81920]$ |

Eight independent products of two positive-width material rectangles also passed. On the four same-side products at least one endpoint tangent has strictly nonzero scalar product with the connecting chord throughout the product. On the four reflected-side products the squared chord is strictly greater than $(2r)^2$. All eight products have strictly positive separation. These statements exclude a short double-normal chord on these products and bound both principal curvatures on the five rectangles.

The independent whole-annulus attempt tested 364 cells within its time budget. It recorded 1,044 pending cells of total parameter area $39/50$, and zero certified area. Proving the complete curvature bound or the rolling radius for this shape remains open. The problem's required radius is $0.03 D$; applying the fixed radius $9/100$ to that requirement would also need $D\le3$.

Public run [46358675985](https://github.com/Rogerhu12/math-research-public/actions/runs/46358675985) at commit `40c6d4da4f4d4c4d71dedf24b691826e73828925`. Witness job `141648611794`, artifact `15348993041`, SHA-256 `3e032f3ded37e9d3fa41c326ad03d8db24a48f731afc9813f5c0d38aae6ea7ca`. Whole-annulus job `141648611475`, artifact `15350121138`, SHA-256 `e97471d85f13313165aab61da327a2851033d24edd01533955caf1bf7ae9a507`.
