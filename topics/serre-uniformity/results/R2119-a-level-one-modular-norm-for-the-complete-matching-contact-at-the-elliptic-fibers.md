# A level-one modular norm for the complete positive contact at the original elliptic fibers

**状态：已证明。** 使用一个已供的实际秩零物理分量，控制全部匹配接触指数。最后一节利用全轨道和全嵌入把单张整数对数压至 $O(p^2\log p)$，并另给统一整数。

Let $p>37$, and let an original non-CM $E/\mathbb Q$ of full nonsplit-normalizer image have full own Cartan inertia and quartic type ($t=2,\ j_*=1728$) or cubic type ($t=3,\ j_*=0$). A matching prime here is $q\ge5,\ q\ne p$ where its actual projective inertia in the Cartan is the subgroup $C[t]$ of order $t$. These are the large-prime factors of the true prime-to-$p$ matching ring conductor. In the quartic case an order-four linear inertia generator outside the Cartan is therefore not counted. At a matching prime $v_q(j(E)-j_*)>0$; the fixed residue invariant follows from the extra automorphism of the good geometric fiber, or from the two original positive-contact theorems.

Assume one supplied genuine rank-zero physical cuspidal summand at this level. More precisely it has the actual nonsplit-Cartan weight $\phi$, nontrivial on $C[t]$, in a regular finite cuspidal type $R_\theta$ at $p$, and a normalized trivial-nebentype newform $f$ of level $p^2$ carrying this type. Take the actual rational projection, including the simultaneous conjugates and determinant twists, whose image on the original component has finite rational Mordell–Weil group and which contains the specified physical line there. This is exactly what the [full-inertia rank-zero theorem](R2119-a-rank-zero-quotient-on-the-full-cartan-inertia-twist-using-only-the-matching-additive-primes.md) or the [finite-product theorem](R2119-excluding-arbitrarily-many-split-conductor-primes-from-one-frobenius-class-at-every-full-inertia-level.md) supplies in its stated ranges; the hypothesis is not inferred merely from a positive root number.

There is an effectively specified positive integer $I_t(p)$, formed from Fourier coefficients of standard level-$p$ differentials and level-one modular forms, such that

$$
 \boxed{\displaystyle
      \prod_{q\ {\rm matching}}q^{v_q(j(E)-j_*)}\ \mid\ I_t(p)^t .}       \tag{1}

$$
All true matching contact exponents occur, including those of small rational primes $q\ge5$ and of primes dividing $p^2-1$. No original rational point or exception list is an input to $I_t(p)$. One can take $\log I_t(p)\ll p^{17}$, with an absolute constant. For a single supplied form, physical line and component a smaller positive integer in the construction suffices, of log size $O(p^7\log p)$. These are bounds for the local obstruction integer; in a range with a stronger full-height bound its consequence for the magnitude of the left side can be tighter.

In particular suppose $8\mid p+1$ (quartic) or $9\mid p+1$ (cubic), take **any** $K$ and a seed with $\sqrt{|\operatorname{disc}K|}\,c\le p^{1-\epsilon}$. On the unmodified split Frobenius class of [the pure-primary depth theorem](R2119-the-entire-remaining-cartan-depth-and-growing-pure-primary-norm-shells.md), (1) holds for every curve with matching conductor $c\prod_{q\in U}q$, $U$ any finite subset of that class away from $6pDc$. No growing-shell condition is needed, and the opposite conductor and true poles are unrestricted. Thus if any added prime fails the divisibility in (1), that input is excluded, even for a genuinely nonintegral invariant. We give the obstruction at every prime in the original class; we do not infer exclusion for subsets entirely supported on its allowable prime divisors. Even in the small-seed case where (1) bounds an otherwise unbounded product, $I_t(p)$ still varies with $p$.

## The algebraic and local data at a matching contact

Over $L=\mathbb Q(E[p])$, untwist the actual component to a standard determinant component $X$ of $X(p)$ and denote the marked point by $P$. Cusps are defined there. For an actual rational projection as above, write $T$ for a denominator-cleared endomorphism cutting out the corresponding summand on the full component union, with component restriction if needed. It commutes with the determinant-one Cartan subgroup, as the spherical Hecke operators, simultaneous finite-type and symmetric torus projectors do, and component compression preserves this commutation. For any cusp $c_0$ on this component $T[P-c_0]$ is torsion: use the original rational divisor $\deg(C_X)P-C_X$ with $C_X$ the full cusp sum, the finite image on rational points, and Manin–Drinfeld for the cusp correction. The same conclusion holds on every simultaneous conjugate. It implies $T[P-sP]$ is torsion for $s$ in this subgroup by commutation and the torsion cusp difference $[c_0-sc_0]$.

Take a nonzero pullback differential $\omega$ in the specified physical $\phi$-line on this component. Use a vector $e_\phi P_b\Omega_f$ as in [R181 (181.7–11)](R181-all-cuspidal-orders-integral-rows-and-the-order-four-cm-boundary.md), $b\in\mathbb F_p^\times$, with a fixed nonzero restriction. There is such a vector because these $P_b\Omega_f$'s form a basis of the full type and the given occurring physical line has been supplied on the actual component. One may include all standard conjugate frames in constructing the integer. Multiplication by $p^3(p+1)$ will be used below, so every selected differential is integral on the full good model away from $6p$, including at divisors of $p+1$. Its scalar within the physical line does not affect the torsion argument.

At a matching $q$, after potential good reduction, the extra elliptic automorphism on the geometric fiber induces the original inertia generator $s\in C[t]$ on its signed $p$-marking. It has determinant one. The good geometric fiber is $j_*=0$ or $1728$ in characteristic $q>3$. Over a strict henselian extension one can use respectively the families

$$
        {\cal E}_z:\ y^2=x^3+zx+1,\qquad
        {\cal E}_z:\ y^2=x^3+x+z .                                      \tag{2}

$$
Indeed a good short model has, respectively, its constant or linear coefficient a unit. Scaling by a sixth or fourth root of that unit puts it in (2). In either case the other coefficient reduces to zero. The explicit $j$-formula gives

$$
        y:=v_q(z(P))=v_q(j(E)-j_*)/t\ \ge1/3,

$$
with $v_q(q)=1$. Under full level $p$ the $p$-marking extends uniquely from the special fiber across the formal disc by prime-to-$q$ étaleness. The origin of this marked disc is a characteristic-zero CM point $C_0$; the corresponding geometric automorphism of order $3$ or $4$ lifts along the constant CM equation. Its action on the lifted $p$-mark is the required $s$, since reduction is an isomorphism on geometric $p$-torsion. Thus $sC_0=C_0$. The statements also hold for an inverse orientation; in both cases $\phi(s)\ne1$.

The morphism from $X$ to the abelian summand, sent through $T(1-s)$ with base $C_0$, sends $P$ to torsion and $C_0$ to zero. Its logarithm on the residue disc is zero at $P$. More intrinsically, the integral of $(1-s)^*\omega=(1-\phi(s))\omega$, with inverse labeling giving the conjugate scalar, vanishes from $C_0$ to $P$. This follows by integrating an invariant form pulled back from the actual quotient, or by multiplying the value of the abelian difference by its torsion order, then dividing the zero integral in characteristic zero. The quotient and all curves have good reduction after extending the prime-to-$p$ level at this $q$; using the full Jacobian and its Néron extension gives the same formal logarithm. There is no need to know that the tangent map of the quotient at $C_0$ is nonzero, or that its full torsion injects after an arbitrarily ramified base change.

Write the nonzero marked expansion of the integral $\omega$ as

$$
                  (\alpha z^d+\alpha_1z^{d+1}+\cdots)\,dz .

$$
Here $\alpha\ne0$ in characteristic zero and $d\le2g-2$ for $g=g(X)$. The parameter is unramified on the full-level curve at the CM point: the extra coarse branching of order $t$ is already incorporated in (2), where $j-j_*$ has order $t$; a full $p$-marked elliptic curve has trivial stabilizer. All the coefficients are integral at $q$, by the smooth formal chart and the global integrality shown below. Integrating the series, putting $a=d+1$, gives

$$
 v_q(\alpha)\ \ge\ y+v_q(a)-
            \sup_{j\ge0}\big(v_q(a+1+j)-jy\big).                         \tag{3}

$$
Because $q\ge5,\ a\ge1$,
$\log_q(a+1+j)\le\log_q(a+1)+j\log_5(3/2)<\log_q(a+1)+j/3$ for $j>0$. Thus $y\le v_q(\alpha)+\log_q(2g+1)$. If $q>6g+6$, the supremum in (3) is zero: the term $j=0$ has zero valuation, and at $a+1+j=kq$ one has $j\ge kq-2g\ge3k\ge3v_q(kq)$. All other terms have nonpositive contribution. Consequently in this larger range $y\le v_q(\alpha)$. For $q\le6g+6$, the additional cost in (3) is at most $2v_q(\operatorname{lcm}(1,\ldots,6g+6))$. This puts the full depth of every contact, without any growing-$q$ hypothesis, under an ordinary integer norm.

## Multiplicative modular norm and its lowest elliptic coefficient

For one of the physical differentials, let $F=\omega/(2\pi i\,d\tau)$ in its standard component uniformization, already multiplied by $p^3(p+1)$ as above. It has weight two on $\Gamma(p)$. We record the integral normalization over all cusps. At a standard cusp on the full component union the pullback $\Omega_f$ has expansion $\sum_{j\ge1}a_j(f)x^{j-1}dx$, $x=\exp(2\pi i\tau/p)$. For $p\nmid j$ its $j$-th coefficient functional, restricted to $V_f=R_\theta$, has $U$-weight $jA$, of multiplicity one. The normalized vector $v_b=P_b\Omega_f$ is carried to the other $v_{b'}$ by the split diagonal as in R181. Hence the coefficient of any translate $\gamma e_\phi P_b\Omega_f$ is $a_j(f)$ times a finite matrix element of $\gamma e_\phi$ in this basis. It is given by taking the trace after the $P_{jA}$ projector and the split diagonal that carries $v_{jA}$ to $v_b$, exactly the derivation of (181.11) with $\gamma$ inserted. Expanding the displayed projectors costs at most the denominator $p^2(p+1)$, even if one keeps the redundant $P_b$ in the trace. All traces of finite group elements are sums of roots of unity and have modulus at most $p-1$. If $p\mid j$ the whole coefficient functional vanishes since $R_\theta^U=0$. Changing to $2\pi i\,d\tau$ adds just $1/p$. These statements apply to every cusp and every determinant component; the full split diagonal fixes the reference $\Omega_f$ and the remaining conjugations are in the geometric level group. It follows that every coefficient of every slash translate of $F$ is integral in $L_f=K_f(\zeta_{p(p+1)})$, of archimedean modulus at most $C p^{C}(1+j)^2$ in every embedding. We used the good Hecke bound $|a_j(f)|\le\tau(j)\sqrt j$ at $p\nmid j$. By the good-model $q$-expansion principle this normalization extends to a regular differential at every $q\nmid6p$; equivalently any negative vertical valuation would be detected at the standard cusp of a geometrically irreducible smooth determinant component.

Form the product over the $I=[\mathrm{PSL}_2(\mathbb Z):\overline{\Gamma(p)}]=p(p^2-1)/2$ geometric slash translates

$$
                             H=\prod_\gamma F|_2\gamma .

$$
It is a nonzero holomorphic form of weight $2I$ on the full modular group. Its ordinary $Q=e^{2\pi i\tau}$ coefficients are algebraic integers in $L_f$, by the preceding full set of integral fractional expansions and level-one invariance. Express $H$ in the level-one basis
$\Delta^i E_4^u E_6^v$, $v\in\{0,1\},\ 12i+4u+6v=2I$. These monomials have distinct initial powers $Q^i$ with coefficient one, and form a basis by the usual level-one ring and $E_4^3-E_6^2=1728\Delta$. Triangular elimination gives coefficients in $\mathcal O_{L_f}$, using only the first $1+\lfloor 2I/12\rfloor$ ordinary coefficients. Substitute in this expression the algebraic modular invariants of $({\cal E}_z,dx/(2y))$: $E_4=c_4,\ E_6=\pm c_6,\ \Delta=\Delta_{\cal E}$, with the sign for the Tate normalization. In the usual Tate model $c_6=-E_6$. The invariants here are $c_4=-48A,\ c_6=-864B,\ \Delta_{\cal E}=-16(4A^3+27B^2)$ for the two $A,B$ of (2). We obtain a nonzero polynomial of degree $O(I)$, since (2) maps dominantly to the $j$-line. Let $B(F,t)\in\mathcal O_{L_f}\setminus\{0\}$ be its lowest nonzero coefficient. It is computable by finite Fourier arithmetic and polynomial operations, without finding the zeros of a map to a Jacobian.

For every lift of (2) to a marked point the weight-two evaluation and the pulled-back differential differ by the same Kodaira–Spencer factor $L(z)\,dz$ for the fixed Hodge frame. Its leading value $L(0)$ is a rational $6$-unit. Explicitly the identity on the Tate curve $Q\,dj/dQ=-j E_6/E_4$ gives $L(z)=\pm(c_4/c_6)(dj/dz)/j$. For the cubic elliptic point $c_4/c_6=z/18,\ (dj/dz)/j=3/z+O(z^2)$; for the quartic elliptic point $c_4/c_6=1/(18z),\ (dj/dz)/j=-54z/(4+27z^2)$. Thus $L(0)$ is respectively $\pm1/6$ or $\pm3/4$. The product of the first nonzero coefficients $\alpha$ of the marked slash translates equals $L(0)^I B(F,t)$. Markings identified by extra automorphisms are counted with their slash multiplicities, which is exactly the defining modular norm. At $q\nmid6p$ every such factor is integral, and each possible actual marked lift occurs. Therefore

$$
                  v_q(\alpha_{\rm actual})\le v_q(B(F,t))
                            \le v_q(|N_{L_f/\mathbb Q}B(F,t)|) .

$$
The last inequality uses normalized valuations, integrality at every conjugate prime, and positive local degree. The choice of embedding can vary with the original matching prime.

Combining this with (3) proves (1) for the fixed marked datum with integer

$$
            \operatorname{lcm}(1,\ldots,6g+6)^2
                         \,|N_{L_f/\mathbb Q}B(F,t)| .                   \tag{4}

$$
If standard components or normalized physical frames have been Galois-conjugated in transporting the original point, use their conjugate choices; the resulting norm is unchanged for literal conjugates. Alternatively include all frames in the universal integer below. No assumption on other finite places occurs.

## Effective size and quantifiers

For every complex embedding use a fixed small complex disc about $z=0$ in (2). On that disc choose an analytic period basis of the smooth elliptic family. Its period ratio stays in a fixed compact subset of the upper half-plane, and comparison of the algebraic Hodge frame with the analytic normalized frame and its inverse is bounded by an absolute constant. This choice depends only on which one of the two displayed families is used. An alternative $p$-marking only permutes the slash factors. At $\Im\tau\ge c>0$ the full fractional Fourier bounds give

$$
       \big|(F|_2\gamma)(\tau)\big|\le
                 C p^C \sum_{j\ge1}(1+j)^2e^{-2\pi c j/p}\ll p^{C'}

$$
for every factor and every coefficient embedding, with an absolute $C'$. Their product, after Hodge comparison, is at most $\exp(C'' I\log p)$ on a fixed smaller disc. The substituted polynomial has degree $O(I)$; by Cauchy's coefficient bound its $B(F,t)$ has the same upper bound, after altering the constant. The coefficient degree is $[L_f:\mathbb Q]\ll p^4$, since $[K_f:\mathbb Q]\le\dim S_2(\Gamma_0(p^2))=O(p^2)$ and $\varphi(p(p+1))<2p^2$. The log of the norm in (4) is thus $O(p^7\log p)$, and $\log\operatorname{lcm}(1,\ldots,6g+6)=O(p^3\log p)$ since $g=O(p^3)$.

For $I_t(p)$ take the same lcm square and the product of the nonzero absolute norms constructed above over all possible normalized cusp forms, physical characters and nonzero $P_b$-input restrictions on every required frame and component. One can enumerate every $\mathrm{GL}_2(\mathbb F_p)$ frame rather than minimizing: there are $O(p^2)$ normalized eigenforms including coefficient embeddings, at most $p+1$ physical characters per nonsplit Cartan, $p-1$ nonzero inputs, $O(p^4)$ full frame changes, and $p-1$ components. This overcounts by at most a harmless polynomial and gives $O(p^9)$ factors. Zero restrictions are discarded by finite Fourier linear algebra; equivalently their full slash product is identically zero. The two local inverse orientations are included. Therefore $\log I_t(p)\ll p^{16}\log p\ll p^{17}$, and the claimed effective procedure is uniform. No mathematical execution is required for the symbolic bound.

For the all-complementary-part application, the coarse residual argument of the pure-primary depth theorem supplies a true pair of order $t^{v_t(p+1)}>2t$ on the original Frobenius class at every indicated conductor. Such a character is nontrivial on $C[t]$, and its true physical differential has precisely the regular cuspidal type used here. Every $q\in U$ is a genuine matching prime when the conductor is realized, so its complete positive contact, not only its membership in the conductor, is constrained by (1). The p-only divisibility condition does not establish vanishing for all matching inputs supported on its divisor primes.

## Orbit multiplicity, all coefficient embeddings and the sharper individual integer

In fact, for any one **actual** supplied physical differential as above there is a replacement integer of logarithm $O(p^2\log p)$ for the **entire left side** of (1), with no restriction on the number or size of matching primes. This uses the field of the original source, not just an isolated geometric coefficient calculation.

Write $c=(p+1)/2$ for the order of the projective determinant-one Cartan on the component, $D_f=[L_f:\mathbf Q]$, and put
$$
    A=1+\left\lfloor \frac{t(2g-2)}{c}\right\rfloor,\qquad
    W=\operatorname{lcm}(1,\ldots,6A+6).
$$
At a CM center of the relevant fiber the stabilizer in this Cartan has order at most $t$, because its elements must come from the actual elliptic automorphism group modulo signs. The order of vanishing of the differential is constant on this orbit, since the differential is an eigenvector. Its degree of zeros is $2g-2$, so the integer $a$ in (3) is at most $A$. We may consequently replace the small-prime loss there by $2v_q(W)$: for $q>6A+6$ use $j\ge kq-A-1\ge3k$ at $a+1+j=kq$, and otherwise $\log_q(A+1)\le2v_q(W)$. In particular $\log W=O(p^2\log p)$.

Fix the extension of $v_q$ to the algebraic closure. In the slash product, changing a single lifted marking by all $c$ elements of this Cartan gives $c$ factors counted with their multiplicities. On the same parameterized family the pullbacks differ only by roots of unity, since the changes act on the marked curve by deck transformations and the differential is on the physical line. This counts stabilizers too: these are separate changes of full basis in the slash product. Thus one can replace the single actual term in the valuation bound for $B(F,t)$ by $c$ times that term.

Moreover, the **same prime** $q$ contributes the same lower bound at every embedding of $L_f$. Extend any embedding to $\sigma\in G_{\mathbf Q}$. The conjugate slash product is the modular norm for the conjugate differential on the conjugate determinant component: both the product over full basis changes and the evaluation on the fixed rational families commute with conjugation. Equivalently take the product of algebraic weight-two evaluations on all the marked lifts with fixed Weil pairing, then apply $\sigma$. The quotient torsion statement holds on $\sigma P$ for the conjugate projector by conjugating the algebraic torsion relation. The conjugated mark is still a mark of the **same** rational elliptic curve. Its matrix change belongs to the original normalizer, which preserves $C[t]$ and acts on it by identity or inversion. At the fixed place over $q$, the extra automorphism of the reduced source therefore acts on the new mark through a generator of this same order-$t$ subgroup. The conjugate physical weight is nontrivial on that generator. The conjugate projector still commutes with the determinant-one Cartan; hence the required torsion relation for the difference with this generator follows also by applying the conjugate projector to the cusp-corrected difference as before. In particular this argument never applies a field automorphism to an analytic integral. It first conjugates algebraic data and then performs the same local argument at the fixed place. The coordinate $y=v_q(j(E)-j_*)/t$ does not change.

For a positive integer $N$ put $R_h(N)=\prod_\ell\ell^{\lfloor v_\ell(N)/h\rfloor}$. The preceding two multiplicities give
$$
 v_q(|N_{L_f/\mathbf Q}B(F,t)|)
       \ge D_f c\big(v_q(j(E)-j_*)/t-2v_q(W)\big).
$$
Thus the entire product of contacts in (1) divides the explicit integer
$$
              W^{2t}\ R_{D_fc}\!\left(|N_{L_f/\mathbf Q}B(F,t)|^t\right).
$$
Indeed the contact exponents and the subtracted lcm exponents are integers after multiplication by $t$. Since $\log R_h(N)\le(\log N)/h$ and each conjugate has log modulus at most $O(I\log p)$, the promised individual bound follows. Taking the product of these smaller integers over the same at most $O(p^9)$ data gives a universal integer, depending only on $p,t$, of log size $O(p^{11}\log p)$. Neither the individual nor the universal statement requires finding a non-CM rational point in order to construct the integers.
