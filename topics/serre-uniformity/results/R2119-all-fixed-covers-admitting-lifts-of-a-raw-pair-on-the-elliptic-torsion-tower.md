# All fixed covers admitting lifts on the elliptic torsion tower

Keep the balanced profiles of [the two Poisson limits](R2119-no-shifted-pair-power-on-any-elliptic-torsion-level-by-two-poisson-limits.md) and the modular functions $t=R_i/R_j$, $X^{16}=t$ on the marked complex source. The root is the compatible theta quotient of [the sixteenth-root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md), up to a constant sixteenth root of unity.

**Theorem (proved).** Fix a finite connected cover $\pi:C\to\mathbf P^1$ of smooth projective complex curves. If $t$ lifts through $\pi$ at some full elliptic torsion level for arbitrarily large $p$, then $\pi$ is isomorphic over its target to $y\mapsto y^d$ for some $d\mid16$. All these maps admit lifts. For $X$ itself the only possible fixed cover has degree one. In particular every fixed connected Galois cover of the $X$-line keeps its full geometric group after pulling back to the original elliptic torsion tower for all sufficiently large $p$. There is no restriction on the branch locus.

Moreover for all sufficiently large $p$ the meromorphic function $X$ has a simple preimage in the interior of the marked source for **every** target in $\mathbf P^1(\mathbf C)$, including zero and infinity. The argument allows moving targets in this last statement. The cover in the first statement must be fixed.

## 1. Three rescalings of a single marked function

Pass to a subsequence of a proposed counterexample and make the choices of §§1–2 of the two Poisson limits. In particular one may take the ordered pair $(2,1)$, and the lower-left entry of the rotation is specified by the positive integer $m$ there. Write $\zeta=\exp(-4\pi i z_0)$, a primitive root of odd order $f\ge3$. For fixed $b>0$ and for $N$ tending to infinity through multiples of $f$ take $m$ nearest to $\Lambda N b^2$. Put
$$
       b_N=\sqrt{m/(\Lambda N)},\quad
       \tau=i b_N+\xi/(2N),\quad v=N(\tau+b_N^2/\tau).
$$
Then $v\to\xi$ locally uniformly and $w=m/(\Lambda\tau)=-N\tau+v$. The function $H_0$ of the cited §2 is nonzero near $ib$ by positivity there. As in §3 there, translate the summation variable $Y$ by $\pm N$ in the two limits (2), dividing by the equal factors
$$
       2\exp(-\pi i N^2\tau+2\pi i Nv\ \pm2\pi i Nz_0).
$$
Gaussian domination gives the two limits $F_b(\xi),F_b(-\xi)$ with
$$
   F_b(\xi)=\sum_{x,Y\in\mathbf Z}\exp\left(
       -\pi b(h^2+\Lambda x^2)+2\pi i z_0(Y+k_*x)+2\pi i\xi h\right),
        \qquad h=Y-\alpha x.
$$
Changing $Y$ by one gives
$$
       F_b(\xi+ib)=e^{\pi b-2\pi i(z_0+\xi)}F_b(\xi).
$$
Hence the ratio $F_b(\xi)/F_b(-\xi)$ multiplies by $\zeta$ under this shift.

Now set $\xi=ib/2+u$ and let $b\to\infty$. Then
$$
 \begin{split}
  F_b(\xi)&=1+\exp(-2\pi i(z_0+u))+O_{\mathscr K}(e^{-c b}),\\
  F_b(-\xi)&=1+\exp(2\pi i(z_0-u))+O_{\mathscr K}(e^{-c b})
 \end{split}
$$
uniformly on any compact $u$-set $\mathscr K$. Indeed $h^2\pm h=(h\pm1/2)^2-1/4$, so all terms with $x\ne0$ are exponentially small after summation since $\Lambda\ge625f$. At $x=0$ only $Y=0,\mp1$ survive. The two leading functions have no common zero. Thus at
$$
                 \xi=ib(1/2+k)+u,\qquad k=0,1,2,
$$
the limits of $X$ in these charts, before any constant root phase, are
$$
                 \zeta^k G(u),\qquad
       G(u)=\frac{1+e^{-2\pi i(z_0+u)}}{1+e^{2\pi i(z_0-u)}} .
$$
The convergence is locally uniform in the spherical metric. More precisely the iterated limits take $p$ to infinity first at fixed $b,N,m$, then $N$ to infinity at fixed $b$, then $b$ to infinity. For a disk of radius $j$ choose $b$, then $N,m$, then a sufficiently large member of the original subsequence to approximate all three ratios to spherical error below $1/j$. This is possible by the noncoincidence of the limiting numerator and denominator zeros and the compact convergence of the normalized pairs. The three charts use a single choice of $m$, hence the very same function on the same marked upper half-plane. For $X$ prescribed with an extra root phase, retain a subsequence with that phase constant and multiply all limits by it.

The function $G$ is a Möbius transform of $e^{-2\pi i u}$, omitting just $1,\zeta$ and having simple preimages for all other values. The three rotated omitted pairs have empty intersection. Any sequence of missed or totally ramified targets would have a convergent subsequence, with limit having a simple preimage in at least one of the three limit charts. Rouché in a local target coordinate there gives a simple preimage for the nearby actual targets. The charts are locally invertible changes at interior points on full level. This proves the last assertion.

## 2. Classifying the intermediate cover

A hypothetical lift of $t$ gives, on the upper half-plane, a holomorphic lift of $X$ to the normalization $C'$ of a component of $\pi(y)=X^{16}$. Indeed the map into the fibre product is nonconstant and the source is smooth. For each index in our sequence the same component works for all three charts by connectedness and the common choice of marked function. Pass to a subsequence with fixed component and denote its finite projection by $\rho:C'\to\mathbf P^1_X$. If testing a lift of $X$ directly, just use $\rho=\pi$.

The first two limiting functions lift holomorphically through $\rho$ on the whole plane. To see this, the lifts on growing disks are equicontinuous on compact sets: inverse images of sufficiently small neighborhoods of any target value lie in disjoint arbitrarily small neighborhoods of the finitely many fibre points, by compactness. The uniform convergence of the projections puts each sufficiently small connected source disk into one such neighborhood upstairs. A finite cover on compact sets and a diagonal subsequence give a limit, holomorphic by local charts.

Write $Y_k$ for the lift of $\zeta^k G$ (suppressing the common phase). Since the projection has period one, among $Y_k(u+n)$ for integers $n\ge0$ two coincide at a chosen $u$ projecting to a regular value of $\rho$. By the local inverse there and continuation the lift has a positive integer period $D$. Descending by $z=\exp(-2\pi i u/D)$ gives a map on $\mathbf C^\times$ with projection a Möbius transform of $z^D$. It extends at zero and infinity by the same disjoint-neighborhood argument for the finite fibres followed by removable singularities. The extended map from the projective line to $C'$ is surjective. Thus every branch value of $\rho$ is a branch value of the composite. Applying this for $k=0,1$ confines the branch set to the intersection of two successive omitted pairs, a singleton. Riemann–Hurwitz forces $\deg\rho=1$.

For $t$ this says that $\pi$ is an intermediate cover of $X\mapsto X^{16}$, hence has the stated form by cyclic Galois theory. The converse follows by taking powers of $X$. For $X$ it proves the asserted triviality outright. If a fixed Galois cover over the $X$-line loses group over the union of torsion levels, it already loses group at a finite level by finite degree. The proper image then yields a lift through one of finitely many maximal subgroup quotients. Applying the result to each excludes this for large $p$. These are geometric assertions. The arithmetic specialization theorem requires separate pointwise arguments.
