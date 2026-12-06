# Joining a radial metric to a complete planar disk

Let an actual \(C^2\) immersion match the full second jet of a planar disk along its ordinary circular boundary, traversed once. Use outward coordinates on the adjoining annulus:
\[
g=ds^2+R(s)^2du^2,\qquad u\in\mathbb R/2\pi\mathbb Z,\quad R(0)>0,\quad R'(0)=1,\quad K=-R''/R .
\]
Assume \(R\in C^2\). The following tests concern the true immersion. The finite representation in [the complete stadium-cap experiment](../scripts/r940_solve_one_entire_nonradial_closed_surface_with_a_common_rotational_metric_and_the_true_periodic_stadium_belt.py) is one application.

## Absolute Gauss area at a one-sign exit

If \(K\) has a strict fixed sign on \(0<s<a\), then
\[
\int_0^s R(t)|K(t)|\,dt=o(s^2).
\]
Indeed \(N=N_0\) is constant on the disk, and \(dN=0\) at the seam. Continuity gives \(|N(t,u)-N_0|\le s\omega(s)\) for \(t\le s\), where \(\omega(s)\to0\). On the open one-sign collar the Gauss map is a local diffeomorphism. Its preimages of \(N_0\) there form a discrete countable set. Choose \(s_0>0\) such that its whole outer circle avoids \(N_0\). Collapse the inner boundary to one point. The resulting topological disk has a continuous Gauss map of constant signed degree \(d\) on a small spherical cap about \(N_0\) disjoint from the image of its boundary. Any target in this cap other than \(N_0\) has finitely many preimages, all regular and of the same orientation; hence their count is \(|d|\). This bounds the multiplicity on every smaller collar. Its image lies in a spherical cap of chord radius \(s\omega(s)\), of area \(\pi s^2\omega(s)^2\). Apply the area formula and divide by \(2\pi\).

In particular \(K(s)=c s+o(s)\), \(c\ne0\), is impossible even with unlimited angular frequencies. A one-sided \(R'''(0+)\) must vanish at a one-sign exit. Finite vanishing order by itself permits examples. Take \(R''=-cs^2R,\ c>0\), with the above initial data. The revolution graph with height derivative \(\sqrt{1-(R')^2}=O(s^{3/2})\) joins the flat disk in \(C^2\).

## Angular-frequency cost on a negative last layer

Let \(h\) denote height above the plane, \(I=\int h_s^2du,\ J=\int h_u^2du,\ \alpha=R'/R\). The height equation from \(\nabla^2 h=(N\cdot N_0)\mathrm{II}\) is
\[
h_{ss}(h_{uu}+RR'h_s)-(h_{su}-\alpha h_u)^2=KR^2(1-h_s^2-h_u^2/R^2).
\]
Periodic integration by parts gives
\[
Q=RR'I-J'+2\alpha J,\qquad Q'=4K(\pi R^2-J)+(R'^2-3KR^2)I,\qquad Q(0)=0 .
\]
The integration by parts holds distributionally for \(C^2\) heights by approximation by smooth periodic functions in \(C^2\); the remaining terms are continuous. On a sufficiently short strictly negative layer take \(RR'\ge c_0>0,\ \alpha\ge0,\ J<\pi R^2,\ R'^2-3KR^2\le C\). Two integrations give
\[
J(s)\ge(c_0-Cs)\int_0^s I(t)\,dt+
4\int_0^s(s-t)|K(t)|[\pi R(t)^2-J(t)]\,dt.
\]
As \(h_u(0,\cdot)=0\), one also has \(J(s)\le s\int_0^s\|\partial_u h_s\|_2^2dt\). With \(K<0\) the height derivative cannot vanish on the whole subcollar. It follows that
\[
\frac{\int_0^s\|\partial_u h_s\|_2^2dt}{\int_0^s\|h_s\|_2^2dt}\ge(c_0-Cs)/s .
\]
This divergence of angular Rayleigh quotients holds at any order of vanishing of \(K\).

## A finite angular representation propagates the circular symmetry

First suppose only the height lies in a fixed finite angular Fourier space where \(|RR'|\ge c>0\). Its nonzero modes and their first radial derivatives vanish at the starting latitude. If \(A(s)e^{iNu}\) is its highest positive mode, the coefficient of \(e^{2iNu}\) in the height equation is
\[
 (RR'A'-N^2A)A''+(N^2+KR^2)(A')^2-2N^2\alpha AA'+N^2(\alpha^2-K)A^2=0.
\]
With \(M(s)=\max_{t\le s}|A'(t)|\) and \(|A(s)|\le s M(s)\), whenever \(|A'(s)|=M(s)>0\) and \(N^2s<c/2\) the coefficient of \(A''\) has modulus \(\ge cM(s)/2\). Thus \(|A''(s)|\le C_N M(s)\) at these points. The absolutely continuous running maximum grows only at active points and has derivative zero almost everywhere on its zero set. Grönwall yields \(M=0\). Descend through the finitely many modes to get radial height on a short collar.

If all three components of the immersion lie in a locally uniformly finite angular Fourier space, the immersion on the entire connected regular annulus with \(R>0\) is a surface of revolution about the original disk axis, with its original angular action. To continue past the end of any radial interval use its true position, first and second jets.
  
* If circumferential normal curvature \(k=0\), the radial tangent is horizontal, \(|R'|=1\). Apply the height test with the original vertical normal. The projected metric \((1-h'^2)ds^2+R^2du^2\) is positive and planar on this short collar. Its flatness gives \(R'/\sqrt{1-h'^2}\) constant, equal to \(+1\) or \(-1\) at the starting latitude. The unique planar development with the given frame is the family of centered circles. This also starts the proof at the literal disk.
* If \(k\ne0\), let \(m=\mathrm{II}(e_s,e_u)\), \(n=\mathrm{II}(e_s,e_s)\), \(k=\mathrm{II}(e_u,e_u)\) in the orthonormal frame \(e_u=R^{-1}\partial_u\). Gauss–Codazzi reads
\[
n=(K+m^2)/k,\qquad m_s=n_u/R-2\alpha m,\qquad
k_s=m_u/R+\alpha(n-k).
\]
Both \(m,k\) have uniformly finite degree because \(N=\pm(X_s\times X_u)/R\) and \(\mathrm{II}_{ij}=N\cdot X_{ij}\). Project the right sides into a common finite Fourier space on a collar where \(k\) stays away from zero. This gives a locally Lipschitz finite ODE in the coefficients, continuous in \(s\). The exact solution satisfies it. At \(C^2\) regularity moving-frame compatibility gives distributional Codazzi; the continuous projected right sides make the coefficients \(C^1\). Radial circle data give a radial ODE solution with \(m=0\). Uniqueness, then the Gauss–Weingarten equations with the initial frame, propagate the same spatial rotation.

Continuity and these two local alternatives allow continuation even at \(R'=0\) or a zero of \(K\). The height-only argument was local where \(RR'\ne0\). A complete noncircular stadium cannot continue from the plane in the finite-angular class. Increasing only the radial degree preserves the obstruction. A sequence with increasing angular dimension requires separate limiting and regularity analysis. A reach bound alone allows \(C^{1,1}\) limits without continuity of \(dN\) at the seam. None of these tests proves a universal positive lower bound on finite metric error, or rules out all higher-order one-sign exits in the unrestricted nonradial \(C^2\) problem.

## The two stored stadium targets

The earlier fit archived the two frozen polynomials in run [47685210186](https://github.com/Rogerhu12/math-research-public/actions/runs/47685210186), artifact 16002253181, SHA-256 `db51c21ee96fda0d1ffb047aa52875f17b98bd75dce39d0ed3e0925fc46d7b9f`. A [separate scalar reader](../scripts/r940_read_the_one_sided_gauss_derivative_of_the_two_saved_radial_cap_targets.py) restored the seven coefficients of each polynomial and its complete-circle endpoint data. Its directed interval includes an additional independent uncertainty of \(10^{-12}\) in each hard radial datum. With original normalized coordinate \(t=1-s/L\), the tested quantity is \(K_s(0+)=R_{ttt}(1)/(L^3 R(0))\). The six Hermite third derivatives at \(t=1\) are \((-60,-24,-3,60,-36,9)\); every one of the seven correction basis functions has third derivative \(-384\).

| Stored target | Length | One-sided \(K_s(0+)\) |
| --- | ---: | ---: |
| 0 | 5.4 | \(-0.408706845837\pm9.94\,10^{-13}\) |
| 1 | 6.4 | \(+0.051711574978\pm7.86\,10^{-13}\) |

The [scalar replay](https://github.com/Rogerhu12/math-research-public/actions/runs/47686474800) completed in job 146199012914. Both targets have a simple zero. The area test excludes an exact \(C^2\) solution for either frozen metric regardless of angular resolution. No new fit or surface evaluation was involved.
