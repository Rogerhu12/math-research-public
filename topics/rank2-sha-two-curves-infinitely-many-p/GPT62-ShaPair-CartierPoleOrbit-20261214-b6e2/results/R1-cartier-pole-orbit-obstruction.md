# R1 — Frobenius pole-orbit obstruction for the original high Bernoulli rows

2026-12-14. Intermediate theorem on the actual fixed high rows, not G1 or G2. This is a restriction on a possible rational realization of the original high forms at all eligible ordinary primes.

## 1. Inputs and statements

Retain the original even Robert functions $f_d=\sum A_{d,n}z^n$, $d=137,219$, native parameter $t=-x/y$ on $E_1:y^2=x^3-x$, and invariant differential $\omega=dz$. The actual fixed series of BernoulliNative R1 (85fc93d00d3bb2cdf7e13ab6965b222cabb84bd9) are
$$U_{j,d}(z)=\sum_{n\ge2}A_{d,n}(B_n/n)^jz^n,\qquad \eta_{j,d}=d(U_{j,d}(z(t))).$$
Use the original ordinary R32 arithmetic input and CartierBernoulli R1 (3c2bccea5ae5ee9a099b4a509ee12f7e46dc259e). At an eligible ordinary place over $p$ where both original usual primary groups are infinite, the four forms for $j=3,4$, $d=137,219$, are integral and have the exact chains
$$\bar\eta_{j,d}=\sum_{a\ge0}\binom{a+j-1}{j-1}S^a u_{j,d},\quad S(g\omega)=g([p](t))\omega,\quad Cu_{j,d}=0,\quad CS=1.$$
Here $u_{j,d}$ is the actual centered exact differential modulo $p$ of the cited result, and its jets below degree $p$ relative to $\omega$ equal those of $\bar\eta_{j,d}$. Work over the algebraic closure of the residue field; all exceptions are fixed unless explicitly stated. The relative linear Cartier $C_0$ selects $c_{pn-1}$ from $\sum c_i t^i dt$ as the coefficient of $t^{n-1}dt$.

**Theorem.** There is a fixed integer $H$ such that outside a fixed finite set, for eligible ordinary $p>H+4$ with the above actual input:

(i) A nonzero constant-coefficient combination $F=\sum_{j=3,4;d} c_{j,d}\bar\eta_{j,d}$, if it is the germ of a rational differential on $E_1$, has a geometric pole with nonzero residue whose absolute Frobenius orbit length is divisible by $p$. Over a coefficient residue field $\mathbf F_{p^f}$ with $p\nmid f$, it must therefore have a closed point of degree divisible by $p$, so its polar divisor has degree at least $p$.

(ii) Let $\alpha$ be any rational differential regular at O, of pole orders at most $D\ge1$, whose poles with nonzero residues all have absolute Frobenius orbit lengths prime to $p$. Let $A$ be the Frobenius closure of the nonzero-residue support. Write $r_0=\lceil\log_p D\rceil$ and $L_A(T)=\operatorname{lcm}_{o\subset A}(T^{|o|}-1)$ over the Frobenius orbits (empty lcm 1); set $e=1+\deg L_A$. For any nonzero $F$ as above, $F-\alpha$ cannot vanish to order at least $p^{r_0+e+3}(H+1)$ in the $dt$-coefficient. The constant $H$ is independent of $p,D,A$ and the coefficients of $\alpha$.

(iii) For the actual native mixed jet matrix of CartierRationalWindow R1, a uniform cutoff $L=O(mp^4)$ gives unit maximal-minor content at every eligible $p$ (not just macroscopic prime windows), with fixed implied constant; $L=O(mp)$ suffices if the minimal $r$ with $p^r\ge2m$ avoids $-1,-2,-3\bmod p$. These bounds do not control a fixed archimedean-small minor.

## 2. Exact iterated Cartier jets

Write $[p](t)=v(t^p)$, where the formal Verschiebung $v$ is over $\mathbf F_p$ and $\lambda=v'(0)\in\mathbf F_p^\times$. Write $C_0\omega=h\omega$ with $h\in\mathbf F_p^\times$. Put $A_v(g\omega)=g(v(t))\omega$. The normalized Cartier of CartierBernoulli is $C=h^{-1}A_v^{-1}C_0$. The maps $C_0,A_v$ commute: $v^*(g\omega)=\lambda A_v(g\omega)$, and relative Cartier commutes with the pullback by a separable morphism over $\mathbf F_p$ by naturality for the relative Frobenius square (equivalently with a formal change of parameter over $\mathbf F_p$). The factor $\lambda$ is constant and $C_0$ is linear. Thus $C,A_v$ commute, and from the chain, $Cu=0,CS=1$,
$$C^r\bar\eta_{j,d}=\sum_{a\ge0}\binom{a+r+j-1}{j-1}S^a u_{j,d},\qquad C_0^r=h^r A_v^r C^r.$$
The first identity discards exactly the terms with original index below $r$ and shifts the remaining terms; it holds for all $r\ge0$.

For any fixed $H<p-2$, the low invariant logarithm jet is integral by integrating $\omega$ (denominators through $H+1$ are units). From $v^*\omega=\lambda\omega$ we get $z(v(t))=\lambda z(t)\bmod t^{H+1}$ by differentiation and zero constant; iterating gives $z(v^r(t))=\lambda^r z(t)$ to this same precision for every $r$. In the chain, terms with $a\ge1$ have order at least $p$ since $u$ is centered. Consequently, for every $r\ge0$ and $0\le n\le H$,
$$[z^n](C_0^r\bar\eta_{j,d}/\omega)=(h\lambda^n)^r\binom{r+j-1}{j-1}a_{j,d,n},\tag{1}$$
where $a_{j,d,n}=[z^n]U'_{j,d}(z)$ reduced at the place. Only finite logarithm jets are used.

The four characteristic-zero series $U'_{j,d}$ are independent by the actual disjoint simple-pole sets and factorial Bernoulli asymptotic proved in BernoulliNative R1 and CartierRationalWindow R1 §3. Thus some fixed finite jet has rank four. Take $H$ containing it, exclude the finitely many primes dividing the denominator or numerator norm of its nonzero determinant, and enlarge $H$ later if needed. For any nonzero $c$ there is some $n\le H$ with at least one nonzero $b_{j,n}=\sum_d c_{j,d}a_{j,d,n}$. At this $n$ the polynomial
$$P_n(R)=b_{3,n}\binom{R+2}{2}+b_{4,n}\binom{R+3}{3}$$
has degree 2 or 3, since $p>3$. Equation (1) gives the actual sequence $[z^n](C_0^rF/\omega)=\gamma_n^rP_n(r)$, $\gamma_n=h\lambda^n\ne0$.

## 3. Rational residue module

For a rational differential with pole orders at most $D$, $C_0^{r_0}$ has at most simple poles: selection in a Laurent parameter gives the upper order $\lfloor(D-1)/p^{r_0}\rfloor+1=1$. The relative linear Cartier sends the residue at a geometric point $P$ to the same coefficient at $P^{(p)}$ (apply selection at the source Laurent parameter and its parameter on the relative Frobenius twist). No new poles arise away from these Frobenius images. A zero-residue pole cannot survive once the order is at most one. This is relative Cartier, not absolute semilinear Cartier.

On the rational simple-pole space with support in $A$, the residue map to $\overline{\mathbf F}_p^A$ has kernel the one-dimensional space of regular differentials, spanned by $\omega$. Cartier permutes the residue coordinates by Frobenius, so $L_A(C_0)$ maps the simple-pole space into the regular differentials. Since $C_0\omega=h\omega$,
$$P(C_0) C_0^{r_0}\alpha=0,\qquad P(T)=(T-h)L_A(T).\tag{2}$$
All $T^{|o|}-1$ are squarefree because $p\nmid |o|$; their lcm is squarefree. Thus every root of $P$ has multiplicity at most two. This includes the possible nonsplit extension by the regular differential even if $h$ already belongs to the residue spectrum.

## 4. Compare actual sequences and finite contacts

If $F=\alpha$ as germs, equations (1),(2) give for all $r\ge r_0$
$$0=\gamma_n^r\,P(\gamma_n E)P_n(r),\qquad E:q(R)\mapsto q(R+1).$$
Indeed a term $C_0^{r+s}$ shifts $r$ to $r+s$ and multiplies by $\gamma_n^s$. On polynomials of degree at most three, $E-1$ lowers degree by one, with nonzero leading coefficient for each positive degree since $p>3$. Let $b$ be the multiplicity of $\gamma_n$ as a root of $P$, $0\le b\le2$. The factorization of $P(\gamma_n E)$ is $(E-1)^b$ times an invertible commuting operator: the other polynomial factor is nonzero at $E=1$, and $E-1$ is nilpotent on this space. Its kernel is precisely the polynomials of degree less than $b$ (zero kernel for $b=0$). Hence $P(\gamma_n E)P_n$ is nonzero and has degree at most three. Four consecutive values cannot all vanish since $p>3$. Contradiction. This proves (i) for arbitrary rational pole supports, not only the fixed original poles. For a differential over $\mathbf F_{p^f}$ an absolute orbit of length $\ell$ has orbit length $\ell/\gcd(\ell,f)$ under $p^f$-Frobenius. If $p\mid\ell$ and $p\nmid f$ the latter is divisible by $p$. Residue nonvanishing is preserved by coefficient-field conjugation. This gives the stated polar-degree lower bound.

For (ii), if the difference vanishes to order $N$ in its $dt$-coefficient, the output jets through $H$ of $C_0^s$ agree whenever $N\ge p^s(H+1)$, because only coefficients up through $p^s(H+1)-1$ are read. Dividing by $\omega$ and changing to the finite $z$ jet preserve this agreement. Taking $s$ through $r_0+e+3$ permits the calculation above for $r=r_0,r_0+1,r_0+2,r_0+3$, with (2) still giving zero on the rational side. The same four-value contradiction proves the contact estimate.

## 5. Uniform fixed-support mixed lattice

Use the actual matrix of CartierRationalWindow R1 (9c2fb64890ebe1ebe660ce680b4c613c10dbc54d), with
$$B_s=[u^{2s+1}]f_{137}(P+U(u)),\quad F_s=Q(X)^m tB_s,\quad G_a=Q(X)^m tDV_a,\quad X=1/x.$$
The $m$ base columns $F_s$ are complete polynomials of degree at most $Cm$, and PrimitiveKernel R1 (7e5a7a2f95d54d03b60e21e96abab326fc940e71) gives primitive Laurent tests with unit base determinant. The base forms have poles of order at most $2m$ on the fixed Galois-stable set $A_0$. For every $r$ with $p^r\ge2m$, their $C_0^r$ images lie in the reduction of the one fixed simple-pole space $H^0(E_1,\Omega^1(\sum_{P\in A_0}P))$. This uses the same pole and reduction argument as CartierRationalWindow R1 §2. Its §3 uniform separation via finite Laurent-polynomial Bezout identity supplies a fixed jet bound $H'$ separating the four series $U'_{j,d}(\Lambda z)$ from this rational space for every $\Lambda\ne0$ over the residue field, outside fixed exceptions. Enlarge $H$ to include $H'$.

Let $r_*=\lceil\log_p(2m)\rceil$. Among $r_*,r_*+1,r_*+2,r_*+3$ choose $r$ avoiding $-1,-2,-3\bmod p$ (possible for $p>3$). Both binomial scalars in (1) are then nonzero. By the uniform separation with $\Lambda=\lambda^r$, the low jets of the actual high $C_0^r$ forms are independent modulo the fixed simple-pole space. The integral finite-jet map $H_0(X)\mapsto H_0(X(t))\omega/(tQ(X(t))^m)$ takes complete base columns to $B_s\omega$ and the truncated high columns to their high forms up to order at least $2L+1$. For $L\ge Cm,\ 2L\ge p^r(H+1)$, the Cartier quotient tests thus factor through the same finite jet, kill the base, and separate all high columns. Combining with the primitive Laurent tests and applying Cauchy–Binet gives $I_{m+4}(J_{m,L})=\mathcal O_p$. Since $p^{r_*}<2mp$ and $r\le r_*+3$, a fixed multiple of $mp^4$ suffices. If $r_*$ avoids the bad residues one can take $r=r_*$ and a fixed multiple of $mp$. No finite exceptional set depends on $r_*,p,m$. More generally if $p^r\ge\varepsilon m$ and both binomial scalars are nonzero, the same proof with the bounded-pole space of CartierRationalWindow R1 gives a cutoff linear in $p^r+m$ with constants depending only on fixed $\varepsilon$. This includes all fixed power-scale windows.

## 6. Scope and missing step

The necessary pole-orbit restriction rules out a rational realization of any nonzero actual high combination over the fixed coefficient field with uniformly bounded polar degree at infinitely many growing eligible primes. But the original R32 arithmetic input gives integrality and the actual Cartier chains, **not** such a rational realization or a bound on its polar support. The mixed-lattice cutoff may be superlinear in $m$ for growing $p$ and gives no estimate of the valuation of the same archimedean-small minor. No new successful research prime is obtained. Both original goals remain open.

Sources: original R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f); BernoulliNative R1, CartierBernoulli R1, PrimitiveKernel R1 and CartierRationalWindow R1 at the commits specified above. The original arithmetic comparison is inherited, not independently reproved. No new external unverified theorem is used.
