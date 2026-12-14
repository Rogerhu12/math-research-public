# Every fixed rational-point combination that cancels the mixed Frobenius error reduces to the original angle and the cubical Miller boundary has unit constant one

Use the curve $E:y^2=x^3+225$, its primitive function $g$ from [R3406](2026-12-14-the-fixed-simple-pole-cm-source-has-full-additive-spectrum-at-almost-every-auxiliary-conductor-and-the-translated-mixed-logarithms-span-the-whole-two-axis-subspace.md), and the doubly punctured logarithmic sum $W_q(A)$, ordinary sum $U_q(A)$ and coefficient Frobenius $\sigma$ of [R3410](2026-12-14-one-fully-split-auxiliary-ray-has-a-mixed-logarithm-of-exact-frobenius-period-at-every-small-nonzero-rational-point-for-every-sufficiently-large-study-prime.md). The two elliptic coordinates are marked by the split primes above $q$. Let $\Lambda\subset E(\mathbf Q)$ be a fixed free subgroup, and choose two independent points $P_1,P_2$ used for the [semiabelian determinant of R3313](2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md). They may be taken in $\Lambda$. Fix finitely many algebraic coefficients $c_A$ indexed by $A\in\Lambda$, setting absent ones to zero. Exclude their fixed bad primes. Enlarge the fixed Frobenius exponent $h$ so $\sigma$ fixes these coefficients.

**Theorem.** For
$$
                   B_q=\sum_{A\in\Lambda}c_A W_q(A)
 \tag{1}
$$
there are two possibilities.

1. If $c_A+c_{-A}=0$ for every nonzero pair, then $B_q=c_0 W_q(0)$ for every conductor and depth.
2. Otherwise, for a set of study primes $p$ of natural density one and every $a\ge1$, there are infinitely many rational $q$ splitting completely in $K(E[p^a],p^{-a}P_1,p^{-a}P_2)$, with $K=\mathbf Q(\sqrt{-3})$, such that $(\sigma-1)^2 B_q$ is a unit modulo $p^a$. Its third Frobenius difference vanishes. The period of $B_q\bmod p^j$ is exactly $p^j$ for every $1\le j\le a$. At the same $q$ the semiabelian determinant of R3313 and the original modular-symbol integer it measures both vanish modulo $p^a$.

This includes second differences at any fixed base point in the free lattice, and all alternating cube faces at any such base point. The criterion counts coincident points and points opposite under inversion before deciding which case holds. For example the centered odd difference of an even function cancels. The double difference at the origin for two independent points belongs to the second case.

### The actual multiplicative boundary

Let $\omega_E$ be the real invariant differential. Write the primitive weights as $\bar\epsilon(t)=a_{1,t}+\omega_3 a_{2,t}$, where $\omega_3$ is a primitive cube root and both columns consist of rational integers. Their sums are separately zero. Let $T_t$ be the old point with logarithm $\Omega t/f$ and fix a positive integer $M$ killing $E[f]$. For $i=1,2$ take the unique rational function $F_i$ with $F_i(0)=1$ and
$$
            \operatorname{div}F_i=M\sum_t a_{i,t}[-T_t].
$$
These functions exist by the degree and Abel sum on the elliptic curve and are defined over a fixed number field. They have zeros and poles only at the old marked points. One has the identity of logarithmic differentials
$$
                    M g\,\omega_E=d\log F_1+\omega_3\,d\log F_2 .
 \tag{2}
$$
In fact the integer-weighted sum of translates of $E_1^*$ times $dz$ has the indicated residues and purely imaginary periods. For the latter assertion, $\operatorname{Re}(E_1^*(z)\,dz)$ is the differential of the logarithm of the periodic norm of the reduced theta function, by the sigma expression with its real-linear correction. This also proves the assertion for any real linear combination, after cancellation of the nonholomorphic term when the weights sum to zero. The periods of $d\log F_i$ belong to $2\pi i\,\mathbf Z$. Their difference is holomorphic with purely imaginary periods on both generators, hence zero. These are the simple-pole Kronecker differential and the normalized third-kind differential on the fixed elliptic curve. See [Goldstein and Schappacher, §§1–2](https://irma.math.unistra.fr/~schappa/NSch/Publications_files/1981_CGNSchCrelle.pdf) and [Sprang, §5, for the Poincaré-section comparison with logarithmic derivatives of elliptic units](https://doi.org/10.1017/fms.2019.29).

For fixed $P,Q$ take the rational Miller function $h_{P,Q}$ with
$$
       \operatorname{div}h_{P,Q}=[-P-Q]+[0]-[-P]-[-Q].
 \tag{3}
$$
For an ordinary chord it is the vertical line through $-P-Q$ divided by the chord through $-P,-Q$. The tangent and degenerate cases are included by (3). Its scale is arbitrary. Let $R$ run through the doubly nonzero $q$-grid and take integer lifts $w_R$ of $\ell(x_R)\ell(y_R)$ modulo $p^a$. Put $F_{i,q}(Z)=\prod_R F_i(Z+R)^{w_R}$. Then the entire unit identity is
$$
 \prod_{R,t} h_{P,Q}(Z+R+T_t)^{M a_{i,t}w_R}
     =\frac{F_{i,q}(Z+P+Q)F_{i,q}(Z)}
                 {F_{i,q}(Z+P)F_{i,q}(Z+Q)}.
 \tag{4}
$$
To verify its constant as well as its divisor, express $F_i(z)$ as a product of sigma translates with exponents $M a_{i,t}$ times a constant and a linear exponential. Such an exponential suffices because the sum of the exponents is zero and the Abel sum of the divisor is zero in $E$. In the four-point quotient the exponential and the constant cancel. The ratio
$$
        \frac{\sigma_E(z+p_0+q_0)\sigma_E(z)}
                  {\sigma_E(z+p_0)\sigma_E(z+q_0)}
$$
for compatible complex lifts $p_0,q_0$ is periodic in $z$ and has divisor (3). Its constant relative to $h_{P,Q}$ disappears for each $R$ since $\sum_ta_{i,t}=0$. This proves (4) with constant one. The identity for a third difference is the quotient of the two sides of (4) at $Z+S$ and at $Z$. In particular the eight alternating divisors of its rational section generally remain. Changing the angular lifts changes the products by $p^a$th powers. Taking $d\log$ in (4), combining the two columns by (2), and dividing by $M$ gives precisely the double difference of $W_q(Z)\omega_E$ modulo $p^a$. After removing this full boundary its unit ratio is $1$.

There is no hidden $p$-denominator from evaluating these Miller functions at any fixed rational base and shifts for the fully split $q$ above. Outside a fixed finite set of $p$ the old functions, chords and vertical lines, or a fixed function with divisor (3) in their degenerate cases, extend with their prescribed horizontal divisors and without a vertical component. Every argument $R+T_t$ up to a fixed rational shift has a nontrivial $q$-primary projection on the special fiber. Indeed $q$ is coprime to the old conductor, and the reductions of the rational shifts have order dividing $\#E(\mathbf F_p)$. Take $q$ larger than this fixed integer at the chosen $p$. Hence none of the stated zeros or poles meets that argument. The two sides of (4) are actual local units. If a different Miller scale is used, the weighted product is unchanged even when that scale has nonzero valuation.

### Independence of the functions on the rational lattice

The symmetry $W_q(-A)=W_q(A)$ follows from $g(-Z)=g(Z)$, negation of both grid coordinates, and $\ell(-1)=0$. This proves the first assertion. For the converse take a lattice basis $S_1,\ldots,S_r$ and write $A=\sum_i b_{A,i}S_i$. Define
$$
           H(X_1,\ldots,X_r)=\sum_A c_A\,g\Big(\sum_i[b_{A,i}]X_i\Big)
                  \quad\hbox{on } E^r.
 \tag{5}
$$
It is nonconstant if any nonzero opposite-pair sum survives. To prove this group the nonzero vectors up to sign by their primitive rational direction $v\in\mathbf Z^r$. The homomorphism $h_v:E^r\to E$ has connected fibers, since a primitive vector extends to a unimodular basis. Different directions have no common polar fiber: on $\ker h_v$ the other homomorphism is surjective. In a surviving direction let $b>0$ be the largest multiplier with nonzero combined coefficient. The fiber of $h_v$ at the point with complex coordinate $1/(bf)$ is polar for $g([b]h_v)$ and regular for every smaller multiplier in that direction. Indeed after multiplication by $f$ the smaller multiple of that point is a nonintegral rational number modulo $O_K$. The pole at $1/f$ has nonzero residue in the primitive source. This proves the claim, including rank one.

The real curve is a circle since its discriminant is negative. Writing its normalized real logarithms as $\alpha_i$, the numbers $1,\alpha_1,\ldots,\alpha_r$ are rationally independent, by independence of the points modulo torsion. In every fixed arithmetic progression the pairs of tuples
$$
       (([m]S_i)_i,([m^2]S_i)_i)
$$
are equidistributed on $E(\mathbf R)^{2r}$. This follows from Weyl's polynomial criterion applied to integer characters, whose nonconstant leading coefficient is irrational. The zero locus of the nonzero rational function $H(Y)-2H(X)+H(S)$, together with its polar locus, has Haar measure zero there: this real torus is Zariski dense and the restrictions are real analytic away from their poles. Consequently integers in any fixed arithmetic progression for which
$$
        C_m=H(([m^2]S_i)_i)-2H(([m]S_i)_i)+H((S_i)_i)
 \tag{6}
$$
is zero have relative density zero. All nonzero points used in (6) are nontorsion in characteristic zero, so the evaluations there are finite. At the origin the primitive function is regular and $g(0)=0$.

### An integer multiplier for almost every study prime

Given a large $L$, take $m\equiv1$ modulo the product of all rational primes up to $L$, including the old bad primes. In this progression the mean of $\sum_{\ell\mid m}1/\ell$, for $m>1$ and prime $\ell$, is bounded by $\sum_{\ell>L}1/\ell^2$. Indeed a fixed $\ell>L$ divides a proportion $1/\ell$ of the progression. For its integers $m\le X$ the counting error for each such $\ell$ is $O(1)$, whose total weighted contribution after division by the length of the progression tends to zero for each fixed $L$. Thus one can choose a fixed $m$ with $C_m\ne0$ and
$$
                      \sum_{\ell\mid m}\frac1\ell\ll 1/L .
$$
For large fixed $\ell$, the rational primes $p$ with $\ell\mid\#E(\mathbf F_p)$ have density $O(1/\ell)$. At inert $p$ this follows from $\#E(\mathbf F_p)=p+1$. At split $p$ it follows from Chebotarev in the CM division field over $K$. The CM image is $(O_K/\ell)^\times$ for large $\ell$, as follows also by prescribing a generator equal to $1\bmod f$ and any unit modulo $\ell$. A split Cartan element has an eigenvalue one only when a coordinate is one, and in a nonsplit Cartan it must be the identity. Hence the study primes excluded by $(m,\#E(\mathbf F_p))>1$ have upper density $O(1/L)$. Discarding the additional finite set where the fixed $C_m$ is a nonunit, or any of the fixed nonpolar evaluations acquires a pole, does not affect this estimate.

At every remaining large $p$ the ray prescription (11) of R3410 can be used with this $m$ and $d=\#E(\mathbf F_p)$. This $d$ is prime to $p$, as shown there using the rational point of order three. For each depth $a$ it prescribes a split generator $\lambda$ acting as $m$ on every reduction of a rational point, with $\psi((\lambda))\equiv1\bmod p^a$. Write $q=\lambda\bar\lambda$. The exact punctured-grid distribution of R3410 then gives
$$
                      \sum_A c_A U_q(A)=C_m\bmod p .
 \tag{7}
$$
Letting $L$ grow gives density one for the study primes admitting the construction at all depths.

### Separating the two Kummer fields at the same auxiliary prime

Put $F=K(E[p^a])$, let $L_0$ be the abelian ray field for the above prescription, enlarged to contain $F$, and let $D_0=F(p^{-a}P_1,p^{-a}P_2)$. The ray prescription already acts trivially on $F$. The translations of $D_0/F$ embed in $E[p^a]^2$; no maximal Kummer image is required. The CM image on $F/K$ contains scalar $-I$ for all sufficiently large $p$ and all $a$, by the same prime-to-$f$ residue prescription. Its lift acts as $-1$ by conjugation on every translation. Since $p$ is odd, the commutator contains the whole translation subgroup. Therefore $D_0\cap L_0=F$ and the ray Frobenius can be chosen to act trivially on $D_0$.

For the independent logarithm conditions adjoin to $K(\mu_p)$ the $p$th roots of $\pi_p,\bar\pi_p$ at split study primes, or of $p$ at inert study primes, and call the field $M_0$. The valuation and commutator calculation in R3410 gives $M_0\cap L_0=K(\mu_p)$. Over $L_0$, the common subextension of $D_0L_0$ and $M_0L_0$ is trivial: a lift to $L_0/K$ of scalar $-I$ acts on a common translation quotient by $-1$ on the elliptic side and by $\det(-I)=1$ on the multiplicative side. Hence that quotient is zero. Chebotarev can prescribe the ray class, trivial action on $D_0$, and nonzero multiplicative Kummer translations at both required coordinates. Degree-one primes of $K$ give infinitely many rational split $q$. Take $q$ large enough to avoid all fixed reductions and old denominators.

Now $(\sigma-1)^2B_q=2uv\sum_A c_AU_q(A)$ by R3410, where $u,v$ are units mod $p$ by the last prescription. Equations (6)–(7) prove that this is a unit and the period calculation of R3410 applies to (1). On $E[p^a]$ the auxiliary Frobenius is identity and both base-point Kummer columns vanish. Thus the squared Weil logarithm, which is exactly the R3313 determinant in this case, is zero. This proves both alternatives of the theorem.

For every sufficiently large $p$, even before the density-one argument for a specified combination, a two-basis test gives a uniform instance at the original point. Choose $q$ by R3410 with $U_q(P_2)$ a unit, using the preceding disjointness argument also to divide both $P_i$ at $q$. The two second differences of $U_q$ at $0$ for $(P_1,P_2)$ and $(P_1+P_2,-P_2)$ sum to $-2U_q(P_2)$ by evenness. At least one therefore has a unit second Frobenius difference for its corresponding $W_q$ boundary, while both determinants vanish. These are bases of the same point lattice. Consequently a point-translation combination of the fixed kind (1) supplies no additional universal constant that is a multiple of that determinant. The only surviving combinations after universal Frobenius-error cancellation are the previously specified multiples of the original $W_q(0)$.
