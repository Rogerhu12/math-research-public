# R45. The original unary measure on every annulus and integral fixed entire dilation primitives

Fix either actual signed Jacobi factor $P=P_d$, $d=137,219$, and its integral ordinary measure $\mu=\mu_d$ in the [sigma supplement](R43-supplement-the-original-integral-sigma-measures-and-signed-moments.md). Let $\mu^\times$ denote its restriction to $\mathbb Z_p^\times$ and $W=W(\overline{\mathbb F}_p)$. The multiplication map $x\mapsto ux$ is written $[u]$. Keep the true Fourier roots $\pi,\bar\pi$, with $v_p(\pi)=1$, at a sufficiently large good split prime. Put $\varepsilon_d=(p/d)$, the product of the old quadratic residue symbols, and let $M_d$ be the projection of $\mu^\times$ onto the principal group using $\ell(x)=\log\langle x\rangle/\log(1+p)$.

**Theorem.** For the entire measures on the indicated sets,
$$
 \mu|_{p\mathbb Z_p}=\frac{\varepsilon_d}{\bar\pi}[\pi/\bar\pi]_*\mu,
 \qquad
 \mu|_{p^j\mathbb Z_p^\times}
     =\left(\frac{\varepsilon_d}{\bar\pi}\right)^j
                       [p^j\bar\pi^{-2j}]_*\mu^\times .                         \tag{1}
$$
Every centered ball $p^j\mathbb Z_p$ has zero $\mu$-mass. In particular for every integer $m\ge0$ the complete original moments satisfy
$$
 \int_{\mathbb Z_p^\times}x^m\,d\mu(x)
    =\left(1-\frac{\varepsilon_d\pi^m}{\bar\pi^{m+1}}\right)
                       \Omega^m P^{(m)}(0).                                      \tag{2}
$$

For fixed integers $b>1$ and $r\ge1$ define the complex entire function
$$
 Y_{b,r,d}(z)=\sum_{k\ge r}\binom{k-1}{r-1}P(z/b^k)
        =\sum_{m\ge1}\frac{P^{(m)}(0)}{(b^m-1)^r}\frac{z^m}{m!}.                \tag{3}
$$
If $b$ topologically generates $\mathbb Z_p^\times$, then
$$
 Y_{b,r,d}(z_E(t))\in\mathbb Z_p[[t]]
       \quad\Longleftrightarrow\quad M_d\in T^r W[[T]].                          \tag{4}
$$
The right side holds unconditionally for $r=1$. For $r=2$ it holds when the usual primary is infinite, by the original order comparison for $F_d$ and the full autocorrelation. These hypotheses refer to the same prime and curve. The choices $P,b,r$ on the left side are independent of $p$. If $b$ fails to generate, further tame or principal characters may obstruct the implication from the single principal component.

## Restriction to one Gaussian direction

Use $\nu=\mu_U\boxtimes\mu_U$, $H=\mathbb Z_p^\times\times p\mathbb Z_p$ and $J_d=e_dP\otimes P$. The two exact measure identities in the [full-ray supplement](R43-supplement-the-full-original-toric-measure-is-the-jacobi-autocorrelation.md) are
$$
 \sum_\beta\sigma_\beta(g_\beta)_*\nu
        =\pi[\pi]_*\nu+\bar\pi[\bar\pi]_*\nu,\qquad
 e_d\,\mu\boxtimes\mu=\sum_y v_d(y)W_d(y)(g_y)_*\nu.                           \tag{5}
$$
Scalar maps in the first equation act on both coordinates. Among all primary norm-$p$ letters the one with horizontal image modulo $p$ is $\alpha=\pm\operatorname{diag}(\bar\pi,\pi)$ in the matrix model. Its sign $\sigma_\alpha$ is 1. The actual Fourier roots stay unchanged. For every fixed old $y$ let $y'=\alpha^{-1}y$. The unique first letter with image line $g_y^{-1}H\bmod p$ is $\beta_y=\gamma_y^{-1}\alpha\gamma_{y'}$ up to a central sign. R40 (J2) gives $W_d(y)\sigma_{\beta_y}=\sigma_\alpha W_d(y')$. As measures restricted to the entire set $H$,
$$
 \left.\bar\pi[\bar\pi]_*(g_y)_*\nu\right|_H
       =\left.\sigma_{\beta_y}(g_\alpha g_{y'})_*\nu\right|_H .
$$
Indeed apply the first equation of (5) to the inverse image of any Borel test in $H$ by $g_y$; the $\pi$ term has no primitive mass and only $\beta_y$ remains. One can equivalently use compact open tests throughout. All central signs in substitutions disappear by the evenness of $U$.

The full old weights transform as $v_d(\alpha y')=\varepsilon_d v_d(y')$. At each old split $q$ the slope is multiplied by the ratio of the two Gaussian coordinates of $\alpha$ modulo $q$. Its quadratic symbol is $(p/q)$, since division by the denominator squared does not change the symbol; the axes have weight zero. At the nonsplit $q=3$ the old character is the norm character, giving $(p/3)$. Thus this transport has exactly the stated sign. Summing the preceding equation and using the second identity of (5) gives
$$
 \bar\pi\,([\bar\pi]_*\mu^\times)\boxtimes([\bar\pi]_*(\mu|_{p\mathbb Z_p}))
   = \varepsilon_d\,([\bar\pi]_*\mu^\times)\boxtimes([\pi]_*\mu).
$$
The common first factor is nonzero: $\int x^4\,d\mu=\Omega^4e_db_d$ is a unit at these primes and the nonunit part of that moment is divisible by $p^4$. Evaluating on any compact open in the first variable with nonzero value permits cancellation in $\operatorname{Frac}(W)$. This proves the first formula of (1). Iteration and $\pi/\bar\pi=p/\bar\pi^2$ prove the second. Independently, since $g_y\in\mathrm{GL}_2(\mathbb Z_p)$ preserves $(p^j\mathbb Z_p)^2$, the second identity of (5) yields
$$
 e_d\,\mu(p^j\mathbb Z_p)^2
     =\left(\sum_y v_d(y)W_d(y)\right)\mu_U(p^j\mathbb Z_p)^2=0 .
$$
The old sum is zero by R38. Subtraction of the moments on the first ball in (1) from the full moments proves (2).

## Division on the unit group and extension through zero

Write $\mathscr D_b=[b]_*-1$. On measures on $\mathbb Z_p^\times$ this is multiplication by the corresponding group-algebra element. Since $b$ generates $\mathbb Z_p^\times$, its tame part generates $\mu_{p-1}$ and $\ell(b)\in\mathbb Z_p^\times$. The tame decomposition of $W[[\mathbb Z_p^\times]]$ is integral as $p-1$ is a unit. On every nontrivial tame character $\mathscr D_b$ is a unit, since its augmentation reduces to a nonzero difference of roots of unity. In the trivial tame component it is $(1+T)^{\ell(b)}-1$, a unit times $T$, and the principal projection of $\mu^\times$ is precisely $M_d$. Hence $M_d\in T^rW[[T]]$ is equivalent to the existence of a bounded integral measure $\eta$ on $\mathbb Z_p^\times$ satisfying $\mathscr D_b^r\eta=\mu^\times$.

For a solution $\eta$, put $\eta_j=(\varepsilon_d/\bar\pi)^j[p^j\bar\pi^{-2j}]_*\eta$ on the annulus $p^j\mathbb Z_p^\times$. The measures have a uniform bound because the scalar is a unit; their individual total masses may be nonzero. Define a bounded measure on the whole group, with total mass zero, by its action on continuous functions:
$$
                  \widetilde\eta(f)=\sum_{j\ge0}\eta_j(f-f(0)).
$$
Uniform continuity implies $\sup_{p^j\mathbb Z_p}|f-f(0)|_p\to0$, so the sum converges in $W$ and has norm at most the common bound times $\|f\|_\infty$. Its restrictions are precisely the $\eta_j$. Equivalently the centered ball of index $j$ has mass $-\sum_{i<j}\eta_i(p^i\mathbb Z_p^\times)$, a finite uniformly bounded sum. The difference $\mathscr D_b^r\widetilde\eta-\mu$ vanishes on every annulus by (1) and has total mass zero. A measure with these two properties vanishes on all compact opens, including all centered balls. Therefore $\mathscr D_b^r\widetilde\eta=\mu$ on $\mathbb Z_p$.

Its positive moments are $\Omega^m P^{(m)}(0)/(b^m-1)^r$, since scaling by $b$ multiplies moment $m$ by $b^m$. The total mass is zero. Via the integral isomorphism $\iota$ and the Amice transform, it follows that $Y_{b,r,d}(z_E(t))\in W[[t]]$: the two candidate series have the same normalized invariant derivatives of all orders and characteristic zero makes these determine the series uniquely. All coefficients belong to $\mathbb Q_p$ by (3) and the rational formal logarithm, so they belong to $\mathbb Z_p$. Conversely an integral series on the left of (4) gives an integral measure whose $\mathscr D_b^r$ equals $\mu$ by (3); restriction to units proves the right side.

Finally $P$ has exact order four at zero and satisfies $|P(z)|\le C_d|z|^4e^{c_d|z|^2}$, from the Gaussian theta formula or the finite sum of the fixed derivatives in $J_d$. The complex series in (3) converges locally uniformly, and the binomial generating series gives
$$
 |Y_{b,r,d}(z)|\le C_d |z|^4(b^4-1)^{-r}\exp(c_d |z|^2/b^{2r}).
$$
Thus the primitive has an entire complex realization with explicit growth and a native ordinary elliptic integral realization at each eligible prime. Establishing a horizontal nonzero derivative or a global determinant with a positive net valuation still requires further input.