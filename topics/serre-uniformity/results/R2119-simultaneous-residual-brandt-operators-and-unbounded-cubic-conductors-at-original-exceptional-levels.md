# Simultaneous residual Brandt operators and unbounded cubic conductors at original exceptional levels

Fix the original small inertia case of [R66](R66-cubic-conductor-nonvanishing-and-tate-primes.md): the rational non-CM curve has residual image the full nonsplit Cartan normalizer at the prime $p>37$, and the inertia image at $p$ is $C^3$. Its normalizer field is the imaginary quadratic field $K$, inert at $p$. Its actual order-three anticyclotomic character $\eta$ has exact ring conductor $c$ prime to $p$. Its splitting field over $\mathbf Q$ is an $S_3$ extension $L$ with quadratic field $K$. The ordinary class group of an order and the character here are those of the original point.

**Level 41 theorem.** Put $p=41$. Suppose $\mathcal O_K^\times=\{\pm1\}$ and $c>1$ is squarefree and prime to $6pD_K$. Write $\chi=\chi_K$. In the integral supersingular divisor module at 41, let $G_1$ be the sum of the reductions of the CM ideal classes of $\mathcal O_K$, taking one fixed prime above 41. Use the order $0,3,32,28$ of supersingular $j$'s. Set $V=\ker(\deg)$ in this module modulo three, and put $v=G_1-\deg(G_1)[0]$ modulo three. On $V$ the prime-to-41 Hecke algebra acts through the field $\mathbf F_{27}$; denote the action of $T_q$ by $a_q$. If

$$
       v\ne0,\qquad a_q\ne 1+\chi(q)\quad\text{in }\mathbf F_{27}
                    \quad\text{for every }q\mid c,

$$
then the original non-CM point cannot exist. There is no bound on $c$, its number of prime factors, the denominator of the original $j$, or auxiliary multiplicative reduction primes.

For example take $K=\mathbf Q(\sqrt{-11})$. There are two positive-density sets of primes, inert and split respectively in $K$, such that **every** nonempty product of distinct primes drawn from their union satisfies these inequalities. Every such product really is the exact conductor of primitive cubic ring characters of this $K$, and the exclusion applies to each possible original choice of character. The conditions prescribe arithmetic conductors in an unbounded range. They do not assert the existence of points to be excluded.

We also give an effective finite candidate set for the original $j$'s at any fixed small-inertia level when at least one ordinary cubic period is nonzero. Section 5 gives simultaneous mixed-conductor nonvanishing for any finite set of levels satisfying its elementary maximal-order packet condition. In particular one pair of sets excludes all four levels 41,47,59,83 over the same Cartan field of discriminant −7.

## 1. An integral calculation at 41

Let $M=\mathbf Z[\mathrm{SS}_{41}]$, on the geometric supersingular $j$'s, with the Hecke operator counting cyclic subgroups with multiplicity. The ordinary classical modular polynomial of degree two, reduced modulo 41 and written in $Y$, is

$$
 Y^3+(-X^2+12X-9)Y^2+(12X^2+23X+27)Y+(X-3)^3.

$$
The integer polynomial is displayed in [Sutherland's classical modular polynomial tables](https://math.mit.edu/~drew/ClassicalModPolys.html). Direct substitution at $0,3,32,28$ gives respectively

$$
 (Y-3)^3,\quad Y(Y-32)^2,\quad (Y-3)^2(Y-28),\quad (Y-32)(Y-28)^2.

$$
Here $j=0$ is supersingular since $41\equiv2\bmod3$. Its neighbors and their neighbors are supersingular. The mass formula is $\sum 1/w_j=(41-1)/12$, with $w_0=3$ and the other $w_j=1$ (1728 is ordinary). These four vertices therefore exhaust the set. The polynomial counts actual geometric cyclic subgroups including repeated target invariants. On column divisors the matrix is

$$
 \begin{pmatrix}0&1&0&0\\3&0&2&0\\0&2&0&1\\0&0&1&2\end{pmatrix}.

$$
Successive leading minors of $XI-T_2$ are $X,X^2-3,X(X^2-7)$, and $(X-2)X(X^2-7)-(X^2-3)$. Dividing the last by the degree eigenvalue factor $X-3$ gives $X^3+X^2-5X-1$. Its reduction has no root at $0,1,2$, hence is irreducible over $\mathbf F_3$, and the integer polynomial is irreducible over $\mathbf Q$ as well. Thus $V$ is a one-dimensional space over $\mathbf F_3[T_2]\simeq\mathbf F_{27}$. Every $T_q$ preserves $V$ and commutes with $T_2$, so acts there by a scalar $a_q$. In particular $a_2\ne0$.

The primitive Eisenstein divisor is $e=[0]+3[3]+3[32]+3[28]$. Indeed its coefficients are proportional to $1/w_j$, and duality of cyclic isogenies gives $T_qe=(q+1)e$. Its degree ten is a unit at three, hence the full module splits into degree zero and this line over $\mathbf Z_3$, with $\bar e=[0]$. The expression defining $v$ is exactly the cuspidal projection. Over $\mathbf Q$ prime-level Brandt–Jacquet–Langlands, as in [R153 §2](R153-one-rational-cubic-spectrum-and-class-number-growth.md), identifies $M^0$ with the three-dimensional new spectrum at 41. The irreducible cubic just calculated makes this a single coefficient Galois orbit. No database determination of the orbit is needed.

## 2. Reduction of a cubic Gross period, with the horizontal terms included

For a positive conductor $d$ prime to $p$, write $G_d$ for the sum of the CM classes of the order $\mathcal O_d$ in the same supersingular module, using coherent CM embeddings and reduction. All sums count classes before reducing their geometric $j$-invariants. If $q\nmid dpD_K$, the isogeny description gives

$$
             G_{dq}=(T_q-1-\chi(q))G_d .

$$
To verify the exact integral multiplicities, over characteristic zero the index-$q$ sublattices of an invertible CM lattice are the $q+1$ lines modulo $q$. The $\mathcal O_d$-stable ones number two when $q$ splits and zero when $q$ is inert. In the two horizontal cases their targets act by multiplication by the two prime ideal classes, so each permutes the classes in $G_d$. Every other lattice has multiplier order of conductor $dq$. It has a unique ascending neighbor: extending its lattice to $\mathcal O_d$ gives its index-$q$ over-lattice because at $q$ the order changes from $\mathbf Z_q+q\mathcal O_{K,q}$ to $\mathcal O_{K,q}$. Thus all target classes of conductor $dq$ occur once, up to homothety; the only units $\pm1$ fix every subgroup. Good reduction after finite extension and $q\ne p$ preserve this identity of the sums. It also holds in the oriented ideal-class interpretation of [R76](R76-three-point-fibres-and-cubic-nonvanishing.md), since the $q$-isogenies preserve the chosen orientation at $p$.

Reduce the period $P_\eta=\sum_{a\in\mathrm{Pic}(\mathcal O_c)}\eta(a)^{-1}[x_a]$ modulo $(1-\zeta_3)$. Every weight becomes one, hence the reduction is $G_c\bmod3$. Its cuspidal projection at level 41 is exactly $\prod_{q\mid c}(a_q-1-\chi(q))v$. If this is nonzero, then $P_\eta\ne0$ for every exact order-three character of conductor $c$. By R76 and [R69 §5](R69-forgetful-maps-and-unconditional-rank-zero-quotient.md), at least one newform has nonzero Rankin value and then so do all its coefficient conjugates. At 41 this means the entire $J_0(41)$ orbit. For the actual $L$, [R69 §6](R69-forgetful-maps-and-unconditional-rank-zero-quotient.md) gives

$$
       J_0(41)(L)\otimes\mathbf Q=J_0(41)(K)\otimes\mathbf Q.

$$
Moreover [R92](R92-small-level-fourier-units-and-actual-integrality.md) already turns *any* nonzero actual cubic period into integrality at 41,47,59,83. The complete proved [R109](R109-four-small-level-integral-points-by-complete-real-covers.md) classification gives only CM integral points at those four levels. Thus the nonvanishing above excludes the original non-CM point, regardless of its denominator.

## 3. Unbounded split and inert conductors really occurring in ring class theory

For $K=\mathbf Q(\sqrt{-11})$, $h_K=1$, its units are $\pm1$, and 41 is inert since $41\bmod11=8$ is a nonsquare. Its CM invariant is $-32768$, reducing to $32$, so $v=[32]-[0]\ne0$. The prime 2 is inert and unramified in $K$.

To specify the positive-density sets precisely, take the mod-three representation of the attached newform at the place selected by the embedding of the Hecke operators on $V$. This place exists integrally: the integer $T_2$ polynomial above has separable irreducible reduction of degree three, hence $\mathbf Z_3[T_2]$ is the ring of integers of the unramified cubic extension. The entire local Hecke order lies in this same ring because its fraction algebra is that cubic field and its eigenvalues are integral. Thus the residual eigenvalues of the newform equal $a_q$ under the chosen identification. Its residual two-dimensional representation $\bar\rho$ has determinant the mod-three cyclotomic character and Frobenius trace $a_q$. Take its finite image field composited with $K$. At 2 the representation is unramified. Choose $\gamma=\mathrm{Frob}_2$ in this compositum. Excluding $2,3,11,41$, take the primes with Frobenius conjugate to $\gamma$, respectively $\gamma^2$. Each class has positive density. In the first case $q$ is inert and $q\equiv-1\bmod3$, and the required difference is $a_2$. In the second case $q$ splits and $q\equiv1\bmod3$. The trace of a square of a two-by-two matrix is the square of its trace minus twice its determinant. Here

$$
       a_q-2=a_2^2-2\cdot2-2=a_2^2\ne0\quad\text{in characteristic three}.

$$
Every product specified in the theorem satisfies the criterion. For a squarefree product $c$ of these primes the ring-class exact sequence, $h_K=1$, and the scalar units identify its class group with $\prod_{q\mid c}(\mathcal O_K/q)^\times/\mathbf F_q^\times$. Each factor is cyclic of order $q-\chi(q)$, divisible by three. Choosing a character of order three nontrivial on each factor produces characters of exact conductor $c$. In particular these are nonempty conductor families of arbitrarily many arbitrarily large primes.

## 4. The actual three colored divisors; an effective finite set at arbitrary fixed level

At any fixed small-inertia level $p$, let $f$ be any prime-level newform orbit for which the actual cubic period is nonzero. On the standard marked curve $X(p)$ over $\mathbf Q(\zeta_p)$, fix a nonsplit Cartan and two of the three $C^3$-orbits $S_0,S_1$ of lines. The line maps are $\pi_i:X(p)\to X_0(p)$, and $A_f$ is the optimal $\mathbf Q$ quotient of $J_0(p)$, with quotient map $\beta_f$. Consider the genuine morphism

$$
          \Phi_f(x)=\beta_f\big[\sum_{i\in S_0}\pi_i(x)
                                     -\sum_{i\in S_1}\pi_i(x)\big].

$$
None of the choices here depends on the original $E$. One may take all conjugate Cartans, line labels, and pairs in the finite list. The morphism is nonconstant: by the Gram formula [R69 §2](R69-forgetful-maps-and-unconditional-rank-zero-quotient.md), its induced Jacobian map composed with $\pi_i^*$ for $i\in S_0$ equals $\frac{p^2-1}{2}\beta_f$, since the coefficient vector has sum zero. This is nonzero.

Choose a geometric marking of the original $E[p]$ of the prescribed pairing, taking its Cartan and colors to one of those choices. At this standard point the actual three colored divisors $C_a=\sum_{i\in S_a}(E,i)$ are permuted through $S_3$, so their differences in $A_f$ belong to $A_f(L)$, even though the marking itself may need a much larger field. By R69 §6, $A_f(L)\otimes\mathbf Q=A_f(K)\otimes\mathbf Q$. Therefore each projected difference is torsion: the order-three cycle acts trivially on the rational vector space, and the three cyclic differences have sum zero.

This yields an effective finite set depending only on $p$ containing every such original $j$. Indeed put $g=\dim J_0(p)$ and $N=(252^{2g})!$. In any field of degree at most six the prime-to-two part of the order of each torsion point on $A_f$ is at most $9^{2g}$ by good reduction at two and the Weil bound over residue degree at most six; the two-primary part is at most $28^{2g}$ by good reduction at three. Thus $N$ kills the point. Each $([N]\Phi_f)^{-1}(0)$ is finite. Their finite union over the labels and the finitely many prime-level orbits, projected by $j$ and intersected with $\mathbf Q$, is the claimed finite set. All maps here are effective: use a Weierstrass equation and its division polynomials to compute the marked curves on a dense open, take the line quotients by the finite cyclic subgroups, and use divisor classes on the resulting smooth projective $X_0(p)$. One can replace $\beta_f$ by an integral nonzero multiple of the rational Hecke projector on $J_0(p)$: modular symbols give the rational eigenspace decomposition, a finite collection of prime Hecke operators distinguishing the orbits gives the projectors by interpolation, and each of those correspondences comes from the same cyclic subgroup equations. Equations for the Jacobian and equality of fixed-degree divisor classes are effective by Riemann–Roch. Clearing denominators, computing the zero-dimensional loci on the noncuspidal open, and eliminating to $j$ gives finite polynomials. The factorial bound also works with target $J_0(p)$ for these integral projectors. No evaluation of this large bound is used.

There is a stronger exact equality whenever $c$ has a prime $r\ge5$ prime to $pD_K$ where the cubic character ramifies, and $K$ has a ramified prime away from $3p$. At a place of $L$ above $r$, inertia is the cyclic group of order three, so the absolute ramification index is $3<r-1$. Reduction of every torsion point of $A_f(L)$ is injective there. Indeed the formal kernel is torsion-free: its prime-to-$r$ multiplication is invertible and its formal logarithm is an isomorphism on parameters of valuation $>1/(r-1)$, which includes the maximal ideal here. Inertia fixes the reduction of each difference, hence fixes the difference itself. It cycles its two colors to the next consecutive pair, so all cyclic differences are equal and three times each is zero. Each difference lies over $K$. A reflection transposing its two colors negates it. Inertia at a ramified prime of $K$ outside $3p$ acts on this difference by minus one but acts trivially on $A_f[3]$ by good reduction. The difference vanishes. The effective candidate fibers in this case need only $\Phi_f=0$.

At 41 for the conductors of §3 this applies to the full $J_0(41)$, with 11 the last ramified prime. It gives a second direct integrality check. At any prime $\ell\ne41$ where $j(E)$ has a pole, after passing to a split Tate extension one cyclic subgroup is $\mu_{41}$ and the other 41 are transverse. The corresponding points approach the two distinct cusps of $X_0(41)$, with one line alone approaching its cusp. Select its color and another. The specialized class of their difference is therefore $\pm([0]-[\infty])$. The cusp class over $\mathbf Q$ has exact order $\operatorname{num}((41-1)/12)=10$ by Ogg–Mazur; at least its prime-to-$\ell$ part remains nonzero in good reduction. This contradicts the exact equality. The own prime is potentially good by R66. R109 then completes the exclusion as before.

## 5. One pair of prime sets for any finite family of levels

Fix an imaginary quadratic field $K$ with units $\{\pm1\}$. Let $\mathcal P$ be any finite nonempty set of small-inertia candidate primes $p>37$ inert in $K$. Thus $p\equiv2\bmod3$. Suppose that for each level the reduction of the maximal-order packet satisfies

$$
             G_{1,p}^0:=G_{1,p}-h_K[0]\ne0
                    \quad\text{in }\ker(\deg:M_p/3\to\mathbf F_3).

$$
This is directly testable on $H_{D_K}\bmod p$ by counting the multiplicities of its supersingular roots. Then there exist two positive-density sets of primes, one split and one inert in $K$, *common to every $p\in\mathcal P$*, with the following property. For every nonempty squarefree product $c$ supported on their union and every actual primitive cubic ring character of conductor $c$, the level-$p$ Gross period is nonzero at every $p\in\mathcal P$. Section 4 applies simultaneously. At each of $41,47,59,83$ in the set this excludes the original non-CM point outright by R92 and R109. The sets avoid $6D_K\prod_{p\in\mathcal P}p$. This is a finite-family statement: its sets of primes need not be held fixed upon enlarging $\mathcal P$.

In particular **one pair of positive-density sets works for all four levels $41,47,59,83$** with the *same* field $K=\mathbf Q(\sqrt{-7})$. Indeed the levels reduce modulo seven to $6,5,3,6$, all nonsquares. Here $h_K=1$ and $j_{-7}=-3375$ is nonzero modulo each level. Every indicated product truly occurs as a ring conductor by the class number one construction of §3. Similarly every finite collection of the allowable primes inert in $\mathbf Q(\sqrt{-11})$ satisfies the packet hypothesis, since $-32768$ is nonzero at every such prime.

**Proof.** Over $\mathbf Z_3$ the Eisenstein vector is proportional to the sum of $w_j^{-1}[j]$. Normalize it to have unit coefficient at $j=0$; all other coefficients are in $3\mathbf Z_3$ since their weights are one or two, whereas $w_0=3$. Its degree is a unit because all other coefficients vanish modulo three. Thus $G_{1,p}^0$ is exactly the mod-three cuspidal projection. Let $\mathcal T_p$ be the commutative finite Hecke algebra acting on the cuspidal Brandt lattice modulo three (one may include the level operator). It is Artinian. Choose a maximal ideal $\mathfrak m_p$ at which the component of $G_{1,p}^0$ is nonzero. An operator with nonzero eigenvalue in its residue field acts invertibly on the complete local component, including any nilpotent layers. The residual prime can be viewed as a prime of the usual integral cuspidal Hecke ring by pullback: its characteristic-zero action agrees on the Brandt and newform spaces by Jacquet–Langlands and is faithful for the prime-level spectrum.

The corresponding residual representation $\rho_p$, in characteristic three, has determinant the mod-three cyclotomic character, is unramified outside $3p$, and has Frobenius traces $T_q\bmod\mathfrak m_p$ at the good primes. It is absolutely irreducible. Indeed [Mazur, *Modular curves and the Eisenstein ideal*, II.9.7 and II.14.1–14.2](https://www.numdam.org/article/PMIHES_1977__47__33_0.pdf) gives the Eisenstein index $\operatorname{num}((p-1)/12)$, prime to three, and the irreducibility of the two-dimensional representation at a non-Eisenstein maximal ideal. II.14.1 explicitly deals with the Fricke sign as well. Irreducibility over the residue field implies absolute irreducibility here: complex conjugation has the distinct eigenvalues $1,-1$, so any invariant geometric line is one of its two eigenspaces already defined over the residue field. The representation is ramified at $p$, since there is no odd absolutely irreducible two-dimensional characteristic-three representation over $\mathbf Q$ unramified outside three (Serre, *Oeuvres*, III, p.710; the precise theorem and location are also given by [Dieulefait–Pacetti, Theorem 1.1](https://link.springer.com/article/10.1007/s13398-023-01478-8)). The inertia image at $p$ is unipotent by semistable reduction of $J_0(p)$; see Mazur II.14.1. Consequently it contains a nonidentity unipotent.

Form the finite Galois compositum of all these residual fields with $K$ and $\mathbf Q(\mu_3)$, with group $G$. For $p\in\mathcal P$ take the normal closure in $G$ of the image of inertia at $p$, and denote its projection in the $p$-th residual representation by $U_p$. It acts trivially on every other listed factor: those modular representations are unramified at $p$, as are the two auxiliary quadratic fields. It therefore supplies the individual subgroup $U_p$ supported on the $p$-factor alone in the total product. The subgroups for distinct levels can be prescribed independently. The two-dimensional representation of $U_p$ is absolutely irreducible. If it preserved a line, that line would be the unique invariant line of the chosen nonidentity unipotent. Normality would then force the entire global group to preserve the same line, contradicting absolute irreducibility.

For the inert set start with the image $t$ of complex conjugation. It acts nontrivially on each of $K,\mathbf Q(\mu_3)$. For each $p$, the matrix algebra spanned by $U_p$ is the entire two-by-two matrix algebra over the algebraic closure by Burnside. The trace pairing with the invertible matrix $\rho_p(t)$ is a nonzero linear functional, so one may choose $u_p\in U_p$ with $\operatorname{tr}(\rho_p(t)u_p)\ne0$. The element $t\prod_p u_p$ meets all conditions simultaneously. Its Frobenius conjugacy class gives positive-density primes with $\chi(q)=-1,\ q\equiv-1\bmod3$ and $T_q$ invertible on each selected local component.

For the split set choose $u_p'\in U_p$ with $\operatorname{tr}(u_p')\ne2$. Such an element exists: otherwise $\operatorname{tr}((u-I)v)=0$ for every $u,v\in U_p$, and the same span and nondegenerate trace pairing give $u=I$ for every $u$, a contradiction. The conjugacy class of $\prod_p u_p'$ gives positive-density primes split in $K$, $q\equiv1\bmod3$, with $T_q-2$ invertible on every selected component. Section 2 now proves the assertion for every product. The local unit argument preserves the same nonzero input even when the integral algebra is not reduced modulo three.

Finally the effective list of §4 bounds the possible *actual* conductors, at each fixed level in this result, within this unbounded abstract family. Each rational non-CM $j$ fixes the projective division field up to isomorphism because quadratic twists have the same projective representation. For the finitely many rational candidates compute the projective division fields using any model of that invariant and extract the cubic Artin conductor in the applicable small-inertia case. Thus all sufficiently large listed conductors are excluded at each fixed such level, even beyond the four levels with complete integral-point classifications. This gives no uniform bound as the level set and the Cartan field vary.