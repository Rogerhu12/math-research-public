# R864. A harmonic coordinate on the physical shell, its fixed-metric eikonal equation and two marked boundary circles

## 1. A fixed three-dimensional trial and a fixed target

Let the raw annulus $M=[0,1]\times\mathbb S^1$ have labels $(v,s)$ and orientation $dv\wedge ds$. Take the actual spatial immersion $Y:M\to\mathbb R^3$ with its real cap attachments. Its metric $h_{ij}=Y_i\cdot Y_j$ uses all three world components. In R859 the fixed target is $g=m(t)^2dt^2+D(t)^2d\phi^2$ with the R858 binary-source-lift material and its same ten selected parameters. The other 336 columns vary the world. For positive $m,D$ set
$$
 b(t)=\int_0^t m/D,\qquad B=b(1),\qquad R(x)=D(b^{-1}(x)),\qquad g=R(x)^2(dx^2+d\phi^2).
$$
Here $b$ is the conformal radial coordinate. R861 uses the different arclength $\int m$. Both may reuse the same original material rows. R838 and R844 studied harmonic measure for the tensor $g-dZ\otimes dZ$ in reconstructing horizontal position from height. Here the tensor is the metric of the given full spatial trial.

Set $A=\sqrt{\det h}\,h^{-1}$ and solve
$$
 \operatorname{div}(A\nabla x)=0,\qquad x(0,s)=0,\qquad x(1,s)=B.                     \tag{1}
$$
Coordinate integrals against $A$ use $dv\,ds$. Uniform immersion on the compact annulus makes $A$ uniformly elliptic. The periodic Dirichlet energy on $H^1$ with those traces has a unique minimizer. For a $C^1$ metric the solution is $C^{1,\gamma}$ for $0<\gamma<1$ by local and boundary $W^{2,p}$ regularity for Lipschitz coefficients. Its Hopf derivative is positive into the annulus at the inner boundary and out of it at the outer one. The conjugate differential is
$$
 \beta=*_{h}dx=-(A\nabla x)_s\,dv+(A\nabla x)_v\,ds,\qquad d\beta=0.                 \tag{2}
$$
Subscripts on the vector select its components. The period on either increasing-$s$ boundary circle is $2\pi\mu>0$, where $\mu=(2\pi B)^{-1}\int\nabla x^TA\nabla x$. Integrate $\mu^{-1}\beta$ on the universal cover, with one fixed inner anchor, to get $\alpha$. Modulo $2\pi$, $(x,\alpha)$ is a global degree-one cylinder chart. In local oriented isothermal coordinates an interior critical point of a nonconstant harmonic function has strictly negative gradient index. Along both material circles the gradient has positive radial component, hence its winding difference is zero. There are no interior critical points. Properness and a once-covered boundary give one sheet, as in the proof of R838 §1. A raw meridian of this chart can turn in $v$. Injectivity of $Y$ in ambient space remains a separate requirement.

For classical second traces take $h\in C^{1,\gamma}$ for some $\gamma>0$ and regular boundary data. Boundary Schauder estimates give $x,\alpha\in C^{2,\gamma}$. On the R859 mathematical world the central Fourier polynomials, quintic pieces and common two-jets have bounded one-sided third spatial derivatives on their finite pieces. The finite positive outer slope is integrated from a single common source and ends in a power law. All extended logarithmic angular factors in the spatial basis have radial factor $(1-v)^{10}$ with bounded oscillations, whose first three radial derivatives tend to zero at $v=1$. The compact log windows share two jets across both ends. With uniform immersion these supply $h\in C^{1,1}$. Conversion error of a floating evaluator is independently measured. A different $C^2$ world with merely continuous second derivatives must supply the coefficient regularity or the strong traces it uses.

## 2. One scalar metric equation and the complete relative boundary lift

Let $\theta_i(s),\theta_o(s)$ be the oriented raw boundary lifts giving the marked target angles. For R859 they are $s$ and the lift of $\arg(e^{is}-a e^{-3is})$, $a=(3/4)^2/3$, with both designated origins at zero. Assume the true hard speeds match $|Y_s|=R(0)\theta_i'$ and $|Y_s|=R(B)\theta_o'$, with both derivatives positive. On the entire physical annulus compute
$$
 e(v,s)=R(x)^2\,dx^Th^{-1}dx-1.                                                       \tag{3}
$$
An oriented doubly marked isometry to the target pulls its conformal radial coordinate back to (1), by uniqueness, and gives $e=0$. Conversely if $e=0$, then $|dx|_h=1/R(x)$. On each rim the tangential derivative of $x$ vanishes and the normal sign is fixed. Hence $\beta_s=|dx|_h|Y_s|=\theta'_{i,o}$. In particular $\mu=1$, and the complete nonconstant parts of the two boundary angles have been recovered. One constant remains,
$$
 \Delta=\theta_i(0)+\int_{\text{inner }0}^{\text{outer }0}\beta-\theta_o(0).           \tag{4}
$$
Use the same joining curve throughout, or work modulo the period. In the unrestricted relative winding class require $\Delta\in 2\pi\mathbb Z$. A prescribed lift requires its specified integer. With the conjugate anchored to the inner label, (2)–(4) give $h=R(x)^2(dx^2+d\alpha^2)$ with the two correct boundaries. This gives all three entries of the original material metric. If the actual spatial world and its hard labels are equivariant under $(v,s)\mapsto(v,-s)$, uniqueness gives $x_s=0$ at $s=0$, and $h_{vs}=0$ there. Thus (2) has zero integral on this meridian and aligned origins give zero twist. Small imaginary Fourier coefficients or sample-level parity do not establish this fact. The unrestricted solver retains the twist.

For the second jet use the actual hard reference charts $\kappa_i(t,\phi)=(t,\theta_i^{-1}(\phi))$ and $\kappa_o(t,\phi)=(t,\theta_o^{-1}(\phi))$. On each rim assume the metric $H=\kappa^*h$ has the value and the complete first derivatives of $g$. This is a direct check on the two hard physical jets. Express the resulting raw inverse in this reference chart as $\Psi$. It agrees with the identity on the rim, hence on its angular tangent. Its radial derivative is the unique correctly oriented vector of prescribed length perpendicular to that tangent. Its first jet is therefore the identity. For an actual isometry the two Levi-Civita connections transform by
$$
 \partial_{ij}\Psi^a=\Gamma[g]^k_{ij}\partial_k\Psi^a-
      \Gamma[H]^a_{bc}(\Psi)\partial_i\Psi^b\partial_j\Psi^c .
$$
Equality of the two metric first jets gives $\partial_{ij}\Psi^a=0$ on that rim. Composing with the actual hard world gives its prescribed position, two first derivatives and three second derivatives, in particular the double radial trace. Thus the closed world glues $C^2$. Its embedding and reach still require the full spatial tests.

## 3. A formulation that keeps both complete angle lifts

Let $y_0$ be the harmonic angular lift with boundary values $\theta_i,\theta_o$, solving the same operator for its periodic correction to $s$. In relative lift class $k\in\mathbb Z$ the solution is $y_k=y_0+(2\pi k/B)x$, since the outer datum changes by $2\pi k$. Its energy mismatch is
$$
 \mathcal E_k=\tfrac12\int|dy_k-*dx|_h^2\,dA_h
 =\tfrac12\int(\nabla x^TA\nabla x+\nabla y_k^TA\nabla y_k)\,dv\,ds-2\pi B.           \tag{5}
$$
Indeed $\int dx\wedge dy_k=\int_{\partial M}x\,dy_k=2\pi B$. In integrating the periodic form $x\,dy_k$ the two sides of any angular cut cancel. This identity holds for any such pair of boundary lifts, so the two harmonic minimizers separate. Zero energy gives the exact conjugate and both true marked rims in the chosen lift. Thus (3) and (5) also characterize a marked isometry. The energy is a strictly convex quadratic in real $k$, with its minimum at
$$
 k_*=-\frac{B\int\langle dy_0,dx\rangle_h\,dA_h}{2\pi\int|dx|_h^2dA_h}.
$$
Taking the floor and ceiling suffices over all integers. A continuation in one lift keeps $k$ fixed while differentiating. At an integer-selection tie retain both branches. A small integral alone cannot replace a uniform bound on the metric.

For any single finite $C^2$ pair $x_h,y_h$ with the required boundary data, put $a=|dx_h|_h$, $z=R(x_h)^2a^2$, and $\delta=|dy_h-*dx_h|_h/a$. If $a>0$ throughout, $0<x_h<B$ in the interior, since a global minimum or maximum violating this would have an interior critical point. Where $\delta<1$, in an oriented orthonormal frame the matrix of these two covectors is $aI$ plus an error in its second row of length $\delta a$. Its determinant is positive and its singular values lie in $[a(1-\delta),a(1+\delta)]$. Thus the full-domain strict bounds and boundary degree one give a global chart, whether the potentials are harmonic or not. Given true bounds $0<L\le z(1-\delta)^2$ and $z(1+\delta)^2\le U$ everywhere, the complete marked surface $F=Y\circ(x_h,y_h)^{-1}\circ(b,\mathrm{id})$ obeys
$$
 \|g^{-1/2}((dF)^TdF-g)g^{-1/2}\|_2\le \max\{|L^{-1}-1|,\ |U^{-1}-1|\}.             \tag{6}
$$
The reciprocals occur because the singular-value estimate compares the pullback of the target on the raw physical tangent plane. A numerical failure of $\delta<1$ need not imply a critical point for the harmonic coordinate. Positive determinant, both true boundaries and interior containment give a separate direct degree test.

## 4. One factored elliptic operator for every real shape column

A finite realization can preserve both true hard spatial two-jets on every trial. For $x_h$ prescribe at $v=0,1$ the values $0,B$ and respectively $b',b''$ from the fixed target. For $y_h$ prescribe the full actual lifts $\theta_i(s),\theta_o(s)+2\pi k$ and zero first and second radial traces. Hermite interpolation of these boundary data gives two lift functions. The outer lift contains its actual angular function, including $\omega(s)-s$, even when the interior coefficients use finite Fourier modes. Add a periodic $C^2$ basis $u_j(v,s)$ with zero value and first and second radial traces at the two ends. For example, take compact degree-five radial splines on the original knots and both real Fourier parities, retaining the constant mode. Refined clamped spaces can approximate every smooth compactly supported periodic function in $H^1$, hence are dense in $H^1_0$ as their mesh and angular band are refined. No uniform convergence of their second traces follows just from energy convergence.

For each physical quadrature abscissa and its positive weight, form $A$ from the actual three-dimensional $Y_v,Y_s$. For lift $f$ solve
$$
 K_{ij}=\sum w\,du_i^T A\,du_j,\qquad
 K c=-\sum w\,(\nabla u)^T A\,df .
$$
Here the right-hand vector has component $-\sum w\,du_i^TA\,df$. Use the same actual $K$ for the radial lift $x$, the angle lift $y_0$ and, if the relative winding is free, the scalar unit lift $z_1$ with endpoint values $0,1$ and zero first and second radial traces. The finite angle is $y_k=y_0+2\pi k z_1$. The exact continuum identity $z_1=x/B$ need not hold in these clamped finite spaces because the prescribed radial slopes differ. The squared coframe defect at the physical quadrature points is again a quadratic. Its terms use $d z_1$ as actually computed, including the whole numerical cross term with $*dx_h$. The two nearest integers to its real minimizer minimize this discrete problem when the leading coefficient is positive. The condition is checked on the actual rows. Keep the finite quadrature of the signed Jacobian; replacing it by $2\pi B$ can change the finite least-squares comparison if the quadrature is inexact.

Use a linearly independent basis on the measured gradient rows and check positive definiteness, factor residual and conditioning of the sampled $K$. For each true spatial column $\dot Y$,
$$
 \dot h_{ij}=\dot Y_i\cdot Y_j+Y_i\cdot\dot Y_j,\quad
 \dot A=\tfrac12\operatorname{tr}(h^{-1}\dot h)A-\sqrt{\det h}\,h^{-1}\dot h h^{-1},
 \qquad K\dot c=\dot r-\dot Kc .                                                       \tag{7}
$$
The lift response $\dot r$ includes derivatives of its boundary extensions if they genuinely move. For the R859 fixed hard traces, original material and chosen lift the extensions and $B$ are constant across all 336 spatial columns. At fixed raw quadrature points one shared factor supplies all three solutions and their column right-hand sides. In particular
$$
 \dot e=2RR'\dot x\, dx^Th^{-1}dx+
   R^2\{2\,d\dot x^Th^{-1}dx-dx^Th^{-1}\dot h\,h^{-1}dx\}.
$$
The full coframe response differentiates the true $A$ in both components of (2). Edge periods, the path integral (4) and its trace-dependent error are observed at the two real marked rims. Quadrature samples do not certify the continuum period or the between-node extrema.

The physical three Gram rows can be measured directly at every raw location. With $J=x_vy_s-x_sy_v>0$ define
$$
 U=(y_sY_v-y_vY_s)/(J R(x)),\qquad V=(-x_sY_v+x_vY_s)/(J R(x)).
$$
Then the rows at the associated material point are $|U|^2-1,\ U\cdot V,\ |V|^2-1$. Their derivatives there include the changing $R(x)$ and all derivatives of the two finite potentials. For an independent fixed material label $\zeta=(b(t),\phi)$, solve $\Xi(p)=\zeta$ on the correctly lifted chart, where $\Xi=(x_h,y_h)$ and $p=(v,s)$. At a simple preimage,
$$
 p_i=(D\Xi)^{-1}\zeta_i,\qquad
 p_{ij}=(D\Xi)^{-1}\{\zeta_{ij}-D^2\Xi[p_i,p_j]\},\qquad
 \dot p=-(D\Xi)^{-1}\dot\Xi .
$$
The true world derivatives are $F_i=DYp_i$ and $F_{ij}=D^2Y[p_i,p_j]+DYp_{ij}$. Their parameter derivatives include the motion of the evaluation point; if it lies on a knot with unequal third derivatives the two single-sided values are retained. Residual and branch of every finite inverse accompany its observations. The bound (6) is available only once the stated whole-domain conditions and genuine fixed $b,R$ have been enclosed. A fitted clock or radius proxy carries its native approximation error separately, including the finite donor-to-continuous-target debt.

At fixed world and fixed phase any such bijective map preserves the complete image. The actual material motion rotates the active image relative to the same marked stationary shell. Its mixed ordered balls at all relative orientations, global diameter, held geometry and displacement remain physical conditions. The original R858 Gram and curvature exclusions and the R857 valley obstacle remain on their original spatial states. Adjusting only potentials cannot repair an actual failed reach on a given spatial image. The new elliptic and eikonal rows give an alternative to the positive raw-normal-ray graph in R861, including its genuine turn cases. They do not assume a nonzero successful spatial root or transfer physical qualification to a changed spatial state.

For a finite implementation using positive $b_h(t)$ in place of an unevaluated integral, freeze that clock through a particular representation, together with a radius proxy $R_h$ and bounds on genuine $b,B,m,D$. The code compares its on-map lengths in the two target directions by the factors $b_h'R_h(b_h)/m$ and $R_h(b_h)/D$. For an interval containing both factors in $[c,C]$, squared stretches from (6) for the finite reference must be multiplied by lower $c^2$ and upper $C^2$ for the true material. At every independent prescribed material label, use $Y_x b_h'/m$ and $Y_\alpha/D$ directly to measure all three entries. Exact shared endpoint values and two derivatives define one underlying rational-control spline per cell; the actual rounded control arrays carry separate derivative-conversion debits. These bounds address the finite clock construction and sample-to-target transfer. Full floating operations and all physical extrema still require directed enclosure for a continuous certificate.
