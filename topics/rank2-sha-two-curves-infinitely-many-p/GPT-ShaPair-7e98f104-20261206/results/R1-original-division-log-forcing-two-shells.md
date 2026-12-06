# R1 — The actual auxiliary division-log forcing on both old pole sets, through two full Frobenius shells

**Proved intermediate result. Neither infinitude nor whole Sha finiteness is proved.** We retain the genuine ordinary wild–tame coefficient of c9c9d1e4 R47 (blob b3491e4bf573a30602dce56b375568967785b7c6), the actual division-polynomial norm labels of 3a7a9a81 R1 (blob 57a8dbe9ba1977b6778653631e8db703f6fefe3d), and the two masked Cartier jets of dd64160f R1 (blob d322b0c5bab3e09a0eb191d9a8aa64639c513f9c). The new result computes the entire untwisted affine forcing on the original old disks, not an arbitrary choice of Artin–Schreier phase. It has an exact first nonconstant shell depending only on one auxiliary-prime digit. No nonzero mixed coefficient is asserted.

## Statement

Work on $E=E_1:y^2=x^3-x$, with invariant differential $\omega=dx/(2y)$ and its dual derivation $D$. Let $p$ be a sufficiently large split ordinary study prime, as in R47; all fixed old points and functions are reduced at the same chosen place. Put $\alpha=a_p\bmod p\ne0$. The old points $A$ are exactly the poles of the two original $g_d$, $d=137,219$, as in R46–47. They lie in $E[M]$ for $M=4\cdot137\cdot219$, since $f_d=d\bar\lambda$ divides $M$ in $\mathbf Z[i]$. They are not $O$ or two-torsion. Use the ordinary multiplicative parameter $T$ at each old point by translation of the same Igusa coordinate, $X=1+T$ and $\omega=b^{-1}dX/X$, where $b^{p-1}=\alpha$.

For each old point $A$ choose in characteristic zero a rational function $J_A$ with divisor
$$
\operatorname{div}J_A=M([2A]-[O]),
\qquad H_A=\frac{1}{M}\frac{D J_A}{J_A}.
$$
Such a function exists because $MA=O$. It can be normalized to have $J_A(A)=1$; the function and its normalized logarithmic derivative are defined over the fixed old torsion field. In particular $H_A$ is independent of $p,q$. Exclude its finitely many bad reduction primes.

For a good inert auxiliary prime $q$ in the actual R47 setting, additionally impose $q\equiv-1\pmod M$. Let $P_q$ be the complete monic polynomial of the $s=x^2$ coordinates of $E[q]\setminus\{O\}$ modulo $\mu_4$, as in 3a7a9a81 R1. Define
$$
f_q=\frac{D(P_q(x^2))}{P_q(x^2)},\qquad \eta_{0,q}=f_q\omega .
$$
Thus $\eta_{0,q}$ is exactly the untwisted forcing in dd64160f R1(2), not a substituted curve or modulus. For any integer $a\ge1$ impose $q\equiv1\pmod{p^a}$, write $n=p^a$, and put $k=(q-1)/p^a\bmod p$. At every actual old point $A$ one has
$$
\boxed{\displaystyle
 f_q(A+Z(T))=H_A(A+Z(T))
      -\frac{k}{b}T^n\,x(-A+Z(T))
         \pmod {T^{2n}}.} \tag{1}
$$
Here $Z(T)$ is the point of the formal group, not an additive logarithm. All expansions are regular at $T=0$. In particular the congruence to the fixed $H_A$ through degree $n-1$ is exact, and if $k\ne0$ the order of the difference is exactly $n$, since $x(A)\ne0$.

For $a=1$, the entire forcing through depth $2p$ at both old pole sets is therefore determined by the fixed characteristic-zero logarithmic differential and the single actual auxiliary digit $k$. For $q\equiv1\pmod{p^2}$ this reduces to $H_A\omega$ through depth $p^2$. All these congruences are compatible with $c_q=\lambda_q(p)\ne0$ in the original norm-log construction; for each fixed $p,a,k$ there is a positive-density family of such auxiliary primes. No uniform density or bound across study primes is claimed.

## Proof

### 1. Fixed third-kind functions and the two exact characteristic-zero identities

Let $z$ uniformize $E$ with $\omega=dz$, $x=\wp(z)$; write the old point $A$ as a lift $t_A$ in $\frac1M\Lambda$, where $\Lambda$ is the period lattice. Write $\zeta_\Lambda$ and $\sigma_\Lambda$ for the usual Weierstrass functions, and $\eta_\Lambda(\lambda)$ for the zeta quasi-period at a lattice element. For $t\in \frac1M\Lambda$ extend the notation by $\eta_\Lambda(t)=\eta_\Lambda(Mt)/M$. Quasi-periodicity of sigma and the Legendre relation show that
$$
 \left(\frac{\sigma_\Lambda(z-2t_A)}{\sigma_\Lambda(z)}\right)^M
           \exp(2M\eta_\Lambda(t_A)z)
$$
is elliptic: translating by $\lambda\in\Lambda$ gives the multiplier $\exp(\eta_\Lambda(2Mt_A)\lambda-\eta_\Lambda(\lambda)2Mt_A)=1$. Its divisor is $M([2A]-[O])$. Comparing with $J_A$ (a constant factor is irrelevant to the logarithmic derivative) gives
$$
 H_A(z)=\zeta_\Lambda(z-2t_A)-\zeta_\Lambda(z)+2\eta_\Lambda(t_A),
 \qquad D H_A=x-x\circ \tau_{-2A}, \tag{2}
$$
where $\tau_{-2A}$ is translation by $-2A$.

The divisor of $P_q(x^2)$ is exactly $\sum_{U\in E[q]\setminus\{O\}}[U]-(q^2-1)[O]$: the four distinct nonzero points above each root are unramified, and $x^2$ has pole order four at $O$. The sigma quotient $\sigma_\Lambda(qz)/\sigma_\Lambda(z)^{q^2}$ has this same divisor and is elliptic for odd $q$; both its exponential and sign quasi-period factors cancel. Thus it differs from $P_q(x^2)$ by a constant. We get
$$
 f_q(z)=q\zeta_\Lambda(qz)-q^2\zeta_\Lambda(z),\qquad
 D f_q=q^2(x-x\circ[q]). \tag{3}
$$
All derivative identities are algebraic identities of rational functions, and reduce at any of the good places in the statement. In particular the reduced division polynomial has the same simple geometric roots because $q$ is prime to the good residue characteristic and the quotient is unramified at those roots. Both logarithmic derivatives are integral and regular in every old disk: $q$ is prime to $M$, so no nonzero old point is $q$-torsion, and $A$ is neither $O$ nor $2A$. Fixed reductions of the $J_A$ are allowed after excluding a fixed finite set.

The equality $q\equiv-1\bmod M$ implies $qt_A=-t_A+(q+1)t_A$ with the latter summand a lattice element. Evaluating (2),(3) at the actual old point and applying zeta quasi-periodicity gives the exact algebraic identity
$$
 f_q(A)=-q(q+1)(\zeta_\Lambda(t_A)-\eta_\Lambda(t_A))
       =\frac{q(q+1)}2 H_A(A). \tag{4}
$$
This fixes the constant term, rather than inferring it from a differential equation. Hence in characteristic $p$ one has $(f_q-H_A)(A)=0$.

### 2. The actual Cartier identity and no loss of a Frobenius shell

All remaining equations are in characteristic $p$. For a regular function $u$ on a translated ordinary disk write uniquely
$$
 u=\sum_{i=0}^{p-1} X^i h_i(T)^p .
$$
The existence and uniqueness follow because the $X^i$ form a basis of the formal power series ring over its $p$th powers (change from the basis $T^i$ by an invertible triangular matrix). The residue field can be taken algebraically closed. Since $D=bX\partial_X$, we have
$$
 D^{p-1}u=\alpha(u-h_0^p).
$$
Cartier applied to $u\omega$ gives $b^{-1/p}h_0\,dX/X$: the other $p-1$ terms are exact after pulling the $p$th powers out of Cartier. If $\mathscr C(u\omega)=u\omega$, this yields
$$
 D^{p-1}u=\alpha u-u^p . \tag{5}
$$
Both $f_q\omega=d\log P_q(x^2)$ and $H_A\omega=M^{-1}d\log J_A$ are Cartier-fixed. In the second case the coefficient $1/M$ is in $\mathbf F_p$. Thus (5) holds for their difference $e=f_q-H_A$.

Put $n=p^a$. On the ordinary formal group, $[q]Z(T)$ has multiplicative coordinate
$$
 T([q]Z(T))=(1+T)^q-1
           \equiv T+k(1+T)T^n \pmod {T^{2n}}.
$$
This is the exact multiplication identity in the multiplicative coordinate, since $(1+T)^n=1+T^n$. It does not use a characteristic-zero additive formal logarithm in characteristic $p$. At $P=A+Z(T)$, we have $P-2A=-A+Z(T)$ and $[q]P=-A+[q]Z(T)$. Equations (2),(3), with $q^2=1$ in the residue field, give
$$
 D e=x(-A+Z(T))-x(-A+[q]Z(T))\in T^n\overline{\mathbf F}_p[[T]]. \tag{6}
$$
Since $p\mid n$, the ideal $(T^n)$ is stable under $D$; in fact $D(T^n)=0$. Hence (5),(6) imply $\alpha e=e^p\bmod T^n$. By (4) the constant coefficient of $e$ is zero. If $e$ had a least nonzero degree $j<n$, it would have $j>0$, and $e^p$ would have strictly greater degree than $j$. This contradicts $\alpha\ne0$. Thus $e\in(T^n)$. This argument pays the full $p^a$ precision without losing $p-2$ derivatives.

### 3. The first shell correction, to precision $2n$

The differential $x\omega$ on $E$ has only a double pole at $O$, and its residue is zero by the residue theorem. Therefore its Cartier image is holomorphic. The automorphism $[i]$ acts on $x\omega$ by $-i$, and on the holomorphic line generated by $\omega$ by $i$. As $p\equiv1\bmod4$, $i\in\mathbf F_p$, so commutation with Cartier and its inverse-Frobenius semilinearity imply $\mathscr C(x\omega)=0$. This also holds after translation. Applying the local calculation in §2 with Cartier image zero now gives
$$
 D^{p-1} x(-A+Z(T))=\alpha x(-A+Z(T)). \tag{7}
$$

Write $x_{-A}(T)=x(-A+Z(T))$. The ordinary formal multiplication expansion above and first-order Taylor expansion modulo $T^{2n}$ (the square of the displacement has order at least $2n$) give from (6)
$$
 D e\equiv -k(1+T)T^n\,\partial_T x_{-A}
      =-\frac{k}{b}T^n D x_{-A}\pmod {T^{2n}} .
$$
Let $g=e+(k/b)T^n x_{-A}$. Then $Dg\in(T^{2n})$, an ideal again stable under $D$. Since $D(T^n)=0$, equations (5),(7) give
$$
 D^{p-1}g=\alpha g-e^p .
$$
But $e\in(T^n)$ and hence $e^p\in(T^{pn})\subset(T^{2n})$. Consequently $g=0\bmod T^{2n}$, which proves (1). The coefficient of $T^n$ in $e$ is $-k x(-A)/b=-k x(A)/b$. This is nonzero when $k\ne0$, because no old point is two-torsion and on this model $x(A)=0$ would imply $A=(0,0)$.

### 4. Compatible genuine q and the exact remaining unknown

At each fixed $p,a,k$, prescribe the rational congruences $q=-1\bmod M$ and $q=1+p^a k\bmod p^{a+1}$. They are compatible, force inertness and good old reduction (away from finitely many exclusions), and include $q=1\bmod p$. As proved in 3a7a9a81 R1 §5, the splitting field $\mathbf Q(\zeta_p,p^{1/p})$ has group $C_p\rtimes(\mathbf Z/p)^\times$ with maximal abelian field $\mathbf Q(\zeta_p)$. Its intersection with the cyclotomic congruence field $\mathbf Q(\zeta_{M p^{a+1}})$ is therefore exactly $\mathbf Q(\zeta_p)$. Chebotarev in the compositum gives relative density $1-1/p$ of $c_q=\lambda_q(p)\ne0$ within each specified congruence. This uses only fixed $p$; in particular the nonzero digit can be prescribed without losing the actual norm-label condition.

For $a=1$ the local congruence (1) includes every coefficient needed to pair the untwisted forcing with the actual $K_{d,p}$ of R47, whose pole order is $2p-1$. At $k=0$ it already gives a fixed characteristic-zero third-kind differential on each disk at this precision. For two actual auxiliaries with the same digit, the two true differentials $\eta_q$ and $\eta_{q'}$ of 3a7a9a81 R1 satisfy the same affine Cartier equation through this precision. Indeed using a common $\zeta$ with $\zeta^p-\zeta=1$,
$$
 \eta_q-\eta_{q'}=
 d\log\big(V_q(x^2)/V_{q'}(x^2)\big)
     +\zeta(\eta_{0,q}-\eta_{0,q'}),
$$
where the $V$ are exactly the norm-label polynomials, not arbitrary interpolants. The last summand vanishes on the old disks to the prescribed precision. Thus the remaining variation of the original residue pairing is the actual logarithmic unit variation, not variation of an unknown affine forcing. The common-$\zeta$ contribution separately cancels in the entire old sum by the unweighted trace identity in 3a7a9a81 R1 §3. There is no implication that the logarithmic variation is attained independently or is nonzero.

For clarity, even exact knowledge of the affine forcing and of all lower jets would not determine the final local pairing from the Cartier equation alone: adding $d\log(1+uT^{2p-1})$ on one formal disk preserves Cartier forcing exactly, preserves jets below degree $2p-2$, and changes the local residue against a kernel with leading term $K_{-(2p-1)}T^{-(2p-1)}$ by $-u K_{-(2p-1)}$. This is a local obstruction to a proof based only on the forcing. Such a replacement is not the original global norm-labelled differential; we do not use it as an arithmetic witness.

The original missing statement is still that for infinitely many study primes $p$ one actual $q$ gives nonzero $W_{137}$ or $W_{219}$, or another original usual-Kummer witness. We have not shown this for even one additional $p$. Freezing the untwisted forcing does not supply the missing logarithmic coordinates. We retain the independent full-$C_q$ progression route of 93e06dda R5 and do not count this local comparison as completion.
