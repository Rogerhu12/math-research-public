# R2243 — All positive finite marks in one bicyclic Heegner orbit by the Smith filtration

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-all-positive-finite-marks-in-one-bicyclic-heegner-orbit-by-the-smith-filtration.md)。以下保留全部证明正文。

# All positive finite marks in one bicyclic Heegner orbit by the Smith filtration

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and a sufficiently large $p$ split in $F$ and the CM field of $E$. As in [the simultaneous quadratic prescription](../notes/2026-12-12-arbitrary-simultaneous-quadratic-blocks-and-two-actual-tame-generators-for-the-whole-divisible-group.md) write
$$
  T=\Sha(E/\mathbf Q)[p^\infty],\qquad
  \delta=\operatorname{corank}T,\qquad
  T/T_{\rm div}\simeq
             \bigoplus_{j=1}^h(\mathbf Z/p^{a_j})^2,\qquad
                 1\le a_1\le\cdots\le a_h .
$$
Let $a=0$ if $h=0$ and $a=a_h$ otherwise. Put $w=\sum a_j$, $r_\infty=1+\delta$, $d=\dim\operatorname{Sel}_p(E/\mathbf Q)=r_\infty+1+2h$ and $r=d-1$. For $k\ge0$ define
$$
            L(k)=k+\sum_{j=1}^h\min(a_j,k)+r_\infty k/2.
$$
Given $b\ge1$, put
$$
 s=\max\{b+w,\ 1+\lfloor L(\max(0,a-1))\rfloor\},
           \qquad B=s+\lfloor\log_p r\rfloor.                         \tag{1}
$$

**Theorem.** There is one tame ring class extension $D/F$ with group $G=C_{p^B}^2$ and one actual Heegner point $P$ traced from the full auxiliary conductor to $D$ with the following property. Every class $y\in\operatorname{Sel}_{p^b}(E/\mathbf Q)$ has a representative over $D$ of the form
$$
           Q_y=\frac1{p^{s-b}}\sum_{i+j\le r} c_{ij}
                 \sum_{m,n=0}^{p^B-1}
                    \binom mi\binom nj\sigma^{-m}\tau^{-n}P ,
                \qquad c_{ij}\in\mathbf Z,                           \tag{2}
$$
where $\sigma,\tau$ generate the two factors. The numerator is divisible by $p^{s-b}$ in $E(D)$ and $\kappa_b(Q_y)=\operatorname{res}_{D/\mathbf Q}y$. In particular the **entire** $T[p^b]$ dies over $D$, including all finite reduced factors present at thickness $b$. For large $b$ the denominator in (2) is the fixed $p^w$ and the degree exponent is
$$
                      v_p[D:F]=2b+2w+2\lfloor\log_p r\rfloor .
$$
The estimate applies to one actual point orbit with the indicated bounded saturation. By [the two-class determinant](../notes/2026-12-12-two-independent-original-classes-from-one-abelian-point-orbit-cost-the-product-of-their-orders.md) the coefficient two is necessary for any such orbit if $T$ has positive corank. The theorem addresses all positive classes. The negative point line over $F$ is not needed for ordinary rational finiteness.

## The flag for the original elementary divisors

For every $k\ge0$ let $S_k$ be the image of
$$
       \operatorname{Sel}_{p^{k+1}}(E/\mathbf Q)\longrightarrow
                             \operatorname{Sel}_p(E/\mathbf Q)
$$
under coefficient reduction. These spaces form a flag with
$\dim S_k=\delta+2+2\#\{j:a_j>k\}$. Indeed the finite Selmer group is the corresponding torsion subgroup of the infinite Selmer group, and coefficient reduction is multiplication by $p^k$ under those identifications. Equivalently use the alternating elementary-divisor form in [the integral moment proof](../notes/2026-12-10-the-first-integral-split-moment-and-the-divisible-original-selmer-module-at-arbitrary-precision.md). In particular $S_k$ stabilizes at the positive divisible subspace.

Choose an adapted basis making all these terms suffixes and use the simultaneous binary prescription on all the suffixes. The alternating lift $\mathcal A$ over $\mathbf Z_p[[X,Y]]$ can be taken in the odd parameters $X=(\sigma-\sigma^{-1})/2,\ Y=(\tau-\tau^{-1})/2$. Its positive block is even, its last column above the diagonal is odd, and at zero its only nonzero block is
$$
          D_0=\bigoplus_{j=1}^h p^{a_j}
                    \begin{pmatrix}0&1\\-1&0\end{pmatrix}
                         \ \oplus\ 0_{\delta+2}                       \tag{3}
$$
on the positive part. These parameters use the integral compatible graph in [the actual Pfaffian theorem](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md), projecting from arbitrarily deep conductor coordinates as in the simultaneous prescription. The constant congruence putting the augmented matrix into (3) preserves the intrinsic flag: in these coordinates $S_k$ is the reduction of the coordinates after the pairs with $a_j\le k$. Thus the basis after (3) need not equal the initially prescribed one. The property of spanning all binary forms by the Pfaffians on each $S_k$ is invariant under every basis change there.

Write $f=(f_1,\ldots,f_d,f_-)^t$ for the signed submaximal Pfaffian column, so $f^t\mathcal A=0$. The $f_i$ for positive indices are odd, and $f_-$ is even. On each $S_k$ the positive Pfaffians of the reduced linear row and quadratic block form a basis of the binary forms of degree
$$
                      r_k=r_\infty+2\#\{j:a_j>k\}.
$$
The quadratic block here is restricted together with the row, and its ambiguity by a wedge with that row makes no contribution. None of these verifications use interpolation in degree $r$.

## Relations tested in degrees through $r$

Put $\mathfrak n=(X,Y)$. We claim that
$$
       f^t\lambda\equiv0\bmod(p^s,\mathfrak n^{r+1})
                    \quad\Longrightarrow\quad
 \begin{cases}
 \lambda_i(0)\in p^{a_j}\mathbf Z_p &\text{for both entries of pair }j,\\
 \lambda_i(0)\in p^{s-w}\mathbf Z_p &\text{on the free positive block}.
 \end{cases}                                                       \tag{4}
$$
No constraint on the negative constant is asserted. Take the odd part of the relation so the positive entries of $\lambda$ are even and the final entry odd. This preserves all positive constants. By subtracting columns of $\mathcal A$ with constant integral multipliers in the paired coordinates, normalize every paired constant modulo its $p^{a_j}$. In particular replace it by zero if divisible by $p^{a_j}$. The relation and the parity convention are preserved.

Suppose some remaining positive constant has valuation $k<a$, with $k$ the minimum of all remaining positive valuations. Every nonzero constant is on a pair with $a_j>k$ or on the free block. Choose a real $t$ with $k<t<k+1$, sufficiently close to $k$ that
$$
                 k+W(t)<s,\qquad
            W(t)=\sum_j\min(a_j,t)+r_\infty t/2.
$$
This is possible since $k+W(k)=L(k)\le L(a-1)<s$. Give a term $cX^iY^j$ weight $v_p(c)+(i+j)t/2$.

For a positive-coordinate Pfaffian, one last-column entry has weight at least $t/2$, each remaining nonconstant entry at least $t$. Each constant pair used replaces one such $t$ by $a_j$. Therefore all positive Pfaffians have weight at least $W(t)$. Equality requires using **every** pair with $a_j\le k$ as a constant, none with $a_j>k$, and only linear and quadratic terms elsewhere. In particular an omitted coordinate of a low pair gives strict inequality. More explicitly, on the remaining coordinates the terms at weight $W(t)$ have degree $r_k$ and, after removing $p^{\sum_{a_j\le k}a_j}$ and reducing, are exactly the binary Pfaffians on $S_k$, up to signs. If $k=0$ the empty product of constants is one. The negative Pfaffian uses no last column and has weight at least $W(t)+t/2$.

Every nonconstant positive multiplier term has weight at least $t>k$ by evenness. The negative multiplier has weight at least $t/2$, so its product with $f_-$ also has weight greater than $W(t)+k$. The terms at weight $W(t)+k$ in $f^t\lambda$ thus give a linear combination of the degree-$r_k$ basis, with coefficients the surviving constants divided by $p^k$ modulo $p$. It is nonzero by the minimality of $k$. All terms of this weight being tested have degree $r_k\le r$. Some coefficient there has valuation $k+\sum_{a_j\le k}a_j<s$, contrary to the relation. This proves that all normalized paired constants vanish. When $a=0$ this step is empty.

Finally the terms of degree $r_\infty$ of $f$ are supported on the free positive block and are $p^w$ times an integral basis of forms there. All lower terms vanish. This follows by taking every constant pair in (3), exactly as in the integral moment calculation. The relation at this degree gives the second line of (4). Crucially the proof used the basis on **every** intermediate $S_k$, not solely the first and last spaces.

## From the relation estimate to the one point

At precision $s$, write $R_s=(\mathbf Z/p^s)[G]$. By $v_p\binom{p^B}{i}\ge B-v_p(i)$ for $1\le i\le r$, there is a quotient
$$
          R_s\twoheadrightarrow
          J=(\mathbf Z/p^s)[[X,Y]]/(X,Y)^{r+1}.
$$
Indeed $p^B>r$ and the odd changes from $\sigma-1,\tau-1$ have identity linear part. The graph parameter $g$ of the actual trace $P$ projects to a unit times $f$ in $J$.

Include $y$ in the level-$s$ positive Selmer group by coefficient inclusion and denote its augmented parameter by $y_s$. In (3) it lies in the kernel, has zero negative entry and is killed by $p^b$. These facts follow from compatibility of the integral presentation with the positive and negative eigenspaces and the coefficient maps. In particular every coordinate is divisible by $p^{s-b}$ in $\mathbf Z/p^s$. For every relation $\lambda^t g=0$ in $J$, (4) gives
$$
                           \lambda(0)^t y_s=0.
$$
Indeed the paired terms vanish by the elementary-divisor kernel condition, and on the free coordinates $s-b\ge w$. Thus $\lambda^t g\mapsto\lambda(0)^t y_s$ is a well-defined scalar functional on the submodule generated by the entries in $J$.

Extend it to $J$ by finite additive character extension, as in [the three-generator proof](../notes/2026-12-12-three-tame-generators-at-bounded-extra-depth-and-polynomial-multipliers-for-all-original-marks.md). Denote the pullback to $R_s$ by $\varphi$. Then
$$
          U=\sum_{h'\in G}\varphi(h')\,h'^{-1}
                   \quad\text{satisfies}\quad U g=N_G y_s.
$$
Testing the identity coefficient against every translate proves this equality. The binomial expansion in $\sigma-1,\tau-1$ gives (2) for $UP$ before division, with coefficients any integral lifts of the corresponding functional values. The norm parameter is the restriction of $y_s$ in the actual finite graph. Thus the numerator of (2) has zero Kummer class at level $s-b$ when $s>b$, giving divisibility in the actual point group. The coefficient inclusion from $b$ to $s$ is injective on degree-one cohomology over $D$ since $E(D)[p]=0$, so the quotient point has the claimed level-$b$ class. This also covers $s=b$ with no division. All choices of coefficients are made within the same orbit.

When $\delta=0$ the usual group is already finite. When $\delta>0$ parity gives at least two independent divisible usual directions, hence the two-class lower bound applies after restriction across the quadratic field $F$. Even with a finite reduced part the exponent in (1) differs from the necessary one by a bounded quantity at fixed $p$ as $b$ grows. A bound contradicting this simultaneous representation at infinitely many primes is still needed for the original target.
