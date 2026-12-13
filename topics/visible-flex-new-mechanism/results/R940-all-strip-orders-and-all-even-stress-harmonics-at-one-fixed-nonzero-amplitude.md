# All strip orders and every stress harmonic at one fixed nonzero amplitude

**Proved.** The [exact thick Airy sphere](./R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md) and the [all-harmonic stress test](./R940-every-even-harmonic-of-the-rotational-bending-stress-on-one-closed-Airy-sphere.md) can be realized together with a **smooth** additional radial profile supported in $(T/3,T/2)$. The strip solution, including the material assignment on the negative strip, is smooth up to its ends in the computational charts. At the polar join we retain the original piecewise profile and the whole embedding is $C^2$. Every angular order of the polar response in the norms of the disk construction is available. For the geometric linear inverse with its second-mode scalar, all orders now work at a single low smallness threshold. Constants in the estimates need not be uniform in the order.

There is a single choice of the smooth added profile and a number $e_0>0$ for which these assertions hold for every $0<|e|\le e_0$, with the scalar parameters selected as in the exact construction. In particular one can fix one exact nonrotational embedding before starting a recursion of unbounded order. No convergence of such a recursion is inferred here.

## Keeping the contraction threshold independent of the order

Use the [coupled Airy proof](./R940-the-coupled-Airy-inverse-including-the-mean-resonance-and-elliptic-side-terms.md), with the actual polar trace map of the [approximate differential inverse](./R940-an-approximate-differential-inverse-for-the-actual-Airy-sphere-with-a-scalar-residual.md). All changes below are estimates on those same operators. We require only sufficiently small low norms, with the norms above them allowed to be finite and arbitrarily large.

For every integer $r\ge1$ and $a,b\ge0$,
$$
             (a+b)^r\le 2a^r+C_r b^r .                                 \tag{1}
$$
Split according as $b\le(2^{1/r}-1)a$ or not. In the weighted convolution estimate (5) of the coupled proof take $a=1+|k|$ for the trial field frequency and $b=|i|$ for the coefficient frequency. Since $w_{|k|}/w_{|i+k|}\le C(1+|i|)^{1/6}$, this gives
$$
           [A p]_r\le C |A|_1 [p]_r+C_r |A|_{r+1}[p]_0 ,                \tag{2}
$$
with $C$ independent of $r$. The ordinary weighted estimate has the same refinement. Combine the known coefficients of a product first, or apply (2) a fixed number of times. Their low norm estimates use only a fixed number of derivatives. In particular a coefficient of the highest unknown norm can be made small independently of $r$.

For the terminal response use the analytic expansion in the unweighted disk norm as in (7) of the approximate inverse proof. In an $n$-linear term of its derivative, put the probe frequency $k$ in the first slot and denote the remaining indices by $i_\nu$. The absolute output frequency is at most $|k|+\sum |i_\nu|$ by the mode rules there. In (1) use $a=1+|k|$, $b=\sum|i_\nu|$. Thus the top probe weight costs the same factor two, regardless of $r$ and $n$. The second term costs at most $C_r n^r$ times the sum of the individual background weights. The differentiated analytic series is absolutely summable with these fixed polynomial factors at every $r$ in the **same** smaller unweighted ball. The response starts quadratically before differentiation. For input $x$ and variation $y$ this gives
$$
       |D(c,B)(x)y|_r\le C |x|_0 |y|_r+C_r |x|_r |y|_0 .                \tag{3}
$$
Here and in (2) the low estimate uses only the first term with its own absolute constant. Multiplication by the radial terminal scalars and the linear conversion between trace and input at the actual solution have bounded constants independent of $r$ in the top term. The same argument applies with either angular parity when the derivative acts on sine instead of cosine data: the disk iteration in signed Fourier variables has the same frequency sums and absolute majorants. Only the unweighted contraction constants and containment in a fixed smaller ball are used.

We detail where these refinements enter. For $j\ge4$ in steps 2 and 3 of the coupled proof, the weighted kernel bounds (6),(7) do not involve $r$ since propagation and the output factors $j$ act separately at each frequency. Multiply their inequalities by $(1+j)^r$ before summing. In (8) the two undifferentiated potentials multiplying the fields have small $|\cdot|_1$ norm by the low bound (their terms use at most one derivative of $a,b$). So do the endpoint coefficients in $A$. In the contribution of $J$, after grouping as $U_{zz}+(W+bU)_z+bW-b_zU$, apply the kernel bounds with the explicit $t_+^3$ before (2). The grouped coefficients after this power is removed have small first weighted norm under the same small low hypothesis. The terminal operator uses (3). The operations with mean, frequency two, prescribed normalization or trial scalar may instead be charged entirely to $C_r(1+K_r)X_0$ at positive orders, since they have fixed output frequency or multiply a fixed smooth source by a known coefficient. At order zero use the original low estimates. Thus for differences of trials the bound (10) there improves to
$$
          X_0^{\rm new}\le C\eta X_0,\qquad
          X_r^{\rm new}\le C\eta X_r+C_r(1+K_r)X_0 \quad(r\ge1),       \tag{4}
$$
where $\eta$ is the low coefficient and terminal smallness and $C$ is absolute for the fixed reference problem. None of the coefficient-conversion constants $C_r$ multiply the top trial norm. Summing first at zero and then at each $r$ proves the same high bounds as before in one low neighborhood. For the parity-reversed equations the estimates (2)–(4) on nonzero modes are unchanged, with the first-order mean integration on the other component and the same low-order treatment of the normalization. This estimate alone imposes no extra terminal condition on that mean.

The remaining steps in (12) of the approximate inverse proof require no high-order contraction. They use the two scalar slopes tested in low norms, linear transport recovery with its fixed arithmetic denominators, and differentiation, products, interpolation and extension. Consequently that proof gives, on the single low neighborhood, for every finite $r\ge100$,
$$
  \|\mathcal I_X D\|_r\le
     C_r\big(\|D\|_{r+50}+(1+\|X\|_{r+50})\|D\|_{100}\big),\qquad
  \|\mathcal F(X)\|_r\le C_r(1+\|X\|_{r+50}).                            \tag{5}
$$
High norms of the fixed smooth radial profile are allowed in $C_r$. The scalar parameters still lie in a fixed compact set of the low neighborhood. The actual inverse used is the same at all orders by low uniqueness of the trial iteration.

## One smoothing sequence gives every order

Keep the smoothing operators of the exact thick sphere proof with their **original** moment order 10000. No moment of higher order is needed. For fixed $r\ge10000$ their smoothing bound from $r-100$ to $r$ costs $C_r N^{101}$: extend, differentiate the kernel and reimpose the boundary constraints as there. This direction of the bound does not use the vanishing moments. On the same sequence $N_{n+1}=N_n^{3/2}$ the low convergence proof gives
$$
                \|X_{n+1}-X_n\|_{200}\le N_n^{-970}.
$$
Each finite iterate is smooth on the strip. By (5) at $r-100$ and the residual bound at $r-50$,
$$
      1+\|X_{n+1}\|_r\le C_r' N_n^{101}(1+\|X_n\|_r) .
$$
In fact $\|D\|_{100}\le1$ throughout. Dividing by $N_{n+1}^{400}$ gives a recurrence with multiplier $C_r'N_n^{-99}$ on the preceding normalized quantity. This is eventually below one at each fixed order, without decreasing $e$. The finite initial segment therefore gives $1+\|X_n\|_r\le B_r N_n^{400}$ for all $n$. The increments at order $r$ are thus $O_r(N_n^{600})$. Interpolating with the low increment bound gives summability at every fixed order $j>200$ by taking $r$ so large that $(j-200)/(r-200)<1/2$. All limits are the original low limit. This proves strip smoothness. The disk response has arbitrary angular weights by its convergent series and the same frequency argument as in (3). This conclusion concerns angular weights in the regular pole construction, with no claim of arbitrary smoothness across a change in the material profile.

## A smooth profile with all the moment tests

There remains an issue. The moment proof used radial data with finite roughness, whereas the preceding smooth iteration was for smooth fixed profiles. We use a category argument only for choosing the radial function, not for solving a nonlinear equation by density.

Use the interval $I$ of the all-harmonic proof and a larger closed interval $J\subset(T/3,T/2)$ containing its closure in the interior. Work in the Fréchet space of smooth real functions supported in $J$. It is a closed subspace of smooth functions on the compact strip interval, hence complete for the usual metric of the derivative seminorms. Take a sufficiently small open neighborhood $\mathcal U$ defined by a bound in $C^{12000}$ on the added function. All low bounds, the original existence proof through order 10000, its uniform remainder, the strict sign test at $\pm\alpha_0$, and the strict monotonicity in the quadrant on $I$ hold on this neighborhood with a common $e_0>0$. Indeed the added function is in the identity region, away from the parabolic level and the scalar forcing. The uniform finite estimates in the all-harmonic proof use only orders below 12000. Choose $\alpha_0$, then the neighborhood, then $e_0$. Use the specified smoothing iteration with $N_0=|e|^{-1/600}$ to select the augmented solution, treating $\alpha$ as external until imposing the final scalar equation. For every compact amplitude range bounded away from zero this solution depends continuously in low norms on the added function, $\alpha$ and $e$. Each finite step does by continuous ODE dependence, the low scalar slopes and the summable inversion estimates; the tails in the $200$ norm are uniform by the low increment bound. This does not require choosing a root of the scalar equation continuously.

For each even $m>0$, closed interval $I'$ of positive length in $I$ with rational endpoints, and integer $n\ge1$, require the following property of the added profile. Whenever
$$
          e_0/n\le |e|\le e_0,\qquad |\alpha|\le\alpha_0,\qquad
                          \Omega(e,\alpha)=0 ,
$$
the norm $\max_{r\in I'}|L_m(r)|$ is positive. This property is open relative to $\mathcal U$. Otherwise take a convergent sequence of failing profiles and extract convergent subsequences of their amplitudes and parameters. Low continuity passes both zero conditions to the limit.

It is also dense there. Inside any given neighborhood of a smooth profile take a finite derivative order $q\ge12000$ sufficient for membership, then $N>\max(q+2,20000)$. Add to that smooth profile an arbitrarily small nonzero multiple of the $C^N$ rough function of the all-harmonic proof constructed with this $N$ on $I$. It is still not $H^{N+1}$ on any open subinterval of $I$. Approximate this latest function by smooth ones in $C^{N-1}$ with the prescribed support, by smoothing the added rough part inside $J$. They belong to the given neighborhood. If arbitrarily late approximants failed, extract limiting amplitudes and scalar parameters as above. The strip solutions have uniform $C^{200}$ bounds, so by compactness there is a limiting exact solution in $C^{199}$ for the rough profile. This is exactly the finite-regularity passage of the all-harmonic proof, including its terminal disk, uniform leading term (2) and monotonicity. Its elliptic regularity argument applies with the present finite $N$, however large. Formula (4) of that proof excludes an identically zero $L_m$ on $I'$, a contradiction. We did not need the nonlinear roots to vary differentiably, or even to be locally unique.

The intersection of these countably many open dense sets is dense by the Baire theorem on the open subset of the complete metric space. Choose one smooth member. Every admissible nonzero amplitude has a scalar root by the common sign test. No frequency vanishes identically on any radial subinterval there, since any such open interval contains a tested $I'$. The first two sections now apply on the **same** selected smooth profile and give all strip orders at each of those exact roots.

This removes the dependence of the low existence radius on the order of differentiability and the need to change the background to activate a new harmonic. It gives neither quantitative lower bounds on the infinitely many moments nor convergence of a symmetry-breaking series at nonzero parameter.
