# An explicit whole polar-height field on a closed free-waist sphere

The initial sphere has diameter below $2.156281$, reach at least $7/20$, and a nonrigid twofold first-order isometry whose three spatial components are explicit at every material point. Its genuine waist cylinder has radius one and half-height $1/40$. This supplies a different full-domain height and horizontal field for a nonlinear response calculation. Earlier inverse-waist materials already give [two independent modes and a mixed quadratic jet](R938-two-independent-thick-waist-modes-and-their-full-mixed-quadratic-spatial-jet.md), a [nonrigid fourth-order jet](R938-a-certified-nonrigid-fourth-order-spatial-jet-on-one-thick-closed-material.md), and a [whole-cap Green equation](R938-a-whole-cap-Green-equation-for-finite-bends-of-the-strictly-thick-inverse-material-2326.md).

## Polar field and material closure

Use horizontal radius $x$, $s=x^2=1-y^4$, $0\le y\le1$, and $\mu=5/2$. In the formulas primes on $G,P,J$ refer to $s$. Define

$$
G=-\tfrac25\sin\pi s+\tfrac1{10}\sin2\pi s+\tfrac14\sin3\pi s+\tfrac1{10}\sin4\pi s,\quad
d_0=(2+3s/2)/(1-s),\quad d=d_0e^{-G},
$$

$$
P'=\frac{d_0(1-e^{-G})}{2s},\qquad
J'=P'\left(-1+\frac{12}{d d_0}\right),\qquad P(0)=J(0)=0 .
$$

The apparent endpoint singularities are removable since $G(0)=G(1)=0$. Write $m=\mu e^{G+J}/(1+3s/4)^8$ and $h(y)=1/40+2\int_0^y m(1-v^4)\,dv$, with $m$ understood as a function of $s$. The upper cap is $X=x e_r+h e_z$ and $h_x=-w$ with $w=mx/y^3$. Attach its reflection to the other end of the cylinder. The reference is an embedded sphere because the cap height is strictly increasing from waist to pole and the radius is strictly decreasing. At the pole $h$ is smooth in $x^2$. At the cylinder, $x=1-y^4/2+O(y^8)$ and $h=1/40+2m(1)y+O(y^5)$, so using height as coordinate joins the cylinder through its full second jet.

The following scalar amplitudes give the actual spatial variation:

$$
 f=x^2y^7e^P,\qquad A=\frac{2\mu x^3}{3(1+3s/4)^7}e^{P+J},\qquad
 V=A\cos(2\theta)e_r-\tfrac12 A\sin(2\theta)e_\theta+f\cos(2\theta)e_z .
$$

Indeed $p=xf_x/f=4-d$. The radial equation $(wf_x)_x=4w_x f/x$ is equivalent to
$d\log w/d\log x=-(\log d)_{\log x}+12/d-7+d$. For $G=0$ its solution is $w_0=\mu x(1-s)^{-3/4}(1+3s/4)^{-8}$, as follows by differentiation. Subtracting the two logarithmic equations gives $\log(w/w_0)=G+J$, with the chosen pole normalization. Consequently $A=w(4f-x f_x)/3$ and $A_x=wf_x$. These identities cancel respectively the cross and meridional first variations of the metric. The angular variation vanishes by the factor $-1/2$ in the azimuthal component. The pole has a smooth Cartesian field since the axial mode is $x^2$ times a smooth function of $s$ and the horizontal modes have Cartesian frequencies one and three times $x^3$ times such a function.

At the waist $f=O(y^7)$ and $A=A_R+O(y^4)$, with $0.07<A_R<0.09$. Continue the horizontal waist field independently of cylinder height and reflect the upper-cap field at the lower end. This gives the same two spatial jets at both joints. Its waist trace contains a nonzero Cartesian third harmonic, while any infinitesimal ambient rigid motion restricted to the circle has frequencies at most one. Even the waist trace alone integrates to an exactly unit-speed planar family: rotate the unit tangent $e_\theta$ locally by angle $(3/2)t A_R\sin(2\theta)$, then integrate and choose the centre. The half-turn symmetry closes the curve. Extending that change of waist to both entire caps is a separate nonlinear boundary problem.

## Directed reach of this reference

Put $D_b=(y^6+m^2s)^{1/2}$. Direct differentiation gives the outward radial and vertical normal components $(m x,y^3)/D_b$ and principal curvatures, up to a simultaneous change of sign,

$$
 k_\parallel=m/D_b,\qquad
 k_\mathrm{mer}=\frac{m}{D_b^3}\left[y^6\{1+2s(G'+J'-6/(1+3s/4))\}+\tfrac32s y^2\right].
$$

The integral enclosure uses the exact change $s=1-y^4$ on each dyadic $y$ cell. The source divides $G$ by $s(1-s)$ using a sinc expansion at the near endpoint, encloses $(e^u-1)/u$ by Taylor's formula, and bounds the integrals of $P',J'$ by full-cell hulls. A reverse traversal encloses each height and radial support. All $16384$ cells pass. Including the two reflected caps and the entire cylinder gives

$$
 D < 2.156281,\qquad \max |k_i| <2.829408,\qquad
 \min N\cdot X>0.80239284 .
$$

With $r=7/20$, both focal pencils are positive and $N\cdot(X-rN)>0$. For completeness, at every signed offset $|b|<r$ the radial projection of $X+bN$ is a local diffeomorphism by these inequalities, and covers the simply connected sphere once. Along any ray the offset radius increases with $b$ because its derivative equals $1/(N\cdot e_{\rm ray})>0$. Distinct normal offsets and distinct points thus never collide in the open tube, which gives reach at least $r$. These estimates also imply $r>0.1623D$. The nonlinear movie, its simultaneous macroscopic displacements and the frozen numerical refinement remain open.

The [directed source](../scripts/r940_enclose_a_free_cylindrical_waist_and_its_inverse_designed_polar_height_mode.py) and [dyadic parameter](../computations/20261209-free-cylindrical-waist-and-an-inverse-designed-twofold-height.json) are pinned to `24ee0a1bd5a21d322f33d565cba658273bd981d2`. Run `48394197638`, job `148625974098`, artifact `16329528695`, 434 bytes, SHA-256 `6218b33047fb499ba2be2fbd97937082f869c3b8d5b630f54af9e4497066a61b`.
