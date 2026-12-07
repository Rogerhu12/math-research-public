# A joint physical and spherical-coordinate equation for one complete rotational metric

**Status: proved algebraic reduction and exact differential.** This result specifies
a complete sphere equation with a fixed physical flat collar and a free soft
shape. It does not assert that the current static carrier solves the equation,
or that the ensuing numerical method converges.

## Complete equation and the fixed flat collar

Let $M$ be a smooth sphere. Let $F:M\to\mathbb R^3$ be a physical immersion
and let $Y:M\to\mathbb R^3\setminus\{0\}$. Put
$$
 q=Y/|Y|,\qquad h_a(z)=h_0(z)+m(z)\sum_{j=0}^{N-1}a_j P_{2j}(z).
$$
The $P_k$ are Legendre polynomials. The smooth even function $m$ is zero
on a fixed interval $[-z_0,z_0]$. The smooth even $h_0$ agrees there with
$$
 -2\log\sigma-\log(1-z^2),\qquad \sigma=2\pi/P,
$$
and is constant near $z=\pm1$. Thus
$$
 g_a=e^{h_a(z)}g_{\mathbb S^2}
$$
is an actual smooth positive metric on the entire sphere, including its poles,
for every finite coefficient vector $a$. The freedom in $a$ is allowed
during construction; a claimed final solution must fix $a$, all other
parameters and its time interval before the requested refinement test.

Consider a genuine flat cylinder with material coordinates
$s\in\mathbb R/P\mathbb Z$, $|v|\le v_0$, whose physical metric is
$ds^2+dv^2$. On this fixed open band set
$$
 q_0(s,v)=(\operatorname{sech}(\sigma v)\cos(\sigma s),
          \tanh(\sigma v),
          \operatorname{sech}(\sigma v)\sin(\sigma s)).
$$
A direct differentiation gives
$$
 q_0^*g_{\mathbb S^2}
  =\sigma^2\operatorname{sech}^2(\sigma v)(ds^2+dv^2).
$$
Choose $z_0=\tanh(\sigma v_0)$. Then $q_0^*g_a=ds^2+dv^2$ on the entire
fixed band, for every $a$. This equality is an analytic identity. It is not
a polynomial fit to a flat metric, which would unnecessarily exclude an
exact open flat collar.

Write $F=F_0+bU$ and $Y=q_0+bV$, with an appropriate smooth extension of
$q_0$ off the band and a fixed material mask $b$ whose value and first two
derivatives vanish on the hard band. The physical and coordinate changes
therefore preserve the actual hard two-jets. The complete target equation is
$$
 (DF)^TDF=e^{h_a(q_y)}(Dq)^TDq. \tag{1}
$$
It has three scalar equations at every point of the complete material sphere.
The physical field $U$, coordinate field $V$ and radial coefficients $a$
are distinct unknowns. Moving a coordinate cannot by itself repair a
physical curvature or normal-ball failure.

If $F$ is an embedding, $q$ is a global diffeomorphism and (1) holds,
rotations about the target $y$-axis pull back to actual intrinsic
isometries of $F^*e$. Conversely, any exact rotational-metric representation
in this class satisfies (1). Global positivity, degree and injectivity of
$q$, as well as the physical embedding and reach, remain necessary checks.
A finite positive Jacobian sample alone proves none of those global facts.

## Exact normalization derivative

Use any genuine local material coordinates, and subscripts $i,j\in\{1,2\}$.
Let $r=|Y|$, $q=Y/r$, $A=I-qq^T$ and
$\alpha_i=q\cdot Y_i$. Then
$$
 q_i=AY_i/r,\qquad
 q_{ij}=AY_{ij}/r-(\alpha_iq_j+\alpha_jq_i)/r
                    -q(q_i\cdot q_j). \tag{2}
$$
These are the true first and second derivatives of the one physical
coordinate map; no independently fitted derivative arrays are used.

For an arbitrary variation,
$$
 \dot r=q\cdot\dot Y,\quad \dot q=A\dot Y/r,\quad
 \dot\alpha_i=\dot q\cdot Y_i+q\cdot\dot Y_i,
$$
$$
 \dot q_i=(\dot Y_i-\alpha_i\dot q-q\dot\alpha_i-q_i\dot r)/r. \tag{3}
$$
For loads $L_0,L_1,L_2$ on $q,q_1,q_2$, define
$$
 \widehat L_q=L_0-\sum_i
       [\alpha_iL_i+Y_i(q\cdot L_i)]/r,\qquad
 \widehat L_r=-\sum_i(q_i\cdot L_i)/r.
$$
The exact transpose of (3) is
$$
 L_Y=A\widehat L_q/r+q\widehat L_r,\qquad
 L_{Y_i}=AL_i/r. \tag{4}
$$
Equations (3)--(4) follow by collecting the coefficients of the independent
variations $\dot Y,\dot Y_i$; hence their pairing identity is exact.

## Radial metric derivative and the current normalization

Let $T_i=e^{h_a(q_y)/2}q_i$, so the target metric is $T^TT$. Write
$D_j(z)=m(z)P_{2j}(z)$. The actual variation is
$$
 \dot h=h_a'(q_y)\dot q_y+\sum_jD_j(q_y)\dot a_j,\qquad
 \dot T_i=e^{h/2}(\dot q_i+\tfrac12\dot h\,q_i). \tag{5}
$$
Given loads $K_i$ on $T_i$, the corresponding contributions are
$$
 L_{q_i}=e^{h/2}K_i,\qquad
 L_h=\tfrac12\sum_iK_i\cdot T_i,\qquad
 L_{q_y}\mathrel{+}=L_hh_a'(q_y),\qquad
 L_{a_j}=\sum_{\text{samples}}L_hD_j(q_y). \tag{6}
$$
Composition with (4) gives the full physical-coordinate-radial transpose.

For numerical scaling, use the previously proved current-mean common-metric
residual on the pair of metrics $G=(DF)^TDF$ and $H=T^TT$:
$$
 M=(G+H)/2,\qquad
 B_G=M^{-1/2}GM^{-1/2}-I,\quad
 B_H=M^{-1/2}HM^{-1/2}-I.
$$
The pair vanishes exactly when (1) holds. Both the physical metric, the
coordinate-dependent target and the derivative of $M^{-1/2}$ are included.
Freezing $M$ during differentiation would give a different, incomplete
Jacobian. Composing its established derivative and adjoint with (3)--(6)
proves the implemented rectangular operator and transpose.

## Scope and physical use

The implementation is
`scripts/r940_joint_physical_shape_sphere_coordinates_and_flat_collar_rotational_metric.py`.
It uses the already recorded current-mean metric source blob
**35bdf9c7828fa19cd4d90fcf167ff298e7a067cb**. It defines a smooth even radial
density, exact normalized spherical six-jets, the complete derivative,
transpose, and a nonzero directional audit. This statement is the algebraic
proof; the numerical audit is a separate implementation check.

In the present carrier one may set $v_0=1.08$. The actual concave component
has support radius 1.04, leaving an open hard collar. Both macroscopic
material marks lie on $v=0$; no mark requires retaining the old negative
curvature shoulder as fixed data. A completed solution of (1) would still
need the genuine rigid-seat insertion, the whole-time geometric tube,
both congruence amplitude checks and the fixed-target refinement. These
obligations are not removed by reducing the many-time metric problem to
one complete static sphere.


## Fixing the material metric during refinement

There are two different spheres in the computational notation. The saved
physical reference is an auxiliary parameter domain $M_{\rm ref}$. The final
material domain for the rotational carrier can and will be the **fixed
standard sphere** $M_*=\mathbb S^2$. Once a coefficient vector $a_*$ has been
chosen, fix
$$
g_*=e^{h_{a_*}(z)}g_{\mathbb S^2}.
$$
For every candidate pair $(F,q)$ with a genuine global diffeomorphism $q$,
the physical embedding on this same material surface is
$$
\widetilde F=F\circ q^{-1}:M_*\longrightarrow\mathbb R^3.
$$
Equation (1) is exactly $\widetilde F^*e=g_*$. If its quadratic-form error
relative to $q^*g_*$ is at most $\varepsilon$ everywhere, pullback by $q^{-1}$
gives the same relative bound for $\widetilde F^*e$ against the one fixed
$g_*$. This is invariance of a quadratic-form inequality under an invertible
linear change of tangent coordinates.

Consequently the numerical coefficients of $q$ may continue to change when
the physical and coordinate approximation spaces are refined, while the
material metric $g_*$ remains fixed. The radial coefficients $a_*$, their
cutoffs, period, hard collar, inserted component and motion interval must
remain fixed in that refinement experiment. Continuing to refit $a$ and
calling the resulting smaller residual a fixed-metric convergence sequence
would not establish the required claim.

The hard map $q_0(s,v)$ is identical for every candidate. Thus hard material
marks, the component's material domain and the $4.00$ arclength clock
correspond to exactly the same points and rotations of $M_*$. The moving
carrier is $\widetilde F\circ R_\theta$ with
$\theta=\sigma t\,4.00$. Replacing the one fixed material subdomain by the
actual inward panel defines its metric from the one initial panel; on its
open boundary collar this agrees exactly with $g_*$. That produces a fixed
metric on the complete decorated material sphere whenever the carrier
equation is solved. The physical tube and noncongruence obligations remain
as stated above.
