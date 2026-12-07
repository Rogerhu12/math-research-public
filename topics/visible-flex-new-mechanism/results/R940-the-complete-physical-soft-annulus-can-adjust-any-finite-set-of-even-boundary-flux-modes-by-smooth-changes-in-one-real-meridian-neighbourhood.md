# Local control of the registered fluxes on both hard circles

Consider the complete upper soft annulus of the [height-matched sphere](R940-the-fixed-equal-meridian-sphere-with-two-entire-saddle-shoulders-and-two-spindle-caps-has-a-continuous-tube-through-the-whole-moving-panel-family.md). Keep both closed hard regions fixed, including their two-jets, and keep both spatial meridian reflections. For each fixed finite list of independent even boundary modes, its vector of flux responses has an open neighbourhood of attainable values under smooth physical shape changes supported in the free region. One can choose the support in any sufficiently small open neighbourhood of a real subarc of either polar mirror meridian just outside the prescribed spindle disk. The tube and the macroscopic panel margins persist for all sufficiently small changes. The size of this neighbourhood has yet to be bounded for the measured response vector.

Let $U$ be the harmonic potential with boundary values $0,1$. On each of the two boundary circles take any finite set of even cosine Fourier data invariant under both meridian reflections, extending each by zero on the other boundary. Let $V_j$ be their harmonic extensions. One may also include $V_0=U$ to vary the conductance. The only linear independence assumption is that these Dirichlet data are independent modulo the single common constant. Write the physical energy pairings as
$$
R_j(F)=\int_A \langle dU,dV_j\rangle_g\,dA_g,\qquad g=F^*e .
$$
For a normal variation $fN$ supported away from the edges, using $II_{ab}=N\cdot F_{ab}$, differentiation of the actual Dirichlet minimum gives
$$
D R_j[fN]=2\int_A f\, II^0(\nabla U,\nabla V_j)\,dA_g .
$$
The two terms containing variations of harmonic potentials vanish by the fixed Dirichlet data and the weak harmonic equation. This formula is for material boundary data.

Choose a short free mirror arc on which the two principal curvatures differ. Such an arc exists on the actual carrier. On the prescribed spindle the two curvatures at its equator are $h/R$ and $1/(Rh)$, with $R=11$ and $h=.51$. More generally on the spindle at latitude $v$ their magnitudes are $h\cos(v)/(R\sqrt{1-h^2\sin^2v})$ and its reciprocal divided by $R^2$. Equality would require $h^2=1$. The prescribed polar disk lies in the regular part of that spindle. Continuity across its edge keeps the shape operator nonumbilic on a sufficiently short adjacent open soft arc. The chosen supports lie on its smooth interior and avoid the edge.

Suppose a real linear combination of the differentials annihilates all symmetric normal variations in this neighbourhood. Put $V=\sum c_jV_j$. Reflection invariance and the variational formula force $II^0(\nabla U,\nabla V)$ to vanish pointwise there. At a point of the fixed mirror, its unit tangent $e$ and unit transverse tangent are principal directions, even harmonic functions have zero transverse derivative, and the vanishing integrand is
$$
\tfrac12(\kappa_e-\kappa_\perp)\,dU(e)\,dV(e)=0 .
$$
A nonconstant harmonic function on an annulus has isolated interior critical points, as follows locally by taking an isothermal coordinate and the holomorphic derivative. On some subarc $dU(e)$ is nonzero. Both components of $dV$ therefore vanish along that subarc. The identity theorem for the local holomorphic derivative and continuation along the connected annulus make $V$ constant everywhere. The assumed boundary independence yields all $c_j=0$.

The responses restricted to the mirror arc are thus linearly independent even on small subarcs. One can choose as many points as there are responses, giving an invertible evaluation matrix. Smooth normal bumps about those points, reflected across both meridians, give an invertible matrix of actual integrated shape derivatives when their supports are sufficiently small. Reflection into the lower half sphere produces a complete closed physical perturbation. The potentials depend differentiably on these finitely many shape parameters by the uniformly elliptic fixed-boundary variational problem. The ordinary inverse function theorem yields the claimed local open set of attained *nonlinear* responses. The strict curvature, capsule support, diameter, and panel clearances of the reference are stable under small $C^2$ changes. The hard opening and moving material seat agree exactly throughout this construction.

In particular each measured finite vector of constant-to-cosine fluxes can be moved a positive distance towards its rotation-invariant value while keeping the conductance fixed. The other Fourier pairings and the conformal density on the true equipotential circles impose further conditions. Neither uniform control as the number of modes grows nor an open neighbourhood reaching the entire measured discrepancy is asserted. [Actual physical responses, norms and computed shape action](R940-the-two-hard-boundary-circles-of-a-complete-soft-annulus-impose-a-one-ppm-harmonic-flux-test-under-arbitrary-interior-registration.md)

### Normal motion and the remaining angular density

In an oriented orthonormal frame of the physical surface use $II=N\cdot d^2F$. A physical velocity $fN+W$, with $W$ tangent, produces
$$
\dot g=\mathcal L_W g-2fII.
$$
On an open conformal patch the trace-free equation $(\mathcal L_Wg)^0=2fII^0$ removes the trace-free metric change. To compute its principal symbol at a nonzero cotangent direction, take its unit dual $e$ as first frame vector. The two trace-free equations have left-hand sides $i|\zeta|W_e$ and $i|\zeta|W_{e^\perp}$, so $\operatorname{div}W$ has symbol $2II^0(e,e)f$. The remaining conformal logarithmic change is $\dot h=\operatorname{div}W-2Hf$, with symbol
$$
\sigma_e(\dot h)=-2II(e^\perp,e^\perp)f .
$$
The symbol is bounded away from zero in every direction on patches where both principal curvatures have one sign and magnitudes bounded below. On a saddle it vanishes in frequency directions perpendicular to an asymptotic tangent. This local symbol does not eliminate the two registered boundary conditions or supply a global inverse. The two-boundary flux differential above measures those conditions directly.

The joined registered sphere supplies one fixed trial density on the sphere with $z$ the signed axial coordinate and $\eta=\operatorname{arctanh}|z|$. On the negative shoulder $dv/d\eta=J/\sigma$, $J''=(.12v)^2J$, and
$$
h=\log\lambda=2\log(J\cosh\eta/\sigma),\quad h_\eta=2J'/\sigma+2\tanh\eta .
$$
The central cylinder uses $J=1$. On the positive disk,
$$
h=2\log(c/D),\qquad D=1+|z|+\frac{c^2}{4R^2}(1-|z|).
$$
The soft cubic B-spline has 25 coefficients. Its six boundary coefficients enforce $h,h_\eta,h_{\eta\eta}$ at both ends, leaving 19 free coefficients with zero boundary jets. At zero increment the physical trial density was recovered to $5.02\cdot10^{-14}$. The independent shoulder integration showed discrepancies below $2.7\cdot10^{-15}$ in value and both derivatives in $\eta$. A joint spatial and coefficient finite-difference check gave $1.48\cdot10^{-8}$ in the first derivative and an independent relative second derivative check gave $1.40\cdot10^{-9}$. [Importable density and full free design](../scripts/r940_hard_locked_radial_density_for_the_joined_shoulder_and_stereographic_spindle.py) · [Independent physical density audit](https://github.com/Rogerhu12/math-research-public/actions/runs/47875854482/artifacts/16085860756)

### Six measured changes of the embedded soft region

On the same physical carrier take 48 spatial sites and two compact support radii $.78$ and $1.36$. The resulting 96 smooth physical displacements respect the two meridian mirrors and vanish on both prescribed hard open sets. The measured eleven-row Jacobian for conductance and the first five even Fourier flux responses on each boundary has extreme singular values $.34373777$ and $.000117484$ under the stated coefficient and response scaling. The physical response records also include the remaining entries of the full symmetric two-circle energy matrix on those test functions.

Six accepted physical steps lowered the coarse first-flux peak from $.07260407$ to $.07077854$. On the finer independent mesh the same peak fell from $.0713629$ to $.06952275$. The largest displacement of the physical surface was $.01717048$. At all original ring stations the final curvature magnitude was at most $1.058925$, the point diameter was $9.413981$, the diameter of the union of the tested inner balls was $9.414023$, and the capsule support margin was at least $.0769658$. The two fixed polar jets and all hard-ring derivatives were retained. These station tests concern the new physical candidate; the continuous tube certificate above concerns the original reference. On 39 harmonic levels the maximum range of log density went from $1.23246$ to $1.23350$, while the worst angular RMS decreased from $.37287$ to $.36596$. Improving this finite set of fluxes did not remove the measured density error.

The first export encountered a zero sparse block inside the prescribed rigid region. Its log had the six responses and no coefficient checkpoint. The recovery recomputed precisely those six coefficients, compared each response with the original log with zero observed difference, and saved their full physical effect. [Whole field, responses and recovery checkpoint](https://github.com/Rogerhu12/math-research-public/actions/runs/47879679619/artifacts/16085738538)
