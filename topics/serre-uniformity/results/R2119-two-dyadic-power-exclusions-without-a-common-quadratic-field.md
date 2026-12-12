# Two dyadic power exclusions without a common quadratic field

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM with actual nonsplit normalizer image at $p>37$. Let $K$ be the Cartan field, $D=|\operatorname{disc}K|$, $\delta$ the permutation sign on $E[2]$, and $J=j(E)$. Define squarefree products
$$
 W=\prod_{\substack{q\nmid 2pD\\\delta\ {\rm ramified\ at}\ q}} q ,
 \qquad U=\prod_{\substack{q\nmid 6p\\v_q(J)>0,\ 3\nmid v_q(J)}}q .
$$
Either of the following hypotheses suffices, with the indicated $C$.

* Two ramifies in $K$ and $\delta|_{G_K}$ is unramified above two. Take $C=W$. There is no restriction on inertia at $p$ or on $p$ modulo three.
* Two is inert in $K$, $\delta$ is unramified at two, the original projective $p$-torsion inertia at two contains an element of order three, and the inertia at $p$ is the full Cartan. Take $C=WU$.

In both cases, for $M=DC^2$ one has
$$
          MD^2\log^8(2D)\log^2(2M)\gg p/\log^4 p.                     \tag{1}
$$
Also $J$ is integral whenever $M\le c_0p/\log^2p$ for a sufficiently small absolute $c_0$. In particular $M\gg p^{1/3}/\log^{14/3}p$, and for fixed $K$ one has $C\gg_K\sqrt p/\log^3p$. The two quadratic fields need not agree. In the first case the bound does not charge any additional factor for noncube contacts, even when that support is arbitrarily large.

## 1. Choice of an actual angle

Write $T$ for the projective nonsplit torus of order $p+1$. Any character $\psi$ of $T$ pulled back on $G_K$ is inverted by conjugation. For the characters used below it is trivial on rational idèles. Locally this follows on split places by inversion, and in general by transfer from $G_{\mathbf Q}$ to $G_K$: in the projective dihedral group an element inside $T$ transfers to its product with its inverse, and an outside element transfers to its square, also the identity. The restriction $\delta|_{G_K}$ is likewise trivial on rational idèles by the norm and the order two of $\delta$. Thus every product
$$
                       \theta_a=\psi^a\delta|_{G_K},\qquad (a,d)=1,
                         \quad d=\operatorname{ord}\psi
$$
is a ring class character. Indeed its local kernel contains the rational units and sufficiently deep principal units, hence the units of some quadratic order. We take its minimal ring conductor.

At a prime other than $p$ the projective inertia on restriction to $K$ has exponent dividing six. At a pole it is trivial by Tate and the normalizer condition. At a potential-good place the inertia action factors through automorphisms of the good geometric fibre. Each automorphism has order $1,2,3,4$ or $6$, by its degree-two integral characteristic polynomial with roots of unity, also in residue characteristics two and three. Quotienting by the scalar $[-1]$ leaves orders $1,2,3$. The unique involution fixing the origin as a group automorphism is $[-1]$ by the division property of the rational endomorphism algebra.

In the first branch set
$$
                           d=(p+1)/\gcd(6,p+1)
$$
and take any character of $T$ of this order. Its kernel contains every element of order dividing six, so it is unramified outside $p$ over $K$. On original inertia at $p$ the projective image is $T$ or $T^3$ by [R66 §2](R66-cubic-conductor-nonvanishing-and-tate-primes.md). In the latter case $3\parallel p+1$, hence $3\nmid d$. Thus the local order of $\psi^a$ there is $d$ either way. The quadratic multiplier can reduce the order by at most two. We can take $p$ sufficiently large so $d>8$, as (1) for the bounded primes follows by decreasing the absolute constant and the integrality assertion can be made vacuous there.

In the second branch inertia at two is inside $T$ projectively since $K$ is unramified there. Thus $3\mid p+1$. Take $d=3^{v_3(p+1)}$ and any $\psi$ of order $d$. It detects every order-three element of $T$. At two the restriction of each $\theta_a$ on units is exactly a nontrivial character of $\mathbf F_4^\times$: the wild group is pro-two, $\delta$ is unramified, and the projective order-three subgroup survives. At $p$ the full inertia hypothesis implies the order on units is $d$ or $2d$ after the quadratic multiplier. In both branches each character has angular order exceeding two at $p$, is tame there with ring exponent one, and $\operatorname{ord}(\theta_a^2)>2$.

## 2. Accounting for the conductors

For the first branch the restriction of the quadratic sign to $K$ is unramified above two by hypothesis. At an odd prime where $K$ is ramified the restriction of a rational quadratic character is always unramified: the quadratic tame inertia is killed by the ramification index two. At other odd places where the sign ramifies it retains conductor exponent one on the units of $K$, since the norm from an unramified quadratic extension is surjective on units (or one uses either split component). Therefore for every primitive $a$ the ring conductor is $pc_a$ with $c_a=W$.

For the second branch and $q\nmid 6p$ the order-three inertia on $E[p]$ appears exactly at $q\mid U$ by the same tame discriminant formula as in [the binary cancellation theorem, §3](R2119-power-growth-after-cancellation-of-full-cubic-inertia-by-the-binary-marking.md). At such a prime the inertia is cyclic and commutes with its element of order three, so the Cartan field is unramified and the cubic action survives over $K$. Its odd order is detected by $\psi^a$ and cannot cancel a quadratic. In fact $\delta$ is unramified there: $v_q(\Delta_{\min})$ could in principle be odd, but finite inertia with order divisible by three here has order three or six, which gives $v_q(\Delta_{\min})\equiv2,4,8,10\bmod12$. Thus the two supports outside $6p$ are disjoint. At three the restriction of $\psi^a$ to units has order dividing three by the inertia bound. Its ring conductor exponent is at most two by the local unit calculation in [R66 §3](R66-cubic-conductor-nonvanishing-and-tate-primes.md), also for a ramified quadratic completion. The quadratic sign contributes exponent at most one there. Consequently every ring conductor in this branch is $2pc_a$ with $c_a\mid 9WU$. These bounds apply to the same original curve at all angles.

## 3. Joint nonvanishing and the actual point

We may assume $M\le c_0p/\log^2p$, since (1) outside this range follows directly. By [the two residue character theorem](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md) each primitive $a$ and each regular $\alpha$ supply at least
$$
                     t\gg(p/M)^{1/4}/\sqrt{\log(2M)}
$$
complex systems, using $Dc_a^2\le81M$ and choosing $c_0$ sufficiently small to absorb the integer parts. Each one satisfies the required vanishing at this joint embedding by [the dihedral Selmer comparison](R2119-the-dihedral-selmer-comparison-for-each-coupled-binary-sign-system.md). If the common marking field is larger than the character field, take invariants of the kernel first.

Apply the [cyclic shift theorem](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md). We spell out why it also applies to the possible even $d$ of the first branch. Its oddness assumption was used to separate type embeddings and angle embeddings. For any $d\mid p+1$, $\gcd(d,p-1)\le2$, and $\mathbf Q(\zeta_d)$ and $\mathbf Q(\zeta_{p-1})$ are linearly disjoint: their compositum has degree $\varphi(\operatorname{lcm}(d,p-1))=\varphi(d)\varphi(p-1)$. All shifts, Ramanujan sums, torsion arguments and primitive coefficient estimates there hold without change. The value at the exceptional singleton in Fourier inversion is a root of unity, irrespective of parity. This proves integrality and
$$
                      (p/M)^{1/4}/\sqrt{\log(2M)}
                           \ll t\ll\sqrt D\log^2(2D)\log p .
$$
Taking fourth powers gives (1). For $M\le p$ the remaining conclusions use $D\le M$ or keep $D$ fixed, and for $M>p$ they follow immediately.
