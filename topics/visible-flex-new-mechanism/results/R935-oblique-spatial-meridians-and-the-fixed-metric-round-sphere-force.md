# R935. Oblique middle lines with two rounded turns and a positive terminal circle map

Consider the same two open planar ports with inner radius $a$, outer radius $b$, acute angle $\theta$ and inner height $h$. The parent rounded-ray construction uses a prescribed meridian curvature radius $\rho$. Its uncorrected vertical band has an ordered normal-ball obstruction below radius $.12$, although the required radius is at least $.4$. The following class gives two independent horizontal spatial controls at every bearing. It retains true end positions, both tangent directions and the complete derivatives on the two hard strips. The resulting directions can change a saved realization on its previously fixed material.

## A freely tilted middle line

At the source material angle $v$ put
$$
T=(\cos\theta\cos v,\sin v,-\sin\theta\cos v)=(dE,s),\qquad d>0.
$$
Choose a periodic smooth vector $m(v)\in\mathbb R^2$, a downward middle direction $V=(m,-1)/\sqrt{1+|m|^2}$, and an initial straight length $f(v)\ge e(b-a)$. For a turn of positive angle $\chi<\pi$ use the symmetric angular clock $Q$ and ramp $\epsilon$ from the rounded-meridian construction. Its length and tangent-sum displacement coefficient are
$$
g(\chi)=\frac{\rho\chi}{1-\epsilon},\quad
w(\chi)=\frac{g(\chi)}{2\cos(\chi/2)}
\int_0^1\cos\bigl(\chi[Q(t)-1/2]\bigr)\,dt.
$$
Symmetry of $Q$ gives displacement $w(\chi)(T_1+T_2)$ between its two unit end tangents. The curvature magnitude stays below $1/\rho$ and tends to zero at each endpoint. Define
$$
\chi_1=\angle(T,V),\quad A=a+f+w(\chi_1),\quad
L=\frac{h+As}{-V_z},\quad H=A d E +L V_{xy}.
$$
Take the actual terminal tangent $U=(H/|H|,0)$, put $\chi_2=\angle(V,U)$ and $w_i=w(\chi_i)$. The path from $(aT_{xy},h+as)$ consists of a straight length $f$, the $T,V$ turn, the straight middle of length $L-w_1-w_2$, the $V,U$ turn and a final straight length $b-|H|-w_2$. Their total endpoint is exactly $bU$. Indeed the sum from the origin is
$$
h e_z + A T + L V +(b-|H|)U=bU.
$$
The two turns lie in different planes whenever $m$ has a component across $E$. In fact
$$
\det[T,V,U]=\frac{h}{|H|}\det[T_{xy},V_{xy}].
$$
The admissibility conditions are $H\ne0$, regular turn angles, a positive straight middle, a final straight longer than the required outer hard collar, and $v\mapsto\zeta(v)=\arg H(v)$ an orientation-preserving degree-one circle map. For $m=0$ and $f=e(b-a)$ the vertical bearing construction satisfies these conditions strictly, with equality allowed in the prescribed initial collar length. Compactness gives the same properties for sufficiently small $C^1$ slopes and $f$ perturbations that retain this length. Finite alternatives beyond that neighbourhood require separate checks.

Let $v_0$ be the original positive material inverse of the bearing route and $\psi(v)=\arg(d E)$. Use the previous radial cutoff $w_0(y)$ between the two hard collars, separately from the displacement coefficient $w(\chi)$. Define $v$ by
$$
(1-w_0)v+w_0\zeta(v)=(1-w_0)v_0+w_0\psi(v_0)
$$
with degree-one real lifts. The left derivative in $v$ is positive on the entire admissible branch. At the source $v=p$; at the terminal end $\zeta(v)=p$. At zero slope the map gives the original $v_0$ throughout. Traverse the path by the parent positive radial arclength clock $t=(b-a)y+[S(v)-(b-a)]S_5((y-e)/(1-2e))$, where $S(v)$ is its total length. The chord from the inner point to the outer point is at least $b-a$ in horizontal projection, so $S(v)\ge b-a$. Both open collars give the original affine radial position and all six traces. Where a turn joins a straight, equality of position, unit tangent and arclength second derivative at the moving join implies equality of the two angular and mixed traces by differentiation of the common boundary data. This proves the $C^2$ matching for the stated smooth branch. Global embedding, the remaining principal curvature and all ordered normal balls still depend on the selected full surface.

## A real two-component change at the failed horizontal section

At a fixed world height $z$ lying strictly on a ray's middle segment, its horizontal position and section tangents have closed expressions:
$$
P(v,z)=A dE+(h+As-z)m,\qquad X=(P,z),\qquad
X_z=(-m,1),\quad X_{vz}=(-m',0),\quad X_{zz}=0.
$$
The exact segment test is $w_1<(z-h-As)/V_z<L-w_2$. Differentiate at $m=0$ with $f$ fixed and decompose the input into components parallel and perpendicular to $E$. There $\cos\chi_1=-s$, $\sin\chi_1=d$, $\delta\chi_1=-E\cdot\delta m$. With $q=h+As-z$ one obtains
$$
\delta P=q\,\delta m-dw'(\chi_1)(E\cdot\delta m)E.
$$
In particular the physical intersection with the fixed horizontal plane can change transversely at a fixed source ray label. Its corresponding radial material coordinate may move. The full trial evaluation compares the original material labels independently. At the uncorrected interior maximum used for the $.12$ obstruction, $q>0$. The radial first derivative is $q-dw'(\chi_1)$ and can be small; the implemented inverse regularizes the two real coefficients separately. A target section draws the radius towards a constant and spreads its angles towards the uncompressed source labels, with a smooth $\sin^2 v$ weight. Preliminary alternatives also use direct radial and tangential slope fields. Every proposed slope is reconstructed by the finite nonlinear two-turn formulas, with the appropriate new $\zeta$ and true endpoints.

The sectional curvature computation uses $T=(X_v,X_z)$, $I=TT^\top$, $n=(X_v\times X_z)/|X_v\times X_z|$, and $b_{11}=n\cdot X_{vv}$, $b_{12}=n\cdot X_{vz}$, $b_{22}=0$. This comparison measures both principal curvatures on the straight portions together with both signs of same-height sphere contact. The common-radius $.4$ comes from the actual fixed exterior circle of diameter four. Separate angles and heights assess the selection. Angular Fourier differentiation on finite samples and the positive clock tests in this implementation give numerical comparisons; the full Cauchy geometry of all parts is measured independently.

## Continuation on the parent material

Take the returned H37 control $q_*$, its actual selected physical base, and its registered frozen coefficients. Each new column is a single periodic Cartesian tensor table for $X_m-X_0$. Set its value and both radial derivatives to zero at each endpoint of the free core, with zero extension on the full original hard strips. The derivative traces at each shared interior radial knot are used in one quintic Hermite polynomial on each side. Each angular section is the same finite odd-grid Fourier polynomial for position and its derivatives. The resulting column is $C^2$ with zero end traces even when its finite interpolation differs from the analytic position. Independent analytic-position comparisons and inverse-angle residuals are recorded. If the parent selected a different nonvertical spatial seed, these columns still add well-defined fields to its exact saved coefficient state.

The optimization holds the complete old $(E,F,G)$ profile fixed while allowing the old disk pose, all old Cartesian variables, the actual new spatial columns, and compact Cartesian fields at the previous independent curvature, signed-ball and metric labels. Actual nonlinear trials include both registration handednesses, all three metric entries, principal curvature, initial diameter, signed moving/static normal partners and the same material chord at multiple phases. Every selected candidate is rebuilt on two grids before acceptance. Another grid measures the retained end state. A pure numerical value divided by a sampled diameter does not certify the continuous ratio. The proof of positive image discrepancy from four distinctive fixed marks also requires the full embedded marked surface and its stated identification conditions.

## A round background for the fixed-profile space step

The round-sphere trace and force estimate is given in [the R940C scalar normal-force result](R940C-a-scalar-normal-force-for-the-full-physical-position-on-the-fixed-material-sphere.md). This application uses the global meridional coordinate $t$ equal to $r$ in the disk, $a+(b-a)y$ on the active annulus, $b+Lv$ on the stationary shoulder, and $2b+L-r$ on the stationary bottom. Thus $\vartheta=\pi t/(2b+L)$ defines a round-sphere chart regular at both poles. On the bridge write $k=\partial_y\vartheta$ and $b_0=k^2dy^2+\sin^2\vartheta\,dp^2$. For the retained target $E,F,G$, direct substitution in the covariant divergence gives
$$
\left(\operatorname{div}_{b_0}g-\tfrac12 d\operatorname{tr}_{b_0}g\right)_y
 =\frac{E'}{2k^2}+\frac{E\cot\vartheta}{k}-\frac{G'}{2\sin^2\vartheta},\qquad
\left(\operatorname{div}_{b_0}g-\tfrac12 d\operatorname{tr}_{b_0}g\right)_p
 =\frac{F'}{k^2}+\frac{F\cot\vartheta}{k}.
$$
Here all primes use the same original radial coordinate. The source differentiates the original named Gram cubature and its radial length floor using the saved two spatial derivatives, then computes
$$
\Delta_{b_0}Y=Y_{yy}/k^2+(\cot\vartheta/k)Y_y+Y_{pp}/\sin^2\vartheta.
$$
The signed residuals are the half trace of $dY^2-g$ and the two components of $\langle\Delta_{b_0}Y,dY\rangle-(\operatorname{div}_{b_0}g-\tfrac12d\operatorname{tr}_{b_0}g)$. They vanish on each unchanged isometric piece. Their simultaneous angular samples on the bridge give a direction on the whole original physical field. With the tilt angle fixed, all remaining position controls are affine. The three residuals are therefore exact quadratics along this finite line; their fixed-weight squared sum is a quartic. The direction tests the endpoints and real internal stationary points before the full-shell checks. The inference from sampled residuals is limited to these finite measurements. The continuous round-background estimate requires the entire support, its actual norm bounds, and the global positive lower metric eigenvalue.
