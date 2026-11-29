# R150 finite. Signed coercivity for the entire actual positive root collar, including every low mode and the independent mean

The actual full degree96-family operator on its true positive collar $a=r_*\le r\le r_b$ (or $a+h$, $h=9/10^6$) admits one quadratic form controlling **all** angular coordinates. Use $t=r-a$, $M_j=4j$, $b(t)=t/[8(1/64+t)]$ and the normalized sine/cosine pairs of the original problem. On each $j\ge1$ use $Q_j=\left(\begin{smallmatrix}0&1\\1&b\end{smallmatrix}\right)$. On the independent mean $\mu=v_0$ put $Q_{00}=32t$. There are no other coefficients in $Q$. Then for each actual member $|\delta|\le10^{-8}$,
$$
 Q'+A^*Q+QA\ \ge\
 \bigoplus_{j\ge1}\operatorname{diag}
       (.2075M_j,\ 2.315+45.5 M_jt)\ \oplus\ 5.4\,I_{\rm mean}. \tag{1}
$$
This is the whole true physical differential operator on the collar, not a principal restriction to $j\ge97$ or the WVC hybrid. For the original complete collar solution and the original data $F=\|f\|_{L^2_rH_\phi^{1/3}}$, $G=\|(g_L,g_H)\|$ of [R133 D.19](R133-supplement-full-real-delta96-positive-root-collar.md), the square root of the integrated right-side quadratic form evaluated on $(u,v,\mu)$ is at most
$$
 .03064\,F+4.501\,G. \tag{2}
$$
Both full original low/high incoming ports are retained as in D.19.

## The full reflected nonmean block

Use the same actual raw reaction, primitive, drift and speed bounds from [run 43606747196/1](R133-supplement-actual-full-real-delta96-root-collar-certificate.md) as in the [first signed collar proof](R150-finite-actual-unbounded-high-signed-root-collar-energy.md). At low modes the reflected Hankel coefficient cannot be set to zero. Write $l=k-j$, $p=k+j$ for $k,j\ge1$. For an odd real drift with normalized Laurent data $d$, the sine and cosine matrices of $d\partial_\phi$ are respectively $-4j(d_l+d_p)$ and $-4j(d_l-d_p)$. Hence $(H_d)_{uu}=0$, $(H_d)_{uv,kj}=4l(d_l-d_p)$, and $(H_d)_{vv,kj}=4b(l d_l+p d_p)$. The Toeplitz part of the off diagonal has norm at most $D_1=\|d_\phi\|_{A^0}$. Because $|l|\le p$, the absolute row and column sums of its reflected part are also at most $D_1$. The lower diagonal is the even compression of the derivative multiplier times $b$, so its norm is at most $bD_1$. The whole drift form has norm at most $(2+b)D_1$. This is uniform down to $j=1$ and on every unbounded upper tail.

Throughout this collar $b\le8t$, $\|Q_j\|\le q=1+8h=1.000072$. The nonmean compression of the physical mean rank vanishes because its input is the independent mean. The complete other signed symmetric-part losses are thus at most
$$
 D=2q(1.232276+.359852)+(2+8h)(.083969)=3.3524293122.
$$
The actual principal contributes $\eta M_j\left(\begin{smallmatrix}2&b\\b&2K\end{smallmatrix}\right)$, and the radial derivative adds $b'$ on the even diagonal. From $\eta\ge1.2536$, $K(a)=0$, $K_s\ge29$ in optical distance, the earlier calculation still gives $\eta(2K-b^2)\ge91t$. For $M_j\ge4$ one has $1.2536-D/4>.415$ and $1/[512(1/64+h)^2]-D>4.63$. Completing the principal cross term as before proves the simultaneous lower
$$
 H_{\rm nm}\ge\bigoplus_{j\ge1}\operatorname{diag}(.415M_j,\ 4.63+91M_jt)
 \ \ge\ 1.66 I. \tag{3}
$$

## The physical mean contribution

With all nonmean coordinates first, the true symmetric form has border $B=Q_{\rm nm} A_{{\rm nm},0}+32tA_{0,{\rm nm}}^*$ and last diagonal $d=32+64t A_{00}$. The nonmean output on the mean input has no principal or angular drift contribution, because their input derivative is zero. In ordinary normalized angular $L^2$ the actual reaction, primitive and mean rank bound this column by $1.232276+.359852+2.929323$. The exact physical mean row on nonmean input reads the background $u$ and $v-m$ only, so its support is $j\le96$ for the actual degree96 family. It and the independent entry $A_{00}$ are both controlled by the complete collar low generator $62286/125<500$. All of these bounds are from the original full-parameter execution and the exact physical mean equation. In particular the two off-diagonal sides of the mean border were not discarded. Thus
$$
 \|B\|\le q(1.232276+.359852+2.929323)+32h(500)<4.667,\qquad
 d\ge32-64h(500)=31.712 .
$$
For any nonmean vector $y$, the cross term is at worst
$-\tfrac12(1.66)\|y\|^2-2\|B\|^2|\mu|^2/1.66$. The remaining mean coefficient is greater than $31.712-2(4.667)^2/1.66>5.4$. Keeping half of (3) proves (1). All angular operations were performed on the trigonometric core; the finite support in the mean row is physical support of a coefficient and imposes no cutoff on the unknown.

For (2), $\|Q\|\le q$ also on the mean. The full forced physical identity is $(x^*Qx)'=x^*(Q'+A^*Q+QA)x+2\operatorname{Re}x^*Q f$. The input acts directly on the full state. The original D.19 bounds the raw state by $X=F/12000+G/100$ and the direct sum of *both* full endpoints by $T=F/36+9G/2$. Integration bounds the weighted square in (2) by $qT^2+2qXF\le(.03064F+4.501G)^2$. Density follows from the original smooth-data estimates and D.19 applied to differences, or from slow angular cutoff as in the actual Fredholm proof. No smallness of an additional finite/high source loop is required on this true collar. The positive body, actual global complementary equations, negative side and matching still have their own obligations.
