# A cylindrical radius and the angular equation for an entire material circle

Fix the original marked coordinates $(y,p)$, with $p$ measured in radians modulo $2\pi$, on a closed shell band. Prescribe the same positive tensor $g=m(y)^2dy^2+D(y)^2dp^2$ at every time. The current application takes the retimed material with SHA-256 `800ba02b033bfbff951208eb99f47e5c8c5e250292fad1b28f4d6ddecd1e89bb`. Use a constant physical vertical line through $O$ as cylindrical axis. A choice of $O$ changes the spatial construction and leaves $g$ fixed.

## 1. Reconstruction on a regular cylinder chart

Choose a periodic positive radius $r(y,p)$ with $k=g-dr\otimes dr$ positive definite on the entire band. In these coordinates the latter condition is $r_y^2/m^2+r_p^2/D^2<1$. Put
$$
 c=\sqrt{D^2-r_p^2},\qquad b=-r_y r_p/c,\qquad a=\sqrt{m^2-r_y^2-b^2}.
$$
A realization $X=(O+r e(\theta),z)$, $e(\theta)=(\cos\theta,\sin\theta)$, has its remaining two tangent components in the $(z,r\theta)$ frame. On the orientation component attached to the upward, positively wound waist they must be
$$
 U=(z_y,r\theta_y)=a n+b t,\qquad V=(z_p,r\theta_p)=c t,\qquad
 n=(\cos\psi,\sin\psi),\quad t=(-\sin\psi,\cos\psi).
$$
This also suffices algebraically, since $r_i r_j+(U,V)_i\cdot(U,V)_j=g_{ij}$. The sign of $\det(U,V)$ is fixed on each connected regular chart. The other orientation is accounted for by reversing a height or angular coordinate with its physical boundary data.

There are two differential conditions on the one unknown angle. With $W=(r_p U_2-r_y V_2)/r$, define
$$
 B=(c_y-b_p+W\cos\psi)/a,\qquad H=(bB-a_p+W\sin\psi)/c.
$$
Then $\psi_p=B$ and $\psi_y=H$. In fact, the two closed one-forms are $U_1\,dy+V_1\,dp$ and $(U_2\,dy+V_2\,dp)/r$. Their closure requires $\partial_pU-\partial_yV=(0,W)$. Its $t,n$ components are respectively $a\psi_p+b_p-c_y=W\cos\psi$ and $a_p-b\psi_p+c\psi_y=W\sin\psi$. All the right sides use at most two derivatives of the prescribed radius and one derivative of the fixed metric. Radial integration alone leaves the first equation to be tested.

For a $C^1$ lift of $\psi$ modulo $2\pi$, satisfying both equations, enforce $\int V_1\,dp=0$ and $\int V_2/r\,dp=2\pi$ on the initial waist circle, with the actual physical angle and height there. Closure propagates both periods and gives single-valued $z$ and a degree-one $\theta$. The one-forms are $C^1$ when $r$ is $C^2$ and $\psi$ is $C^1$, so their primitives are $C^2$. This constructs an isometric immersion of the full regular band. End circles, their parametrizations, and their full spatial traces remain boundary conditions. If $r=0$ or $k$ loses strict positivity, this calculation gives no passage through that point. The numerical construction below keeps the given upper shell beyond the chart.

On a positively wound convex cylindrical start one can place $O$ strictly inside the section. Write its actual planar curve as $X_0=O+r_0e(\theta_0)$ in the original material angle. Then $r_0>0$, $\theta_{0,p}>0$, and $r_{0,p}^2+(r_0\theta_{0,p})^2=D(0)^2$. Taking $r_y=0$, $\psi=0$ gives $U=(m(0),0)$ and $V=(0,r_0\theta_{0,p})$ as required. A pure seed $r=r_0(p)$ therefore has a regular chart throughout any compact central interval on which $D(y)\ge D(0)$. Different choices of $r$ must establish their own positivity.

## 2. The measured residual gives both remaining components

Integrate the three radial ODEs $\psi_y=H$, $z_y=U_1$, $\theta_y=U_2/r$ from the labeled hard circle. Suppose the integrated fields have a continuous $p$ derivative and the input is sufficiently regular to commute it with this integration (for example the shared piecewise smooth tables, with matching traces). Put
$$
 \epsilon=\psi_p-B,\quad e_z=\partial_p z - V_1,\quad
 e_\theta=\partial_p\theta-V_2/r.
$$
Relative to the two closure equations derived above, differentiating the radial right sides contributes just $\partial_\psi U_1=-U_2$ and $\partial_\psi(U_2/r)=U_1/r$. Consequently
$$
 (e_z)_y=-U_2\epsilon,\qquad (e_\theta)_y=U_1\epsilon/r .
$$
The initial values are determined from the true labeled start. For example, if they vanish, $|e_z|\le\int |U_2\epsilon|\,dy$ and $|e_\theta|\le\int |U_1\epsilon|/r\,dy$. Thus the angular mismatch controls a spatial error on this same map and in the same material angle. Let $d=(e_z,r e_\theta)$. The actual induced tensor of the radial reconstruction obeys exactly
$$
 E=m^2,\qquad F=U\cdot d,\qquad G-D^2=2V\cdot d+|d|^2 .
$$
The signs follow by differentiating the single reconstructed spatial map. In particular the two integrals of the *prescribed* angular forms must also be tested. Periodicity of the *integrated* physical location alone would not make the angular equation true. For a true isometric band, equality of the opposed seam traces and the two periods are visible independently. For an approximate candidate the formulas apply to the radial ODE solution, and its finite spatial interpolation has a separately measured $E$ residual as well.

## 3. The fixed-metric closed-shell experiment

Use the actual accepted retimed body as input. A candidate axis is fixed in space for that whole construction. Use the measured waist radius or blend it with the old spatial radius at the same material labels; evaluate both $r$ and its first two longitudinal derivatives. The radius is represented by shared endpoint Hermite data in the radial variable and a real periodic trigonometric polynomial in the angular variable. The optional whole-band test uses the dyadic real coefficients of that representation, the convex hull of the degree-five Bernstein coefficients and a sum over Fourier modes. An inconclusive test only withholds the tested route. Positivity at isolated nodes would not establish a regular chart on the intervening band.

Integrate from the real waist, retain both signed period errors, both angular columns, the origin, and the measured $k$ margin. Fit a single Cartesian displacement table to the actual positional and two radial traces of the integrated map relative to its actual parent. Apply radial cutoffs with zero first and second derivatives at their constant ends to retain the original open waist and the complete upper body. Derive mixed and pure angular traces from that same Fourier table. Rigid rotation with material shift and reflection generates the other half and times, retaining the two static marked disks. The common original $m,D$ are used at every spatial step. Trial mixtures also define one Cartesian map and must be judged by their own induced metric, global geometry and welds.

The full shell observes all three relative Gram components, seam traces, curvature, ordered balls of both signs at radius $0.1D_0$, both complete triangle-image directions, and a separate held-out grid. Throughout this paragraph $D_0$ denotes the whole initial spatial diameter, distinct from the material latitude radius $D(y)$. The finite body and floating point ODE acquire no continuous geometry or exact isometry certificate from the regularity of the scalar radius.
