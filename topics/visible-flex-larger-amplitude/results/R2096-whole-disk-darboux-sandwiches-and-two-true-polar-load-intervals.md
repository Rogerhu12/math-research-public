# R2096. Two-sided comparisons for both complete polar disks and their actual boundary loads

**Proved.** At clocks 30 and 32 of the R2052 movie, the two R2076 comparison heights bound the unique physical R2080 cap throughout the original material disk. At every material boundary point the error in its actual inward height derivative from the degree-11 centre is below .000672069 and .000616226 respectively. For the two original R2076 material test fields this gives the following outward-rounded enclosures. The last column is the uncentered outgoing contribution of the polar rim to the signed annular load.

| Clock | Material time | Lower bound for $1-\lVert dz\rVert_g^2$ on the rim | Upper bound for $\lvert\partial_nz\rvert$ on the rim | True signed outgoing load |
| --- | --- | ---: | ---: | --- |
| 30 | $.45099143\ldots$ | .1432538 | .925549 | $[-2.027173,-1.999721]$ |
| 32 | $.5-2^{-54}$ | .1516194 | .921076 | $[-2.161930,-2.134838]$ |

**Whole-disk inequalities.** Restore the exact binary64 coefficients of the two R2076 centre heights $Z$ and their zero-trace responses $w$. Both $Z+\delta w$ and $Z-\delta w$ have precisely the R2052 section-1 Dirichlet data, including its chosen midpoint. In the regular polar frame let $D=\det g$, $f_{ij}=(X_1\times X_2)\cdot X_{ij}$ for the fixed initial physical metric chart and $n_K=f_{11}f_{22}-f_{12}^2$. Then $K=n_K/D^2$. For either candidate $h$ put $H=D\nabla^2_g h$ and $e=D(1-|dh|_g^2)$. The numerator of the Darboux sign test is
$$
 r=\det H-n_K e.
$$
Indeed $r=D^3(\det_g\nabla^2 h-K(1-|dh|_g^2))$. The directed tests check $r>0$ on the plus side and $-r>0$ on the minus side. Both check $e>0$, $-H_{11}>0$ and $\det H>0$. The eight strict inequalities establish the two comparison signs, spacelikeness and strict concavity simultaneously.

Radial Jacobi polynomials and their frame derivatives are expanded over the rationals at one of sixteen rational centres, then evaluated by interval Horner over a whole radial interval. At each fixed radius, including the polar limit, each of the four sign numerators is a trigonometric polynomial in material angle of degree at most 60, 32, 30 and 60 respectively. These bounds follow by multiplying the finite angular jets of the two physical endpoint positions and of the degree-10 Fourier correction, with the displayed denominators cleared. If $[a,b]$ encloses the 256 uniformly spaced angular samples on a radial box, let $c=(a+b)/2$ and $\rho=(b-a)/2$. For degree $m$, Bernstein's inequality and linear interpolation on each angular interval give
$$
 \|F-c\|_\infty\le \rho+\frac{\pi^2m^2}{2(256)^2}\|F-c\|_\infty.
$$
The resulting lower bound applies at every intervening angle for every radius in the interval. Radial bisection continues until all eight lower bounds are positive.

| Clock | $[3.2,3.9]$ | $[3.9,5]$ | $[5,7]$ | $[7,16]$ | $[16,32]$ | $[32,\infty]$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 30 | 11617 | 7395 | 2772 | 1607 | 2560 | 1 |
| 32 | 11984 | 8347 | 3208 | 1643 | 2560 | 1 |

The counts are accepted radial pieces. The first two runs enclosed all their finite pieces and left one unresolved infinite endpoint for each clock. At $X=32$, form strict lower and upper limits enclosing both $u(X)=G'(X)/G(X)$ and the positive square root of the potential range $V([\tanh X,1])$. Moving both limits outward by $2^{-80}$ makes $u'=V-u^2$ point strictly inward. This traps the entire future $u$. The exponential estimate of R1878 then bounds $hG^2$ on the ray, while $1/G$ runs down to zero. The same eight trigonometric inequalities pass on the whole resulting polar interval. All sign tests therefore include the actual limiting pole.

The comparison principle and strict boundary point lemma from R2076 apply on each complete admissible disk. They give $Z-\delta w<z<Z+\delta w$ in the interior, and the same ordering for their inward normal derivatives at the common rim. The sign convention is for the upward, concave heights. Put $b_0=\partial_nZ$ and $d=|\delta\partial_n w|$. Evaluating $[b_0-d,b_0+d]$ against the R2076 integration-by-parts formula on 65,536 *closed angular intervals* gives the table. Both the centre integral and the uncertainty from the unknown conormal vary across these intervals. The respective contributions from this latter uncertainty alone are at most .010365406 and .010243157. Only the actual cap is needed for these bounds. The incoming data and the shoulder support integral enter the separate load test of R2092, whose test fields also differ.

**Reproduction.** The [finite disk](https://github.com/Rogerhu12/math-research-public/actions/runs/48892769614), [finite continuation](https://github.com/Rogerhu12/math-research-public/actions/runs/48893440573), [Riccati polar ray](https://github.com/Rogerhu12/math-research-public/actions/runs/48894349012), [field reconstruction](https://github.com/Rogerhu12/math-research-public/actions/runs/48893837735), and [directed rim integration](https://github.com/Rogerhu12/math-research-public/actions/runs/48894361673) use the same workflow path at commits `8cf8887aba4f3286bafe2a64e6c2b34b1564a96d`, `555a217ee71b3b1bdedf3c83cc641cb55e879f15`, `62d4e15089e37d26b74abda26cd3e5e8d6bb4c9a`, `80475944194afa1e084ea5368888f66e3e41ab22` and `94972a9be178d1d53615c6ab45a84d903f517091`, respectively. Comparison data originate from R2076 run 48891707672, archive SHA-256 `08d069af1b7b60e080d10849f6e8f485e3c7a71b5b5cc70f19b8971bd4ad7dbc`. The original field archive has SHA-256 `ecb8d4837eea55264b777d2a99e489d6b65beefa8af626c30eb30a8258de5cc5`.
