# Joining a radial metric to a complete planar disk

Let an actual $C^2$ immersion match the full second jet of a planar disk along its ordinary circular boundary, traversed once. Use outward coordinates on the adjoining annulus:
$$
g=ds^2+R(s)^2du^2,\qquad u\in\mathbb R/2\pi\mathbb Z,\quad R(0)>0,\quad R'(0)=1,\quad K=-R''/R .
$$
Assume $R\in C^2$. The following tests concern the true immersion. The finite representation in [the complete stadium-cap experiment](../scripts/r940_solve_one_entire_nonradial_closed_surface_with_a_common_rotational_metric_and_the_true_periodic_stadium_belt.py) is one application.

## Absolute Gauss area at a one-sign exit

If $K$ has a strict fixed sign on $0<s<a$, then
$$
\int_0^s R(t)|K(t)|\,dt=o(s^2).
$$
Indeed $N=N_0$ is constant on the disk, and $dN=0$ at the seam. Continuity gives $|N(t,u)-N_0|\le s\omega(s)$ for $t\le s$, where $\omega(s)\to0$. On the open one-sign collar the Gauss map is a local diffeomorphism. Its preimages of $N_0$ there form a discrete countable set. Choose $s_0>0$ such that its whole outer circle avoids $N_0$. Collapse the inner boundary to one point. The resulting topological disk has a continuous Gauss map of constant signed degree $d$ on a small spherical cap about $N_0$ disjoint from the image of its boundary. Any target in this cap other than $N_0$ has finitely many preimages, all regular and of the same orientation; hence their count is $|d|$. This bounds the multiplicity on every smaller collar. Its image lies in a spherical cap of chord radius $s\omega(s)$, of area $\pi s^2\omega(s)^2$. Apply the area formula and divide by $2\pi$.

In particular $K(s)=c s+o(s)$, $c\ne0$, is impossible even with unlimited angular frequencies. A one-sided $R'''(0+)$ must vanish at a one-sign exit. Finite vanishing order by itself permits examples. Take $R''=-cs^2R,\ c>0$, with the above initial data. The revolution graph with height derivative $\sqrt{1-(R')^2}=O(s^{3/2})$ joins the flat disk in $C^2$.

## Angular-frequency cost on a negative last layer

Let $h$ denote height above the plane, $I=\int h_s^2du,\ J=\int h_u^2du,\ \alpha=R'/R$. The height equation from $\nabla^2 h=(N\cdot N_0)\mathrm{II}$ is
$$
h_{ss}(h_{uu}+RR'h_s)-(h_{su}-\alpha h_u)^2=KR^2(1-h_s^2-h_u^2/R^2).
$$
Periodic integration by parts gives
$$
Q=RR'I-J'+2\alpha J,\qquad Q'=4K(\pi R^2-J)+(R'^2-3KR^2)I,\qquad Q(0)=0 .
$$
The integration by parts holds distributionally for $C^2$ heights by approximation by smooth periodic functions in $C^2$; the remaining terms are continuous. On a sufficiently short strictly negative layer take $RR'\ge c_0>0,\ \alpha\ge0,\ J<\pi R^2,\ R'^2-3KR^2\le C$. Two integrations give
$$
J(s)\ge(c_0-Cs)\int_0^s I(t)\,dt+
4\int_0^s(s-t)|K(t)|[\pi R(t)^2-J(t)]\,dt.
$$
As $h_u(0,\cdot)=0$, one also has $J(s)\le s\int_0^s\|\partial_u h_s\|_2^2dt$. With $K<0$ the height derivative cannot vanish on the whole subcollar. It follows that
$$
\frac{\int_0^s\|\partial_u h_s\|_2^2dt}{\int_0^s\|h_s\|_2^2dt}\ge(c_0-Cs)/s .
$$
This divergence of angular Rayleigh quotients holds at any order of vanishing of $K$.

## A finite angular representation propagates the circular symmetry

First suppose only the height lies in a fixed finite angular Fourier space where $|RR'|\ge c>0$. Its nonzero modes and their first radial derivatives vanish at the starting latitude. If $A(s)e^{iNu}$ is its highest positive mode, the coefficient of $e^{2iNu}$ in the height equation is
$$
 (RR'A'-N^2A)A''+(N^2+KR^2)(A')^2-2N^2\alpha AA'+N^2(\alpha^2-K)A^2=0.
$$
With $M(s)=\max_{t\le s}|A'(t)|$ and $|A(s)|\le s M(s)$, whenever $|A'(s)|=M(s)>0$ and $N^2s<c/2$ the coefficient of $A''$ has modulus $\ge cM(s)/2$. Thus $|A''(s)|\le C_N M(s)$ at these points. The absolutely continuous running maximum grows only at active points and has derivative zero almost everywhere on its zero set. Grönwall yields $M=0$. Descend through the finitely many modes to get radial height on a short collar.

If all three components of the immersion lie in a locally uniformly finite angular Fourier space, the immersion on the entire connected regular annulus with $R>0$ is a surface of revolution about the original disk axis, with its original angular action. To continue past the end of any radial interval use its true position, first and second jets.
  
* If circumferential normal curvature $k=0$, the radial tangent is horizontal, $|R'|=1$. Apply the height test with the original vertical normal. The projected metric $(1-h'^2)ds^2+R^2du^2$ is positive and planar on this short collar. Its flatness gives $R'/\sqrt{1-h'^2}$ constant, equal to $+1$ or $-1$ at the starting latitude. The unique planar development with the given frame is the family of centered circles. This also starts the proof at the literal disk.
* If $k\ne0$, let $m=\mathrm{II}(e_s,e_u)$, $n=\mathrm{II}(e_s,e_s)$, $k=\mathrm{II}(e_u,e_u)$ in the orthonormal frame $e_u=R^{-1}\partial_u$. Gauss–Codazzi reads
$$
n=(K+m^2)/k,\qquad m_s=n_u/R-2\alpha m,\qquad
k_s=m_u/R+\alpha(n-k).
$$
Both $m,k$ have uniformly finite degree because $N=\pm(X_s\times X_u)/R$ and $\mathrm{II}_{ij}=N\cdot X_{ij}$. Project the right sides into a common finite Fourier space on a collar where $k$ stays away from zero. This gives a locally Lipschitz finite ODE in the coefficients, continuous in $s$. The exact solution satisfies it. At $C^2$ regularity moving-frame compatibility gives distributional Codazzi; the continuous projected right sides make the coefficients $C^1$. Radial circle data give a radial ODE solution with $m=0$. Uniqueness, then the Gauss–Weingarten equations with the initial frame, propagate the same spatial rotation.

Continuity and these two local alternatives allow continuation even at $R'=0$ or a zero of $K$. The height-only argument was local where $RR'\ne0$. A complete noncircular stadium cannot continue from the plane in the finite-angular class. Increasing only the radial degree preserves the obstruction. A sequence with increasing angular dimension requires separate limiting and regularity analysis. A reach bound alone allows $C^{1,1}$ limits without continuity of $dN$ at the seam. None of these tests proves a universal positive lower bound on finite metric error, or rules out all higher-order one-sign exits in the unrestricted nonradial $C^2$ problem.

## The two stored stadium targets

The earlier fit archived the two frozen polynomials in run [47685210186](https://github.com/Rogerhu12/math-research-public/actions/runs/47685210186), artifact 16002253181, SHA-256 `db51c21ee96fda0d1ffb047aa52875f17b98bd75dce39d0ed3e0925fc46d7b9f`. A [separate scalar reader](../scripts/r940_read_the_one_sided_gauss_derivative_of_the_two_saved_radial_cap_targets.py) restored the seven coefficients of each polynomial and its complete-circle endpoint data. Its directed interval includes an additional independent uncertainty of $10^{-12}$ in each hard radial datum. With original normalized coordinate $t=1-s/L$, the tested quantity is $K_s(0+)=R_{ttt}(1)/(L^3 R(0))$. The six Hermite third derivatives at $t=1$ are $(-60,-24,-3,60,-36,9)$; every one of the seven correction basis functions has third derivative $-384$.

| Stored target | Length | One-sided $K_s(0+)$ |
| --- | ---: | ---: |
| 0 | 5.4 | $-0.408706845837\pm9.94\,10^{-13}$ |
| 1 | 6.4 | $+0.051711574978\pm7.86\,10^{-13}$ |

The [scalar replay](https://github.com/Rogerhu12/math-research-public/actions/runs/47686474800) completed in job 146199012914. Both targets have a simple zero. The area test excludes an exact $C^2$ solution for either frozen metric regardless of angular resolution. No new fit or surface evaluation was involved.

## Fixed angular degree also excludes a uniformly thick sequence with vanishing metric error

Here the radial resolution may grow without bound. Suppose closed embeddings on one smooth marked material surface have reach at least a fixed $r>0$, and their complete metrics converge in pointwise relative quadratic-form error to a smooth fixed metric $g$. Suppose their three Cartesian coordinates on the radial annulus have a common finite angular-degree bound. The flat disk and adjoining noncircular hard data are retained in the limit. Then the proposed sequence cannot exist. This is a qualitative exclusion of error tending to zero at fixed angular degree; it does not supply a numerical cutoff for one positive tolerance.

After a translation, equicontinuity gives a uniformly convergent subsequence $F_j\to F$. For small $g$-distances $d$, metric comparison and the [short-chord estimate for reach](https://doi.org/10.1007/s41468-019-00029-8) give
$$
2r\sin(d/(2r))\ \le |F(x)-F(y)|\le d .
$$
Indeed the lower bound holds along the sequence with the corresponding intrinsic distances, which converge uniformly to $d$ locally. If a chord along the sequence is at least $2r$, that chord already satisfies the lower estimate. Thus $F$ preserves infinitesimal lengths. For a unit-speed $g$-geodesic take three equally spaced points at $-h,0,h$. The parallelogram identity bounds their mapped second difference squared by
$$
 4h^2-4r^2\sin^2(h/r)=O(h^4).
$$
In a smooth chart the Euclidean-coordinate endpoints of the geodesic differ from the straight-coordinate endpoints by $O(h^2)$. The Lipschitz bound for $F$ preserves this error. Each component and its negative are locally semiconvex by the uniform second-difference bound, so $F$ is $C^{1,1}$ in the original material coordinates and $dF^\top dF=g$. The same reasoning applies on a compact subcollar away from the charts' edges. Consult the [flat-wall length obstruction](https://github.com/Rogerhu12/math-research-public/commit/b8af8722990d5f80b99c7468245f94b3e6306a48) for an earlier application of this compactness step.

A fixed finite angular space is closed under uniform convergence. The height-mode proof above also applies to $C^{1,1}$ exact isometries. Weak Gauss–Codazzi follows by the distributional compatibility of the Lipschitz oriented frame; products of its first derivatives are bounded. The Gauss equation, hence Darboux, holds almost everywhere. The top coefficient belongs to $W^{2,\infty}$ on compact radial intervals. At almost every active point of the running maximum with nonzero derivative, the differential inequality and the equality between the two first derivatives give the same Grönwall conclusion.

There is extra tangential regularity from finite angular degree: $k=N\cdot F_{uu}/R^2$ and $m=N\cdot F_{su}/R$ are continuous (indeed Lipschitz on compact subcollars). Angular derivatives of $F$ and $F_s$ are derivatives in a fixed finite-dimensional space. Only $N\cdot F_{ss}$ need initially be just bounded. Wherever $k\ne0$, Gauss recovers this latter entry almost everywhere from the continuous quotient $(K+m^2)/k$, and the projected weak Codazzi equations again have the unique radial coefficient solution. At $k=0$ on the attained rotational side, the position and first-derivative circle data give $|R'|=1$ and zero vertical radial derivative, independently of the one-sided value of $F_{ss}$. The local height proof and the planar development apply there; the flatness relation $(R'/\sqrt{1-h'^2})'=0$ is valid distributionally for the Lipschitz projected metric. At the original planar disk its matching first jet also suffices. Thus the finite-angular limit continues the original spatial rotation throughout, contradicting a retained noncircular waist. This last result leaves open sequences of growing angular degree.

