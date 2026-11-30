# The actual difference of the weight-four and elliptic lifts inside the proper three-edge Jacobian

**已证明。** 原权四和固定椭圆格在 $p^2$ 层的差，整系数实现为原 $X_0(32p^3)$ 真新部中 $\ker N_0^2$ 的特征 $p$ Galois 自扩张。两条底、顶识别的相对系数是 $-2$。因此原物理 Bockstein 减去椭圆 Bockstein，恰为实际三边 Jacobian 连接同态的 $-2$ 倍。已有完整 Miller 奇异留数在这个真正商格中给出非零连接值。这个非零结果关乎新部的变形本身；其中特定属 Heegner 点的坐标仍待判定。

Keep the residual system, sign, Jacobian, and the notation $E_2,L_\cap,e,e_+,\Pi,N_0$ of [the three-edge coefficient map](R1082-the-divided-weight-four-graph-on-the-three-edge-jacobian.md). Write $V=X[p]$, $V_0=T_pX/p^2$, and $V_h=T_h(-1)/p^2$, where the integral comparison of the middle grades identifies both reductions with $V$. In particular the normalized good Hecke eigenvalues on $V_h$ are $a_\ell(h)/\ell$ and the determinants in both lattices are cyclotomic. Let $C$ be the positive-reversal full proper Tate module of the localized three-edge Jacobian and $M\subset C$ the actual saturated joint kernel of the two integer endpoint traces. On $M/p$ use $X'=N_0$ for the action of the original correspondence. By the [proper Jordan filtration (25)–(27)](R1082-proper-three-edge-heegner-primitivity-and-common-negative-twist.md), $M/p$ is free of rank two over $\mathbf F_p[X']/(X'^{p-1})$. Its kernel of $X'$ is the literal old inclusion $d_+V$ with $d_+=\delta_1^*+\delta_2^*$. It is a submodule of $C/p$; saturation and exact change of coefficients here are the integer row/column result in (25).

### The actual integral difference and its two rows

Let
$$
 B=\{(s,t)\in V_h\oplus V_0:\bar s=\bar t\in V\},
 \qquad \mathscr D=B/pB.
$$
It is a four-dimensional $\mathbf F_p$-space, an extension of $V$ by $V$. Its top map is reduction of either coordinate. Its kernel is $V$ by $(p s_1,p t_1)\mapsto\bar s_1-\bar t_1$, which kills precisely the diagonal $pB$. The two good, normalized actions and the Galois actions preserve these operations.

Use the actual homomorphism $E_{2,*}:V_h\to C/p^2$ and the old map $d_+:V_0\to C/p^2$. Residually $E_{1,*}(v)=d_+(v)$ on geometric coefficients, by the middle identification with inverse old extraction in (2). Consequently
$$
        \Phi(s,t)=\big(E_{2,*}s-d_+t\big)/p\in C/p
 \tag{10}
$$
is well defined for pairs in $B$. Division uses the canonical inverse $p(C/p^2)\simeq C/p$ on its image in the free lattice. Formula (10) kills $pB$. Its restriction to the bottom $V$ of $\mathscr D$ is $d_+$.

The output lies in $M/p$. Indeed, sum formula (1) over either of the two endpoint coordinates before dividing by $p$. At $p^2$ precision the resulting value on the smaller path is $pa$; the linear coordinate sums $\sum_i i$ and $\sum_j j$ vanish in the residue field. The same endpoint trace of the old pullback is $p$ times the restriction of the scalar central-edge class. The two agree for $\bar s=\bar t$ with the designated edge middle identification, on each of the two endpoints. This computation is a map of coefficient systems followed by the proper localized functor. Hence (10) has both endpoint traces zero modulo $p$. The integer row/column trace image is saturated and its mod-$p$ kernel is the reduction of the joint trace kernel (25). There is no invisible endpoint component in this conclusion.

On a chart $N_0$ kills $1,i,j$ over the residue field and $N_0(ij)=-1$, since there are $p-1$ terms of product one. Apply this directly to $a+p(jb-ic+2ija)$, where the pure constant $a$ is killed identically even before reduction. The old pullback is also killed identically. It follows that
$$
                     N_0\Phi(s,t)=-2d_+(\bar s).
 \tag{11}
$$
This calculation is valid on the arithmetic curve: the coordinate differences have reciprocal slopes under every Iwahori change of frame, and $N_0$ is defined by their invariant product being one. It commutes with all good correspondences and Galois. Thus $\Phi$ maps into $\ker(N_0^2|M/p)$. If the image vanishes, (11) first implies that the top is zero, and the bottom calculation then gives zero for the entire input. Both sides have dimension four, by the two length-$(p-1)$ blocks. This proves an isomorphism of the *actual* Galois and good-Hecke extensions including their two graded arrows: the arrow on bottom is the identity through $d_+$, the arrow on top under $N_0$ is $-2$ through the same $d_+$.

### The good trace and the connecting map

Let $A_\ell\in R$ be the complete good eigenvalue at $\ell$ on the positive new module. The existence in $R$ follows from the integral algebra and its free module with one multiplicity per Betti sign, or by restricting to a free Betti generator on which the commuting integral algebra acts by multiplication. Both Betti signs have the same eigenvalues on every characteristic-zero root, hence the same element of $R$. Using $X'=N_0$ as coordinate, the constant term reduces to $a_\ell(X)\bmod p$. Acting with $T_\ell-a_\ell(X)$ on (10) gives
$$
 \frac{a_\ell(h)/\ell-a_\ell(X)}p\,d_+(\bar s)
        =A'_\ell(0)N_0\Phi(s,t)
        =-2A'_\ell(0)d_+(\bar s) \pmod p .
 \tag{12}
$$
This determination of every good first coefficient uses integral equivariance with the divisor $p$ present. For the derivative, $F_sF_n\bmod p=X'^{p-1}$ as in (8).

Let $\beta_h,\beta_0$ be the connecting maps obtained from the two $p^2$ lattices with the above residual identification, and let $\partial_N$ be the one obtained from the four-dimensional $\ker N_0^2$ with bottom inclusion $d_+$ and top extracted by $d_+^{-1}N_0$. For a Galois $1$-cocycle $z$ with coefficients $V$, take cochain lifts in $V_h$ and $V_0$ having precisely that same reduction. The coboundary of the pair in $\mathscr D$ is the difference, bottom identified as above. Therefore naturality of (10) gives the identity
$$
                      \beta_h(z)-\beta_0(z)=-2\partial_N(z).
 \tag{13}
$$
It holds for the actual local or global groups and after twisting all terms by the same integral character. In particular it applies with the common quadratic $\chi_{137}$ and cyclotomic twist, as needed for the original singular Miller class. The extra scalar contribution from an integral character affects both $p^2$ lifts equally and cancels in the difference. The constructed mod-$p$ Jacobian extension is a finite-coefficient geometric source for the whole difference cocycle; equalities of determinant and residual traces alone would not produce (10).

On the [original singular transpose](R1082-singular-transpose-of-the-original-inverse-miller-value.md), take $Y_{a,q}$ with its complete specified inverse-label residue. It lifts to the elliptic lattice at depth $p^2$, so $\beta_0(\bar Y_{a,q})=0$. At the original ray where $a_q(h)/p\bmod p$ is a unit, its physical $\beta_h$ has the proven nonzero local value with the actual Miller residue. Formula (13) computes the proper Jacobian connecting value as exactly $-1/2$ times that same class. In particular the extension in (10) is genuinely nonsplit on these study primes.

For a separate choice of ray, if $\mathrm{Fr}_q^2=1$ on the complete $eJ[p]$ and $a_q(X)=0$ with $\det\mathrm{Fr}_q=-1\bmod p$, its trace on the rank-two dual-number module with $X'^2=0$ is zero there. Indeed the two idempotents $(1\pm\mathrm{Fr}_q)/2$ are rank one, as on reduction. In this application the normalized residual lift has the determinant fixed to $q\bmod p$ over $\mathbf F_p[X']/(X'^2)$, by the genuine weight-two systems. It follows also from (12) that $a_q(h)/q=0\bmod p^2$ in this situation. Thus this fully split degree-two Jacobian test and a prescribed nonzero physical trace divided by $p$ use different auxiliary choices. Neither the nonsplit extension itself nor its nonzero connecting value on the independent Miller transpose determines the derivative of the complete genus Heegner point in (8).
