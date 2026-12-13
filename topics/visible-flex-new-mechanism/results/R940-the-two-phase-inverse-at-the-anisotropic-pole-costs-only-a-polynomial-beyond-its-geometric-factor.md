# The two-phase inverse at the anisotropic pole costs only a polynomial beyond its geometric factor

**Proved.** On the [closed Airy sphere with a modified pole](R940-the-closed-Airy-sphere-admits-a-common-static-right-inverse-of-single-exponential-phase-cost.md) one can strengthen the simultaneous right inverse. Use the anisotropy of the *actual* second form at the pole,
$$
              \mu=\frac{\sqrt{\lambda_1}-\sqrt{\lambda_2}}
                         {\sqrt{\lambda_1}+\sqrt{\lambda_2}}>0,\qquad
                          s_*=\tfrac12\log(1/\mu).
$$
There is one choice of the static tests there such that for every fixed $b$ their Cartesian $C^b$ cost on phase frequency $2m$ is at most
$$
                            C_b(1+m)^{P_b}\mu^{-m}.                      \tag{1}
$$
At high frequency the supports have radii comparable to $m^{-P}$ for a fixed $P$. On these annuli both stress projections themselves have an upper bound by $\mu^m$ times a polynomial in $m$. Thus the geometric factor in (1) is optimal up to powers on the indicated annuli. We make no claim of optimality relative to controls elsewhere on the surface.

As a consequence one can solve both differential equations for all phase data smooth on the closed complex strip $|\operatorname{Im}\tau|\le s_*$ and holomorphic in its interior, with the angular row of mean zero and the same even frequencies as before. The material change is then smooth in the fixed material charts. In this statement the equations are the two scalar compatibility equations of the differential. It remains to produce and estimate the nonlinear corrections to the closed family.

The new estimate is on the **actual remainder** of the polar expansion, at angular shifts approaching $s_*$ to within $1/m$. The explicit coefficients alone do not control this remainder. We work in the setting of the [local fractional-order calculation](R940-a-single-exponential-price-for-two-phase-rows-at-a-pole-with-fractional-radial-curvature.md) with $\delta=10/3$. The proof uses just the local hypotheses there. Constants below can depend on those fields. We write $m^{O(1)}$ for bounds by $C(1+m)^J$ with finite fixed exponents, independent of the small rescaling radius used below.

## Elliptic equations in Cartesian components

Choose geodesic Cartesian coordinates $x$, and axes in which $A=B(0)=\operatorname{diag}(\lambda_1,\lambda_2)$. We keep these Cartesian indices fixed even when changing the argument of a tensor. Use the $11,12$ components of $B,L_1,L_2$ as a vector field $U$. Eliminate the other entries by Gauss and its two variations. Concretely $B_{22}=(K\det g+B_{12}^2)/B_{11}$ and each $L_{i,22}$ is obtained by differentiating this expression in $B$ at fixed metric. In a disk the two Codazzi curls for each tensor have the form
$$
            \mathcal D U=F(x,U)+G(x,U)\partial_1 U,\qquad
                           G(0,U(0))=0.                                 \tag{2}
$$
Here $\mathcal D$ is the frozen first order system including the constant terms coupling derivatives of $B$ into the two equations for the variations. Its three diagonal blocks are equal. For example, with $u=B_{11},v=B_{12}$, the first two equations have left sides
$$
                     u_2-v_1,\qquad v_2+(\lambda_2/\lambda_1)u_1
$$
where subscripts are now derivatives. This follows by moving the constant part of $\partial_1 B_{22}$ to the left. The functions in (2) are analytic in $U$ near $U(0)$, with coefficients analytic in the metric, $K$ and the first derivatives of these quantities. Each summand in $F$ contains a first derivative of the known coefficients. All this follows by differentiating the displayed Gauss formula. Both systems for $L_i$ are obtained by the same differentiation.

Put $z=x_1+i x_2$. Over the complex numbers the diagonal blocks of $\mathcal D$ separate, after constant changes of components and equations, into
$$
                  \partial_{\bar z}-\mu\partial_z,\qquad
                  \partial_z-\mu\partial_{\bar z}.                       \tag{3}
$$
Indeed use $u\pm i v/\sqrt{\lambda_2/\lambda_1}$. The remaining couplings are triangular first derivatives with constant coefficients.

Use (3) of the local proof to write
$$
            U(x)=U^0(x)+W(x),\qquad U^0=\sum_{d\in\mathcal J} r^d U_d(\theta),
\quad \mathcal J=\{0,2,\delta,4,\delta+2,6,2\delta\},\quad
                           d_0=27/4 .                                    \tag{4}
$$
Here $r=|x|$ and the remainder is of order $d_0$ in the rescaled annular sense of that proof. We need two refinements.

First, for the known homogeneous terms,
$$
              |(U_d)_n|\le C(1+|n|)^J e^{-s_* |n|}                       \tag{5}
$$
using the ordinary angular frequency $n$. The integer homogeneous terms are polynomial. For a noninteger degree $d$ the equations for $U_d$ use only sums, products, derivatives and fixed coefficients from previous degrees on the right, followed by solving the frozen system. Each of those operations preserves the form (5), allowing changes in $J$. For products split the convolution between the two ends $0,n$ and the two exterior rays, on which there is extra geometric decay. To check the inverse in (3), for a diagonal equation with homogeneous right side $r^{d-1}f(\theta)$ the coefficient equation is
$$
            (d-n)u_n-\mu(d+n+2)u_{n+2}=2f_{n+1}.
$$
Iteration toward $+\infty$ gives a sum of multiples of $\mu^j f_{n+2j+1}$ for $j\ge0$. Apart from the geometric powers their multipliers are bounded by $C(1+|n|+j)^J$. Indeed the denominators are separated from zero and the products of $|(d+k+2)/(d-k)|$ over consecutive steps of size two have polynomial growth by summing $O(1/|k|)$ outside a fixed interval. The endpoint term tends to zero by smoothness of the angular coefficient. The sum preserves (5) since $2j+|n+2j+1|\ge |n|-1$ and grows at least linearly beyond $j>|n|+1$. The other diagonal equation uses the opposite direction. This proves (5) including the triangular coupling and the reconstructed entries.

Second, for $R$ small the rescaled remainder $W(RX)$ has local $H^2$ norm at most $C R^{d_0}$ on $|X|<4$. In fact on each rescaled annulus one has the same order in $C^{2,\nu}$ for some $\nu>0$. To see this, subtract (4) in (2). The known source after subtraction has order at least $d_0$ in the rescaled equation including any fixed number of annular derivatives, by the coefficient expansions and cancellation of the degrees in (4). In this equation one multiplies the derivative sources by the scaling radius. The original estimate on $W$ is through $C^{1,\nu}$ and the rescaled principal coefficients on each annulus are $C^{1,\nu}$ close to constants. Apply the frozen interior estimate of the closed pole proof on slightly smaller annuli to get $C^{2,\nu}$. The terms containing the undifferentiated remainder are bounded by its $C^{1,\nu}$ norm in this step. Summing on dyadic annuli gives the asserted $H^2$ bound since $d_0>1$. All derivative statements across zero here follow also by the vanishing boundary terms on shrinking circles.

## A change of complex angle localized in radius

Work on $X\in\mathbb R^2$ with $x=R X$ and denote the corresponding complex pair by $Z,\bar Z$. Take $m$ so large that $s_m=s_*-1/m>0$. Choose a smooth nonnegative radial function $\eta=\eta(|X|)$, zero for $|X|$ near and above one and equal to $s_m$ on $|X|\le m^{-p}$, with a fixed $p$ large enough that
$$
             |X||\eta'|\le c(1-\mu e^{2\eta}) .                          \tag{6}
$$
The constant $c>0$ can be chosen arbitrarily small before choosing $p$. Indeed put $J(s)=\int_0^s(1-\mu e^{2w})^{-1}dw$ and set $J(\eta)$ equal to $J(s_m)$ times a smooth cutoff rising from zero to one in $0<-\log|X|/(p\log m)<1$. Since $J(s_m)=O(\log m)$, (6) follows. Each fixed number of ordinary derivatives of $\eta$ is bounded by $m^{O(1)}$, by differentiating on the transition and using its minimum radius.

For $-1\le u\le1$ use the complex argument change
$$
                         \Phi_u=(e^{-u\eta} Z,\ e^{u\eta}\bar Z).         \tag{7}
$$
It preserves $Z\bar Z$. We use no prior holomorphicity of the solution evaluated at these arguments. In equations (2) replace the known coordinate functions by their values at (7) in the scaled variables and every derivative by its transformed derivative using $(D\Phi_u)^{-1}$. For instance the derivatives on a scalar are the two entries of $(D\Phi_u)^{-\mathsf T}\nabla_X$. The matrices are nonsingular by (6), also directly by the shear form in polar coordinates. A known homogeneous term becomes
$$
              R^d |X|^d U_d(\theta+i u\eta).
$$
The change in the known metric functions is well-defined because their radial powers are unchanged and their angular projectors are trigonometric polynomials. All entries of (4) extend this way by (5), with every fixed angular derivative bounded by $m^{O(1)}$ after the radial powers are removed. The equations between those coefficients at homogeneous degrees continue to hold at these arguments by analytic continuation. The transformed derivative differentiates the original arguments, so no terms from differentiating $\eta$ occur in those identities.

We record the linear estimate on the plane for the transformed $\mathcal D_u$. It suffices for right sides supported in $|X|\le4$. There are unique solutions tending to zero at infinity with gradient in $L^2$. For $k=0,1$ they obey
$$
       \|\nabla V\|_{H^k(\mathbb R^2)}+\|V\|_{H^{k+1}(|X|<4)}
                      \le m^{O(1)}\|\mathcal D_u V\|_{H^k(\mathbb R^2)}.  \tag{8}
$$
For a diagonal equation in (3), with $\eta$ temporarily constant at its point value, the transformed pair of coefficients after normalization has minor coefficient of absolute value $\mu e^{2u\eta}$ or $\mu e^{-2u\eta}$. The error in this ratio from the actual change is at most $C|X||\eta'|$, by the matrix inverse formula and the bounded range of $\eta$. Thus after taking $c$ small the ratio is at most $1-c'/m$. The normalizing multipliers, their inverses and all coefficients through one derivative cost at most $m^{O(1)}$.

Here are details of the inverse. For the equation $\partial_{\bar Z}V+b(X)\partial_Z V=f$ on the plane use the unitary Fourier multiplier $T$ giving $\partial_Z V=T\partial_{\bar Z}V$ by division of the two symbols away from zero. Solve $(1+bT)w=f$ on $L^2$ by contraction with cost $O(m)$ and, for $H^1$, use differences or differentiation of the equation with $\|\nabla b\|_\infty\le m^{O(1)}$. The equation with the constant exterior coefficient $b_\infty$ then has source $f+(b_\infty-b)Tw$ of compact support. Invert it by the planar Cauchy kernel after a constant real linear change of variables. This gives a field decaying at infinity, with local $L^2$ bound by the integrable kernel on bounded sets and derivative $\partial_{\bar Z}V=w$ by the Fourier symbols. Any solution in the stated class has the same derivatives by the symbol relation and contraction. The opposite diagonal equation interchanges the two derivatives.

For the triangular blocks the constant derivative couplings of the first solution need not have compact support. We detail how to handle them. Write the whole transformed operator as the fixed original $\mathcal D$ plus a compactly supported change of derivative coefficients. First solve for all gradients by the two diagonal contractions in succession, using the already found gradients in the off-diagonal terms. The arguments for these gradients in $L^2,H^1$ require no compact support of the right sides. To recover the whole vector solve the *constant system* $\mathcal D V=\mathcal D_u V+(\mathcal D-\mathcal D_u)V$ with its now compactly supported computed source. Its inverse symbol is smooth off zero and homogeneous of degree $-1$. For completeness a dyadic decomposition of that symbol gives a kernel bounded by $C/|X|$: each rescaled smooth annular piece has bound $C_N2^j(1+2^j|X|)^{-N}$ by integration by parts, summable with this bound for $N>1$. The kernel defines a distribution by local integrability, with the claimed symbol by summing against tests. This gives the local and exterior estimates as above, and the computed compatible gradients agree with those of this solution by the constant symbol. This proves (8).

## Solving for the shifted remainder without assuming its analyticity

In (2) at scale $R$ subtract the transformed known terms (4). Denote the right side for the unknown remainder $V$ by $H_u(X,V,\nabla V)$, leaving $\mathcal D_u V$ on the left. Thus the first term of the right side in (2) acquires a factor $R$, and we also subtract $\mathcal D_u$ applied to the known terms. Choose a smooth radial cutoff $\chi$ equal to one through $|X|\le 3/2$ and supported in $|X|<2$. We use
$$
 \begin{aligned}
     \mathcal D_u V &=\chi H_u(X,V,\nabla V)+E,\\
     V_{\rm real}&=\chi_1 W(RX),\\
     E&=\mathcal D V_{\rm real}-\chi H_0(X,V_{\rm real},\nabla V_{\rm real}),
                                                                         \tag{9}
 \end{aligned}
$$
where $\chi_1$ equals one through radius two and is supported inside radius three. Thus $E$ is supported outside the change of angle and $\|E\|_{H^1}\le C R^{d_0}$, by the real remainder estimate. All cutoffs and the fixed error term are independent of $u$.

The following estimates apply with $R$ smaller than a fixed sufficiently high negative power of $m$, and for $\|V\|_{H^2(|X|<4)}$ small. All right sides are extended by zero after the cutoff. Write $\|\cdot\|_j$ for the $H^j$ norm on the radius-four disk:
$$
 \begin{aligned}
   \|\chi H_u(0)\|_1 &\le m^{O(1)} R^{d_0},\\
   \|\chi H'_u(V)D\|_i &\le m^{O(1)}(R^2+\|V\|_2)\|D\|_{i+1},
                          \qquad i=0,1.                                 \tag{10}
 \end{aligned}
$$
Here the prime acts on the field argument including its derivatives. We give the details of the powers in these estimates.

The known terms of positive degree in (4) have $H^2$ size at most $m^{O(1)}R^2$ after the change, by (5), (6) and the derivative bounds on the cutoff. Degree two itself is polynomial in the original Cartesian arguments. The scaled metric and $K$ differ from their constant terms by the same bound, with their scaled first derivative sources of order $m^{O(1)}R^2$ in $H^1$. In fact these estimates follow termwise from the convergent expansions in the two powers and the polynomial angular factors. On the disk $H^2$ is an algebra and multiplies $H^1$ boundedly into $H^1$, by the embeddings $H^2\subset L^\infty$, $H^1\subset L^4$ in dimension two and the product rule. Hence the analytic operations in (2) are bounded on the specified small neighborhoods. For $H_u(0)$ expand these operations through degrees strictly below $d_0$ in $R$. Only the degrees in (4) occur and their terms cancel identically by (2) and the transformation rule. The remainder has the asserted bound in $H^1$: only finitely many products are needed before the fourth power of the increments of order two, and higher products are controlled by a convergent geometric bound for small $m^{O(1)}R^2$. Equivalently truncate first the known radial series above degree eight and apply a finite Taylor expansion with bounded remainder. No derivative singularity is introduced by the noninteger terms since they have degree greater than three and the transformed derivatives have polynomial coefficient bounds. This proves the first line.

For the differential, the coefficient multiplying $\nabla D$ has the small factor in (10) by $G(0,U(0))=0$. Terms with $D$ multiply derivatives of the known increments, the sources involving first metric or curvature derivatives, or derivatives of $V$. For $i=1$ use the same product bounds. For $i=0$ use $H^1\subset L^4$ on $D$ and these first derivative factors when necessary. This proves the second line.

By (8)–(10) the solution to (9) exists by contraction, with
$$
                             \|V_u\|_2\le m^{O(1)} R^{d_0}.              \tag{11}
$$
Indeed the radius can be twice the bound on the image of zero, and the contraction constant on this ball tends to zero as soon as $R=m^{-P_0}$ with a sufficiently large fixed $P_0$. The map uses the restriction to the radius-four disk as input and the normal solution of the plane equation as output. Its solution on the whole plane is thereby specified. The same proof at $u=0$ includes $V_{\rm real}$ in the uniqueness ball, enlarging the constant in the radius if necessary. The solution depends differentiably on $u$. For example one may use the norm of the gradient in $H^1$ and local $L^2$ of the field, restricting to fields obtained by the fixed constant inverse on compactly supported sources in $H^1$. Differences of the transformed linear operators are compactly supported, smooth in $u$ in these operator norms, and (8) gives differentiability of the inverses by the resolvent identity. The contraction may then be differentiated.

To identify this solution set $D_u=(D\Phi_u)^{-1}\partial_u\Phi_u$ as a vector in the original real coordinate basis with complex coefficients. In polar variables $D_u\cdot\nabla=i\eta\partial_\theta$. We claim
$$
                          \partial_u V_u=D_u\cdot\nabla V_u.              \tag{12}
$$
Indeed $\partial_u-D_u\cdot\nabla$ annihilates the known transformed functions. It commutes with the two transformed spatial derivatives by differentiation of the inverse Jacobian, or by applying the commutator to the two independent coordinate arguments of $\Phi_u$. This uses ordinary complex-linear operations in the complexified component equations. It also annihilates the two cutoff terms in (9), as $E$ is supported where $D_u=0$ and the cutoff is radial. Applying it to (9) shows the difference in (12) solves the homogeneous linearization of (9). These differentiations are valid in weak derivatives since $V_u$ is locally $H^2$ and the coefficients have the displayed regularity. The difference is locally $H^1$, decays at infinity and has gradient in $L^2$. Thus (8) for $k=0$ and (10) for $i=0$ give uniqueness of zero after the same choice of $P_0$. This verifies (12) without a presupposed complex extension of the true remainder.

On the inner disk $|X|\le m^{-p}$, (12) on each Fourier coefficient is an ordinary equation with multiplier $-n s_m$. The two choices $u=\pm1$ and (11), using $H^2\subset C^0$, give
$$
            |(W(RX))_n|\le m^{O(1)}R^{d_0}e^{-|n|s_m}                    \tag{13}
$$
on each such circle. The equation holds first distributionally in radius and then pointwise by continuity. It applies also to the remainders of the eliminated $22$ entries and the polar densities used in the local proof. In detail apply the reconstruction and the multiplier $(r/R_g)L_i(e_\theta,e_\theta)$, where $R_g$ is the metric radius, to the transformed fields. The known-density truncations transform by (5), including their angular factors. The residual after subtracting the transformed known densities has the bound in (11) in supremum on the inner circles by the same expansion as (10) and the bounded shifted trigonometric factors. It satisfies (12) by the product and chain rules. Thus (13) holds for these densities. At ordinary frequency $2m$ the exponential on the right is exactly $e^2\mu^m$.

## Cost at polynomial radii

Take the two fixed radial weights of the local proof at scale
$$
                          h=\tfrac13 R m^{-p},\qquad R=m^{-P_0}.
$$
Their supports lie inside the constant angle region. With the normalizations there, the matrix of these two tests against the two actual stresses differs from the matrix of fractional terms of degrees $\delta,2\delta$ by at most
$$
                m^{O(1)}\mu^m R^{d_0} h^{-2\delta}.
$$
The exponent $d_0-2\delta=1/12$ is strictly positive. All polynomial losses outside the explicit powers of $R$ above are independent of $P_0$, so increasing it once makes this error smaller than half the lower singular value $c\mu^m(1+m)^{-C}$ proved in the local calculation. This proves (1) since the tests and each fixed number of their derivatives cost only polynomial factors. On these same annuli (5) and (13) give the asserted upper bound for the density coefficients. Pairing against any test there in the given component costs no more than this bound times its absolute integral. This establishes the restricted optimality statement.

Finally the low frequencies and optical mean are already solved by the closed pole result. Smooth boundary values in the indicated strip have coefficients bounded by $C_N\mu^m(1+m)^{-N}$ for every $N$, by shifting the integration line to the appropriate boundary and integrating by parts. Thus the tests sum in every fixed $C^b$ norm by (1), for the same choice independent of $b$. The series solves the two differential rows. This estimate identifies a precise strip width sufficient for the simultaneous linear correction. It leaves open whether the full nonlinear residual and successive changes of the differential can be controlled at that width.
