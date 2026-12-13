# Four moving stress rows have a common polar matrix and small unscaled errors on both edges

**Proved.** Use the four analytic outputs $b(h)(\tau)$ of the [augmented closed-sphere construction](R940-four-analytic-scalar-functions-on-the-critical-strip-suffice-for-the-whole-nonlinear-closed-sphere.md) and its true anchored polar tensor $A$. Choose $\gamma$ small enough, then $P$ sufficiently large as in the [moving polar expansion](R940-polar-expansions-uniform-on-the-closed-critical-strip-for-varying-metrics-and-codazzi-stresses.md). Use its norm (1) of index zero for polar loads and any fixed norm for the finite strip inputs. The ball about zero may be decreased. In the phase strip $|\operatorname{Im}\tau|\le s_*=\tfrac12\log(1/\mu)$ there is an invertible four by four change of rows $M(h)(\tau)$ with the properties below. It and its inverse are bounded, holomorphic in the interior, continuous on the closed strip and analytic on the indicated complex ball of loads.

Use the [four radial weights](R940-pole-direction-and-eigenvalue-ratio-separate-at-the-first-fractional-order-of-the-singular-stresses.md) on $\ell_m<r<2\ell_m$ with $\ell_m=m^{-P}/3$ for every sufficiently large $m$. Any fixed positive factor in place of $1/3$ works. Write $\delta=10/3$ and let the four columns be
$$
 k_{m,j}=\frac1{2\pi\ell_m^2}\,
            w_j(r/\ell_m)e^{-2im\theta}dr^2,\qquad 1\le j\le4 .          \tag{1}
$$
The weights $w_j$ are smooth with compact support in $(1,2)$ and dual against $s\,ds$ to $-4,\delta-4,\delta,2\delta$ respectively in the list
$$
           -4,\ -2,\ \delta-4,\ 0,\ 2,\ \delta,\ 4,\ \delta+2,\ 6,\ 2\delta.
$$
Duality to a degree means pairing to one with that power, and to zero with the other listed powers. Take the reflected copies on the south as before.

Then
$$
  M(h)(\tau)D b(h)[k_{m,j}](\tau)
         = e^{2im\tau}G_{m,j}+\mathcal E_{m,j}(h)(\tau),                 \tag{2}
$$
where the matrix $G_m$ is **constant in the loads and the phase**. Its first two rows are the polar ratio and direction principal coefficients at $-4,\delta-4$ from the four-row calculation, and zero on the last two columns. Its last two rows are the two regular polar coefficients at $\delta,2\delta$ from the [fractional calculation](R940-a-single-exponential-price-for-two-phase-rows-at-a-pole-with-fractional-radial-curvature.md), and zero on the first two columns. The corresponding central tensors can be taken to be any fixed real diagonal and mixed basis of the Gauss tangent plane at $A$. Each column includes the power $\ell_m^d$ at the selected degree $d$. Thus the least singular values of the two blocks are at least
$$
            c(1+m)^{-J}\mu^m\ell_m^{\delta-4},\qquad
            c(1+m)^{-J}\mu^m\ell_m^{2\delta},                             \tag{3}
$$
with a fixed $J$ independent of $P$. For the **unscaled columns** (1) the error satisfies, on the entire closed strip,
$$
    |(\mathcal E_{m,j})_{1,2}|\le C\ell_m^{-1/3},\qquad
    |(\mathcal E_{m,j})_{3,4}|\le C\ell_m^{27/4}.                         \tag{4}
$$
These bounds hold as uniform bounds on the analytic load ball. They include both boundary lines. The opposite angular modes give the conjugate matrices for real data with the same bounds. There is no factor $\mu^{-m}$ in (4). The phase dependence after removing $e^{2im\operatorname{Re}\tau}$ on either edge is generated solely by translation of the background loads. We give the differentiation rule below.

## Dependence of the observed rows on the inner problem

Work first on bounded real-part intervals as in the [nonlinear polar equation](R940-a-nonlinear-polar-equation-uniform-to-the-critical-complex-angle-with-the-value-at-the-pole-fixed.md). Denote its output map by $\mathcal T$; its arguments include a fixed outer source $E$, and its returns are two constants and a trace on a fixed annulus. The local plane equation has the shifted coordinate arguments
$$
        \Phi_\tau=(e^{if(\rho)\tau}Z_0,e^{-if(\rho)\tau}\bar Z_0)
$$
using $Z_0=X_1+iX_2$ on the scaled radius $\rho=r/R$. Write $\partial^\Phi$ for the two Cartesian derivatives in the original arguments represented by the inverse Jacobian. They commute, and integration by parts uses their negatives because the Jacobian determinant is one. Tensor components are in the original Cartesian indices.

In differentiating $b$ with respect to a polar load supported sufficiently close to the center, at each given phase the derivative is a bounded linear observation of the variation of $\mathcal T$ at **fixed** $E$. It is useful to verify this when the other parameters in the solve also vary. In (3),(7),(8) of the [full disk construction](R940-the-full-nonlinear-Airy-disk-with-a-translated-material-perturbation-on-the-closed-critical-strip.md), the dependence on the direct polar load is only through $\mathcal T$. The dependence of $E$ through the virtual source and boundary data is handled by the derivative of the contraction (8), followed by the linearized terminal map. With incident coefficients fixed, a variation of the two inner returns therefore gives known terminal data, including the two constants. The source norm $C^{4,1/4}$ there is controlled by the annular $C^{5,1/4}$ trace and the two numbers; the ordinary auxiliary solve (4) there is analytic. For fixed finite spatial orders, even high terminal norms of these known data are bounded by these same norms with constants depending on the chosen orders, by (12) of the full disk construction. In the full differential the incident data vary. The coupled linear solve and six scalar equations in the augmented construction give a bounded linear map from these known terminal data to the four $\dot b_i$. The approximate inverse there is exact at the solved fields because the omitted terms are proportional to the residual. It is also unique there, by the coupled contraction and the invertible finite system, with the indicated angle normalization. This proves the factorization, with complex analytic dependence of all these maps on the load ball by the contractions and finite inversions. Their bounds are uniform in the strip. No differentiation of a phase-dependent change of computational variables enters this observation. In particular the inner field before taking the observation always has the **same** center $A$.

## A punctured complex stress and its initial bound

For each such observation we define a distribution on $0<\rho<1/4$ by allowing an arbitrary smooth compactly supported symmetric Cartesian array $k$ in the differentiated inner equation. In that definition insert $k$ as the **already evaluated** change of the metric components, differentiating by $\partial^\Phi$. It need not extend off the real parameter domain as a function of the spatial arguments. For real phases this is the original variation after the angular chart change. For the translated profiles (1), on the whole complex strip this definition gives exactly the differential just described, by evaluating the analytic angular factors and using the original derivatives. In defining the distribution on general tests use half-turn projection. The background and equations respect this projection.

Let $T$ be the resulting tensor density, normalized against $dx_1dx_2$. It satisfies
$$
           L=\sqrt{\det g}\operatorname{cof}T,\qquad
          C^\Phi(L)=0,\qquad (\operatorname{cof}_g B):L=0,                \tag{5}
$$
where $C^\Phi$ denotes both Codazzi equations with the changed derivatives and $g,B$ the actual inner fields there. Here $\operatorname{cof}$ without subscript is the ordinary two by two cofactor on symmetric arrays. Indeed for a compactly supported covector $W$ and scalar $w$ in the punctured disk take the strain
$$
                 k_{ij}=\nabla_i W_j+\nabla_j W_i+2w B_{ij}.
$$
A compactly supported shape variation is
$$
           \mathcal L_{g^{-1}W}B+wBg^{-1}B-\nabla^2 w .                  \tag{6}
$$
These are identities for the linearized metric, Gauss and Codazzi equations, with the positive normal differential convention. They follow by differentiating the frame equations for the displacement with tangential covector $W$ and normal component $w$. They remain true here since the two changed derivatives commute, the original Gauss and Codazzi equations hold locally and all the algebra is bilinear. Equivalently one can integrate the complex frame equations locally by expressing the flat connection in the real parameter chart and applying the displacement calculation. The variation in (6) is the inner solution by uniqueness of the differentiated contraction with zero prescribed change of the center; it leaves every exterior output zero. Thus the distribution is divergence free and annihilates $B$, equivalent to (5) by taking the cofactor in two dimensions. Projection to the half-turn symmetry does not affect this test as the operations commute with that symmetry.

We show that $L$ is an actual field with the sufficient bound $O(r^{-6})$, uniformly up to the critical edges. For $t$ small take an arbitrary $k(x)=K(x/t)$ supported on $t<r<2t$. The forcing in the differentiated inner equation contains at most three derivatives of $k$. Its norm $\mathcal C^0_{1/2}$ of the nonlinear polar equation is bounded by
$$
                        C t^{-7/2}\|K\|_{C^{3,1/4}}.                     \tag{7}
$$
One pays $t^{-3}$ for the derivatives and $t^{-1/2}$ for the weight. The scaled coefficients and $\partial^\Phi$ matrices have uniform Hölder bounds by the low polar construction. In particular even the terms multiplying first derivatives of $B$ have bounded coefficients in scaled Hölder norm since the anchored remainder in $\mathcal C^1_1$ has that property. The linearized contraction therefore bounds the two numbers and the low annular trace by (7). On a neighborhood of the exterior observing annulus the linearized equation has no direct source. Interior elliptic estimates in this uniformly regular region give the same bound for its $C^{5,1/4}$ trace. This neighborhood can be taken in $\rho>3/4$ including the two end circles of observation. The local coefficients have the needed derivatives by the regularity argument of the full disk map. Thus (7) bounds the value of each observation.

After accounting for $t^2$ in the area this gives a scaled $H^{-5}$ bound $Ct^{-11/2}$ for $T$, by $H^5\subset C^{3,1/4}$ on fixed annuli. We detail the interior improvement to a uniform pointwise bound. The rescaled system in (5) after elimination of the last entry has leading symbol bounded below by $c t^\gamma$ on unit covectors, and scaled coefficients through order 14 bounded by powers of $t^{-\gamma}$ as in the moving expansion proof. For negative orders the loss in elliptic regularization on a smaller annulus is again at most a power of $t^{-\gamma}$. To see this, localize to balls where the principal coefficients differ from the frozen constants by at most a small multiple of $t^\gamma$, with ball radii bounded below by a power of $t^\gamma$ by the first derivative bounds. Cut off the coefficient deviations on a slightly larger ball and use a torus of fixed size. Derivatives of cutoffs and coefficients through each required finite order cost only further such powers. The first $H^1$ estimate follows by freezing and absorption. For a compactly supported field of order $H^{-k}$ whose equation is in the same space, apply the estimate to $\langle D\rangle^{-k}$ of it, $1\le k\le5$. The commutator is bounded by the $H^{-k}$ norm times a polynomial cost, since
$$
     |\langle\xi\rangle^{-k}-\langle\zeta\rangle^{-k}|(1+|\zeta|)
            \le C_k\langle\xi-\zeta\rangle^{k+1}\langle\zeta\rangle^{-k}
$$
by the mean value bound for nearby frequencies and the triangle inequality otherwise. The weighted absolute coefficient sum for the smooth multipliers is bounded by their derivatives through $k+4$. Cutoff terms have order zero, so the procedure gains one derivative at a time on nested annuli. From $L^2$ use the positive order estimates in the moving expansion proof through $H^2$ and embed into continuous functions. The same bounds apply to (5)'s algebraic conversion. The total is $O(t^{-11/2-M_0\gamma})$ with a fixed $M_0$ independent of the small exponent. Take $\gamma$ sufficiently small to obtain $O(t^{-6})$. Local holomorphicity and continuity to the edges hold first weakly by the definition and then for the fields on punctured compact sets by the interior estimates. For example use bounded first derivatives there to approximate point values by smooth local averages. These arguments are uniform on the small complex load ball.

## The real singular subspace and the regular complement

In this section take real phase and real background loads, and undo the real interior coordinate change. Denote by $\mathcal O$ the four exterior observations just constructed, as a linear map on solutions of the inner differential through their traces and constants. The following argument is local and uses the **actual** background inner solution. In addition to the anchored differential, solve its version prescribing zero limit at infinity instead of zero center variation. This is possible on the same small disk by the ordinary Cauchy inverse with no subtraction at zero and the small-coefficient estimate for (4) of the full disk proof. In the real chart the base metric is now changed by the small material data, preserving that estimate. The local solution is $C^{1,1/4}$; the polar equation at real phase gives this regularity at the center by the elliptic estimate there. The needed coefficient smallness follows also by shrinking the data at fixed $R$ around the original $O(R^2)$ scaled background.

Write $Y(k)$ for this zero-limit solution of the inhomogeneous differential and $H z$ for the homogeneous solution with center entries $z\in\mathbb R^2$ and free limit. The latter is obtained by varying the constant at infinity and inverting its map to the center: this derivative is near the identity, as in (5) of the full disk proof. The actual anchored solution of the variation is exactly
$$
                      Y(k)-H(Y(k)(0)).                                  \tag{8}
$$
All statements about the off-pole input here concern compactly supported variations of the metric in the region where the local equations are the actual geometric equations. For such data the $C^{1,1/4}$ solutions are admissible in the scaled anchored inverse by the same first derivative bounds.

We verify two important properties of (8).

* Every component of $\mathcal O Y(k)$ has a regular stress at the center.
* The two entries $Y(k)(0)$ have, in the normalized ratio and axis combinations of the four-row calculation, the two independent principal stress parts there with error $O(r^{-2})$.

For the first claim solve the local strain equation for a covector $W$ and normal component $w$ as in (8) of the modified sphere proof. Its $H^1\times L^2$ bound is unchanged: eliminating the normal component gives the same elliptic symbol frozen at $A$, with a small leading perturbation and small scaled lower term. The actual metric and $B$ have the necessary regularity by the interior elliptic argument, since (1) in the moving expansion proof changes the metric only at high order. Localize the displacement to zero in a fixed annulus strictly inside the inner disk. The remaining metric input is supported on that fixed annulus, bounded in $C^{3,1/4}$ there by $C\|k\|_2$ by homogeneous interior estimates and the cutoff formula (9) of the modified sphere proof. The localized displacement has compact shape variation (6) and so contributes **zero** to $\mathcal O Y$, which imposes no center condition. The response to the remaining annular input is bounded by $C\|k\|_2$ by the ordinary inverse. Consequently $\mathcal O Y$ extends as an $L^2$ density across zero. It annihilates strains supported through the center as well, by the same cutoff argument or by applying the zero-limit equation to the compactly supported shape (6). More explicitly one may define the extension on all $L^2$ inputs by the cutoff construction; for any smooth compact displacement the difference from the cut-off solution of its strain is another displacement compactly supported in the inner disk, with regular shape variation solving the annular test equation. Thus the extension satisfies (5) across zero and elliptic bootstrapping gives $C^{2,\alpha}$ there, for example for $0<\alpha<1/4$. This reasoning excludes an extra order $-2$ singularity invisible in the principal-part test.

For the second claim use the same strain solution and cutoff. The remaining fixed-annulus input has center response bounded by $C\|k\|_2$. Thus the leading singular terms of $Y(k)(0)$ are those of (6) at zero for the strain solution. We specify why the [ratio proof](R940-the-logarithmic-pole-ratio-has-an-independent-singular-stress-on-the-closed-Airy-sphere.md) and the [direction proof](R940-pole-direction-and-eigenvalue-ratio-separate-at-the-first-fractional-order-of-the-singular-stresses.md) apply to the changed germ here. In the unchanged principal axes use the two linear coordinates on the variation tensor
$$
         \frac{\dot B_{11}}{\lambda_1}-\frac{\dot B_{22}}{\lambda_2},
                   \qquad -\frac{2\dot B_{12}}{\sqrt{\det A}} .           \tag{9}
$$
The missing entry at zero is recovered by linearized Gauss with zero direct change there. For a probe $k(x)=K(x/t)$ off zero the solution of the strain equation has norm $O(t\|K\|_2)$ and the scaled interior estimates on the inner source-free disk of radius comparable to $t$ give bounded $w(0),\nabla W(0)$ at that scale for bounded smooth $K$. Half-turn symmetry gives $W(0)=0$. Thus the only term in (6) at zero costing $t^{-2}$ is $-\nabla^2 w(0)$. The comparison with the frozen planar inverse in the ratio proof uses just the following orders in the small coordinate disk:
$$
          B-A=O(r^2),\qquad \Gamma_g=O(r),
$$
including the needed scaled derivatives on punctured annuli and two ordinary derivatives at zero. They follow from (3) of the moving expansion proof and the metric expansion. For clarity, the error in the frozen strain right side is bounded by $C(r^2|w|+r|W|)$ plus the fixed cutoff terms. Against the kernel bounded by $Cr^{-4}$, outside a disk of radius comparable to $t$ this costs $O(1)$, by Cauchy–Schwarz, $\|w\|_2+\|\nabla W\|_2=O(t)$, and $\|W/r\|_2\le\|\nabla W\|_2$ from the odd Cartesian components of $W$ on each circle. In the smaller disk the scaled error has $C^{2,\alpha}$ norm $O(t^2)$ by the homogeneous interior estimates. Rescaling the constant second-derivative response on smooth data there thus costs $O(1)$ as well. This last bound uses the ordinary order-zero planar strain inverse followed by two derivatives, or the Cauchy estimate with the two derivatives moved onto the localized data. These are the error estimates of the planar comparison with the scale denoted by $t$. The constant kernel is unchanged, since it depends only on $A$. For the two normalized entries (9) it is
$$
      \frac1{2\pi\sqrt{\det A}}\operatorname{cof}D^2
             \big(\operatorname{Re}(Z^{-2}),\operatorname{Im}(Z^{-2})\big),
                  \quad Z=\sqrt{\lambda_1}x_1+i\sqrt{\lambda_2}x_2 .      \tag{10}
$$
The cofactor Hessian is taken on each component. The bounded scaled response error means an order $O(t^{-2})$ distributional error in the rescaled density. The pointwise estimate follows by the same annular elliptic estimates as for (7), now with a uniform real symbol gap: subtract (10) in (5); the scaled defect from the known terms is $O(t^{-2})$ since the leading coefficient change and the scaled lower term are $O(t^2)$. This proves the second claim. No global parity under angle reversal of the changed background was used.

It follows from (8) that the four observations at real phase are sums of these two singular rows and rows regular at zero. In particular every linear combination eliminating both principal parts is regular, even in the presence of varying inputs, provided the two leading columns have rank two. Indeed the coefficient matrix of the center contribution is exactly the one multiplying the two independent principal parts; removing it leaves only $\mathcal O Y$.

## Normalizing the four rows

Apply part 3 of the moving expansion theorem first to all four densities, using the crude bound (7) and (8)–(10). This gives a four by two matrix $S(h)(\tau)$ of principal coefficients relative to (10), analytic in the load ball and the phase strip, continuous up to its edges. To justify this statement for complex loads one can perform the Laurent extraction first for real loads and continue the finite coefficient compatibility identities as in the moving expansion proof. The identities hold for all real inputs on an open ball in the real form of the complex space. Analytic continuation along finite-dimensional slices gives them on a smaller complex ball. All operations making the coefficients there have uniform bounds by that proof.

At zero input the differential of $b$ is the invertible constant transformation of the four fixed rows established in the augmented construction. In using this fact on arbitrary local probes, one may equally differentiate the spatial equations at a single real phase and put the probe directly into the local polar equation at that phase. The same linearized equivalence, fixed gauges and six by six elimination apply to such compact probes. Alternatively it suffices to identify the local coefficients by meridian probes: the two independent principal angular functions in (10) and both regular fractional terms distinguish the four coefficients. In particular $S(0)$ is constant in $\tau$ and has rank two. At zero the kernel of the principal-coefficient projection among the four rows has the two independent central regular tensors of the modified sphere proof, since the waist gauge can only add a regular tensor to the odd singular row. Perform a fixed invertible change of rows so that the first two rows have identity leading matrix and the last two have zero leading matrix at the base. These changes can preserve the two angular parities. For small loads invert the top two by two block of $S$ and subtract the corresponding linear combinations from the last two rows to eliminate their principal coefficients. The operations are holomorphic and uniformly bounded on the closed strip.

By the real decomposition (8) the last two rows now extend regularly at the center for real phases and inputs. Part 2 of the moving expansion theorem therefore applies and gives analytic central coefficients with the same uniformity. Normalize their two by two matrix relative to fixed diagonal and mixed Gauss-tangent basis tensors by another left multiplication. It is invertible throughout a small ball by independence at zero. The total change of rows is $M$. For the top two rows part 3 of that theorem gives exactly the required universal terms at $-4$ and $\delta-4$. For the last two, part 2 gives the universal terms at $\delta$ and $2\delta$. This construction does not require extending a real orthogonal projection by conjugating coefficients at complex phases; it uses only matrix inversions and the stated linear coordinates. If the input respects angular reflection, the matrices intertwine the two parity actions by uniqueness of the coefficient extraction and the parity-adapted choice at zero.

The unshifted coefficients being extracted are intrinsic to the moving real chart. With $T_{-\beta}^*$ denoting real angular translation of the static input as in the augmented proof, they obey the same identity as $b$:
$$
            M(h)(\tau+\beta)=M(T_{-\beta}^*h)(\tau),\qquad \beta\in\mathbb R .
                                                                         \tag{11}
$$
Indeed on the real circle the actual metric loads in that chart are identical. The local coordinate change can be undone, the same augmented differential is solved there, and the unshifted coefficients of the observations agree. All extraction operations are fixed in that chart. By analytic continuation the identity holds on common strips and then globally by periodicity. This gives the claimed extension from the bounded real-part interval.

## Pairings and phase estimates

The physical area in the distribution formula is $dx_1dx_2=r\,dr\,d\theta$ since the argument change has determinant one and the metric multiplier was already included in the density. A physical homogeneous density term in the radial pairing has the form
$$
             r^d\sum_n a_n(h,\tau)e^{in(\theta+f\tau)}.
$$
The radial component is evaluated with the radial covector at the changed arguments. In (1) the translated angular factor is $e^{-2im(\theta+(f-1)\tau)}$. Consequently angular integration returns just $a_{2m}(h,\tau)e^{2im\tau}$ times the indicated radial power, since the $f$ terms cancel. For each positive radius this pairing is justified by the convergence from (2) of the moving expansion theorem. The radial weights kill the unwanted degrees exactly, including the potentially varying term of degree $-2$. All surviving coefficients are those just normalized, so the explicit parts in (2) and (3) follow from the fixed four-row determinant calculation. For the remainders the changed angular factor on the support has absolute value at most $\exp(Cm\ell_m^\gamma)$, uniformly bounded. The integral of the absolute normalized radial weight against Cartesian area is fixed. Thus the two remainder orders of the moving expansion give (4) directly, without division by any exponential.

For the differentiation statement let $\tau=u+iv$, $|v|\le s_*$. By (11) and the analogous identity for the derivative of $b$,
$$
             e^{-2im u}\mathcal E_{m,j}(h)(u+iv)
                         =\mathcal E_{m,j}(T_{-u}^*h)(iv).                 \tag{12}
$$
In this expression the mode of the test was held fixed and only the background input was translated on the right. Thus every fixed number of derivatives of the left side uses derivatives of the background alone. For example those through order $k$ are bounded by the corresponding right side in (4) times $C_k(1+\|h\|_{k,+})$, including the finite strip loads in the norms. This follows by the input Cauchy estimates on a smaller ball and interpolation as in (12) of the nonlinear polar equation. The same statement holds for multilinear input derivatives with one high norm at a time. After subtracting the value at $h=0$, the order-zero bound has an additional small factor $C\|h\|_{0,+}$ by analyticity. These estimates are uniform also for the two opposite edges separately.

This proves the claimed nonlinear-background estimates for the **unscaled** columns. The two error bounds have different degrees. To turn them into a right inverse one must respect that difference in scaling the two kinds of rows and in summing the phase operators.
