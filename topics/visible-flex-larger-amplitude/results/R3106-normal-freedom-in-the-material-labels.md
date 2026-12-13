# R3106. Use the tangential part and skew derivative in the thirteen-pose transport

On the R2698 sphere, keep the same affine price $T_Z$ as in R3086. A large normal component or its derivative in the ambient fit need not consume the nonlinear error budget. This matters when optimizing on a Cartesian spline space with nearly normal directions.

Use the notation there. Put $C=W+Z$, $P_b=I-bb^T$ for a unit vector $b$ and identify the $g_1$-unit material frame with its image under $U=dA_1$. Write $K$ for the operator norm of the antisymmetric part of $U^T dZ$ in this frame. If
$$
 |C|\le10^{-3},\quad \|dZ\|_{g_1}\le1,\quad
 |P_n C|\le 5\cdot10^{-7},\quad K\le5\cdot10^{-6},\quad
 -25\le l\le T_Z\le u\le25,
$$
there is an explicit transport on the entire initial segment with error **less than** $(u-l)/2+.034$ ppb after the R3086 dilation. In particular the full R3082 rational motion with these labels has price below $16.236+(u-l)/2$ ppb, with the same thirteen marked maps and extended arc. The dilation keeps reach above $.1D'_0$ as there. If $|C|\le10^{-4}, |P_n C|\le 1.99\cdot10^{-7}, K\le10^{-6}$ the two additive constants can be reduced to $.0025,16.204$ respectively. All hypotheses involve just the initial map, $Z$ and its first derivatives.

**Which representative to use.** Take the actual spatial $C^2$ field $Z'=Z-N(N\cdot C)$ for the R3058 six-distance direction $N$. This moves the origin of each R3086 ray only along itself. The search is local about the new origin. With $\alpha=1-s$ and $y=x+\alpha Z'$, we have $y-A_s(p)=\alpha P_N C$. The latter vector has length at most $\alpha D$ with $D=5.0001\cdot10^{-7}$ or $2\cdot10^{-7}$ respectively. More importantly it is perpendicular to $N$.

Write $n'$ for the normal at the intersection. By R3058, $|N-n|<10^{-25}$, $\|DN-S\|<10^{-9}$ and $|n_s(p)-n|\le1.01\cdot10^{-7}\alpha$. Taylor expansion at $A_s(p)$ with R3030 gives
$$
 |\rho_s(y)|\le 1.512D^2+(1.01\cdot10^{-7}+10^{-25})D.
$$
On the line $y-\nu N$ for $|\nu|\le10^{-12}$ the normal differs from $N$ by less than $1.62\cdot10^{-6}$ or $7.07\cdot10^{-7}$ respectively, using $3.024(D+10^{-12})$ for the spatial change. Thus the scalar derivative has magnitude above $.99999999999$. The unique zero satisfies $|\nu|<4.30\cdot10^{-13}$ or $8.08\cdot10^{-14}$.

**Only the projected derivative enters.** For a unit input tangent $v=U\xi$ set
$$
 Bv=P_NdZ'\xi=P_NdZ\xi-(N\cdot C)DNv,\qquad
 B_0v=P_n dZ\xi-(n\cdot C)Sv.
$$
In particular the derivative of $N\cdot C$ cancels identically. We have $\|B-B_0\|<1.001\cdot10^{-12}$ or $1.001\cdot10^{-13}$. By R3058, $2v\cdot B_0 v=10^{-9}T_Z$. The skew part of $B_0$ has norm $K$, since $S$ is symmetric. Thus $\|B_0\|\le K+12.5\cdot10^{-9}$.

Put $w=P_Nv+\alpha Bv-\nu DNv$. As in R3086 the squared speed is exactly
$$
 |w|^2+(n'\cdot w)^2/(n'\cdot N)^2 .
$$
The second term costs below $2.63\cdot10^{-12}$ or $5.01\cdot10^{-13}$ since $N\cdot w=0$ and $\|w\|<1.000006$. In the first square the error from $1+\alpha T_Z10^{-9}$ is bounded by
$$
 2(10^{-25}+\|B-B_0\|+3.025|\nu|)+|w-v|^2,
$$
where $|w-v|<5.014\cdot10^{-6}$ or $1.014\cdot10^{-6}$. Together these cost less than $.033$ or $.0023$ ppb. The implicit function, covering, dilation and product arguments of R3086 now apply. At $s=1$ the root is zero and the labeling is unchanged. This is a sufficient test, with no claim here that a computed field passes it.

**Polynomial tests for the two small quantities.** In regular coordinates let $X,Y$ be the columns of $U$, $R,T$ those of $dZ$, $a=X\times Y$ and $\Delta=|a|^2$. Then
$$
 \Delta |P_n C|^2=|a\times C|^2,\qquad
 4\Delta K^2=(X\cdot T-Y\cdot R)^2 .
$$
The second identity is the change of basis for a two-form. Together with R3074 after multiplying the directional numerator by $\Delta$, both tests retain polynomial dependence on the regular jets before taking suprema. Common radial scaling of both tangent columns and both derivative columns cancels.
