# An exact coefficient-prime denominator for two diagonal cubics on the original Eisenstein rank-one branch

**Coverage correction (2026-12-09):** the indicated original common-cubic branch was already absolutely bounded by [R2054](R2054-an-absolute-prime-bound-on-the-original-common-cubic-field-branch.md), and its nonintegral part is empty for every $p>37$. The arithmetic identities below are retained; they are not counted as new original-prime coverage. See the final section.


Let $p>37$ be an actual nonsplit-normalizer prime for a non-CM elliptic curve over $\mathbf Q$, with $J=j(E)$. Assume

$$
 p\equiv8\pmod9,\qquad K_p=\mathbf Q(\sqrt{J-1728})=\mathbf Q(\sqrt{-3}),
 \qquad [J]_3=[P]_3,\qquad P=p^j,\quad j=1,2 .

$$
Here $[\,]_3$ denotes a rational cube class. Put $k=\lfloor v_p(J)/3\rfloor$, so $v_p(J)=3k+j$. The sharp original contact theorem gives $k\ge h_p\ge1$, where $h_p$ is the attained Cartan depth. Take $p$ sufficiently large for the uniform strict index inequality $|n|<p$ in (10) of the [rank-one comparison](R2119-a-rank-one-comparison-with-the-original-level-six-point-on-the-same-mordell-curve.md). All the results below also hold at any individual $p>37$ in the displayed branch where the actual invariant point has prime-to-$p$ index in the rational free group.

For the integer $P$ alone, consider all primitive integer triples $(u,v,z)$ with $uvz\ne0$ satisfying either equation

$$
                  u^3-2v^3=Pz^3,\qquad
                  u^3-v^3=2Pz^3.                                  \tag{1}

$$
Primitivity means $\gcd(u,v,z)=1$. Every such triple automatically has $p\nmid uv$. Indeed if one numerator is divisible by $p$, so is the other; after primitivity forces $p\nmid z$, the two sides have valuations at least three and exactly $j<3$.

**The exact denominator.** On the stated original branch the union in (1) is nonempty and

$$
                   \min_{(1)} v_p(z)=k.                            \tag{2}

$$
Thus every primitive denominator in either equation contains the full $p^k$, and one of them has exactly this valuation. For fixed $p,j$ the right side of (2) is common to every such original curve. Any supplied triple with $v_pz<h_p$ excludes the claimed depth, and a single triple with $p\nmid z$ excludes even the isolated first layer, for integral or nonintegral $J$. These tests allow signed numerators and rational inputs after homogeneous clearing of denominators and cancellation.

## 1. The whole rational group in the local filtration

Use $A_P:y^2=x^3+P^2$. The established [rank-one comparison](R2119-a-rank-one-comparison-with-the-original-level-six-point-on-the-same-mordell-curve.md), (10)–(12), gives

$$
 A_P(\mathbf Q)=\mathbf ZG\oplus\{O,T,-T\},\qquad T=(0,P),\qquad
 R=nG+T_0,\quad 0<|n|\le(1/2+o(1))p.

$$
It also identifies the original point as $R=(-P x_0/12,P y_0/24)$ with $J=P x_0^3,\ J-1728=-3y_0^2$. The rank bound follows there from the actual degree-three Selmer computation on both models and is unconditional. The original point is independently nontorsion. The $o(1)$ and the prime beyond which $|n|<p$ are independent of the original curve in these two branches.

For clarity let $A_0\subset A_P(\mathbf Q_p)$ be the subgroup of nonsingular reduction on the displayed minimal model, and let $A_i$ for $i\ge1$ be its formal subgroup of depth at least $i$, measured by $-x/y$. The discriminant has valuation $4j<12$ and the reduction is the cuspidal cubic $y^2=x^3$. Hence $A_0/A_1\simeq\mathbf F_p^+$. The formal logarithm identifies $A_i$ with $p^i\mathbf Z_p$ for $i\ge1$. There is no local $p$-torsion. After adjoining $\sqrt[3]P$ the curve has good supersingular reduction, since $p=2\bmod3$. All $p$-torsion rational over this extension would have to be formal, where the formal logarithm is injective since the ramification degree is at most three and $p>37$. It follows that the abelian pro-$p$ group $A_0$, which has an open $\mathbf Z_p$ subgroup of index $p$, is isomorphic to $\mathbf Z_p$. In particular $p^i A_0=A_i$ for $i\ge1$.

Every local point has a unique translate by $\{O,T,-T\}$ in $A_0$. To check this without a component table, points with negative abscissa valuation reduce to $O$; integral points outside $A_0$ have $p\mid x,y$. Apart from $\pm T$, write $b=v_px\ge1$. When $j=2$, $b=1$ would give $2v_py=3$, which is impossible. Thus $b\ge j$ in both cases and $3b>2j$. Choose $\epsilon=\pm1$ with $y/P\equiv\epsilon\bmod p$. The slope for subtracting $\epsilon T$ is $(y+\epsilon P)/x$, of valuation $j-b$. If $b=j$, the translated abscissa is a unit. If $b>j$, its valuation is $-2(b-j)$ and its formal depth is exactly $b-j$. The two nonzero three-points themselves reduce to the singular point, which proves uniqueness. Thus there is a group projection $\rho:A_P(\mathbf Q_p)\to A_0$ with kernel the three rational torsion points.

For the original $R$, one has $v_px(R)=j+k$ and $k\ge1$. The same chord calculation gives $\rho(R)\in A_k\setminus A_{k+1}$. Since $p\nmid n$, multiplication by $n$ is an automorphism on every step of this filtration and on its successive quotients. Hence $\rho(G)$ has the same exact depth $k$. Every projected rational point lies in $A_k$. Conversely the rational point $\rho(R)$ realizes exactly $k$, because the translating torsion is rational. This proves a statement about the full group at the one specified prime, using the small index of the actual point. An abstract ordinary class-group quotient alone would not give this assertion.

## 2. Recovering the two equations, including all denominators

A triple in the first or second equation of (1) respectively gives the rational point

$$
 \left(2uv/z^2,(u^3+2v^3)/z^3\right),\qquad
 \left(uv/z^2,(u^3+v^3)/(2z^3)\right)

$$
on $A_P$. Since $p\nmid uv$, when $v_pz=0$ the point reduces to a nonzero point of the smooth additive group. When $v_pz>0$, the abscissa valuation is $-2v_pz$, so its formal depth is exactly $v_pz$.

Conversely take a nonidentity rational point $Q=(x,y)\in A_0$. Its two factors $y+P,y-P$ are nonzero, with product $x^3$. For a prime $r\nmid2p$, if $v_ry<0$, then $v_r(y+P)=v_r(y-P)=v_ry$ and $2v_ry=3v_rx$ implies $3\mid v_ry$. Otherwise at most one factor has positive valuation, so both valuations are multiples of three. At $p$ the same divisibility holds: a nonsingular affine reduction has $x,y$ units, and in the formal group $v_py$ is a negative multiple of three. Thus only $2$ can occur in the global cube classes of the two factors. Signs are rational cubes. The possibilities for their ordered valuations at two modulo three are $(0,0),(1,2),(2,1)$. In the last case replace $Q$ by $-Q$, which preserves its local depth and switches the two classes. In the first case write $y+P=r^3,\ y-P=s^3$; in the second write $y+P=2r^3,\ y-P=4s^3$. These give respectively $r^3-s^3=2P$ and $r^3-2s^3=P$, and the rational abscissa recovers the indicated formula. Clearing common denominators of $r,s$ and reducing the triple preserves that point. Thus (1) gives all possible depths of rational nonidentity points in $A_0$. Combining with §1 proves (2).

In particular reduction at this one $p$ gives a first-layer exclusion without requiring the relevant class group to vanish. The second equation also says that, in any primitive rational cube-sum representation $2P=(u/z)^3+(-v/z)^3$, the denominator is divisible by the same $p^k$.

## 3. An arithmetic prime-value family

For $j=1$ the supplied-triple criterion includes every sufficiently large $p\equiv8\bmod9$ of the form $u^3-2v^3$, by the first equation with $z=1$. This set of primes is infinite. Apply Heath-Brown and Moroz, *On the representation of primes by cubic polynomials in two variables*, Theorem 1, to the irreducible integral form $f(U,V)=U^3-2V^3$ and its translate $f(1+9x,1+9y)$. Irreducibility follows from the irreducibility of $X^3-2$, the value at $(0,0)$ of the translate is $-1$, so its coefficients are primitive and it has no fixed prime divisor, and every value is $8\bmod9$. For an explicit positive box in the asymptotic form of the theorem, make the unimodular change $g(X,Y)=f(X+2Y,Y)$. Then $g(1,1)=25>0$, and $g(-1+9x,1+9y)$ still has constant value $-1$, has no fixed prime divisor, and has the same set of integral values as $f(1+9x,1+9y)$. Its leading values on the theorem's box $x,y\asymp X$ are positive. The theorem therefore produces infinitely many positive prime values. For each of these $p>37$, neither argument of $f$ is divisible by $p$, by primitivity of a prime value or the valuation argument before (2). The resulting point has nonzero smooth reduction at $p$. [Original Theorem 1](https://ora.ox.ac.uk/objects/uuid%3Af9bbed32-c170-427e-b683-8fd72a426827/files/m98f5c889f0f41496bdbd5f3cfca2b711), [published version, *Proc. London Math. Soc.* 88 (2004), 289–312](https://doi.org/10.1112/S0024611503014497). Jha–Majumdar–Sury, Theorem 1.15 and Corollary 1.16, previously used this prime-value theorem to prove infinitude of primes $8\bmod9$ with $2p$ a rational cube sum. The added implication for the present problem uses the point's integral, nonsingular reduction at that exact prime and the index bound for the original level-six point. [Authors' paper](https://www.isibang.ac.in/~sury/jms.pdf#page=8).

The same excluded set meets every reduced progression modulo a fixed $m$ prime to $42$, together with $p=8\bmod9$. For each $\ell\mid m$ and prescribed unit $b$, the smooth plane cubic $U^3-2V^3=bZ^3$ over $\mathbf F_\ell$ has at most three points at infinity. If $\ell=5$ or $\ell=2\bmod3$, cubing is bijective and one can put $V=0$. Otherwise $\ell\ge13$, and the Hasse lower bound $\ell+1-2\sqrt\ell>3$ supplies an affine solution. At least one of $3U^2,-6V^2$ is a unit, so the prescribed class lifts through the needed power of $\ell$. Use the Chinese remainder theorem to impose these arguments modulo $m$ and $U=V=1\bmod9$. The resulting translated polynomial has a unit constant modulo every prime dividing $9m$. At any other prime its arguments cover all pairs of residues, including $(1,0)$. Thus it has no fixed prime divisor and is primitive. If the chosen pair is $(U_0,V_0)$ modulo $9m$, use the same positive form $g$ with translate $(U_0-2V_0,V_0)$ and step $9m$. The change of variables is unimodular and preserves the congruences and the absence of a fixed prime divisor. The same Theorem 1 gives infinitely many positive prime values in that progression.

The deterministic criterion (1) holds for $P=p^2$ as well. The infinite family just proved concerns $P=p$. Neither the remaining primes nor the other Cartan fields are bounded by this argument.


## Relation to the earlier height results

In this exact branch, the other mother row $s=P$ has target $A_{P/J}\simeq A_1$; its rank-zero height bound was already available. The new consequence proved here uses the rational rank-one group, the prime-to-$p$ index of the original point, and the **entire** rational group's image in the local filtration. The first-layer exclusion is then triggered by a separate explicit rational point with nonsingular nonzero reduction. It is not an additional claim of a rank-zero or height bound on this branch.

The precise prime-value input is D. R. Heath-Brown and B. Z. Moroz, *On the representation of primes by cubic polynomials in two variables*, Proceedings of the London Mathematical Society **88** (2004), 289–312, Theorem 1, with the positive-box formulation in Theorem 2. The earlier cube-sum application is S. Jha, D. Majumdar and B. Sury, *Binary cubic forms and rational cube sum problem*, Proceedings of the American Mathematical Society **153** (2025), 4657–4668, Theorem 1.15 and Corollary 1.16. The local nondivisibility consequence is retained as an arithmetic statement; the final coverage correction supersedes its earlier interpretation as a new original-prime exclusion.


## Coverage correction: the original branch is already bounded

This is a scope correction, not a new exclusion. For a non-CM curve over $\mathbf Q$ and $p>37$, [Furio–Lombardo, Theorem 1.5](https://arxiv.org/pdf/2305.17780#page=3) gives the full nonsplit normalizer whenever the residual image is not full. Thus its actual projective rotation group is $C_{p+1}$. If $9\mid p+1$, the order-three quotient kills every finite inertia subgroup away from $p$: the three-part of each geometric elliptic inertia group has order at most three and lies in $C_{p+1}^3$. The original rotation cubic over $M$ is consequently unramified outside $p$. Complex conjugation acts by inversion on both its Galois group and $\mu_3$, so its Kummer line has a rational representative, by restriction and norm of degree two. For each rational $q\ne p$, unramifiedness forces the valuation of that representative to be a multiple of three, also at $3$ because its ramification index in $M$ is two. The nontrivial line is therefore represented by $p$ or $p^2$.

In the exact hypotheses of this paper the actual rotation cubic is thus $M(\sqrt[3]p)=M(\sqrt[3]J)$ before making any common-cubic assumption. [R2054](R2054-an-absolute-prime-bound-on-the-original-common-cubic-field-branch.md) gives integrality for every $p>37$ and an absolute prime bound for the whole branch. The nonintegral branch is empty. [R1837](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md), with support $R=p$ apart from $2,3$, also already bounds the integral branch.

The exact denominator identity (2), under its stated rational rank and index hypotheses, and the binary-cubic prime-value family remain valid arithmetic statements. They supply no additional range of the original uniformity problem. The earlier wording that counted them as new nonintegral first-layer exclusions is superseded by this correction.
