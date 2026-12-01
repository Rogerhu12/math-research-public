# A global quadratic compatibility condition and loaded higher-order corrections on the same quartic

Use the complete fixed quartic and the material charts of [the calibrated twofold sphere](R935-a-calibrated-second-angular-bending-of-a-closed-quartic-sphere-and-its-finite-spatial-path.md). We give an equation for the same finite Cartesian correction which can be imposed alongside pointwise Gram and normal-ball controls. The equation also identifies a third-order solvability condition on the choice of the second-order physical field.

Let $m=2$, $X=\rho(z)e_r+ze_z$, and let $a$ be any even test function of the form $(1-z^2)^{3/2}A(z)$ with $A$ smooth up to the endpoints. Write $r_a=a''+(m^2-1)(\rho''/\rho)a$. For any symmetric covariant tensor $H$ denote its $\cos(mp)$ coefficients in $H_{zz},H_{pp}$ by $E,G$, and its $\sin(mp)$ coefficient in $H_{zp}$ by $F$. Fourier coefficients here have factor $1/\pi$. Define
$$
 S_a(H)=\int_{-1}^1\left\{
 -\frac{m^2a}{2\rho}E+
 m\left(\frac a\rho\right)'F-
 \frac{m^2a\rho''}{2\rho^2}G\right\}\,dz .
$$
Changing the angular origin produces the independent companion equation. In the chosen convention a positive quarter-period shift changes the cosine coefficient to a sine coefficient and the sine coefficient to a negative cosine coefficient.

For an arbitrary smooth closed Cartesian field $Z$, write $f,q,h$ for the cosine radial, sine azimuthal and cosine vertical coefficients. For $LZ=dX^\top dZ+dZ^\top dX$, its three rows give
$$
 A_0:=G/(2\rho)=f+mq,\quad
 F=\rho q'-\rho'(mf+q)-mh,\quad
 E/2=\rho'f'+h'.
$$
Eliminating $q,h$ gives
$$
 \rho f''+(m^2-1)\rho'' f=\rho A_0''-\rho'' A_0-mF'-m^2E/2.
$$
Multiply by $a/\rho$ and integrate by parts, retaining the derivative defect of the chosen test. The resulting exact identity is
$$
 \boxed{S_a(LZ)=-m\int_{-1}^1 r_a q\,dz .}
$$
The angular coefficients of a smooth Cartesian field have regular disk expansions at the poles. For $m=2$, $f,q=O(\rho)$, $f'=O(1/\rho)$, $A_0=O(\rho)$, $A_0'=O(1/\rho)$ and $F=O(1)$, whereas $a=O(\rho^3)$, $a'=O(\rho)$ and $a/\rho=O(\rho^2)$. All boundary terms vanish. The resulting formula only uses first material derivatives of $Z$. Approximation in $C^1$ also gives it for global $C^1$ fields. The apparent pole weights are integrable after the corresponding coordinate tangent factors are inserted.

For $Y=X+Z$ define $K_Z=dZ^\top dZ$. At the continuous calibrated root the test from the ground state has $r_a=0$. At a finite Galerkin root, or with any other stored polynomial $A$, the following identity still holds without treating its residual as zero:
$$
 S_a\big(dY^\top dY-g\big)=S_a(K_Z)-m\int r_a q\,dz .
$$
The right side is quadratic plus linear in the actual Cartesian coefficients. Its derivative is obtained by polarization of $K_Z$ and taking the azimuthal trace of the same perturbation. It can therefore constrain a finite search directly. For $-\eta g\preceq dY^\top dY-g\preceq\eta g$, write $g_{zz}=1+\rho'^2$. The absolute residual is at most
$$
 \frac{4\eta}{\pi}\int_{-1}^1\left[
 \frac{m^2|a|}{2\rho}g_{zz}
 +m\left|(a/\rho)'\right|\rho\sqrt{g_{zz}}
 +\frac{m^2|a\rho''|}{2}\right]dz .
$$
This bound concerns one actual shape. An uncertified quadrature or projection gives a finite directional measurement.

For the exact calibrated shell assume a path admits a third-order expansion in its spatial $C^1$ norm, $Y(t)=X+tV+t^2W+t^3Z_3+o(t^3)$, and has fixed $g$. The second-order equation is $LW=-dV^\top dV$. This right hand side contains orders zero and four in the cylindrical frame, so its twofold stress vanishes. At third order both angular-origin constraints give the further linear equations
$$
 S_a(dV^\top dW+dW^\top dV)=0 .
$$
They apply to the physical choice of $W$. A failed fit in one dictionary does not rule out other solutions. A second-order motion alone gives no third-order compatibility.

More generally the $j$-th formal coefficient satisfies
$$
 LW_j=-\sum_{i=1}^{j-1}dW_i^\top dW_{j-i}.
$$
On the reflection-symmetric branch the cylindrical frequencies at orders $j=2,3,4$ are respectively $\{0,4\}$, $\{2,6\}$, and $\{0,4,8\}$. These are the frequencies generated from the original twofold $V$ by the displayed bilinear recursion. Imposing these symmetries is one particular search family. Smooth Cartesian fields for a positive even frequency $k$ can be taken with horizontal complex components $(n_x+in_y)^{k+1}B(n_z)$ or $(n_x-in_y)^{k-1}B(n_z)$ and vertical component $\operatorname{Re}(n_x+in_y)^k C(n_z)$. For zero frequency the horizontal component is $(n_x+in_y)B$, and the vertical component is $C$. Here $n$ denotes the unit material sphere. The parity of $B,C$ is even and odd, respectively. These are single closed functions and do not require a correction patched between singular polar charts. Unrestricted Cartesian columns can then correct the entire finite endpoint. At every finite load, the actual quadratic through eighth-order Gram terms of a fourth-degree path and its true curvatures, material registration and ordered contacts are physical data. The fixed parameter $b$ is retained from the earlier calibration.

## Continuous initial intervals of the very same finite path

Write the stored finite body as $F_l=X+\sum_{j=1}^6 l^j E_j(n)$ on $0\le l\le1$, with $E_1=hV$. The true physical clock is $l=10s^3-15s^4+6s^5$. Extend this exact expression to an ambient map on the physical unit ball by setting $n_x=x/\sqrt{U(z)}$, $n_y=y/\sqrt{U(z)}$, $n_z=z$ there. This agrees with the actual position on the frozen initial quartic. The angular scalar polynomials become $\operatorname{Re}$ or $\operatorname{Im}(x+iy)^k P_i(z)U(z)^{-k/2}$ with the real Legendre polynomial $P_i$. The seed's horizontal components become $A(z)U^{-3/2}(x^3,-y^3)$. Its vertical coefficient on $x^2-y^2$ is
$$
 [6z A U^{-1/2}-(1-z^2)A'U^{-1/2}-3(1-b)z(1-z^2)A U^{-3/2}]/4 .
$$
On the physical unit ball $U\ge1/16$, $|U'|\le2$, $|U''|\le2$. The stored binary coefficients interpreted as rationals give explicit finite bounds $M_{ij}\ge\sup\|D^iE_j\|$ for $i=0,1,2$. For example the zeroth, first and second bounds of $U^{-k/2}$ are $4^k,k4^{k+2},k4^{k+2}+k(k+2)4^{k+4}$. On $[-1,1]$ the Legendre bounds follow from $\lVert P_i\rVert_\infty=1$ and repeated Markov inequalities for its derivatives.

Set $L=\sum l^jM_{1j}$, $H=\sum l^jM_{2j}$ at a proposed upper load. The relative Gram defect at every preceding time and every point is at most $2L+L^2$. If the initial two-sided tangent balls have been certified at radius $\tau_0>1/5$ and $L<1$, every new chord has length at least $(1-L)$ times its old length. For the new normal at the source, the inverse-transpose formula and the Jacobian bound give $|n_{\rm new}\cdot DT\,d|\le(1+L)|n_{\rm old}\cdot d|$. Taylor's formula on the physical straight chord adds at most $H|d|^2/2$. Thus the entire new closed shell is embedded and on this interval its reach is at least $(1-L)^2\tau_0/(1+L+\tau_0H)$. This uses the whole source ball for the derivative bounds.

Write $\alpha=|h|A(0)$ with $A(0)$ computed from the stored finite polynomial. The two actual opposite $x$ equatorial points in the single linear mode have chord length $2|\sqrt b+lh A(0)|$. If $\alpha l<1/4\le\sqrt b$, the full moved pair therefore gives $\delta_{\rm mat}(0,l)\ge \alpha l-\sum_{j\ge2}l^jM_{0j}$. The moment splitting proved for $V$ also holds for this finite polynomial whenever $A>0$ and $h\ne0$, since its mixed component was constructed using the displayed $c$. It gives positive image discrepancy somewhere on every nonempty initial interval. Halving the proposed upper load yields directly checkable rational radii, Gram bounds and strictly positive material widths. These short intervals document the actual scale achieved under a tolerance. The global motion still has to reach the required $0.3D_0$ under the same uniform bounds.
