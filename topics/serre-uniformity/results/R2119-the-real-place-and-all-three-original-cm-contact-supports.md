# The real place and the separate prime supports of all three five-field contact factors

Fix $d=11,19,43,67,163$, $k=\mathbf Q(\sqrt{-d})$, and the elliptic curve $A_d/\mathbf Q$ of CM by $\mathcal O_k$ and minimal discriminant $-d^3$. Put $j_d=j(A_d)\ne0,1728$. We use the original five-field branch with a non-CM $E/\mathbf Q$, $J=j(E)$, $H=h(J)$ and a fixed genuine isomorphism $\Phi:E[N]\simeq A_d[N]$. The full pole gcd $N$ is even, its primes are inert in $k$, and $H\ge N\log(N-1)$ from the order and size of an actual pole. Alternatively one can take just $N=2p$ from a nontrivial solution of the bare-cubic theorem for a sufficiently large prime $p$. This latter use only needs the comparison at $2p$ and the same lower bound up to an absolute factor; see §4. Put
$$
       B_N=\prod_{p\mid N}(1+1/p),\qquad
       K_N=\min\left(N^2,\ \max\left(1,\frac{1+H}{\log(2N)}\right)\right),
       \qquad \mathcal E_N=\frac{B_N(1+H)}{\sqrt{K_N}} .
$$
Here $B_N$ only denotes this Euler factor, not a denominator or an elliptic divisibility sequence. For the full pole gcd, $\sqrt{K_N}\gg\sqrt N$ effectively since $H\ge N\log(N-1)$. All constants below are effective and absolute over these five fixed reference curves.

**The real place.** The archimedean distance on the original curve satisfies
$$
                  \log^+(1/|J-j_d|)\ll\mathcal E_N.                     \tag{1}
$$
Thus the numerator of $J-j_d$ in lowest terms has logarithm $H+O(\mathcal E_N)$. This uses that the derivative directions are on the fixed curve $A_d$ throughout. With jets in both directions the available archimedean logarithmic saving is a fixed fraction of $H$.

**Every individual component orbit.** Use the primitive actual pair $(X,Z)$ of the bare-cubic theorem, and the three integral primitive homogeneous factors $L_1,Q_2,C_3$ of the six noncuspidal points with degrees $1,2,3$. One has $L_1=Z$, $Q_2=Q_d/4$ as a fixed primitive quadratic polynomial (divide the raw norm form by its polynomial content $4$), and $C_3$ is the rational product of the three transposition components, with denominators and content cleared once. Equivalently $C_3$ is the primitive cubic $C_{-\eta}$ of the six-component formula, up to a fixed rational scaling in the $(X,Z)$ coordinates; it is *not* the bare index cubic whose perfect power gives the pole denominator. [The compulsory positive quadratic factor theorem](R2119-a-compulsory-positive-quadratic-factor-and-nearly-full-scalar-cm-frobenius.md), equation (5), separately normalizes each actual value to $Q^*=Q_d/(c^2d^e)$, where $c\mid2|A'_d|$, $e\in\{0,1\}$ and $c$ is even in these five rows. In the actual inputs $e=0$, by the congruence $(A'_d)^3G_d\equiv(A'_dX+B'_dZ)^3\pmod d$ and $d\nmid G_dA'_d$. Thus $Q_2/Q^*=(c/2)^2d^e$ is a positive integer supported in a fixed finite set and bounded absolutely. We use the homogeneous $Q_2$ in the polynomial identity, and may replace its value by $Q^*$ in any logarithmic or prime-count bound with bounded errors. For $F_i=L_1,Q_2,C_3$ and $i=1,2,3$, respectively, one has
$$
 \log|F_i(X,Z)|={i\over6}H+O(\mathcal E_N),\qquad
 \omega(|F_i(X,Z)|)\gg{\sqrt{K_N}\over B_N}
 \quad\hbox{for all sufficiently large }N.                              \tag{2}
$$
Each orbit separately supplies this many *distinct* rational primes of true positive contact $v_q(J-j_d)>0$ outside a fixed finite set. These three sets of primes are disjoint. More quantitatively, after deleting any $u$ full prime-power factors of any one of the three integers, its remaining logarithm is at least $iH/6-O((u+1)\mathcal E_N)$. There is no balance hypothesis on the real conjugates of the cubic, nor any prescribed set of primes for $Z$. The previous $H/3+O(1)$ for the positive definite $Q^*$ is sharper for that one degree-two term; the new archimedean input is needed for the linear and cubic terms.

In particular all five bare cubics have an effective exponent bound solely in terms of the number of distinct primes of $Z$: for all their primitive pairs with $|G_d(X,Z)|=Y^p,\ Y>1,\ d\nmid Y$,
$$
   p\ll (1+\omega(|Z|))^2,\qquad
   p\ll (1+\omega(|C_3(X,Z)|))^2,\qquad
   p\ll (1+\omega(Q^*(X,Z)))^2                                         \tag{3}
$$
for prime exponents in the reconstruction range (and hence with the fixed finite smaller primes absorbed). Directions with $Z=0$ have $|G_d|=1$, and no non-CM input has a zero contact factor. The support primes and their exponents in these three bounds may move arbitrarily. No assertion that the support sizes are bounded for arbitrary primitive solutions is made.

## 1. The directional restriction on two different elliptic curves

We supply the geometric input for both places. Let $S=E\times A_d$, $D_1=\{0\}\times A_d$, $D_2=E\times\{0\}$. For any abstract group isomorphism $F:E[N]\to A_d[N]$, write $\Gamma_F$ for its $N^2$ points. Restrict a section of $l(D_1+D_2)$ at every marked pair to its jets of orders $0,\ldots,k_0-1$ in the **vertical** direction, along the smooth curve with its first coordinate kept fixed. The restriction is injective if
$$
 k_0(N^2-l)>3l^2+\sqrt2\,Nl+l.                                        \tag{4}
$$
Unlike a theta-commutator condition, this estimate does not use $F$'s pairing multiplier. Since $E$ has no CM and $A_d$ does, they are geometrically non-isogenous, hence $\operatorname{NS}(S)=\mathbf Z D_1\oplus\mathbf Z D_2$.

Indeed for an irreducible non-fibre curve $C$ write its bidegrees as $a,b>0$ and $T=\#(C\cap\Gamma_F)$. Its stabilizer of order $s$ in $\Gamma_F$ acts freely by translations. Under the quotient of $S$ by this subgroup the pullback of the image is $C$ as a reduced divisor. The square of that image equals $2ab/s$ and is positive and even by adjunction on the abelian surface, so $s\le ab$. Counting ordered pairs of marked points on $C$ gives
$$
 T^2=\sum_{h\in\Gamma_F}\#(C\cap\Gamma_F\cap(C+h))\le s T+2abN^2.
$$
Non-stabilizing translates have intersection number $2ab$. Thus $T\le ab+\sqrt{2ab}N$. For vertical multiplicities at the marked pairs, project the normalization of $C$ onto $E$. If $r_x$ is the number of branches at $x$, the excess of the intersection with its vertical fibre over one is $\sum_{\text{branches at }x}(e_y-1)+(r_x-1)$. In characteristic zero the first terms sum to at most $2g(C^\nu)-2$ by Riemann–Hurwitz. The second sum is at most $\sum\delta_x=1+ab-g(C^\nu)$, so total excess is at most $2ab$. The summed vertical intersection multiplicity contributed by this curve on all marked points is therefore at most $3ab+\sqrt{2ab}N$.

For a divisor in the kernel, omit the graph points on vertical fibre components, at most $l$ points since the first projection is injective on $\Gamma_F$. Horizontal fibres account for at most $l$ total multiplicity because the second projection is likewise injective. For the mixed components of multiplicities $m_C$, $\sum m_C ab\le l^2$ and $\sum m_C\sqrt{ab}\le l$ by the two bidegree sums and Cauchy–Schwarz. The remaining at least $N^2-l$ marked points require order at least $k_0$ each. This contradicts (4) for a nonzero section.

Take $k_0=\lfloor c K_N\rfloor$, $l=2\lfloor N\sqrt{k_0}/8\rfloor$, with a fixed sufficiently small $c>0$ (for example $c=1/4096$). Discard a fixed bounded range of $N$ so that all these integers grow. We have $k_0\ll H/\log(2N)$, $l\asymp N\sqrt{k_0}$, $l\le N^2/200$ after increasing the starting threshold if needed, and $k_0/l<1/4$. In particular (4) holds for sufficiently large $N$: after division by $k_0N^2$ the left is at least $0.99$ and the right is at most $3/16+O(1/\sqrt{k_0})$. The inequality and the later Smith sum would equally hold at $k_0=\lfloor cN\rfloor$ if only the square-root conclusion were desired.

The marked product Moret–Bailly model for $l[0]$ on each factor gives a rank $n=l^2$ source of slope $-(h_F(E)+h_F(A_d))/2+\tfrac12\log(l/(2\pi))$. Take the *external direct sum* of the vertical jets at the $N^2$ sections, including coincident reductions. Each quotient line of order $j$ has normalized degree $j h_F(A_d)$, with the torsion fibre of degree zero. In particular the order of any of the selected $n$ rows is at most $k_0-1$ and all derivative contributions are $O_d(k_0)$ per source rank. Take the first nonzero Plücker quotient on this complete saturated integral flag, whose existence follows from (4). Finite valuations are nonnegative. The norm of this determinant divided logarithmically by $n$ is at most $O_d(\log(2+H)+(1+k_0)\log(2+l))$ at every archimedean embedding: take radii $\min(1,\sqrt{y_E/l})/4$ on the first torus for its value, and $\min(1,\sqrt{y_{A_d}/l})/4$ on the fixed second torus for orders $<k_0$. Integrating squared Taylor monomials in disks with Gaussian metric yields only factors polynomial in $k_0$ and $(C_d(1+l))^{O(k_0)}$; the Faltings cotangent powers all involve the fixed $y_{A_d}$. The varying curve contributes just the value bound $\ll l+y_E$ with $y_E\ll1+H$. This also follows by tensoring the value functional on $E$ and the $j$-coefficient functional on $A_d$; summing all rows and using Hadamard only adds $O(\log(2Nk_0))$ per rank. Since $N\le1+H$ and $k_0\log(2+l)\ll1+H$, the normalized global budget per graph is $O_d(1+H)$, including the source/target degree terms. These are the same integral Plücker models as [Higher-order contact masses at every original Cartan depth](R2119-higher-order-contact-masses-at-every-original-cartan-depth-and-cubic-scale-prime-families.md), with the horizontal parameter set identically zero at each section.

## 2. A small analytic determinant at the real place

Consider a disk about a complex period $\tau_*$ of $A_d$; its invariant is non-special so $j(\tau)-j_d$ is a local analytic coordinate with a simple zero. For $J$ sufficiently close there is a period $\tau$ of $E$ in a disk of half the radius, and
$$
          \log(R/|\tau-\tau_*|)=\log(1/|J-j_d|)+O_d(1).
$$
Use the family $E_\tau\times E_{\tau_*}$, varying only the first torus. Flat $N$-torsion labels $a+b\tau$ on that torus correspond to the *same* labels $a+b\tau_*$ on the second torus. The matching is a true abstract group isomorphism and its graph specializes to the diagonal of the central fibre, of degree one. Complex coordinates of the original curves need only be chosen once at this embedding. Under the fixed global identification $\Phi$, the conjugate isomorphisms are a single conjugacy orbit for the actual $A_d[N]$ image. The latter sits in $(\mathcal O_k/N)^\times\rtimes\langle\text{complex conjugation}\rangle$ with the same conjugation on the whole composite, since every genuine CM endomorphism is defined over $k$. The scalar subgroup acts trivially. At each inert $p^a\parallel N$ the CM lattice is free of rank one over the unramified quadratic ring and its unit group modulo scalar units has order $p^{a-1}(p+1)$. Thus the orbit has size at most $2NB_N$, even as all small prime powers vary. At every complex embedding of a finite Galois field containing the marks, at least one graph in the selected orbit matches the given flat labels at the original complex curve (conjugating its preimage by the actual representation). There is no independent product of outer signs across different primes.

In fact the archimedean orbit of the unordered real pair can be bounded by $NB_N$, though a factor two will have no effect on (1). On a real interval around the non-special $j_d$ use the smooth real pointed family $y^2=x^3-3c(j)x-2c(j)$, $c(j)=j/(j-1728)$. Its integral homology and torsion are locally constant along this real interval, compatibly with complex conjugation. The two actual real forms at its endpoints differ from these models by at most quadratic twists, because the two characteristic-zero invariants are non-special. Hence the parallel transport $F$ between actual torsion groups satisfies $c_{A_d}F=\pm F c_E$. It is the same flat-label matching as the analytic construction after the corresponding compatible choices of periods and markings: the upper half-plane is locally an analytic cover of this unramified interval and the chosen homology basis continues there. Both $F$ and $-F$ specialize to true degree-one graphs, so the common outer complex conjugation is in the stabilizer of this pair. In either version only one matching graph need be assigned to each embedding.

Here is the archimedean gain with growing $k_0$, needed for (1). Complete the two-torus family at $T=\tau-\tau_*$ over $\mathbf C[[T]]$. The global line is of class $l(D_1+D_2)$, and on the central fibre $Z$ is the diagonal (or the anti-diagonal). For $0\le j<l/2$ the class $l(D_1+D_2)-jZ$ has $l^2-2lj$ sections and $H^1=0$. This follows by the positive cone computation on the diagonal good fibre, prime-to-characteristic multiplication and Riemann–Roch. For $I=(T,f)$ the filled central graph ideal, sections of $I^j l(D_1+D_2)$ lift these sections: $(I^j:T^v)$ reduces to the ideal of $(j-v)Z$, with kernel $T(I^j:T^{v+1})$ until $v=j$. Cohomology and base change, or lifting along the formal parameter, finishes the descending induction. In the vertical jets through every mark, $I$ is contained in the ideal $(T,v_2)$ where $v_2$ is the fixed-factor coordinate at that mark; the first coordinate has already been restricted to its section. Thus every maximal vertical-jet minor vanishes at the CM centre to order at least
$$
 H_{k_0}(l)=\sum_{k_0\le j<l/2}(l^2-2lj)
           =l(l/2-k_0)(l/2-k_0+1).
$$
Indeed the independent reductions just lifted contribute at least $l^2-2lj$ Smith exponents $\ge j-k_0+1$. This proof for the whole restriction applies to the actual global Plücker row set even if the lexicographic pivot changes off the original curve. The formal calculation agrees with the holomorphic restriction by the Weierstrass family and proper base change.

For the analytic norm use the holomorphic flat-label theta frame of [The infinite place and prime support of ring class values](R2119-the-infinite-place-and-prime-support-of-ring-class-values.md), §3. Namely in each degree-$l$ theta basis at a labelled point $a+b\tau$ use the coefficient frame
$$
              f(a+b\tau+v,\tau)\exp(\pi i l b^2\tau+2\pi i l b v).
$$
Its remaining metric factor is $\exp(-\pi l(\operatorname{Im}v)^2/\operatorname{Im}\tau)$, so it has norm one at the point on the *whole fixed base disk*. Use the same formula on the second, constant torus at $\tau_*$. The theta basis is orthogonal and its squared norm $(2l\,\operatorname{Im}\tau)^{-1/2}$ is uniform across indices. First-factor evaluations at $v=0$ and second-factor coefficients of order $i<k_0$ at the fixed period are bounded on the fixed base disk by $\exp(O_d((k_0+1)\log(2+l)+\log(2+k_0)))$. Indeed integrate on two complex disks of radius $\epsilon/\sqrt l$: a Taylor monomial of order $(0,i)$ costs at most $C_d^{i+1}(i+1)^{1/2}l^{(i+2)/2}$ times the product $L^2$ norm, uniformly on the disk and for all flat labels. Product-basis normalization in the determinant costs $O_d(\log(2+l))$ per rank and the Hodge factor costs $O_d(k_0)$, as only the invariant differential on the fixed torus occurs. Hadamard and the maximum principle after dividing by $T^{H_{k_0}(l)}$ give the matching-embedding bound
$$
 {1\over l^2}\log\|s_F\|_\sigma
 \le O_d((1+k_0)\log(2+l))
     -{H_{k_0}(l)\over l^2}\log(R/|\tau-\tau_*|).
$$
The nonlinear Taylor splitting induces the original vertical monomial flag; earlier Plücker components vanish at the arithmetic fibre, as in the cited proof. There is no positive constant growing exponentially in $l$ per row before applying the maximum principle.

Now sum the budgets of §1 using this improvement at one assigned representative per complex embedding. Since $k_0/l<1/4$, $H_{k_0}(l)/l^2\gg l$, and all $2NB_N$ individual budgets are $O(1+H)$. The fixed additive cost of changing $R/|\tau-\tau_*|$ to $1/|J-j_d|$ is charged only once per embedding. We get $\log^+(1/|J-j_d|)\ll NB_N(1+H)/l+O_d(1)\ll\mathcal E_N$. This proves (1) with the stated variable $K_N$, not just for fixed jet order.

## 3. Finite-place comparison and disjoint prime supports

We recall why the analogous single-finite-prime estimate controls *all* the moving primes which enter the three rational factors. For $q$ with $m_q=v_q(J-j_d)>0$ one has an isomorphism of good models of $E,A_d$ over a finite local extension to normalized thickness $u\ge m_q-c_q$, with $c_q\log q=O_d(1)$. For $q\nmid6j_d(j_d-1728)$ use the common short rational family with parameter $c(j)$ above; for the finitely many excluded primes apply the same fixed coordinate change making the reference good, losing at most a fixed valuation on the coefficients for large $m_q$. Smaller $m_q$ at these primes cost a fixed logarithm. This local argument and the torsion lifting just below are given in [Single-prime CM contacts, including the residual prime](R2119-single-prime-cm-contacts-including-the-residual-prime-and-all-contact-characteristics.md), §§3–4. In particular they do not require good ordinary reduction, a splitting condition, or a contact character at the prime considered.

For the prime-to-$q$ part of $N$, finite étale specialization yields a group isomorphism on all torsion to this thickness. If $q^a\parallel N$ and $u>2a$, each lift of a torsion point into the common model is corrected by the unique formal solution in depth $u-a$ of its $[q^a]$ error, since $[q^a]T=q^a T+O(T^2)$ with integral coefficients. Differences or sums satisfy the same unique correction, giving an additive bijection in characteristic zero. Combine it with the other primary parts by group addition. The resulting single graph matches at normalized thickness $u'\ge u-a$. When $u\le2a$ drop the matching contribution and use $m_q\log q\ll_d1+2\log N$. Directional injectivity (4) does not assume symplecticity. One graph at a chosen place propagates to all places over $q$ by the actual common Galois marking, so its entire tuple of conjugates is contained in the same orbit of size $\le2NB_N$. Any extra local extension just scales Smith exponents by ramification.

On a genuine matching, the ideal $(\varpi^{e_vu'},f)$ of the truncated degree-one graph inside the good product gives the same colon lift and the same sum of Smith exponents as in §2 times $e_vu'$. The local models at $q$ are good, the restriction to the vertical fibre is smooth and the graph equation there vanishes at the actual marked section to that depth. Thus the total cost from this rational $q$ is at least $u'\log q\,H_{k_0}(l)/l^2$. Summation over the single orbit for this prime gives
$$
                   m_q\log q\ll \mathcal E_N+O_d(1+\log N)
                                  \ll \mathcal E_N .                    \tag{5}
$$
For the last absorption use $\sqrt{K_N}\le N$ and $H/N\ge\log(N-1)$. One may use a different determinant orbit in (5) at each different prime. This is the directional single-prime bound of [the directional product proof](R2119-directional-jets-and-many-primes-in-the-original-quadratic-contact-factor.md), here with the displayed height-dependent choice of jet order. In the finite case primes where there is no positive contact incur no such cost.

Write $M=\max(|X|,|Z|)$ and $G=G_d(X,Z)$ for the bare index cubic. The fixed polynomial identity from [the six-component theorem](R2119-each-oriented-contact-component-and-all-moving-directions-at-the-full-cm-level.md), and the positive quadratic factor theorem is
$$
          J-j_d=c_d\,{L_1(X,Z)Q_2(X,Z)C_3(X,Z)\over G_d(X,Z)^2}
 \tag{6}
$$
with $0\ne c_d\in\mathbf Q$ fixed. The homogeneous denominator has no projective root in common with the numerator, the six contact roots are distinct and the three rational factors have no common projective root in pairs. For example the six labelled proportional triples of short roots $e_i=\lambda r_{\sigma(i)}$ give six different projective directions: $r_i$ are the three distinct roots of the fixed short CM cubic and a proportionality preserving their unordered set would require both $\lambda^2=\lambda^3=1$ by its two nonzero short coefficients. An intersection with a discriminant-zero direction would make all three short roots equal, impossible for this triple. The root-orbits under conjugation in $S_3$ are the identity, the two three-cycles and the three transpositions, of degrees $1,2,3$. The identity is the direction $Z=0$, and the positive quadratic is their nonreal quadratic orbit in (6). The preceding factor theorem gives explicit coefficients and the primitive constant normalization.

The standard two-chart resultant bound on primitive $(X,Z)$ now shows that the numerator of $J-j_d$ in lowest terms agrees in absolute value with $|L_1Q_2C_3|$ up to fixed positive multiplicative constants. It also gives $H=6\log M+O_d(1)$ and bounds $\min(v_q(F_i),v_q(F_j))$ by fixed quantities supported on a finite set for $i\ne j$. For clarity, Bézout identities on $Z=1$ and $X=1$ clear fixed denominators and give fixed powers of $X$ and $Z$ times nonzero resultants in the homogeneous ideals. At least one of $X,Z$ is a unit at every prime. Archimedeanly numerator and denominator in (6) cannot vanish together on the compact unit square boundary, giving their height lower bound; the upper bound is immediate by degree. In particular outside the fixed pairwise/contact and pole resultants, any prime dividing one $F_i$ is a true positive contact and
$$
                      v_q(F_i)=v_q(J-j_d).
$$
At the finitely many exceptional primes, the same resultant bound with $G_d$ gives $v_q(F_i)\le\max(0,v_q(J-j_d))+O_d(1)$ after clearing the fixed constants. The multiplicative-weight version incurs only $O_d(1)$ over that fixed set. Thus for *each single* prime in any of the three integral factors, (5) bounds its full logarithmic weight by $O(\mathcal E_N)$. All primes outside the exceptional set in the three supports are disjoint.

If $U/V=J-j_d$ is in lowest terms, then
$$
 \log|U|= h(J-j_d)-\log^+(1/|J-j_d|)=H+O_d(1)-\log^+(1/|J-j_d|).
$$
Together with (1) and (6) this gives $\log|L_1Q_2C_3|=H+O(\mathcal E_N)$. Each of the logarithms separately is at most $i\log M+O_d(1)=iH/6+O_d(1)$ by degree. Subtract the other two upper bounds from the product lower bound to obtain the individual lower bounds in (2). For large $N$, $B_N/\sqrt{K_N}$ tends to zero at an effective rate: $B_N\ll_\epsilon N^\epsilon$ for every fixed $\epsilon>0$ by a product over the finitely many small primes. The finitely many omitted support primes therefore cost $O_d(\mathcal E_N)=o(H)$ even if their own valuations are unbounded. Dividing the remaining separate masses by the individual prime bound (5) gives at least a fixed multiple of $\sqrt{K_N}/B_N$ different genuine positive contacts on each orbit. Deleting $u$ primes instead gives the stated lower logarithm by the same bound. This proves (2) including disjointness. In particular if $H\gg N^2\log(2N)$ with an absolute fixed constant then the lower count is $\gg N/B_N$ on *each* of the three sets, whereas it is always $\gg\sqrt N/B_N$ in the full pole branch.


## 3a. Explicit primitive cubic factors and an integer identity

The factors can be specified without a choice of scale. In each row take $C_3(X,Z)=c_3X^3+c_2X^2Z+c_1XZ^2+c_0Z^3$ with the following coefficients.

| $d$ | $c_3$ | $c_2$ | $c_1$ | $c_0$ |
|---:|---:|---:|---:|---:|
| 11 | 7 | -92 | 208 | 704 |
| 19 | 27 | -576 | 0 | 38912 |
| 43 | 567 | -57600 | 0 | 88064000 |
| 67 | 5859 | -1742400 | 0 | 22829312000 |
| 163 | 5016627 | -25625606400 | 0 | 99059255232512000 |

The four coefficients have gcd one in every row. For $A_d:y^2+y=x^3+a_2x^2+a_4x+a_6$, set
$
 C(X,Z)=(16a_2^2-48a_4)X^2+(64a_2a_4-576a_6-144)XZ
             +(256a_4^2-768a_2a_6-192a_2)Z^2,
 \qquad C_A=16a_2^2-48a_4.
$
These are the original pencil's $c_4$ polynomial and the fixed companion's $c_4$. With the same $G_d$ and $Q_2=Q_d/4$ as above, direct integer coefficient comparison gives the homogeneous identity
$
 C(X,Z)^3-C_A^3G_d(X,Z)^2=-4096d^4\,Z Q_2(X,Z)C_3(X,Z).
$
Since the discriminant of the pencil is $-d^3G_d^2$, equation (6) becomes exactly
$
                 J-j_d=4096d\,{Z Q_2(X,Z)C_3(X,Z)\over G_d(X,Z)^2}.
$
The root and height readers independently multiplied all seven homogeneous coefficients in all five rows, obtaining equality in $\mathbf Z[X,Z]$. As a second exact check, $\operatorname{Res}_X(C_3(X,1),G_d(X,1))=2^{12}d^3$ in every row. The five resultants $\operatorname{Res}_X(Q_2(X,1),C_3(X,1))$ are respectively
$
65219,\quad5000211,\quad25560625923,\quad10324556473203,\quad108989945569572045363.
$
All leading coefficients displayed above and all these resultants are nonzero. This explicitly supplies the pairwise and pole exceptions used in §3. The value $Q^*(X,Z)$ can differ from $Q_2(X,Z)$ by the bounded factor $(c/2)^2$; it is not substituted for $Q_2$ in this polynomial identity.

## 4. A uniform prime-exponent conclusion for the bare cubics

For the precise integral models and reconstruction use [Five bare binary cubic perfect powers and the original CM comparison in both directions](R2119-five-bare-binary-cubic-perfect-powers-and-the-original-cm-comparison-in-both-directions.md). For every sufficiently large prime $p$ each primitive solution of $|G_d(X,Z)|=Y^p$ with $Y>1$ and $d\nmid Y$ yields the original simultaneous congruence $E[2p]\simeq A_d[2p]$, non-CM, and $\operatorname{den}J=Y^{2p}$. It supplies exactly the primitive pencil $(X,Z)$ used here; changing the sign of a fixed primitive contact form is harmless. The exponent $p$ is inert in $k$, and $2$ is inert for all five $d$. At any prime $q\mid Y$ the original nonsplit normalizer condition gives $q\ne p$ and $q\equiv\pm1\bmod p$. This also follows from the true CM comparison and the multiplicative reduction specified in that theorem. In particular $q\ge p-1$ and $H\ge2p\log(p-1)$, as required in our proof with $N=2p$ even if the full pole gcd is not being used. The proof needed only $H\gg N\log N$, so this weaker displayed inequality suffices. The Euler factor $B_{2p}=(3/2)(1+1/p)$ is bounded absolutely. Consequently $\sqrt{K_{2p}}/B_{2p}\gg\sqrt p$ and (2) gives all three inequalities (3).

For example if one of the three integers $Z,C_3(X,Z),Q^*(X,Z)$ has at most $t$ *unspecified* prime divisors, the five equations admit no prime exponent above an effective $O((1+t)^2)$ in this branch. In particular this applies to arbitrarily rough prime powers $Z$ and to their unrestricted exponent. The fixed-coordinate perfect-power problem or an upper bound depending on the largest prime divisor of $Z$ has different quantifiers; the argument only uses the number of distinct primes. Conversely the theorem gives no upper bound on that number for a general solution.


## Verification of the separate-support conclusion

The 24,557-character corrected source was read in full independently by the root, global, height and Kummer readers. The correction distinguishes the fixed primitive homogeneous form $Q_2=Q_d/4$ from the pointwise primitive norm $Q^*$; the two are interchanged only in estimates that absorb a bounded factor. The root independently checked the growing-order analytic estimate, the full composite Galois orbit, the finite residual-prime correction, and the subtraction of the other two degree bounds to obtain each individual mass. The explicit §3a identities were then checked independently with exact integers by the root and height readers.

The three support bounds concern the same original primitive pair and the same genuine comparison. They allow the support primes and their exponents to vary, but do not prove that any of these support sizes is bounded on unrestricted pairs. No absolute exceptional-prime bound is claimed here.
