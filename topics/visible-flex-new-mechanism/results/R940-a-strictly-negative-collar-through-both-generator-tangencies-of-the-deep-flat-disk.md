# A common strictly negative collar around the entire turning flat disk, through both tangencies of the generators

**Proved.** The [deep bend construction](./R940-turning-a-flat-disk-across-a-deep-bend-forces-both-displacements-under-every-isometric-return.md) admits a change on the flat disk and its neighborhood giving the following properties together:
$$
        D_0<9.95,\qquad\inf_t\operatorname{reach}>1,\qquad
         \delta_{\rm mat}>3.04,\qquad\delta_{\rm E}>0
$$
on a continuous closed sphere movie with both displacements at one time. The exact common metric now includes the entire disk of radius $a=3.64$ and a full annulus of **strictly negative** curvature out to radius $3.65$. In material Cartesian coordinates it is
$$
  e^{2\lambda(\rho)}(dp^2+dq^2),\quad \rho^2=p^2+q^2,\qquad
  \Delta\lambda=\epsilon^2 F(\rho^2-a^2)^2 ,
  \quad
  F(d)=\begin{cases}\exp(-1/d)&d>0,\\0&d\le0,\end{cases}                \tag{1}
$$
where $\lambda=0$ on the disk and $\epsilon>0$ is any sufficiently small fixed number. The patch can have any prescribed finite regularity at least $C^2$ by taking the smallness accordingly. Its metric is smooth. The inner disk still turns by a full quarter in the material coordinates and its image changes. Every exact closed return with $D_0\le10$ and reach at least one throughout still forces simultaneous marked change $>3.03$ and positive unmarked change at some times.

The exterior common metric is open. The significance of the collar is that the angular second form of a bent flat disk vanishes at the two points where its straight generators touch the rim. Division by that entry in the circular Cauchy problem is singular. We prescribe data across the generators, and control the two coalescing speeds through the whole flat region instead.

## Preparing the bent disk

Use the cylinder chart $(C_u(x),y)$ of the deep bend proof. It is a product chart on every closed subdisk of radius below $3.67$ on the inner copy, by taking the distance smoothing cutoff to keep a larger neighborhood, say through $3.663$. On this chart adjust the unit-speed planar curve slightly. Keep its central circular interval around zero, keep reflection in $x=0$, and give it **strictly positive** curvature everywhere. For example add a small positive constant times an even smooth function of $x$ to its nonnegative curvature, zero on a central subinterval and one before the old curvature could vanish. Integrate the angle and tangent from zero with the old values there. Choose the change as small as desired in each needed norm, uniformly in physical time. Extend the curvature as a positive smooth function for $|x|\le4$ and farther as needed. For the immersion to come use the normal pointing towards the curvature vector of the directrix, and denote this curvature by $\kappa(x,t)>0$.

For the displacement calculation we may arrange the initial half-separation at $x=\pm a$ below $1.020$ and both outward unit tangents within angle $.001$ of the same upward direction. In the final pose these two material labels are again the ends of a straight segment with opposed outward tangents. The initial half-separation after continuing both radii along an exact extension by $\ell=\pi/4$ is at most
$$
      1.020+\int_0^\ell\sin(s+.001)\,ds
             \le 1.020+1-\cos\ell+.001\ell .
$$
The lower bound on the final half-separation is still $a+\sin\ell$. Their difference exceeds $3.03$. The central cylindrical neighborhoods of different curvature give the same unmarked argument as before. The original exterior marks of the carrier are unaffected by our local change. We will make the actual change on this carrier only after solving the patch equations.

## A system nonsingular in space across the straight generators

For now use ordinary coordinates $x,y$ with $x^2+y^2=\rho^2$, before the material rotation. Write $L,M,H$ for the $xx,xy,yy$ covariant second form entries and $b=\sqrt{-K\det g}$. The Gauss and Codazzi equations for the conformal metric of (1) are
$$
       H=(M^2-b^2)/L,\qquad b=\epsilon e^\lambda F,\qquad
       L_y=M_x+\lambda_y(L+H),\qquad
       M_y=H_x-\lambda_x(L+H).                                         \tag{2}
$$
The signs follow from $\Gamma^x_{xx}=\lambda_x,\ \Gamma^y_{xx}=-\lambda_y,\ \Gamma^x_{xy}=\lambda_y,\ \Gamma^y_{xy}=\lambda_x$ and their interchanges. We want $L=\kappa$, $M=H=0$ on the flat part. The initial data on $y=0$ for the full computation will be $L=\kappa,M=0$.

First replace $F$ by $f=F+\sigma$ with $0<\sigma\le1$ and use the corresponding radial $\lambda_\sigma$, normalized to be zero at the origin. Drop the subscript during the estimates. Then $b>0$. Set
$$
           V=M/(bL),\qquad W=1/L,\qquad J=1+b^2(V^2-W^2).
$$
Direct substitution in (2) gives
$$
 \begin{aligned}
   V_y+\frac{b_y}{b}V
       &= b(V V_x-W W_x)+b_x(V^2-2W^2)-(\lambda_x/b+V\lambda_y)J
                                                       =:G_1,\\
   W_y &= b(V W_x-W V_x)-b_x V W-W\lambda_y J
                                                       =:G_2 .
 \end{aligned}                                                          \tag{3}
$$
For example for $p=M/L,\ q=b/L$, the first transport terms for $p$ are $p p_x-q q_x-q^2 b_x/b$, and the one from the connection is $-(\lambda_x+p\lambda_y)(1+p^2-q^2)$. Substituting $p=bV,\ q=bW$ gives the first row of (3). The principal matrix of (3) is symmetric. We march in the positive $y$ direction with data $V=0,W=1/\kappa$. The large undifferentiated coefficient $b_y/b$ has the damping sign. Its spatial derivatives require an estimate.

Work on $0\le y\le4$ with a periodic extension in $x$. Replace $x^2$ in all coefficient arguments by a smooth nonnegative periodic function equal to $x^2$ on $|x|\le4$, constant near the periodic endpoints outside this interval. Extend the positive $\kappa$ periodically and smoothly as well. In the square all coefficients keep their original meaning. Outside the square only the symmetric system is used. In the estimates one can include physical time $t$ as a second periodic spatial variable with zero coefficient on $\partial_t$, by smoothly extending the data to a larger time circle. In particular all estimates can hold jointly across the whole movie. Write $\partial$ for these tangential derivatives and $\|\cdot\|_m$ for an integer Sobolev norm in these variables.

## Estimates through the vanishing coefficient

Fix an integer $m\ge6$. All constants below may depend on $m$ and the positively curved directrix, but are uniform in $0<\sigma,\epsilon\le1$. At any fixed $x$ the factor $f$ is nondecreasing with $y$. With $w$ the extended squared radius, the radial potential is given by
$$
          \lambda_w(w)=\frac{\epsilon^2}{4}
                      \int_0^1(F(sw-a^2)+\sigma)^2\,ds,
                 \qquad \lambda(0)=0.                                  \tag{4}
$$
Thus $b_y/b\ge0$. For every arbitrarily small $\nu>0$ and the finite list of derivatives needed through order $m+2$, we have
$$
 \begin{aligned}
  |\partial^i b|&\le C_\nu\epsilon f^{1-\nu},&
  |\partial^i(\lambda_x/b)|+|\partial^i\lambda_y|
                              &\le C_\nu\epsilon f^{1-\nu},\\
  |\partial^i(b_y/b)|&\le C_\nu f^{-\nu},&
  |\partial^i(1/b)|&\le C_\nu\epsilon^{-1}f^{-1-\nu}.                    \tag{5}
 \end{aligned}
$$
Indeed any positive derivative of $F$ is bounded by a constant times $F^{1-\nu'}$ for any $\nu'>0$, by absorbing a polynomial in $1/d$ into the exponential. All positive-order derivatives of $\lambda$ cost at most $C\epsilon^2 f^{2-\nu'}$ by (4), using monotonicity inside its integral. The quotient and product rules give (5) on choosing $\nu'$ small enough for the finite list. The same bounds for derivatives of the factors hold if some tangential derivatives are replaced by $y$ derivatives. Here $f\le2$, so increasing the constants covers $f>1$.

Assume temporarily that $\|U\|_m\le B_0$ where $U=(V,W)$ and $B_0$ is a fixed number larger than twice the initial norm plus two. In (3) every summand of $G_1,G_2$ has a small coefficient from (5), including the principal part. Using $H^{m-1}$ products gives for $i\le m-1$
$$
         \| f^{-3/4}\partial^i G_j\|_0\le C(B_0,m)\epsilon .
$$
In these estimates the indicated weight is applied **after** differentiation. For example, every derivative of the coefficient of $V V_x$ is small with the stated weight, and the total derivative count on the fields is at most $m$. Put a highest derivative in $L^2$ and the others in $L^\infty$ by the two-dimensional embedding at the given order.

Use the first equation itself before estimating the commutators:
$$
          V(x,y,t)=\frac1{b(x,y)}\int_0^y b(x,z)G_1(x,z,t)\,dz .
$$
For $i\le m-1$ it yields
$$
                   \| f^{-1/2}\partial^i V\|_0\le C(B_0,m)\epsilon.      \tag{6}
$$
Indeed differentiate the two factors of $b$ or its reciprocal and the source by the product rule. The coefficient on $f(z)^{-3/4}\partial^jG_1(z)$ in the weighted integral is bounded by
$$
        C f(y)^{-3/2-\nu} f(z)^{7/4-\nu}\le C'
$$
by monotonicity, say with $\nu=1/16$. This applies also when the factors are undifferentiated. Integrating the $L^2$ norms over the bounded $y$ interval proves (6). Thus for $1\le j\le i\le m$ every commutator term
$$
          \big(\partial^j(b_y/b)\big)\partial^{i-j}V
$$
has norm at most $C(B_0,m)\epsilon$ by (5),(6). This is where the strict loss of at least one derivative on $V$ pays for the one differentiation in $G_1$. There is no estimate required on an unweighted high derivative of the damping coefficient alone.

Now differentiate (3) through order $m$, pair with the differentiated fields and integrate in the periodic variables. The undifferentiated damping term has the useful sign. Integrating the symmetric principal part once by parts only needs the first derivative of its matrix. In the other principal commutators at least one derivative falls on a matrix coefficient. The total derivative order in any product on fields is at most $m+1$ with individual orders at most $m$, so all but a highest factor are bounded in $L^\infty$. The small coefficient still supplies $\epsilon$. Combined with (6) this gives
$$
                   \frac{d}{dy}\|U\|_m^2\le C(B_0,m)\epsilon .           \tag{7}
$$
For sufficiently small fixed $\epsilon$ this improves the provisional bound on the whole interval. Also (3),(5),(6) give $\|U_y\|_{m-1}\le C\epsilon$ including the damping term, so $W$ stays uniformly positive and $U$ stays within $O(\epsilon)$ of its initial data in that lower norm.

For completeness these bounds can be implemented by classical solutions for each fixed $\sigma>0$. The principal matrix is diagonal in $V+W,V-W$, with speeds up to sign $b(V-W), b(V+W)$. Freeze the trial fields in these speeds and on the right in the undifferentiated sources and solve the two scalar transports on a short interval by characteristics. For fixed $\sigma$ all coefficients are smooth. The differentiated integral equations bound first derivatives on a short interval by a fixed multiple of the initial bound plus one, since the differentiated speeds and sources use at most first derivatives. Differences in the undifferentiated fields contract there by the interval length times the common Lipschitz bound, from the difference equation along one characteristic family. Higher derivative bounds for the smooth iterates on a sufficiently short interval follow successively from the differentiated transports: the highest terms are linear in derivatives of that order of the trial and of the new field, with coefficients controlled by the first derivative bound. Taking one more derivative for compactness gives a classical solution. Equivalently one can iterate the highest-order integral inequality, bounding the successive ordered integrals by the exponential series. On continuation the highest derivatives of a solution satisfy linear transport systems with lower terms, so they remain bounded on finite strips while the first derivatives stay bounded. The local construction then continues as long as the latter bound holds. Estimate (7) ensures this through $y=4$ for each $\sigma$. The interval sizes in this existence argument can depend on $\sigma$, whereas (6),(7) do not. Extend to negative $y$ by odd $V$ and even $W$ using the reflection symmetry of the smooth initial value problem.

## Passing to zero and integrating the maps

Pass back to
$$
              L=1/W,\quad M=bV/W,\qquad H=(M^2-b^2)/L.
$$
The tangential norms through $m$ are bounded uniformly. These entries are close to $(\kappa,0,0)$ in $H^{m-1}$ uniformly in $y$. Within the square their transverse derivatives can now be recovered by (2), which has **no** division by $b$. In the periodic extension this calculation uses the same equations with the extended coefficients. More directly the algebra from (2) to (3) is reversible for each $\sigma>0$, with no derivative of curvature required in the reconstruction beyond those of $b^2$. The coefficients $b^2,\lambda$ have uniform bounds through every fixed derivative order and converge smoothly to their limiting values. Induction in (2) bounds $\partial_y^j(L,M,H)$ in $H^{m-j}$ for $j\le m-2$, using the product rule and the positive lower bound for $L$. Subtracting $(\kappa,0,0)$ gives $O(\epsilon)$ through the same orders with one fewer derivative, for $j\le m-3$. This follows inductively since the limiting cylindrical tuple at $\epsilon=0$ solves the system with zero coefficients and $H=0$.

Choose $m$ larger than the desired finite order by at least six. Sobolev embedding in the periodic variables and compactness on the square give a subsequential limit with the required joint regularity, satisfying (2) for (1). On $x^2+y^2<a^2$ we have $b=0$, so $M=0$ by the uniform bound on $V$ and $H=0$ as well. Then $L_y=0$ there and $L=\kappa(x,t)$. This holds through the boundary by continuity.

The square is simply connected. Integrate the frame and position using the prescribed first and second forms, starting at the center with the cylinder placement. To recall the compatibility argument, integrate along $y=0$ and then on the $y$ lines. The errors in the $x$ frame equations satisfy a homogeneous linear system in $y$ with zero initial data by Gauss and Codazzi. Orthogonality in the adapted orthonormal frame is preserved by skew coefficients. The position differential is closed by symmetry of the connection and of the second form. The resulting immersion equals the prepared cylinder on the entire flat disk by uniqueness there. It is $C^2$ close to the prepared cylinder throughout the fixed square, uniformly in $t$, by the estimates and ordinary differential dependence as $\epsilon\to0$. Its curvature on the surrounding open annulus is
$$
                    K=-\epsilon^2 e^{-2\lambda}F^2<0 .
$$
This argument neither omits the two characteristic tangencies on the circle nor needs any division by an angular second form.

Use the material rotation of the deep bend proof in these solutions. Since (1) is radial the rotated metric is independent of the physical time. On the closed carrier use the full new immersion through radius $3.65$ and interpolate its change from the old cylinder by a smooth radial cutoff vanishing by radius $3.66$. Keep the rotation on that larger chart before extending the registration and setting the exterior marks as in the earlier proof. The physical perturbation of the original closed images is uniformly small in $C^2$, first by choosing the curvature preparation small, then by reducing $\epsilon$ for that fixed preparation. The original carrier has full normal layers through $1.002$ and strict diameter slack, so openness on a smaller closed layer of radius still above one gives the claimed global geometry. The exterior marks and their displacement test are unchanged. The cylindrical core remains, supplying the positive image change on the terminal interval. For an unknown isometric return the continued-geodesic test in the first section applies unchanged.

Only the exact common metric up to radius $3.65$ has been obtained here. A smooth cutoff supplies the closed geometric carrier but does not solve the exterior isometry equations.
