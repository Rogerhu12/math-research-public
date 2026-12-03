# A free meridian determined by the entire angular mean of Gauss, with a positive cap selected at its actual outlet

The prescribed lower shoulder supplies an oriented physical rim with its actual position, tangent frame and shape. The unknown bridge metric is $dt^2+p(t)^2du^2$ on $[0,d]\times(\mathbb R/2\pi\mathbb Z)$. Write $(\ell,m,n)$ for the angular, mixed and increasing-meridian orthonormal shape entries with the same normal convention on both sides. Denote the normalized angular mean by brackets. The initial quantities $p_0>0$, $v_0=p'_0$, $\ell_0,m_0,n_0$ are fixed. Assume smooth data for the geometric statements below.

One may choose **one whole field** $n(t,u)$, with $n(0,u)=n_0(u)$, and compute the meridian instead of choosing an independent trial $p$. This pays the two Codazzi equations and the angular mean of Gauss at **every** radius. If the computed outlet has $p_d>0$, $-1<v_d<0$, it already supplies the radius and aperture of a round *material* disk matching the complete zeroth and first metric jets. The remaining Gauss equation is mean-free. This is a parametrization of a complete boundary-value problem. Existence of an $n$ that satisfies it and achieves the geometric budgets remains open.

## 1. Volterra equations with no angular derivatives of unknown states

With $v=p'$, set $M=p^2m$, $Q=M_u$, $L=p\ell$. From the initial values of these quantities integrate
$$
\begin{aligned}
p'&=v, & v'&=-\langle L n\rangle+p^{-3}\langle M^2\rangle,\\
M'&=p n_u, & Q'&=p n_{uu}, & L'&=Q/p^2+v n .
\end{aligned}
$$
Here primes are true meridian derivatives. For prescribed $n\in C([0,d];C^2(S^1))$, $M_0\in C^1$, $L_0\in C^0$, these are an ordinary differential equation on $\mathbb R^2\times C(S^1)^3$. Its field is continuous in time and locally Lipschitz in its five states on $p>0$ by bounded multiplication, bounded angular integration and the elementary scalar inverse-power estimates. Picard iteration gives a unique solution until it leaves every bounded state region with $p$ bounded away from zero. More explicitly, finite bounded norms and a positive lower bound for $p$ allow continuation through any finite endpoint: the right hand side is then bounded, the states are Lipschitz in time and have a Banach-space endpoint value. Differentiating the explicit integral of $M'$ in $u$ gives $M_u=Q$ identically. Continuous dependence in the state norm follows by the integral Gronwall inequality on each such region, using the full $C^2_u$ norm of the input $n$. A uniform value error on $n$ alone does not pay this derivative-dependent estimate.

In the indicated orthonormal frame the two physical Codazzi equations are $(p^2m)'=p n_u$ and $(p\ell)'=m_u+v n$. Consequently the computed fields satisfy both identically. Their meridian Gauss curvature is $K_g=-p''/p$. The fourth-order spectral products often used in a fit are unnecessary in the following identity:
$$
 K_g=\left\langle\ell n-m^2\right\rangle,\qquad
 G(t,u)=(I-\langle\,\cdot\,\rangle)(\ell n-m^2).
$$
Thus the single mean-free field $G$ is precisely the *whole remaining* Gauss defect. Conversely any smooth compatible bridge with the given lower Cauchy data provides the same solution by uniqueness. Periodicity, the half-turn, and the reflection parity ($L,n$ even and $M$ odd) are preserved when imposed on all the data. On an initial open interval one may prescribe $n$ to be the true shoulder continuation: its entire true solution, meridian included, is then reproduced by uniqueness. A finite surrogate for that field reproduces only the finite surrogate when it independently obeys these equations.

In particular $\int 2\pi p v\,\langle\ell n-m^2+p''/p\rangle\,dt=0$ identically, also before solving the oscillatory equation. This removes the signed mean-defect contribution $.19336628\ldots$ that remained in the [fourth physical J12 return](../notes/R938-J12-all-radial-spans-remove-the-hidden-spike-and-leave-a-global-bridge-defect.md). The signed shear still has to supply the actual endpoint area difference at a solution. There is no inference that the fourth return is itself close to this new chart.

## 2. The outlet chooses the cap scale and polar latitude

Set $P=p(d)>0$, $V=p'(d)\in(-1,0)$ and choose
$$
  R=\frac{P}{\sqrt{1-V^2}},\qquad
  \alpha=\arccos(-V)\in(0,\pi/2).
$$
The inward continuation $s\in[0,R\alpha]$ of the meridian has $p_{\rm cap}(s)=R\sin(\alpha-s/R)$. In particular $p_{\rm cap}(0)=P$, $p_{\rm cap}'(0)=V$ and $p_{\rm cap}''(0)=-P/R^2$. At its pole the derivative is $-1$ and the whole smooth polar metric is the round disk of sphere radius $R$. These are the unique acute-aperture positive round cap parameters with the computed boundary first jet. Freezing both $P$ and $V$ at the old $1/\sqrt2,-1/\sqrt2$ unnecessarily restricts this boundary-value formulation.

Solve the unit-sphere positive Dirichlet problem on the gnomonic disk of actual radius $q=\tan\alpha$. In the notation of the [full convex-disk theorem](R938-a-global-convex-disk-and-the-annular-area-needed-to-close-the-true-static-waist.md) it is $\det D^2H=(1+|y|^2)^{-2}$. The smooth strictly convex branch gives a unit angular/meridian shape matrix $B$ with $\det B=1$. Dilation of its *developed isometric position* by $R$ changes the material metric to $R^2g_{S^2}$ and its principal curvatures to $1/R$ times their old values. Thus the required bridge-side boundary matrix is $B/R$ in the angular and inward-meridian convention. A support-map graph built directly from $H$ is not that isometric position.

Require equality of all three real entries of the computed bridge and $B/R$ at every boundary label. If $G=0$, this implies $-p''(d)/P=1/R^2$ and hence the second meridian metric jet agrees as well. An equivalent smaller test on the positive rim is to match $\ell,m$ and impose the single scalar $v'(d)=-(1-V^2)/P$. Indeed $\ell>0$ and the common Gauss determinant then forces $n$ on the bridge to equal the disk value. In the half-turn class and in the open neighborhood of a known positive solution, one can instead solve the unit [Robin problem for the prescribed shear](R938-the-full-shear-determines-the-positive-round-disk-and-its-largest-curvature-is-on-the-rim.md) $R m$; then the remaining full-circle condition is $R\ell=\mathcal L_\alpha(Rm)$ together with the same scalar. Global solvability for arbitrary prescribed Robin data is not assumed. The independent Dirichlet problem stays available.

## 3. Reconstruction and what the formulation would complete

With exact smooth Gauss and Codazzi the Euclidean frame connection, including its translational component, is flat. Its holonomy on the initial material circle is trivial because that circle has its correctly closed physical rim and frame. The cylinder's fundamental group is generated by this circle, so the framed position is single-valued throughout the bridge. The simply connected smooth round disk has a regular isometric development through its pole. Matching position and frame at one rim point matches them along the entire rim by the angular Gauss–Weingarten equations (the common $p,V$ and angular and mixed shape entries fix the same equations). Together with the three shape entries this gives a $C^2$ immersion through the seam. The same argument applies at the prescribed lower rim. For approximate fields keep the independent position, frame, Gram, and pole checks; a small sampled residual does not imply flatness or trivial holonomy.

For the upper/lower mirror construction the completed positive half-cap still needs a globally embedded reflection double, its own diameter and its full reach. For instance the already registered strictly positive spherical-support and principal-curvature test on the **whole** double is sufficient. The material waist chord uses that same diameter. To convert a static angular circle action to a moving noncongruent image one still needs the transported disk or a separate genuine shape-changing branch. The long circular platform waist supplies that disk if its physical continuation is actually completed; a freely deformed positive disk on J12 need not do so. [One fixed material disk](one-transported-material-disk-suffices-to-turn-macroscopic-isometric-motion-into-shape-change.md)

This alternative removes a full radius-dependent residual and two arbitrary terminal assignments. It neither integrates the older 129-mode inlet into a true 384-mode solution nor proves that the remaining complete angular boundary condition is attainable.


The [local spherical Robin construction across the equator](positive-round-material-caps-with-small-shear-extend-across-the-equator-and-fit-expanding-outlets.md) extends the positive-cap choice to $-1<V<1$ when the rescaled shear lies in its actual small-data neighborhood. It preserves the complete boundary and scalar conditions above; it does not assume a global arbitrary-data Robin solution.
