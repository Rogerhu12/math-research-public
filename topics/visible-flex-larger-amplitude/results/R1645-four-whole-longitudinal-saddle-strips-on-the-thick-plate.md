# R1645 supplement. Four complete longitudinal saddle strips on the thick plate

**Proved.** Use the bent-plate mechanism of [R1638](R1638-a-thick-bent-plate-with-two-developable-faces-and-six-material-marks.md). Fix any $0<w\le1$. There is a single strong spatial-$C^2$ movie of a connected embedded closed sphere with $D_0<9.96$, all-time reach $>.998$, six-point material displacement $>2$ and image discrepancy $>.41$ for which a common metric holds simultaneously on

* both entire hard faces,
* both end caps,
* **four full rectangles** of material length $8.8$ and proper transverse width $w$, one on each edge of each face, including their attachments to the ends.

The rectangles carry the same fixed metric, strictly negatively curved up to each moving hard edge on the active longitudinal intervals. The normal curvature there changes sign over time at fixed material labels. The body keeps all the straight end pieces and centre neighbourhoods of this choice of plate. Two central return strips still need isometric realizations. In particular the long-extension examples here make no assertion that a short remaining return can be filled on that initial metric.

The construction extends the [two-branch characteristic theorem](R1645-a-true-isometric-saddle-collar-across-a-moving-zero-of-the-bent-plate.md) to variable longitudinal data and a fixed smooth-enough taper to zero at stationary points. In this supplement numerical references to equations (1)–(13) are to that proof.

## Variable coefficients and both sheets

In local coordinates consider the metric $dv^2+r(u,v)^2du^2$, with $r(0)$ in the transverse variable equal to one and $r_v(u,0)=0$. Set $p=r_v$. The rescaled equations needed here are
$$
 \begin{split}
 &r_{vv}=b_0^2 v^2 h(u)^2r,\qquad ln-m^2=-v^2h(u)^2,\\
 &(rn)_v=m_u+b_1^2 p l,\qquad m_v=l_u/r-2pm/r .
 \end{split}\tag{14}
$$
The nonnegative constants $b_0,b_1$ may vary over any fixed bounded set. The positive function $h$ has bounded $C^2$ norm and bounded inverse on the local interval. Only the unscaled geometric equations will be used to develop a surface.

Exactly as in (2) take $l=m=0$ on $v=0$, but prescribe $n=N_0(u)$ there. We allow either a regular interval, with $|N_0|$ bounded below, or a neighbourhood of one simple zero with $N_0'$ bounded away from zero. Assume bounded $C^2$ norms for the data. A normal reversal multiplies $l,m,n$ by $-1$, so take the zero increasing if applicable. Choose the initial coordinate $x$ by
$$
 dx/du=N_0(u)/h(u).
$$
Use $x=0$ at a zero. On the right branch let $f$ be its increasing inverse, and on the left its decreasing inverse. Each is extended by the value at the zero for $x<0$. On its positive domain $|f'|\asymp x^{-1/2}$. A regular interval just uses its single inverse with $|f'|\asymp1$ and no cut at zero. Work inside smaller intervals. Comparability constants are uniform for bounded data with the indicated lower bounds. In a simple-zero chart this follows by comparing $x$ to the squared distance from the zero.

Keep $\tau=v^2/2$, $D=d/\tau+p/(rv)$, $d=1/4$. Write
$$
 j=b_1^2prv,\qquad H_1=\frac{h'}{2h},\qquad H_2=\frac{h'}h+\frac{r_u}r .
$$
With $A,B,P,Q$ as in (3) the equations now are
$$
 \begin{split}
 A_b=B_a&=D(PB-QA)-H_2 AB,\\
 Q_a=-P_b&=j AB+H_1(PB-QA).
 \end{split}\tag{15}
$$
The three expressions in (4) are all multiplied by $h(u)$. In fact their two pullback forms are
$$
 rn\,du+m\,dv=h(P\,da+Q\,db),\qquad
 m\,du+(l/r)\,dv=vh(A\,da-B\,db).
$$
Differentiation gives precisely (14). The term from differentiating $h$ in the first form yields $H_1$, and the second exterior derivative in $(u,v)$ has coefficient $2pm/r-lr_u/r^2$. These formulas retain derivatives in the true longitudinal variable.

## Uniform local solution, including the new singularity in $Q$

Here are the details needed to justify the change of equations. Denote the positive sizes of the reference derivatives in (6)–(10) by $a_0=|A_0|$, $b_2=|B_0|$. Both signed derivatives have the sign of $f'$. For a simple zero the same estimates follow by comparison with $x^{-1/2}$ in the integrals defining the reference derivatives. The crossed identities (6) still hold exactly since they are linear identities for each initial function. For regular data both sizes are bounded above and below and (9)–(10) follow immediately. All uses of the integral equations may be restricted to initial intervals since the data at $(a,b)$ only use the subtriangle of $[a,b]$. Thus a local extension of the data beyond a smaller interval does not enter the result there.

For a simple zero and $b>0$ let
$$
 H_a=(1+t/|a|)^{1/4},\qquad H_b=(1+t/b)^{1/4}.
$$
Use weights one in the regular case. The bounds (7) give
$$
 H_a b_2+H_b a_0\le C(a_0+b_2),\qquad
 a_0b_2\le Ct^{-1/2}(a_0+b_2).
 \tag{16}
$$
The integrals of $a_0+b_2$ on fixed $a$ and fixed $b$ segments are at most $C\sqrt t H_a$ and $C\sqrt t H_b$ respectively. For instance the fields are bounded by $C(t')^{-1/2}(H_a+H_b)$ at the integration point. Along fixed $a$ the extra singularity at $y=0$ from $H_b$ is bounded after multiplication by $(t')^{-1/2}$ by a constant times $(t')^{-1/4}|y|^{-1/4}$. Both singular factors integrate by Cauchy–Schwarz on an interval of length $2t$. The other segment is identical with the roles exchanged. The corresponding triangle integral is $O(t^{3/2})$. The estimates for a simple zero refer to $b>0$. On a regular chart there is no cut or zero extension.

Use the contraction norm of the main proof replacing $t$ in its weights by $t^\sigma$ with $\sigma=1/4$, and using $a_0,b_2$. Equation (10) holds with the same change and a possibly larger $\rho<1$, by the identical half-mass proof. The diagonal bounds (9) hold for every exponent $q>1/4$ by integration of $(t/t')^{1/2}$. For input $A,B$ in that ball set
$$
 u=f(a)+\int_a^b B(a,y)\,dy .
$$
Then $|u-f(a)|\le C\sqrt t$ by (7). For two inputs at weighted distance $M$, its change is at most $CMt^{1/2+\sigma}$. Smoothly extend the coefficients a little beyond the chart for this iteration if necessary.

Solve (11) and both its first derivative integral equations with $jAB$ replaced by
$$
 G=j AB+H_1(PB-QA)
$$
evaluated on the inputs and the three unknowns $\tau,P,Q$. Use the three weights $t^{3/2},\sqrt t H_a,\sqrt t H_b$ for their deviations from $t,1/2,1/2$. This is a contraction in a fixed large ball for sufficiently small $T_0$. To check it, $j=O(t^2)$, $j_\tau=O(t)$, $j_u=O(t^2)$ by the scalar radius equation. Equations (16) bound $G$ by $C(a_0+b_2)$ at the centre and bound its change by $C\sqrt t (a_0+b_2)$ times the three-field norm at fixed input. The segment and triangle estimates above give the mapping and contraction properties. Two inputs at distance $M$ give changes of the three outputs bounded respectively by
$$
 CMt^{3/2+\sigma},\qquad CMt^{1/2+\sigma}H_a,\qquad CMt^{1/2+\sigma}H_b .
$$
This follows by applying the same estimates to the iterates with the extra factor $t^\sigma$.

Use (13) with the extra term $-H_2 AB$ added to $Z$. Here $D-d/\tau=O(t)$ with bounded first derivatives. It follows from (16) and the preceding estimates that
$$
 |Z|\le Ct^{-1/2}(a_0+b_2),\qquad
 |\Delta Z|\le CMt^{-1/2+\sigma}(a_0+b_2).
$$
In (13) these contribute at most $CT_0^{1/2-\sigma}$ in the ball norm and at most $CT_0^{1/2}$ to its Lipschitz constant. The crossed linear part still has norm less than one by (10) and $1<R<1/\rho$. This proves a uniform contraction and the equations (15). When applying (13) to a decreasing inverse its signed reference is negative in both components and the same positive weights bound the corrections. The fixed point satisfies
$$
 J=\operatorname{sign}(f')\,(a_0+b_2)(1/2+O(t^\sigma)).
 \tag{17}
$$
Indeed the two new errors in $P,Q$ multiply $B,A$ respectively, exactly as in (16).

For inversion it is now important that $Q$ need not be positive at the lower cut. Fix a value of $u$ strictly on its own branch. For fixed $t$ it is reached once by increasing $x$ on that branch since $A+B$ has fixed strict sign. Along that level of $u$, $\tau$ increases as a function of $t$ with derivative $2J/(A+B)$, bounded above and below by positive constants. This calculation applies off the cut $a=0$, and there is at most one crossing since $u(0,b)$ is strictly monotone in $b$. Continuity therefore gives a genuine local inverse, on both open branches and up to the common seam. Chart-end margins suffice since $|\tau-t|\le Ct^{3/2}$ and $|u-f(a)|\le C\sqrt t$. For regular charts the same argument uses only bounded weights.

At $a\to0$ with $b>0$ fixed let $R=P/A$, $S=Q/B$. Now $B,Q$ have continuous traces there, and $S$ has magnitude comparable to $\sqrt b$. The ratio $R$ satisfies
$$
 R_b=-j B+(H_2 R)B+(H_1+DR)(Q-RB).
 \tag{18}
$$
Every subsequential trace of $R$ is $O(b)$ by the bound on $P$ and $H_a/a_0=O(\sqrt b)$ in the limit. Two such traces must agree because the difference satisfies a scalar linear equation with coefficient $d/b+O(b^{-1/2})$, using $Q=1/2+O(\sqrt b)$ and $\tau=b/2+O(b^{3/2})$ there. For clarity, the sign in (18) is determined by $P_b=-jAB-H_1(PB-QA)$ and $A_b=D(PB-QA)-H_2 AB$. The coefficient in the difference equation from the $D$ term is positive $d/b$.

At the new cut $b\downarrow0$, $a<0$, we have $A\to0$, $B$ unbounded in magnitude, $P\to1/2$, and $|S|=O(|a|)$ in the limit. Here $P\to1/2$ follows from the fixed-$a$ integral because only the part between $0$ and $b$ contributes. The equation for $S$ is
$$
 S_a=j A+H_2 S A+(H_1-DS)(P-AS).
$$
As in the main proof, boundedness and these ordinary equations give compactness on every compact subinterval of the corresponding cut, and the coefficient limits determine the equations for all subsequential traces. At $b=0$ one has $u=u_*$, the common curvature zero, and $\tau=-a/2$. Hence the limiting equation is
$$
 S_\tau=-H_1(u_*)+D(u_*,\tau)S.
$$
Its $O(\tau)$ solution is unique since a nonzero homogeneous solution has order $\tau^d$. It is the same for the increasing and decreasing initial inverses. In particular $n\to 2h S/r$, $m\to-vh$, $l\to0$ on **both** sheets. At the other cut the formulas in $R,S$ are continuous since $|R|=O(b)$ and $|S|\asymp\sqrt b$. At the initial corner the estimates (7),(16),(17) give $|n|\le C(\sqrt{t+|a|}+t)$, $|m|\le Cv$, $|l|\le Cv^2/\sqrt t$, since one of $H_a,H_b$ is uniformly bounded. Thus the full shape is continuous up to the prescribed data. The weak equations follow across both cuts as in (5).

The same proof gives continuous dependence in the sup norm for compact families of the stated data. More explicitly, after centering each simple zero, the normalized inverse derivative $\sqrt x f'(x)$ extends continuously to zero with its signed nonzero limit, jointly in the parameters by the integral defining $x$. It varies uniformly on a smaller fixed chart. Dominated convergence in the reference integrals gives continuous dependence in the corresponding weighted bounds relative to the model weights (7), by taking the sup difference of those normalized derivatives. The contraction iterates converge uniformly in their weighted norms, and on compact subsets off the cuts they are jointly continuous. At the cuts the ordinary-equation compactness and uniqueness arguments apply to any converging sequence of parameters, with the same $O(b)$ and $O(|a|)$ bounds, giving joint continuity there too. Regular charts follow with bounded inverse derivatives only.

## Agreement of local charts

Only local characteristic triangles have been used. Solutions agree on overlaps after shrinking the transverse interval so their initial intervals lie within the common chart. For a regular portion the initial $x$ coordinate is unique up to translation. For a reversal of the sign of the normal one also exchanges $(a,b)$ with $(-b,-a)$, so that $A,B$ become $-B,-A$, $P,Q$ become $Q,P$ and all three entries of (4) change sign. The constructions agree by uniqueness of the integral equations on the smaller triangles. In particular this compares a regular chart with the regular part of a simple-zero chart. Both constructions belong to the uniqueness class there since (13) and (9) give $O(t^{1/2})$ relative corrections to the reference. For example one may repeat the contraction with weight $t^{3/8}$, or use the same inequalities with weight $\sqrt t$ in a sufficiently large fixed ball, where the nonlinear term is bounded and its Lipschitz constant is small. Thus shrinking to a smaller time interval absorbs fixed changes of norm. Near a simple zero both charts use the same initial centre and the same signed inverse sheets. Agreement on compact families of smaller overlaps only requires a uniform positive reduction, by the uniform estimates and the finite chart cover. This argument uses uniqueness of the particular integral construction and does not require uniqueness of arbitrary $C^2$ immersions.

## The actual full moving edges

Keep the nonstraight clock of R1638 but replace its even smoothing kernel by the probability density proportional to $(1-(s/.005)^2)^6_+$. This retains every estimate that used only its support, evenness and the Lipschitz constant of the triangular angle. On the positive active interval $(a_*,b_*)=(.015,4.385)$ write the smoothed positive angle as $\theta$. It is symmetric about $L/2$, increases then decreases strictly there, and its endpoints have order eight. The order follows by integrating the product of a linearly increasing ramp with a sixth-order kernel tail. More precisely near the left end it has the form $d_*^8$ times a positive smooth factor for $d_*=s-a_*$, and similarly at the other end.

The angle is log-concave on that interval. One direct verification writes the convolution as $\int F(y)G(s-y)\,dy$ of the nonnegative triangular function on its positive support and the smoothing kernel. Its logarithmic derivative is the expectation of $F'/F$ for the normalized weight $F(y)G(s-y)$. The derivative of this expectation is its covariance with $G'(s-y)/G(s-y)$ by differentiation. The first function is decreasing in $y$ and the second increasing, giving nonpositive covariance by the paired difference formula. The endpoint singularities are integrable with the indicated weights and the derivative formulas follow directly from differentiation of the original integrals. The reflected negative support does not enter this convolution. Also $\theta''<0$ at its unique maximum, by convolution of the negative point mass there in the triangular second derivative.

With $k_0=\pi/L$ and $\chi=.01\theta\cos(k_0s)$, the pair $(\theta',\chi')$ satisfies
$$
 \theta'\chi''-\chi'\theta''
 =.01 k_0\big[(\theta\theta''-2\theta'^2)\sin(k_0s)
              -k_0\theta\theta'\cos(k_0s)\big]<0 .
$$
Log-concavity and the sign of $\theta'\cos(k_0s)$ prove this also off the maximum. Thus for $\alpha=\lambda\theta+(1-\lambda^2)\chi/2$, $-1\le\lambda\le1$, all zeros of $\alpha'$ in the active interval are simple. This applies on the reflected interval by oddness. Near either endpoint where $\theta'$ is nonzero inside, $\alpha'=\theta'[\lambda+.005(1-\lambda^2)R(s)]$, with
$$
 R(s)=\cos(k_0s)-k_0(\theta/\theta')\sin(k_0s).
$$
The bracket is smooth to that endpoint. The derivative of $R$ there is $-(1+1/8)k_0\sin(k_0s)\ne0$. Consequently the bracket and its derivative cannot both be small uniformly, including the ends. The same facts hold after reflection.

On either plate, at material height $z=\pm h_{\rm plate}$, use $u=s-z\alpha(s)$ and
$$
 N_0(u)=\frac{\alpha'(s)}{1-z\alpha'(s)} .
$$
These are the exact longitudinal normal curvatures in the central-curve normal. The positive derivative lower bound on $s\mapsto u$ is uniform, and it fixes every endpoint of an active interval. Simple zeros remain simple. Near each endpoint at distance $d_*$ in $u$, $N_0=d_*^7 F(u,\lambda)$, where $F$ is uniformly smooth there and $|F|+|F_u|$ is bounded below after decreasing the endpoint neighbourhood. Indeed the change of coordinate differs from the identity by $O(d_*^8)$ and its first derivative differs from one by $O(d_*^7)$. These properties hold also for the two orientations of the transverse side.

## A fixed taper and a prescribed transverse width

On each active material interval $(a,b)$ put $H(u)=((u-a)(b-u))^{12}$ and set $H=0$ outside the two intervals. Choose the same positive constant $\epsilon$ for all four strips. On the whole side in material distance $V$ use
$$
 g=dV^2+r(u,V)^2du^2,\qquad
 r_{VV}=\epsilon^2 H(u)^2 V^2 r,\qquad r(u,0)=1,\quad r_V(u,0)=0.
 \tag{19}
$$
Thus its curvature is exactly $-\epsilon^2H^2V^2$. This metric is independent of the plate heights and the motion parameter.

To check the construction up to a fixed $0\le V\le V_*$ take a chart $u=u_0+\ell \xi$, $v=\beta V$, with positive normalizations $q,H_0$ and
$$
 \beta^2=\epsilon H_0/(q\ell),\qquad h(\xi)=H(u)/H_0 .
$$
Use (14) in $\xi,v$ with $b_0=q\ell$, $b_1=\beta\ell$, $n(\xi,0)=N_0(u)/q$. The resulting physical second form on the orthonormal pair $\partial_V,\partial_u/r$ has entries
$$
 l_{\rm phys}=q(\beta\ell)^2l,\qquad
 m_{\rm phys}=q\beta\ell m,\qquad
 n_{\rm phys}=q n .
$$
Direct substitution gives Gauss and both Codazzi equations for (19). This scaling also respects the integral construction on overlaps since the auxiliary time is $\tau=\beta^2 V^2/2$ and the initial variable satisfies $dx=\beta^2 N_0(u)\,du/(\epsilon H(u))$. After division of $a,b,\tau$ by $\beta^2$ and returning to physical $u$, (15) becomes the original physical system with coefficient $\epsilon H$ and $b_0=b_1=1$. Thus the same characteristic triangles are used, with common rescaling of both labels and, if necessary, translation or normal reversal. This verifies the comparison under different chart normalizations.

In an endpoint region take the centre $u_0$ at distance $\ell$ from the endpoint. Restrict to a fixed smaller rescaled interval, for instance $|\xi|<1/3$. Choose
$$
 H_0=\ell^{12},\qquad q=\ell^7(|F(u_0,\lambda)|+\ell) .
$$
There $h$ has uniformly bounded positive upper and lower bounds and bounded $C^2$ norm. The normalized initial curvature has bounded $C^2$ norm, with the sum of its magnitude and its first derivative magnitude bounded uniformly below. To see the latter assertion, the power $d_*^7/\ell^7$ is a bounded invertible smooth multiplier. If $|F(u_0,\lambda)|$ dominates $\ell$ by a sufficiently large factor, the normalized function itself is bounded away from zero. Otherwise $|F_u|$ is bounded below throughout the patch and the normalized derivative of the bracket has a positive lower bound. Multiplication preserves the lower bound on the sum of the two magnitudes up to a uniform factor. We may therefore cover by uniformly sized smaller regular or simple-zero charts. For example where the function is sufficiently small, its derivative keeps a strict sign over a fixed neighbourhood by the second derivative bound, and a nearby simple root is enclosed. The construction allows extra margin on both sides of each selected chart.

Now $\beta^2\le\epsilon\ell^3$ there. On compact active subintervals ordinary fixed scales and the proved simple-zero property suffice, using finitely many parameter neighbourhoods. Thus $\beta V_*$ is uniformly small when $\epsilon$ is small. The chart comparisons above apply uniformly by using fixed margin in the normalized charts. More explicitly, in an endpoint region choose overlapping windows with centre distances in a geometric progression of ratio sufficiently close to one. Adjacent scales $\ell,H_0,q$ and $\beta$ then have bounded ratios by the Lipschitz bound on $F$. On each normalized window take regular and simple-zero subintervals with a uniform positive margin around the target points, by the uniform derivative bounds just proved. The characteristic triangles restrict to these overlaps for all sufficiently small $\epsilon$, since $t=O((\beta V_*)^2)$ and the longitudinal displacement from the initial labels is $O(\sqrt t)$ in normalized coordinates. If a point is very near an initial zero, both overlapping constructions use its two-sheet chart, and if the distance to that zero is bounded below they restrict to the regular equations. One can impose those alternatives uniformly by covering the zero set first with smaller zero neighbourhoods and using the regular construction outside a still smaller neighbourhood. The uniformly bounded ratios preserve the comparison of the corrections. The choices of chart do not affect the developed coefficients.

It follows that the physical second form extends continuously by zero at each stationary endpoint because its three sizes there are at most constant multiples of $q(\beta\ell)^2,q\beta\ell,q$, all tending to zero. Extend by the zero second form throughout the remaining intervals where $H=0$. The weak equations hold across each join by the same continuous-trace argument. The fields are jointly continuous in the motion parameter, and as $\epsilon$ goes to zero they converge uniformly on these rectangles to $(0,0,N_0(u))$. On compact active parts this follows from the initial traces and uniform local estimates. Near the ends the displayed bounds are uniform and $q$ itself is uniformly small. The metric (19) tends to the Euclidean metric in $C^2$ by its scalar ODE. In this existence argument a **single positive** $\epsilon$ will be fixed. The equations on the four strips are exact for that choice.

## Closing the present movie and the outstanding returns

Set $V_*=1.1w$. Use the wider-body construction of R1638 with the polynomial kernel above and with auxiliary planar half-width $W'=W+V_*$, $W=.035$. Reduce only the lateral semiaxis of the additional ellipsoid from $1.40$ to $1.40-V_*>0$. Its longitudinal and vertical semiaxes are unchanged. Thus $W'+.01+1.40-V_*=W+.01+1.40$. The initial diameter bound in R1638 is unchanged, as are the thickness, angle, tube and six-mark estimates. This uses the broad solid directly before the saddle perturbation in that article. All transverse ends remain rigid. In the central parts of its faces the coordinates $u,V=|y|-W$ are Euclidean for $0\le V\le V_*$. The more central portions $|y|\le W$ will be retained entirely.

Develop (19) on each of these four rectangles using the actual position and frame of the corresponding face at $V=0$. The boundary data are $l=m=0,n=N_0$, so agreement along the whole edge follows from its ordinary frame equations. At the stationary longitudinal ends the development is an actual planar translation in $V$ since both the connection and the second form vanish there. It agrees with the old plate on an open neighbourhood of the two end caps. The uniform convergence just established gives uniform $C^2$ convergence of the developed maps to the original straight transverse extrusions by integrating the frame equations in $V$ from their prescribed initial values, and then using the frame and position equations for all first and second derivatives. This also gives strong spatial-$C^2$ continuity in the movie parameter.

Replace the old map by these actual developments for $0\le V\le w$ and multiply their displacements by a smooth cutoff falling from one to zero inside $w<V<V_*$. Since $w$ was fixed first, this is uniformly $C^2$ small for sufficiently small $\epsilon$. No seam changes on the hard faces or the ends. The compact normal map through radius $.9985$ stays injective and regular by the same local inverse and separated-pair argument as in R1638. The strict diameter, image and label margins give the stated bounds for the new closed movie. Both sides, both complete plates and both ends use the same material body and the same time. The remaining two returns include the cutoff regions and the two outer roundings. The construction does not assert that those remaining material metrics agree, even approximately to a prescribed tolerance. In particular decreasing $\epsilon$ does not solve those equations.
