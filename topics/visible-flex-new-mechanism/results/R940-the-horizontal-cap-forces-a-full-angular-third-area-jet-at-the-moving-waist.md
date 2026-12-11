# The third area-potential jet at the moving horizontal waist

The [common area potential](./R940-a-shared-area-potential-gives-the-common-metric-and-a-direct-cartesian-hessian-solver-on-the-entire-cap.md) imposes a third-order boundary condition in the horizontal-support class. It can be inserted exactly before solving the interior. Its angular and time dependence must be retained even when the geometric support coefficients use a simple time interpolation.

Let
$$
 X(a,u)=h(a,u)n(a)+h_a(a,u)d(a)+z(u)e_z,\qquad
 \rho(a)=h(a,0)+h_{aa}(a,0).
$$
At the waist assume the actual physical jets
$$
 h_u=0,\qquad
 h_{uu}=-K_0D^2\rho,\qquad
 z=0,\quad z'=D>0,\quad z''=0.
$$
These are precisely the prescribed mirror-waist jets of the full horizontal-support sphere. Let $C$ be its arclength period divided by $2\pi$. If
$$
 \nabla^2 f=\tfrac12W'(f)g,\qquad
 f=0,\quad f_u=CD,\quad f_a=0
$$
at the waist, with $W'(0)=0$ and $W''(0)=-2K_0$, then
$$
 \boxed{f_{uuu}(a,0)=Cz'''(0)+CD^3(K_0^2\rho(a)^2-K_0).}
$$
For the actual height $z(u)=H\sin(\ell u)$, $\ell=\pi/2$ and $D=H\ell$, this becomes
$$
 f_{uuu}(a,0)=CD^3(K_0^2\rho(a)^2-K_0)-CD\ell^2.
$$

## Derivation in the actual surface coordinates

At $u=0$,
$$
 g_{aa}=\rho^2,\qquad g_{au}=0,\qquad g_{uu}=D^2.
$$
The nonzero derivatives needed in differentiating $\Gamma^u_{uu}$ are
$$
 \partial_u g_{au}=-K_0D^2\rho\rho_a,\qquad
 \partial_{uu}g_{uu}
 =2K_0^2D^4(\rho^2+\rho_a^2)+2Dz'''(0).
$$
In particular,
$$
 \partial_u g^{ua}=K_0\rho_a/\rho,\qquad
 \partial_u\Gamma^u_{uu}=K_0^2D^2\rho^2+z'''(0)/D.
$$
The two $\rho_a^2$ terms cancel in the Christoffel expression. The waist Hessian equations give $f_{uu}=f_{au}=0$. Differentiate the $uu$ equation once in $u$. The terms containing $f_a$, $f_{au}$ and $f_{uu}$ vanish at the waist, leaving
$$
 f_{uuu}
 =CD\,\partial_u\Gamma^u_{uu}
       +\tfrac12W''(0)\,CD\,D^2,
$$
which is the displayed identity.

This calculation uses actual spatial derivatives and the necessary covariant equation. It does not assume that the raw horizontal height is a fixed material coordinate. The scalar coordinates reconstructed from $f$ vary with time.

## Angular and temporal content

The moving analytic radius $\rho_t$ contains frequencies through $20$ and is affine in $t$. Its square contains frequencies through $40$ and a quadratic dependence on $t$. Therefore a scalar third jet that is merely affine in time, or omits those angular coefficients, cannot satisfy this boundary identity exactly for the prescribed moving waist. This is a restriction of that trial space. It is removed by adding the known third jet to the scalar baseline and by allowing independent scalar time controls.

The regular pole baseline already has
$$
 f=A-\tfrac12P^2\ell^2(1-u)^2+O((1-u)^4).
$$
Its current third derivative at the waist is
$$
 120A-60CD-12P^2\ell^2.
$$
Set
$$
 q(u)=\frac{u^3(1-u)^5}{6}.
$$
This has $q'''(0)=1$, zero first two waist jets, and a fifth-order zero at the pole. Adding
$$
 q(u)\bigl(f_{uuu}^{\rm required}(a,0)
               -120A+60CD+12P^2\ell^2\bigr)
$$
therefore enforces the new identity while leaving both prescribed endpoint two-jets and the corrected cubic pole jet intact. The new free scalar radial splines vanish through order three at both ends. The whole physical support remains free in its original basis.

## The full physical calculation being continued

The first horizontal-support area calculation used the actual previously certified closed sphere as its input. Its [script](../scripts/r940_solve_the_common_area_potential_directly_on_the_full_horizontally_convex_moving_sphere.py) and [parameters](../computations/20261211-horizontal-physical-support-and-one-regular-area-potential.json) for run 48720136658 completed both physical solves. The common area changed from $1.84764817621$ to $1.90881446503$. The final independent nine-clock check found normalized Hessian residual at most $0.405295310910$, norm defect divided by $C^2$ at most $0.0753297596981$, focal quantity at most $0.997658322808$, and normal-height derivative quantity at most $0.993653621223$. Its initial enclosing radius was $1.494836924991$, so these sampled values do not satisfy the diameter-scaled reach and material-displacement requirements together. They are not transferred from the older certified geometry.

The complete output \`support-potential-1.npz\` has SHA-256 \`5b4bb76625aa3556c1331ad8f65ec4a438accef6d7b8d07c28facf975d018ebc\`. The two directional Jacobian checks gave relative discrepancies $5.45\,10^{-10}$ and $1.24\,10^{-8}$ at the documented finite-difference step.

The continuation uses this exact output. It raises the free scalar cosine basis through frequency $40$, inserts the full required third jet, and uses scalar control times $0,1/2,1$. The actual physical support still uses its two endpoint fields. The common profile and total area remain shared. Increased geometric penalties use $R=0.2981$ and initial enclosing radius target $1.4895$. These are search parameters, and the returned physical fields will require fresh whole-domain checks.

The source and parameter files are [the full boundary-jet solver](../scripts/r940_enforce_the_actual_waist_third_area_jet_and_free_the_scalar_time_coefficients.py) and [its complete continuation parameters](../computations/20261211-exact-waist-third-area-jet-with-three-scalar-time-controls.json). The baseline also retains the exact common pole curvature $H^2/P^4$. This establishes the necessary boundary representation and its implemented continuation. The complete Hessian system has not yet been solved to the required accuracy.
