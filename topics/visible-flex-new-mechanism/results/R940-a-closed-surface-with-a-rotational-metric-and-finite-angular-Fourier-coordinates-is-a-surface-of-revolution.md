# Finite angular Fourier coordinates on a closed surface with a rotational metric

An effective isometric circle action on a connected closed embedded surface in three-space has sphere or torus topology. Suppose its Cartesian embedding $X$ is $C^2$ and, in every band of regular material orbits, has locally uniformly finite Fourier bandwidth in a circle parameter of period $2\pi$. Then the intrinsic circle acts by actual ambient rotations. In particular this static input has zero material displacement after rigid alignment along its circle action. The proof works on every regular band with a locally uniform bound. If the union of these bands is dense, the conclusion still holds on the entire surface. A nonrotational closed realization therefore has an open latitude interval on which no subinterval possesses a uniformly finite Cartesian angular bandwidth. Merely refining the angular sampling of a fixed finite Fourier representation cannot produce a nonrotational exact limit within that representation.

This statement concerns the **material** circle of the full metric. Finite spatial Fourier series in an arbitrary material coordinate, a construction that increases its number of harmonics, and a map expressed as a nonlinear function of finitely many controls all require separate analysis. A single Enneper disk has no closed-surface Hopf uniqueness and supplies no counterexample.

## A local Laurent calculation

Choose an isothermal orbit coordinate $z=t+iu$ on a regular band so the metric is $\lambda(t)(dt^2+du^2)$. One obtains this coordinate by removing a radial shear from an orbit chart and reparametrizing the transverse variable. Replacing $u$ by $u+\beta(t)$ preserves its angular bandwidth. Put $\zeta=e^{iu}$ and $\Phi=X_z$. Then
$$
\Phi\cdot\Phi=0,\qquad \Phi\cdot\overline{\Phi}=\lambda/2.
$$
Each component is a Laurent polynomial in $\zeta$. At each fixed $t$ write $f^*(\zeta)=\overline{f(1/\overline\zeta)}$. The identity $\sum_j\Phi_j\Phi_j^*=\lambda/2$ holds in the Laurent ring by equality on the unit circle. It implies that the three components have no common nonunit factor. Equivalently, in any null factorization $\Phi=h(p^2-q^2,i(p^2+q^2),2pq)$ with primitive polynomial spinors,
$$
2hh^*(pp^*+qq^*)^2=\lambda/2.
$$
Every factor on the left is a Laurent unit. In particular $h$ is a single monomial.

Here is a local smooth lift, including its dependence on $t$. At a chosen latitude the unit normals trace a $C^1$ closed curve on the sphere, so an oriented ambient frame can be chosen so $A=(\Phi_1-i\Phi_2)/2$ is nonzero on that whole latitude. This remains true on a small band. Set $B=-(\Phi_1+i\Phi_2)/2$ and $C=\Phi_3/2$. Since $AB=C^2$ and a common irreducible factor of $A,B$ would divide $C$, unique factorization gives $A=c\zeta^j P^2$ for a polynomial $P$ over the Laurent ring and $c\ne0$. A square root $p$ of $A$ can be chosen $C^1$ on the doubled angular band with fixed periodic or antiperiodic character. At each latitude it equals one of the half-integral Laurent square roots just obtained. Put $q=C/p$. Then $q^2=B$ and $q$ has the same character and finite half-integral Fourier support. This also covers $C=0$ and $q=0$. The least and greatest exponents of the square of a nonzero Laurent polynomial are twice those of the polynomial, so a single bandwidth bound for $\Phi$ supplies one for both spinors throughout the small band. We have
$$
\Phi=(p^2-q^2,i(p^2+q^2),2pq),\qquad
n=|p|^2+|q|^2=\sqrt{\lambda}/2.
$$

Write $P_1=p_{\bar z},Q_1=q_{\bar z}$. Reality of $X_{z\bar z}$ gives $pP_1=-\overline{qQ_1}$ and $pQ_1+qP_1\in\mathbb R$. As $p\ne0$, these two equations give a real $U$ with
$$
P_1=U\overline q,\qquad Q_1=-U\overline p,\qquad
U=(qP_1-pQ_1)/n.
$$
In particular $U$ has finite integral angular bandwidth. Direct substitution gives $X_{z\bar z}=2UnN$ for the chosen normal, hence $H=U/n$. These are the Euclidean spinor equations in this normalization. [Taimanov, original sphere representation](https://arxiv.org/abs/math/9801022) · [Taimanov, closed higher-genus representation](https://arxiv.org/abs/dg-ga/9710020).

There are finitely many spinor coefficient functions on this band. Delete the **boundaries** of their closed zero sets. The remaining open dense set is a union of intervals on which the joint lowest and highest exponents $l,h$ of $p,q$ are locally constant. Differentiating the spinors on one of these intervals keeps the support in $[l,h]$. At a latitude with $U\ne0$, its real Fourier support has extreme exponents $-k,k$. The joint products $U\overline q,-U\overline p$ have extreme exponents $-h-k,-l+k$. At either extreme at least one component realizes the product of the corresponding nonzero extreme coefficients. Therefore
$$
l\le -h-k,\qquad -l+k\le h .
$$
They imply $k=0$. The zero potential is radial too. Density and continuity now give $H(t,u)=H(t)$ on the whole band. This argument allows a spinor coefficient to vanish at a single latitude while its transverse derivative there is nonzero.

## Closing removes the remaining quadratic differential

For completeness, the isometric action has infinitesimal rotation of index $+1$ at every fixed point. An isometry fixing a point and its entire tangent frame is the identity. Thus fixed points are isolated and Poincaré–Hopf on the connected orientable compact surface gives a sphere with two fixed points or a fixed-point-free torus. Equivalently one can use the global classification of compact sliding metrics. [Sabitov, 1995](https://www.mathnet.ru/eng/fpm57) · [Sabitov, 2000, §6 and Problems 3–4](https://doi.org/10.1070/SM2000v191n10ABEH000517).

Let $Q$ denote the Hopf quadratic differential. For each material rotation $\phi_\alpha$ the immersions $X$ and $X\circ\phi_\alpha$ have identical metric and identical oriented $H$. The Codazzi equation in conformal coordinates gives $\partial_{\bar z}Q=(\lambda/2)\partial_zH$ for the coefficients. Thus $\phi_\alpha^*Q-Q$ is a globally holomorphic quadratic differential. For $C^2$ immersions the equality holds weakly, by differentiating the $C^1$ tangent frame distributionally and commuting mixed derivatives. The difference is continuous and weakly holomorphic, hence holomorphic, including at any fixed poles in their regular charts. On a sphere it vanishes. On a torus the circle's pullback representation on the one-dimensional space of holomorphic quadratic differentials is trivial: the automorphisms connected to the identity lift to translations of its complex universal cover. Therefore $\alpha\mapsto\phi_\alpha^*Q-Q$ is a continuous homomorphism from the compact circle to the additive complex line. It too vanishes. This uses global closedness; an annulus can carry a noninvariant holomorphic contribution.

The complete metric, its oriented mean curvature, and $Q$ determine the second fundamental form. The moving-frame uniqueness of two immersions with identical first and second forms gives a single proper Euclidean rigid motion for each $\alpha$. It follows by fixing a base point and its oriented orthonormal frame, then integrating the frame equation along paths. Uniqueness makes the motions a continuous circle representation. It has a common fixed point by averaging, and an effective nonconstant circle subgroup of $SO(3)$ consists of rotations about one fixed axis. Embedding ensures effectiveness on the image.

## Relation to the closed bending construction

Sabitov's sliding results classify a metric or an already rotational embedded shape under their stated hypotheses. Hu's Theorem B furnishes a nonradial isometric disk with genuinely flat polar and exterior collars. A rotational complementary cap gives a closed example of an intrinsic circle with a nonrotational image. An asymmetric complementary marker instead yields the article's deformation with noncongruent images. The previous two-port audit computed that its two planar material collars have the same rigid motion. The source theorem does not furnish the diameter-normalized marked amplitude and normal radius required here. The result above locates an exact representation constraint for attempts at that larger amplitude. [Hu, §§1–2 and Theorem B](https://hexagonmath.org/pdf/2611.00534v1) · [The original two planar ports](R940-the-two-fixed-planar-ports-of-the-phase-construction-carry-the-same-material-rigid-motion.md).
