# Weighted external rotation support and the height of the original invariant

**Proved.** Let $E/\mathbf Q$ be non-CM, $J=j(E)$, $H=h(J)$, and $p>37$ an attained nonsplit-normalizer prime. Let $K$ denote its Cartan quadratic field. The height inequalities require only containment in the normalizer. The [remaining-image theorem](R1-exact-remaining-image.md) identifies the full rotation group for the character statements below. Put
$$
\begin{split}
 U_p&=\{q\nmid6p:v_qJ>0,\ 3\nmid v_qJ\},\\
 V_p&=\{q\nmid6p:v_q(J-1728)>0,\ 2\nmid v_q(J-1728),\
                  I_q\text{ acts through the Cartan on }E[p]\}.
\end{split}
$$
For all sufficiently large $p$ we have, with an absolute constant,
$$
 \sum_{q\in U_p}v_qJ\log q+\sum_{q\in V_p}v_q(J-1728)\log q\ll H/p.       \tag{1}
$$
This is the order-zero case of the contact method in [Lucas Hamada, *ABC implies Serre's uniformity conjecture*, Proposition 6 and Theorem 4(i)](https://hexagonmath.org/2612.00794v1). We give a proof using a degree less than $p/2$ and an elementary complex determinant estimate. The argument extends to simultaneous prime powers and gives a superlinear height consequence for the common Gaussian and Eisenstein fields.

## 1. Finite comparisons and a nonzero minor

At $q\ge5,\ q\ne p$, use a minimal short equation $y^2=x^3+Ax+B$, $n=v_q\Delta$. Potential good reduction gives $n=\min(3v_qA,2v_qB)$ by integrality of $J$ and $J-1728$, and minimality gives $n\in\{0,2,3,4,6,8,9,10\}$. Over the strict unramified base take $t^e=q$, $e=12/(12,n)$, $u=en/12$. The substitution $x=t^{2u}X,\ y=t^{3u}Y$ gives good reduction. Tame descent scales $X,Y$ by $\zeta_e^{2u},\zeta_e^{3u}$, up to inversion of the generator, in addition to acting on coefficients.

For $q\in U_p$, the transformed linear coefficient has $t$-valuation $m=e\,v_qJ/3$, and the constant term is an unramified unit since $n=2v_qB$. Modulo $t^m$ the good curve agrees with $Y^2=X^3+B'$ for an unramified unit $B'$. The order-three inertia subgroup acts there by the cubic automorphisms: the prime-to-$q$ torsion on the comparison curve is finite étale, and all its sections on the thick fibre descend from the strictly henselian unramified base. For $q\in V_p$ the analogous calculation gives $n=3v_qA$, constant coefficient valuation $m=e\,v_q(J-1728)/2$, and comparison with $Y^2=X^3+A'X$ and its order-four automorphisms. Finite comparison data descend to finite extensions.

Inertia has determinant one. A non-Cartan normalizer element acts on $\mathbf F_{p^2}$ by $x\mapsto ax^p$ and has square $-1$ if its determinant is one. Thus the order-three subgroup lies in the Cartan. For each nonempty set choose one generator $\gamma$ of the order-three or order-four Cartan subgroup, respectively. Its normalizer conjugates are $\gamma,\gamma^{-1}$. At every place above each prime in that set the one fixed $\gamma$ on $E[p]$ is realized modulo $t^m$ by a comparison automorphism, since both inverse automorphisms are available.

Let $X=E^2$, $L=\mathcal O_E([0])\otimes\omega_E$, rigidified at zero, and $\mathcal L_d=L^d\boxtimes L^d$. Work over a finite Galois field $F$ containing $E[p]$ with everywhere semistable reduction and split multiplicative reduction at its bad places. Fix $d=2\lfloor p/6\rfloor$. Evaluation on $\Gamma=\{(P,\gamma P):P\in E[p]\}$ is injective on the $d^2$-dimensional space $W=H^0(X,\mathcal L_d)$.

Indeed let $\pi:X\to Y=X/\Gamma$, $[p]=\psi\pi$, $L_0=\mathcal O([0])\boxtimes\mathcal O([0])$, and $M=\psi^*L_0$. If $D$ is an irreducible curve on $Y$, $\pi^*D$ has class a symmetric integral matrix on $E^2$: the non-CM endomorphism ring is $\mathbf Z$, and the two coordinate kernels and the kernel of addition supply the generators. Its self-intersection is twice its determinant. Its polarization morphism kills $\Gamma$. Independence of $1,\gamma$ on $E[p]$, applied to each row, makes this matrix $pC$. Intersecting with rational slope elliptic curves shows $C$ is positive semidefinite; $b=\operatorname{tr}C\ge1$ by positivity against the product polarization. Using $\deg\pi=p^2$ gives
$$
 M\cdot D=pb,\qquad D^2=2\det C\le b^2/2.
$$
If $r=\operatorname{mult}_0D\ge2$, adjunction on the blowup and absence of rational curves on an abelian variety give $r(r-1)\le D^2$; thus $r\le b$, also true for $r=0,1$. By additivity $M\cdot D\ge p\,\operatorname{mult}_0D$ for every effective divisor. A section vanishing on $\Gamma$ would have a pushforward divisor of multiplicity at least $p^2$ and $M$-degree $2dp^2$, contradicting $2d<p$. Choose a nonsingular $d^2$-row minor, keeping these rows fixed at every place.

## 2. Divisibility in the model lattice

At a comparison place let $\mathcal I$ be the ideal of the graph $Z_m$ on the thick fibre modulo $t^m$. Locally along it $\mathcal I=(t^m,g)$, where $g$ is regular modulo $t^m$. On the special fibre with graph $Z$, $\mathcal L_d(-jZ)$ is ample with $d^2-2dj$ sections and no higher cohomology for $0\le j<d/2$: use the graph automorphism to take $Z$ to the diagonal, whose subtraction yields polarization eigenvalues $d,d-2j$, then apply Riemann–Roch and the ample vanishing theorem on abelian varieties.

These sections lift to $H^0(\mathcal I^j\mathcal L_d)$. For $j\ge1$ the reduction sequence is
$$
0\to t^m\mathcal I^{j-1}\mathcal L_d\to\mathcal I^j\mathcal L_d
 \to\mathcal L_{d,m}(-jZ_m)\to0.
$$
For the kernel, reduction of $g^jz$ to zero modulo $t^m$ forces $t^m\mid z$, so $(\mathcal I^j:t^m)=\mathcal I^{j-1}$. Filtering the quotient by $t$ gives $H^1=0$ and lifting of its sections from the special fibre. Induction gives $H^1(\mathcal I^j\mathcal L_d)=0$ and the asserted lifting, starting with cohomology and base change for $\mathcal L_d$. Since $\mathcal I$ takes values in $(t^m)$ on $\Gamma$, the $d^2-2dj$ independent lifts take values in $(t^{mj})$. Thus at least that many Smith elementary divisors have valuation at least $mj$. Counting thresholds in blocks of length $m$, every full minor has valuation at least
$$
 m\sum_{j=1}^{d/2-1}(d^2-2dj)=m d^2(d/4-1/2).                    \tag{2}
$$
Valuations scale in larger local extensions, so $m/e$ gives the same rationally normalized bound after choosing one sufficiently large $F$.

## 3. Metrics and the product formula

Put $V_d=H^0(E,L^d)$, $W=V_d\otimes V_d$. Use minimal differential lattices and the complex norm $\|dz\|^2=y/\pi$ on $\mathbf C/(\mathbf Z+\tau\mathbf Z)$, $y=\Im\tau$ in the fundamental domain. The normalized Hodge degree is the stable Faltings height $h_F$ in this normalization. Use model metrics at good finite places. At the Tate and complex places use $E=\mathbf G_m/Q^{\mathbf Z}$, where $Q=e^{2\pi i\tau}$ at infinity. Put $t_0=-\log|Q|$, $r=-\log|x|/t_0$, and $G(r)=r-r^2$. In the frame rigidified at $x=1$, a coefficient $f$ of $L^d$ has transformation $f(Qx)=(-x)^{-d}f(x)$; give it length $|f(x)|\exp(dt_0G(r)/2)$. The transformation makes this well defined. The canonical section at zero times $\alpha_0=dx/x$ has coefficient
$$
 - (1-x)\prod_{m\ge1}(1-Q^mx)(1-Q^m/x)/P(Q)^2,\qquad
 P(u)=\prod_{m\ge1}(1-u^m).
$$
The product has the required zeros, transformation, and first term $x-1$ at $1$.

The rigidified identities $[m]^*L=L^{m^2}$ and
$$
 \bigotimes_{i=1}^d L(P_i)^d
  \simeq L(S)\otimes\bigotimes_{i<j}L(P_i-P_j),\qquad S=\sum_iP_i,       \tag{3}
$$
are isometries. Algebraically the polarization matrices agree and the degree-zero ratios restrict trivially to each coordinate by symmetry. At a good place a vertical divisor of the isomorphism must be a multiple of the irreducible fibre, zero by rigidification. At uniformized places the monomials converting section laws from the pullback or the right side of (3) to the left are $x^{m(m-1)/2}$ and $\prod_i x_i^{i-1}$; they equal one at the origin. Their metric equalities follow on expanding $G(mr)$ or $G(\sum r_i)+\sum_{i<j}G(r_i-r_j)$. Consequently all torsion fibres of $L$ have degree zero by taking $mP=0$.

For $0\le j<d$, put $c_j=(j-d/2)^2/(2d)$ and choose the local basis
$$
 g_j(x)=\sum_{a\equiv j\bmod d}Q^{(a-d/2)^2/(2d)}x^a .
$$
Choose a root of $Q$ locally if needed. The Fourier residues separate the $d$ sections. Each summand has pointwise length $\exp(-dt_0(r+a/d-1/2)^2/2)$. At Tate places take geometric supremum norms. This is the coefficient maximum norm in the displayed basis: at $r=1/2-j/d$ a unique term in column $j$ has length one and all terms in the other columns have smaller length, so choose a column of maximal coefficient. Descent is by the basis $Q^{-c_j}g_j$ with weights $|Q|^{-c_j}$. At complex places take $L^2$ norms for probability Haar measure. Horizontal integration separates distinct frequencies, and the integrals for $0\le r\le1$ for one column tile the real Gaussian integral; the columns are orthogonal with $\|g_j\|^2=(2dy)^{-1/2}$. Their suprema are $O(1)$ by the same Gaussian and $t_0\ge\pi\sqrt3$. With tensor norms, evaluation of $W$ is contractive at finite places; a complex evaluation row has norm $O(d(2dy)^{1/2})$ by the $d^2$ orthonormalized tensors.

The evaluation determinant of $V_d$ on a moving $d$-tuple vanishes on the diagonals and on $S=0$ by the degree-zero genus-one divisor criterion. These are distinct reduced divisors. Upon division by their canonical sections in (3) a regular section of the constant line $(\det V_d)^{-1}\otimes\omega_E^b$ remains, $b=1+d(d-1)/2$. This is nonzero by evaluation at distinct points with $S\ne0$. Let $D_\alpha\in\det V_d$ correspond to $\alpha^b$ in this isomorphism. Its norm is the norm of the wedge of a chosen basis times the product of the $b$ canonical sections' norms (with differential $\alpha$), divided by the norm of the evaluation determinant in that basis.

At good places take a minimal $\alpha$, and choose the points after unramified extension with distinct reductions and nonzero reduced sum. Both the determinant and the canonical sections are units by the same divisor criterion in the residue field, giving $\|D_\alpha\|=1$.

At a Tate place take $\alpha=\alpha_0$ and $x_i=Q^{i/d}$, $0\le i<d$. The unique terms of length one occur in distinct columns $j=d/2-i\bmod d$, so the evaluation determinant has norm one. The skeleton coordinate of $S$ is $1/2\bmod1$ as $d$ is even, and the differences have coordinates $\pm l/d$ with $d-l$ occurrences. For $0<r<1$ the coefficient of the canonical section is a unit. Hence, with $e_d=(d^2+2)/24$,
$$
 \log\|D_{\alpha_0}\|
 =t_0\left(\tfrac18+\tfrac1{2d^2}\sum_{l=1}^{d-1}l(d-l)^2\right)
 =e_dt_0=-e_d\log|\Delta(E,\alpha_0)|.
$$
Here $\Delta(E,\alpha_0)=Q P(Q)^{24}$ and $\|\alpha_0\|=1$.

At infinity take $x_i=\zeta_d^i$. All frame lengths are one and $S=-1$ multiplicatively. The Fourier matrix gives evaluation determinant of absolute value $d^{d/2}\prod_j|g_j(1)|$. In $Q^{-c_j}g_j(1)$, the term $a=j+ld$ has exponent $lj+dl(l-1)/2$. There is one leading term for $0<j<d$ and two equal leading terms for $j=0$. All remaining terms in each column have total modulus $\le2\sum_{i\ge1}|Q|^i<1/2$. Since $\sum_j c_j=e_d$, the column product is $|Q|^{e_d}\exp(O(d))$.

The factors $1-x$ at all differences give $d^{d/2}$ by Vandermonde. For each $m$, the products $1-Q^m x$ and $1-Q^m/x$ over these differences use each nonidentity $d$th root of unity precisely $d$ times. They give $((1-Q^{md})/(1-Q^m))^d$. The normalized section at $-1$ contributes $2|P(Q^2)^2/P(Q)^4|$. Including every normalization the full numerator is
$$
  2d^{d/2}\left|P(Q^d)^dP(Q^2)^2/P(Q)^{d^2+4}\right|.
$$
As $24e_d=d^2+2$, the discriminant cancels all but two large denominator exponents. The products $P(u)$ are bounded above and away from zero for $|u|<1/200$. The orthogonal wedge therefore gives, uniformly in $y$,
$$
 \log\|D_{\alpha_0}\|_\infty
 =-e_d\log|\Delta(E,\alpha_0)|-\tfrac d4\log(2dy)+O(d).
$$
The error $O(d)$, before passing to normalized tensor degree, is important for simultaneous levels.

Scaling $\alpha$ by $a$ multiplies $D_\alpha$ by $a^b$ and the discriminant by $a^{-12}$. With $b=12e_d-d/2$ and $\|\alpha_0\|_\infty^2=4\pi y$, the common local expression for $\log\|D_\alpha\|_v$ is
$$
 -e_d\log|\Delta(E,\alpha)|_v-\tfrac d2\log\|\alpha\|_v
$$
with an additional archimedean $-\tfrac d4\log(d/(2\pi))+O(d)$. Take one algebraic differential over $F$. The discriminant disappears by the product formula. Using ordinary absolute values and $n_v=[F_v:\mathbf Q_v]/[F:\mathbf Q]$, line degree is minus the weighted sum of log norms of a rational generator. Since $\det W=(\det V_d)^{2d}$ isometrically,
$$
 \widehat{\deg}(\det W)/d^2=-h_F+\tfrac12\log(d/(2\pi))+O(1).
$$
The minor $s$ maps $\det W$ to a product of degree-zero torsion fibres. Thus
$$
 -\sum_{v<\infty} n_v\log\|s\|_v
 =-\widehat{\deg}\det W+\sum_{v\mid\infty}n_v\log\|s\|_v.
$$
Hadamard's inequality and the row bound control the last sum divided by $d^2$ by $O(\log d+\log(2+y))$. At the selected places the norm is that of the model minor, and elsewhere finite evaluations contract. Combining with (2), separately for each graph,
$$
 (d/4-1/2)\sum_q(m/e)\log q\ll1+h_F^++\log d+\log(2+y).
$$
The semistable discriminant and product formula give $12h_F=\log\operatorname{den}(J)-\log(|\Delta(Q)|y^6)-6\log(4\pi)$. The fundamental-domain Laurent expansion of $j$ gives $2\pi y\le\log^+|J|+O(1)$. Thus $h_F^+\ll1+H$, $y\ll1+H$. The two values of $m/e$ bound each sum in (1) by $O((1+H+\log p)/p)$. A nonempty rational sum is at least $\log5$, so the extra $O((1+\log p)/p)$ is absorbable for large $p$. This proves (1).

## 4. Simultaneous levels

Let $N=\prod_{i=1}^t r_i^{a_i}$ with distinct $r_i>37$, $a_i\ge1$, and assume the original image at each displayed power belongs to a nonsplit Cartan normalizer. Omit $q\mid6N$. Let $U_N$ be the cubic contact set above and let $V_N$ impose the odd positive contact with $1728$ and Cartan inertia **at every displayed factor**. Independently for each sum,
$$
 \sum_{q\in U_N}v_qJ\log q,\quad
 \sum_{q\in V_N}v_q(J-1728)\log q
 \quad\ll 2^{t-1}H/N \qquad(N\ \text{sufficiently large}).              \tag{6}
$$
Indeed for contact order $c=3,4$ the local comparison on all of $E[N]$ uses the same elliptic automorphism of order $c$. At each coefficient factor the corresponding matrices form one inverse pair $\gamma_i^{\pm1}$. The prime-to-$r_i$ torsion of the unramified quadratic Cartan is cyclic, reduction preserves its order, and order three is automatically in the Cartan. For order four use the simultaneous linearity hypothesis. All matrices are nonscalar modulo $r_i$, since the determinant is one. Use the CRT tuples $(\gamma_i^{\pm1})_i$ modulo simultaneous inversion, at most $2^{t-1}$ fixed graphs. For each geometric place at least one represents that local automorphism or its inverse on all factors; we do not assume arbitrary sign tuples occur as inertia. The covering graph may vary with the place. Summing over graphs covers the normalized weight once or more for every rational prime in the set.

For each tuple the row relation $a+b\gamma_i=0\bmod r_i^{a_i}$ forces $r_i^{a_i}\mid a,b$, by reduction and iteration using independence modulo $r_i$. In §1 the polarization matrix is therefore $NC$, $\deg\pi=N^2$, and $M\cdot D\ge N\operatorname{mult}_0D$. Choose $d=2\lfloor N/6\rfloor$. The finite and global arguments give $O((1+H+\log N)/N)$ per graph, since $N$ is invertible on each comparison fibre. As $2^t\le N^{\log2/\log41}$, the sum of the extra $O((1+\log N)/N)$ terms tends to zero uniformly, and one can absorb it into any nonempty rational sum. This proves (6).

For a single $q$, the relative signs above its conjugate places vary only through the vector of Cartan quadratic characters modulo simultaneous inversion. With a common Cartan field they have a single graph class. Consequently each individual weighted contact in (6) is $O(H/N)$ when the fields coincide, without a cost depending on $t$. Sums over primes represented by the same sign class also share that bound.

For a true pole $q$, necessarily $q\nmid N$: at an own coefficient prime $r_i$ a potentially multiplicative representation has semisimplified inertia ratio of order $r_i-1$, impossible in a group of projective rotations of order dividing $r_i+1$ and reflections. Away from $r_i$ the Tate unipotent inertia has to vanish at every attained power. Indeed a nonidentity upper unipotent reducing to the identity has leading coefficient a nonzero nilpotent after division of its difference from the identity by the common power of $r_i$; a Cartan element would give a coefficient in the residue quadratic field. A nonidentity unipotent modulo $r_i$ is already excluded by order. Thus $N\mid v_qJ$. A Tate Frobenius up to quadratic twist has a primitive invariant line and diagonal entries $q,1$. A Cartan element with a primitive invariant line is scalar because a primitive vector is a unit of the quadratic ring. An element on the other side has scalar square and trace zero. Thus $q^2=1\bmod N$, and $q=1\bmod N$ or $q=-1\bmod N$ when the fields coincide. In particular $\log\operatorname{den}(J)\ge\tfrac12 N\log(N+1)$ for nonintegral $J$, and $\ge N\log(N-1)$ in the common-field case.

## 5. The actual characters and the height comparison

Return to one coefficient prime. Write $U,V_C$ for the squarefree products of the two sets in (1), and $S_o=\prod_{q\nmid6p,\ v_qJ<0\ {\rm odd}}q$. Let $\chi_K$ be the Cartan field character and $\delta$ the sign of the original two-torsion. The cubic discriminant gives its square class $J-1728=c_6^2/\Delta$. The denominator $B=\operatorname{den}(J)$ is a $p$th power by §4, so $\log S_o\le\log B/p\le H/p$.

Let $T$ be the original cyclic projective rotation group of order $n=p+1$, let $\nu$ be any of its characters, and put $\mu=\nu\,\delta|_{G_K}$, using the actual action of $G_K$. The rational support of its conductor away from $6p$ is exactly
$$
 S_o U^{b_3}V_C^{b_2},\qquad
 b_3=\boldsymbol1_{\nu|_{T[3]}\ne1},\quad
 b_2=\boldsymbol1_{\nu|_{T[2]}=1}.                                \tag{7}
$$
At a pole rotation inertia is trivial and the two-torsion sign is ramified exactly at the odd valuations. At a cubic contact inertia on rotations is $T[3]$ and the sign is trivial. At a linear fourth-order contact projective inertia is $T[2]$ and the sign is nontrivial. At an antilinear fourth-order contact the generator squares to a scalar on $E[p]$ and $I_q\cap G_K$ is generated by its square on the finite representation, which the sign also kills. The remaining potentially good inertia is at most scalar and acts trivially on the projective and sign data. This proves (7). It also gives the rational external support of $\delta\chi_K$ as $S_oV_C$. Ramification in (7) is tame and the log conductor norm away from $6p$ is at most twice the logarithm of its rational support. The external log of the absolute cubefree representative of $p^jJ$ is at most $2\log(U B^{1/p})$, by reducing exponents modulo three.

In particular exact order $n/\gcd(n,3)$ kills $T[3]$ and sees $T[2]$, so $\mu$ has external support $S_o$, empty for integral $J$. Exact order $n/\gcd(n,6)$ kills both and leaves $S_oV_C$ for $\mu$; the corresponding untwisted $\nu$ has *empty* external support for every denominator. These orders are respectively at least $n/3,n/6$. Moreover $U=1$ at $p\equiv1\bmod3$ and $V_C=1$ at $p\equiv1\bmod4$, by the order of the determinant-one Cartan. For $p\equiv1\bmod12$ and integral $J$, (7) is empty for every $\nu$. A suitable sign is an independent requirement: in the ramified $K_2$ branch the positive-sign alternatives of [the dyadic test, §3](R2119-the-exact-dyadic-test-for-quadratically-many-even-sign-rankin-zeros-in-an-original-neighbour-field.md) kill the involution and hence retain $V_C$.

All the indicated external *logarithms* are $O(H/p)$ by (1). A separate hypothesis $H\le p^{1+o(1)}$ bounds these logarithms by $p^{o(1)}$; this does not bound the conductors themselves by $p^{o(1)}$. The discriminant of $K$ can contain antilinear fourth-order contacts. It is absent from (1).

For comparison with the prior height results, let all selected levels have the same Gaussian or Eisenstein field and write their product as $N$. Away from the selected primes and $2,3$, all fourth-order contacts are Cartan-linear since the fixed field is unramified there. For integral $J$, let $R$ be the squarefree product of all external cubic and fourth-order contacts. In the active Gaussian cubic branch, [the centered character-sum bound](R2119-centered-gaussian-character-sums-and-the-full-external-contact-radical.md) gives before deletion $UV\gg_\epsilon N^{\exp(2/3)+\sqrt e-\epsilon}$. In its inactive branch [the balanced-norm bound](R2119-balanced-norm-ideals-at-the-imaginary-dyadic-cubic.md) gives exterior fourth-order and odd-pole product $\gg N^2$; the pole factor is one here. In the active Eisenstein fourth-order branch, [the combined contact bound](R2119-the-combined-contact-mass-across-all-eisenstein-depths-with-an-actual-fourth-order-part.md) gives $V\gg_\epsilon N^{2\sqrt e/3-\epsilon}$ before deletion, with $2\sqrt e/3>1$. Deleting all coefficient primes costs at most $N$ in the before-deletion inequalities, since the two kinds of positive contacts are disjoint. In the remaining Eisenstein branch [the simultaneous square bound](R2119-a-simultaneous-square-bound-for-all-eisenstein-depths-and-concentration-in-a-single-cubic-class.md) gives $R\log\log(4R)\gg N$ after deletion. Thus $\log R\gg\log N$ on all these integral branches. Formula (6) bounds the sum of their masses, and its common-field refinement bounds each $\log q$ for $q\mid R$ by $CH/N$. Therefore $\log R\ll\sum_{q\le\exp(CH/N)}\log q\ll\exp(CH/N)$, by Chebyshev's bound. Together these imply $H\gg N\max\{2^{1-\omega(N)}\log N,\log\log N\}$. This comparison describes the location and size of the external conductor support; for height alone the older [R2065 (9) and (11)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) are stronger throughout these fixed fields.

Indeed R2065 (11) gives $1+H\gg_K N^{4/3}/G$ for any fixed original $K$ and any denominator, with $G=\prod_{r\mid N}\gcd(12,r+1)\le12^{\omega(N)}$. For $N=p$ it excludes $H\le p^{1+o(1)}$ for all sufficiently large $p$ in any one of the nine class-number-one fields, uniformly over that finite set. Thus, if absence of a specified admissible order separately implies this full-height upper bound, **every such admissible order must occur** in those fields. Exclusion of the original curve then requires independent analytic nonvanishing in a matching sign and local type, on the actual characters where occurrence would force vanishing. The contact estimate cannot assume the missing-order height bound first in order to obtain the conductor window needed to prove that very absence. For moving fields with class number greater than one the [trace-plane bound](R2119-a-trace-plane-and-a-near-linear-discriminant-bound-for-every-nonprincipal-rotation-field.md) separately gives $p^a\ll |D_K|\log^6(2|D_K|)$.

For all $K$, let $\Lambda$ be the product over all odd nonsplit-normalizer primes of their maximal attained prime powers in [Furio, Theorems 5.1 and 5.2](https://arxiv.org/pdf/2412.10340). An independently established upper bound $H\le p^{1+o(1)}$ also gives $\Lambda/p\le p^{o(1)}$, including integral $J$. Indeed Theorem 5.2 bounds $\Lambda$ by $14400(h_F+22.5)(h_F+40)^{0.907\,\delta(h_F)}$ with $\delta(x)\to0$, and $h_F^+\ll1+H$. Along $\Lambda\ge p\to\infty$, that theorem forces $h_F\to\infty$. Thus the same height alternative gives occurrence at every admissible order if a second depth at $p$ is present, or if the other attained factors have product $\ge p^\eta$ for a fixed $\eta>0$ along an unbounded sequence. The author's [8 December 2026 version](https://arxiv.org/abs/2412.10340v5) records acceptance in the *Annales de l'Institut Fourier*. None of the local-to-global estimates (1), (6), (7) assumes this upper height alternative.
