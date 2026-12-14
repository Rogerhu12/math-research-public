# A positive floor with geometric slack forces full planar lower similarities at every selected scale

**Proved.** Take the [polynomial middle-sphere problem](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md) in the [class with the three mirror constraints removed](./R940-a-positive-floor-with-slack-requires-spatial-curvature-oscillation-after-forgetting-the-labels.md). Keep the reversed-time exchange, the fixed middle embedding and its metric, and all the geometric inequalities. Let $e_*>0$ be the infimum of the squared-speed error in this class. Suppose polynomial movies $Y_j$ approach it with **uniform strict geometric margins**. Take any $h_j\downarrow0$ with $E(Y_j)-e_*=o(h_j^2)$. Write $l=\sqrt{1-e_*}$ and $u=\sqrt{1+e_*}$.

Along a subsequence there are times $t_j$, material points $p_j$ and orthonormal frames on the material tangent planes such that
$$
 Z_j(x)=\frac{Y_j(\exp_{p_j}(h_j x),t_j)-Y_j(p_j,t_j)}{h_j}
            \longrightarrow l Qx                                    \tag{1}
$$
locally uniformly and strongly in $W^{1,2}_{\rm loc}$ on the plane. Here $Q:\mathbb R^2\to\mathbb R^3$ is a linear isometry. In particular the *original* area Jacobian relative to the single middle metric approaches $1-e_*$ in mean on every fixed multiple of these material balls. One may even choose a multiple tending slowly to infinity with the balls still shrinking. Every prescribed sequence of scales can be used by first passing sufficiently far out in the minimizing sequence.

Thus a sequence with uniform geometric margins whose area Jacobians stay uniformly above $1-e_*$ forces $e_*=0$. There is no assumption on a modulus of continuity of any shape matrix, on the material second derivatives or on time moduli. The result leaves open simultaneous contraction of both directions and loss of the geometric margins. It gives no numerical error bound for a specified movie.

The key point is a replacement for the [mixed-direction part of the positive wave argument](./R940-positive-waves-even-at-double-compression-with-arbitrarily-small-Hessian-cost.md). On a graph of bounded curvature we control the two diagonal changes by their integrals along two families of lines. We give the construction since choosing a different oscillation independently at each time would not give a continuous movie.

## Oscillations on a fixed square

Fix a large square $B=[-b,b]^2$, a finite number of colors, and $0<\theta=1/10$. All bounds below are uniform when $b$ and the indicated finite constants are fixed. Write $a=(1,\theta)$. Fix $\psi\in C^\infty_c(0,1)$ with $\int(\psi')^2=1$. For a large integer $k$ set
$$
 W_\sigma(x)=\sum_m \sigma_m\psi(k a\cdot x-m),\qquad
 f_\sigma(x)=d k^{-2}\chi(x)W_\sigma(x),\qquad q=d^2 k^{-2},
$$
where the signs are $\pm1$, $d>0$ is fixed, and the smooth cutoff $\chi$ has support in the inner half of $B$ and bounded derivatives through order three. Include the $O(k)$ indices whose strips meet $B$ and extend the function by zero. Take cutoffs from a bounded finite-parameter Lipschitz family in $C^2$, as obtained by restricting a fixed spatial bump to a translated orthonormal plane. Scalar time factors in $[0,1]$ are allowed.

For every fixed $\eta>0$, all sufficiently large $k$ admit a finite list of words for each color with the following properties, for $i=1,2$. Each integral is over the full $i$-line, with the other coordinate fixed.

1. For any two functions $g_i$ with a prescribed bound in Lipschitz norm on $B$, there is a single word in the given color for which
$$
             \left|\int g_i\partial_i f_\sigma\, dx_i\right|\le\eta q
$$
on all lines, also for all allowed cutoffs.
2. For words of different colors and any affine $T:\mathbb R^2\to\mathbb R^2$ with bounded coefficients,
$$
   \left|\int\partial_i f_\sigma\,\partial_i(f_\tau\circ T)\,dx_i\right|\le\eta q .
$$
No transversality of $T$ is required.
3. Every word satisfies
$$
     \left|\int ((\partial_i f_\sigma)^2-q a_i^2\chi^2)\,dx_i\right|\le\eta q .
$$

For (3) use that the derivatives of the bumps have disjoint interiors and squared mean one per period. The terms with a derivative on $\chi$ have integral $O(q/k)$. The remaining mean-zero factor on the line has a primitive bounded by $C/(k|a_i|)$. Both components of $a$ are nonzero.

For (1) and (2) independently generate $k^4$ words in each color by independent fair signs. For fixed data each integral is a sum of $O(k)$ independent signed contributions. In (2) first condition on the second word. Each contribution is at most $C k^{-3}$ in absolute value. For (1) integrate by parts on one strip, using the Lipschitz bound on $g_i$ and the length $O(1/k)$ of its line intersection. For (2) each derivative is $O(1/k)$ and the first strip again has length $O(1/k)$. The probability of exceeding $\eta q/2$ is at most $2\exp(-c k)$, with $c>0$ fixed. Indeed the exponential moment at parameter $s$ is bounded by $\exp(C s^2 k^{-5})$ by $\cosh r\le e^{r^2/2}$, and one optimizes over $s$ in the two tails.

Take nets of mesh $k^{-4}$ in the transverse coordinate, cutoff parameters and affine parameters. These have polynomial cardinality. Their interpolation errors are $o(q)$ by the derivative bounds through order two on $f$ and the Lipschitz bound on $g_i$. This proves (2) with failure probability tending to zero even after summing over all pairs of words. For (1) take also a uniform $O(k^{-2})$ net of pairs of Lipschitz functions, using actual members as representatives. It has cardinality at most $\exp(C k^4\log k)$ by quantizing values on a mesh of size $k^{-2}$. Its integral error is $O(k^{-3})$. For each representative the probability *all* $k^4$ words in a color fail one of the required line or cutoff tests is at most $\exp(-c'k^5)$. The union bound proves simultaneous existence. We may start with smaller tolerances to have strict slack.

## A spatial change for two tested lines on rough shapes

Consider a smooth movie in a fixed spatial ball with reach at least $R>0$. The choices must be uniform over a sequence of such movies. No estimates on temporal derivatives will be used. Give each pose closed sets of tested unit tangents called lower and upper, closed also with respect to time. Assume the following as $h\downarrow0$.

* For every fixed $B_0$ and each spatial ball of radius $B_0 h$ containing a lower test, all lower tests there at that time are uniformly close, as unoriented spatial lines, to one tangent line. All upper tests there, if any, are close to its perpendicular in the same tangent plane. The angular errors tend to zero uniformly.

Given any fixed Hessian allowance $\delta>0$, there is a constant $c>0$ and a smooth-in-space change $z\mapsto z+D(z)$ depending continuously on time in $C^2$, such that
$$
 \|D\|_\infty=O(h^2),\qquad\|D'\|_\infty=O(h),\qquad\|D''\|_\infty\le\delta .
$$
On all surface unit tangents the squared-speed change is $O(h^2)$. On the tested ones we have
$$
 h^{-2}(|w+D'w|^2-1)
       \ \begin{cases}
         \ge3c & \text{on lower tests},\\
         \le c & \text{on upper tests}.
        \end{cases}                                                  \tag{2}
$$
The change can be zero on any closed time subinterval having a neighborhood free of lower tests. Importantly, the constants and an allowable small angular error can be fixed before selecting the particular movies.

Use translates on the cubic spatial grid of spacing $h$ of a fixed smooth bump supported in $(-1,1)^3$, positive on $[-.6,.6]^3$, normalized by the square root of the sum of the translated squares. Denote the resulting spatial cutoffs by $\xi$. Use a finite buffer around the spatial ball. A grid cell has a center $z_c$. At a fixed reference time, use it only if there is a lower test within $3h$ of $z_c$. Otherwise the absence there persists on a time neighborhood. For a used cell choose such a tested point $z_\lambda$, its normal $n_\lambda$ and an orthonormal tangent basis $e_1,e_2$ with $e_1$ on the lower line. Suppress the index on this basis. Choose $b=24$ above. Require the two-line assignment on the closed ball of radius $100h$ at $z_c$. It persists, with any fixed slightly larger angular tolerance, on a small open time interval by closedness of the tests and compactness. All choices of frames and centers here are frozen on that interval.

In coordinates $x_i=(z-z_\lambda)\cdot e_i/h$ the surface there is a graph
$$
 (z-z_\lambda)\cdot n_\lambda=h^2 G_\lambda(x),
 \qquad \|G_\lambda\|_{C^{1,1}}\le C(R,b)
$$
over $B$, and over any fixed enlargement needed to compare neighboring supports. Only points within the fixed enlarged spatial box are intended. At the chosen time this follows by applying the implicit function theorem to signed distance. In distances less than $R/2$ its Hessian norm is at most $2/R$ by the normal coordinate formula. Its derivative in the frozen normal direction is at least $1/2$ on the enlarged box for small $h$, so there is only one sheet and the graph bounds follow by differentiating. Shrinking the time neighborhood ensures the same bounds with a fixed enlargement of the constant. One can require height at the center below $h^2$ and slope there below $h$. Intersect the time neighborhoods for all grid cells at the reference time.

Use a finite time subdivision fine enough that each closed vertex star is in one such neighborhood, and continuous weights $\omega$ on these stars with sum of squares one, for example adjacent cosine and sine on each interval. Use spatial colors by residues modulo $200$ on all three axes and also color by vertex parity. A term $\lambda$ is one used spatial cell on one such star. At any time the enlarged supports below in a color are disjoint. Only boundedly many supports are incident at a point. Use
$$
 \chi_\lambda(x)=\omega_\lambda\,\xi_\lambda(z_\lambda+h e_1 x_1+h e_2 x_2).
$$
These cutoffs have the required finite parameter bounds and support in the inner half of $B$. On the actual sheet each differs from $\omega_\lambda\xi_\lambda(z)$ by $O(h)$. Consequently their squared sum on a lower test is $1+O(h)$ and elsewhere at most $1+O(h)$. Every star with positive weight at a lower test used all the cells whose original bumps cover that test.

Choose $d$ small, then $\eta$ small and $k$ large as below. Use the sign lists for this finite number of colors. For each term choose a word satisfying (1) of the list properties for $g_i=\partial_i G_\lambda$ at its reference time. This choice can be included in the open time neighborhoods before subdivision. There is a successful word for each possible color, and property (1) covers the time cutoff factors. Hence the same estimate with twice the tolerance holds on the chosen star. Write $f_\lambda$ for the corresponding oscillation.

Order the colors. For an earlier term $\mu$ with neighboring grid center (distance at most $100h$), write $T_{\mu\lambda}x$ for the coordinates of $z_\lambda+h\sum_i x_i e_i$ in the tangent plane coordinates of $\mu$ by orthogonal projection. The coefficients are bounded. Use zero for inactive terms. Define
$$
 \begin{aligned}
 B_{\lambda i}={}&
       2\left(g_i+\sum_{\mu}
                 (n_\lambda\cdot n_\mu)
                 \partial_i(f_\mu\circ T_{\mu\lambda})\right)
                      \partial_i f_\lambda\\
     &+(\partial_i f_\lambda)^2-q a_i^2\chi_\lambda^2 .
 \end{aligned}
$$
Here the sum uses just those earlier neighboring terms, and $g_i$ is now the derivative of the graph at the current time. In this formula replace $g_i$ by a smooth spatial convolution at a sufficiently small fixed scale in $x$, using the enlarged graph. The uniformly bounded Lipschitz constant allows pointwise replacement cost at most $\eta q$ since $k,d$ are fixed. Now all spatial derivatives through order two of $B_{\lambda i}$ are bounded independently of $h$ and the movie. The list properties give
$$
     \left|\int B_{\lambda i}\,dx_i\right|\le C\eta q
$$
with $C$ depending only on the fixed geometry of the cover. Terms in time are continuous and vanish when the weight belonging to $\lambda$ vanishes.

Choose a smooth bump $\zeta$ of integral one compactly supported in $(-b,b)$. Take the primitive, starting at $-b$ along the $i$-line, of
$$
  2\partial_i v_{\lambda i}
       =-B_{\lambda i}+\zeta(x_i)\int B_{\lambda i}\,dx_i .
$$
The functions $v_{\lambda i}$ so defined are compactly supported inside $B$, have uniform $C^2$ bounds for fixed $k$ and reproduce both prescribed diagonal corrections independently. No condition is imposed on the mixed strain. Put
$$
 D=\sum_\lambda
    \left(h^2 f_\lambda n_\lambda+h^3\sum_i v_{\lambda i} e_i\right).
$$
Each summand is extended in its frozen normal coordinate with a smooth cutoff equal to one within distance $h/2$ of the plane and zero beyond $h$. On the incident surface it is constant in that coordinate wherever the tangential factors can be nonzero. Indeed all such points of the support lie in the graph box, with height $O(h^2)$. For two neighboring terms active at the same time the graph bound on the fixed enlargement also applies throughout their common calculation. Thus replacing a point of the actual sheet by its planar projection for the earlier term costs $O(h)$ in its scaled coordinate, with no spurious contribution from its normal cutoff. Terms whose grid centers are farther than $100h$ have disjoint supports.

To verify (2), first compute the contribution for the graph tangent $e_i+h(\partial_iG_\lambda)n_\lambda$, assigning every quadratic cross term of two normal changes to the later color. The normalized linear change of the normal summand is $2(\partial_iG_\lambda)\partial_i f_\lambda$. Its square is $(\partial_i f_\lambda)^2$. A cross term gives the corresponding summand in $B_{\lambda i}$ up to $O(h)$, since the incoming coordinate and direction for $\mu$ change by $O(h)$ on replacing the sheet by the frozen plane. The tangential contribution is $2\partial_i v_{\lambda i}$ up to $O(h)$, including all its quadratic interactions. The length adjustment of the graph tangent is $1+O(h^2)$. On the tangent plane every one of these normalized forms is bounded independently of $h$, since the projection of any unit tangent on $n_\lambda$ is $O(h)$ and the tangential corrections have derivatives $O(h^2)$. Thus the calculation for the prescribed lines costs an arbitrarily small additional error as the angular tolerance tends to zero.

Summing yields $q a_i^2\sum\chi_\lambda^2$ up to $C\eta q+o(1)$ plus the angular error, with $i=1$ on lower and $i=2$ on upper tests. Terms having no lower test in their reference ball were inactive. The norm of the ambient Hessian is at most $C d+O_k(h)$ including the normal cutoffs. Choose $d$ to make $Cd<\delta/2$, then $\eta$ so the sum of the line errors is below $q/50$. Choose $k$ for those choices, then the angular tolerance and $h$ small. This gives (2) with $c=q/5$. The same expansion gives the asserted $O(h^2)$ on every surface tangent. For the time interval with no lower tests, use vertex stars chosen sufficiently short that all terms there are inactive.

## Why a minimizing sequence must exhibit (1)

Choose the Hessian allowance small enough for the uniform tube margin. For example a change with ambient gradient norm $s<1$ and Hessian bound $\delta$ gives reach at least
$$
 \frac{(1-s)^2}{(1+s)/R+\delta}
$$
by projecting a changed chord onto the new normal, as in the [fixed-middle argument](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md). Use the first half of each movie. On poses with error at least $3e_*/4$ apply the [uniform material heat step](./R940-a-uniform-short-time-material-heat-flow-for-all-the-nearly-isometric-thick-spheres.md) for time $\gamma h_j^2$, tapering continuously to zero at $e_*/2$. Fix $\gamma>0$ small enough that the heat error cost is at most $c h_j^2/20$. These constants can be chosen in this order since the construction above uses only the spatial bounds, the Hessian allowance and a sufficiently small angular tolerance.

Call the normalized spatial image of a unit material vector a lower test if its squared speed just after heating is at most $l^2+h_j$, an upper test if at least $u^2-h_j$. Every pose with a test used the full heat time for large $j$. We show that failure of the two-line hypothesis along any subsequence gives (1) on a further subsequence.

Choose a lower test in a violating ball of radius $B_0 h_j$, and use its material foot as center. All other feet from the ball are at bounded rescaled distance. Indeed the short segment between images can be projected in the uniform tube, at cost at most twice the chord, and the heated maps have a uniform positive lower speed. The rescaled heat compactness argument in the [parallel-line profile proof](./R940-every-chosen-scale-has-saturated-parallel-line-profiles-in-the-position-limit-set.md#proof) applies to these same poses with spatial scale $h_j$ and terminal rescaled time $\gamma$. It gives a planar solution with singular values in $[l,u]$, convergence locally uniformly through time zero and convergence of gradients locally uniformly at positive times. Its value at time zero is precisely the local uniform limit of the original $Z_j$. No regularity of the shape matrices enters that compactness argument.

By the [planar saturation theorem](./R940-saturation-of-the-planar-diffeomorphism-heat-flow-forces-an-entire-product.md) the limit is a product, with one fixed spatial and material direction of speed $l$ throughout the plane and all positive times up to $\gamma$. Any upper test in the ball therefore converges into the perpendicular line, on passing to limits of its foot and directions. Unless the lower lines converge uniformly into the first line we may take a second lower test whose limiting direction is different. In the product this requires both singular values $l$ at its limit point. Apply the same saturation theorem there in the perpendicular direction. The two fixed derivatives imply the map is an affine similarity for all positive times. Its translation is constant by the planar heat equation. The uniform time-zero trace and centering give $lQx$ as asserted.

For strong gradient convergence, project $Z_j$ to the limiting oriented plane and use a fixed disk in the rescaled domain. Normals there converge uniformly to a constant up to the choice of orientation. This follows from the common reach bound on that same image and the $O(h_j)$ size of the chords, or from the local graph bounds. Choose orientations so the projected Jacobians are positive. They converge distributionally to $l^2$ by writing the determinant as a divergence, using uniform convergence of positions and weak convergence of the bounded gradients. Their difference from the positive surface Jacobians tends to zero uniformly. The two singular values of $dZ_j$ in the Euclidean rescaled domains are at least $l-o(1)$ and uniformly bounded. Their product thus converges to $l^2$ in $L^1$ on every compact disk, by the lower bound and distributional convergence. Each singular value tends to $l$ there in $L^2$. It follows that the squared $L^2$ norms of the gradients converge to that of the weak limit, proving strong convergence. Here the metric in the rescaled smooth material coordinates differs from the identity by $o(1)$ on compact sets. A diagonal choice gives the last assertion on enlarging multiples.

If there is no such subsequence, the uniform two-line hypothesis holds. Apply (2) and then multiply the spatial positions by $1-ch_j^2$ on poses with tests, with the same type of taper near the fixed middle. Use subdivisions making the wave change vanish near the middle. The multiplicative changes on the tested squared speeds are bounded below on lower tests and above on upper tests respectively by
$$
 (1-ch_j^2)^2(1+3ch_j^2),\qquad
 (1-ch_j^2)^2(1+ch_j^2).
$$
All speeds squared before the waves are between $.999$ and $1.001$ for large $j$. Thus these changes pay for the heat cost and the $o(h_j^2)$ error excess. Untested inequalities have slack at least $h_j$ and change by only $O(h_j^2)$. The total error is below $e_*-ch_j^2/2$ for large $j$. Heat changes no image, and the other changes retain the strict reach margin by the chord estimate. Total movement is $O(h_j)$, retaining the strict displacement and diameter margins. Restore the centering and the second half by exchange. At each fixed large $j$ the [spatial $C^2$ polynomial approximation with fixed middle](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md) preserves all strict margins and gives an error below $e_*$. This is a contradiction.
