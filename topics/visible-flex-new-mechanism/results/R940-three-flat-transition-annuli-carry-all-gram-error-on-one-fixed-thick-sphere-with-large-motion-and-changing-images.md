# Three flat transition annuli carry all Gram error on a thick sphere with fixed large marked motion and genuinely different images

**Proved.** There are one smooth initial embedded sphere $X_0$, its one metric $g$, and one fixed family of physical images $\Sigma_t$ with the following properties. For every sufficiently small $\delta>0$ there is a motion $X_t^\delta$ on the same initial labels with images $\Sigma_t$ and common initial map $X_0$. All phases have reach greater than $.318$ and $D_0<3.12943$. Every pair of distinct phases has different images modulo rigid motions, independently of $\delta$. At the last phase $\delta_{\rm mat}>.3141D_0$. The material area density is exactly that of $g$ everywhere, and the **whole metric is exactly $g$ off three fixed material annuli of total area $O(\delta)$**.

Write $G_t^\delta=(X_t^\delta)^*I$. Uniformly in time, the logarithms of both eigenvalues of $g^{-1}G_t^\delta$ tend to zero in every finite $L^q$, and $\int|G_t^\delta-g|_g^p\,dA_g\to0$ for every $0<p<1/2$. All curvatures and physical volume observables are computed on the same physical family at every refinement. This does not give a uniformly small Gram error. The original full flat collar targets in fact have a sharp nonzero integrated cost at the exponent $1/2$.

## The sphere and the moving physical patch

Use the actual initial long oval $P$ and the equal-height double shoulder of [the two complete returned disks](R940-two-complete-thick-disks-on-the-actual-large-oval-motion-have-one-material-area-form-and-an-exact-wide-cylindrical-waist.md). The equatorial cylinder has stationary noncircular image, height $.900$, circumference $\ell=2\pi R$ and arclength chart $(\theta,z)$ with $g=R^2d\theta^2+dz^2$. Its long and short axial half-chords differ by more than $.983$. Both supporting planar faces contain a fixed centered disk of positive radius, and the original reach is at least $.319$.

Inside the upper face choose concentric circles of radii $0<r_1<r_2$ in this open disk. At an off-center point inside the smaller circle indent the face by one smooth small bump with round support, a unique deepest point, and no planar open subset inside its support. Its positional support stays strictly within the smaller circle while the bump turns about the vertical center axis. All other physical points of the sphere keep their initial image. The bump may be taken arbitrarily small in $C^2$. Convexity of the original solid and the choice of a genuine interior face patch put the indented top inside the original solid; thus its initial diameter is bounded by the original diameter. The perturbed family retains reach greater than $.318$, by the strict separated-foot and focal margins below $.319$. One way to see the uniform near-foot margin is to express all nearby pairs in finitely many small tangent-plane graphs, use the common bound on the second fundamental forms with strict slack, and use uniform first-derivative continuity to absorb the graph-slope factor. The compact complement of these neighborhoods retains the original strict normal-ball margin.

The two maximal flat open regions identify the horizontal face planes. The upper region is punctured by the bump, and the lower region is a full disk. Any congruence therefore preserves their ordered pair and induces a planar symmetry of the stationary equatorial oval. A centered nonround oval has a finite orthogonal symmetry group. Choose a small closed interval of ray angles through the bump, disjoint from its nontrivial images under this finite group. Place the bump initially at the first such ray and rotate it linearly to the last. Two different phases cannot then be congruent, by their deepest points in the punctures. In particular the positive unmarked separation at the last time is independent of every choice of $\delta$.

## Registering the three annuli

In the cylinder choose two heights $z=\pm z_*$, for example $z_*=.30$. Let $\chi_\delta$ be even, equal to one in the central part, equal to zero outside the two transition levels, and change monotonically on two intervals of length $\delta$ centered at the specified heights. Use a fixed smooth scaled cutoff flat at the ends. In the entire cylinder set
$$
  X_t^\delta(\theta,z)=\big(P(\theta+\tfrac{\pi t}{2}\chi_\delta(z)),z\big).
$$
Near both shoulders this is the initial material embedding. The central open cylinder is exactly isometric for every phase and its two opposite long-axis marks end on the short axis. Their change of half-chord gives the stated lower bound on marked displacement even after optimizing over all rigid motions.

In the upper circular patch write the planar labels as $(s,\gamma)$. Choose one radius $r_*\in(r_1,r_2)$. On the entire closed disk inside $r_*-\delta/2$, including the indented part, apply the actual rigid rotation of angle $\omega t$ about its vertical center axis. Outside $r_*+\delta/2$ keep the original upper face pointwise. In between the face is flat and the material map in polar coordinates is $(s,\gamma+\omega t\,\eta_\delta(s))$ with a smooth scaled cutoff from one to zero. This is the third transition annulus. The rigid disk, twisted planar part, remaining sphere, and two cylindrical transitions match smoothly on the common charts. Each $X_t^\delta$ is an embedding. Its image at every time is independent of $\delta$.

The three nontrivial differential matrices, in oriented orthonormal coframes, all have the form
$$
     \begin{pmatrix}1& c\\0&1\end{pmatrix},
 \qquad
 c=R\,\tfrac{\pi t}{2}\chi_\delta'(z)
       \quad\hbox{or}\quad c=s\omega t\,\eta_\delta'(s)
$$
up to a row and column interchange. In particular the full material area form is preserved. Their metric eigenvalues are $\exp(\pm2\operatorname{arsinh}(|c|/2))$. The support has $g$-area at most $C\delta$ and $|c|\le C/\delta$, hence the asserted uniform bounds of orders $\delta(1+|\log\delta|)^q$ and $\delta^{1-2p}$ on the respective integrals. Inside each hard piece all three entries of $G_t^\delta$ agree with $g$.

## Why the thin annuli still matter

Take one of the cylindrical transition intervals at the last phase. Its labelled straight crossing at any fixed $\theta$ has initial $g$-length $\delta$. Its prescribed endpoints have horizontal separation $d(\theta)=|P(\theta+\pi/2)-P(\theta)|$. This continuous function has positive minimum since $P$ is embedded. Even if the interior of this transition were replaced by another arbitrary surface on the same flat material target with the same physical end data, its path-length bound gives
$$
 \int_{\text{interval}}\sqrt{|G_1-g|_g}\,dz\ \ge\ d(\theta)-\delta,
$$
using $|dX_1(\partial_z)|\le1+\sqrt{|G_1-g|_g}$. Integration over the full initial circle gives a positive lower bound at exponent $1/2$ independent of $\delta$. Thus the thin material annuli give an exact concentration and a sharp endpoint obstruction. For a thick, uniformly accurate transition between these frames a new reference collar must already supply enough intrinsic length in its initial pose.

The construction isolates the missing pointwise spectrum in three concrete connectors even though the outer panels, both polar disks away from one flat ring, the large central material band, the physical images, and the initial metric are all fixed under refinement.