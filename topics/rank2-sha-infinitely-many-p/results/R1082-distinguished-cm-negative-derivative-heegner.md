# R1082：同一指定supersingular CM伴随的负扭导数与真实Heegner分量

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

保原固定E137、η、指定系数p位及全部faithful角色。新输入是同一伴随的−7负扭，利用完整Mellin导数和原全部线平均获得密度一非零，再以同一个有理Heegner除子支付系数Galois返回。这里未把导数当作代数数，也未证明该点的整本原性。

Keep $I=\mathbf Q(i)$, $D=137$, $N=32D^2$, and the primary Hecke character $\psi$ of $E:y^2=x^3-D^2x$. For $p$ inert in $I$, put $m=p+1$, $\eta=[\bar\psi_p/\psi_p\bmod p]$ and $g_{p,a}=\theta(\psi\eta^a)$ for $a\equiv1\bmod4$ in $\mathbf Z/m$. Let $g_p=g_{p,1}$ be the specified companion at its original coefficient place. Put $K'=\mathbf Q(\sqrt{-7})$ and $\chi=\chi_{-7}$. For relative density one among the inert primes that split in $K'$ (in particular among $p\equiv11\bmod56$),
$$
             L(g_p,1)\ne0,\qquad L'(g_p\otimes\chi,1)\ne0.
 \tag{1}
$$
In particular the Heegner divisor of discriminant $-7$ in the level-$Np^2$ Jacobian has a nonzero component for this very newform. No index of that divisor in a $p$-adic lattice is assumed or deduced.

## The derivative with all Euler factors

The companion construction gives trivial nebentypus, level $Np^2$ and sign $+1$ for every $a\equiv1\bmod4$, whether or not $a$ is faithful. At $2,137,p$ the fixed quadratic character $\chi$ is unramified and trivial: $2$ splits since $-7\equiv1\bmod8$, while $137\equiv4\bmod7$ and $p$ splits by hypothesis. At $7$, twisting the unramified two-dimensional representation by the primitive quadratic character contributes conductor exponent two and discards its local Euler factor. Equivalently the coprime quadratic twist formula gives full conductor $49Np^2$ and root number $\chi(-Np^2)=-1$. Thus with $E_1(x)=\int_1^\infty e^{-xt}\,dt/t$ one has the exact unsmoothed derivative
$$
 L'(g_{p,a}\otimes\chi,1)=
 2\sum_{(\mathfrak b,\,2\cdot7\cdot137p)=1}
 {\psi(\mathfrak b)\eta^a(\mathfrak b)\chi(N\mathfrak b)\over N\mathfrak b}
 E_1\left({2\pi N\mathfrak b\over 7p\sqrt N}\right).
 \tag{2}
$$
To check the factors, split the completed Mellin integral at $1/\sqrt{49Np^2}$. The Fricke sign $-1$ cancels the central integral and doubles its logarithmic derivative. Integration by parts gives $\int_1^\infty e^{-xt}\log(t)\,dt=E_1(x)/x$. The completed gamma and conductor prefactor at $s=1$ is $7p\sqrt N/(2\pi)$ and its derivative multiplies the zero central value. This proves (2).

## The normalized first moment and faithful-character sieve

Normalize (2) by $\log p$. Write $c=2\pi/(7\sqrt N)$. For $r\ge1$ the radial kernel $E_1(cr^2/p)/\log p$ is positive, decreasing and bounded by $O_N(e^{-cr^2/(2p)})$. Indeed $E_1(x)=\log(1/x)+O(1)$ as $x\downarrow0$, and $E_1(x)\le e^{-x}/x$ for $x>0$. On a fixed ideal $(n)$ the normalized kernel tends to one. The terms surviving the mean over all $a\equiv1\bmod4$ have $\eta^4=1$. For a primary Gaussian vector $z$ this says $\bar z\equiv u z\bmod p$ with $u\in\mu_4$. For $|z|<p/3$ it forces the same equality over $\mathbf Z[i]$. Diagonal vectors are excluded by $1+i$, and every axis ideal is exactly one $(n)$ with $n>0$ odd. Its weight is $\psi((n))/n^2=\chi_{-4}(n)/n$ and $\chi(n^2)=1$ when $7\nmid n$. The omitted long vectors contribute exponentially little in $p$. Thus the axis contribution $A_{\rm ax}(p)$ tends to the positive number
$$
 2(1+1/7)(1-1/137)L(1,\chi_{-4}).
 \tag{3}
$$
The limit follows by partial summation: the partial sums of $\chi_{-4}$ after deleting multiples of $7,137,p$ are bounded uniformly by inclusion-exclusion, so the axis tail beyond any fixed $M$ is $O_N(1/M)$. For fixed $M$ the normalized kernel tends to one termwise.

Here are the details which retain the faithful characters. For a line $t\in\mathbf P^1(\mathbf F_p)$, write $W_t$ for its entire contribution to (2) divided by $\log p$ and without $\eta^a$. Let $\lambda_t$ be the shortest nonzero length of an integral Gaussian vector reducing into this line. Unique primitive directions give
$$
                    |W_t|\ll_N\lambda_t^{-1}+p^{-1/2}.
 \tag{4}
$$
In fact on the positive rational multiples of a primitive Gaussian ideal $(v)$ the ratio $\psi((nv))/N(nv)$ is $\chi_{-4}(n)\psi((v))/(n|v|^2)$ and the extra twist is the constant $\chi(Nv)$ provided $n$ is coprime to $7$. Partial summation with the uniform character-sum bound and the decreasing normalized kernel gives $O_N(e^{-c|v|^2/(2p)})$ for the inner radial sum. The shortest rational direction contributes $O_N(1/\lambda_t)$. Every independent direction has length at least $p/\lambda_t$ by the lattice determinant, and in a ball of radius $R\ge p/\lambda_t$ there are $O(R^2/p)$ lattice vectors by counting parallel lines in this index-$p$ lattice ($\lambda_t\ll\sqrt p$). Summing the exponential weight divided by $|v|$ on these directions gives $O_N(p^{-1/2})$. This proves (4) with the new Mellin kernel.

Let $M$ be the odd part of $m$. Define $A_d$ as the mean of $\mathbf1_{d\mid a}L'(g_{p,a}\otimes\chi,1)/\log p$ on $a\equiv1\bmod4$, without renormalizing after restriction. For each squarefree $d\mid M$, orthogonality gives
$$
       A_d=d^{-1}\sum_{\eta(t)^{4d}=1}\eta(t)^{a_d}W_t,\qquad
                    a_d\equiv0\bmod d,\quad a_d\equiv1\bmod4.
$$
There are $4d$ terms. On any such subset $\sum\lambda_t^{-1}\ll\sqrt d$, because $\#\{t:\lambda_t\le R\}\ll1+R^2$. Thus $|A_d|\ll_N d^{-1/2}$. For the four axis or diagonal labels the joint contribution equals $A_{\rm ax}(p)/d+O_N(e^{-c'p}/d)$. On all remaining included lines a shortest vector $v$ satisfies $p\mid\bar v^{4d}-v^{4d}\ne0$, hence $|v|\ge(p/2)^{1/(4d)}$. For $X<p\le2X$ and $d\le B=(\log X)^{1/3}$ this gives
$$
 A_d=A_{\rm ax}(p)/d+O_N(e^{-c''(\log X)^{2/3}}+p^{-1/2}).
$$
There are at most $B$ such positive integers. Over all primes $p\equiv3\bmod4$ on this interval, Brun–Titchmarsh and the prime number theorem in fixed progressions bound the average of $\sum_{d\mid M,\ B<d\le\sqrt X}d^{-1/2}$ by $O_\delta(B^{-1/2+\delta})$. Those congruence estimates concern the sum of positive majorants, so remain valid upon restriction to the fixed positive-density subrays split in $K'$. For $d>\sqrt X$ the remaining sum is $O(X^{-1/4}\tau(p+1))$. Thus outside $o(X/\log X)$ primes the tail is at most $(\log\log X)^{-2}$. Möbius inversion yields a faithful mean equal to
$$
      A_{\rm ax}(p)\frac{\varphi(M)}M+
       O_N((\log\log X)^{-2}+B e^{-c''(\log X)^{2/3}}+BX^{-1/2}).
$$
The leading term is positive and dominates by (3) and Mertens' bound. At every such prime at least one faithful $a\equiv1\bmod4$ has nonzero derivative. Summing the dyadic exceptional estimates, separating the integers below $\sqrt X$, preserves the exceptional count $o(X/\log X)$.

## Returning to the specified place and point

Intersect with the relative density-one set on which $L(g_p,1)\ne0$. For a faithful $a\equiv1\bmod4$ the cyclotomic automorphism taking $\zeta_m$ to $\zeta_m^a$ fixes $i$ and takes every coefficient of $g_p$ to the corresponding coefficient of $g_{p,a}$. The character-wise central value nonvanishing is invariant under this coefficient conjugation by the usual rational modular-symbol comparison; thus all the faithful forms in the argument have nonzero untwisted central value.

Put $M_p=Np^2$. For each prime over $2,137,p$ choose one of the two split primes of $K'$ and use exponent $5,2,2$, respectively, to form an ideal $\mathfrak n$ with $\mathcal O_{K'}/\mathfrak n\simeq\mathbf Z/M_p$. Take the Heegner point $x$ represented by $\mathbf C/\mathcal O_{K'}\to\mathbf C/\mathfrak n^{-1}$. The class number of discriminant $-7$ is one, hence $P=[x-\infty]$ is an actual point of $J_0(M_p)(K')$. Gross–Zagier's primitive newform formula (their Theorem (6.3), trivial class character) identifies nonvanishing of $L'(g_{p,a}/K',1)$ with that of the $g_{p,a}$-eigencomponent of $P$ in the Mordell–Weil space over $\mathbf C$. Here
$$
 L'(g_{p,a}/K',1)=L(g_{p,a},1)L'(g_{p,a}\otimes\chi,1)
$$
by coprime quadratic base change and the negative root number. The $-7$ discriminant is odd, prime to $M_p$, and every prime of $M_p$ splits, exactly as required. The same $P$ and oriented ideal serve for every exponent. The newform idempotent acts by algebraic Hecke correspondences with algebraic-number coefficients. Applying the inverse cyclotomic automorphism to the scalar extension of the rational Mordell–Weil vector space, while keeping the point $P$ fixed, takes its $g_{p,a}$ component to its $g_p$ component. Thus nonvanishing for one faithful $a$ proves nonvanishing for the specified $g_p$. Using Gross–Zagier a second time proves (1) without treating the derivative itself as algebraic.

The argument gives analytic order exactly one over $K'$. In particular it supplies a genuine marked Heegner point in the rational newform projection. It gives no saturation of the integral quotient at the single coefficient prime above $p$ where $\bar\rho_{g_p}\simeq E[p]$.

Primary source for the fixed Heegner divisor and its eigencomponents: B. Gross and D. Zagier, *Heegner points and derivatives of L-series*, Theorem (6.3), https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01388809/fulltext.pdf .


## 与原固定伴随及素数集的连接

The untwisted density-one input and the original faithful-character orbit are those of the [canonical companion theorem](R1082-canonical-cm-density-one-nonvanishing.md). The new exponential-integral kernel is checked explicitly above; the original line sieve is applied only after proving its decreasing radial bound and the cancellation on rational multiples. The Brun–Titchmarsh estimate is used on positive majorants, so restriction to the fixed splitting subrays preserves the stated exceptional density.

For the return via the actual divisor, Gross–Zagier [Theorem (6.3), printed p. 230](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01388809/fulltext.pdf) is applied with odd discriminant -7, class number one, and the primitive level Np² newform. All primes of that level split; at 2,137,p the twists agree locally, and at 7 the degree-two Rankin factor is precisely the untwisted local factor. Thus the base-change product used in the proof has the correct bad Euler factors. The chosen oriented ideal and the single point P remain fixed under the scalar-field conjugation of its Hecke eigencomponents.

The resulting nonzero point does not bound the original positive companion component M_eta, or the p-adic index of its own Heegner image. Both are separate integral questions, despite the proved analytic order one on the negative twist.
