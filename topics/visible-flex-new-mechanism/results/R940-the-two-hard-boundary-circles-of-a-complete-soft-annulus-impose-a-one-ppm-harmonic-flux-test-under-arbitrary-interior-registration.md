# An entire soft annulus with fixed material rim labels has a two-boundary harmonic test independent of the latitude registration

Let the unknown carrier have a smooth annulus $A$ between a genuine rotational shoulder and a genuine rotational polar piece. The circle coordinate on each boundary is fixed by the corresponding material hard piece, up to a constant rotation and a common choice of angular direction. Write $\Lambda_g(f,h)=\int_A du_f\cdot du_h\,dA_g$, where $u_f,u_h$ are the harmonic extensions of the two boundary traces. This pairing includes both boundary components. Its use does not identify any of the interior material rows with a rotational parallel.

For a metric agreeing with a rotational metric on the whole annulus there are conformal coordinates $(t,\phi)\in[0,\ell]\times(\mathbb R/2\pi\mathbb Z)$ with
$$
 g=\omega(t)^2(dt^2+d\phi^2).
$$
In those coordinates the Dirichlet pairing is precisely that of the flat cylinder. In particular every pair of distinct absolute Fourier frequencies of the two hard boundary labels is orthogonal, even when the data are prescribed on opposite sides. For a real sine or cosine mode $m>0$, a diagonal boundary energy for unit amplitude equals $\pi m\coth(m\ell)$. The magnitude of the mixed bilinear coefficient for the coherent choice of phase on the two boundaries equals $\pi m/\sinh(m\ell)$, with a negative sign in the co-phased cosine or sine pairing. A relative angular phase rotates this real two-dimensional mixed block by $m$ times that phase. The conductance of the constant boundary voltage $(0,1)$ is $2\pi/\ell$. These follow by solving $u_{tt}-m^2u=0$ for each frequency. The interior conformal factor $\omega$ cancels from the energy.

## Exact one-ppm gate

Suppose an arbitrary interior identification preserving the stated hard rim parameterizations makes $(1-\epsilon)\hat g\le g\le(1+\epsilon)\hat g$, where $\hat g$ is rotational in compatible coordinates. In two dimensions the energy matrix $\sqrt{\det g}\,g^{-1}$ is within the multiplicative factors $k^{\pm1}$ of the corresponding matrix for $\hat g$, where $k=\sqrt{(1+\epsilon)/(1-\epsilon)}$. This follows by diagonalizing $g$ relative to $\hat g$ at each point. Dirichlet minimization over all extensions of the same traces then gives
$$
 k^{-1}\Lambda_{\hat g}\preceq\Lambda_g\preceq k\Lambda_{\hat g}.
$$
If $\Lambda_{\hat g}(f,h)=0$ and both physical energies are positive, rescale $h$ so its $\Lambda_g$ norm equals that of $f$. The ideal energies of $f+h$ and $f-h$ coincide. Their physical energies can therefore differ by a factor at most $k^2$. Writing out those two energies proves
$$
 \frac{|\Lambda_g(f,h)|}
 {\sqrt{\Lambda_g(f,f)\Lambda_g(h,h)}}\ \le\
 \frac{k^2-1}{k^2+1}=\epsilon .
$$
This applies in particular to distinct angular frequencies for $\epsilon=10^{-6}$. A directed violation excludes the tested physical annulus under all compatible interior registrations. A finite-element value is a mesh diagnostic until its continuum energy error has been enclosed.

## Intrinsic coordinate and remaining shape equation

Let $u$ be the harmonic measure with values 0 and 1 on the respective hard boundaries, and $c=\Lambda_g(u|_{\partial A},u|_{\partial A})$. Then $t=(2\pi/c)u$ has conjugate differential $d\phi=*dt$ of period $2\pi$ with consistent boundary orientation. The Hopf boundary lemma gives a nonzero normal derivative on both boundaries. Every interior critical point of a nonconstant harmonic function has strictly negative index in a local isothermal chart, as seen from the first nonzero term of its holomorphic harmonic conjugate. The sum of the indices is zero: in a smooth planar annulus representation the gradient is transverse to each boundary and the two oriented boundary winding numbers cancel. Thus no critical point occurs. The resulting proper local coordinate map to the cylinder has degree one on a boundary circle by the normalization of the flux, and is a global diffeomorphism. It is unique up to angular constant, and the actual metric is
$$
 g=|\nabla t|_g^{-2}(dt^2+d\phi^2).
$$
Azimuthal invariance for this physical shape requires the actual $|\nabla t|_g$ to be constant along every full level loop. Its angular boundary traces must agree with the prescribed labels, the normal fluxes per unit of those labels must be uniform, and the conformal modulus must match the constants allowed by the two hard metrics. Conversely, if the boundary coordinate matches, the level density is constant on each loop, and the conformal expressions have the required regular two-sided joins to those hard pieces, the rotations in $\phi$ extend the same intrinsic circle action across the annulus. At any regular level, if the physical densities range from $a>0$ to $b$, the radial density $(a+b)/2$ minimizes the largest relative pointwise error, with optimal value $(b-a)/(b+a)$. Thus the genuine harmonic-level spread supplies the missing pointwise shape diagnostic after boundary welding. Boundary energy information alone cannot test an arbitrary interior conformal factor.

For a genuine infinitesimal change of an embedded triangulated annulus, or in smooth form for a smooth shape variation, the derivative of the boundary pairing needs no derivative of the two recomputed harmonic functions. The harmonic first-variation terms vanish for fixed material Dirichlet data. Its covariant form is
$$
 \delta\Lambda_g(f,h)=\int_A\delta(\sqrt{\det g}\,g^{ij})\ \partial_i u_f\partial_j u_h\,d^2x .
$$
For a compactly supported normal shape velocity $wN$ with $II_{ij}=N\cdot X_{ij}$, one has $\delta g=-2wII$, so the same derivative reduces to $2\int_A w\,II^0(\nabla u_f,\nabla u_h)\,dA_g$ with $II^0=II-(\operatorname{tr}_g II)g/2$. A compactly supported tangential reparameterization has zero pairing derivative. On an actual spatial triangle let $a,b$ denote the two constant physical gradients and $\eta$ a local nodal hat. Its vector contribution to the gradient of the pairing is $|T|[(a\cdot b)\nabla\eta-(a\cdot\nabla\eta)b-(b\cdot\nabla\eta)a]$. This formula gives a nonlocal physical shape load after a single harmonic factorization. The [whole physical implementation](../scripts/r940_measure_the_true_two_boundary_harmonic_response_and_its_physical_shape_derivative_on_the_complete_joined_soft_annulus.py) uses the [fixed matched spindle and saddle reference](R940-the-fixed-equal-meridian-sphere-with-two-entire-saddle-shoulders-and-two-spindle-caps-has-a-continuous-tube-through-the-whole-moving-panel-family.md), reflects the two mirror meridians, and prices even cosine modes of both full hard boundary circles.

## The registered soft annulus on three meshes

The lower voltage constant and the lower hard Fourier mode $\cos(2\sigma s)$ had the largest normalized off-frequency pairing on all three physical meshes. Upper and lower here denote the polar and saddle ends of one upper-hemisphere soft annulus. The last column measures the spread of $-2\log|\nabla t|$ on 39 physical isopotentials.

| Quarter vertices | Quarter triangles | Full conductance | Cylinder length | Normalized pairing | Largest sampled level range |
|---:|---:|---:|---:|---:|---:|
| 4,097 | 7,680 | 2.47284624 | 2.54087181 | $-.07571426$ | 2.64233 |
| 15,840 | 30,656 | 2.45704451 | 2.55721265 | $-.07260407$ | 1.72619 |
| 62,270 | 122,496 | 2.44666751 | 2.56805850 | $-.07136288$ | 1.23246 |

The finest normalized boundary flux per unit of hard material angle ranged from $.6953797$ to $1.1516349$. The maximum length-weighted within-level logarithmic density standard deviation was $.372865$. The shape gradient of the stated correlation has force and torque sums below $1.6\cdot10^{-15}$. On the intermediate grid its contraction with the specified normal deformation was $.0372165560864$, compared with $.0372165560149$ from two independently re-solved shape perturbations of amplitude $8\cdot10^{-6}$. The material row and angular indices, complete potentials, boundary reactions, per-level measures and physical gradient are stored for each mesh. These are finite physical responses; the one-ppm inequality above has not been converted into a continuum exclusion using these estimates. [All three complete harmonic fields and physical shape gradient](https://github.com/Rogerhu12/math-research-public/actions/runs/47868531696/artifacts/16080628115)

## An orientation-preserving weld of both complete prescribed two-jets

Use the exact soft-annulus isothermal coordinates $(t,\phi)$ above with $t=0,\ell$ at its two rim circles. For this smooth welding statement assume the boundary angular changes are $C^4$ increasing lifts $B_i(\phi)=\phi+\text{periodic part}$. Add a constant to the final latitude as needed. In a smooth mirror quarter, $\phi$ is obtained by a second linear harmonic solve: prescribe $0,\pi/2$ on the two mirror meridians and homogeneous Neumann data on both hard circles. Reflection and the flux normalization identify it with the conjugate of $t$.

At a rim put $\Delta=t-t_i$. To match the prescribed hard spatial two-jets of the isothermal coordinates it suffices to give the soft chart change $(T,\Phi)$ the boundary derivatives of
$$
T=T_i+B_i'(\phi)\Delta+O(\Delta^3),\qquad
\Phi=B_i(\phi)-\tfrac12B_i''(\phi)\Delta^2+O(\Delta^3).
$$
The conformality of the two coordinate frames on the common tangent plane gives the required first jet from the boundary tangential derivative. Tangential derivatives of the common first jet then give the tangential and mixed covariant Hessian components; the physical Levi-Civita connection agrees on both sides. The traces of both remaining Hessians agree because each hard coordinate is harmonic and the displayed second jets have flat-cylinder Laplacian zero on the boundary. This gives equality of the normal-normal second derivatives in the physical chart as well.

Here is a global construction with these exact endpoint jets. Let $S$ be an increasing smooth step, zero and one at the ends with its first two derivatives zero. Form the increasing angular lift $(1-S(t/\ell))B_0+S(t/\ell)B_1$. Add to it $-\frac12(t-t_i)^2\beta_i(t)B_i''(\phi)$ at each end, where $\beta_i=1$ at its rim and vanishes outside a narrow end collar. Their supports can be chosen disjoint and satisfy $\frac12\|\beta_i(t)(t-t_i)^2\|_\infty\,\|B_i'''\|_\infty<\frac12\min_{j,\phi}B_j'$. The resulting $\Phi$ remains strictly increasing in $\phi$ and has the stated angular two-jets.

In independent coordinates $(t,\Phi)$ set $b_i=B_i'\circ B_i^{-1}$. Choose disjoint nonnegative end weights $w_i(t)$ at most one and equal to one at each respective endpoint with vanishing first derivative there. Write $I_i(t)=\int_0^t w_i(s)\,ds$ and $a_i=I_i(\ell)$. For any chosen positive total latitude span $L_*$ choose the supports small enough that $a_0\max b_0+a_1\max b_1<L_*$. Put
$$
c(\Phi)=\frac{L_*-a_0b_0(\Phi)-a_1b_1(\Phi)}{\ell-a_0-a_1},\qquad
T=T_0+c(\Phi)(t-I_0-I_1)+b_0(\Phi)I_0+b_1(\Phi)I_1 .
$$
Then $\partial_t T$ at fixed $\Phi$ is a positive convex combination of $c,b_0,b_1$. The boundary values are $T_0,T_0+L_*$ and its first and second derivatives are exactly those above. The composition of the two cylinder coordinate changes is a global diffeomorphism, and the two actual hard isothermal charts now extend it to a $C^2$ chart over the whole joined sphere using the usual regular Cartesian pole coordinates. Its distortion in the interior is a separate physical quantity, to be measured by both eigenvalues. [Complete physical voltage, conjugate-angle and weld evaluation](../scripts/r940_register_the_complete_physical_soft_annulus_by_conjugate_harmonic_coordinates_and_weld_the_two_hard_circle_labels.py)

### Actual registration of both boundary labels

The same closed physical sphere was kept throughout. The full angular Fourier data on the two boundaries kept their original material labels. The conjugate equation used Dirichlet data $0,\pi/2$ on the two reflection axes and natural Neumann data on both circular interfaces. Three nested quarter-annulus meshes gave the following results. The last column uses a single freely chosen scalar density on each of 64 latitude intervals and both physical triangle eigenvalues.

| Quarter vertices | Isothermal height | Reversed quarter triangles after welding | Peak absolute log eigenvalue after density fitting |
| ---: | ---: | ---: | ---: |
| 4,097 | 2.540872 | 12 | 2.597384 |
| 15,840 | 2.557213 | 6 | 0.972602 |
| 62,270 | 2.568059 | 0 | 0.689648 |

At the finest resolution the weld registered every measured boundary angle within $6.7\cdot10^{-16}$ and had sampled Jacobian at least $0.75368$. Its complete sphere chart has 540,930 vertices and 1,081,856 positively oriented triangles, including the two physical pole fans. The smallest orientation determinant is $5.45286\cdot10^{-11}$. The polar stereographic scale after welding is $12.0269937413$. The finest pre-weld and post-weld maximum log anisotropy values are $0.85025$ and $0.80628$. The measured common-metric error remains far above one part per million. The artifact supplies the physical vertex correspondence, both quarter-annulus coordinate fields, the welding Jacobian, and the measured latitude eigenvalue tables. The finite element coordinate derivatives and the binned density require independent continuum control. [Three refinements and the complete sphere chart](https://github.com/Rogerhu12/math-research-public/actions/runs/47870343250/artifacts/16080889556)

### A differentiable registration with fixed core metrics

A compactly supported ambient partition fits the harmonic vertex map on the retained physical surface. Each patch uses an actual quadratic polynomial in three world coordinates. Its derivatives, the derivatives of its weights, and the final sphere normalization were composed with all six native material fields. The lower splice uses the Jacobi solution on the negative shoulder. At the pole an inverse of the true spindle horizontal projection recovers its stereographic plane coordinates. The latter branch agrees with the independently stored hard six-jets through $1.7\cdot10^{-16}$. The radial density is now the exponential of one cubic spline of the logarithmic spherical latitude on the soft region, with its value and first two derivatives fixed by the analytic cores at $.3943410875663$ and $2.9334407045686$.

| Physical support radius | Minimum oriented differential per physical area | Peak absolute log eigenvalue with the smooth density |
| ---: | ---: | ---: |
| .24 | .0209680 | .617185 |
| .34 | .0209928 | .620535 |
| .46 | .0210934 | .621073 |

All three registrations gave positive derivative orientation at every evaluated ring station and positive orientation on all 1,081,856 spherical triangles. The selected radius $.24$ retains 13,040 physical polynomial patches, both regular pole jets, the full $2113\times256$ six-jet field, the spline and both hard masks. The maximum marked vertex displacement from its harmonic P1 target is $.00038150$. The two hard-core metric errors are below $3\cdot10^{-14}$. These diagnostics check the differentiated physical map at the material stations. Continuous bounds between stations and a whole-metric error below one part per million remain open. [Physical map, scalar density, true derivatives and independent checks](https://github.com/Rogerhu12/math-research-public/actions/runs/47873922007/artifacts/16085160428) · [Local physical control of the labelled boundary fluxes](R940-the-complete-physical-soft-annulus-can-adjust-any-finite-set-of-even-boundary-flux-modes-by-smooth-changes-in-one-real-meridian-neighbourhood.md)
