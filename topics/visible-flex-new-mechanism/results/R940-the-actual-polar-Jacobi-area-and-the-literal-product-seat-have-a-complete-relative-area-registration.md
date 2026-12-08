# The area of a full polar cap can be registered exactly while preserving its physical cylindrical seat

Consider a regular pole-to-waist exponential map on a physical hemisphere, with no cut points, positive Jacobi factor and positive smooth chart derivatives on the punctured disk. Use the unwrapped initial angle $\omega$, with actual unit tangent direction angle $\theta(\omega)$, $\theta'>0$. In this convention the physical metric is $d\ell^2+j(\ell,\omega)^2d\omega^2$ and $j/\ell\to\theta'$ at the pole. One may choose the unit tangent angle itself. The target metric is $dx^2+J(x)^2d\alpha^2$, with $J(x)\sim x$ at the pole and $J=R$ on its open cylindrical waist. Both cylinder coordinates measure height in physical length. This proposition assumes a smooth chart where differentiations below are used. An application with only numerical rays still needs a global regularity and injectivity argument.

Set

$$
M(l,\omega)=\int_0^l j(v,\omega)\,dv,\qquad A(x)=\int_0^x J(v)\,dv .
$$

Let $A_e$ denote the target equatorial value. The physical ray reaches the equator at arclength $L(\omega)$, oriented longitude $\beta(\omega)$, tangential horizontal velocity $i(\omega)$ and inward cylinder-normal speed $c(\omega)=\sqrt{1-i^2}>0$. Put $M_e=M(L,\omega)$. Averages below use $d\omega/(2\pi)$. The actual hemisphere area is $2\pi\langle M_e\rangle$. The full physical half-area should also be integrated from the original material world map when pricing computed rays.

## Exact relative area equation

Use $(x,\omega)$ as an intermediate chart. The physical coordinates are $(\ell(x,\omega),\omega)$ and the target coordinates are $(x,b(x,\omega))$. If $\ell_x,b_\omega>0$, with the two ends covered as specified, each of the two triangular coordinate changes is a global orientation-preserving diffeomorphism of the punctured disk. Their area ratio is

$$
\frac{j(\ell,\omega)\ell_x}{J(x)b_\omega}.
$$

If the areas agree, introduce one periodic generating function $h(A,\omega)$ through

$$
M(\ell,\omega)=A+h_\omega,\qquad b=\omega+h_A .
$$

Then $1+h_{A\omega}>0$ enforces both orientation factors, and the area ratio is identically one. Conversely an area-preserving map in this chart class satisfies $M_A=b_\omega$. Since $M$ vanishes at the pole and $b$ has degree one, $\langle M\rangle=A$ throughout. Thus the one-form $(M-A)d\omega+(b-\omega)dA$ is closed and has zero period. It gives the stated single-valued periodic $h$, unique up to an additive constant for a fixed registration.

## The prescribed full open seat

Write $z=A-A_e=-Ry$ on the collar, where $y$ is height above the equator. The physical arclength and longitude there are $\ell=L-y/c$ and $b=\beta-\varphi-y i/(R c)$ with the fixed longitudinal shift $\varphi$. The oriented area of the exact flat strip gives

$$
M=M_e+z\beta'+\frac{z^2}{2R^2}(i/c)',\qquad
b=\beta-\varphi+\frac{z}{R^2}\frac{i}{c}.
$$

Indeed its area element in $(z,\omega)$ has factor $\beta'+z(i/c)'/R^2$, and $M=M_e$ at $z=0$. Equivalently
$h=H_e+z(\beta-\omega-\varphi)+z^2 i/(2R^2c)$ there, where $H'_e=M_e-A_e$. The equatorial condition $\langle M_e\rangle=A_e$ is exactly the periodicity condition. This prescribes the value and all available derivative traces on an open collar.

## Global interpolation and an unequal-area diagnostic

More generally choose a smooth positive radial density ratio $\gamma(A)$, equal to one near pole and throughout a neighborhood of the required waist, with $\int_0^{A_e}\gamma(A)\,dA=\langle M_e\rangle$. Put $a(A)=\int_0^A\gamma$, $a_e=a(A_e)$. The seat formulas above use $z=a-a_e=A-A_e$ there. We construct $M_a=b_\omega=k>0$.

Take smooth cutoff functions $\chi_0,\chi_1$ of $a$, equal respectively to one on a small polar interval and on the entire mandatory cylindrical interval, with disjoint supports. Extend $k_0=\theta'$ and $k_1=\beta'+(a-a_e)(i/c)'/R^2$ a short distance beyond their required regions. Each has angular mean one. Take the collar branch only where it is positive; this holds on the required compact cylindrical strip if its normal ray projection has uniformly positive angular Jacobian including both edges. Set

$$
D(\omega)=\frac{M_e(\omega)-\int_0^{a_e}(\chi_0 k_0+\chi_1 k_1)\,da}{\int_0^{a_e}(1-\chi_0-\chi_1)\,da},\qquad
k=\chi_0k_0+\chi_1k_1+(1-\chi_0-\chi_1)D.
$$

The actual area on every ray from the pole up to its entry into the mandatory collar is positive, uniformly in $\omega$ by compactness. Taking the additional transition widths and the polar interval small enough makes $D>0$. Also $\langle D\rangle=1$. Set $M=\int_0^a k\,da$ and recover $\ell$ by monotone scalar inversion on each ray. Invert the angular derivative $b_\omega=k$ with degree one; its additive function of $a$ may be fixed smoothly to attain the prescribed longitude on both open ends. This gives exactly the collar formulas by integration backward from $M_e$. At a regular smooth pole $M_{\rm physical}(l,\omega)=\theta' l^2/2+O(l^4)$, whereas $a=A=x^2/2+O(x^4)$. Thus $\ell=x+O(x^3)$ in the chosen tangent angle. The map has the same two-jet at the pole as the isometric identification of the two normal-coordinate tangent planes. For smooth metrics this also follows by integrating the smooth positive normal-coordinate area density on straight radial segments and solving for the radial scale by the implicit function theorem.

The constructed pullback has area ratio $\gamma$ everywhere. For a fixed target and protected region of target area $S_c$ with unit ratio, any $1\pm\epsilon$ relative two-dimensional tensor bound gives

$$
\epsilon\ \ge\ \frac{|S_{\rm world}-S_{\rm target}|}{S_{\rm target}-S_c}.
$$

This follows by integrating the pointwise determinant square root: its ratio is between $1-\epsilon$ and $1+\epsilon$. If $\gamma=1$, only the two independent anisotropic components of the full metric remain after this registration. Equality of area alone leaves both of them free. The physical reach, focal bounds, seat, and world image are unchanged. The complete-family construction still needs one common metric at every point and time, and the ordered exponential chart assumptions must be verified for any proposed physical sphere.

This is the relative version of the previously used area-generating-function construction for the actual complete pole rays, with both smooth open ends specified. The physical example and source traces are in [the complete joined sphere](R940-one-literal-C2-closed-sphere-joins-both-mixed-geodesic-caps-to-the-actual-circular-seat-and-removes-the-joining-ring-focal-excess.md).


## The original physical material disk avoids a geodesic chart

The same construction works directly in any positive physical polar material chart $F(t,u)$ matching the actual open cylindrical waist. Set
$$
m=|F_t\times F_u|,\quad M(t,u)=\int_0^t m(v,u)\,dv,\quad B=F_t/m,\quad C=F_u-BM_u|_t .
$$
Then $B,C$ are the two tangent vectors at fixed $u,M$, respectively, and $|B\times C|=1$. Write $a=|B|^2$, $b=B\cdot C$. The complete physical metric in $(M,u)$ has matrix
$$
\begin{pmatrix}a&b\\b&(1+b^2)/a\end{pmatrix}.
$$
This construction uses the actual first derivatives and their area integral. It requires a positive meridional orientation and a regular polar disk rather than an ordered exponential map from the pole. For a $C^2$ coordinate map after mass inversion one needs $M$ to be $C^2$ away from the pole. Sufficient hypotheses are $m$ jointly $C^1$, with its second angular derivative continuous and locally integrable in the meridional integral. A piecewise smooth native parameter is also allowed if the two jets of the physical material chart match across the joins. The smooth Cartesian area density at a regular pole gives the regular radial inversion described above. These are regularity assumptions on the physical input.

Take equal half-areas and use $M=S_u,\ \alpha=S_A$, $S=Au+h(A,u)$ as above. In a literal native cylinder with $F=C(u)+y e_y$ and $|C'|=R$, the prescribed collar simply has $h=H_e(u)$ up to an additive constant or the chosen longitude shift, and $H_e'=M_e-A_e$. The full common-metric equation on the punctured disk is equivalent to the following system with $S_{Au}>0$:
$$
 J^2 S_{AA}=a S_{uu}+b,\qquad
 J^2 a S_{Au}^2=1+(a S_{uu}+b)^2 .
$$
Here $a,b$ are evaluated at the actual physical point $(S_u,u)$ and $J$ at the known target area $A$. For the proof, express the physical metric in intermediate coordinates $(A,u)$ by $dM=S_{Au}\,dA+S_{uu}\,du$. The mixed component is $S_{Au}(aS_{uu}+b)$. The target $dA^2/J^2+J^2d\alpha^2$ has mixed component $J^2S_{AA}S_{Au}$. Comparing these components gives the first equation. The $AA$ component gives the second equation after this substitution. The remaining component follows from equality of both determinants $S_{Au}^2$. The first equation is hyperbolic on any compact subannulus where $a,J^2>0$. No global solvability or regularity at a focal point is inferred from the differential type.

A useful explicit initial function for the cylindrical native chart is $S=au+B_0(a)H_e(u)$, with $a$ here denoting cumulative rescaled target area and $B_0$ a smooth scalar staircase from zero near the pole to one on the open waist. With the notation $a_e=\langle M_e\rangle$ from above, define $H_e'=M_e-a_e$. The rank condition is $1+B_0'(a)(M_e-a_e)>0$, and both hard regions have their prescribed map. The positive interpolation above supplies a choice of transition. If the original physical and target areas differ, the radial ratio $\gamma$ must still be retained in the physical comparison. In particular this change of variables never adjusts the original target silently.

The actual implementation uses native cap, annulus and product first derivatives on the previously accepted seventh physical cap. It optimizes a single periodic, compactly supported generating function and checks the determinant identity, the collar and the entire Gram. Source **09de0f0563524a71199c7563b658dea0dad28582**, blob **472c2248922ea275b9415f7bcbd170e9a7b144b4**, trigger **d418ab28acac5ff0a50ef9efa8da6e5f43a96abc**. The fixed physical parent is artifact **16206329133**.


The first original-material execution on that unchanged physical cap finished in 14.255 s. The 192-angle physical half-area was 103.394276674 and the independent 320-angle value was 103.394278892. On the finer grid the three contributions were 74.505502699 from the cap, 8.497240062 from the joining annulus and 20.391536132 from the protected flat strip. The fixed target half-area was 101.858328406. Consequently the computed soft-area obstruction was .0188537003; the agreement of the two numerical integrals is a convergence diagnostic, not interval enclosure. At fixed world, two generating-function updates reduced peak log strain .8299713 to .5800548 and .4215710. The finer check gave .4238257, RMS .1536829, minimum angular derivative .7587402 and eigenvalues [.6804537,1.5277953]. The determinant identity error was below $6.7\,10^{-16}$ and the computed flat-waist log error below $2.4\,10^{-8}$. The two native seams agreed in the regularized physical mass coefficients to $1.5\,10^{-12}$. The analytic three-entry material derivative agreed with a centered re-evaluation to RMS $1.8\,10^{-10}$ on both grids. Source and trigger are given above. Run **48147573148**, job **147765605021**, artifact **16210140953** (12425 bytes, SHA256 **182f21fdcd7b41d1ba99f4b95393313310d7a6a9e64e08ccdb250727d034e919**). This calculation changed the registration only.

## Two physical steps at fixed original material points

A separate continuation kept the generating-function coordinates of the seventh cap fixed while changing all 525 Cartesian spline coefficients. The two world coframes are affine in these physical coefficients at fixed material points, and their relative Gram is exactly quadratic. The full-area gradient was integrated as $\int N\cdot(\delta F_r\times F_u+F_r\times\delta F_u)\,dr\,du$. On a random normalized displacement the predicted derivative was $.8948435153$, versus $.8948435166$ from signed area evaluations, and the complete tensor derivative RMS discrepancy was $7.72\,10^{-11}$.

Two real physical steps gave peak log strain $.42380948\to .31139623\to .30521549$ and RMS $.15364397\to .12784501\to .12529602$. The measured cap curvature decreased $1.19672001\to1.12609464\to1.09226103$. The total half-area fell $103.39428011\to102.69327669\to102.30333053$ against the unchanged target $101.85832841$. The soft relative mass discrepancy was $.00546237$ at the end. The final independent physical bank gave positive-flow support $.13802594$ and $2\max|X|=9.57373543$. The subsequent candidate search accepted no further step at the same material map. The final curvature still exceeds $1/.955$. This is a different world and a different registration from the three ray-based steps above. Source **90566ebf1e4f40edc5adaf2d232118acd512c7ab**, blob **fbcd948edeb3ae8dfbbc2c51bc2571541b58358e**, trigger **ac1134b9db7fdf21d96544bd89e0ccb467e9d688**, run **48148996733**, job **147770666023**, artifact **16209631706** (314051 bytes, SHA256 **12dd0518051a7726d482985ad8e4ba89a4ed48d79660032dc0046b6e0073df32**).


### Independent native mass and material updates, and the exact collar limitation

Run 48151069615, job 147778026317, made five true coupled physical/material updates on the separately area-corrected sphere. The last held log error was 0.23484866145140287, physical half-area 102.07725447696575 versus 101.85832840641741, sampled curvature 1.0869276497491627 and sampled point-diameter bound 9.588485887159743. Artifact 16210103361, 327487 bytes, SHA-256 ea4ef09fd6f51a1f7151c9dbe2fdc3bfd0fa1dfe8b537438f580891f2197e608. Source blob 716328d655826f922a89e5378dfb16586eeb7891, trigger 8e3e3ac357c471b4b46c3cbe7b24541b339f8ab3. The complete [curvature obstruction](R940-the-finite-angular-joining-annulus-of-the-polar-cap-cannot-extend-the-literal-waist-circle-action.md) subsequently ruled out exact radial realizability on this fixed physical connecting ring. The new [curvature-mass development](R940-a-curvature-mass-coordinate-develops-the-entire-nonconstant-waist-through-an-explicit-negative-area-law-shoulder.md) physically replaces it.
