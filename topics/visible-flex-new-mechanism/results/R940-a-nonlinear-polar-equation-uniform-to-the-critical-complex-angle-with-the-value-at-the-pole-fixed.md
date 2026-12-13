# A nonlinear polar equation uniform to the critical complex angle with the value at the pole fixed

**Proved, local result.** We solve an interior problem for the positive-curvature part of the [closed Airy sphere](R940-the-closed-Airy-sphere-admits-a-common-static-right-inverse-of-single-exponential-phase-cost.md), with an angular translation of a static nonrotational metric change. The estimates hold on the **closed** complex strip of half width $s_*=\tfrac12\log(1/\mu)$ from the [two-row cost estimate](R940-the-two-phase-inverse-at-the-anisotropic-pole-costs-only-a-polynomial-beyond-its-geometric-factor.md). The full second form at the center is prescribed. The metric change has modes on shrinking annuli and need not have any fixed exponential angular decay. In particular their support scales may be taken to be those used for (1) of the cost estimate, increasing its fixed power if necessary.

To work with a prescribed center, we allow an unknown constant at infinity in a local equation extended to the plane. This constant and all the outputs on exterior annuli are regular on the closed strip. Phase differentiation there costs an angular derivative of the static input. The local unknown in the interior is only estimated with one scaled spatial derivative at this stage. Differentiating the complex coordinate coefficients at the center repeatedly is not required. Joining this map to an exterior problem, imposing its two constants and solving the global scalar rows are additional steps.

## Coordinates and loads

Use geodesic Cartesian coordinates $x$, centered at the pole, and principal axes with second form
$$
       A=\operatorname{diag}(\lambda_1,\lambda_2),\qquad
       \lambda_1>\lambda_2>0,\qquad
       \mu=(\sqrt{\lambda_1}-\sqrt{\lambda_2})/
                              (\sqrt{\lambda_1}+\sqrt{\lambda_2}).
$$
Fix this $A$ throughout. Let $x=R X$ with $R$ sufficiently small and fixed. Write $\rho=|X|$, $Z=X_1+i X_2$, with $\theta$ the angular variable. Tensor entries use the **original Cartesian indices**, also when evaluated at changed arguments. The known rotational metric $g$ and curvature have the expansions (1) of the [local pole proof](R940-a-single-exponential-price-for-two-phase-rows-at-a-pole-with-fractional-radial-curvature.md). In particular $\det A=K(0)$. The two unknowns $U=(B_{11},B_{12})$ of the positive second form determine $B_{22}$ by Gauss, using the changed metric. We use $U_*$ for the first two entries of $A$. The two Codazzi equations at scale $R$ have the form
$$
                     \mathcal D U=F(X,U,\nabla U),                      \tag{1}
$$
as in (2) of the cost estimate. The constant operator $\mathcal D$ freezes the principal coefficients at $A$. It consists after constant changes of the two operators $\partial_{\bar Z}-\mu\partial_Z,\ \partial_Z-\mu\partial_{\bar Z}$. The right side includes the scale factor $R$ on sources involving the metric connection and the physical derivative of the curvature. All direct metric changes are included there.

Take real translations at first. The metric change in the moving angle is
$$
              \sum_{m\in\mathbb Z} h_m(\rho)e^{2im(\theta-\tau)}\,dr^2,
                  \qquad r=R\rho .                                      \tag{2}
$$
The profiles are supported in $\rho<1/4$. They may be taken smooth with support in the punctured disk separately for each $m$. Put $n_m=1+|m|$. For fixed constants $D_0,P$ require
$$
 \rho\le D_0 n_m^{-P}\ \text{on the support},\qquad
 \|h\|_j=\sum_m n_m^{j+5}\max_{0\le a\le 5}
                  \sup_\rho \rho^{-6}|(\rho\partial_\rho)^a h_m(\rho)|.
                                                                         \tag{3}
$$
The low norm $\|h\|_0$ must be small at the fixed $R$. There is no upper bound on the higher norms. A finite number of arbitrary smooth compactly supported modes can always be included by increasing $D_0$. A profile normalized at radius comparable to $n_m^{-P}$ costs a fixed polynomial in $n_m$ in (3) besides its amplitude and the phase factor $n_m^j$, if its scaled radial derivatives are bounded by the same amplitude. The angular and radial formula here describes the **static material** data, prior to translation. The scalar $dr^2$ is invariant under the angular translation. Real profiles obey conjugation symmetry.

On $0<\rho<4$ let $\mathcal C_a^k$ denote the norm of a field given by the supremum over scaled annuli of its $C^{k,1/4}$ norm on a unit annulus divided by the scaling radius to power $a$. On annuli bounded away from zero one uses ordinary local norms up to the outer circle, or extends the fields to a slightly larger disk. For sources we use compact support in $\rho\le 7/2$. Fix a smooth radial cutoff $\chi$ equal to one through $\rho=3/2$ and supported in $\rho<3$. For a source $E$ supported in $1\le\rho\le7/2$, small in $\mathcal C^0_{1/2}$, consider the equation
$$
 \mathcal D U=\chi F(X,U,\nabla U)+E,\qquad U(0)=U_*,
                \qquad U(\infty)=U_*+C.                                \tag{4}
$$
Only the constant $C$ is unknown at infinity, and the nonlinear part is used only on the support of $\chi$. The equation uses $g$ plus (2). We take the natural half-turn class, even entries $U$ and odd sources $E$ in these Cartesian components.

There is a unique solution near $U_*$ with small $\|U-U_*\|_{\mathcal C^1_1}$ in the disk and bounded on the plane. Its outputs consisting of $C$ and the restriction to $1\le\rho\le 7/2$ extend holomorphically to $|\operatorname{Im}\tau|<s_*$ and continuously to both edges, uniformly with all input differentials on smaller balls. For fixed $E$ these are $\pi$-periodic in $\tau$. Exterior spatial norms in this assertion may be taken in $C^{1,1/4}$ including the boundary circles of the annulus. When $E$ is also given with higher spatial derivatives the outputs have the corresponding interior regularity by (1) on strictly exterior subannuli. The precise rule for differentiating in phase is given below.

## Angle change approaching the edge at the center

Choose a smooth function $0\le f(\rho)<1$ for $\rho>0$, equal to zero for $\rho\ge 3/4$, equal to $1-c_0\rho^\gamma$ near zero, and satisfying
$$
           |\rho f'|\le\gamma(1-f),\qquad
                 0<\gamma<\min(1/10,1/[10(1+s_*)]).
$$
For example integrate $-\gamma$ times a cutoff in $\log\rho$ for $-\log(1-f)$, starting from zero outside. Take $P\gamma\ge1$ in (3). Initially restrict $|\operatorname{Re}\tau|\le2\pi$. Change the two complex coordinate arguments by
$$
              \Phi_\tau=(e^{i\tau f}Z,\ e^{-i\tau f}\bar Z)
                              =(\zeta,\tilde\zeta).                       \tag{5}
$$
Thus $\zeta\tilde\zeta=\rho^2$. The determinant of the change from $(Z,\bar Z)$ is one, by differentiation. Write $\mathcal D_\tau,F_\tau$ for (4) with arguments changed by (5) and the derivatives transformed by the inverse Jacobian. The known translation in the metric change then uses $\theta+(f-1)\tau$. In this convention the derivatives in $F_\tau$ acting on the metric are the original ones evaluated at (5), using the transformed derivatives, including for the metric change. The metric projectors are the usual trigonometric polynomials evaluated at $\theta+f\tau$.

The exponential cost of this change on any input mode is bounded by a fixed constant since
$$
                2|m|s_*(1-f)\le C |m|\rho^\gamma\le C'
$$
on its support. The same statement holds for estimates of all original derivatives through order four with one scaled Hölder norm, paying at most the factors $n_m^5$ and the corresponding five scaled radial derivatives in (3). Indeed each original derivative at this scale costs a power of $\rho^{-1}$, and the additional derivative for the scaled Lipschitz bound costs only $n_m$ and one scaled radial derivative. The known Jacobians and inverses of (5) have uniformly bounded scaled derivatives. Thus the changed coefficients are uniformly small perturbations in the norms below for small $\|h\|_0$, and holomorphic in the open strip with continuous values on its closure. One can use finite sums first and pass by (3) in norm. The background radial powers are unchanged.

## A right inverse for the transformed constant operator

For the first scalar in $\mathcal D_\tau$ put
$$
                          W=\zeta+\mu\tilde\zeta .
$$
The transformed operator $L_\tau$ of $\partial_{\bar Z}-\mu\partial_Z$ annihilates $W$. For the second scalar exchange $\zeta,\tilde\zeta$ and use the opposite orientation. We give details for the first. The map from the real plane to the complex plane given by $W$ is a homeomorphism and a smooth diffeomorphism away from zero, uniformly satisfying
$$
 \|D W\|\le C,\qquad J_W\ge c\min(\rho^\gamma,1),\qquad
    |W(X)-W(Y)|\ge c\min(\max(|X|,|Y|)^\gamma,1)|X-Y|.                  \tag{6}
$$
Here $J_W$ is the ordinary real Jacobian. To prove it first rotate the real argument by $(\operatorname{Re}\tau) f$ on each circle. This is uniformly bi-Lipschitz since the scaled derivative of the angle is bounded, also for its inverse. In the rotated coordinates the map is diagonal with factors
$$
          a=e^{-v f}+\mu e^{v f},\qquad b=e^{-v f}-\mu e^{v f},
                           \qquad v=\operatorname{Im}\tau.
$$
They are positive for $\rho>0$, $a$ is bounded below and $b\ge c\min(\rho^\gamma,1)$ because $|v|\le s_*$. Their logarithmic derivatives in $\rho$ have absolute value at most $\gamma(1+s_*)<1/10$ when taken with respect to $\log\rho$, by the elementary inequality $\coth x\le1+1/x$ for $x>0$ and $s_*-v f\ge s_*(1-f)$. Thus both semiaxes $\rho a,\rho b$ increase strictly from zero to infinity. The images of the circles are nested ellipses giving the homeomorphism. The Jacobian is $ab$ times a factor within $1/10$ of one by the determinant formula. For the distance bound take $\rho=|X|\ge|Y|=\lambda\rho$. Apply the inverse diagonal factors at $\rho$ to the difference of the images. In the rotated coordinates this differs from the original difference by at most
$$
                 \rho\lambda(\lambda^{-1/10}-1)
                    \le \rho(1-\lambda)/10 ,
$$
using concavity of $\lambda^{9/10}$. The lower bound for the smaller factor and the bi-Lipschitz angular change give (6).

Since the complex argument change has determinant one, $L_\tau\overline W=J_W$ by the two-by-two determinant identity. Consequently the inverse of $L_\tau V=H$ with $V(0)=0$, bounded at infinity, is
$$
 V(X)=\frac1\pi\int_{\mathbb R^2}
            \left(\frac1{W(X)-W(Y)}+\frac1{W(Y)}\right)H(Y)\,dY .          \tag{7}
$$
To verify the formula change to the $W$ plane, where the equation is $\partial_{\overline W}V=H/J_W$ in the new arguments. The right side extended by zero at the center has $C^{0,1/4}$ norm bounded by $C\|H\|_{\mathcal C^0_{1/2}}$. Indeed in scaled annuli the quotient before changing arguments has Hölder bound $C\rho^{1/2-\gamma}$ at small radii, since $J_W$ has bounded scaled logarithmic derivatives there in the sense $\rho|\nabla J_W|\le C J_W$. This last inequality follows by differentiating $ab$ and its bounded determinant factor above, using the scaled derivatives of $f$ of second order bounded by $C(1-f)$. Now (6) converts the estimate to ordinary Hölder bounds because $1/2-\gamma-(1+\gamma)/4>0$. For radii differing by at least a factor two use the supremum bound and the same distance inequality. For the opposite scalar exchange complex coordinates in the Cauchy formula, using the positive absolute Jacobian.

The planar Cauchy estimate given in the fractional calculation gives a uniform $C^{1,1/4}$ bound on bounded sets in the $W$ plane. Its pullback in (7) thus satisfies
$$
     \|V\|_{\mathcal C^1_1}+|V(\infty)|
                             \le C\|H\|_{\mathcal C^0_{1/2}}.            \tag{8}
$$
For the pullback use the subtraction at zero, bounded derivatives of $W$ and scaled bounds on them on each annulus. The inverse is unique by removal of a bounded singularity and Liouville's theorem for the difference in the $W$ plane. Denote by $I_\tau$ the resulting two-component inverse after the fixed linear changes. The outputs satisfy the parity in (4).

The inverse is continuous in these norms on the closed rectangle of parameters, in the sense of continuous application to each source, and holomorphic in its interior. Here it is important that (7) involves $W$ itself and no conjugation of the parameter. For the second scalar the analogous formula uses $\tilde\zeta+\mu\zeta$, also holomorphic. At fixed $X$ the integral is continuous and holomorphic in the indicated sets by (6) and domination, including for the output at infinity. We justify continuity in the norm for $V$. On annuli bounded away from zero there is uniform convergence for converging parameters by pointwise convergence and the derivative bounds. The equations for differences and the interior first order Hölder estimate give convergence in $C^{1,1/4}$ there, since the coefficients converge smoothly on these annuli and remain uniformly elliptic on each such compact set. Near zero, in the $W$ plane the solution equals its first differential there plus a remainder bounded in scaled $C^{1,1/4}$ by $C\rho^{1+1/4}$ after pullback. This follows by subtracting the constant gradient at zero in the estimate preceding (8), and using $|W|\le C\rho$. The first differential varies continuously by dominated convergence of the differentiated Cauchy kernel at zero. Indeed the bound in original coordinates is $C\rho^{1/2-2-2\gamma}$ near zero by (6); the local $\partial_{\overline W}$ term vanishes at zero. The first-order pullback itself uses the factors in (5) continuous in scaled $C^{1,1/4}$. These facts give norm continuity, and (8) also allows continuous changes of the source. The vector-valued Cauchy integral formula on circles inside the parameter domain follows from the scalar formula by evaluating at each $X$ and at infinity. This proves holomorphic dependence in the indicated norms.

## Nonlinear solution and traces

Set $U=U_*+V$, with $V(0)=0$. The equation to solve for the changed arguments is
$$
                    V= I_\tau\{\chi F_\tau(U_*+V)+E\},                 \tag{9}
$$
suppressing gradient arguments. The constants in (8) can be fixed before decreasing $R$. With $b=\|V\|_{\mathcal C^1_1}$ and $\Delta=\|h\|_0$, the local estimates are
$$
 \begin{aligned}
   \|\chi F_\tau(U_*)\|_{\mathcal C^0_{1/2}} &\le C R^2+C_R\Delta,\\
   \|\chi F'_\tau(U_*+V)D\|_{\mathcal C^0_{1/2}}
                   &\le (C R^2+C_R\Delta+C b)\|D\|_{\mathcal C^1_1}.
                                                                         \tag{10}
 \end{aligned}
$$
Take $b$ small and $\Delta$ sufficiently small for the fixed $R$. For detail, the known rotational sources after scaling are $O(R^2\rho)$ on each annulus in its scaled Hölder norm, because the first changes in the Cartesian metric and curvature have degree two. The additional metric terms cost $C_R\Delta\rho^6$ before derivatives and at most $C_R\Delta\rho^3$ after the three derivatives in the sources, using the translation estimate after (5). The changes in the leading coefficients multiplying derivatives of $V$ are therefore $O(R^2\rho^2+C_R\Delta\rho^4+b\rho)$ after subtraction of the frozen principal operator. Their variations in $U$ multiply derivatives bounded by $C b$, and have the factor $\rho\|D\|_{\mathcal C^1_1}$. The lower terms are analytic in $U$ on these small neighborhoods, with their fixed derivative factors. These estimates give (10) by multiplication in the scaled Hölder norm. They use no ellipticity constant for the complex metric obtained by treating $\Phi_\tau$ as a real argument map. The inverses in the coefficient formulas are analytic near the unchanged metric in the original Cartesian indices.

Consequently (9) contracts on a fixed small ball, first choosing its radius small, then $R$ small and finally the two loads $\Delta,\|E\|_{\mathcal C^0_{1/2}}$ small. It yields $C=V(\infty)$ as part of the output. The estimates above, or the convergent iteration on a slightly larger ball of complex inputs, show holomorphic dependence on both inputs and on interior $\tau$, with continuous boundary values and uniform bounds for each fixed differential in the inputs on smaller balls. The assertion about differentials at the edges follows also by applying the Cauchy formulas in the input parameters on slightly larger balls. For real $\tau$, (5) is a real diffeomorphism off zero, Lipschitz with Lipschitz inverse at zero, preserving each circle. Composing back thus solves (4) with the specified translation of the material input; it leaves $E$ and the cutoff unchanged. Equivalently one can solve (4) first with no change of argument, then apply (5). After reducing the loads the solution is in both uniqueness balls, since the scaled coordinate bounds on these real maps are uniform. This proves that $C$ and the annular traces, unchanged by the coordinate map there, are the desired outputs of (4).

For these outputs write $\mathcal T(\tau,h,E)$ for the result. On the real line
$$
                \mathcal T(\tau+t,h,E)
                       =\mathcal T(\tau,(e^{-2im t}h_m)_m,E)             \tag{11}
$$
for real $t$. Uniqueness and the expression (2) give (11). The identity extends holomorphically in $\tau$ to the common interior of the rectangles, then continuously to their boundaries. Taking $t=\pi$ gives the periodic extension to the full strip. For a fixed $E$ and profiles of finite $\|h\|_1$, differentiation in $t$ now gives the phase derivative everywhere on the closed strip in the real direction:
$$
              \partial_\tau\mathcal T(\tau,h,E)
                      =D_h\mathcal T(\tau,h,E)[(-2im h_m)_m].            \tag{12}
$$
Here and for higher derivatives the identity on the edges means continuous extension of the holomorphic derivatives; this also follows from (11) by limits from inside. The same argument by iteration or input differentiation handles every fixed number of phase derivatives and multilinear differentials. When $E$ itself depends holomorphically on the phase and is smooth on the closed strip, use the ordinary additional chain rule. For example with $\|E\|_{(j)}$ the supremum of its spatial source norm through $j$ phase derivatives, the output through $j$ phase derivatives is bounded on smaller low balls by
$$
                         C_j(1+\|h\|_j+\|E\|_{(j)}).
$$
Indeed (11) reduces the derivative at any phase to that of one uniformly analytic map on the input balls composed with the two translated input paths. The terms in the chain rule use derivatives with total order at most $j$. For the profiles apply Hölder interpolation to the weighted sum in (3); for $E$ use the usual one-dimensional interpolation along the real parameter, uniformly on all the horizontal lines. The latter follows by estimating a derivative of order $i<j$ by $C_j(q^{-i}\|E\|_{(0)}+q^{j-i}\|E\|_{(j)})$ from Taylor differences of step $q$, followed by minimizing over $0<q\le1$. The product inequalities give the stated linear high-norm bound. The same reasoning gives the corresponding multilinear estimates with one high norm at a time.

In particular the interior complex change is used to estimate the solution, and (11) to differentiate its exterior outputs. Repeated differentiation of a degenerating ellipticity bound would not yield the estimate (12). This local construction keeps the pole value prescribed and still has its two constants at infinity. Their removal when the inner map is attached to the rest of the sphere is a separate compatibility problem.
