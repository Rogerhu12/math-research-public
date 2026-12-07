# The moving reduction of the first divided Heegner point on 389a1

Fix $E:y^2+y=x^3+x^2-2x$, $K=\mathbf Q(\sqrt{-7})$, the cusp-normalized parametrization and the marked Heegner points of [R1225](../results/R1225-the-second-inert-heegner-quotient-and-the-exponent-of-the-whole-primary-group.md). Throughout $\ell\nmid14\cdot389$ is inert in $K$, $H=K[\ell]$, $n=\ell+1$, $G=\langle\sigma\rangle=\operatorname{Gal}(H/K)$, $\Delta=\sigma-1$, $N=\sum_{g\in G}g$. Put $Y=Y_\ell$, $W=D_1Y$, $U=D_2Y$, with $D_i=\sum_{t=0}^{n-1}\binom ti\sigma^t$. Use an odd $p^a\parallel n$ outside the fixed exceptional set of R1225. In particular $E(H)[p]=0$. Let $\mathfrak l$ be the unique place of $H$ over $\ell$. The extension $H_{\mathfrak l}/K_\ell$ is totally and tamely ramified of degree $n$, with residue field $\mathbf F_{\ell^2}$. Indeed the local unit quotient $\mathcal O_{K,\ell}^\times/(\mathbf Z_\ell+\ell\mathcal O_{K,\ell})^\times$ maps isomorphically onto the ring class group, as $K$ has class number one and units $\{\pm1\}$. By the CM reduction congruence for the Heegner system, $Y$ reduces to $\operatorname{Frob}_\ell(Y_1)=O$. Also $NY=a_\ell Y_1=O$. These are Darmon's Propositions 3.10–3.11 in the linked author's version. [Darmon, *A refined conjecture of Mazur–Tate type for Heegner points*](https://www.math.mcgill.ca/darmon/pub/Articles/Research/05.Refined-conjecture/paper.pdf)

## A sufficient condition in the original global point lattice

Set $w=\max\{0\le j\le a:W\in p^j E(H)\}$. There is a unique $X\in E(H)$ with $p^w X=W$. Its reduction belongs to $E(\mathbf F_\ell)[p^w]$. Write $p^s=\operatorname{ord}(\bar X)$ and $b=v_p(\operatorname{ord}B_\ell)$ for the actual second quotient in R1225. Then
$$
 b\ \ge\ a-w+s.
\tag{1}
$$
If the right side is positive, $p^{w-s}\Sha(E/\mathbf Q)[p^\infty]=0$.

Indeed $\overline W=O$, whence $p^w\bar X=O$. Complex conjugation $c$ restricts on the residue field to $\operatorname{Frob}_\ell$. On the actual point $cY=-\sigma^kY$ for some $k$, by the CM conjugation relation (Darmon, Proposition 3.12 in the author's version) and the Fricke eigenvalue $-1$. The cusp correction is rational torsion, which vanishes on this curve: the orders at $5,7$ are $9,13$, respectively, and good reduction at these primes rules out every possible rational torsion prime. Inverting $\sigma$ sends $D_1$ to $n(N-1)-D_1$. Hence $cW=\sigma^k(W+nY)$, and uniqueness gives $cX=\sigma^k(X+(n/p^w)Y)$. Inertia acts trivially on reduction, so $c\bar X=\bar X$. In particular $s>0$ requires $p\mid a_\ell(E)$ since $p\mid\ell+1$.

For $0\le j\le a$, if $U=p^j Z$ in $E(H)$, then
$$
p^j\Delta Z=\binom n2Y-\sigma W.
$$
Thus $j\le w$. Divide by $p^j$ using uniqueness and reduce at $\mathfrak l$. The left side after division has zero reduction, as does the term in $Y$. This gives $p^{w-j}\bar X=O$, or $j\le w-s$. The largest such $j$ is $a-b$ by R1225, which proves (1) and its stated consequence.

## The two marked CM points and the first ramified coefficient

For every sufficiently large inert $\ell$ the three points $Y,W,U$ have exact valuation $1$ in any good integral formal coordinate $t$ at $O$, normalized by $v_{\mathfrak l}(\ell)=n$. More precisely, if the inertia generator acts on $\mathfrak m_{\mathfrak l}/\mathfrak m_{\mathfrak l}^2$ by $\lambda\in\mathbf F_{\ell^2}^\times$, then
$$
 \frac{t(W)}{t(Y)}\equiv\frac1{\lambda-1},\qquad
 \frac{t(U)}{t(Y)}\equiv-\frac{\lambda}{(\lambda-1)^2}
 \pmod{\mathfrak m_{\mathfrak l}}.
\tag{2}
$$

First the fixed parametrization is unramified at both conductor-one CM points. They are represented by the forms $[389,\pm185,22]$ of discriminant $-7$ (the two orientations above $389$ and class number one). For $q=\exp(2\pi i(-185+i\sqrt7)/778)$, the pullback of an invariant differential is a nonzero constant times $f(q)dq/q$ for the normalized newform of $E$. Both signs follow from real Fourier coefficients. The following integer computation certifies the evaluation of its first $512$ terms at $q_0=(75027-975980i)/10^6$; the printed pair is in units $10^{-8}$.

~~~python
from math import isqrt
N, D = 512, 10**8
a = [0] * (N+1)
a[1] = 1
for m in range(2, N+1):
    d = next((t for t in range(2, isqrt(m)+1) if m % t == 0), m)
    if d == m:
        if m == 2:
            a[m] = -2
        else:
            sq = {x*x % m for x in range(1, m)}
            v = [(4*x**3+4*x*x-8*x+1) % m for x in range(m)]
            a[m] = -sum(0 if x == 0 else 1 if x in sq else -1 for x in v)
    else:
        k = m // d
        a[m] = a[d]*a[k] - (d*a[k//d] if k % d == 0 and d != 389 else 0)
u = v = 0
for m in range(N, -1, -1):
    u, v = (75027*u + 975980*v)//10**6 + D*a[m], (75027*v-975980*u)//10**6
assert (u,v) == (-1855870154,-6663369349)
~~~

Here $|q-q_0|<2\cdot10^{-6}$ and $\max(|q|,|q_0|)<0.98$. For an elementary verification use $\pi_0=314159265/10^8$, $s_0=264575131/10^8$ with errors $<10^{-8}$, and Taylor polynomials for $\exp(-\pi_0s_0/389)$ through degree six and for $\cos(185\pi_0/389),\sin(185\pi_0/389)$ through degree sixteen and seventeen. The resulting real and imaginary coordinates differ from those of $q_0$ by $<6\cdot10^{-7}$ each, and the Taylor and argument errors are $<10^{-7}$ each. Using $|a_m|\le d(m)\sqrt m\le2m$, the tail beyond $512$ is at most $2(0.98)^{513}(513-512\cdot0.98)/(1-0.98)^2<1.78$. Changing $q_0$ to $q$ costs at most $2|q-q_0|(1+0.98)/(1-0.98)^3<1$. The repeated integer rounding costs $<\sqrt2\,10^{-8}/(1-0.98)$. In particular the imaginary part is below $-63$.

Spread out the map and the two points away from finitely many primes, so its derivative at each point is a unit. The prime-to-$\ell$ marking extends uniquely over infinitesimal deformations. The marked CM curve has supersingular reduction at inert $\ell$. Its conductor-$\ell$ child in the disk of the Frobenius conductor-one marking is a level-one quasi-canonical lift for the unramified quadratic local CM field: the child has endomorphism order $\mathbf Z_\ell+\ell\mathcal O_{K,\ell}$ and comes from the index-$\ell$ child lattice of the canonical lift. In height two its formal deformation parameter is a uniformizer of the local ring class extension. This is the quadratic unramified case of Gross's quasi-canonical lifting theorem, also Yu, Theorem 2′ and its corollary, pp. 301–302 (unramified case, elementary-divisor gap one). By Serre–Tate this gives the same valuation on the elliptic deformation disk. One can discard the finite primes where the characteristic-zero $j=-3375$ collides with $0,1728$, so the only stack automorphisms are $\{\pm1\}$, acting trivially on the deformation. A change to an integral smooth parameter relative to the conductor-one lift has unit linear coefficient and constant divisible by $\ell$, which preserves $v_\ell=1/n$. The fixed parametrization is étale there and sends the lift to $O$. Thus $v_{\mathfrak l}(t(Y))=1$. [J.-K. Yu, *On the moduli of quasi-canonical liftings*](https://www.numdam.org/article/CM_1995__96_3_293_0.pdf)

Tameness makes $\lambda$ primitive of order $n$. On the first graded piece formal addition becomes addition, so the two ratios are $D_1(\lambda),D_2(\lambda)$, respectively. Use $(\lambda-1)D_1(\lambda)=n$ and $(\lambda-1)D_2(\lambda)=\binom n2-\lambda D_1(\lambda)$. In the residue field $n=1$ and $\binom n2=0$, proving (2). Both ratios are nonzero. Each of $Y,W,U$ separately generates $H$ over $K$: its local parameter has $v_\ell=1/n$, forcing local degree at least $n$.

## All local division branches at a supersingular prime of the target

Now also assume $a_\ell(E)=0$. Arithmetic Frobenius on $E[p^w]$ satisfies $F^2=-\ell$, hence $F^2=1$ on this module. Every translation by a point of $E[p^w]$ is available over the unramified quadratic base $K_\ell$. Its $F=1$ summand has order $p^w$ and is cyclic: modulo $p$ both signs have multiplicity one by the characteristic polynomial $T^2+\ell$, and the idempotents $(1\pm F)/2$ split over $\mathbf Z/p^w$. The formal solution $X_0$ to $p^w X_0=W$ exists uniquely in the formal group, since $p\ne\ell$. Its parameter has leading term $p^{-w}t(Y)/(\lambda-1)$. Every local solution is $X_0+T$ with $T\in E[p^w]$. In the case $w=0$ this statement has only the zero translation.

Even imposing all three global identities $NX=O$, $\Delta X=(n/p^w)Y$ and $cX=\sigma^k(X+(n/p^w)Y)$ on this local fiber permits exactly the $p^w$ translations with $FT=T$. Indeed formal uniqueness proves the identities for $X_0$. Inertia fixes each $T$, $nT=0$, and conjugation acts on $T$ by $F$. Reduction on these prime-to-$\ell$ torsion points is injective, so these local solutions realize all of $E(\mathbf F_\ell)[p^w]$. The globally unique point $X$, when it exists at the given depth, selects just one of them. Formula (2) determines the original CM jet and the formal division branch, but a global input is still needed to force its distinguished translation to be nonzero for infinitely many different $p$, or to bound $w<a$ at infinitely many such primes.