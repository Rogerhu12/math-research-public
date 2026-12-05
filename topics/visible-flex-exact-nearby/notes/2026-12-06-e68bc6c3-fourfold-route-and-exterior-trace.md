# Global use of a fourfold pole and a free positive outer circle

The gripped source disk has been proved for one normalized Hu model, jointly in the shallow parameter and the discarded source, in [the forced fourfold construction](2026-12-06-e68bc6c3-fourfold-forced-hu-grip.md). A matching positive external annulus should have an outer boundary on which only Dirichlet data are retained. Under that choice there is a genuine all-mode limiting normal response, even if the outer disk is strongly nonradial away from its pole. This comparison concerns only a strictly elliptic retained annulus.

## The exterior linear comparison

Let an actual smooth strictly positive-curvature graph over a rotational-metric polar disk be regular and umbilic at its pole. Work in a material Cartesian chart of radius \(R\), with even fourfold symmetry, and normalize the choice of vertical direction and pole so that \(D z(0)=0\), \(g(0)=I\), and \(\nabla_g^2 z(0)=H I\), \(H>0\). The height Jacobi equation is \(\operatorname{div}(A\nabla v)=0\) in these physical coordinates. Indeed Hu (3.5) has polar flux coefficients \((a,b,c)\); the Cartesian tensor in the Euclidean orthonormal polar frame has entries \(a/r,b,rc\). By (3.6) it is \(E D^{-3/2}\operatorname{cof}_{\rm Eucl}(\nabla_g^2z)\). Assume the graph and its curvature stay in this definite graphical branch on the closed disk up to its chosen outer boundary. Then \(A\) is uniformly positive and \(A(0)=HI\).

On \(\Omega_\rho=B_R\setminus \overline B_\rho\) prescribe outer trace zero and the **nonconstant** part of the inner trace \(\rho^2 b(\theta)\), where \(b=\sum_{j\in4\mathbb N} b_j\cos(j\theta)\). Leave the inner additive constant free. The quadratic energy \(\int A\nabla v\cdot\nabla v\) has a unique minimizer for each fixed \(\rho\), and its total inner conormal flux vanishes by variation of that constant. This condition is exactly the linearized development period by (3.10), since the tangential exact derivative integrates to zero.

Let \(\Lambda_\rho b\) be its outward-from-the-annulus inner flux **density in \(d\theta\)**, divided by \(\rho^2\); positive sign is used for the exterior energy operator. There is an estimate
\[
 \|\Lambda_\rho-H|D_\theta|\|_{H^{1/2}_0\to H^{-1/2}_0}
 \le C\,\{\omega_A(\eta)+(\rho/\eta)^4\},\qquad
 \rho<\eta<R/4,
\]
where the norms are on the stated fourfold subspace, \(\omega_A(\eta)=\sup_{|x|\le\eta}|A-HI|\), and \(C\) only uses the fixed disk and ellipticity bounds. The radial derivative in the outward-from-the-hole direction instead has the negative limiting sign.

Here are details including operator norm. For given \(b\) use the exact harmonic exterior trial
\[
 U_b=\rho^2\sum_{j\in4\mathbb N} b_j(\rho/r)^j\cos(j\theta).
\]
Its full gradient energy is bounded by \(C\rho^4\|b\|_{H^{1/2}}^2\). Its gradient norm beyond radius \(\eta\) is bounded by \(C\rho^2(\rho/\eta)^4\|b\|_{H^{1/2}}\) by termwise radial integration. Multiply by a fixed cutoff equal to one before \(R/2\) and zero near \(R\); the cutoff error in gradient norm is bounded by \(C_R\rho^2(\rho/R)^4\|b\|_{H^{1/2}}\) using the same series. Write the resulting lift as \(V_b\). For any test \(\psi\) zero on the outer boundary and constant on the inner circle, \(\int HI\nabla U_b\cdot\nabla\psi=0\), since the inner normal derivative has zero mean. Splitting the coefficient error at radius \(\eta\) gives
\[
 |\int A\nabla V_b\cdot\nabla\psi|
 \le C\rho^2[\omega_A(\eta)+(\rho/\eta)^4]\|b\|_{H^{1/2}}\|\nabla\psi\|_2 .
\]
Taking \(\psi=v_b-V_b\) and using uniform ellipticity bounds its gradient by the same factor. For arbitrary \(d\) in the trace space the flux pairing is
\(\langle\Lambda_\rho b,d\rangle=\rho^{-4}\int A\nabla v_b\cdot\nabla V_d\) by the constant-flux condition. Comparing to \(\rho^{-4}\int_{\mathbb R^2\setminus B_\rho}H\nabla U_b\cdot\nabla U_d\) proves the stated operator bound. Nothing in this argument prescribes an independent Dirichlet value and normal derivative on the entire inner circle, nor does it use the capacity of the constant exterior mode.

## Implications for the two actual routes

The frozen, hard-arc construction already has a fixed macroscopic grip and a quantitative way to close a body on a complete seam zero. Its known vanishing moment and independently tested low-dimensional controls reduce a finite part of that same matching equation. An arbitrary number of character tests in separate local images does not give a common zero in a single geometrically compact family.

On a free fourfold input, the positive-pole asymptotics of a finite angular graph give \(f(\rho)/\rho^2\to0\), \(f'(\rho)/\rho\to0\) in every angular trace norm because all angular derivatives multiply by the fixed frequency. The opposite-sign exterior response just proved is available up to a fixed truly positive outer circle. The small retained Hu body has a genuine fourfold response on its own side, with radial log-derivatives \(+j\) at high modes on the original cone. Removing exceptional low one-sided lines and obtaining the nonlinear match to the positive annulus would first put the grip and the large support on the **same** disk if its actual far continuation through the turning layer is stable. A finite-amplitude fourfold macro reference and its own required geometric inequalities have to be certified. Its physical phase for the extremal support comparison is \(\pi/4\).

To close that disk one still needs a second retained region, or a realized geodesic waist with the reflection conditions, and the closed-surface ball and diameter bounds. Two outward cone mouths with positive intrinsic radial derivative cannot be joined directly by reversing their meridians. For a closed dihedrally symmetric member a single arbitrarily small flat open polar disk suffices for the fixed interior: the other pole is fixed pointwise on the common axis, whether it is umbilic or not. Their union gives the required grip diameter if the pole separation is at least \(0.2D\). Four separated curvature-marker peaks may all lie in the one small flat disk, with three peaks at one height and the fourth at a distinct height so the peaks are affinely independent.

Primary source for the divergence and period identities: [B. Hu, Proposition 3.1 and (3.10)](https://hexagonmath.org/pdf/2611.00534v1#page=18).
