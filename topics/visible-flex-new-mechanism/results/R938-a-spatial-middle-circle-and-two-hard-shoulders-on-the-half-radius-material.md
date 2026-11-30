# A spatial middle circle and two hard shoulders on the half-radius material

Use the [actual half-radius disk, wall and material](R938-the-half-radius-disk-a-wider-wall-and-both-interior-ball-budgets.md). Write $w=-d'\in(.35,.40)$, $r=d/w$, $r_L-r_R=1.5$, $r_R>2.36$, $r_0=(r_L+r_R)/2$ and $d_*=wr_0$. We construct a spatial middle circle with a genuine second vertical harmonic. Each radial side continues to the corresponding hard opening through the full-width developable construction of [R283](../../visible-flexible-closed-surface/results/R283-nonelliptic-accurate-rulings-global-reach.md). The [plane-oval estimates](R938-a-nonconical-closed-oval-on-the-entire-affine-band-with-reach-point405.md) supply the reference constants.

## A closed space curve with a finite primitive

Set $n=5$, $j=2$, $A=(1-\cos\sigma)/2$, $B=(1+\cos\sigma)/2$ and choose a material angle $\psi$. With $e_\theta=(-\sin\theta,\cos\theta,0)$ take the unit vector
$$
 V=R_z(3\theta+\psi)R_x(\sigma)R_z(-3\theta-\psi)e_\theta,\qquad
 V_x+iV_y=iB e^{i\theta}-iA e^{i(n\theta+2\psi)},\quad
 V_z=\sin\sigma\cos(j\theta+\psi).
$$
Take the real positive periodic speed
$$
 a=1+d\sin(j\theta+\psi)
 +\sum_{k=3,4}(a_k\cos k\theta+b_k\sin k\theta).
$$
The two horizontal components of $aV$ have mean zero since $a$ has neither first nor fifth harmonics. Its vertical component has mean zero by sine-cosine orthogonality at the same shifted angle. Thus the zero-mean Cartesian primitive $Y$ of $d_*aV$ is an exactly closed trigonometric polynomial. Let $\lambda(\theta)=\int_0^\theta a$. It is a degree-one lift and $Y_\lambda=d_* V$. At $\sigma=0$ any old second density mode is retained by choosing $d,\psi$ with $(d\sin\psi,d\cos\psi)=(a_2,b_2)$. The same material labels and orientation can therefore be continued through $\sigma=0$.

Suppose $a=1$, $\psi=0$ and $0<|\sigma|<\pi/2$. The center curve divided by $d_*$ is
$$
 \big(B\cos\theta-(A/n)\cos n\theta,\ B\sin\theta-(A/n)\sin n\theta,\
 (\sin\sigma/j)\sin j\theta\big).
$$
A plane containing its image would give a constant linear relation on $V$. Its fifth sine and cosine first force the horizontal coefficients to vanish, and the second harmonic then forces the vertical coefficient to vanish. Moreover the coefficient of $\cos4\theta$ in $|Y/d_*|^2$ is
$$
 -2AB/n-\sin^2\sigma/(2j^2)<0 .
$$
Translation cannot remove this coefficient since the coordinate functions have just modes $1,2,5$. No sphere contains this middle circle. Consequently it does not arise from any radial cone $C-r\Gamma(p)$ with $|\Gamma|=1$, irrespective of the choice of material angular origin, ambient rigid motion or apex.

## The generator and both true hard-opening angles

Use $g_1=|V_\theta|>0$, $e=V_\theta/g_1$, $b=V\times e$,
$$
 h=wa/g_1,\quad z=\sqrt{1-h^2},\quad T=he+zb,\quad N=T\times V,\qquad
 t=\det(V,V_\theta,V_{\theta\theta})/g_1^2 .
$$
Here $e_\theta=-g_1 V+tb$ denotes the derivative of the unit vector $e$. Direct differentiation gives $T_\lambda\cdot V=-w$, $V_\lambda\cdot T=w$ and $V_\lambda\cdot N=g_1z/a>0$. Form
$$
 k=\frac{T_\theta\cdot N}{V_\theta\cdot N}
   =\frac{h_\theta}{g_1z^2}-\frac{t}{g_1z},\qquad H=T-kV .
$$
$H_\lambda$ is tangential. Its entries in the $(T,V)$ frame reproduce those of the derivative of $-e_r-ke_\varphi$ in the developed plane at angle $w\lambda$. Hence $Y+vH$ and $r_0 e_r+v(-e_r-ke_\varphi)$ have identical first fundamental forms. At each true $r$ on the continuous branch through $r_0$ use
$$
 v=(r_0^2-r^2)/(r_0+\sqrt{r^2+(r^2-r_0^2)k^2}),\qquad
 p=\lambda+\big(\alpha-\arcsin((r_0/r)\sin\alpha)\big)/w,\quad \alpha=\arctan k .
$$
Whenever the radicand is positive and $p_\theta>0$ everywhere, the degree-one map has one smooth inverse. It defines the full exact material field $X(s,p)$ with all six derivatives and $E=1,F=0,G=d^2$ across the entire band. The physical end circles of any one line correspond to $p(r_L,\theta)$ and $p(r_R,\theta)$ separately. The normal is constant along the line. Its nonzero principal curvature in magnitude is $(1+k^2)g_1z/(aJ)$ where $J=d_*+v[-w(1+k^2)-k_\lambda]$; this follows from $N_\lambda\cdot H=0$, $N_\lambda\cdot V=-g_1z/a$. The bound uses this actual spatial curve's curvature and torsion.

At $\sigma=d=a_k=b_k=0$, the inverse radicand divided by $r^2$ and $p_\theta$ equal one, $J=wr$ and $g_1z/a=\sqrt{1-w^2}$. All these expressions and the composed material field with two derivatives are continuous in the coefficients and $\psi$ on the compact closed band. The estimates used in the plane-oval proof are strict at the circle: $J>.823$, the absolute principal curvature is less than $1.23$, and the developed shorter path for a chord of length at most $.81$ has length less than $1.03$ and tangent Lipschitz constant less than $1.31$. More explicitly, uniform position error $<.007$ leaves the comparison chord $<.825$, from which exactly the same intrinsic shorter-path bound follows; the inner boundary curvature is bounded by $\sqrt{1.23^2+r_R^{-2}}<1.31$. These strict bounds persist on a nonempty coefficient neighborhood uniform in $\psi$. The ordered chord estimate, including the outward conormals at the two boundary circles, from that proof gives reach at least $.405$ for the full closed annular subset. This existence statement does not select a numerical amplitude for a larger candidate.

## The full sphere and the remaining whole-body conditions

Reflect the vertical coordinate and use the centered placement from the [two hard shoulders](R938-an-embedded-sphere-with-an-exact-nonconical-middle-and-two-unit-speed-wings.md). For all sufficiently small coefficients the two true opening chord lengths remain uniformly below $1.25$ and $1$, respectively. The strict oriented projection and positive angular speed estimates there persist by $C^2$ continuity. The same graph extension and per-angle length normalization therefore join both *actual* open hard germs to this full spatial middle with $E=1$ on the entire active part, on one embedded closed sphere retaining the marks. In particular there exist such spheres for which the center curve is neither planar nor cospherical. The strict centered upper bounds $D<4$ and $\delta_{\rm hold}<.55$ also persist after shrinking the coefficient neighborhood: the smoothed graphs, positive length roots and angular shears vary continuously after fixing the original construction's smoothing widths and frequencies. These centered examples provide genuine material solutions on the band and radial solutions on the wings. They fail the required macroscopic displacement. On the placements through a selected hard-region witness, the large motion, the two remaining wing strain entries and every cross-piece contact must be tested on the same closed sphere.
