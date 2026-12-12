# R2715 — The exact logarithmic power in the mean height of the original angular values on every exterior progression

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-logarithmic-power-in-the-mean-height-of-the-original-angular-values-on-every-exterior-progression.md)。以下保留全部证明正文。

# The exact logarithmic power in the mean height of the original angular values on every exterior progression

Let $q=\pi\bar\pi$, $\pi\equiv1\bmod720\mathcal O_K$, run through the strong split ray for the original coefficient-$225$ table. Prescribe also $q\equiv u\bmod H$ with $(H,30)=(u,H)=1$. For the actual norm-one representative $W_q$ of $Z_q^2$, write $\mathbb E_{X,H,u}$ for the mean on this family in $[X,2X]$, and set $\beta=(2+\sqrt3)/6$. Then
$$
      \frac{X}{(\log X)^{1-\beta}}
          \ll_{H,u}\mathbb E_{X,H,u} h(W_q)
          \ll_{H,u}\frac{X(\log\log X)^\beta}{(\log X)^{1-\beta}}.  \tag{1}
$$
In particular $\log(\mathbb E_{X,H,u} h(W_q)/X)/\log\log X$ tends to $\beta-1$. The upper bound is [the two-character height estimate](../notes/2026-12-12-a-logarithmic-power-saving-in-the-mean-height-of-the-original-angular-product-from-both-five-adic-characters.md). To achieve its logarithmic power in the lower bound we put the coordinate divisible by $\lambda=\sqrt{-3}$ on the **exterior prime side** of the norm equation. The other coordinate then sees the additional cubic character at three. We must show its even projection under conjugation survives, since the norm coefficient sums both primes above a split rational prime.

Put $M=720$, $\mathcal O=\mathbf Z[\mu_3]$. We use $Q_q=\prod b^{w(a,b)}$ over the nonaxial shell $Na+Nb=q$; its height is $3h(W_q)$. The weight is odd under simultaneous conjugation, antisymmetric under exchange, and invariant under either coordinate's six global units.

## An active order-six coefficient in the complementary variable

Let $s=12$ in the case where the quadratic component $F_2$ of the original table occurs on $\lambda\mid a$, and let $s=4\lambda$ otherwise. Write $A=Ns$; its values are $144$ and $48$. In the latter case $F_6$ occurs and the corresponding row $(s,\beta_0)$ has nonzero integer value, by [the first active coefficient, §§1–2](../notes/2026-12-11-the-first-ordinary-logarithmic-coefficient-and-nonvanishing-after-every-finite-difference.md). For old units $x,y\in(\mathcal O/M)^\times$ put
$$
                           g_y(x)=w(x,s y)=-w(s y,x).
$$
We prove that some fixed old unit $y$ has $g_y(x)+g_y(\bar x)$ nonzero as a function of $x$.

If $F_2$ occurs use the stratum $v_\lambda(s)=2$, on which only this component can occur. Take $y=1$ at the old places other than five and $Ny=3\bmod5$. Choose $x$ at the other old places as in the active row for $s=12$ and take $Nx=4\bmod5$. Then $N(s y)=2\bmod5$, so the quaternion old residue has norm one there. The standard four-dimensional representation calculation in §1 of the first active coefficient proves that the local coefficient for $F_2$ is nonzero on **both** norm fibers $N(s y)=2,4\bmod5$. At the other places and in the fixed output evaluations nonvanishing is supplied by the same active row. Thus the complex component is nonzero. Rotating $x$ by a deepest norm-one cubic unit at three multiplies it by a primitive cube root, by [the angular transformation law](../notes/2026-12-11-two-angular-characters-of-the-entire-ordinary-table-and-its-exact-possible-valuation-strata.md). At least one such rotation gives a nonzero imaginary coordinate $g_y(x)$. On the other hand $\theta_2(\bar y/y)=-1$: at five this quadratic value is the Legendre symbol of $Ny$, and all other components of $y$ were one. Hence $g_{\bar y}(x)=-g_y(x)$ on this stratum. Since $\bar s=\pm s$, simultaneous conjugation gives $g_y(\bar x)=-g_{\bar y}(x)=g_y(x)$. This proves the assertion here.

If $F_2$ is absent, the joint function $(x,y)\mapsto g_y(x)$ is nonzero by the active row with $s=4\lambda$. Its two possible frequency pairs for rotations of $x,y$ are
$$
                    (\theta_6\Omega,\theta_6),\qquad
                    ((\theta_6\Omega)^{-1},\theta_6^{-1}).
$$
The two $y$ frequencies are distinct. If the even projection vanished for every $y$, the joint function would be odd in $x$ under conjugation. Project onto any nonzero one of its $y$ frequencies; this operation commutes with conjugation of $x$. Its $x$ frequency is now a single character nontrivial of order three on the last norm-one group at three. Conjugating $x$ inverts that frequency, since conjugation inverts each norm-one rotation. A function odd under conjugation with this single frequency must be zero. This contradiction proves the assertion in the second case.

Fix a resulting $y$ and, for $(n,M)=1$, form
$$
                         T_y(n)=6\sum_{Nx=n} g_y(x).
$$
In this formula the finite function is evaluated at the residue of $x$. The finite Fourier expansion gives a sum of $r_\chi(n)=\sum_{N\mathfrak a=n}\chi(\mathfrak a)$ over ray class characters, as in [the square-root logarithmic lower bound](../notes/2026-12-12-a-square-root-logarithmic-lower-bound-for-the-mean-height-of-the-original-angular-values-in-every-exterior-progression.md). At least one coefficient remains after merging $\chi$ with $\chi^c$: this is exactly nonvanishing of the just-proved even projection, by finite character orthogonality. Every remaining $\chi/\chi^c$ has order six. In fact the $x$ angular frequency is $\theta_j\Omega$ or its inverse; on the unramified norm-one group at five it has order $j=2$ or $6$, and on the last norm-one quotient at three it has order three. Both are attained by $v/\bar v$ for old unit arguments $v$: at five this is finite-field Hilbert 90, and on the order-three principal-unit quotient at three conjugation is inversion, so squaring gives all elements. The character has order dividing six on all rotations. This proves the order claim including $j=2$. Finally the support condition is $n+A Ny\equiv1\bmod M$ whenever $T_y(n)\ne0$.

## Isolating the whole oriented valuation at a fixed cofactor

Seek primes with
$$
                       q=A\ell+n,\qquad 0<n<X/(2(A+1)),
                       \qquad X<q\le2X,
$$
where one prime over $\ell$ has generator $\rho\equiv y\bmod M$. Then $q/(A+1)<\ell<q/A$ and $\ell^2>q$ for large $X$. For each $1\le j<A$ choose a different inert prime $s_j>A$ outside all old and progression primes, and require $v_{s_j}(q-j\ell)=1$. The resulting $q-j\ell$ cannot be an Eisenstein norm. Thus among the multiples $j\ell$ only $A\ell$ is a possible norm for the coordinate $b$ in $v_{(\rho)}Q_q$. Since every element of norm $A$ is an associate of $s$, the $b$ divisible by $\rho$ are precisely $\varepsilon s\rho$, $\varepsilon\in\mu_6$. We obtain the **full** marked valuation
$$
                               v_{(\rho)}Q_q=T_y(n).                \tag{2}
$$

We verify that the extra obstructions are compatible with the binary counting for all active $n$ prime to the $s_j$ and divisible by each prime of $H$. At $s_j$, set $\ell\equiv-n/(A-j)\bmod s_j$, a unit, then lift modulo $s_j^2$ so that $(A-j)\ell+n$ has valuation exactly one. The induced $q$ class is a unit since $q\equiv j\ell\bmod s_j$. At the primes dividing $H$, $A$ is a unit, so lift the given class $u$ for $q$ and set $\ell=(q-n)/A$ there; this is a unit as required. At $2,3,5$ choose the norm of a lift of $y$ for $\ell$ to any needed abelian conductor precision, and set $q=n+A\ell$. This is $1\bmod M$ at the old powers by the support condition. Every lift of that residue is available as the norm of an element congruent to one modulo the corresponding part of $M$: use the residue trace on unramified principal units at two and five, and squaring rational principal units at three. Enlarging the local ray modulus and using a prime in the enlarged ray then checks compatibility on the maximal abelian subfield. In particular no division by $A$ at an old prime is needed.

Chinese remaindering gives the necessary finite cyclotomic residues together with the old ray Frobenius data. Coprime exterior cyclotomic fields intersect the old ray field trivially over $\mathbf Q$. Only finitely many choices of classes are used as $n$ varies. At other sieve primes the coefficients $1,-A$ are units and the binary factors are at least $1-(v-1)^{-2}$. Hence the singular factors in [Kane's binary Chebotarev theorem, Theorem 2](https://cseweb.ucsd.edu/~dakane/chebGold.pdf) have a uniform positive lower bound. Apply it to $q-A\ell=n$ at the two cutoffs $2X,X$, whose archimedean lengths differ by $X/A$. For all but $O_B(X/\log^B X)$ shifts $n$ in the specified interval, every active, locally allowed shift gives $\gg X/\log^2 X$ actual prime pairs in (2). Here one takes the union of the exceptional sets over the finitely many choices of residue data.

To finish, use the fixed Hecke translations (5) and the harmonic lower bound (6) of the square-root logarithmic lower bound with this $T_y$. To arrange divisibility by the primes of $H$, first multiply the argument by the fixed power $L$ of $\operatorname{rad}(H)$ there, preserving all active constituents. Choose the translating primes and the variable integers prime to the $s_j$ as well as the previous finite set. The fixed multiples $L b m$ from the translation inequality all lie in the required interval for $m\in[cX,2cX]$ with $c>0$ sufficiently small. Every constituent has harmonic exponent $\beta$. Kane's exceptions at the finitely many translates have negligible $|r_\chi(m)|$-mass by the divisor second moment. For fixed $q,\ell$ the shift $n=q-A\ell$ is determined, so the translation sum overcounts by at most the finite number of translates. Multiplying (2) by $\tfrac12\log\ell$, summing, and dividing by the $\asymp_{H,u}X/\log X$ base primes gives the lower bound of (1).

The exponent in (1) is obtained from the original two-variable theta weights with their full signed valuations. Its equality on every prescribed exterior progression does not yet give a lower bound on the orders of the reductions at their own primes.
