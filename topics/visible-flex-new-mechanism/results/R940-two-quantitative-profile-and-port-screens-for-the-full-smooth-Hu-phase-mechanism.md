# Two quantitative screens for all centered Hu annuli with stationary planar ports

In Proposition 2.3 of Hu's *Smooth isometric bending of a closed sphere*, the material metric on the disk is \(g=(1+w(r)^2)\,dr^2+r^2d\theta^2\). The normalized planar development equals the identity on the outer flat collar and a fixed centered rotation on the inner flat disk. Compensating a material phase by the opposite ambient rotation fixes both collars pointwise, with their tangent jets. A receiver glued on an open sector of either collar by its actual matching rigid motion is also stationary in that compensated frame. This remains true if a rotational attachment is extended far beyond the original outer rim. Changing the complete nonlinear donor or matching a new rigid seat with a different ambient motion are separate possibilities. [Primary source, §§2.3–2.4 and equation (5.12)](https://hexagonmath.org/pdf/2611.00534v1).

Let the active radii be \(r_-,r_+\), \(\ell=r_+-r_-\), \(L=\int_{r_-}^{r_+}\sqrt{1+w^2}\,dr\). In the compensated frame each material radial curve is a unit-speed surface geodesic in its arclength variable and has common fixed endpoints \(A,B\) at all phases. In particular if the true initial diameter is \(D_0\) and all reaches are at least \(\rho\ge D_0/10\), its ambient curvature is bounded by \(1/\rho\). For a particle at distance \(s\) from either end the tangent directions at two phases are within angle \(\min(2s/\rho,\pi)\) of one another. Integrating the difference of unit tangents from the common endpoint gives
\[
 b_\rho(s)=
 \begin{cases}
 2\rho[1-\cos(s/\rho)],&s\le\pi\rho/2,\\
 2s-(\pi-2)\rho,&s\ge\pi\rho/2.
 \end{cases}
\]
Choose the nearer boundary for each particle. The compensated frame then witnesses \(\delta_{\rm mat}\le b_\rho(L/2)\). The defining upper bound is nonincreasing in \(\rho\) because the integrand is. A marked amplitude of at least \(.3D_0\) consequently requires
\[
 L/D_0\ \ge\ .3+(\pi-2)/10=.41415926535\ldots .
\]

There is a second gate in terms of the actual free radial profile. For the two images \(p,p'\) at a fixed material arclength \(s\), set \(m=(p+p')/2,\ v=(p-p')/2\). The intrinsic lengths to the two ends give
\[
 |m-A|^2+|v|^2\le s^2,\qquad |m-B|^2+|v|^2\le (L-s)^2 .
\]
The function \(t\mapsto\sqrt{t^2-|v|^2}\) is concave on its domain. Therefore \(d=|A-B|\le2\sqrt{(L/2)^2-|v|^2}\), including the limiting coincident cases by continuity. This proves \(\delta_{\rm mat}\le\sqrt{L^2-d^2}\) when the two port circles are concentric. Here \(d\) is constant on the circle: its horizontal squared contribution is \(r_+^2+r_-^2-2r_+r_-\cos\gamma\), with \(\gamma\) the actual development angle, and its remaining contribution is the squared height gap. In particular \(d\ge\ell\), and Cauchy–Schwarz gives \(L^2\le\ell^2+\ell\int w^2dr\). All stationary attached material stays matched by the same compensated frame. Since the outer circle gives \(D_0\ge2r_+\), a necessary condition over the *whole parameter family in this mounting* is
\[
 \left(\ell^{-1}\int_{r_-}^{r_+} w(r)^2dr\right)^{1/2}
 \ \ge\ \frac{.6r_+}{r_+-r_-}.
\]
An independently selected profile meeting both gates still needs actual nonlinear height, both displacements, and the full normal tube. Neither gate gives a universal upper bound for all choices of \(w\).

## A genuine alternative seat and the first angular mode

A finite phase interval of another rigid seat on the donor would give a local one-parameter subgroup different from the global compensated ambient rotation. This follows on a smaller open footprint through the group law and uniqueness of an oriented rigid motion with its values fixed on a surface patch. A locally helicoidal model displays the additional matching data explicitly. With parameters \(a\ne0\), pitch \(p\), take
\[
 F(r,\theta)=(R\cos(a\theta+\psi),R\sin(a\theta+\psi),p\theta+Z),\quad
 a^2R^2=r^2-p^2,\quad aR^2\psi'+pZ'=0,\quad
 (Z')^2=\frac{a^2R^2}{r^2}(1+w^2-(R')^2).
\]
A real patch needs \(r>|p|\) and a nonnegative right-hand side, with the stated derivative data smooth. A complete periodic latitude forces \(p=0\); a finite swept patch need not be a complete latitude. The published existence of a nonradial height with flat ends does not prescribe an open helicoidal sector.

For every admissible radial profile with \(w>0\) on its active interval the first-harmonic linearized Darboux equation is \((w\phi')'-w'\phi/r=0\). Writing \(\phi=r\psi\) gives \((r^2w\psi')'=0\). At a finite positive planar end \(w\to0\), a \(C^1\) mode has bounded \(\psi'\), so the constant is zero. Thus \(\phi=ar\) across the active interval. This mode represents a common tilt, and it vanishes if it has to match a stationary outer planar collar. This statement concerns the linearization about the radial graph; it does not exclude nonlinear symmetry breaking, or a different section with appropriately matched nonradial data. Hu's own compactly flat kernel uses harmonic two and half-turn symmetry. 
