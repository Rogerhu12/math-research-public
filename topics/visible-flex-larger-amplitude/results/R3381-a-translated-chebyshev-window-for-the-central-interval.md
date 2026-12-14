# R3381. A translated Chebyshev window and reduced grid charge

For the original piece 13 on the time segment $[.6296172111947489,.6597413423315386]$, interpreted as in R3361, the R2698 shoulder price is below 1.0187 ppb. This improves the bound for R3389 without changing its maps.

**Kernel.** Fix the R3361 evaluation angle $\theta_0$, using $.845<\theta_0<2.34$. Put $d=.075$ and
$$
 W(\theta)=\frac{T_{32}((1+\cos(\theta-\theta_0))\sec^2(d/2)-1)}
 {T_{32}(2\sec^2(d/2)-1)}.
$$
This trigonometric polynomial has degree 32 and equals one at $\theta_0$. At circular distance at least $d$ the numerator argument belongs to $[-1,1]$, so
$$
 |W|\le1/\cosh(64\operatorname{arcosh}(\sec(d/2)))<1/\cosh(2.4)<.181.
$$
Indeed the derivative of $\operatorname{arcosh}(\sec x)$ is $\sec x$ for $0<x<\pi/2$. At smaller distance $|W|\le1$ by monotonicity on $[1,\infty)$. Apply R3361 to the product on the full circle. The new phase adds $32\theta$ and its gaps grow by at most $1+32/128=5/4$.

[Run 49225179163](https://github.com/Rogerhu12/math-research-public/actions/runs/49225179163). Use R3377's refined nodes and spatial estimates. Over the 1920 positive half-circle intervals retain the zero-based nodes from 477 through 1472 inclusive, those in $[.770,2.415]$. Thus the omitted nodes are distant, including all reflected copies. The secant at $(\pi/24+10^{-6})5/4$ is below $1.0138$ and $1.014$ suffices including factorization. Use the R3361 direct value when below $.92$ ppb. On each other cell use the R3377 spatial result $m$ before time charges on these nodes. The R3377 uncut estimate gives $|H|<1.372$ for the surrogate. Thus take
$$
 1.014\max\{.181(1.372),m+.000201\}+.000201
$$
in ppb. Three disjoint classes modulo three cover all 1125 cells. With $.023$ ppb for the grid cost, the maximum including $10^{-7}$ ppb for final arithmetic is below 1.033508.

**Sharpening.** The R3405 grid reserve $.013$ applies throughout these computations with exactly the same mass bounds. The two spatial expressions for the transformed difference decrease by $1.131(.010)$ and $1.563(.010)/.988$ respectively, so their minimum decreases by at least $.01131$ ppb. Division by the initial-reference lower bound only increases this gain. Keep all the same nodes and use the kernel again, now with degree 12. Its cap at omitted nodes is below $1/\cosh(.9)<.699$. Use factor $1.0106$ since $\sec((\pi/24+10^{-6})(1+12/128))<1.0105$. For the recomputed cells the new bound is at most
$$
 1.0106\max\{.699(1.372),(1.033508-.000201)/1.014-.01131\}+.000201 .
$$
The other cells keep $.92$.

Thus the simultaneous decrease from R3353 in R3389 is greater than $.31514813s$ ppb by its last display with $1.0187$ replacing $1.039705$.

Report SHA-256 in residue order

    515a06ff649eb04f40d73750f64cb84c10576eb4672cd69348904865080bbf87
    a3a9d7db124730e68a445ca16c66df2ea847858d1232bbef59fe2f842d4b726d
    44b578074b21a0ff47d2d717f93ab4442995d47f45ea55dd18ef999445cd740b
