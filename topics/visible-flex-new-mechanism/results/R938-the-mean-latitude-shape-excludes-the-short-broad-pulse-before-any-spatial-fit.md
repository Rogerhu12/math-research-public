# The mean latitude shape excludes the short broad pulse before any spatial fit

The [broad polar material](R938-a-broad-fixed-polar-receiver-pays-all-projected-moments-of-the-moving-closed-hairpin.md) pays all three vector moments for registered normals. Its first contracting pulse is nevertheless too steep for **any** thick isometric immersion of that cap with the specified true waist. No choice of its Gaussian normal, torsion correction or angular phase can repair the fixed metric. The prepared three-phase scientific workflow has not been run.

Let $d\rho^2+p(\rho)^2du^2$ be any regular material annulus, with $u$ of period $2\pi$ and $\rho$ unit meridian arclength. Set $e=p^{-1}\partial_u$, $T=\partial_\rho$ and denote the continuous second-form entries by $\ell,m,n$ in $(e,T)$. Either orientation is allowed. In this convention Codazzi gives
$
 (p\ell)_\rho=m_u+p' n,\qquad
 J(\rho)=p(\rho)\langle\ell(\rho,\cdot)\rangle,\qquad
 J(\rho)-J(a)=\int_a^\rho p'(\xi)\langle n(\xi,\cdot)\rangle\,d\xi.        \tag{1}
$
Indeed $\nabla_Te=0,\ \nabla_e e=-(p'/p)T,\ \nabla_eT=(p'/p)e$. Insert these in $(\nabla_T\mathrm{II})(e,e)=(\nabla_e\mathrm{II})(T,e)$ and integrate the angular derivative over one actual period. For a $C^2$ immersion of a smooth metric, Codazzi holds in distributions, which suffices here. One elementary justification is to smooth the local immersion in $C^2$ on a compact chart. Its first-order connections and its second form converge uniformly, the two spatial derivatives of the latter converge as distributions, and the first-form metric remains positive there. Using covariant coordinate components before taking the limit yields weak Codazzi. The resulting weak derivative of $J$ is continuous, hence the integrated equality holds at every latitude.

Let $B$ be an upper bound for the absolute principal curvatures; reach at least $r$ implies $B=1/r$ is an admissible bound. At any latitude with $K=-p''/p>0$, Gauss says $\ell n=K+m^2>0$. Since the circle is connected the signs of $\ell$ and $n$ are constant there, and $|\ell|\ge K/B$. The genuine two-ended necessary gate is consequently
$
 |p''(\rho)|\le B|J(\rho)|\le
 B\left(|J(a)|+B\left|\int_{\min(a,\rho)}^{\max(a,\rho)}|p'(\xi)|\,d\xi\right|\right). \tag{2}
$
One may use a known physical boundary at either end, or intersect the signed intervals $J(a)\pm B\int |p'|$ from both ends. On a plane convex waist with outward horizontal normal and vertical conormal, $|J(a)|=1$ since the total planar turn is $2\pi$ and $p\,du$ is its arclength. There is no assumption that the complete surface or its fundamental forms share the rotation symmetry.

For the specified broad metric $d=2.56,\ R=d/\pi$, and its exact cylindrical piece has $p=R$. On the subsequent $.32$ entrance, $p=R+\delta S(1-S)$ has total variation exactly $\delta/2$ for nondecreasing $S$ attaining both endpoints. The first up-ramp has length $l=.08$ with $-p'=.58 S((s-.32)/l)$; whenever $S'>0$ this is a positive-$K$ latitude. The original first-phase waist has a pair of actual opposite tips at distance $>2(1.093)=2.186$. Thus the whole initial diameter $D>2.186$ yields the necessary principal bound $B=10/D<4.575$ throughout the entire motion, including this phase.

In the frozen executable input $\delta=10^{-12}$ and $S'(.10)=1/.90$. At $s=.328$,
$
 |p''|=\frac{.58}{.08\cdot .90}>8.05,\qquad
 \int |p'|\le\delta/2+.008(.58)<.00465 .
$
The right side of (2) is $<4.68$. At the same latitude any smooth isometric immersion would require $B>7.7$, since $7.7(1+.00465\cdot7.7)<8.05$. At this diameter its reach-to-diameter ratio would be below $1/(7.7\cdot2.186)<.060$. The obstruction holds independently of the particular torsion-fitting seed.

It also applies to **every** smooth nondecreasing symmetric step described in the broad proof. Some point of its rising part satisfies $S'\ge1$, giving $|p''|\ge7.25$. The whole first ramp has variation $.58l/2=.0232$ by symmetry. For $\delta<.01$ the right side of (2) is at most $4.575(1+4.575\cdot .0282)<5.17$. A narrower transition in the step cannot repair it.

## Sharper constraints for selecting a different physical clock

The signed mean law has two inexpensive strengthenings. On any interval where $K>0$,
$
 (J^2+(p')^2)'=2pp'\,[\,\langle\ell\rangle\langle n\rangle-K\,],\qquad
 \langle\ell\rangle\langle n\rangle\ge K .
$
To prove the inequality, use $\ell n=K+m^2$ and apply Jensen to $1/|\ell|$, with the common signs of $\ell,n$. In particular the displayed energy is nonincreasing in the contracting direction $p'\le0$ and nondecreasing in the expanding direction $p'\ge0$. On a contracting positive-$K$ turn with $p'(a)=0$ and $v=-p'$ increasing,
$
 |v'|\le B\sqrt{J(a)^2-v^2},\qquad
 \rho-a\ \ge\ B^{-1}\arcsin\big(v(\rho)/|J(a)|\big).
$
The reversed version holds from a known opposite endpoint. This condition constrains the duration and accumulated turn of the material even if its pointwise $|K|$ alone looks admissible.

At either curvature sign, the two eigenvalue bounds on the real shape operator give $|\ell+n|\le B+K/B$ by the nonnegative determinants of $B I\pm S$. Hence
$
 |p(\rho)J(\rho)-p(a)J(a)|
 \le\left|\int_{\min(a,\rho)}^{\max(a,\rho)}
              p\,|p'|\,(B+K/B)\,d\xi\right| .
$
This follows directly by differentiating $pJ$. These radial gates can be evaluated from either genuine physical end. They do not ensure all-angle Codazzi compatibility, attachment, a diameter upper bound or a global normal tube.

## A positive uniform metric gap on this same fixed material

Keep the specified first-phase waist cylinder on any open collar about its waist, or require the marked positions on that collar to converge uniformly to it up to one common rigid motion. There is a positive lower bound for the sum of this collar error (in fixed physical units) and the full relative Gram error among closed $C^2$ embeddings satisfying the requested lower reach bound. This concerns the one receiver and the one first-phase boundary just excluded. No quantitative location of that gap relative to $10^{-6}$ follows.

Indeed suppose both errors tend to zero. The two marked waist tips give $\liminf D_j>2.186$, so after discarding finitely many terms every surface has reach $r_j>1/4.575$ when reach is at least $D_j/10$. Apply the marked compactness argument of [R1087, §§2–3](../../visible-flex-larger-amplitude/results/R1087-at-fixed-reach-two-near-rigid-elliptic-entrances-with-different-poses-have-a-positive-metric-gap.md) to the fixed smooth metric: after aligning one pose, the uniform limit in the original material labels is a $C^{1,1}$ isometric immersion $F$. Its positions on the true open collar are the prescribed ones. For clarity the sharp curvature bound also survives without differentiating the near metrics. Choose the continuous oriented unit normals of the approximants after passing to one orientation subsequence. They have a common Lipschitz bound in material distance, since their variation along an induced path is at most $4.575$ times its length, and induced distances converge uniformly to the original distances. Take their uniform limit $N$. The ordered reach inequality gives
$
 |\langle F_j(q)-F_j(p),N_j(p)\rangle|
 \le (4.575/2)|F_j(q)-F_j(p)|^2 .
$
The limit inequality and infinitesimal material chords show $N\perp dF$; choose its sign on the collar. Moreover $|N(q)-N(p)|\le4.575\,d_g(p,q)$, hence the limiting shape norm is at most $4.575$ almost everywhere. The weak Codazzi identity still holds: local smoothing of $F$ converges in $C^1$ and strongly in $W^{2,p}_{\mathrm{loc}}$ for all finite $p$, with bounded Hessians; the second forms and connections converge strongly in finite $L^p$ and their products as distributions. Thus (1) makes the angular mean $J$ Lipschitz and fixes it to $\pm1$ on the open cylinder. Integrating (1) yields (2) with $B=4.575$ up to each positive-$K$ circle where the shape is continuous.

At the entire specified latitude $s=.328$ the fixed metric is smooth and $K>0$ on an open annulus. The positive-curvature graph upgrade in R1087, §3, applies there to the limiting $C^{1,1}$ immersion and gives a continuous second form in the true material coordinates. In that proof the graph satisfies the two-dimensional Monge–Ampère equation with strictly positive locally Lipschitz right side, and Theorem 7.1 of [Lewicka–Mahadevan–Pakzad, *The Monge–Ampère constraint: Matching of isometries, density and regularity, and elastic theories of shallow shells*, AIHPC 34 (2017), 45–67](https://www.numdam.org/item/AIHPC_2017__34_1_45_0.pdf) yields the local $C^{2,\beta}$ graph for every $\beta<1$. The signs in (2) are therefore valid on this full circle and its $J$ is the preceding Lipschitz representative. The contradiction $8.05>4.68$ persists. No second derivative convergence of the original near-metric immersions, or injectivity of the limiting map, was needed.
