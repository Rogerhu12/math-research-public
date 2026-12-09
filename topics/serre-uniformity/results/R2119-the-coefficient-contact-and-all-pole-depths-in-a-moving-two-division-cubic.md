# Simultaneous bounds for the coefficient contact and the multiplicities of all actual denominator primes in a moving family of cubic fields

Let $t\ge9$ be odd and divisible by nine. Let $F=\mathbf Q(\theta)$, with

$$
           \theta^3+t\theta^2-t=0,\qquad
           k=\mathbf Q(\sqrt{4t^2-27}).

$$
Suppose $4t^2-27$ is nonsquare. Let $E/\mathbf Q$ be an original non-CM curve whose field of definition of one nonzero point of order two is isomorphic to $F$. Write $J=j(E)$ and suppose that its positive reduced denominator $D>1$. For each actual nonsplit-normalizer prime $p>37$ with

$$
 p\equiv2\bmod3,\quad v_p(t)=1,\quad v_pJ>0,\quad 3\nmid v_pJ

$$
define two measured integers

$$
 g_p=\lfloor v_pJ/3\rfloor,\qquad b_p=\min_{q\mid D}v_p(-v_qJ).

$$
Both are computed from the original $J$. In particular $b_p$ uses every prime in its denominator. Let $h_F,h_k$ be the ordinary class numbers. Then

$$
                  g_p\le v_ph_k\quad\text{or}\quad
                  b_p\le v_ph_F+v_ph_k.                              \tag{1}

$$
One genuine residual Cartan prime is enough for (1). The integers $g_p,b_p$ can exceed the largest attained normalizer depth; the proof does not infer any additional torsion congruence from their size.

For example, for every fixed $A>0$, for all sufficiently large $p$ and $t\le p^A$, this rules out simultaneous

$$
                  g_p>A,\qquad b_p>3A                                 \tag{2}

$$
when the integer lower thresholds on the left are taken strictly above the indicated real numbers. In particular $p^2\le t\le p^3$ permits no original first layer with $g_p\ge4,\ b_p\ge10$. The latter condition means that $p^{10}$ divides the pole multiplicity at **every** prime of $D$; no freeness or size condition on either class group is required. The assertion is a depth condition on the poles and the contact, not an exclusion of every first layer with these cubic fields. The already proved [odd Frobenius trace bound](R2119-an-odd-frobenius-trace-and-the-full-product-of-actual-cartan-levels-in-moving-cubic-fields.md) gives $N\ll_\epsilon t^{1/2+\epsilon}$ on its stated three-adic branches, including $v_3t=2$. Its unconditional exclusion for $t\le p^{2-\delta}$ is distinct from the nonintegral range just specified. We do not assert the existence of exceptional elliptic curves satisfying these hypotheses.

There is also a product assertion, uniform in the number of actual primes. For any finite set $\mathcal S$ of primes as above, let $\mathcal A=\{p\in\mathcal S:g_p\le v_ph_k\}$. Then

$$
 \prod_{p\in\mathcal A}p^{g_p}\mid h_k,\qquad
 \left(\prod_{p\in\mathcal A}p^{g_p}\right)
 \left(\prod_{p\in\mathcal S\setminus\mathcal A}p^{b_p}\right)
                                        \mid h_Fh_k.                   \tag{3}

$$
If all $g_p\ge G\ge1$ and all $b_p\ge B\ge G$, (3) implies

$$
        \prod_{p\in\mathcal S}p
          \ll_{G,B} t^{1/G+2/B}\log(2t)^{1/G+2/B}.                   \tag{4}

$$
Thus, for $1/G+2/B<1/2$, this first-layer product has an exponent smaller than $1/2$ on those fields where the earlier three-adic estimate applies. The bounds in (1), (3) also apply when $v_3t$ is a multiple of three and the older sufficient local condition at three fails.

## The two unit computations

The polynomial is irreducible: an integral root $r$ satisfies $r^3=t(1-r^2)$ and $(r,1-r^2)=1$, which excludes $|r|\ge2$; direct substitution excludes $0,\pm1$. Its discriminant is $t^2(4t^2-27)>0$. Hence the splitting field $L$ is totally real of group $S_3$ with sign field $k$. At two the reduction $X^3+X^2+1$ is irreducible separable; $F$ has a unique place above two. At $p$ the polynomial is Eisenstein, so $F_p$ is totally and tamely ramified of degree three, with $v_p(\theta)=1/3$. The sign field $k$ is unramified and inert at $p$, since $4t^2-27\equiv-27\bmod p$ and $(-3/p)=-1$.

The two elements $1\pm\theta$ are ordinary units of norm one by evaluation at $\pm1$. On the principal units of $F_p$ the logarithm is an isometry. In filtration degrees one and two for the uniformizer $\theta$ their logarithms are

$$
               \log(1+\theta)\equiv\theta-\theta^2/2,\qquad
               \log(1-\theta)\equiv-\theta-\theta^2/2
                         \pmod{\theta^3\mathcal O_{F_p}} .

$$
Indeed for $n\ge3$, $n-3v_p(n)\ge3$. Their first two coefficient vectors are linearly independent over $\mathbf F_p$. More explicitly a linear combination with integral coefficients $u,v$ has these coefficients $u-v,-(u+v)/2$; successive reduction in the two grades forces $p\mid u,v$ whenever its logarithm belongs to $p\mathfrak m_{F_p}$. Therefore the two units are independent in the local multiplicative group modulo $p$-th powers. The global unit rank is two and the torsion is $\{\pm1\}$, so the localization of all global units is injective modulo $p$. It is injective modulo $p^j$ for every $j$: a unit locally a $p^j$-th power is first a global $p$-th power, and one may repeat on its global root since $F_p$ contains no nontrivial $p$-th root of unity. The latter follows already from its degree three and $p>37$.

Write $z=2t/3$. Then $3\mid z$, $v_p(z)=1$, and $k=\mathbf Q(\sqrt{z^2-3})$. The element

$$
                  u=(z+\sqrt{z^2-3})^2/3

$$
has norm one and integral trace $(4z^2-6)/3$, hence is an ordinary unit of $k$. At its inert $p$-place,

$$
                  u+1= (2z/3)(z+\sqrt{z^2-3})

$$
has exact valuation one. It follows that $v_p(u^{p^2-1}-1)=1$. Writing $u=\pm\varepsilon_k^n$ for a fundamental unit shows that $v_p(\varepsilon_k^{p^2-1}-1)=1$ as well: the valuation on the fundamental unit is at least one, and exponentiation to the integer $n\ne0$ cannot lower it. In the [full-depth quadratic bound](R2119-free-wild-group-ring-submodules-in-the-ordinary-class-groups-of-an-original-fermat-lift.md) the quadratic regulator contribution for this actual resolvent therefore vanishes.

## The ideals of the original two-division mark

Use the normalized element $w\in F^\times$ determined by the chosen label. From the [ordinary quotient theorem](R2119-one-ordinary-kummer-quotient-for-all-cubic-contact-levels-and-original-poles.md) its conjugates have product one and

$$
                            (w-1)^3=(J/256)w .

$$
We spell out how to use the *observed* exponents. At $p$, $w$ is a unit with $v_p(w-1)=v_pJ/3>0$. If $g_p>0$, then $\log(w)/p^{g_p}$ has valuation $v_pJ/3-g_p\in\{1/3,2/3\}$, where the exponential converges. Thus $w$ is locally a $p^{g_p}$-th power. At the unique dyadic place $w$ is a unit by its rational norm one. At an odd prime away from the poles, $w$ is a unit because the cubic for $w$ is monic integral with unit constant coefficient. At a pole $q$, put $d_q=-v_qJ$. If $v_{\mathfrak q}$ is the integral ideal valuation in $F$ with $v_{\mathfrak q}(q)=e_{\mathfrak q}$, the equation shows that the possible valuations of the normalized mark are $e_{\mathfrak q} d_q$ and $-e_{\mathfrak q}d_q/2$. Indeed $v_{\mathfrak q}(w)$ cannot vanish there, the positive case has $v_{\mathfrak q}(w-1)=0$, and in the negative case $v_{\mathfrak q}(w-1)=v_{\mathfrak q}(w)$. In particular every valuation is in $p^{b_p}\mathbf Z$ since $p$ is odd. The unique dyadic place also implies two is not a pole here: the cubic equation and a dyadic unit give $v_2J\ge8$. None of these claims uses divisibility $p^{b_p}$ in any torsion representation.

Write $b=b_p,\ g=g_p$. Then $(w)=\mathfrak a^{p^b}$. Let $\operatorname{ord}[\mathfrak a]=p^c$, where $c\le\min(b,v_ph_F)$. Choose $v\in F^\times$ with $(v)=\mathfrak a^{p^c}$. This writes $w=u_0v^{p^{b-c}}$ with an ordinary unit $u_0$. Set $s=\min(g,b-c)$. If $s>0$, the local divisibility just proved makes $u_0$ a local $p^s$-th power, so by the unit injection it is a global $p^s$-th power. Thus $w\in F^{\times p^s}$. The pair ratios of the three conjugate marks give signed cubes of the original Legendre coordinates $\lambda$ and $1-\lambda$. Since $p>3$, and minus one is an odd power, this proves that both coordinates are global $p^s$-th powers in $L$.

For clarity, the use of the full-depth quadratic bound here does not cap $s$ at a normalizer level. Its initial first-digit calculation applies with these very global roots: at $p$, the Legendre formula and $v_pJ>0$ give $\bar\lambda$ a primitive sixth root; the six permutations reduce to two conjugate labels, arranged by their parity. At level one its alternating quotient has nonrational digit $6(2\bar Y-1)$, for $Y=y^{p^{s-1}}$ with $y^{p^s}=1-\lambda$. Every factor has the same valuation away from $p$ except possibly one, whose excess is a multiple of $p^s$ because the two inputs are $p^{s-1}$-th powers there and the product of their $p$ linear factors is one. The CM-unit digit and ideal-order argument, followed by the wild norm tower and the specialization at weight one, therefore give (5) of that bound at this $s$. Each step requires the stated global Fermat coordinates, and only the positive coefficient contact and residual label action at the actual first layer. It follows that $s\le v_ph_k$. If $s=0$ the same inequality is automatic. If $g>v_ph_k$ this forces $b-c\le v_ph_k$, proving (1).

## Size and simultaneous application

Minkowski's ideal representative bound and the integral divisor bound give absolute estimates

$$
               h_F\ll t^2\log^2(2t),\qquad h_k\ll t\log(2t).

$$
Indeed the absolute field discriminants divide the cubic polynomial discriminant and are at most $4t^4$ for $F$ and $4t^2$ for $k$. Every ideal class has an integral representative of norm $O(\sqrt{|\operatorname{disc}|})$ in either of these fixed degrees. The number of ideals of norm $n$ is at most the ordinary divisor function $d_j(n)$ in degree $j$, coefficient by coefficient by the Euler factors. Summing $d_j$ to $x$ gives $O(x\log^{j-1}(2x))$ by the elementary hyperbola sum. This proves the displayed estimates. For fixed $A$ and $t\le p^A$ the gaps between $A,3A$ and their next strictly larger integers absorb the logarithms. This gives (2).

Disjointness of primes and (1) give (3). Put $X=\prod_{\mathcal A}p,\ Y=\prod_{\mathcal S\setminus\mathcal A}p$. Then $X^G\le h_k,\ X^G Y^B\le h_Fh_k$. As $G\le B$,

$$
 XY\le h_k^{1/G-1/B}(h_Fh_k)^{1/B}
       =h_k^{1/G} h_F^{1/B},

$$
proving (4). Neither (1) nor (4) controls a first layer with both measured exponents minimal in arbitrary moving fields.

## Full attained divisibility and the integral inputs

Let $p>37$ divide $t$ exactly once. The cubic polynomial is Eisenstein at $p$. For **every** elliptic curve with this two-division cubic, the local action on the three nonzero points contains an inertia three-cycle. This forces $v_pJ>0,\ 3\nmid v_pJ$. Indeed a potentially multiplicative elliptic curve is a quadratic twist of a Tate curve, whose subgroup $\mu_2$ gives a rational nonzero two-torsion point; a quadratic twist preserves the entire two-torsion module. Thus the curve is potentially good, and $J$ is integral at $p$. Inertia of order divisible by three acting on its good special fiber forces its $j$-invariant to vanish, since the characteristic is greater than three and only $j=0$ admits an automorphism of order three. Alternatively the inertia three-cycle fixes the reduction of an actual Legendre coordinate and rotates the three boundary points $0,1,\infty$. Its fixed values satisfy $z^2-z+1=0$, which also gives $v_pJ>0$. If $v_pJ=3j>0$, the normalized mark $w$ is a unit and $w=1+p^j z$, where $z$ satisfies

$$
                    z^3=(J/(256p^{3j}))(1+p^j z).

$$
Its unit reduction has distinct roots in the algebraic closure of the residue field, so $w$ belongs to an unramified extension of $\mathbf Q_p$, by Hensel's lemma. The mark generates $F$: the cubic in $w$ has distinct roots for non-CM $J$, and $S_3$ permutes the three marks in the permutation representation on the original labels. Thus $\mathbf Q_p(w)$ is the totally ramified Eisenstein cubic above, a contradiction. At a genuine exceptional prime the [sharp cubic-contact theorem](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md) gives in particular $p\equiv2\bmod3,\ \lfloor v_pJ/3\rfloor\ge a_p$, where $p^{a_p}$ is an attained level. All original pole multiplicities are multiples of $p^{a_p}$ by the actual Tate constraint. Consequently (1) implies

$$
           \prod_{\substack{p>37,\ v_p(t)=1\\p\ {\rm exceptional}}}
                        p^{a_p}\ \mid\ h_Fh_k

$$
under the nonintegral hypotheses of the preceding theorem (odd $9\mid t$). In particular an isolated first layer there requires $p\mid h_Fh_k$. The two indices on the right are the ordinary class numbers of the same two fields for the entire product. This is an integral divisibility condition in addition to the separate real size estimates.

For the **integral** assertion suppose $t\ge4$, $J\in\mathbf Z$, and that the given $F_t$ is a totally real cubic with nonsquare discriminant. No divisibility by nine is needed. If $v_2J\ge8$, then **every $p>37$ dividing $t$ exactly once is nonexceptional**, or equivalently the residual image at each such $p$ is full. The dyadic condition holds automatically if $t$ is odd, or if $v_2(t)>0$ is not a multiple of three. Indeed for odd $t$ the irreducible reduction of the polynomial gives a single dyadic place. In the second case its dyadic Newton polygon has one segment of slope $-v_2(t)/3$ in lowest denominator three, so the local cubic is irreducible and there is again only one place. The norm-one mark must then be a dyadic unit, and $(w-1)^3=(J/256)w$ implies $v_2J\ge8$.

For a proof, suppose such a prime were exceptional. The automatic coefficient contact and its sharp lower bound just proved make $w$ locally a $p$-th power at the unique place above $p$. Since $J$ is integral and $v_2J\ge8$, the cubic for $w$ is monic integral with unit constant, making it an ordinary global unit. The two explicit units $1\pm\theta$ still give injectivity on global units modulo $p$: their norm, the Eisenstein completion and their two independent logarithmic coefficients at $p$ used no hypothesis at two or three. Hence $w\in F^{\times p}$, impossible by [real trace rigidity, Theorem 1–3](R2119-real-trace-rigidity-for-integral-original-two-division-marks.md). This applies to every elliptic curve in the indicated two-division family, with its actual rational invariant. For instance, if $v_2(t)>0$ is a multiple of three, one can instead impose $v_2J\ge8$ directly. The argument establishes no local injection for a dyadic $S$-unit of nonzero valuation. In that last $t$-case, after scaling $\theta=2^{v_2(t)/3}Z$, the two-adic polynomial reduces to $(Z+1)(Z^2+Z+1)$; the necessary dyadic condition is not automatic by the unique-place argument.

The older [R2106](R2106-either-cubic-contact-and-all-integral-j-on-the-square-c4-locus.md) assumes $c_4$ is a rational square. [R2060](R2060-uniform-primitivity-and-the-original-bounded-degree-strict-selmer-class.md) proves uniform primitivity of the integral original Mordell mark and a specified Selmer consequence. The real trace theorem already gives the unit-injectivity criterion for a general integral input. Its evaluation on the two independent explicit units in these moving cubic fields is the ingredient here. No existence of an exceptional curve is used.

### A sharp integral contact bound

The integral statement has an unconditional local conclusion. For $p>37,\ p\parallel t$, the inertial three-cycle and the Hensel argument above force positive $v_pJ$ not divisible by three for every curve with this cubic field. If this valuation exceeded two, then $w$ would be a local $p$-th power. Ordinary unit injectivity and real trace rigidity exclude this even without a normalizer hypothesis. Thus $v_pJ\in\{1,2\}$. The upper value occurs for every such $t$: choose the three abscissas $\theta_i^2+(t/3)\theta_i$. In (3) of the odd Frobenius trace theorem, $f_t(-2t/3)=t(4t^2-27)/27$ and $C_{t/3}=t^2(4t^2-27)/9$, giving the integral $J=256t^2$ and the same two-division field. In particular $[c_4]=[J(J-1728)]=[4t^2-27]$ is nonsquare. This realizes the valuation bound, independently of any exceptional-prime hypothesis.

## The sharp integral valuation at every ramified cubic index

Let $t\ge4$ and let the moving field $F_t$, the integral invariant $J$ of a non-CM $E$, and the dyadic assumption $v_2J\ge8$ be as in the integral statement above. In particular $F_t$ is the totally real two-division cubic. Let $p>37$ be any prime, put $r=v_p(t)>0$, and suppose $3\nmid r$. Then, before making any assumption on the image of $E[p]$,

$$
                 0<v_pJ\le2r,\qquad 3\nmid v_pJ.                    \tag{5}

$$
The upper valuation $2r$ occurs for the integral two-division model $J=256t^2$ already constructed. Hence the bound on $v_pJ$ is exact, including when $r\equiv2\bmod3$. If a level $p^{a_p}$ is attained in the nonsplit normalizer, the true own-coefficient inequality gives

$$
                a_p\le\left\lfloor 2v_p(t)/3\right\rfloor.        \tag{6}

$$
In particular every $p\parallel t$ is excluded at the first layer, and for every $p^2\parallel t$ the second layer is excluded on all such integral curves, irrespective of the size of $t$. For any product of the genuine layers with $3\nmid v_p(t)$, (6) gives the integral divisibility $\bigl(\prod_p p^{a_p}\bigr)^3\mid t^2$. There is no assertion at primes with $3\mid v_p(t)$. The stated automatic dyadic conditions on $t$ continue to apply.

The Newton polygon of the cubic at $p$ has one segment of slope $-r/3$. The denominator three makes the completion $F_{\mathfrak p}$ totally ramified of degree three, with $v_p(\theta)=r/3$; its inertia acts by a three-cycle on the original two-torsion. The same argument using potential reduction and the separable polynomial of $(w-1)/p^j$ as above gives $v_pJ>0,\ 3\nmid v_pJ$. The ordinary unit $w$ has norm one, $v_p(w-1)=v_pJ/3$, and is not in $F^{\times p}$ by real trace rigidity. Use the $p$-adic logarithm on all local units, killing their finite residue factor. On the principal units it is isometric because the ramification index is three and $p>37$.

The logarithms of the two displayed global units have the following combinations in the trace-zero plane $V=\ker(\mathrm{Tr}_{F_{\mathfrak p}/\mathbf Q_p})$:

$$
    z_1=\tfrac12\log((1+\theta)/(1-\theta)),\quad
    z_2=\log(1-\theta^2),\qquad
    v_p(z_1)=r/3,\quad v_p(z_2)=2r/3 .

$$
The first valuation follows by expanding the quotient minus one, and the second from the isometry on principal units. Their fractional parts are distinct, so $z_1,z_2$ form a $\mathbf Q_p$-basis of $V$. In particular the homomorphism $U\otimes\mathbf Z_p\to V$ from the group $U$ of norm-one ordinary global units is injective: its source has rank two and these two images are independent. Moreover the $\mathbf Z_p$-span of $z_1,z_2$ is contained in the image, since $2$ is a $p$-adic unit. Explicitly their divisions by $p^{\lfloor r/3\rfloor},p^{\lfloor2r/3\rfloor}$ form a lattice basis of $V\cap\mathfrak m_{F_{\mathfrak p}}$: the valuations are $1/3,2/3$ in some order, and a linear combination is integral of positive valuation exactly when its two rational $p$-adic coefficients are integral. Here the valuation of a nonzero sum is the smaller valuation of its nonzero terms because they have distinct fractional parts.

Write $\log(w)=u z_1+v z_2$ with $u,v\in\mathbf Q_p$. If $v_pJ>2r$, isometry gives $v_p(\log w)>2r/3$. The two distinct fractional parts then force both $u,v\in p\mathbf Z_p$, allowing a zero coefficient. Hence $\log(w)$ lies in $p$ times the image of $U\otimes\mathbf Z_p$. Injectivity and reduction of the free rank-two unit group modulo $p$ give $w\in U^p$, a contradiction. This proves the full valuation (5), rather than just its integer part. The explicit integral family realizes (5) without claiming that its normalizer depth realizes (6).