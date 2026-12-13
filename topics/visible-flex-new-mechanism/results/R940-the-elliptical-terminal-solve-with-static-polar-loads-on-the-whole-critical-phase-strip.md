# The elliptical terminal solve with static polar loads on the whole critical phase strip

**Proved.** Use the hypotheses and disk of the [elliptical return](./R940-a-small-elliptical-polar-disk-gives-the-required-return-for-any-fixed-positive-pole-tensor.md). In the original geodesic axes suppose $A$ has unequal eigenvalues, and take the local radial metric and static loads of the [critical interior equation](./R940-a-nonlinear-polar-equation-uniform-to-the-critical-complex-angle-with-the-value-at-the-pole-fixed.md). With any fixed such anisotropy, a sufficiently small ellipse and then a sufficiently small concentric **round** interior disk admit the following nonlinear solve.

* The free terminal sequence $d$ on the ellipse gives the remaining sequence including both means and two scalar outputs $C$. For real data and real phases, $C=0$ gives the actual Gauss and Codazzi solution with translated metric and **fixed** Cartesian form $A$ at the pole. All nearby regular such solutions are recovered.
* At zero load the ordinary return is unchanged, in particular its differential is the one used for the [large elliptic strip](./R940-the-positive-strip-can-have-arbitrary-elliptic-coefficients.md). The new constants are an invertible matrix times the polar value discrepancy.
* The outputs are analytic in their inputs on a common ball and holomorphic in phase in the open strip with continuous values on its closure,
$$
 |\Im \tau|\le s_*=\tfrac12\log(1/\mu),\qquad
 \mu=(\sqrt{\lambda_1}-\sqrt{\lambda_2})/
              (\sqrt{\lambda_1}+\sqrt{\lambda_2}).
$$
  The translation derivative rule of the critical interior equation applies.

Here is a high-order version for stability near a fixed background. Write $\mathcal R(d,h)$ for the ordinary return with phase suppressed, $h$ for the load with the low norm (3) of the interior equation, and $d_*$ for the smooth base data. For each prescribed finite range of orders $0\le r\le M$, after choosing the ellipse small enough, and then on sufficiently small low neighborhoods of $d_*,0$,
$$
 \begin{split}
 |(D_d\mathcal R(d,h)-D_d\mathcal R(d_*,0))e|_0&\le\eta |e|_0,\\
 |(D_d\mathcal R(d,h)-D_d\mathcal R(d_*,0))e|_r
 &\le\eta |e|_r+C_{M,\eta}(1+|d|_r)|e|_0,\\
 |D_h\mathcal R(d,h)k|_r&\le C_M(1+|d|_r)\|k\|_0.                       \tag{1}
 \end{split}
$$
Here $|\cdot|_r$ is the absolute sequence norm with weight $(1+|j|)^r$, and $\eta>0$ can be taken arbitrarily small **after** the base disk is fixed by reducing the low neighborhood. The high background norm is not required small in this reduction. Scalar outputs cost only low norms. The assertions concern the polar problem, without assuming that the rest of the sphere has a trivial bordered kernel.

## Localizing regularity in the virtual ellipse

Use the virtual solve of (1)–(3) of the elliptical return with unchanged metric and a pair of curl sources $J$ on an interior annulus, measured in $C^{4,1/4}$. The annulus will be round in the original $x$ coordinates and is contained in a compact subannulus of the elliptical variable $\rho$. Use the virtual form in the original Cartesian components there. Results about sources in those components carry over directly. Covariant Codazzi defects are tensors, the frame change is constant before changing to polar components, and (2) of the elliptical calculation uses exactly the two Cartesian defects after Gauss elimination. Equivalently one prescribes the residuals of the two solved Cartesian equations of the critical interior problem. If a fixed invertible linear combination was used to normalize those equations, undo it for the virtual source. No derivatives of $J$ enter this conversion.

Here are details of the regularity needed for this replacement of the earlier [whole-disk construction](./R940-the-full-nonlinear-Airy-disk-with-a-translated-material-perturbation-on-the-closed-critical-strip.md). In the divided remainder norm of (3) of the ellipse calculation insert the weight $(1+b(\rho)|j|)^r$, where $0\le b\le1$ is smooth and zero near the center. In each application the trace or source norm is taken with its local weight. The integrations of (3), including a factor $1+|j|$ on a source, are bounded with these weights. Indeed
$$
 \frac{(1+b(\rho)|j|)^r}{(1+b(s)|j|)^r}
      \le (1+C_b |j|\,|\log(\rho/s)|)^r .
$$
For $|j|\ge6$ use the one-sided kernels after division by $\rho$ with decay $e^{-|j+3||\log(\rho/s)|}$ and integrate the polynomial against the exponential. For smaller indices the weights are bounded, and the same comparison with $s=1$ handles the homogeneous term. The constant center columns are supported at frequencies $0,\pm2$.

Products use the absolute convolution estimate charging one high factor at a time with a constant depending on $M$. In a product of $n$ factors the largest weighted frequency can be charged with a factor $n^r$ and one can sum over the $n$ possible factors. Convergence on smaller balls absorbs these polynomial factors. The division by $\rho$ uses at least one remainder factor after subtracting center values. To see the high bounds without any dependence of the ellipse size on the later choice of the inner radius, choose the output weight zero through $\rho=1/3$ and one near $1$. Choose the inner disk small enough that all added sources lie in $\rho<1/4$. For a second, interior estimate only through order two, one can use a weight one near the source and zero at $1$, with $\sup|\rho b'|$ bounded independently of the inner radius. This can be done with a cutoff at a sufficiently small fixed fraction of the minimum $\rho$ on that annulus. The preceding constants use only this logarithmic derivative.

For clarity, if $\mathcal V(d,J)$ denotes the virtual return, put $N_r=1+|d|_r$ for the output weight and write $|\dot w|_r=|\dot d|_r+\|\dot J\|_{C^{4,1/4}}$ for input pairs. We have
$$
 \begin{aligned}
 |\mathcal V|_r&\le C_M N_r,\\
 |D\mathcal V\,\dot w|_r&\le C_M(|\dot w|_r+N_r|\dot w|_0),\\
 |D^2\mathcal V(\dot w,\tilde w)|_r
 &\le C_M\big(|\dot w|_r|\tilde w|_0+
           |\tilde w|_r|\dot w|_0+N_r|\dot w|_0|\tilde w|_0\big).          \tag{2}
 \end{aligned}
$$
The constants now allow dependence on the fixed radii. Indeed in the iterative (3) the high unknown term in the undifferentiated estimate has coefficient $C_M(\delta+\epsilon^2)$ from (1) there and the scaled connection, where $\delta$ bounds the low field and $\epsilon$ is the ellipse scale. Choose this coefficient below $1/2$ for both choices of weights. Known terms with angular derivatives of the metric on them cost bounded coefficients by the annular hypotheses. The source contributes only its low norm with the output choice. In the differential the same small coefficient multiplies the high differential. The other products have one high background factor times the low differential. Differentiating a second time gives the two high-input allocations and the high-background term in (2). These estimates first hold on the iterates and their differentials, and pass to the limit by finite truncation of the sums. Equivalently one can solve the differentials first at order zero and then at order $r$ by the triangular bounds. With the interior choice of weight the corresponding estimate through order two uses only $|d|_0$ and the indicated norm of $J$, since an additive $C^{4,1/4}$ source has summable angular coefficients through order two.

On fixed annuli around the source, the two angular orders give first derivatives and bounded second derivatives by (2) of the elliptical calculation. The local elliptic estimates used in the whole-disk construction then give $C^{5,1/4}$ on smaller annuli. They apply in these Cartesian coordinates because the leading system is a small perturbation of the constant elliptic one and the metric is smooth off the pole. Uniform low input bounds give analytic dependence there by the Cauchy formulas applied also to Hölder differences. Near zero in the absence of source one can take an interior weight through order two which is one all the way to zero. The weight comparison now only needs vanishing at $1$, and the same proof applies because the center terms have bounded frequencies. Hence the actual Cartesian variation from its own value at zero is $O(\rho)$ with bounded gradient on the punctured inner disk, using (2) of the ellipse proof. It extends as a Lipschitz field. These facts supply the regularity of the virtual field that is used in the annular gluing.

## Joining the critical disk

Keep the original $x$ frame, with a smaller scale $x=R X$ such that $|X|\le5$ lies inside $\rho<1/4$. Use static radial-entry loads supported in $|X|<1/4$ with precisely the support powers and norms of the critical interior equation. The phase translation is in the original $x$ angle. It is **not** translation of the angle of the ellipse. Use $J$ on $1\le |X|\le3/2$. Denote by $V$ the two virtual Cartesian form entries in that frame. In the notation of (3)–(8) of the whole-disk construction set
$$
 V_{\rm ext}=U_*+\chi_1(V-U_*),\qquad
 E=\mathcal D V_{\rm ext}-\chi F_g(V_{\rm ext}).
$$
Here $U_*$ is the chosen pair from $A$, and the cutoffs are in $|X|$. The support of $E$ is in $1\le|X|\le7/2$ and its size at the base is $O(R^2)$ with fixed scaled annular derivatives. The latter uses the original form expansion. Thus after choosing $R$ small, low neighborhoods at fixed radii give small sources. Solve the critical interior equation with this $E$ and fixed center, writing $U$ for its solution and $C$ for its excess constant at infinity. With the same $E$ let $Y$ solve the unchanged plane equation with that constant at infinity and free center. The latter is the ordinary small contraction of (4)–(5) in the whole-disk proof. It works for any fixed positive $A$ since its constant inverse is obtained by a fixed nonsingular real linear change of coordinates. At $C=0$ it gives $V_{\rm ext}$, and its value at zero has invertible derivative in $C$, close to identity by that contraction.

On the source annulus write $D=U-Y$ and use
$$
    J=F_g(V+\xi D)-F_g(V)-\xi(F_g(V+D)-F_g(V))-[\mathcal D,\xi]D,         \tag{3}
$$
where $\xi=1$ near the inner circle and zero near the outer one. For $h=0$ the two plane solutions with the same constant at infinity coincide, so the right side vanishes identically, also as $J$ varies. All exterior annulus outputs are analytic with bounds uniform to the strip edges by the critical result and the annular regularity just proved. Thus (3) is a contraction on the $C^{4,1/4}$ source space for small $\|h\|_0$, with solution analytic on a fixed ball. Return $\mathcal V(d,J)$ and $C$. At $h=0$ the value of $Y$ at zero with the solved $C$ is $U_*$. Subtract its value at $C=0$ and integrate the invertible derivative close to identity to obtain the asserted matrix relation to the virtual pole discrepancy. The two choices of independent entries there and in (1) of the elliptical proof are related by an invertible local analytic change on the positive Gauss surface.

For real phases and $C=0$ the actual pair is $U$ inside, $V+\xi D$ on the joining annulus and $V$ outside. Its defect vanishes by (3) and the matching of the two local equations on that annulus. The converse (10) of the whole-disk construction applies without any change of variables at the outer boundary. In detail, given the actual pair $Z_0$ on the small disk, solve the decaying constant-inverse equation
$$
 \mathcal D D_0=\chi\big(F_{g+h_\tau}(Z_0+(1-\xi)D_0)
                              -F_g(Z_0-\xi D_0)\big)
$$
by its small contraction. The virtual entries $Z_0-\xi D_0$ extend by the actual solution outside, solve with unchanged metric off the joining source, and have the same outside input $d$. Their source is (3) with $D_0$ in place of $D$. The $C^{1,1/4}$ center estimate puts them in (3) of the elliptical proof since the angular coefficients of the Cartesian remainder are bounded by $C\rho(1+|k|)^{-1-1/4}$. Thus they are the virtual solve. Adding $D_0$ to its cutoff extension on the plane gives the anchored solution, with the correct center and zero excess at infinity, by the displayed difference equation. Uniqueness first on the plane and then in (3) here recovers the actual solution. No step uses equality of the inner and outer angle variables.

## The high-norm perturbation estimates

At fixed radii, (3) gives
$$
 \|J\|\le C\|h\|_0,\quad
 \|D_dJ\,e\|\le C\|h\|_0|e|_0,\quad
 \|D_hJ\,k\|\le C\|k\|_0
$$
in its source norm by joint analyticity, uniform bounds and vanishing at $h=0$. The same low estimates for the corresponding plane outputs give bounded differentials for $C$. Apply (2) to the composite. For the difference of the direct $d$ differentials integrate $D^2\mathcal V$ on the segment between $(d_*,0)$ and $(d,J)$. Its high term on the test input is at most $C_M(|d-d_*|_0+\|J\|)|e|_r$. All other terms are bounded by $C'_M(1+|d|_r)|e|_0$. At order zero the difference tends to zero in operator norm directly by analyticity. The indirect terms through $J$ cost only the low input norms and satisfy the required smallness at zero. This proves (1). Uniform analyticity through the closed phase strip and phase translation at fixed $d$ follow as in (11)–(12) of the critical interior result, by uniqueness in (3). The only translated data are the specified static profiles in the round chart.

This makes the phase response and the high-frequency terminal test compatible at a fixed large polar anisotropy. It does not give the required nonrotational embedding with large material motion or the invertibility tests for its finite rows.
