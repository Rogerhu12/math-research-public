# R4511 — A product of two fixed Artin theta series at one wild Dirichlet character recovers the entire Fermat digit in weight two

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-product-of-two-fixed-artin-theta-series-at-one-wild-dirichlet-character-recovers-the-entire-fermat-digit-in-weight-two.md)。以下保留全部证明正文。

# A product of two fixed Artin theta series at one wild Dirichlet character recovers the entire Fermat digit in weight two

Fix $q=19$ or $37$, let $K=\mathbf Q(\sqrt{-3})$, and take a sufficiently large inert prime $p$. Put $\varpi=\zeta_p-1$ and let $\eta$ be the primitive Dirichlet character of conductor $p^2$ defined by
$$
 \eta(u)=\zeta_p^{Q_p(u)},\qquad Q_p(u)=(u^{p-1}-1)/p\bmod p.
$$
It is even, and on $1+px$ its exponent is $-x$. Write $U_r$ for extraction of every $r$th Fourier coefficient. There is an explicit characteristic-zero cusp form
$$
 {\cal H}_{q,\eta}\in S_2(\Gamma_0(3^5 q p^2),\eta^2),\qquad
 {\cal H}_{q,\eta}/\varpi\equiv -u_p(U_{q,p}/p)\,f_0\pmod{\varpi}.       \tag{1}
$$
Here $f_0$ is the normalized conductor-$27$ elliptic form, $U_{q,p}$ the signed original first orbit of the Fermat cubic, and $u_p$ the common unit of the [two-shell calculation](../notes/2026-12-14-two-primitive-quaternion-norm-shells-read-the-original-fermat-first-digit-through-the-ramified-quadratic-hecke-block.md). The congruence is coefficientwise in the Fourier lattice over $\mathbf Z_p[\zeta_p]$. Only the two fixed dihedral Artin theta series of conductor $3q$ and a Dirichlet twist enter the construction.

## The two additive convolutions at the old prime

Fix $q=\mathfrak q\bar{\mathfrak q}$ and let $a_+$ denote the image at $\mathfrak q$. Take a cubic character $\chi$ of $\mathbf F_q^\times$ and extend it by zero. Since $18\mid q-1$, $\chi$ kills the six Eisenstein units. For $E=\chi,\bar\chi$ put
$$
 \vartheta_E(z)=\frac16\sum_{a\in{\cal O}_K} E(a_+)\,e^{2\pi iNa z}.
$$
Class number one identifies this with the normalized weight-one Hecke theta series of the primitive ray character $\xi_E((a))=E(a_+)$. Its conductor is $|\operatorname{disc}K|N\mathfrak q=3q$, its nebentype is $\epsilon_K E$, and its induction is cuspidal since the two conjugate characters have different conductors. For a series $F$ let $F^{9\mid}$ keep only the terms whose index is divisible by $9$. On each $\vartheta_E\otimes\eta^j$ this is a scalar times the substitution $z\mapsto9z$: divisibility $9\mid Na$ is equivalent to $a\in3{\cal O}_K$. The scalar is $E(3)\eta^j(9)$. For $j=0$ the twist always means the original series. Set
$$
 B(F,H)=-\tfrac12 FH+\tfrac32(F^{9\mid}H+FH^{9\mid}),\qquad
 P_{\eta,j}=\tfrac12\sum_{E=\chi,\bar\chi}
       B(\vartheta_{\bar E}\otimes\eta^j,\vartheta_E\otimes\eta^{1-j}).
$$
Write $\Pi_1$ for the filter retaining indices $n\equiv1\bmod3$. Define
$$
             {\cal H}_{q,\eta}=\Pi_1 U_p^2(U_q+\eta(q))P_{\eta,j}.        \tag{2}
$$
Every $j\in\mathbf Z/p$ gives precisely the same form. Its coefficients belong to $\mathbf Z[1/2,\zeta_p]$. Before applying $U_p^2$ the $p$-part of the level divides $p^4$ by Dirichlet twisting. The old $3$-part divides $3^5$: the dilation costs at most $9$ and the final filter is the half-sum of the trivial and quadratic Dirichlet twists modulo three, with both characters extended by zero. The remaining old prime has level exponent one. The common character of all products in (2) is $\eta^2$.

We check equality on every coefficient, including multiples of $q$. Write $\beta=a+bJ$, $A=Na$, $B=Nb$, and use the [full signed shell](../notes/2026-12-14-a-single-integral-weight-twice-the-prime-zonal-theta-series-has-the-full-original-fermat-form-as-its-katz-derivative.md). For $n\equiv1\bmod3$ we claim
$$
              a_n({\cal H}_{q,\eta})=S^*_{q,p^2n}(\eta(A)).              \tag{3}
$$
In the split matrix at $q$ the upper row is $(a_+,b_+)$ and the lower row is $(-b_-,a_-)$. A fixed choice of the scalar for $J$ gives this convention. On $A+B=qp^2n$ the determinant vanishes mod $q$. If the upper entries are both units their quotient gives the kernel slope up to sign or inversion, with the same real cubic weight. The product of the two normalized theta sums contributes $1/36$ per raw pair. The half-trace gives exactly $1$ and $-1/2$ on cubes and noncubes. At $3$ the total norm is $1\bmod3$, so the actual old scalar is $-1/2+3(1_{9\mid A}+1_{9\mid B})/2$ by the [old local computation](../notes/2026-12-14-the-first-unprojected-coefficients-of-the-two-original-fermat-rows-are-the-logarithms-of-two-explicit-independent-rational-numbers.md). At $p$ both entries are units or both are divisible by $p$, by inertness. At least one twist is nontrivial and removes every imprimitive pair. On primitive pairs $\eta(A)=\eta(B)$ since $A+B=0\bmod p^2$ and $\eta(-1)=1$. This proves independence of the two exponents on this patch.

The upper-unit contribution is exactly the $U_q$ term. The missing off-axis rank-one matrices have zero upper row and invertible lower entries. Left $J$ exchanges them with the disjoint upper-unit, lower-zero subset of the first patch. It exchanges $A,B$ and preserves the real cubic weight, old scalar and twist. In that subset both entries are divisible by $\bar{\mathfrak q}$ and their upper components are units. Dividing both by a generator of $\bar{\mathfrak q}$ divides the total norm by $q$, leaves the upper ratio unchanged, preserves the two $9$-divisibilities and supplies the factor $\eta(q)$. Conversely all upper-unit pairs at the divided norm occur this way. An upper row with exactly one nonzero coordinate has axis kernel and carries zero weight; the zero matrix also has zero weight. This proves (3), with no primitivity condition at $q$. It proves the independence in (2) on all surviving indices.

## Removing the two excess levels at the study prime

Decompose in characteristic zero into classical newforms and their degeneracies. Since the nebentype is primitive at $p^2$, the new $p$-exponent $d$ is $2,3$ or $4$. If $d>2$, the new $a_p$ vanishes: the standard local factor would otherwise give an unramified inducing character and make the conductor equal to that of the central character, or be the unramified special case of exponent one. There is at most one $p$-degeneracy shift when $d>2$. Thus $U_p^2$ kills all these spaces. For $d=2$ there are at most two shifts $V_{p^i}$; $U_p^2$ carries each to the unshifted line since $U_p V_p=1$ and $U_p f=a_p f$. All operators away from $p$ commute with this argument. This yields the asserted $p^2$ level over characteristic zero, and the coefficients in (3) give the required integral lattice at $\infty$. The newvector criterion used here is also the bad-prime coefficient formula in [Li, *Newforms and functional equations*](https://doi.org/10.1007/BF01344466).

Finally $\eta(A)=1+\varpi Q_p(A)\bmod\varpi^2$ on the primitive shell. Its unweighted signed mass is zero: the full shell has mass zero, and multiplication by the rational scalar $p$ identifies its imprimitive submass with a full shell, with identical old weights. For $n\equiv1\bmod3$, the [entire norm-$p^2$ identity](../notes/2026-12-14-one-inert-sphere-and-fixed-rational-functions-with-disjoint-divisors-read-both-original-fermat-digits.md) gives $S^*_{q,p^2n}(Q_p(A))=-u_p(U_{q,p}/p)a_n(f_0)\bmod p$, also when $p\mid n$. At all other indices the filter in (2) is zero, and $f_0$ is supported on $n\equiv1\bmod3$. This proves (1). In particular the original signed digit is nonzero exactly when the full characteristic-zero form (2) has $\varpi$-content one in this Fourier lattice. This result supplies a low-weight modular form for the entire marked scalar; bounding its content at infinitely many study primes remains open.
