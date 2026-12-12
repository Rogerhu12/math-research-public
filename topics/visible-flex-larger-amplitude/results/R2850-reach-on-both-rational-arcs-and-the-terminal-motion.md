# R2850. Reach on both rational arcs and through the entire terminal motion

For $Y_{16},Y_R$ and every R2826 interpolation the reach exceeds $.3307>.1D_0$ on
$$
 [0,1/12]\cup[1/3,5/12]\cup[.622,2/3]\cup[.856,1]
$$
using stored endpoints. On the two outer intervals this holds for the entire R2742 family. Combine R2790, R2814 and R2826 with the following R2778 tests at $k=3.02378$. Each row covers all 965 shoulder and 634 disk cells, including both signs. The two pairs give singular and final margin lower bounds.

Piece|Time degree|Shoulder|Margin|Disk|Margin
---:|---:|---:|---:|---:|---:
3|49|.20965|.00000438|.81763|.01005
21|41|.22010|.00012425|.81763|.00210
22|12|.22301|.00000662|.81765|.00164
23|36|.22162|.00006606|.81764|.00999
25|45|.22710|.00000475|.81764|.01514
13|31|.21231|.00043017|.81764|.30595

Use direct translation for 25, global Chebyshev conversion otherwise (retained mass below 6.863 and discarded below $4\cdot10^{-51}$). For 13 include the R2826 subtraction. All 396 denominators exceed .0009 and the quotient row mass is below 2.357. The tangent, Hessian and extra margin costs are bounded above respectively by $(.00000617,.000213,.000412)$ and $(.000000077,.00000203,.00000927)$ in chart order. For both 8 and 13 use 17 terms instead of nine in the R2778 control contraction. The absolute input mass 3200 now costs below $3\cdot10^{-11}$ per entry. With $2\cdot10^{-10}$ total tangent error and $3\cdot10^{-8}$ Hessian error the normal term is below $301(2\cdot10^{-10})/.199$, still within the same $6\cdot10^{-6}$ reserve. Thus R2742 applies.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/173cbf71b8ca269e2e447345044929ef9bdd141c/.github/workflows/larger-6b811939-physical-curvature-over-the-earlier-common-polynomial-motions.yml) · [Public run 48975627174](https://github.com/Rogerhu12/math-research-public/actions/runs/48975627174) parts 2, 3 · [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/51a33783abe877d19bdf7b3d4b54af25fc2904ee/.github/workflows/larger-6b811939-physical-curvature-over-the-later-common-polynomial-motions.yml) · [Public run 48975752595](https://github.com/Rogerhu12/math-research-public/actions/runs/48975752595) parts 4, 5, 2, 3, 0, 1 · [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/79e8d1e98c4b25e4a5146e904121a9788d68a46d/.github/workflows/larger-6b811939-continuous-time-signed-curvature-on-first-and-last-b-intervals-in-coefficient-order.yml) · [Public run 48971103381](https://github.com/Rogerhu12/math-research-public/actions/runs/48971103381) parts 2, 3 · [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/d3fbb9365d353ed59d495f479c206b20767adc1c/.github/workflows/larger-6b811939-both-curvature-signs-on-the-true-rational-b-time-intervals-by-bernstein-comparison.yml) · [Public run 48977500255](https://github.com/Rogerhu12/math-research-public/actions/runs/48977500255) parts 2, 3. R2586, R2642 and R2682 inputs as pinned there. Report SHA-256 in the displayed order follows.

```
47d50a386b9129be05f0eb98b42b583b6a93b18338fe8f3f6706a95af3f6ef63
6d05f9a5afb9984b731d496ba0175e006bd73d2d84ea53eac78ea1703be571e7
a0bf04449e8d3acd56add4ecaf54b42f29e3ee7d5b3f3fa0d3a39df4144affaa
4da89940aa875e7f70d2aaa6d9616dcc31b339c8c6c8a0a60ae646db22fdc82b
734caeae9f3a43d739b189b1f74e349f83533e81422b25073427da1a3c425be1
a1dc2587a39986d15fd0394c7eb1a818782020c80726bddb7822c61cb4234f24
d6e11e2a96e37b83edc85bbb3e15455406f6f2f731a52e64dd8495acc4427ae2
b56a1ae5221474e751334eb39f90f4ed603078c63847087c6112a04a9a3cdf35
3e876714daca59067fb590be349a475561384801717fe6087a6cd68d500dde01
b0f7842b2d5197d87cfd79212feb49178dc5ae3c807146fdbda829cee6e08259
0fd0858b5f34d5dcf6ca00256cbebb997ee2400f0372e8a831518703c643b4aa
946404d6cd3816c18c8558be69524bb421b6dfc46c4e1cb81ade132602e67d85
```
