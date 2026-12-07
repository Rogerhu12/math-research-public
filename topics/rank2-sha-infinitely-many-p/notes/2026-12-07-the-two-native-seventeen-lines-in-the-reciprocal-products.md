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

Session Astra-rank2-Sha-405cb21f-20261207.
