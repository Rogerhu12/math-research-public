# A single localized meridian change for a mixed branch and its sharp tail cost

**Proved.** At the [double reference](./R940-two-independent-resonances-of-a-single-thick-rotational-reference-and-a-nonzero-quadratic-coupling.md) the mixed branch need not be obtained by prescribing both amplitudes and fitting two independent detunings. Any one nonnegative, nontrivial, smooth bump of the radius variable $f$ in a fixed outer positive interval outside the assignment can produce two branches with opposite fourth-harmonic signs. Apart from the optical multiplier of order $e^2$ and its induced profile, the change of $f$ for this construction is compactly localized. We also give the exact best first-order $L^\infty$ cost for the separate version using changes of $B=f''/f$ supported in the final constant region. These costs matter because the sizes of the two physical displacement modes alone ignore the rotational change of the shape operator.

## One direction

Use the notation of the [mixed construction](./R940-prescribing-all-resonant-waist-harmonics-at-once-on-genuine-closed-spheres.md) and its [real motion](./R940-genuine-two-mode-motions-with-a-common-metric-and-two-simultaneous-material-gains.md). Fix the second cosine coefficient of the physical waist field $U$ to be $ea$ with $a\ne0$ and put the fourth one equal to $eb$ with $b$ now variable. Let $h$ be the first variation of the profile coefficient $B$ under a single smooth meridian parameter $\alpha$ with the optical multiplier fixed at zero. Suppose
$$
                t_2=2\int y^2 h,\qquad t_4=4\int z^2 h
$$
are both positive, where $y,z$ are the second and fourth homogeneous modes with value one at the waist. Use a direction supported on a fixed compact interval of the outer positive strip away from the assignment, with no change in the constant tail rate. The direction may be given directly as $B+\alpha h$, or by adding $\alpha w$ to the profile $f$ obtained after the optical adjustment and computing its new $B$. In the latter version the first derivative is $h=(w''-Bw)/f$ and
$$
   \int Y_l^2 h =
        2\int\frac{w}{f}\left\{(Y_l'-f'Y_l/f)^2+(l^2-1)B Y_l^2\right\}.
                                                                         \tag{1}
$$
This follows by integrating the term in $w''$ twice and substituting $Y_l''=l^2 BY_l$. Thus either a nonnegative nonzero $w$ or a nonnegative nonzero direct $h$ works. The cutoff supports can always be separated from the forcing columns.

Write $\alpha=e r$. Keep both forcing coefficients until completing the normalized analytic solve. For $(r,b)$ in bounded neighborhoods of the prospective values the forcings are analytic in $(e,r,b)$ and vanish to order two in $e$ by resonance at the origin. The optical multiplier $\beta$ is $O(e^2)$ there as in the mixed proof. By (5) of the [reciprocity identity](./R940-exact-reciprocity-for-a-resonant-frequency-and-its-double.md) the values at zero of the two negative forcings divided by $e^2$ are
$$
                 t_2 r a+I_2 a b,\qquad t_4 r b+I_4 a^2 .
$$
Here $I_4=5I_2>0$. Their two roots are
$$
                  b=\pm |a|\sqrt{5t_2/t_4},\qquad r=-I_2 b/t_2 .         \tag{2}
$$
The determinant in $(r,b)$ is $-2I_2 t_4 a b\ne0$. Hence both continue analytically for small $e$. This proves the existence of the two genuine closed spheres using one direction in addition to the optical multiplier. For those preparations satisfying the two positive optical inequalities, the entire motion proof applies to these branches. Indeed $b(e)=b(0)+O(e)$ and $r(e)=r(0)+O(e)$ give the same first-order fields, detuning and matrices (2)–(3) of that proof with the limiting constants. Its bounds (1) hold for the limiting choices of $a,b$. The final polar changes in the motion are additional to the single direction of the static step.

## Minimizing the cost in the constant region

Now consider general smooth first-order changes $h=dB_e/de|_0$ supported in compact subintervals of the final constant region $x>x_*$. As before the coefficient change on the negative annulus is of second order. Let $B=q^2$ on the tail, $y_*=y(x_*)$, $z_*=z(x_*)$ and
$$
            A=\frac{2q I_2}{y_*^2},\qquad C=\frac{q I_4}{z_*^2}.
$$
These are positive. Write $u=\exp(-4q(x-x_*))$ and denote the same $h$ in this variable by $H$. Since $y=y_* u^{1/2}$ and $z=z_*u$, (3) of the mixed construction requires exactly
$$
             \int_0^1 H(u)\,du=P=-A b,\qquad
             \int_0^1 uH(u)\,du=Q=-C a^2/b .                             \tag{3}
$$
The infimum of $\|h\|_\infty$ at fixed $a,b\ne0$ is
$$
                  L_*=2|Q-P/2|+\sqrt{4(Q-P/2)^2+P^2}.                  \tag{4}
$$
Indeed for $|H|\le L$, $|P|\le L$, the maximum of the centered first moment is achieved by $-L$ followed by $+L$, with switch at $\sigma=(1-P/L)/2$. Subtracting this maximizer from any competitor and integrating against $u-\sigma$ proves the assertion by signs. The maximum is $(L^2-P^2)/(4L)$. Reflection gives its negative and convex combinations give the entire interval. Solving the inequality gives (4). Approximate the extremizer in $L^1$ by smooth interior cutoffs and convolutions at no increase in sup norm, then correct the two moments by two fixed smooth interior bumps at distinct mean positions. The corrections tend to zero in sup norm. For each such smooth choice the first-order change really can be used in the mixed theorem, by prescribing the direction $e h$ and correcting with two independent profiles in the same tail. The extra profile coefficients are $O(e^2)$ by (3) and the invertibility of the two-row derivative after dividing the forcings by $e$.

Two consequences help select a leading ratio.

* An $H$ with no change of sign is possible with smooth compact support exactly when $0<Q/P<1$, or $|b/a|>\sqrt{C/A}$. Necessity follows from the strict range of $u$ and sufficiency by a symmetric smooth bump around $Q/P$. In particular an equal-sign profile direction concentrated very near the pole drives up the fourth-mode ratio in (2).
* Over all choices of $b$ the best cost is $|a|\sqrt{2AC}$, with $|b/a|=\sqrt{2C/A}$. Indeed $L\ge\max(|P|,2|Q|)$, the minimum of this latter expression occurs when $P=2Q$, and the constant function then gives equality in the relaxed problem. The minimizing ratio can be realized exactly in (2) using nonnegative $H$ symmetric around $1/2$, with costs arbitrarily close to that infimum. In the compactly supported class exact equality of the cost would force a nonzero constant almost everywhere and so is unavailable.

For example, take the block limit in the double reference and the start of its last layer as $x_*$. Inserting its enclosures for $q,y_*,z_*$ and $I_4$ into the displayed formulas gives
$$
 4.19087<A<4.19089,\quad .29594<C<.29595,\quad
 .37580<\sqrt{2C/A}<.37582,\qquad 1.5749<\sqrt{2AC}<1.5751 .
$$
For $|a|=|b|=1$ the infimum (4) lies between $9.1230$ and $9.1233$. The strict inequalities persist under sufficiently close smoothing and gap preparations with $x_*$ at the beginning of the ultimate constant tail tending to the third join. In making the small final resonance corrections one can choose their supports in the constant region arbitrarily close to that join before fixing their sizes. For a later chosen $x_*$ use the exact expressions with its own $y_*,z_*$. The calculation prices the first-order change of $B$ on that region only. It does not control the nonlinear radius of convergence, and a change supported earlier has different costs.
