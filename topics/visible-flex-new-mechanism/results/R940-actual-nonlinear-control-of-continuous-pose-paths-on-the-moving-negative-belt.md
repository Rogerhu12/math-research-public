# Nonlinear prescription of entire position and frame paths on the moving negative belt

**Proved.** Choose a compact interval of times and finitely many distinct material angles as in the [two-direction linear result](./R940-a-bounded-linear-right-inverse-for-continuous-position-and-frame-traces-in-a-moving-negative-belt.md), with a strict margin in the two disjoint slope intervals and their time derivatives. One may work around any chosen time of the actual movie. Take the common transverse width sufficiently small, then fix it. At all these angles simultaneously, the **actual exit positions and oriented orthonormal frames as functions of time** can be prescribed arbitrarily in a sufficiently small $C^{440}$ neighborhood of the original traces. One time-independent conformal factor supported in the interior of the short strip achieves the prescriptions exactly. The metric is fixed in a neighborhood of both boundaries. The incoming realizations are unchanged. The entire movie still has a common metric on the whole angular belt, including the other times with no imposed traces. Finite spatial regularity far above $C^2$ suffices.

We use only the strictly negative part, without requiring continuation of these smooth data across a change of type. One can retain the thick closed carrier of the [original tilted belt](./R940-a-moving-noncharacteristic-belt-forces-both-displacements-under-any-isometric-return.md) with $D_0<2.625$, reach $>.263$, material motion $>.89$ and image change. Its exterior return still has a metric error. In particular this is not yet control of a seam over a continuum of **material** angles. No estimate uniform in the number and spacing of angular marks is claimed.

## The nonlinear map and the two regularities

Use $z$ for the log conformal control in $e^{2z}g$, $0\le v\le\epsilon$, extended by zero before and after this range. The controls are supported inside $\epsilon/4<v<3\epsilon/4$. Norms $|\cdot|_r$ are supremum norms of derivatives through order $r$ in all variables of the function under consideration. Take
$$
               a_0=12,\qquad b_0=440,\qquad d_0=18 .
$$
Write $F(z)$ for the collection of exit positions and rotation coordinates minus their unperturbed values on the given closed time interval. Take a smooth local rotation chart relative to each original moving frame. Write $DF(z)$ for differentiation in smooth directions. We establish the following estimates, with constants for the fixed strip and list. Only $|z|_{30}$ must be small. In these inequalities $a=a_0,b=b_0$ denote **orders**, not entries of the second form.
$$
 \begin{aligned}
 |F(z)|_b&\le C(1+|z|_{b+d_0}),\\
 |DF(z)h|_a&\le C|h|_{a+d_0},\\
 |F(z+h)-F(z)-DF(z)h|_a&\le C|h|_{a+d_0}^2,                         \tag{1}\\
 DF(z)R_z y&=y,\qquad |R_z y|_a\le C |y|_a,\\
 |R_z y|_b&\le C\big(|y|_b+(1+|z|_{b+d_0})|y|_a\big) .             \tag{2}
 \end{aligned}
$$
The segment for the third estimate must remain in the low-norm neighborhood. The outputs for the inverse may be $C^b$. Its controls are supported inside the middle third. No differentiability of $R_z$ with respect to $z$ is needed. Below we give the estimates and a finite-regularity smoothing iteration, so no inverse theorem requiring a smooth tame inverse family is assumed.

## Continuation and estimates for the forward map

Use covariant entries $L=H_{11},M=H_{12},N=H_{22}$ with coordinates $1=s,2=v$. The Gauss equation sets $N=(K\det g_z+M^2)/L$ for $g_z=e^{2z}g$. The Codazzi system in the [conformal control calculation](./R940-one-conformal-control-steers-arbitrary-finite-spacetime-frames-through-a-moving-flat-collar.md) takes the form
$$
 Z_v=A Z_s+B,\qquad Z=(L,M),\qquad
 A=\begin{pmatrix}0&1\\-N/L&2M/L\end{pmatrix}.                      \tag{3}
$$
Here $A$ uses at most the second jet of $z$ and $B$ at most the third. These are smooth functions on a fixed compact range with $L$ away from zero and $K$ strictly negative. The characteristic roots are real and uniformly separated since $M^2-LN=-K\det g_z$. The time variable of the movie is a parameter, with smooth incoming data. The strip may first be extended a little beyond the intended exit within the negative region.

Here are details of the estimates for (3), included to specify the derivative count. A linear transport system with this principal matrix and bounded first coefficient derivatives is diagonalized by its two smooth left eigenvectors. Following the two scalar characteristics and applying Gronwall bounds the supremum by the initial norm and the integral of the source, with bounded zero order coupling. This works also after taking derivatives in the angular and movie variables. The usual local construction here can be made by freezing $A,B$ at the preceding iterate and starting each iterate at the given data. The differentiated linear equations through order three in angle and movie time have uniformly bounded right sides apart from bounded linear terms in the differentiated unknowns while the preceding iterate stays in a fixed order-three ball. The $v$ derivative needed for the diagonalizer follows from the preceding equations. Choose the length small so integration preserves the ball, taking its radius larger than the initial norm times the uniform change-of-basis bounds. Difference equations in order zero then contract because their sources are bounded by a constant times the preceding difference, using the uniform first derivative bound. Interpolation gives convergence through order two, and the equations give transverse derivatives. Uniqueness follows from the same difference estimate. At any fixed higher order the differentiated iteration has an integral bound by a constant plus the integral of a constant times the preceding and current norms at that order, using already bounded lower orders. Gronwall followed by the iterated-integral series gives a uniform bound on the same interval. This yields the smooth solutions for smooth inputs without shrinking the interval for high norms. The argument also gives continuity for the low finite regularity limits used below.

We recall explicitly the high-norm bookkeeping used here and for (2). On fixed compact boxes the derivative interpolation inequality
$$
        |u|_j\le C_r |u|_l^{(r-j)/(r-l)}
                         |u|_r^{(j-l)/(r-l)},\qquad l\le j\le r
$$
follows by applying the difference-quotient Taylor formula to derivatives of order $l$ on a grid of spacing comparable to $(|u|_l/|u|_r)^{1/(r-l)}$, capped at a fixed small box size. One-sided grids give boundary values, and tensor product interpolation reproducing polynomials through the required degree gives the mixed derivatives. Consequently products and smooth functions on a compact range with bounded low norms have high norms bounded linearly by one plus the sum of their high norms. For composition with bounded first derivatives the same follows by interpolating from order one: in the chain rule the sum of derivative orders in excess of one, including that on the outer function, is at most $r-1$. The identical rule gives estimates for an inverse scalar coordinate with derivative separated from zero by differentiating its defining identity. For a factor depending linearly on input data one first normalizes their low norm to one and then rescales, giving the high norm of the data plus the low norm times the high coefficient bound.

For (3) differentiated to order $r$ in angle and movie time the commutator terms with $j$ derivatives on $A$ have $r-j+1$ on $Z$. Their total excess over one is $r-1$. Thus with low norms bounded the source is bounded by
$$
                C_r(1+|z|_{r+3}+|Z|_{r,s,t})
$$
at each slice, where the last norm only differentiates in $s,t$. Integrate using the diagonalized principal equation to obtain a bound $C_r(1+|z|_{r+3})$. Repeatedly substitute (3) for transverse derivatives. At a fixed total order this reduces the highest terms to fewer transverse derivatives, with products bounded by the same order count. Equivalently the two inputs to those products are the third jet of $z$ and the first jet of $Z$, with at most $r-1$ further derivatives. The frame and position satisfy the transverse linear system of Gauss and Weingarten with these coefficients, and the initial angular equations propagate by compatibility. Angular closure holds by periodic initial data and uniqueness. Thus the first estimate in (1) holds with room to spare.

Taking one and then two parameter variations of (3) gives the same linear principal matrix, with at most one additional spatial derivative on a preceding variation at each step. The first differentiated source is linear in the third jet of $h$ and in the variation, with the latter multiplied by a bounded coefficient involving $Z_s$. The second contains products of first variations, and terms with one first variation differentiated in $s$ multiplied by a first coefficient variation. Differentiating to order $a$ and following the same characteristics bounds the first and second variations by $C|h|_{a+6}$ and $C|h|_{a+6}^2$ when the background is bounded through $a+8$ in the control. These bounds follow also for difference quotients by subtracting the linear equations and using the smooth coefficient Taylor formula, first one order higher to pass to the limit. The frame equations use no higher orders. This proves the low estimates in (1), and by smooth approximation their linear bound holds for the finite-regularity directions used in (2).

## The right inverse near every background

The main issue is to keep the inverse bound at order $a$ **independent** of the high norm of $z$. At each nearby solution the linearized system from the two-direction result still applies. Define the two roots $q_i$ and unit directions $D_i$ in the new orthonormal frame, and use the new connection. Now $m_i=q_i/f$ as before, and in the transport source the scalar multiplier is $l_i=e^z\sqrt{1+q_i^2}$ because the conformal metric rescales both coordinate speeds. The connection contributes only the zero order coupling. The two-direction trace calculation at the unchanged exit metric uses the shape entries of this solution. Its inverse, from six physical frame and position variations to the two jets of order two of the characteristic components, is pointwise algebraic in the prescribed data. It does not differentiate the data in time.

Use the graded data norm $Y_r$ of the preceding construction, the maximum of $C^{r-j}$ time norms for the two groups of three scaled angular derivatives $j=0,1,2$. Write $\mathcal L_z$ for the scaled characteristic trace operator from the log conformal variation and $\mathcal B_z$ for the inverse to its leading expression, using (6),(7) of that construction with the **current** rays. Thus $\mathcal B_z$ includes the three $x$ moments and the primitives, the extension in slope, and the ray coordinates. Use one bounded linear extension at both orders. For example in one dimension just beyond an endpoint use a sum of values at inward distances $j$ times the outward distance, $1\le j\le b+1$, with weights solving $\sum_j c_j(-j)^l=1$ for $0\le l\le b$. Cut off close enough to use only the original interval. This gives uniform bounds at all intermediate orders too. Slope intervals and the inverse-coordinate margins are fixed at the entrance. Because $z$ vanishes there, the slopes there have not changed.

Here are the two-level bounds, with $H_b=1+|z|_{b+d_0}$, for $D_z=\mathcal L_z\mathcal B_z-\mathrm{Id}$:
$$
 \begin{split}
 |\mathcal B_z u|_a &\le C|u|_{Y_a},\\
 |\mathcal B_z u|_b &\le C_b(|u|_{Y_b}+H_b|u|_{Y_a}),\\
 |D_z u|_{Y_a}&\le C_a\epsilon |u|_{Y_a},\\
 |D_z u|_{Y_b}&\le C_b\epsilon |u|_{Y_b}+ C_{b,\epsilon}H_b|u|_{Y_a}.      \tag{4}
 \end{split}
$$
In the first two estimates constants may depend on the fixed $\epsilon$. We detail why the coefficient of the top data norm in the last two can be made small before fixing $\epsilon$.

* Use the scaled $(x,y)$ coordinates throughout the characteristic calculation. The coefficients $m_i,l_i$ are bounded in low norms and controlled through order $b+3$ by $C_b H_b$ by (3). The coupling uses one more derivative of the frame and the shape, still within $b+d_0$. The corresponding low norms through $a+4$ are uniformly bounded by the fixed low assumption on $z$. The ray flows and inverse coordinates satisfy the same types of bounds by differentiating their ODE, using the product estimates and integrating the term with the highest flow derivative by Gronwall. In the control region the inverse denominator stays away from zero. The low-order differences from frozen flows in the scaled variables remain $O(\epsilon)$ because the coefficients vary over distances $O(\epsilon)$ from the starting station, also after low time derivatives. None of these low constants uses $b$ derivatives of $z$.
* The primitives and extensions are bounded on both graded levels into the corresponding ordinary $C^r$ norms of the scaled control, before (6). Composition with (6) gives the first two estimates by interpolation. On differentiating the direct, uncoupled integral to angular order $j\le2$ at the exit, its arguments at which the controls are evaluated are exactly the original slope functions of time. The coefficient of every difference from (7), including the terms with fewer control derivatives, is $O(\epsilon)$ in low norm. In the $C^{b-j}$ product estimate put that small coefficient in low norm for the top data term, and use its $C^{b-j}$ bound times the low data norm for the other term. These two contributions bound all intermediate products by interpolation. There is no composition difference applied to a highest derivative of the data.
* For clarity, let $T$ be integration of the zero order coupling along the true scaled characteristics, excluding its explicit factor $\epsilon$. Measure functions on the strip in the supremum over $x$ of joint $(y,t)$ norms. By the chain rule and the same low and high bounds on the flow,
$$
       |T w|_a\le C_a|w|_a,\qquad
       |T w|_b\le C_b |w|_b+C_{b,\epsilon}H_b |w|_a .
$$
The top term uses only low coefficient and flow bounds. The corresponding uncoupled solution with data $\mathcal B_z u$ has these bounds with $|u|_{Y_r}$ in place of $|w|_r$ in scaled coordinates. Thus in the equation $w=w_{\rm direct}+\epsilon T w$, absorb the low term first and the high term second. The coupling correction contributes at most the last two bounds in (4). These operations take place on domains of dependence enlarged by a fixed scaled distance, so the arguments hold for all the selected stations at once.

All high estimates in (4) use the same finite levels. In particular only $b$ derivatives of the input control are needed. Coefficients of the twice differentiated flow can use $b+2$ derivatives of the original speeds, already allowed above. Fix $\epsilon$ so that both small constants in (4) are below $1/4$. Then the series for $(1+D_z)^{-1}$ converges at both orders: the low norms of its terms decrease geometrically and the high ones are bounded by a geometric term plus a geometric convolution with $C_{b,\epsilon}H_b$ times the original low norm. This yields (2) on composing with $\mathcal B_z$ and the exit conversion from physical data to graded data. The latter conversion has the same two-level bounds by the displayed kinematic identities of the linear result, with fixed nonzero scaling factors and no more than two angular derivatives of the background coefficients and slope fields. The change of rotation chart is an invertible smooth matrix at each time. This proves (2) for the derivative at the actual $z$, including the use of **one** spatially supported variation for the entire time interval.

## An explicit convergent correction

Use convolution $S_N$ in the two material variables, extending variations periodically in angle and by zero transversely, with a compactly supported smooth kernel of mass one and zero moments of positive order through $b$. Such a kernel is obtained by solving the finite polynomial moment system against a positive bump. With scale $1/N$, differentiation of the kernel and Taylor expansion give
$$
 |S_N h|_{r+j}\le C N^j|h|_r,\qquad
 |(S_N-1)h|_r\le C N^{r-b}|h|_b\quad(0\le r\le b).
$$
For large $N$ this takes the interior supports in (2) into the allowed larger strip. This is a finite regularity version of smoothing in the Nash–Moser method; the needed inequalities and iteration are given here explicitly.

Let $N_{j+1}=N_j^{3/2}$ and take $N_0$ sufficiently large. For a desired change $y$ with $|y|_b\le N_0^{-90}$ start at $z_0=0$ and use
$$
        e_j=y-F(z_j),\qquad h_j=R_{z_j}e_j,\qquad
        z_{j+1}=z_j+S_{N_j}h_j .
$$
Inductively, with $N=N_j$,
$$
        |e_j|_a\le N^{-90},\qquad 1+|z_j|_{b+d_0}\le N^{250}.
$$
Indeed (1),(2) give $|h_j|_a\le C N^{-90}$ and $|h_j|_b\le C N^{250}$. The correction in order $a+d_0=30$ costs at most $C N^{-72}$, summable and keeping all iterates in the required low ball. The new high norm costs at most
$$
             N^{250}+C N^{440+18-12-90}\le N^{375}.
$$
In the residual the unsmoothed linear term cancels exactly. The smoothing discrepancy and the quadratic term in (1) cost at most
$$
              C\big(N^{30-440+250}+N^{-144}\big)\le N^{-135}.
$$
All estimates hold for large enough initial $N_0$. The iterates converge in $C^{30}$ to a single control. The convergence of the exit map already follows at order $a$ from (1), and the low-order continuity of the actual solution gives $F(z_\infty)=y$. One may equivalently obtain the limiting belt by compactness in the differentiated equations for the uniformly low-bounded iterates. The limiting metric is $e^{2z_\infty}g$ at every time.

Finally the transverse continuation only needs to reach a fixed small distance beyond the controlled exit. Take the whole switch back to the original tube within the original negative neighborhood, using its fixed logarithmic gluing scales and taking the controlled interval much shorter than the unchanged exact collar initially available. On that fixed interval the new realization, continued with the original metric past the perturbation, is arbitrarily close in $C^2$ to the original one by smallness of the low ball. Thus the strict inequalities of the closed carrier persist by the same short graph and separated chord argument. An open central subbelt is unchanged, as are the material marks outside the splice. This proves the geometric assertions while leaving the global common return open.
