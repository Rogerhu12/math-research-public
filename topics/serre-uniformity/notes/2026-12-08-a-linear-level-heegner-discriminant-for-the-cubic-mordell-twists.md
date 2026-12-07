# A linear-level Heegner discriminant for the cubic Mordell twists

Let $b$ be a nonzero cube-free integer, $A=A_b:y^2=x^3+b^2$, $N=\operatorname{cond}(A)$, and $R=\prod_{q\ge5,\ q\mid b}q$. At analytic rank one, the newform $f$ of this very curve admits a negative fundamental discriminant $D$ with
$$
 (D,2N)=1,\quad (D/q)=1\ (q\mid N),\quad L(A^D,1)\ne0,\quad
 |D|\ll N\prod_{q\mid N}(1+q^{-1}) .                         \tag{1}
$$
The implied constant is absolute for the whole family. The sign at 2 in (1) means that 2 splits if $2\mid N$. The proof below in fact treats $2$ as split whenever $2\mid N$. No bound for a first nonzero fundamental Fourier coefficient for a general half-integral-weight form is required.

**Selecting a component for the original $f$.** Use the weight-two, index-$N$ Jacobi cusp eigenform of Gross–Kohnen–Zagier (GKZ), Theorem C. Their plus space on the elliptic side is the Fricke $W_N=+1$ subspace; the sign of the functional equation of our rank-one $f$ gives exactly this eigenvalue. No squarefreeness assumption on $N$ occurs. Their theorem on p. 503 and its proof on pp. 557–558 give at least one negative discriminant $D_*$ coprime to $2N$ and one $r_*$, $D_*\equiv r_*^2\bmod4N$, with nonzero coefficient $c(D_*,r_*)$ for this eigenform. This step permits $D_*$ of arbitrary size. We use their theta decomposition with coefficient vector
$$
 h_r(z)=\sum_{d>0,\ -d\equiv r^2\ (4N)}c(-d,r)e^{2\pi i d z/(4N)}
                     \qquad(r\in\mathbb Z/(2N)).
$$
The coefficients use discriminant notation. This is a vector-valued cusp form of weight $3/2$, for the dual Weil representation of $(\mathbb Z/(2N),Q(r)=r^2/(4N))$. Its two basic matrices are a quadratic phase for the upper unipotent and a discrete Fourier transform for $S$; taking the dual only conjugates their phases.

Put $L=4N$. At every $q\ge5$ dividing $N$ we have $v_q N=2$: these are precisely $q\mid b$, the discriminant valuation is 4 or 8, and the tame potentially good, additive representation has conductor two. The powers of 2 and 3 in $L$ are absolutely bounded. Put $L_s=2^{v_2 L}3^{v_3 L}$ and
$$
  M=2^{v_2(2N)}3^{v_3(2N)}\prod_{q\ge5,\ q\mid N}q.
$$
For a multiplicative character $\xi$ modulo $M$, extended by zero on nonunits, consider
$$
      H_\xi(z)=\sum_{r\bmod2N}\xi(r)\,h_r(Lz).                \tag{2}
$$
For fixed $D_*$, a root $r$ of $r^2\equiv D_*\bmod4N$ with $r\equiv r_*\bmod M$ satisfies $r\equiv r_*\bmod2N$. At a large $q$ this follows because $q\mid r-r_*$ and $q\nmid r+r_*$, so $q^2\mid r-r_*$. At 2 and 3 the entire modulus of the index has already been imposed. Writing the indicator of the single unit residue $r_*\bmod M$ as a sum of characters shows that some $H_\xi$ has a nonzero coefficient at $|D_*|$. Fix this $\xi$. Every coefficient of (2) is a sum over primitive indices only. A nonzero coefficient at $d$ therefore ensures that $(-d,2N)=1$ and that $-d$ is an actual square modulo $4N$.

**The level of (2).** The line of the coefficient vector $v=(\xi(r))_r$ is stable, up to a root of unity, under the action relevant to $\Gamma_0(L L_s)$ in (2). Here are the matrices, including at the high powers in the level. For $\gamma=\bigl(\begin{smallmatrix}a&b'\\c&d'\end{smallmatrix}\bigr)$ in this subgroup, passing from $z$ to $Lz$ replaces the matrix by
$$
       \gamma'=\begin{pmatrix}a&Lb'\\ c/L&d'\end{pmatrix}\in{\rm SL}_2(\mathbb Z).
$$
Modulo $L$ its top right entry vanishes and $a,d'$ are units. Write its reduction as the product of the lower unipotent with parameter $u=(c/L)a^{-1}\bmod L$ and $\operatorname{diag}(a,a^{-1})$. Since $c/L$ is zero mod $L_s$, so is $u$. Strömberg's Lemma 5.12 gives scalar action on the principal congruence subgroup and permutation of indices times one finite-order scalar for a lift of this diagonal, including in odd signature. Multiplication by a unit acts on the line of $v$ by the character $\xi$ or its inverse. It remains to check the lower unipotent, which is $S T^{-u}S^{-1}$. The finite Fourier transform of $v$ at a $q^2$ factor is supported on $q\mathbb Z/q^2$, because $v$ is invariant under every translation by $q$ in this local index. CRT gives the same support assertion for the full transform at every $q\ge5\mid N$. For such a Fourier index $x$ the $q$-primary part of $Q(x)$ is zero in $\mathbb Q/\mathbb Z$. At 2 and 3 the factor $u$ kills the entire remaining level. Consequently $e(uQ(x))=1$ on the Fourier support, proving the assertion for the lower unipotent. This calculation works on the coefficient covector as well, by unitarity and complex conjugation. The half-integral multiplier and the lift of $\gamma'$ introduce only finite-order scalars.

All $h_r$ are cusp forms, and dilation by $L$ transports rational cusps to rational cusps. Thus (2) is holomorphic at every cusp of $\Gamma_0(L L_s)$. It has integral Fourier exponents and width one at infinity. If desired, take a single power clearing the metaplectic multiplier and the finite character of the fixed line, apply the ordinary valence formula, and divide by the same power; its order plays no role. The first nonzero exponent $d$ satisfies
$$
 d\le \frac{3/2}{12}\,[{\rm SL}_2(\mathbb Z):\Gamma_0(L L_s)]
        \ll N\prod_{q\mid N}(1+q^{-1}).
$$
For some primitive $r$ we have $c(-d,r)\ne0$. Write $-d=D m^2$, with $D$ fundamental. Then $(Dm,2N)=1$ and $r_0=r/m\bmod2N$ gives $D\equiv r_0^2\bmod4N$. The Jacobi Hecke recursion at primes dividing $m$ relates $c(Dm^2,mr_0)$ to $c(D,r_0)$ with no other primitive seed: the coefficient of the largest conductor in $T_m$ is one, and the lower terms have the same seed with proper-divisor conductor. This is the recursion on p. 558 of GKZ, following (2). Thus $c(D,r_0)\ne0$. For this fundamental $D$ the height identity on pp. 557–558, or (8) on p. 502, yields $L(A^D,1)\ne0$. This proves (1), including the local splitting and the bound for the original weight-two form.

**The simultaneous period and Manin estimates.** Let $c_\phi$ be the differential coefficient of the optimal map followed by a minimal-degree isogeny to $A$, and let $\|\omega_A\|^2$ be the complex covolume of a minimal differential as in the preceding small-discriminant note. Write $R_1=\prod_{q\ge5,\ v_qb=1,\ q\equiv1\bmod3}q$ and $B_0=|b|$. Then
$$
        c_\phi\ll R_1,\qquad
        c_\phi^2\|\omega_A\|^{-2}\ll R_1^2 B_0^{2/3}
                             \ll (2R)^{8/3}.                    \tag{3}
$$
To see the support restriction, for $q>163$ the optimal curve and $A$ are related by a rational isogeny of degree prime to $q$. On their Néron models its pullback of minimal differentials is a unit, since the isogeny and its dual compose to multiplication by a unit. The same is true after a common finite extension over which both curves have good reduction. Comparing the two changes of differential, or the two valuations of their minimal discriminants by the formula for a change of variables, gives the same minimal discriminant valuation over $\mathbb Q_q$. The model of $A_b$ is minimal at $q$ and has type IV at $v_qb=1$ and IV* at $v_qb=2$. It has potentially ordinary reduction precisely when $q\equiv1\bmod3$. Edixhoven, Theorem 3, allows a large prime divisor of the optimal Manin constant only in potentially ordinary types II, III, IV, and Proposition 9 bounds its valuation by one. The finitely many primes $11\le q\le163$ have uniformly bounded valuations by the same results; the bounds at $2,3,5,7$ for this varying CM family are proved from Pastén §10 in the preceding note. The final isogeny has bounded degree. The integral Mordell model gives $\|\omega_A\|^{-2}\ll B_0^{2/3}$ and $v_2b,v_3b\le2$. Each prime entering $R_1$ contributes at most $q^{2+2/3}$ to (3); a prime with $v_qb=2$ contributes only $q^{4/3}$.

For every original inert exceptional prime $p>37$ the Heegner-index bound of the preceding note, with precisely its actual $A_b$ and $p$-primary group, now gives
$$
 \#\Sha(A/\mathbb Q)[p^\infty]\operatorname{Reg}(A/\mathbb Q)
 \ll_\epsilon R_1^2 B_0^{2/3}(2R)^{7/3+\epsilon}
 \ll_\epsilon (2R)^{5+\epsilon}.                               \tag{4}
$$
Indeed its equation (5) retains $|D|^{1/2}|L'(A,1)L(A^D,1)|$, and the fixed-angle Weyl bounds give $(2R)^{2/3+\epsilon}|D|^{5/6+\epsilon}$ for this product with the initial $|D|^{1/2}$ included. Apply (1) and $N\ll(2R)^2$. With convexity alone the resulting exponent on $2R$ in (4) is $17/3+\epsilon$. Thus for the paired original Selmer classes, in the negative-sign cases where the descent in R2112 proves analytic rank one, $1+t<c_1p^{h/2}$ and $R\le p^{2/5-\epsilon}$ exclude the original point for sufficiently large $p$. If $R_1=1$ the last exponent in (4) is $11/3+\epsilon$, and $R\le p^{6/11-\epsilon}$ suffices. Square order for the nontrivial $p$-primary Sha subgroup and the independent regulator lower bound are the same as in R2112. The auxiliary character and Heegner field in (1) are used only to bound the same specified Mordell group.

Primary references: Gross–Kohnen–Zagier, *Heegner points and derivatives of L-series II*, Math. Ann. 278 (1987), Theorem C, pp. 502–503 and 557–558; [published paper](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01458081/fulltext.pdf). The exact projective action for diagonal and congruence matrices is Strömberg, *Weil representations associated to finite quadratic modules*, Math. Z. 275 (2013), Lemmas 5.12–5.13 in the [author's version](https://arxiv.org/pdf/1108.0202). For (3) use Edixhoven's [published text](https://pub.math.leidenuniv.nl/~edixhovensj/public_html_rennes/publications/texel.ps.gz), Theorem 3 and Proposition 9, and Pastén, [Section 10](https://www.mat.uc.cl/~hector.pasten/preprints/ShABC.pdf).
