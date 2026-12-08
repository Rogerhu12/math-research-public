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
