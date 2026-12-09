# R1491 — 原普通表的有限轴滤子与整个辅助旧空间的整性

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-finite-split-axis-operators-on-the-original-ordinary-table-and-the-integral-auxiliary-oldspace.md)。以下保留全部证明正文。

# Finite split-axis operators on the original ordinary table and the integral auxiliary oldspace

Fix a sufficiently large good split study prime $p$ on the original full ordinary ray for $K=\mathbf Q(\sqrt{-3})$. Use the definite algebra of discriminant $3\infty$ and the actual representation $\pi_{1296}=\pi_{-48}$ on that algebra. Its coefficient-$225$ toric pair has the second factor of coefficient $2500$. Let $v$ be a smooth vector in this ordinary model, with marked old factors and spherical component at the auxiliary prime below. Write $\mu_v$ for its ordinary projective measure and
$$
 U(t)={\bf1}_{\mathbf Z_p^\times}(t),\qquad L(t)=U(t)\log_p t,\qquad
 M(v)=\mu_v(U),\qquad J(v)=\mu_v(L).
$$
Values outside the unit chart, including zero and infinity, are set to zero in these tests. Normalize the given bounded measure in a fixed integral lattice. Any fixed change of scale applies to both sides. The study-prime change of variable is the one for the entire primitive ball, including its parent, in [the ordinary projective model](R1451-the-arithmetic-unitary-group-and-a-finite-ordinary-brandt-model-for-three-original-logarithmic-periods.md). We give integral operators at one good auxiliary prime for each $p$. Their precision on a whole neighborhood of the study torus follows from finitely many actual moments.

## The two local residue coordinates

Choose an auxiliary rational prime $\ell$ split in $K$, with a prime generator $\lambda$ congruent to $1$ on the full fixed old ray. Include the conductor of the Hecke character of $E_{1296}$ and congruence subgroups fixing the specified old vectors. Set $\rho=\lambda/\bar\lambda\in K^\times$, using the marked embedding at $p$ in all local evaluations. We can prescribe
$$
 a=\lambda\bmod\mathfrak p,\qquad b=\bar\lambda\bmod\mathfrak p,\qquad
 d=a/b\ \text{of order }p-1,\qquad v_p(\rho^{p-1}-1)=1 .
 \tag{1}
$$
The two residues are independent unit coordinates modulo the two primes over $p$. Indeed use CRT at both primes to order $p^2$ and on the old ray, then choose a degree-one prime ideal in the resulting principal ray class by Chebotarev. A generator with the prescribed residues exists by the definition of ray equivalence, and the prime can avoid every fixed exception. The second digit at one place enforces the final condition of (1). The conjugate prime need not have the chosen ordering. The two residual eigenvalues of arithmetic Frobenius on the curve representation are $a,b$ up to exchange, since the finite CM factor of the chosen generator is trivial. In particular $\ell\equiv ab\bmod p$.

We also require
$$
          a,b\ne 1,-1,\qquad ab\ne1,-1.                       \tag{2}
$$
For fixed primitive $d$ these exclude a bounded number of choices $a=db$. The choice below giving an invertible spherical projection is compatible with both (1) and (2).

Let $T$ denote the actual action of $\lambda$ at $\ell$, taking the translation direction specified by the following identity:
$$
                     \mu_{T^s v}(\Phi)=\mu_v\big(\Phi(\rho^s t)\big)
                         \quad (s\in\mathbf Z).
 \tag{3}
$$
The global rational element $\lambda\in K^\times\subset B^\times$ acts at the study point as $\operatorname{diag}(\lambda,\bar\lambda)$, preserving the root and every primitive-to-parent relation. At all other good primes except $\ell$ it is a unit in the spherical stabilizer. At the old primes its action and its inverse fix the prescribed vectors by the ray. Rational left invariance proves (3). Repetition does not alter any of those other local vectors. At $\ell$ this is a one-edge translation along the split apartment, up to its compact diagonal part. Those diagonal units fix the initial auxiliary sphere and all its translates on this apartment.

## Exact moments and the cost of killing them

For an integer $H\ge2$ put $S_H=\{j:0<j<H,\ 6\mid j\}$ and $s_H=|S_H|$. On a native $\mu_6$-invariant unit measure put
$$
  Q_H(T)=\prod_{j\in S_H}
       \frac{T+T^{-1}-\rho^j-\rho^{-j}}{2-\rho^j-\rho^{-j}},
       \qquad w_H=Q_H(T)v.                                  \tag{4}
$$
The numbers $\rho^j+\rho^{-j}$ are rational. Each denominator is nonzero since the two primes dividing $\lambda/\bar\lambda$ are different. Thus (4) is a finite rational operator on the original representation. It is supported at the points from $-s_H$ to $s_H$ of a single auxiliary apartment, with no change to the old factors at $2,3,5$. Its local level may grow with $H$.

For $i\in\mathbf Z$ put $M_i(v)=\mu_v(Ut^i)$. Formula (3) gives $M_i(w_H)=Q_H(\rho^i)M_i(v)$. The exponents outside $6\mathbf Z$ vanish on $v$ by the actual sixfold symmetry. Formula (4) kills both $j$ and $-j$ for each remaining $0<j<H$. Moreover $Q_H(1)=1$ and $Q'_H(1)=0$ by inversion symmetry. Equation (3) on the logarithm now gives
$$
 M(w_H)=M(v),\qquad J(w_H)=J(v),\qquad
                   M_i(w_H)=0\quad(0<|i|<H).                 \tag{5}
$$
For a general marked vector the same assertions follow if one includes all positive $j<H$ in the product. The two-sided depth then increases to $H-1$.

Let $u=\lfloor(H-1)/(p-1)\rfloor$. The exact least exponent clearing the Laurent coefficients of (4) is
$$
                 e_H=2\{u+v_p(u!)\}.                          \tag{6}
$$
Indeed $2-\rho^j-\rho^{-j}=-(\rho^j-1)^2/\rho^j$. The term is a unit unless $(p-1)\mid j$. For $j=(p-1)i$ its valuation is $2(1+v_p(i))$ by (1). Since $6\mid p-1$, these indices are present in either version. The highest Laurent coefficient is the inverse product of these denominators. This cost is optimal among Laurent polynomials in this generator that preserve the constant character and are required to kill each of the listed characters on the full moment tests: if $p^e P(T)$ is integral and $P(1)=1$, multiply by a power of $T$ and divide by the monic product of the distinct factors $T-\rho^{\pm j}$. The quotient is integral, so evaluation at one gives $e\ge e_H$. The same roots give the lower bound $2s_H$ for the width of the Laurent support. An individual measure may already have extra vanishing moments.

Let $r\ge1$ and let $g=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)\in\mathrm{GL}_2(\mathbf Z_p)$ with $A,D$ units and $B,C\in p^r\mathbf Z_p$. It preserves the unit locus in both directions. On that locus
$$
 \log_p(gt)=\log_p t+\log_p(A/D)
     +\sum_{i\ge1}\frac{(-1)^{i+1}}{i}
          \big[(B/A)^i t^{-i}-(C/D)^i t^i\big].
$$
Integrate termwise against the bounded measure of $w_H$, whose norm is at most $p^{e_H}$ in the fixed lattice. Equation (5) gives
$$
 \mu_{w_H}(L(gt))\equiv J(v)+\log_p(A/D)M(v)
        \pmod {p^{Hr-e_H-\lfloor\log_p H\rfloor}}.           \tag{7}
$$
For the tail, $ir-v_p(i)\ge Hr-\lfloor\log_p H\rfloor$ for every $i\ge H$: the integer function $i-\lfloor\log_p i\rfloor$ is nondecreasing. The special choice $H=p-1$ has $e_H=0$, so (7) has precision $(p-1)r$ on one finite smooth old vector independent of $r$. Its mass and first logarithm are still the original ones.

## Conditional tests before changing the axes

There is a separate statement on the original split ordinary two-variable raw measures. Take the finite sum of pushforwards by $(x,y)\mapsto(\rho^i x,y)$ with the coefficients of a Laurent polynomial $P$. This action is realized in the raw theta lattice. Indeed the rational unitary matrix $\operatorname{diag}(\rho^i,1)$ changes only the first argument of each section to $\rho^i z_1$. For $|i|\le D_0$ the lattice $\ell^{D_0}L_0$ in the first variable is a common sublattice of $\rho^{-i}L_0$, where $L_0$ denotes the original CM period lattice. On this sublattice all these pullbacks have the same Hermitian form, because $\rho\bar\rho=1$. Any finite semicharacter ambiguity can also be removed by using twice the sublattice. The resulting commensurabilities have degree prime to $p$. In the ordinary Amice coordinate, replacing $z_1$ by $\rho^i z_1$ acts on the measure by multiplication by $\rho^i$ on the first variable, as is seen by substituting $(1+X)^{\rho^i}-1$ in the Amice transform. If a common isogeny is used to express the sections on the original complex torus, transport its common $p$-unit change of chart back before applying $U$ and $L$. Thus the finite sum keeps all raw marked terms at their original study coordinates.

In (4) use all $1\le j<H$ and take $P=Q_H^2$. For every bounded continuous complementary test $\varphi(y)$, integration of $U(x)x^i\varphi(y)$ multiplies by $P(\rho^i)$. For the same test times $\log_p x$ there is the extra term $\rho^i P'(\rho^i)\log_p\rho$ times the original moment. Both terms vanish for $0<|i|<H$ because these are double roots. At $i=0$ both the original mass and its logarithm with $\varphi$ are preserved. Thus any of the established native conditional vanishings in [the two original conditional identities](R1449-two-conditional-logarithmic-identities-and-noncommuting-distribution-relations.md) remains valid with exactly its stated class of complementary tests. This requires no separate sixfold invariance after conditioning. The Laurent depth is $2(H-1)$ and the denominator is $p^{2e_H}$. Double roots account for the terms $x^i\log_p x$ that occur on expanding a locally analytic complementary test on a small shear. This argument does not move a coordinate projector across a non-diagonal change of axes or promote a single scalar vanishing to a conditional identity. All study tests in this argument use split ordinary reduction.

## No new ramification at the auxiliary prime

Write $\bar\rho_E$ for the residual two-dimensional representation of $E_{1296}$. Every deformation of $\bar\rho_E$ to a local Artinian $p$-adic coefficient ring is unramified at the chosen $\ell$. This holds also for a residual Tate twist, whose two Frobenius eigenvalues have the same ratio. The assertion concerns this auxiliary prime and places no smoothness or minimality requirement at the study prime.

To prove it let $\mathfrak m$ be the maximal ideal of the local coefficient ring and use a residue field containing the two residual eigenvalues at $\ell$. The residual inertia is trivial and its lift lies in the congruence kernel, a pro-$p$ group. Hence wild inertia and the prime-to-$p$ part of tame inertia act trivially. Let $\tau$ be a generator of the tame pro-$p$ factor, and $F$ an arithmetic Frobenius. They satisfy $F\tau F^{-1}=\tau^\ell$ in this quotient. Suppose the matrix of $\tau$ is $1+C$ modulo $\mathfrak m^{k+1}$, with $C$ in $M_2(\mathfrak m^k/\mathfrak m^{k+1})$ for some $k\ge1$. The relation gives
$$
                      \operatorname{Ad}(\bar F)C=\ell C .
$$
The only eigenvalues on the left are $1,a/b,b/a$. Condition (2) excludes $\ell\equiv1$, $a/b\equiv\ell$ and $b/a\equiv\ell$. Indeed $\ell\equiv ab$ and the latter two equalities would give $b^2=1$ or $a^2=1$. Therefore $C=0$. Induction proves the assertion, and passage to all Artinian quotients covers complete Noetherian lifts as well. In particular a genuine Hecke Galois representation on this block cannot acquire a new prime-to-$p$ conductor at $\ell$ as one increases the level there. The same reasoning leaves the possible representations already allowed at the other places intact.

## The full lattice of old vectors on an auxiliary ball

Write $a_\ell$ for the weight-two Hecke eigenvalue and put $\Delta=(\ell+1)^2-a_\ell^2$. Its residue is $(ab+1)^2-(a+b)^2=(a^2-1)(b^2-1)$, a unit by (2). The congruence index of the complete auxiliary old space can be computed directly at all graph depths.

At a vertex $v'$ of the $\ell$-adic tree let $e_{v'}$ be the translate of the auxiliary spherical vector $e_o$. Use the invariant unitary pairing with $\langle e_o,e_o\rangle=1$. The weight-two arithmetic adjacency operator has eigenvalue $a_\ell$. The pairings of these spherical translates are rational and depend only on the graph distance $i$. Write their common value as $\Phi_i$. The tree gives
$$
 \Phi_0=1,\quad (\ell+1)\Phi_1=a_\ell,\quad
 \ell\Phi_{i+1}=a_\ell\Phi_i-\Phi_{i-1}\qquad(i\ge1).
 \tag{8}
$$
A corresponding pairing on the rational span is obtained from this same Gram matrix at $p$. For a trivial central character the corresponding unitary normalization at a higher classical weight uses the arithmetic trace divided by $\ell^{(k-2)/2}$ at weight $k$. These are $p$-units as normalization factors, after a finite coefficient extension if required. The following lattice computation applies whenever the normalized $\Delta$ is a unit, equivalently the two residual eigenvalue ratio avoids $\ell^{\pm1}$ with the normalized determinant $\ell$.

Root the tree at $o$. At each vertex $v'$ write $C(v')$ for its children. The sum of the corresponding vectors is $a_\ell e_{v'}-e_{\mathrm{parent}}$ away from the root, and $a_\ell e_o$ at the root. The child mean is therefore an integral combination of shallower vectors since both possible child counts $\ell,\ell+1$ are $p$-units. The integral combinations $\sum_{t\in C(v')}b_t e_t$ with $\sum b_t=0$ are orthogonal to the shallower vectors. Their pairings with any one shallower vertex depend only on its distance to $v'$. For children of distinct parents at the same depth, the distances also factor through both parents, giving orthogonality between the two sum-zero spaces. Within one group of children the Gram matrix is $(1-\Phi_2)I+\Phi_2\mathbf1\mathbf1^t$. On the sum-zero lattice it is the standard dot product times
$$
                        1-\Phi_2=\frac{\Delta}{\ell(\ell+1)} .
 \tag{9}
$$
The dot product on that lattice is unimodular at $p$ because the number of children is invertible. Starting at $e_o$, this gives an orthogonal, unimodular direct sum describing the whole integral span of the $e_{v'}$ for $d(o,v')\le n$. Its rank for $n\ge1$ is $(\ell+1)\ell^{n-1}$. Indeed one adds $|C(v')|-1$ at every parent of depth below $n$, giving exactly the number of vertices in the last sphere. The vectors are invariant under the principal congruence subgroup of level $\ell^n$, which fixes the ball. In the unramified principal-series model the space of these invariants is the space on $\mathbf P^1(\mathbf Z/\ell^n)$, of this same dimension. Thus we have paid the Gram factors on the entire auxiliary invariant space. The claim of unimodularity uses the spherical pairing just fixed. A denominator already present in an unrelated global period normalization is not removed by this local computation.

As a check on the two axial endpoints alone, along any single geodesic apply successive elimination to the consecutive translates. The first new square is $\Delta/(\ell+1)^2$ after removing $\Phi_1 e_o$ from the first neighbor. Each later translate can be replaced by $e_i-(a_\ell/\ell)e_{i-1}+\ell^{-1}e_{i-2}$. Equation (8) shows that it is orthogonal to all its predecessors, with square $(\ell-1)\Delta/(\ell^2(\ell+1))$. These are all $p$-units. The full compact quotient of $\mathrm{PGL}_2(\mathbf Z_\ell)$ modulo principal level also has $p$-unit order, since $\ell(\ell^2-1)$ is prime to $p$. In particular finite compact averaging at this auxiliary prime introduces no additional $p$-denominator.

## An invertible return to the original spherical line

For $H=p-1$ one can choose the same auxiliary prime so that the compact spherical average of $w_H$ is a $p$-unit times $v$. Write $m=(p-1)/6$. Reducing (4) modulo $p$ gives
$$
        \overline Q_{p-1}(T)=
          \frac{T^{-(m-1)}}{m^2}(1+T+\cdots+T^{m-1})^2 .
 \tag{10}
$$
Indeed the $d^{6j}$ for $1\le j<m$ are all nontrivial $m$th roots and their inverses give the same list again. Leading powers and evaluation at $1$ fix (10). Write $P_{\mathrm{sph}}$ for the normalized compact average at $\ell$. Since the other local vectors are fixed and the spherical line is one-dimensional,
$$
 P_{\mathrm{sph}}w_{p-1}=c_\ell v,\qquad
 m^2\bar c_\ell=m+2\sum_{j=1}^{m-1}(m-j)\bar\Phi_j .
 \tag{11}
$$
Here (8) for negative distances is read at $|j|$, including the compact part of $\lambda_\ell$.

For the residue calculation the characteristic roots in (8) are $a^{-1},b^{-1}$. Write
$$
 A_0=\frac{a(b^2-1)}{(ab+1)(b-a)},\qquad B_0=1-A_0,\qquad
 \bar\Phi_j=A_0a^{-j}+B_0b^{-j}\quad(j\ge0).
$$
This agrees at $j=0,1$ and satisfies the recurrence. Summing the geometric progressions gives
$$
 m^2\bar c_\ell=A_0 S_m(a)+B_0 S_m(b),\quad
 S_m(s)=m\frac{s+1}{s-1}-\frac{2s(1-s^{-m})}{(s-1)^2}.
 \tag{12}
$$
Keep $d$ primitive in $\mathbf F_p^\times$ and restrict $b$ to the $m$th roots of unity, with $a=db$. On this set $b^{-m}=1$ and $a^{-m}=d^{-m}$. Replace these powers by their constant values in (12), extending the resulting expression to a rational function of the indeterminate $b$. Its degree is bounded by an absolute constant independent of $p$. It is not the zero rational function. At $b=1$ the specialized $A_0$ is zero and regular, $B_0=1$, and $d\ne\pm1$. The extended expression for $S_m(b)$ has a simple pole with residue $2m\ne0$ in $\mathbf F_p$, whereas the term $A_0 S_m(db)$ is regular. This pole is used only to test the extended rational function. We never use $b=1$ as an auxiliary residue.

For all sufficiently large $p$, the group of $m$ choices for $b$ has more elements than the total bounded number of zeros, poles and exceptions in (2). Take a remaining element. With the prescribed second digits and the CRT choice made in (1), this proves $c_\ell\in\mathbf Z_p^\times$. The exact local operation $c_\ell^{-1}P_{\mathrm{sph}}$ therefore recovers $v$ from the angularly filtered $w_{p-1}$ without loss of $p$-adic precision. It uses a finite compact average on the level of this smooth vector, and the number of residue directions in that average has no factor $p$.

To use (7) in a proof of finiteness for the original curve, one would still have to control the first logarithm on the non-diagonal rotations that a proposed global operation introduces. Formula (11) computes their compact average as a vector but does not assert that vanishing on any one marked neighborhood gives vanishing on every summand. The exact cost (6), the local deformation condition and the spherical return address the auxiliary level. No nonvanishing of the original coefficient-$225$ first logarithm follows from these facts alone.
