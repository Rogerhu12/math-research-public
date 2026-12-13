# The full nonlinear Airy disk with a translated material perturbation on the closed critical strip

**Proved.** On the [modified Airy sphere](R940-the-closed-Airy-sphere-admits-a-common-static-right-inverse-of-single-exponential-phase-cost.md) one can use the [nonlinear polar equation](R940-a-nonlinear-polar-equation-uniform-to-the-critical-complex-angle-with-the-value-at-the-pole-fixed.md) on the **whole polar disk**, from the joining circle $y=1$ to the pole. Write $A$ for the Cartesian second form of the actual fixed base at the pole. We keep this tensor fixed in the frame moving with the base translation. We construct a map with the same input sequence $p$ and the same output modes at $y=1$ as the [polar response without angular reflection](R940-one-odd-stress-test-for-the-closed-Airy-sphere-including-the-full-polar-disk.md), with the following additional features.

* The material metric can be changed by (2), (3) of the nonlinear polar equation, using the **same static** profiles for all real phases. The support and regularity bounds there apply. We allow the profiles from the [three-row price](R940-a-common-sharp-strip-for-the-two-closing-rows-and-the-pole-ratio.md) with their fixed power sufficiently large and their high-frequency threshold increased as needed.
* Two scalar outputs $C$ are added. When they vanish, the regular disk with the changed metric and center tensor $A$ gives the returned traces, including **both** means. Conversely a nearby regular disk with that fixed center and the prescribed input gives the same outputs and $C=0$. The equivalence holds also for the differential at the base.
* With zero material perturbation the ordinary disk output at every nearby input is **unchanged**. The two additional outputs are then locally invertible linear combinations, with input-dependent coefficients, of the two changes of the independent pole entries. In particular they impose the pole ratio and the orientation fixing the angular phase.
* For any sufficiently small fixed base amplitude in the closed construction, this map extends to the closed phase strip $|\operatorname{Im}\tau|\le\tfrac12\log(1/\mu)$ of the [polar cost estimate](R940-the-two-phase-inverse-at-the-anisotropic-pole-costs-only-a-polynomial-beyond-its-geometric-factor.md). The top spatial norm of the linearized boundary response has the same small-coefficient estimate with only a low norm of the interior sources. Phase differentiation costs the corresponding angular differentiation of the profiles, apart from chain rules for the external input sequence.

The new constants are actual conditions. The map by itself does not remove them, or solve the remaining equations and scalar rows on the rest of the sphere.

## A virtual disk with a source on one small annulus

Use the geodesic Cartesian coordinates $x=R X$, $\rho=|X|$ of the nonlinear polar equation, choosing $R$ so small that the disk $\rho\le 5$ is well inside the original terminal circle. Take the angular and mixed variables and the coordinate $y$ from (1), (3) of the modified sphere proof. On a disk with **unchanged** metric prescribe a small pair of Codazzi sources $J$ in the interval
$$
                          1\le \rho\le 3/2.                              \tag{1}
$$
They are supported there as $C^{4,1/4}$ functions on the whole scaled chart, with the Cartesian parity of (4) of the nonlinear polar equation. They enter the two solved curl equations of that proof:
$$
                       \mathcal D V=F_g(V)+J,                            \tag{2}
$$
where $V$ denotes the first two Cartesian entries of the virtual form. We suppress spatial and derivative arguments of $F$. The $22$ entry always follows from Gauss. Thus $J$ is the actual Codazzi defect in scaled Cartesian components. We shall solve for this source.

For the virtual disk the input $p$ consists of the free coefficients of $Q=U+iV_{\rm pol}$ at negative nonzero frequencies, with $V_{\rm pol}$ denoting the mixed disk field to distinguish it from the Cartesian $V$. The outputs are the positive coefficients and the complex mean. Frequencies are even. One uses real analytic maps in the real and imaginary parts before complexifying, so conjugate variables become independent in the holomorphic extension. Write $|p|_r=\sum_{j>0}(1+j)^r|p_j|$ and use the corresponding norm for the returns.

The analytic map $(p,J)\mapsto V$ with small inputs is given by the [polar integrals](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md), modified as in (3) of the modified sphere proof, with an additive inhomogeneity from (2). Indeed the curl defects transform as the two components of the covariant Codazzi tensor, and all further factors in converting to derivatives of $U,V_{\rm pol}$ depend only on the fixed profile. On (1) the transformations and their inverses are smooth and bounded at every fixed order, with constants allowed to depend on $R$. The radial support is compact in $0<y<1$. The inhomogeneity is bounded in the sum of absolute angular coefficients with the supremum in $y$ taken for each coefficient separately, by the $C^{4,1/4}$ norm of $J$. The mean of $V_{\rm pol}$ now solves
$$
                 y\partial_y (V_{\rm pol})_0+2(V_{\rm pol})_0=H_0(y)
$$
with a known compactly supported source from $J$. Its bounded solution is $y^{-2}\int_0^y s H_0(s)\,ds$. In particular nothing here prescribes a zero value for that mean at $y=1$. The pole subtraction and analytic contraction of the integral equations apply unchanged to these additive sources. The two entries of $V(0)$ in the Cartesian chart are analytic functions of the inputs by the same pole subtraction.

We will need the analytic dependence of $V$ in the $C^{5,1/4}$ norm on a fixed compact annulus containing $1\le\rho\le7/2$ in its interior. This follows from the integral map and interior estimates as follows. The low angular norm $|p|_0$ suffices. First obtain angular derivatives locally through order two by the integral estimates at the end of this proof, using a radial angular weight positive on this annulus and zero at the outermost circle, with weighted source through order two. The specified source has the required norm by four angular derivatives. In (3) of the modified sphere proof the two $y$ derivatives are solved in terms of the angular derivatives and the known sources. Thus the fields have bounded first and second derivatives there. The first-order elliptic estimates in the regularity section of the modified sphere proof apply on slightly smaller annuli to give $C^{5,1/4}$, since the source is $C^{4,1/4}$ and the coefficients are smooth functions of the unknowns and fixed data in this positive region. The same argument applies on a small complex input ball by absorption of small changes of the elliptic principal coefficients. Uniform local bounds give analytic dependence also in these norms. For detail, scalar Cauchy formulas in the input directions give coefficients bounded in each derivative and in the corresponding Hölder differences by the same Cauchy estimates, applying differences first to the pointwise formula and then passing to the derivative. The resulting series converges in the stated norm on a smaller ball.

## The anchored local solution and subtraction of the center change

Keep the cutoff $\chi$ of the nonlinear polar equation, equal to one through $3/2$ and zero before radius three. Use another smooth radial cutoff $\chi_1$ equal to one through radius three and zero before $7/2$. Extend the virtual form as a pair by
$$
             V_{\rm ext}=U_*+\chi_1(V-U_*),\qquad
                 E=\mathcal D V_{\rm ext}-\chi F_g(V_{\rm ext}).        \tag{3}
$$
Here $U_*=(A_{11},A_{12})$, fixed independently of $p,J$. The field $E$ vanishes for $\rho<1$, by (2), and outside $\rho\le7/2$. On the intermediate annulus it is $C^{4,1/4}$ and analytic in $p,J$. Its size in the source norm of the nonlinear polar equation at the base is small by choice of $R$: on the annulus $V-U_*=O(R^2)$ with the needed scaled first derivatives by the center expansion and half-turn symmetry. Nearby inputs are then allowed by continuity at fixed $R$.

Use (4) of the nonlinear polar equation on the plane, with the modified metric $g+h_\tau$ near zero, the same $E$, and the prescribed pole entries $U_*$. Denote this solution on real phases by $U$, and its constant at infinity by $U_*+C$. Thus $C$ is one of the outputs. On the exterior annulus use the analytic extension of $U$ from that proof. It is available in $C^{5,1/4}$ on compact annuli in $\rho>3/4$ by the same elliptic estimates applied to the equation there with source $E$ (the angle change can be chosen zero on a neighborhood of $\rho\ge3/4$). Norm continuity and analytic dependence at this order follow also by the equation for differences and interior estimates, starting with the low norm continuity in that proof.

A correction for a varying center is useful even though $A$ is to be fixed at an actual solution. Solve a second, **ordinary** local problem
$$
           \mathcal D Y=\chi F_g(Y)+E,\qquad Y(\infty)=U_*+C             \tag{4}
$$
with no prescribed value at zero. Work in $C^{1,1/4}$ on the radius-four disk with bounded extension to the plane. The constant plane Cauchy inverse of $\mathcal D$ with zero limit at infinity has bounded norm on compactly supported $C^{0,1/4}$ sources into this space by the interior Cauchy estimate and integrability of the kernel. Add the constant $U_*+C$. The nonlinear derivative near $U_*$ has norm $O(R^2+\|Y-U_*\|_{C^{1,1/4}})$ at the fixed $g$ by the same coefficient calculation as (10) of the nonlinear polar equation. This gives an analytic contraction for small $R$, $E$, $C$. In particular
$$
                Y\big|_{C=0}=V_{\rm ext},\qquad
             D_C Y(0)=I+O(R^2+\|Y-U_*\|_{C^{1,1/4}}).                  \tag{5}
$$
In the first equality the virtual extension belongs to the uniqueness ball: near zero the analytic polar map gives a Lipschitz field with its regular Cartesian value, and the elliptic argument of the modified sphere proof gives the $C^{1,1/4}$ bound. Uniformly for nearby inputs one can also apply that argument on the inner disk where $J=0$, using the weighted polar norm and the scaled estimates. Alternatively the $C^{1,1/4}$ contraction solution at $C=0$ is unique among nearby Lipschitz solutions: subtract the equations and use the $L^2$ gradient estimate and local $H^1$ estimate of the constant plane inverse on compact sources, absorbing the small principal and lower terms. The virtual extension is close in Lipschitz norm on this scale by the polar derivative bounds. In (5) the derivative is taken at fixed $E$.

Set $D=U-Y$ **on the exterior annulus**. If $h=0$ then $D=0$ for all nearby virtual data, even when the virtual disk has the wrong pole tensor. Indeed $U$ and $Y$ have the same equation and the same value at infinity. For real phases use the just stated uniqueness in the Lipschitz ball from the bound $\mathcal C^1_1$ on $U-U_*$. The identity continues to the whole strip and the small complex input ball; it also follows by the unchanged annular outputs under (11) of the nonlinear polar equation for $h=0$. For these zero material data the two constants satisfy
$$
            C=-(I+\text{small})^{-1}(V(0)-U_*),                         \tag{6}
$$
where the matrix before inversion is the integral of the derivative in (5) along the segment from $0$ to $C$ at fixed $E$. This follows from $Y(0)=U_*$ for this choice of $C$ and $Y(0)|_{C=0}=V(0)$.

## Gluing and eliminating the annular source

Choose a smooth radial $\xi$ equal to one on a neighborhood of $\rho\le1$ and zero on a neighborhood of $\rho\ge3/2$. Define on (1)
$$
 \begin{aligned}
    \mathcal Q(p,J,h,\tau)
     &= F_g(V+\xi D)-F_g(V)\\
     &\quad-\xi\{F_g(V+D)-F_g(V)\}-[\mathcal D,\xi]D.                     \tag{7}
 \end{aligned}
$$
All occurrences of $F_g$ include first derivatives of their field arguments. This expression vanishes wherever $\xi$ is locally constant equal to zero or one, so extend by zero off (1). It is analytic into the source space for $J$. As just proved it vanishes identically for $h=0$ and all nearby $p,J$. In particular its $J$ derivative is zero there. For sufficiently small material data,
$$
                             J=\mathcal Q(p,J,h,\tau)                    \tag{8}
$$
has a unique small analytic solution by contraction on the source space. The bound is uniform on the closed strip by the uniform estimates of the nonlinear polar equation and their input differentials. The ordinary returned data are those of the virtual disk with this source. Also return $C$ evaluated after (8).

To prove exactness take real phases and $C=0$. By (5), $Y=V_{\rm ext}$, so $D=U-V$ on (1). Subtracting the two local equations there gives
$$
                     \mathcal D D=F_g(V+D)-F_g(V),                       \tag{9}
$$
since $\chi=1$ there and the material perturbation is supported within $\rho<1/4$. Use $U$ inside $\rho\le1$, $V+\xi D$ across (1), and $V$ outside. The Codazzi defect in (1) is exactly $J-\mathcal Q$ by (2), (7), (9). Inside, $E=0$ and the actual changed metric was used; outside, (2) has zero source. Gauss holds by reconstruction and gives matching of the remaining entry wherever the first two agree. In the inner disk $U$ is Lipschitz across the pole and solves the equations there weakly by continuity and bounded gradients. The real metric change has derivatives through order four and the required Hölder bounds at zero by (3) of the nonlinear polar equation, using the six powers of decay. It follows from the same local elliptic argument that the form is at least $C^{1,1/4}$ there. The positive definite forms near the base and exact compatibility give an immersion on the simply connected disk by frame integration with the chosen center value. The outermost trace is that of the virtual disk, as asserted.

Here is the converse, including a check on the artificial extension at infinity. Suppose a nearby actual disk $Z_{\rm act}$ in the same regularity class has the prescribed center value and input coefficients, and write $Z_0$ for its two Cartesian entries in the small chart. For real phase solve for a pair $D_0$ decaying at infinity,
$$
 \mathcal D D_0=\chi\left\{
       F_{g+h_\tau}\big(Z_0+(1-\xi)D_0\big)
                       - F_g\big(Z_0-\xi D_0\big)\right\}.                \tag{10}
$$
Both occurrences of $Z_0$ are in the radius-three disk only. This has a unique small $C^{1,1/4}$ solution by the same constant inverse as (4), since on this scale the derivatives of the two nonlinear terms in $D_0$ are small for nearby data. For clarity, after subtraction of the principal part the first derivative coefficients are small in $C^{0,1/4}$ and the lower terms cost $O(R^2)$ plus the small field increments and scaled first derivatives, as in (10) of the nonlinear polar equation. The fixed cutoff derivatives are bounded in this chart. Higher regularity on (1) follows by ellipticity.

Take the virtual form entries $V=Z_0-\xi D_0$, extending by the actual disk outside. Define its $22$ entry by the unchanged metric. Equation (10) with $\xi=1$ gives (2) with $J=0$ inside radius one. Outside radius $3/2$ this is true from the actual disk. Thus its defect $J$ is supported on (1); there the equation and the same product rule as (9) give exactly (7) with $D_0$ in place of $D$. The virtual form is the unique small solution of its disk integrals with the given input and this source. For that identification the regular $C^{1,1/4}$ virtual tensor near zero has the polar limiting value and the $O(y)$ remainder in the absolute angular norm, by the scaled angular bounds of the homogeneous virtual equation there. In detail the scaled Cartesian difference from its central value has $C^{1,1/4}$ size $O(\rho)$ and hence the sum of absolute angular coefficients is $O(\rho)$ with coefficients bounded separately by $C\rho(1+|j|)^{-1-1/4}$. The stronger bounds away from the center hold on compact annuli. At the joining circle use the same small angular class as for the prescribed disk input and returned traces.

The field $V_{\rm ext}+D_0$ solves the local anchored equation with (3) as source, by (10) and $\chi_1=1$ throughout the support of $\chi$. It has the correct center and limit $U_*$ at infinity. By uniqueness it is $U$ and $C=0$. Hence $D=D_0$ on (1), proving (8) and the claimed converse. All these arguments also apply to a first-order perturbation at the base: one may use pairs with a formal coefficient of square zero in (2)–(10), since every contraction has invertible linearized equation and the algebraic verification uses only product and chain rules. Thus the differential equations with the two vanishing outputs give precisely the physical variations with both pole entries fixed. With determinant at the pole fixed and the two eigenvalues distinct, the diagonal entry change is a nonzero multiple of the logarithmic ratio change, and the mixed entry change a nonzero multiple of the infinitesimal axis angle. This identifies the two center rows, allowing changes of basis of the equations.

## Uniform angular estimates with a low-regularity interior source

We give details of the norm estimate used above. It is also useful when using this map with differentiable data on the rest of the sphere. Use a fixed smooth Lipschitz function $0\le b(y)\le1$ and replace $(1+|j|)^r$ in the absolute angular norm of the pole integrals by
$$
                         w_j(y)^r=(1+|j|b(y))^r .
$$
As usual take the supremum separately on each coefficient before summation, and on the polar remainder use division by $y$. For interior regularity one may take $b$ zero at $y=1$ and one on an interior annulus, with the indicated differentiated source norms. For the output estimate take $b$ identically zero on an open neighborhood of the source and one near $y=1$. Then the weighted norm of the additive inhomogeneity is bounded by its low norm at every $r$.

The two facts needed for the old estimates are as follows, for any fixed nonnegative integer $r$:
$$
 \begin{aligned}
     w_{i+j}(y)^r&\le 2w_j(y)^r+C_r |i|^r &&(r>0),\\
     w_j(y)^r&\le 2 w_j(s)^r+C_r |j(y-s)|^r &&(r>0).
 \end{aligned}                                                          \tag{11}
$$
In the first inequality the last term may be $C_r(|i|b(y))^r$. Use $(a+c)^r\le2a^r+C_r c^r$ and the Lipschitz bound. In the integrals for $|j|\ge4$ the worst kernels after the pole subtraction and division by $y$ are bounded by
$$
            C(1+|j|)\exp(-(|j|-3)|\log(y/s)|)\,ds/s.
$$
Their integrals are uniformly bounded. Their integrals times $|j(y-s)|^r$ are bounded by $C_r$ since $|y-s|\le|\log(y/s)|$. Hence the second inequality in (11) attaches the high norm at the source point with an absolute multiplier, plus a multiple depending on $r$ of just the low norm. The same reasoning treats the homogeneous input $y^{j-2}p_j$ with $s=1$ and no integral since $y^{j-3}|j(y-1)|^r$ is bounded. The modes of order at most two are bounded by their low estimates times $C_r$.

In the first inequality use $j$ for the index of the differentiated unknown. For the background field in a product instead use a symmetric allocation: in a product of $N$ factors choose an index with largest weighted frequency and charge at most $N^r$ times its norm, summing the $N$ possible choices. The convergent analytic series in the polar equation then give bounds for the differential with coefficient of the high unknown norm bounded by an absolute constant times the small low norm of the background, plus the uniformly small coefficient perturbation from (1) of the modified sphere proof. To see the estimate also for the undifferentiated solution, express the nonlinear terms minus their values at zero as integrals of their derivatives along the radial segment of the fields, or separate the convolution into the following two cases. If the sum of the other weighted frequencies is at most $(2^{1/r}-1)$ times the largest, charge at most twice the high norm of that factor. Otherwise a second weighted frequency has size at least $c_r/N$ times the largest. In that case use the bound by $C_r N^{2r}$ times two norms of order $r/2$. Interpolating each between order zero and order $r$ alone would not yield a small coefficient independent of $r$. Instead, for $r\ge2$ use the already bounded first norm on one such factor and the norm of order $r-1$ on the other. For $r=1$ the ordinary triangle inequality suffices. This gives finite higher bounds by induction after the absolute small coefficient is absorbed. Equivalently, in obtaining the tame estimate in the data, interpolate these products of the data norms between zero and $r$ at total degree $r$, with constants depending on $r$; the induction has already eliminated the high unknown term there. The polynomial factors in $N$ are summable by the low analytic convergence on smaller balls. The pole subtraction uses the numerator identity (8) of the polar map and its added $O(y^\delta)$ coefficients, so each such term has a remainder factor or an explicit vanishing coefficient for the division by $y$.

It follows first for the virtual fields by iteration and then for their differentials by the first allocation in (11) that their weighted norms of order $r$ are bounded respectively by
$$
 \begin{aligned}
           &C_r(1+|p|_r+\|J\|_{C^{4,1/4}}),\\
           &C_r\big(|\dot p|_r+
                   (1+|p|_r)(|\dot p|_0+\|\dot J\|_{C^{4,1/4}})\big)
 \end{aligned}                                                          \tag{12}
$$
in the output choice of $b$. Smallness of the base low ball can be taken independent of $r$. For each fixed finite range of $r$, the simpler allocation with $C_r$ multiplying the low smallness and a smaller initial neighborhood works as well. The positive outgoing coefficients and the two means contain no direct high-order copy of the incoming data in the unperturbed linear pole equation. Consequently for the return map $\mathcal B$ after (8),
$$
 |\dot{\mathcal B}|_r
       \le \varepsilon_0|\dot p|_r+
          C_r(1+|p|_r)(|\dot p|_0+\|\dot h\|_0),                        \tag{13}
$$
where the coefficient of the top term comes from the small polar nonlinearity and the small radial profile change. It can be taken uniformly small as needed for the [coupled inverse](R940-the-coupled-Airy-inverse-including-the-mean-resonance-and-elliptic-side-terms.md). In (13) the derivative of the eliminated $J$ only costs $C_R(|\dot p|_0+\|\dot h\|_0)$ by the low construction, including the interior choice of weights through order two. For the low estimate with no high norm, the term due to $\dot p$ in $\dot J$ vanishes at $h=0$ since (7) vanishes identically there. It is arbitrarily small relative to $|\dot p|_0$ by shrinking the allowed material variation for the fixed $R$. Hence also
$$
             |\dot{\mathcal B}|_0
                      \le \varepsilon_0|\dot p|_0+C_R\|\dot h\|_0.         \tag{14}
$$
The estimates apply to the complexified map on smaller balls in the stated strip. No high angular order of the source $J$ is required in (12)–(14).

Finally all outputs depend on $\tau$ at fixed $p$ by (11) of the nonlinear polar equation, since every other map used to determine $J$ is independent of the translation. The identity follows through the contraction for $J$ by uniqueness. Thus phase differentiation is given by (12) of that proof and the chain rule if $p$ also depends on phase. The estimates establish the full disk response with two additional conditions and control its influence on the terminal estimates. They do not by themselves give a right inverse for the remaining nonlinear phase equations.
