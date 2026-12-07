# The two actual angular terms in the reciprocal rank-zero products

Use the common $B=1$ frame of [R1228](../results/R1228-the-original-source-as-two-unshifted-rank-zero-products.md), $\delta=\sqrt{-3}$, $\omega=(-1+\delta)/2$ and $\gamma=(7+\delta)/2$. Write $H=\sigma^2x$, $S$ for its normalized rank-two degree-$34$ source, and $H_3$ for the actual mass-one source of $E_{17^3}$ from [R308](../results/R308-jzero-rank-zero-reference-full-pcore-and-central-masses.md), transported to $B=1$. Put
$$
T_+(z)=H(2z)H(\gamma z),\qquad T_-(z)=H(2z)H(\bar\gamma z).
$$

**The complete two-source identity is**
$$
T_+=H_3-336\omega S,\qquad T_-=H_3-336\omega^2 S. \tag{1}
$$
For a direct check multiply the formula of R1228 for $H(\gamma z)/\sigma^{26}$ by $x(x^3-8)$. In the [R297](../results/R297-jzero-actual-cm13-mass-kernel-cm7-product-and-angular-source.md) basis $e_j=4^{-j}\sigma^{34}x^{2+3j}$, $0\le j\le5$, the resulting column is
$$
(-2048,48128,130048,25600,-53248,1024)
+\omega(6144,15360,9216,162816,-86016,0).
$$
The first vector is R308(1) for $H_3$ with $B=1$. The second is $-336S$ by R297(2). Conjugation gives the other identity. The six monomials are a basis, so (1) gives all angular components, including the old mass column. In particular $E_{17^5}$ and the remaining three eigenlines of R300(18) have coefficient zero.

**All split ordinary primes.** At the original good split $p>13$, the two common unit-domain masses in R1228 are both
$$
m_p=\nu_{H_3}(\mathbf Z_p^\times)
=1-c_3/\bar\pi,\qquad c_3=\psi_3(\mathfrak p)/\psi_1(\mathfrak p)\in\mu_3.
\tag{2}
$$
Here $\pi=\psi_1(\mathfrak p)$, with the ordinary place selected so that $\pi$ is a uniformizer. In (1) the $S$ term has zero unit mass. R308(11) at weight zero gives (2). The frame isomorphism taking $B=17$ to $B=1$ can be composed with the ordinary formal generator. A different compatible generator acts by a multiplicative unit dilation on the measure and preserves the unit domain. The normalization $H_3(0)=1$ fixes its scalar.

The factor in (2) is a unit outside a set of density zero. If it is a nonunit, $p\mid N(\bar\pi-c_3)=p+1-\operatorname{Tr}(\bar\pi/c_3)$. Hence $\operatorname{Tr}(\bar\pi/c_3)=1$ at sufficiently large $p$. The trace-one integers of $K$ form a single affine lattice of rank one and contribute $O(\sqrt X)$ possible elements of norm at most $X$. Thus [R1239](../results/R1239-bounded-depth-of-fixed-algebraic-logarithms-on-prescribed-primes.md) applies to the actual odd term $m_p\log_p(\gamma/\bar\gamma)$ on every positive-density subset specified by a split Chebotarev condition, without the strong-ray restriction. For every $\epsilon>0$ a common finite depth works on a set of all rational primes of lower density at least $1/2-\epsilon$. The complete even term remains in R1228(5).

## The degree-442 inverse and the actual split 13 vectors

The inverse slope $2/\gamma$ can be written with real denominator $13$. For $[\alpha]^*F(z)=F(\alpha z)$ the resulting fixed section is
$$
S_{\rm inv}=H(13z)\{H(2\bar\gamma z)-H(2\gamma z)\}
=([\bar\gamma]^*-[\gamma]^*)H_3
-336(\omega[\bar\gamma]^*-\omega^2[\gamma]^*)S .
$$
The identity $L_p([\alpha]^*F)=L_p(F)+\nu_F(\mathbf Z_p^\times)\log_p\alpha$ for $p$-unit $\alpha$ now gives
$$
L_p(S_{\rm inv})=m_p\log_p(\bar\gamma/\gamma)-336\delta L_p(S).
$$
All the displayed fixed logarithm comes from the difference of two pullbacks of $H_3$.

At $13$ each pullback is invariant under the theta translations by its order-$13$ isogeny kernel. Use the symmetric theta splittings on these complementary CM lines. The deck-translation splitting for an isogeny is symmetric because the pullback commutes with inversion. The ratio of two symmetric splittings on one kernel is a character $\xi$ with $\xi=\xi^{-1}$, hence trivial on that odd-order kernel. In the Schrödinger model on $\mathbf F_{13}$ the modulation-invariant line is spanned by $\delta_0$ and the translation-invariant line by $1$. Both have the same character for the diagonal subgroup $x\mapsto tx$. The common scalar in the chosen Weil splitting has no effect on this equality. Every compact character different from this unramified type projects both vectors to zero.

There is a concrete way to produce a new compact type. Fix $u,v\ne0$, a nontrivial additive character $\Psi$ of $\mathbf F_{13}$ and a nontrivial multiplicative character $\chi$. Use
$$
W(u,v)f(x)=\Psi(v(x+u/2))f(x+u).
$$
Apply $\sum_{t\ne0}\chi(t)W(tu,t^{-1}v)$ to the two vectors. At $x\ne0$ their images are respectively
$$
\Psi(-uv/2)\chi(-x/u),\qquad
\Psi(uv/2)\chi(vx)\sum_{h\ne0}\chi(h)^{-1}\Psi(h).
$$
At $x=0$ both vanish. The first expression uses $t=-x/u$ and the second uses $h=vx/t$. The Gauss sum has absolute value $\sqrt{13}$. Holding $u$ fixed and taking two different nonzero $v$ gives two independent pairs of scalar coefficients, since their ratios change by a nontrivial thirteenth root times a twelfth root. The common image is one compact character line. The displacement changes the two old torsion markings to $\bar\gamma w,\gamma w$ for $w\in E[13]$. It does not preserve the unshifted donor mass in (2) automatically.

## The two quadratic 13 twists

The direct quadratic twists of the two actual curves in (1) have coefficients $B=17\cdot13^3=37349$ and $B=221^3=10793861$ in $y^2=x^3+B$. Both have algebraic rank zero. We give the certification because it determines whether this pair could supply the high-rank input.

R306 gives conductor $36\cdot17^2$ and sign $+1$ for each mother curve (the conductor is $|D_K|N(34\delta)$ and the local sign conditions use the common global Hermitian parameter). The primitive quadratic character modulo $13$ has coprime conductor, so both new conductors are $N=36\cdot221^2$ and both new signs are $\chi_{13}(-36\cdot17^2)=+1$. The local factors at $2,3,13,17$ are one because the reduction is additive. The modular functional equation therefore gives $L(E,1)=2\sum_{n\ge1}a_n z^n/n$ for $z=e^{-2\pi/1326}$. Put $z_0=995273/10^6$. Elementary exponential bounds and $333/106<\pi<355/113$ give $|z-z_0|<10^{-6}$ and $\max(z,z_0)<0.996$. The Hasse bound and the Euler recurrence give $|a_n|\le d(n)\sqrt n\le2n$. The degree-$6000$ partial sum changes by at most $4\cdot10^{-6}/(1-0.996)^2=1/4$ on replacing $z$ by $z_0$. The remaining tail is bounded by $4(0.996)^{6001}/(1-0.996)<10^{-6}$.

This exact integer calculation gives a lower bound at $z_0$ scaled by $10^{10}$. Its two outputs are $58206847552$ and $11319071728$. Subtracting the two preceding error bounds still leaves a positive number for each curve. The analytic rank-zero theorem of Gross–Zagier and Kolyvagin gives the assertion on rational points.

~~~python
from math import isqrt

limit = 6000
conductor = 36 * 221**2
smallest = list(range(limit + 1))
for prime in range(2, isqrt(limit) + 1):
    if smallest[prime] == prime:
        for n in range(prime**2, limit + 1, prime):
            if smallest[n] == n:
                smallest[n] = prime

for coefficient in (17 * 13**3, 221**3):
    traces = [0] * (limit + 1)
    for prime in range(2, limit + 1):
        if smallest[prime] != prime or conductor % prime == 0 or prime % 3 == 2:
            continue
        legendre = [-1] * prime
        legendre[0] = 0
        for x in range(1, prime):
            legendre[x*x % prime] = 1
        traces[prime] = -sum(legendre[(x**3 + coefficient) % prime] for x in range(prime))
    coefficients = [0, 1] + [0] * (limit - 1)
    for n in range(2, limit + 1):
        prime = smallest[n]
        m = n // prime
        coefficients[n] = traces[prime] * coefficients[m]
        if m % prime == 0 and conductor % prime:
            coefficients[n] -= prime * coefficients[m // prime]
    scaled = 0
    for n in range(limit, 0, -1):
        scaled = 2 * 10**10 * coefficients[n] // n + 995273 * scaled // 10**6
    print(coefficient, 995273 * scaled // 10**6)
~~~

For the twists with ratio $13^b$ alone, preservation of the original local cubic character at $3$ requires $13^b$ to be a local cube. Indeed the Hilbert-90 character ratio is the cubic Kummer character or its inverse, and triviality on the compact norm-one torus forces that local Kummer character to be trivial. For rational units in $\mathbf Q_3$ the cube condition is membership in $\{\pm1\}$ modulo $9$, and a rational noncube cannot acquire a cube root in the quadratic extension $K_3$. Since $13\equiv4\bmod9$, this requires $3\mid b$. Thus the direct nontrivial rational twist at $13$ preserving that old cubic condition is the quadratic one just tested. This local restriction does not classify sources whose old local characters are deliberately changed. No new full-primary finiteness claim follows here.

## The dyadic change supplies an actual fixed pair of high-rank curves

Change the dyadic unit line as well and use the common sextic twist ratio $26^2$. The two resulting curves have the equations
$
E'_1:y^2=x^3+11492,\qquad E'_3:y^2=x^3+3321188.
$
Both have algebraic rank at least two. On $E'_1$ take $P=(-16,86)$, $Q=(13,117)$, and on $E'_3$ take $P=(-104,1482)$, $Q=(-68,1734)$. Substitution verifies the points. At $\ell=5,23$ there is a unique rational point of order two in the reduction because cubing is a bijection of the residue field. If its abscissa is $r$, the rational two-isogeny descent character is the squareclass of $x-r$, away from that point and $O$. Equivalently this is a group character because $x-r$ has divisor $2((r,0))-2(O)$ and the line through three points exhibits the product of their three $x-r$ as a square (evaluate the intersection cubic at $r$); it has value $1$ on doubles.

| Curve | $\ell$ | $r$ | $x(P)-r$ | $x(Q)-r$ | Nonsquare bits |
|---|---:|---:|---:|---:|---|
| $E'_1$ | 5 | 2 | 2 | 1 | $(1,0)$ |
| $E'_1$ | 23 | 2 | 5 | 11 | $(1,1)$ |
| $E'_3$ | 5 | 3 | 3 | 4 | $(1,0)$ |
| $E'_3$ | 23 | 13 | 21 | 11 | $(1,1)$ |

Thus the two reduction characters detect two independent classes modulo $2$ on each rational curve. Neither curve has rational $2$-torsion, since its coefficient has $2$-adic valuation $2$. Every rational torsion point is therefore twice a rational torsion point. Independence of the two classes modulo $2$ proves the rank bound over $\mathbf Q$.

Here the cubic character is the Kummer character of $26$ or its inverse according to the chosen local convention. It is trivial at $3$ since $26\equiv-1\bmod9$, and at $17$ since $\mathbf Q_{17}^\times$ units are cubes. At $2$ it has the same local Kummer datum as $98$, since $26/98$ is an odd rational $2$-adic unit and hence a cube. The calculation in [R1209](../results/R1209-the-full-original-frame-obstruction-to-any-finite-rational-sextic-family.md) therefore identifies the required physical vector as the $v_-$ line in the mother's normalization. Its character is still a nontrivial tame cubic character. At the split prime $13$ it has conductor exponent one and cubic order. The global Hermitian class can still be represented by $17$: at $2$ the two nontrivial tame cubic unit restrictions have the same local epsilon sign by R1209, at $3$ and $17$ the local character has not changed, and at the split place $13$ the two local characters are inverse on the two factors. In the normalization of R306(4) the split-place sign is $+1$: the product of the epsilon factors of $\theta,\theta^{-1}$ contributes $\theta(-1)$, and $\chi(\delta)=\theta(-1)$ cancels it. The other places have the original sign. Also $221/17=N\gamma$.

The quadratic $13$-twists of this pair, with $B=25247924$ and $7296650036$, both have algebraic rank zero. The two new high-rank curves have conductor $36\cdot221^2$: the original exponents stay unchanged at $2,3,17$ and the two degree-one primes above $13$ each enter the Hecke conductor once. All their local signs give global sign $+1$ by the preceding Hermitian calculation. For the two further quadratic twists the resulting character at $13$ still has conductor exponent one at each of these places, now of order six. Their local signs at the split place still multiply as above. At $2$ the quadratic character of $13$ is unramified and becomes trivial on $K_2^\times$ under the norm from the unramified quadratic field, at $3$ it is trivial since $13$ is a square in $\mathbf Q_3$, and at $17$ it is trivial since $13$ is a square in $\mathbf Q_{17}$ (its residue is $8^2$). The other good local factors leave the global sign unchanged. Thus the same conductor, sign and additive bad-prime Euler factors justify using the preceding exact central-value certificate with these two coefficients. Its respective scaled lower bounds at $z_0$ are $19647849109$ and $15281987084$. The same $1/4$ perturbation bound proves positivity.

The finite pair of cubic twists supplies two actual rational curves with the required rational rank. Its quadratic companions supply actual rank-zero curves with the corresponding old markings. If a translated period is projected entirely into the two high-rank lines, each line has zero central mass and the old unshifted mass (2) cannot be carried through that projection. The finite-field Gauss calculation above likewise places both images in a single compact character line. To deduce a result on the usual primary groups one still needs an arithmetic identity comparing an original derivative on the high-rank pair with the low-rank data, with its nonzero coefficient retained.

Session Astra-rank2-Sha-405cb21f-20261207.
