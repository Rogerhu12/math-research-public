# The shallowest true two-adic pole support is at least the fourth power of the original Cartan product

Let $E/\mathbf Q$ be non-CM with nonintegral $J=j(E)$ and square reduced denominator. Write $b=\min_{v_qJ<0}v_2(-v_qJ)\ge1$, $T=\prod_{v_qJ<0,\,v_2(-v_qJ)=b}q$, and $P=\prod_{p>37}p^{h_p}$ over all original exceptional primes, with their full nonsplit-normalizer depths. The following two families use exactly the same conclusion.

1. The original two-division sign is $k=\mathbf Q(\sqrt{-d})$, $d=11,19,43,67,163$, and the positive cubic contact $U=1$.
2. Some rational quadratic twist of $E$ is semistable at every prime at least five. 

For every $\epsilon>0$ one has effectively
$$
                             T\gg_\epsilon P^{4-\epsilon}.              \tag{1}
$$
Both families and all deeper poles are uniform. There is no hypothesis on the number, distribution or splitting of poles at the shallowest stratum. The meaning is a bound for every individual original curve. In the second family the previous full small-power comparison fixes $k=\mathbf Q(\sqrt{-3})$ when there is an exception. The result allows the genuine shallowest support itself to be arbitrarily large.

## 1. Recovering a single joint frame for the full product

Set $S=\{2,3,d\}$ in the five fields and $S=\{2,3\}$ in the semistable family. All original poles avoid $S$ whenever there is an exception: $2,3$ are excluded by the original Tate criterion, and at a prime ramified in the two-division sign an even pole has even valuation of $J-1728$. Thus $(T,\prod_{q\in S}q)=1$. The normalization at primes off $S$ gives one twist $E_0$ with good reduction at the nonpoles and multiplicative reduction at the poles. Indeed the odd-to-six primes of odd contact with $J-1728$ must divide the sign discriminant, $U=1$ in the five fields, and the semistable family already supplies a suitable twist.

For the five fields the [same-CM and two-division theorem](R2118-detecting-all-depths-except-simultaneous-two-and-Cartan-congruences-to-CM.md) gives an effective absolute bound for the *product* of all prime powers outside its matching set since $D=|\mathrm{disc}\,k|$ and $U$ are fixed. Every matching power is assigned to one $A$ on its fixed finite list of rational CM quadratic twists for $k$, after the same normalization of $E$. Group powers assigned to the same rational isogeny class, multiply them by CRT, and call their product $P_A$. In that group $E_0[P_A]\simeq A[P_A]$ and $E_0[2]\simeq A[2]$, with original quotient $k$ throughout. A rational isogeny of fixed degree does not automatically act invertibly at all $p^h$: in this grouping a twist by the character of $k$ is identified by complex multiplication by $\sqrt{-d}$, of degree $d$, and the only possibly noninvertible prime $d$ is ramified in $k$ whereas an original representation prime is inert. Thus combining those two twist classes loses no power. Alternatively retain only matching rational twists of the original fixed full-ring reference, modulo the same $k$-twist as just justified. At $2$ the degree $d$ is odd.

For any pair of still distinct twist classes their ratio is a quadratic character $\beta$ different from $1,\chi_k$. The two-division field $W$ is their common $S_3$ field, with unique quadratic subfield $k$. The quadratic extension of $\beta$ is disjoint from $W$, so some fixed rational prime $r\notin S$ has Frobenius a three-cycle on $W$ and $\beta(r)=-1$. It cannot be a pole of $E_0$: a Tate curve at odd residue characteristic whose pole order is even has unramified two-torsion and triangular Frobenius, never a three-cycle. It is split in $k$, hence is none of the matching representation primes. The two CM traces there are opposite odd integers. If both group products exceed $4\sqrt r$, both CM integer traces must equal $a_r(E_0)$, an impossibility. There are only finitely many pairs and the primes are effectively found by enumeration or Chebotarev. Consequently, with a fixed effective loss, $P\ll P_A$ for one single surviving $A$ whenever $P$ is sufficiently large. Explicitly at most one group exceeds the maximum threshold, and the product of all other groups is bounded by that fixed threshold to the number of groups. If every group is below the threshold then $P$ is already absolutely bounded. The semistable family has a single $A$ over its full product already, by [the full small-power comparison](../notes/2026-12-08-the-full-two-and-three-power-comparisons-at-the-original-poles.md). Its four cubic point fields are those of the radicands $2,3,6,12$, so its $S_3$ field also belongs to a fixed finite list.

If $b\ge4$ the [four-level theorem](../notes/2026-12-08-four-small-division-levels-detect-every-original-cartan-field.md) at level sixteen gives an effective absolute bound for $P$, because $T_{16}=1$ and $UR$ is bounded in both families. We need only $b=1,2,3$. In the five fields the full representations on $E_0[2^b]$ are unramified off $S$, including at every pole by the divisibility of the Tate exponent by $2^b$. Their finite target is bounded; Hermite–Minkowski and the local different bound therefore give a finite effective list of possible representations, and likewise for $A[2^b]$. Their residual two-dimensional module is absolutely irreducible: a three-cycle has two distinct eigenlines over $\overline{\mathbf F}_2$, and a transposition swaps them. If their trace functions differ, a fixed unramified rational prime $r\notin S$ detects this on the joint finite field. Such $r$ may be taken split or inert as dictated by its witnessing class. At a good prime, equality on $P_A$ gives an integer trace difference divisible by $P_A$ when $r\nmid P_A$. If $r\mid P_A$, the fixed prime is inert in $k$, and $A$ has trace zero there. The original curve has good supersingular reduction at $r$ whenever it is good at its original exceptional representation prime, so also has trace zero, contrary to the chosen discrepancy. Equivalently one can choose **two distinct** fixed discrepancy primes in the same witnessing class. If one or both are representation primes, assign each original prime power to a witness unequal to its underlying prime. For each witness the product assigned to it divides the true trace difference in the good case, or $r-\chi_k(r)$ in the pole case by the original Tate test. Thus $P_A$ is effectively bounded in all discrepancy cases, without needing any test at a representation prime. This latter two-prime argument works even when one of the fixed primes is a pole. At a pole the integer $r-\chi_k(r)$ is positive, and at a good prime the trace discrepancy is nonzero by the chosen mod-$2^b$ witness. 

If the trace functions agree everywhere, the two finite-ring representations are integrally conjugate at this level. Here is a direct verification. Write $R_b=\mathbf Z/2^b$. Choose four group elements whose residual matrices form a basis of $M_2(\mathbf F_2)$ by absolute irreducibility and Burnside; their matrices form bases of $M_2(R_b)$ for either representation because the residual modules are already identified. The Gram matrix for the trace pairing on either basis is the same by equality of the traces of products, and it is invertible over $R_b$. The linear map identifying the two bases now identifies every group matrix, by computing its four pairings. Products of basis elements are group matrices, hence the map is an algebra automorphism. It is inner: the image of $e_{11}$ defines a rank-one direct summand of $R_b^2$ (by reduction), complementary to the image of $e_{22}$, and the two transported off-diagonal matrix units mutually identify the summands. Transporting compatible generators gives a conjugating basis. We may now choose one true common frame on $E_0[2^b]$ and $A[2^b]$. The semistable comparison already provided it. In the rest of the proof all discarded bounded cases satisfy (1) by enlarging its constant.

## 2. The actual first disagreement at every shallow pole

Lift the common bases to the $2$-adic Tate modules and write
$$
 \rho(g)\tau(g)^{-1}=1+2^b z(g)\pmod {2^{b+1}},\qquad B_g=\bar\rho(g)=\bar\tau(g).
$$
Then $z(gh)=z(g)+B_g z(h)B_g^{-1}$. Equality of determinants gives $\mathrm{tr}(z(g))=0$ even at $b=1$. In this three-dimensional space use the basis
$$
 N_1=e_{12},\qquad N_2=e_{21},\qquad
 N_3=\left(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\right).
$$
These are the unique nonzero rank-one nilpotents on the three respective lines of $\mathbf F_2^2$, meaning each has that line as both image and kernel. Their sum is the identity, they are linearly independent and conjugation by $S_3$ permutes them. Writing $z(g)=\sum_i z_i(g)N_i$, the map $\ell(g)=\sum_i z_i(g)$ is therefore a genuine additive quadratic character of the rational Galois group. It is a projection onto the scalar summand, not the ordinary matrix trace. For $N_i=v_i f_i$ with $\ker f_i=\langle v_i\rangle$ one has
$$
       \mathrm{tr}(N_i B)=f_i(Bv_i)=
       \begin{cases}0&B\text{ fixes the }i\text{th line},\\1&\text{otherwise}.\end{cases}
$$
In particular at a three-cycle, $\mathrm{tr}(z(g)B_g)=\ell(g)$ and the two-dimensional subspace of even coefficient sum gives exactly zero. Changing lifts can add a coboundary $C-B_gCB_g^{-1}$; after multiplying by $B_g$ its ordinary trace vanishes. The test is valid in any one of the actual compatible frames.

At a pole $q\notin S$ normalized multiplicative Tate inertia has its single upper-right coefficient $(-v_qJ)$ times a surjective tame two-adic character in an integral Tate basis. The CM curve is good there. For $v_2(-v_qJ)>b$ both sides have trivial inertia on level $2^{b+1}$. At $q\mid T$ some generator of inertia instead gives $z=N_i$, for the residual toric line; thus $\ell=1$ there. All remaining primes off $S$ are good. It follows that $\lambda_{\mathbf Q}=(-1)^\ell$ is the quadratic character of the rational square class $\kappa T$, with $\kappa$ in a fixed finite list supported on $S$ and the sign.

Let $\omega$ be either nontrivial cubic character of $\mathrm{Gal}(W/k)$, where $W=\mathbf Q(E_0[2])$. Let $\lambda=\lambda_{\mathbf Q}\circ N_{k/\mathbf Q}$ on ideals away from $ST$ (using $ST$ as shorthand for the union of $S$ and the primes dividing $T$). An ideal prime with $\omega(\mathfrak r)\ne1$ necessarily has degree one: at a rational inert prime Frobenius is a transposition in $S_3$, and its square is trivial in the subgroup over $k$. At such degree-one primes the underlying rational $r$ is split in $k$ and a three-cycle on the common two-torsion. It is a good prime of both original and reference curves and is none of the primes of $P_A$. For $4\sqrt r<P_A$, the two actual integer traces agree by Hasse and comparison at $P_A$. Their difference divided by $2^b$ is $\mathrm{tr}(z(g)B_g)$ modulo two. Thus
$$
 \omega(\mathfrak r)\ne1,\quad N\mathfrak r<P_A^2/16
             \quad\Longrightarrow\quad\lambda(\mathfrak r)=1
                         \qquad (\mathfrak r\nmid ST).                \tag{2}
$$
In particular no bad-prime mass estimate or removal of representation primes is needed. At every $q\mid T$ all primes of $k$ above $q$ occur simply in the conductor of $\lambda$ (and of $\lambda\omega$). At a split prime it is the usual nontrivial quadratic residue character on both factors; at an inert prime it is the nontrivial quadratic character on $\mathbf F_{q^2}^\times$ obtained by the surjective residue norm to $\mathbf F_q^\times$. Thus the varying conductor norm is $T^2$ times a bounded factor. Outside $T$ all factors, including those of $\omega$, are from a fixed list.

The full three-dimensional cocycle also has a useful interpretation independent of (2). The three-element permutation module above is induced from the stabilizer of one residual line. By Shapiro the cohomology class gives one quadratic character of the corresponding cubic point field. At $q\mid T$ each component on tame inertia is zero except that of the one toric line. Frobenius fixes that line because it preserves the Tate torus; the corresponding prime ideal has residue degree one. Under local restriction and Shapiro the cubic character in question (a character of order two over a cubic field) therefore ramifies at just that one prime above $q$. Its nonfixed conductor norm is exactly $T$. At an unramified Frobenius, the value of the induced-sign character on an orbit is the sign on the prime of that orbit, namely the sum of the cocycle coordinates around that cycle. Thus the first trace test at a transposition reads the sign on the degree-two prime; at a three-cycle it reads the sign on the degree-three prime. The analytic argument below uses the rational scalar projection and its pullback to $k$, whose conductor norm is $T^2$.

## 3. Effective short sums and nonnegative rational coefficients

Write $\nu=\lambda\omega$ and use a star to delete primes above $ST$ from all Euler products. At each undeleted prime compare the two multisets $\{1,\lambda\omega\}$ and $\{\lambda,\omega\}$. They coincide if either $\lambda=1$ or $\omega=1$. Consequently the ideal coefficients of
$$
 V_+(s)=\zeta_k^*(s)L^*(s,\nu),\qquad V_-(s)=L^*(s,\omega)L^*(s,\lambda)  \tag{3}
$$
agree on **every** ideal of norm $<P_A^2/16$ by (2), including powers and composites. For the plus side, after summing coefficients with the same rational norm, all coefficients are real and nonnegative: at a split rational $r$ the two values of $\nu$ are $v,\bar v$. With $X=r^{-s}$ the factor $(1-X)^{-2}/((1-vX)(1-\bar v X))$ for $\mathrm{ord}(v)=1,2,3,6$ equals, respectively,
$$
 (1-X)^{-4},\quad(1-X^2)^{-2},\quad[(1-X)(1-X^3)]^{-1},\quad
 \frac{(1+X)(1+X+X^2)}{(1-X)(1-X^6)}.
$$
At inert $r$ both characters are one over its squared norm, giving $(1-X^2)^{-2}$. Ramified primes of $k$ have been deleted. Nonnegativity is asserted after grouping by rational norm; the actual agreement below the threshold was stronger and held ideal by ideal.

We recall precisely the short-sum input from [the squarefree pole factors, §IV](R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md). For $\mu=\lambda$ or $\nu$ and any fixed $\delta>0$, uniformly over $T$,
$$
 \sum_{N\mathfrak a\le y}\mu^*(\mathfrak a)\ll_\delta yT^{-c_\delta}
             \quad (y\ge Y=T^{1/2+\delta}),\qquad
 L^*(1,\mu)=\sum_{N\mathfrak a\le Y}\frac{\mu^*(\mathfrak a)}{N\mathfrak a}
                      +O_\delta(T^{-c'_\delta}).                   \tag{4}
$$
Here and below the positive constants can be found effectively, for each $\delta$. For clarity we give the transfer of the complete moment, domain and tails from that proof. Each of the six imaginary quadratic fields has class number one and finite unit group. Sum over principal generators in a scaled disk for its fixed complex lattice and divide by the number of units; the **full** Hecke character is well defined on the ideal. Separate the bounded modulus at $S$ into residue classes first. On the remaining modulus $T\mathcal O_k$, the variable characters for both $\mu$ have exactly the nontrivial quadratic factor on every residue-field factor specified above. The possibly complex fixed $\omega$ now only changes fixed residue weights of modulus at most one. For the $2j$th moment of $V$ rational shifts one has, with $Q=T^2$,
$$
  \sum_{x\bmod T\mathcal O_k}\left|\sum_{v\le V}\chi(x+m_0v)\right|^{2j}
      \ll_{j,\gamma}Q^\gamma(QV^j+TV^{2j}).
$$
Here $m_0$ is a fixed multiple of all fixed moduli, coprime to $T$. In the moment expansion tuples with no singleton shift contribute $O_j(QV^j)$. At a singleton, the finite-field Weil bound saves the square root at each residue field where that shift does not collide, giving $O_j(q)$ at each rational $q\mid T$ without collision. In the possible collisions the additional rational factor is at most $\gcd(T,\prod_{a\ne i}(v_i-v_a))$ for the singled-out index $i$. Assign each prime of a squarefree divisor to one difference. Once $v_i$ is fixed, a nonzero difference divisible by $d_a$ allows $\ll V/d_a$ choices (none when $d_a\ge V$). This yields the displayed total, with effective divisor bounds.

For the averaging, let $V=\lceil T^{1/j}\rceil$, $\kappa=\delta/100$, take $j$ sufficiently large in terms of $\delta$, and average lattice multipliers of norm at most $A=\min(y/(C V^2 T^{2\kappa}),T^2/(C y))$ for $T^{1/2+\delta}\le y<T^{1+\kappa}$. Boundary translation by $m_0uv$ costs $O((1+|m_0uv|)\sqrt y+|m_0uv|^2)$. With large fixed $C$ the boundary saves a power and $yA\ge T^{1+3\kappa}$. The standard multiplication energy in §IV is $\ll yA T^{o(1)}$: a congruence between products differing by absolute norm $<T^2$ is an actual equality, and ideal factorizations with finite unit multiplicity give the divisor bound. There are $\gg A T^{-o(1)}$ multipliers prime to $T$; e.g. count by inclusion-exclusion on ideals of the fixed planar lattice, with error $T^{o(1)}(1+\sqrt A)$, harmless since $A$ exceeds a fixed positive power here. Hölder and the displayed moment give a relative error bounded by
$$
 O(T^{-\kappa})+T^{o(1)}
       \left(\frac{T+T^2/V^j}{yA}\right)^{1/(2j)} .
$$
For $y\ge T^{1+\kappa}$ use $u=1$ and the lattice bound $O(1+y/T^2)$ per residue class, replacing the factor $(T+T^2/V^j)/(yA)$ by $(T+T^2/V^j)(1/y+1/T^2)$. This gives (4)'s short sum through $y=T^8$. The complete period of the nontrivial variable character on the full lattice modulo $m_0T$ has zero sum. Tiling the disk with full-period parallelograms gives the tail bound $O(T\sqrt y+T^2)$, uniform on a fixed residue class too. Beyond $T^8$ this is summable after partial summation for the value at one. Up to that point the power saving integrates with only $O(\log T)$ loss. Primes over $T$ are already removed by zero extension of the variable characters; the extra deletions at $S$ are bounded. This proves (4), including for the nonreal character $\nu$.

For the fixed factors the same lattice count, or elementary Möbius deletion of the primes above $T$, gives for $y\ge1$
$$
 \sum_{N\mathfrak a\le y}1^*(\mathfrak a)=c_T y+O_\gamma(T^\gamma(1+\sqrt y)),\qquad
 \sum_{N\mathfrak a\le y}\omega^*(\mathfrak a)=O_\gamma(T^\gamma(1+\sqrt y)).
$$
The fixed nontrivial finite-order character has complete period zero; in the trivial case $c_T=\operatorname{Res}_{s=1}\zeta_k(s)\prod_{\mathfrak q\mid ST}(1-N\mathfrak q^{-1})\gg_\gamma T^{-\gamma}$ effectively. The number of squarefree ideal divisors of the removed support is $\ll_\gamma T^\gamma$. In the trivial sum, replacing the incomplete main-term divisor sum by the full Euler product costs at most $O_\gamma(T^\gamma)$, since a removed divisor with norm $>y$ contributes less than one. All constants can be taken uniform on the finite collection of bases and fixed characters.

## 4. An effective lower bound for the mixed value at one

For the primitive characters $\nu$ and $\omega^2$ one has $\nu^2=\omega^2$, which is fixed and nontrivial. For real $\sigma>1$ the Euler products give
$$
        \zeta_k(\sigma)^3 |L(\sigma,\nu)|^4 |L(\sigma,\omega^2)|\ge1.
$$
Indeed at each unramified prime power its logarithm has numerator $3+4\cos\theta+\cos(2\theta)=2(1+\cos\theta)^2\ge0$. When $\nu$ is ramified the numerator is at least $3-1$ even if $\nu^2$ becomes unramified. The fixed $L(\sigma,\omega^2)$ is bounded effectively for $1\le\sigma\le2$ by the fixed-period lattice count, and $\zeta_k(1+\eta)\ll1/\eta$. Thus $|L(1+\eta,\nu)|\gg\eta^{3/4}$ for $0<\eta<1$.

Also $|L'(\sigma,\nu)|\ll\log^2(2T)$ for $1\le\sigma\le2$, with absolute effective constants in these families. Through $T^8$ use the trivial fixed-field count $O(y)$ with partial summation; above it the same complete-period estimate $O(T\sqrt y+T^2)$ applies to the primitive character as well. Indeed on all $q\mid T$ it is primitive, with the remaining modulus bounded and separable into fixed residue classes. This bounds the derivative tail uniformly and justifies evaluation at one. Choose $\eta=(\log(2T))^{-12}$ for sufficiently large $T$. The derivative error is $O(\log^{-10}(2T))$, smaller than the effective lower bound $\gg\log^{-9}(2T)$. At real $\sigma>1$ the rational local factors of the primitive $L(\sigma,\nu)$ are positive: split-prime values come in conjugate pairs, and at a conjugation-fixed prime any unramified value equals its inverse. This uses $\nu^c=\bar\nu$, which follows from the rational quadratic norm character and the anticyclotomic cubic character. Consequently the same strictly positive lower bound holds at $\sigma=1$. Deletions at the fixed set $S$ cost only a bounded positive factor, and at $T$ there were no primitive Euler factors for $\nu$. We conclude effectively that
$$
                       L^*(1,\nu)\gg(\log(2T))^{-9}.                 \tag{5}
$$
No lower bound for an expanding family of real quadratic $L$-values is invoked here.

## 5. The contradiction on actual prime powers

Let $X=T^{1/2+3\delta}$, $Y=T^{1/2+\delta}$, and denote by $B_\pm(X)$ the partial coefficient sums in (3) up to ideal norm $X$. For the portion where the variable-character ideal has norm at most $Y$, use the fixed-factor sums. Its total fixed lattice error is
$$
     O_\gamma\!\left(T^\gamma(\sqrt{XY}+Y)\right),
$$
since the absolute count of ideals is $O(y)$. For the remaining portion the complementary fixed ideal has norm at most $X/Y$. For each such ideal the variable interval is $(Y,X/N\mathfrak a]$, and (4) bounds its sum by $O(T^{-c_\delta} X/N\mathfrak a)$. Summing costs $O(T^{-c_\delta}X\log(2X))$. The positive main term from the first portion is $c_T X \sum_{N\mathfrak a\le Y}\nu^*(\mathfrak a)/N\mathfrak a$. By (4) it equals $c_T X L^*(1,\nu)+O(XT^{-c'_\delta})$. The minus side has no fixed main term. Choose $\gamma$ sufficiently small in relation to $\delta,c_\delta,c'_\delta$; the power gap $Y/X=T^{-2\delta}$ and (5) imply, for all effectively sufficiently large $T$,
$$
                  B_+(X)-B_-(X)=c_TX L^*(1,\nu)+o(c_T X L^*(1,\nu))>0.
$$
If $X<P_A^2/16$ this contradicts (2) and the equality of every ideal coefficient up to $X$. We obtain $P_A\le4T^{1/4+3\delta/2}$ for sufficiently large $T$. For bounded $T$ there are only finitely many $\lambda,\omega$. Their joint character on $G_k$ has full $C_2\times C_3$ since $\lambda$ is ramified at $T>1$ and $\omega$ has order three. An effective Chebotarev prime with both characters nontrivial has rational degree one and (2) bounds $P_A$ effectively. With $P\ll P_A$ from §1, taking $\delta$ small in terms of the desired positive $\epsilon$ yields (1). Every loss in this proof is independent of all deeper pole primes.

The analysis and the resulting support growth do not bound $T$ from above. Thus arbitrarily large physical shallow support and the absolute exceptional-prime problem remain open.


## Independent verification and scope

The complete research proof was read at immutable commit `4e33aad4baaac3d66a5e587e7e1c62a6349f23bd`, blob `485297e815d15ac641dc95520106f1e8b0a22076`, and compared byte for byte with the frozen source. The root independently checked the grouping of **entire** prime-power products, the two distinct finite-level witnesses at possible representation primes or poles, and the integral trace-pairing conjugacy argument. It also checked the three nilpotent basis vectors and their scalar projection, the true conductor at every shallow pole, the finite-field moment over both split and inert residue fields, the ranges of the multiplier norm and boundary errors, the period tail, and the effective lower bound for the mixed sixth-order value at one. A separate global review checked the analytic comparison and its uniformity. No ineffective real-character lower bound is used in this theorem.

The finite-group comparison inputs are the [simultaneous two-and-Cartan theorem](R2118-detecting-all-depths-except-simultaneous-two-and-Cartan-congruences-to-CM.md), the [complete two- and three-power comparison](R2118-the-full-two-and-three-power-comparisons-at-original-poles.md), and the [four small levels](R2118-four-small-division-levels-bound-all-original-Cartan-depths.md). The all-pole two-adic comparison and odd class numbers in the five fields are also recorded in [their full proof](R2118-dyadic-lifts-and-odd-class-numbers-for-the-five-CM-fields.md). The short-sum argument above supplies its transfer from the previously proved fixed quadratic-lattice estimate; the stated bound concerns the actual support `T`, not the size of an auxiliary test prime or a density among new curves.

The Shapiro character over the cubic field has varying conductor norm `T`, but the analytic character used for (1) has norm `T²`. A least ideal prime for the former need not have a Frobenius orbit that the trace comparison detects. No stronger exponent is inferred merely from that smaller conductor. The theorem permits `T` to grow without bound and does not establish an upper bound for it. The arbitrary positive-contact and original half/point conditions in [open.md](../open.md) and [GAPS.md](../GAPS.md) remain open.
