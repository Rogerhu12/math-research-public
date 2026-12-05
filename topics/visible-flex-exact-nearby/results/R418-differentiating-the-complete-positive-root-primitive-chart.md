# R418. Differentiation of the genuine positive disk with respect to its complete physical boundary primitive

Fix the metric, material angle and symmetric positive disk in [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md). Use the inward meridional direction. On the smooth interior of either admissible primitive box (strict inequalities in its defining bounds), the map from a smooth, even, $\pi$-periodic boundary primitive $Q$ to its entire circular row $C[Q]$ is continuously directionally differentiable in the smooth topology. More precisely, if $Q_i\to Q$ and $\phi_i\to\phi$ in $C^\infty$, $t_i\ne0$ tends to zero, and each $Q_i,Q_i+t_i\phi_i$ is admissible in a common box, then
$$
 {C[Q_i+t_i\phi_i]-C[Q_i]\over t_i}\ \longrightarrow\ DC[Q]\phi
                   \quad\hbox{in }C^\infty(\mathbb R/\pi\mathbb Z).
                                                               \tag{1}
$$
This formulation also covers such sequences approaching a face of the closed box. At an interior point the derivative is a continuous linear map on the full symmetric $C^\infty$ space, vanishes on constants, and depends jointly continuously on the base and the direction. The convergence applies to the physical second form and its one-sided jets on the root and on compact interior sets. Each claim about a finite number of derivatives uses a positive collar width which may depend on that number.

The derivative is the regular solution of the true linearized Gauss–Codazzi equations with $\delta B(0,\theta)=\phi'(\theta)/a_*^2$. Here $B$ uses the inward direction. All rows in (1) are compared at the same material $\theta$. The metric is fixed and the pole belongs to the disk. The conclusion gives no inverse estimate when the circular row is prescribed in place of the mixed row.

## Two solutions on a common circle

Let the indices $1,0$ denote the two disks in a pair, $t=t_i$, and let $\delta$ denote the difference $1-0$ without division. Write $a$ for the metric radius, $b=a_y/a$, $y$ for inward distance from the root and $K$ for the Gaussian curvature. Normalize the primitives $q_j$ to the actual boundary values $Q_j$ of their disks, so that $\delta Q=t\phi_i$. In this proof $Q_0=Q_i$, $Q_1=Q_i+t\phi_i$. Set
$$
 P=aC,\qquad p=q_\theta=a^2B,\qquad q_y=aA.
$$
The maximum principle R399(5) on common positive disks, followed by exhaustion to the continuous boundary, gives $\|\delta q\|_\infty\le |t|\|\phi_i\|_\infty$ throughout. [R414](R414-interior-energy-transfer-of-the-full-weak-circular-response.md) bounds the mean of $\delta C(0)$ and the uniform norm of its mean-free second primitive by constants times $\operatorname{osc}\delta Q$. Hence $\|\delta P(0)\|_{H^{-2}_\theta}\le C|t|$. Integrating R399(4) on the actual material cylinder gives
$$
 \delta P(y)=\delta P(0)+\partial_\theta^2\int_0^y a^{-2}\delta q\,dz
       +b(y)\delta q(y)-b(0)\delta q(0)-\int_0^y b'\delta q\,dz .       \tag{2}
$$
In particular $\sup_y\|\delta P(y)\|_{H^{-2}}+\sup_y\|\delta p(y)\|_{H^{-1}}\le C|t|$ on a fixed small collar. By [R413](R413-classical-root-curvature-and-strong-continuity-of-the-complete-mixed-chart.md) the *same* disks have $P\ge c>0$ on that collar. By [R416](R416-local-smooth-positive-root-jets-on-smooth-primitive-arcs.md) the individual physical fields and their one-sided jets of each prescribed finite order are uniformly bounded on a possibly shorter common collar. Indeed the given sequences are bounded in every angular smooth seminorm of their inputs. In what follows take sufficiently large finite individual orders for the estimate at hand. Smooth multipliers with uniformly bounded derivatives preserve $H^{-m}$; duality with the $H^m$ product estimate proves this for integer $m\ge0$. Thus
$$
 \lambda_j={p_j\over a^2P_j},\qquad
          \sup_y\|\delta\lambda\|_{H^{-2}}\le C|t|.                    \tag{3}
$$

Let $T_j=\int_0^\pi P_j(0,\theta)\,d\theta$ be the natural mass period and let $T_*$ be the mass period at the limiting base $Q$. The lifts $\vartheta_j(y,\beta)$ now have period increment $\pi$ on the common $\beta$ circle of length $T_*$. In each original mass chart substitute its old label $\beta_{\rm old}=\tau_j\beta$ with $\tau_j=T_j/T_*$. The flow Jacobian becomes $J_j=\tau_j J_{j,\rm old}(y,\tau_j\beta)$, the material angle is composed with the same scaling, and $Z_j=1/J_j$. Thus
$$
 \begin{split}
 \vartheta_{j,y}&=-\lambda_j(y,\vartheta_j),\qquad
   \vartheta_{j,\beta}=J_j/P_j(y,\vartheta_j),\qquad J_j(0)=\tau_j,\\
 (a^2J_j\vartheta_{j,y})_y+
                 (a^2K Z_j\vartheta_{j,\beta})_\beta&=0,\qquad
 (a^2J_j\vartheta_{j,y})_0=-\partial_\beta Q_j(\vartheta_j(0)),\\
 (J_j)_y&=b a^2(J_j\vartheta_{j,y}^2+K Z_j\vartheta_{j,\beta}^2).
                                                                    \tag{4}
 \end{split}
$$
Both terms in the divergence equation and both sides of the last equation acquire the same factor $\tau_j$ when expressed back on the old circle. The R414 mean estimate gives $|\tau_1-\tau_0|\le C|t|$ and $\tau_j\to1$. Fix the origins at the same reflection axis throughout.

Define $\alpha_j(\theta)=\tau_j^{-1}\int_0^\theta P_j(0,r)\,dr$. The difference of these lifts is odd and periodic. Its derivative is $O(|t|)$ in $H^{-2}$ by (2), so $\delta\alpha=O(|t|)$ in $H^{-1}$ by Fourier inversion and zero mean. The root angle is the inverse $\vartheta_{j,0}=\alpha_j^{-1}$. Subtracting the two inverse identities gives
$$
 \delta\vartheta_0=
 -{(\delta\alpha)(\vartheta_{0,0})\over
  \int_0^1\alpha_1'(\vartheta_{0,0}+r(\vartheta_{1,0}-\vartheta_{0,0}))\,dr}.
                                                                    \tag{5}
$$
Here the subscript $0$ on $\delta\vartheta_0$ denotes the boundary. The denominator is positive with uniform reciprocal smooth bounds. Pullback by a uniformly smooth diffeomorphism with uniformly positive Jacobian is bounded on $H^{-m}$: change variables in the dual integral and use the chain rule up to order $m$ on the test function and the inverse Jacobian. This proves $\|\delta\vartheta_0\|_{H^{-1}}\le C|t|$.

Set
$$
 u={\delta\vartheta\over t},\qquad j={\delta J\over t},\qquad
 V_i=\vartheta_{i,y},\qquad S_i=\sqrt K\,\vartheta_{i,\beta}.
$$
The difference of the first equations in (4) gives
$u_y=-l u-(\delta\lambda/t)\circ\vartheta_0(y,\cdot)$, where in this expression $\vartheta_0(y,\cdot)$ means the angle of disk 0 and $l$ is the divided difference in the angular argument of $\lambda_1$. Both the pullback and multiplication by $l$ are uniformly bounded on $H^{-2}$ by the individual smooth bounds. Gronwall, (3) and (5) give
$\sup_y(\|u\|_{H^{-2}}+\|u_y\|_{H^{-2}})\le C$.
The difference of the last line of (4) is exactly
$$
 \begin{split}
 j_y&=b a^2\{(V_0^2-Z_1Z_0 S_0^2)j+
       J_1(V_1+V_0)u_y+Z_1(S_1+S_0)\sqrt K\,u_\beta\},\\
 j(0)&=(\tau_1-\tau_0)/t .
                                                                    \tag{6}
 \end{split}
$$
Its coefficients have all angular derivatives uniformly bounded; $\sqrt K$ is used only as a radial multiplier here. The last initial value is a bounded constant. It follows by (6) and Gronwall in $H^{-3}$ that
$$
 \sup_y\big(\|u\|_{H^{-2}}+\|u_y\|_{H^{-2}}
        +\|\sqrt K\,u_\beta\|_{H^{-3}}+\|j\|_{H^{-3}}\big)\le C.    \tag{7}
$$
In particular (7) controls the low block as well as all nonconstant blocks of every divided difference in this display. It includes the variation of the unknown total circular mass.

## An all-order estimate starting at negative angular order

Subtract the divergence equations in (4), divide by $t$, and use $\delta Z/t=-Z_1Z_0j$. The two fluxes are
$$
 F_1=a^2[J_1u_y+V_0j],\qquad
 F_2=a^2K[Z_1u_\beta-Z_1Z_0\vartheta_{0,\beta}j],\qquad
 (F_1)_y+(F_2)_\beta=0.                                           \tag{8}
$$
Their boundary condition is exactly
$$
 (F_1)_0=-\partial_\beta[m u(0)+f],\quad
 m=\int_0^1 Q_0'(\vartheta_{0,0}
                 +r(\vartheta_{1,0}-\vartheta_{0,0}))\,dr,\quad
 f=\phi_i(\vartheta_{1,0}).
                                                                    \tag{9}
$$
Both coefficients in (9) have uniform angular smooth bounds of each fixed order. In particular the term $f$ remains even when $u$ vanishes.

Use real smooth dyadic Fourier blocks $\Delta_N$ on the common circle as in R416. An old block bound of order $s$ means $\|\Delta_N g\|_{L^2_{y,\beta}}\le C N^{-s}$ for each of $g=u_y,\sqrt K\,u_\beta,j$, on the full angular circle in the old strip. Equation (7) gives this at $s=-3$. In this linear estimate the coefficient of a block has independently bounded derivatives of every *fixed* angular order, uniformly in $y$ and the pair. We record the resulting commutator estimate, including its negative orders. If $\|\Delta_M g\|_2\le C M^{-s}$, including a bounded inhomogeneous low block, then for a coefficient $d$,
$$
 \|\Delta_N(dg)-d\Delta_N g\|_2\le C_s N^{-s-1}.                  \tag{10}
$$
The same estimate holds just on the boundary with its angular $L^2$ norm. One may take $\lceil 2|s|+8\rceil$ bounded angular derivatives of $d$. To see this, for $M\asymp N$ the kernel first-moment estimate gives $C N^{-1}\|d'\|_\infty\|\Delta_Mg\|_2$. If $M\ll N$, a nonzero product output at $N$ requires coefficient frequencies $\gtrsim N$, and their uniform sum costs $C_LN^{-L}$ by coefficient differentiation and the localized derivative inverse. Summing $\sum_{M\lesssim N}M^{-s}$ costs at most $C_s(1+\log(2N))N^{\max(0,-s)}$. If $M\gg N$ the coefficient frequencies must be $\gtrsim M$ and the terms sum at most $C_{s,L}\sum_{M\gg N}M^{-s-L}$. The term $d\Delta_Ng$ has no widely separated input blocks. All sums are dyadic and the stated derivative count dominates these bounds, including the low block. This argument works also for products of angular functions with radial factors bounded in $y$.

Let $w_N=\Delta_N u$. From the old bounds we have $\|(w_N)_y\|_2\le CN^{-s}$ and $\|\sqrt y\,w_N\|_2\le C N^{-s-1}$ since $K\asymp y$ and angular differentiation on a nonzero block has inverse norm $C/N$. Split at $l=N^{-2/3}$, average an interior point of $[l,2l]$ and integrate $(w_N)_y$ to the root as in R416(3). For every real $s$ this proves
$$
 \|w_N\|_2\le C N^{-s-2/3},\qquad
 \|w_N(0)\|_{L^2_\beta}\le C N^{-s-1/3}.                        \tag{11}
$$
The finite low frequencies on any shorter strip are covered by (7). Applied on the boundary to $g=\partial_\beta u(0)$, the old estimate in (11) gives order $s-2/3$ on $g$. Hence, by (10) and the ordinary product bound obtained in its proof,
$$
 \|\Delta_N\partial_\beta(mu(0)+f)-m\partial_\beta w_N(0)\|_2
                                             \le C_s N^{-s-1/3}.  \tag{12}
$$
This includes $\Delta_N(m' u(0))$, and $\partial_\beta f$ costs arbitrarily high fixed decay. The low block of $u(0)$ is bounded already by (5). No new-order boundary estimate enters (12).

Take a smooth nonnegative, nonincreasing radial cutoff $\eta$, supported in $[0,Y)$ within the old strip and equal to one on a smaller strip. Write
$$
 E_N=\|\eta(w_N)_y\|_2+\|\eta\sqrt K(w_N)_\beta\|_2,\qquad
 L_N=\|\eta\Delta_Nj\|_2 .
$$
The nonzero blocks of $j(0)$ vanish. Applying (10) to (6) and integrating in $y$ yields
$L_N\le C Y(E_N+L_N)+C_s Y N^{-s-1}$.
Indeed an integral from zero to $y$ against a bounded coefficient has $L^2_y$ norm at most $CY$ after moving $\eta$ inside, because $\eta(y)\le\eta(z)$ for $z\le y$. For small $Y$ absorb the $CYL_N$ term. Keep $J_1,Z_1$ as the principal positive coefficients in (8). Both have fixed positive lower bounds on this strip. Divide out $a^2$ and, in the second flux, one factor $\sqrt K$. The errors relative to $J_1(w_N)_y,\ Z_1\sqrt K(w_N)_\beta$ then have $\eta$-weighted norms at most $C L_N+C_sN^{-s-1}\le C Y E_N+C_sN^{-s-1}$, by (10). This form does not require the two total periods to coincide.

Test the projected equation by $\eta^2 w_N$. The interior leading part bounds $c E_N^2$. Errors paired with its differentiated factors cost $C E_N(CYE_N+C_sN^{-s-1})$. The radial cutoff derivative costs $C_\eta N^{-s-2/3}(E_N+CY E_N+C_s N^{-s-1})$ by (11). There is no top trace term. At the root the main real transport term integrates to $-\frac12\int m' w_N(0)^2$, up to the overall sign of the boundary term. Its size, and the size of the error in (12) paired with the trace in (11), are at most $C_s N^{-2s-2/3}$. The tests are justified for every member of the sequence by R416 up to the boundary. No estimate for its divided higher derivatives has been assumed. Absorb $C YE_N^2$, then apply the scalar Cauchy inequality to obtain
$$
 E_N+L_N\le C_s N^{-s-1/3}.                                      \tag{13}
$$
Thus on a shorter strip the old order increases by at least $1/4$. Start at $-3$ and iterate finitely many times for any required order. At each step finitely many angular derivatives of the *individual* coefficients suffice, including those in (10) at the boundary order $s-2/3$. Their uniform bounds were established for the undivided solutions by R416. The cutoff widths, strip heights and all constants for a fixed iteration may be chosen independent of $i$.

Together with (7), the block sums imply uniform bounds for $u_y,\sqrt K u_\beta,j$ in $L^2_y H^r_\beta$ for every fixed $r$ on a sufficiently short collar. The trace (11) gives all angular norms of $u(0)$. Now $u_\beta=u_\beta(0)+\int_0^y\partial_\beta u_y\,dz$ has all these norms continuously in $y$. Equation (6) and $(F_1)_y=-\partial_\beta F_2$ give $H^1_y H^r_\beta$ bounds for $j,F_1$, using sufficiently many available angular orders. Thus $u_y=(F_1/a^2-V_0j)/J_1$ is uniformly bounded in $C^0_y H^r_\beta$. To obtain higher radial derivatives, use (6) in its expression with $S_i\sqrt K u_\beta=K\vartheta_{i,\beta}u_\beta$ and $S_0^2=K\vartheta_{0,\beta}^2$, then (8) for $(F_1)_y$. All radial coefficients in these unweighted equations are smooth at $y=0$. Differentiation in $y$, followed by the displayed recovery of $u_y$, gives each higher radial order from finitely many angular orders. This also proves equicontinuity for each prescribed jet by one extra order.

For $P,p$ in mass coordinates use $P\circ\vartheta=J/\vartheta_\beta$ and $p\circ\vartheta=-a^2J\vartheta_y/\vartheta_\beta$. All denominators are uniformly positive and the divided differences are bounded in all the preceding norms. To compare at the same material angle, compose with inverse angular maps: the divided difference of the two inverses is the divided difference of their forward angles times a smooth factor composed with the inverse, by the same mean-value identity as (5). This operation preserves every fixed uniform jet bound. The rank relation $A=(K+B^2)/C$ has $C\ge c/a$ in this collar. This gives uniform bounds up to the root for all fixed physical jets of $\delta II/t$. The primitive itself has the same compactness since its two derivatives are the corresponding components of $II$ and its boundary value is prescribed.

## Pole regularity and identification of the differential

The individual second forms converge locally smoothly in the strictly positive disk to the solution for $Q$. This is the interior elliptic compactness used in R399 on each compact positive neighborhood, followed by its primitive comparison and uniqueness. It includes the regular polar center: the interior positive determinant bound and the common shape bound give uniform ellipticity in a regular conformal chart, and the interior Codazzi estimates bootstrap all individual orders there. In the root collar the same convergence through each prescribed finite boundary jet follows by the individual R416 estimates, compactness, and interior identification. These arguments apply to both sequences $Q_i$ and $Q_i+t_i\phi_i$.

For the divided differences, let $w=(q_1-q_0)/t$, uniformly bounded on the whole disk by primitive comparison. On compact subsets of the strictly positive part away from the pole it solves the homogeneous linear equation R399(5) for the average tensor $S=(II_1+II_0)/2$. Its coefficients have uniform smooth bounds and local ellipticity independent of $i$. Thus $w$ has uniform interior smooth estimates there. At the pole in a regular chart the principal tensor $\operatorname{cof}S$ is uniformly smooth and positive. The drift
$$
 A\,\partial_y(C/A)e_1-2A\,\partial_y(B/A)e_2
$$
formed from $S$ and the polar orthonormal frame is uniformly Lipschitz through the pole after defining its value there as zero. Indeed the frame is parallel along each ray, half-turn symmetry gives $\nabla S=0$ at the pole, and the bounded second derivatives of $S$ give radial derivatives of its polar components of size $O(r)$, $r$ being distance from the pole. Their angular derivatives have the same $O(r)$ bound by differentiating the polar-frame components of $\nabla S$: frame derivatives in angle are bounded and angular displacement of the base point is $O(r)$. Radial derivatives of these quantities are bounded. The positive radial component of $S$ stays bounded below in this region. Its undifferentiated angular derivative need only be bounded for differentiating the denominators. Consequently both polar derivatives of the drift, with the angular derivative divided by $r$, are bounded in a regular frame. The scalar equation and interior Schauder estimates give uniform $C^{2,\alpha}$ bounds for $w$ in a smaller regular chart for each $0<\alpha<1$.

For clarity, the physical linearized form also stays regular there. Each $dw$ vanishes at the center since $dw=(\delta II/t)(\nabla h,\cdot)$ with $h_y=a$. The $C^2$ bound gives $|dw|\le C r$. As $a\asymp r$, the identities $w_y=a\,\delta A/t$, $e_2w=a\,\delta B/t$ uniformly bound these two tensor components, and $\operatorname{cof}S:(\delta II/t)=0$ bounds the third. The tensors $\delta II/t$ solve the homogeneous linear first-order Codazzi system with this trace constraint. It is elliptic on the regular chart: for a nonzero covector $\xi$ the Codazzi symbol forces a kernel tensor to be a multiple of $\xi\otimes\xi$; the positive $\operatorname{cof}S$ constraint then forces that multiple to vanish. The smooth trace planes can be parametrized in any regular orthonormal frame by two entries, solving for the third using one positive diagonal cofactor. The resulting first-order elliptic system has uniform ellipticity and smooth coefficient bounds there. Equivalently apply the formal adjoint to produce its strongly elliptic second-order system. The ordinary interior elliptic estimates starting from the uniform local $L^2$ tensor bound give all derivatives on a smaller pole chart.

It follows that subsequences of the paired differences converge in each prescribed root jet and smoothly on compact interior sets, with a regular interior pole. Use nested collars for successive finite orders and a diagonal subsequence. Each limit has primitive $w$ with $w(0,\theta)=\phi(\theta)$ and, writing $II$ for the base second form, satisfies
$$
 d^\nabla\delta II=0,\quad \operatorname{cof}II:\delta II=0,\quad
      dw=\delta II(\nabla h,\cdot),\qquad h_y=a .                  \tag{14}
$$
Here $\delta II$ in (14) denotes the limiting variation. The coefficient limit in R399(5) is the actual tensor $II$, so $w$ satisfies that single linear equation. Any two limits differ by a regular solution of this linear problem with zero root boundary value. The maximum principle on every positive truncated disk, followed by exhaustion using uniform continuity up to the root, gives zero everywhere. The radial and mixed components of the difference vanish by $dw=0$ and $a>0$ away from the pole. The cofactor relation then gives its remaining component everywhere in the positive interior, and continuity suffices at both ends. This proves uniqueness and consequently convergence of the original sequence, including its circular row (1). It also shows that any other smooth pole-regular Jacobi state continuous through the root with the same physical mixed variation has the same tensor: its primitive exists by Codazzi, and the boundary constant can be chosen to give $\phi$.

At a strict interior point take arbitrary smooth symmetric $\phi$ in (1). Small $t$ of either sign are admissible. Sums and multiples of the resulting solutions of (14) belong to the same regularity class and have the corresponding sums and multiples of the primitive data. Uniqueness proves linearity; constant data give the zero tensor. For joint continuity at interior points, suppose $(Q_i,\phi_i)\to(Q,\phi)$ smoothly. For each $i$ choose $t_i\ne0$, $|t_i|<1/i$, small enough that both points are admissible and the difference quotient approximates $DC[Q_i]\phi_i$ in the first $i$ output seminorms within $1/i$; the fixed-base assertion already proved supplies this choice. Applying (1) proves convergence of those differentials. The smooth function spaces are metrizable, so this sequential statement gives joint continuity. This proves the assertion for the complete physical input without a finite-mode truncation.

## A smooth receiving arc with globally finite-order data

Let $I$ be an open material arc, and let the true inputs $Q_i,Q_i+t_i\phi_i$ lie in a common R399 box, globally even and $\pi$-periodic with common $C^{1,1}$ bounds. Suppose $Q_i\to Q$ in $C^1$ globally and in $C^\infty_{\rm loc}(I)$, $\phi_i\to\phi$ in $C^1$ globally and in $C^\infty_{\rm loc}(I)$, and $t_i\to0$, $t_i\ne0$. Both limiting data are understood with these symmetries. The actual circular quotients in (1) converge in $C^\infty_{\rm loc}(I)$ to the circular row of a unique bounded-primitive, finite-collar-energy Jacobi state with primitive trace $\phi$ in $L^2$ and a regular pole. The uniqueness is for the whole disk. The same convergence holds for each finite physical jet on compact subarcs, with a possibly shorter collar at each order. In particular, this applies when the base and variation have only finite regularity away from the receiving arc. For smooth curves of admissible inputs these are genuine directional derivatives on the receiving arc.

First localize the estimates preceding (7). The primitive comparison, (2), and the R414 mean bound are still global. The estimate on $\delta\lambda/t$ in (3) holds in the local $H^{-2}$ sense on any ambient compact subarc of $I$: multiply by a supported cutoff before applying the smooth multiplier bound, and extend the resulting coefficients smoothly by a larger cutoff. R416 supplies these uniform individual physical bounds there. To check that the needed mass-label arcs stay in these material arcs, R413 compactness and uniqueness give uniform convergence of the individual root $P$ to the base $P$ and hence of the root maps and their inverses, with positive uniform Jacobians. The drifts $|\vartheta_{j,y}|$ are bounded on the common full collar. Thus finitely many nested compact subarcs of the base preimage of $I$ remain in common smooth material regions for a sufficiently short strip. The individual mass-coordinate derivatives are uniformly bounded on these regions by R416, including after the common rescaling.

The odd primitive $\delta\alpha/t$ still has the global $H^{-1}$ bound following (2), since its definition only uses $P_j$ and the spatially constant $\tau_j$. In (5), pullback in the dual integral for tests on a smaller arc uses the Jacobian and finitely many derivatives of the inverse *only on the larger arc*. In particular it gives a local $H^{-1}$ bound for the initial $u$. In the equation for $u_y$ multiply by a fixed angular cutoff $\chi$ in that arc. There is no spatial derivative in that equation. The smooth multiplier $l$ may be extended from $\operatorname{supp}\chi$ and the pulled-back $\delta\lambda/t$ has the local $H^{-2}$ bound just proved. Gronwall gives the local bound on $u,u_y$ throughout the strip. Differentiation on a smaller arc gives the local $H^{-3}$ bound on $\sqrt K u_\beta$, then (6) gives that on $j$. These are local distribution bounds: multiplying any of these quantities by a smooth cutoff supported in the region gives the stated global norm on the label circle.

Here are details of the subsequent local iteration, since an unlocalized divided difference need not have a uniform negative norm off the arc. Maintain for every cutoff compactly supported in the old arc block bounds of order $s$ on all four quantities $u,u_y,\sqrt K u_\beta,j$ after multiplication by the cutoff. They hold initially at $s=-3$. For any such $\chi$ the energy variables of $\chi u$ have the same old order, since $\sqrt K(\chi u)_\beta=\chi\sqrt K u_\beta+\sqrt K\chi' u$. Applying (11) to $\Delta_N(\chi u)$ yields the improved old bulk order $s+2/3$ and trace order $s+1/3$ for cutoffs of $u$. For the finitely many low blocks the localized bounds from (5)–(7) apply.

For the new estimate write (6), (8), (9) directly for $\widehat u=\chi u,\widehat j=\chi j$. Extend their individual smooth coefficients from a neighborhood of $\operatorname{supp}\chi$ by periodic smooth functions, preserving positivity of $J_1,Z_1$; for example extend each positive coefficient by interpolating with a positive constant. In (6) there is just the additional term $-b a^2 Z_1(S_1+S_0)\sqrt K\chi' u$, of old bulk order $s+2/3$. The initial $\widehat j(0)=\chi(\tau_1-\tau_0)/t$ now has uniformly rapidly decaying nonzero blocks. The two hatted fluxes of (8) are $\chi F_1,\ \chi F_2+a^2 K Z_1\chi' u$, so their divergence equals
$$
 \chi' F_2+\partial_\beta(a^2K Z_1\chi' u).
$$
The first term has old bulk order $s$ by (8) on the old arc. In the energy test it is paired with the undifferentiated $\eta^2\Delta_N\widehat u$ of old order $s+2/3$, at cost $O(N^{-2s-2/3})$. For the second term integrate by parts in angle and put one $\sqrt K$ on each factor. This costs at most $C_s N^{-s-2/3}E_N$. Products here always use a further supported cutoff equal to one near $\operatorname{supp}\chi'$ before application of (10). At the bottom the flux is
$$
 -\partial_\beta(m\widehat u+\chi f)+\chi'(m u+f).
$$
The new undifferentiated term has old trace order $s+1/3$, by (11) with a cutoff on the old arc. Extend $m$ and $\chi f$ smoothly for (12). The energy conclusion (13) therefore still holds: in the Volterra inequality the additional order $s+2/3$ exceeds $s+1/3$, and all additional energy errors are of the orders just displayed. Every Fourier projection in this proof acts on a supported, already localized unknown or source. No uniform estimate on a divided difference outside the smooth arc is used. On the region where $\chi=1$ this gives the new order $s+1/4$ for the energy variables; (11) already gives it for $u$. To recover the statement for further supported cutoffs one multiplies these global hatted quantities by the further smooth cutoff and uses (10) and the local bounds. Finitely many nested arcs and strips now give each prescribed order and the local jet compactness as above.

It remains to identify these limits on a common disk when its entire root need not be smooth. Write $w=\delta q/t$, uniformly bounded by primitive comparison. Use the mass coordinate $\beta$ of the **averaged** tensor $S=(II_1+II_0)/2$ as in [R415(2)–(7)](R415-true-rim-circular-moment-differentiability-under-interior-metric-control.md), before any rescaling of its period. Write its material angle as $\theta(y,\beta)$, $z=w(y,\theta(y,\beta))$ and $\ell(\beta)=\phi_i(\theta(0,\beta))$. Both $\ell$ and its weak angular derivative have uniform bounds since $\phi_i$ has bounded $C^1$ norm and the angular Jacobians are bounded. In these coordinates the symmetric energy is $\int(h z_y^2+k z_\beta^2)$, where $h=J/(aA)$, $k=\det S/(aAJ)$, $r=B/(aA)$ is the skew coefficient, and $A,B,C$ here denote entries of $S$. In the full common collar
$$
 h\ge c,\qquad k\le C_1,\qquad |r|/\sqrt h\le C_1
$$
because $B^2\le AC$, $\det S\le AC$, $a,J$ have positive upper and lower bounds, and the shape is bounded.

Test the paired equation R415(2) by $\eta^2(z-\ell)$ in these mass coordinates, with a radial cutoff equal to one near the root and supported on the common collar. The principal contribution is the symmetric energy minus $\int\eta^2\ell_\beta(r z_y+k z_\beta)$, up to the orientation convention on the skew term. The latter costs an arbitrarily small fraction of the energy plus a uniform constant by the last display. The terms with $\eta'$ occur on a strictly positive compact band; there all averaged coefficients are bounded and elliptic, so they cost another small energy fraction and a constant by the uniform bounds of $w,\ell$. In the lower-order term integrate $b\,w_y\eta^2(w-\ell(\beta(y,\theta)))$ at fixed $\theta$. The part with $w_y w$ integrates by parts using $w^2/2$; the part with $w_y\ell$ also integrates by parts, with bounded derivative of the lift since $|\beta_y|_\theta=|\theta_y/\theta_\beta|$ is bounded. The resulting integrals and endpoint terms are bounded. To justify the lower endpoint of the principal test, integrate first on $y\ge\epsilon$. For every fixed pair $F=-a\,\delta C/t$ is bounded up to the rim, and $w-\ell\to0$ uniformly along mass lines for that pair, so its boundary term vanishes as $\epsilon\downarrow0$ before taking limits over pairs. This proves on a smaller common full collar
$$
 \int (h z_y^2+k z_\beta^2)\le C_2,\qquad
          \|w(y,\cdot)-\phi_i\|_{L^2(d\theta)}\le C_3\sqrt y.     \tag{15}
$$
For the second estimate integrate $z_y$ from zero using $h\ge c$, then use the bounded angular Jacobians and $|\theta(y,\beta)-\theta(0,\beta)|\le C y$ together with the uniform Lipschitz bound on $\phi_i$.

On every compact positive part the scalar and tensor arguments at (14) still apply, including the regular pole. Any subsequential limit inherits the base energy by lower semicontinuity on strict bands in the original variables, followed by exhaustion, and has trace $\phi$ in $L^2$ by (15). The difference of two such limits has zero $L^2$ trace and finite base energy. R415's homogeneous uniqueness proof applies to this base: it uses $K\asymp y$, the R413 uniform $C^\gamma$ bounds for some $\gamma>1/2$, $C\ge c$, and Lipschitz $B(0)=Q'/a_*^2$, all available for the stated R399 base. Hence their primitives and tensors agree everywhere in the interior. The local smooth jet limits are uniquely determined by this same interior state. This proves the receiving-arc assertion. It gives joint continuity of the resulting differential in the stated global and local topologies at interior points for directions belonging to the underlying input space (use the same diagonal choice as for (1)).
