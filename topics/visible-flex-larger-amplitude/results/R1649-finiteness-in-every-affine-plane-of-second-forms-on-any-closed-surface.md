# R1649. Finiteness in every affine plane of second forms on a closed surface

**Theorem.** On a compact connected oriented smooth Riemannian surface without boundary, an arbitrary affine plane of smooth symmetric two-tensors contains only finitely many signed second fundamental forms realized by isometric immersions into Euclidean three-space. On a sphere there are **at most four**. A nonrigid smooth-in-space bending therefore requires at least three linearly independent material differences of second form. There are no restrictions on genus, curvature signs, flat patches or self-intersections. No time derivatives are needed.

There is also a statement at spatial $C^2$ regularity. For any common metric of such closed immersions, if $R_j=\|b_j\|_{\infty,g}\to\infty$ for realized second forms then **no subsequence** of $b_j/R_j$ converges uniformly. In particular the realized forms in any fixed finite dimensional linear space of continuous tensors are bounded. We do not infer plane finiteness at this regularity.

[R1576](R1576-compactness-of-finite-dimensional-second-form-searches.md) gives an earlier compactness and conic argument for differentiable limits including an analytic sphere result. [R1605](R1605-the-temporal-span-and-real-poles-of-a-closed-bending.md) works with continuous coefficients on smoother metrics under additional sign and trace conditions for compactness. [R1510](R1510-single-temporal-harmonic-second-form-rigidity.md) excludes circles with a positive-support member. We treat a bounded ellipse even if its varying part is separated from every elliptic point by planar sets.

## Geodesic flow and continuous tensors

The common metric in the low regularity assertion need be only $C^1$ in the given coordinates. Smooth approximants of a reference immersion converging in $C^2$ give metrics converging in $C^1$ with uniformly bounded intrinsic curvatures by the Gauss equation. By distributional convergence of differentiated Christoffel symbols the intrinsic curvature is continuous and $\det_g b=K$ for every realization. Codazzi likewise holds weakly. On bounded time and speed sets the smooth geodesic flows and their inverses have uniformly bounded first derivatives by the Jacobi equation in parallel frames and bounded connection. Apply the smooth backward flow of time $-t$ to a solution at time $t$ of the limiting equation. The derivative of the result is bounded by the inverse-flow derivative bound times the uniform difference of the sprays. This proves uniqueness and convergence, and the limiting flows are locally Lipschitz.

In small coordinates write geodesics traveling in increasing $x$ as graphs with bounded initial slope $p$. The ordinate at abscissa $x_0+t$ from $(x_0,y)$ is uniformly Lipschitz in $y$. For small fixed $t>0$ it increases in $p$ with lower slope $ct$ and at $-t$ decreases with the same lower bound in magnitude. Indeed for the smooth approximants a slope variation with initial velocity $(1,p)$ has Jacobi data $0,(0,1)$. At affine time $s$ it gives $s(0,1)+O(s^2)$ uniformly by the Jacobi equation and bounded connection. Passing to fixed abscissa subtracts the abscissa variation times the slope. Since $s=t+O(t^2)$ the difference estimates follow and pass to the limit.

Let $T$ be a continuous divergence-free symmetric contravariant tensor of rank at most one. Locally in its nonzero set change sign as necessary to write $T=\lambda v\otimes v$ with $\lambda>0$ and $v$ a continuous unit vector field. Its direction integrates to a geodesic foliation and each leaf continues **for all arclength without hitting the zero set**.

For the local foliation use Section 1 of R1605 through the characteristic equations only. With $v^x>0$, $p=v^y/v^x$, $\rho=\sqrt{\det g}\lambda(v^x)^2$ use a flux coordinate $z_y=\rho$. Along the flow in $(x,z)$ the initial-label Jacobian solves $J'=fJ$ with $f=-\Gamma^x((1,p),(1,p))$. The second divergence equation yields $(Jp)'=-J\Gamma^y((1,p),(1,p))$ along every trajectory by continuity. These steps need only continuous connection. The trajectories are geodesics and preserve transverse order both ways. Hence the direction is locally Lipschitz. For $y_1<y_2$ on a vertical transversal, order at $x_0+t$ and $x_0-t$ bounds both signs of $p_1-p_2$ by $C|y_2-y_1|/(ct)$ by the preceding estimates. The constants are uniform on a smaller rectangle. The slope derivative along each geodesic is bounded as well.

Now $\operatorname{div}_g(\lambda v)=0$ by testing against a scalar times $v^\flat$. Lipschitz tests are valid by smoothing in $W^{1,1}$ since the coefficients are continuous. The derivative of a unit field is orthogonal to it almost everywhere. In local flow coordinates $(s,u)$ of unit time and initial transverse label the map is bi-Lipschitz and change of variables gives $\partial_s(\lambda\,\mathrm{Jac}_g)=0$ for the area Jacobian. This conservation applies successively in overlapping boxes by continuing the orientation, including at self-returns.

Suppose a maximal forward time $S$ in the nonzero set is finite. Choose a small smooth initial transversal. Its flow box has area Jacobian essentially bounded below by a positive number for small times and $\lambda$ is bounded below there. To propagate to any $s<S$ one may shrink the initial segment as necessary. The propagated Jacobian is bounded **above independently of $s$** since initial directions are Lipschitz on the original segment, the geodesic flow up to $S$ is uniformly Lipschitz and longitudinal speed is one. Thus conservation gives a fixed positive lower bound for $\lambda$ almost everywhere on each strip, hence on its central trajectory by continuity. At $S$ the tensor is still nonzero, a contradiction. The same applies backwards.

## A straight line limit

Suppose $b_j/R_j\to b$ uniformly. The limit has norm one, is weakly Codazzi and has zero determinant by Gauss. Its cofactor
$$
           T=(\operatorname{tr}_g b)g^{-1}-b^{\sharp\sharp}
$$
is divergence free, rank one at nonzero points and its image there is the kernel of $b$. Follow a kernel geodesic for length $l>\operatorname{diam}_g M$. On a neighborhood of the compact segment the nonzero eigenvalue stays away from zero. The large eigenvalue of $b_j$ thus has magnitude at least $cR_j$ and the small one at most $\|K\|_\infty/(cR_j)$. The small unit eigendirections converge locally uniformly to the kernel directions.

Take integral curves of the small unit directions from the initial point, continuing the sign along the geodesic. Only continuity is needed for existence. Local Lipschitz regularity of the limit direction and uniform convergence give $C^1$ convergence to the entire prescribed segment by the integral inequality, using finitely many successive charts. Intrinsically parallel transport the initial tangent along each approximating curve. This field differs by $o(1)$ uniformly from the current tangent by convergence to a geodesic. Its ambient derivative is purely normal of magnitude at most $\|K\|_\infty/(cR_j)$ because the **velocity slot** of the second form is the small eigenvector. No error is multiplied by the large eigenvalue. The ambient tangents therefore vary by $o(1)$, giving chords tending to $l$ whereas all chords are bounded by the fixed intrinsic diameter. This proves the low regularity assertion.

## Continuation includes periods

On $TM\oplus\mathbb R$ use
$$
 D^t_X(Y,f)=(\nabla_XY-f b_t^\sharp X,\ Xf+b_t(X,Y)).
$$
For a real analytic path of second forms in a finite dimensional space, orthogonal transport around each fixed piecewise smooth based loop and the displacement obtained by integrating $(\dot\gamma,0)$ in the transported frame are real analytic in the parameter by the linear ODE series. If realizations occur on a set accumulating within the interval, both period identities hold throughout it. This works for each loop individually. The resulting path-independent frame is $C^1$ by its coordinate ODEs and the position has this frame as differential on the tangent summand. It is a $C^2$ isometric immersion with the given second form. This excludes unbounded continuations even with nontrivial fundamental group.

## From an affine plane to a bounded ellipse

All data below are smooth. There is no nontrivial affine line of constant determinant through an actual form $b$ with Codazzi direction $D$. The quadratic and linear terms would give $\det_g D=0$ and $\operatorname{cof}_g D:b=0$. On a complete kernel geodesic in the nonzero set of $D$ the normal curvature for $b$ is then zero. Its image is an entire straight line in a compact set.

Suppose infinitely many realized forms occur in a plane. Their span cannot be an affine line by the preceding argument, so its directions are Codazzi. Each pointwise Gauss equation has degree at most two in the plane parameters. They cannot all be identities. A nonzero polynomial among them either has a line containing infinitely many solutions, already excluded, or its zero set is an irreducible real conic. Every other equation vanishes along that conic by rational parametrization. The realized parameters have a finite accumulation point by the compactness statement. The period identities along every loop extend analytically on the real component with accumulation. A parabola or hyperbola would thus give unbounded realized forms, a contradiction.

Write the remaining ellipse as
$$
      b_z=A+B\cos t+C\sin t=A+zP+z^{-1}\bar P,\quad z=e^{it},\quad P=(B-iC)/2 .
$$
Every phase is realized. The determinant quadratic form has signature $(+,-,-)$. Comparing coefficients gives $\det_g B=\det_g C\le0$, orthogonality of $B,C$ in the polarization, and orthogonality of both to $A$. In particular $\det P=0$. Where the common determinant is negative the plane spanned by $B,C$ is negative and $A$ is definite or zero. Where it vanishes, $B,C$ are proportional null forms if either is nonzero.

### A nonzero complex coefficient cannot have real kernel

Suppose $P$ has a real kernel at a nonzero point. In a neighborhood write $P=p(dy-u\,dx)^2$ with $p\ne0$ and complex $p,u$. Put $v=\partial_x+u\partial_y$ and $e=\partial_y$. Codazzi gives $P(e,\nabla_v v)=0$, so the kernel line is geodesic in the complexified equations. Equating $(\nabla_vP)(e,e)$ and $(\nabla_eP)(v,e)$ as well gives
$$
 (\partial_x+u\partial_y)u=F,\qquad
 (\partial_x+u\partial_y)p=p(G-u_y),
$$
where $F=u\Gamma^x(v,v)-\Gamma^y(v,v)$ and $G=\Gamma^y(v,e)-u\Gamma^x(v,e)$ are polynomials in $u$ with real coefficients. Along the flow of slope $\operatorname{Re}u$ the imaginary part of the first equation is homogeneous linear in $\operatorname{Im}u$. Thus the kernel stays real along this geodesic.

It cannot reach a zero of $P$ at finite length. Otherwise work on a final chart with the continued geodesic transverse to $x=\mathrm{constant}$ at the limit, so $u$ stays bounded on the curve. There $h=u_y$ satisfies $h'=F_y+F_u h-h^2$ with subscripts denoting partials of the polynomial. Taking $J'=hJ$, $J(x_0)=1$ gives $J''=F_yJ+F_uJ'$. The coefficients are bounded, so $J$ stays bounded above in modulus. But $pJ$ solves $(pJ)'=G(pJ)$ and stays away from zero. This proves continuation. The common kernel on the complete real geodesic gives $A(v,v)=0$ by polarization and hence another impossible complete straight line. We have proved $U=\{P\ne0\}=\{\det_g B<0\}$.

### A Killing tensor prevents degeneration of the center

If $A\ne0$ somewhere in $U$, choose its sign positive there. Let $\Omega$ be the corresponding component of $D=\det_g A>0$. On $\Omega$ the nonzero set of $P$ is dense. In isothermal coordinates of $A$, $P_{1\bar1}=0$ by polarization. Codazzi with the connection of $g$ gives $\partial_{\bar1}P_{11}=\Gamma^1_{\bar1 1}P_{11}$ and the counterpart for the other component. Here the two null components have disjoint nonzero sets, so the scalar equations also hold by continuity across their zeros. A local smooth integrating factor reduces each to Cauchy–Riemann. A nontrivial component has isolated zeros, giving density by continuation.

The kernel of $P$ and its conjugate are the two null lines of $A$ where $P\ne0$. By the geodesic property just proved, differentiating $A(w,w)=0$ along either null field shows the homogeneous cubic $(\nabla_wA)(w,w)$ vanishes on those lines. Thus
$$
                  (\nabla_wA)(w,w)=\ell(w) A(w,w)
$$
for a real covector $\ell$. Contract the fully symmetric tensor $\nabla A$ against $A^{-1}$ on two indices to obtain $d\log D=\frac43\ell$. By density the identities hold throughout $\Omega$. Thus $D^{-3/4}A$ is a Killing tensor, constant when evaluated on velocities along any $g$-geodesic.

If $\Omega$ had boundary choose an interior geodesic ball of radius below the injectivity radius touching the complement, by taking its center near that complement. At a contact point take two independent unit directions pointing strictly into the ball. From points approaching contact along the inward radius the corresponding geodesics of small fixed length stay inside and end in a compact subset by strict inward transversality. Conservation bounds the tensor on the two directions. By positivity and uniform independence this bounds its full norm, impossible as its largest eigenvalue is at least $D^{-1/4}\to\infty$. Consequently $\Omega=M$.

## Definite center

Assume $A>0$ everywhere. Define $H=\frac12 A^{-1}$, $Lf=H^{ij}\nabla_i\nabla_j f$ and $T(S)_k=H^{ij}\nabla_iS_{jk}$. There exists a single real smooth field $W$ such that $T(P)=P(W,\cdot)$. In a local complex frame $w,\bar w$ null for $A$ with $A(w,\bar w)=1$, one of the two lines is locally the kernel wherever $P\ne0$. If $P(w,\cdot)=0$ then
$$
      T(P)=(\nabla_{\bar w}P)(w,\cdot)=-P(\nabla_{\bar w}w,\cdot)
$$
by Codazzi. Choose $W$ to be the negative $\bar w$-component of $\nabla_{\bar w}w$ plus its conjugate. The same formula works for the other kernel. It is invariant under a phase change of $w$ since differentiating that phase contributes only to the discarded component. Conjugation leaves it unchanged. The identity extends over the zero set by continuity and is automatic on its interior.

For any scalar coordinate $Y$ of an immersion and corresponding normal component $n$,
$$
 \nabla^2Y=b_z n,\qquad LY=n,\qquad dn=-b_z(\nabla_gY,\cdot).
$$
Differentiating yields $L^2Y=-T(b_z)(\nabla_gY)-[H:(b_zg^{-1}b_z)]n$. Using $b_zg^{-1}b_z=(\operatorname{tr}_g b_z)b_z-Kg$ and $T(b_z)=T(A)+(b_z-A)(W,\cdot)$ gives the same equation at every phase,
$$
 L^2Y=-T(A)(\nabla_gY)+A(W,\nabla_gY)+d(LY)(W)-\Delta_gY+K(H:g)LY .
$$
The leading operator is elliptic of order four. Its kernel on the compact surface is finite dimensional by elliptic theory.

Now take any scalar linear relation modulo constants among nonconstant scalar coordinates $Y_j$ from distinct phases $z_j$. Applying $L$ gives the same relation among $n_j$. On the dense nonzero set of $P$, contract the Hessian relation with the null pair $(w,w)$ or $(\bar w,\bar w)$ that kills $\bar P$. This gives the same relation among $z_j n_j$, hence everywhere by continuity. Thus $L$ annihilates the corresponding sum of $z_jY_j$, making it constant by the maximum principle separately for real and imaginary parts. Iterate on this weighted relation. Vandermonde inversion makes every summand constant, a contradiction. Infinitely many phases would therefore give infinitely many independent elements modulo constants in the finite kernel. This excludes a definite center.

## Arbitrary planar sets between fixed and varying regions

It remains to consider $A=0$ on $U$. There $K<0$. A closed immersion has an elliptic point by the farthest point test, so $U$ is a proper nonempty open subset. On $E=\partial U$ all phases have zero second form. Fix a reference immersion $X$ on the ellipse with Gauss map $N$.

### Each varying component covers almost every normal

On $E$, $dN=0$. The compact image $N(E)$ has zero area and its complement in the sphere is path connected. Indeed on a coordinate disk its projections onto either coordinate axis have measure zero by Sard's theorem for scalar coordinates of $N$. In a rectangle compactly contained there, two points off the closed set can first move a short distance off the set to a grid of good horizontal and vertical lines. The grid connects them. Chain rectangles with points off the set in their overlaps to obtain the assertion.

On any connected component $V$ of $U$, $N$ is a local diffeomorphism. Its image off $N(E)$ is nonempty, open and relatively closed in that connected complement since $\partial V\subset E$. Hence $\int_V|K|\,dA_g\ge4\pi$. Only finitely many such $V$ occur.

### Reducing to finitely many exceptional fixed regions

Consider the components $W$ of $M\setminus\overline U$. Only finitely many have disconnected boundary. Indeed for each such $W$ partition its boundary into two nonempty relatively clopen compact pieces. Take a smooth scalar function $f_W$ equal to zero near one and one near the other. The form equal to $df_W$ on $W$ and zero elsewhere is smooth and closed. For any finite list take linear combinations. Exactness costs at most $\dim H^1(M,\mathbb R)$ linear conditions. Normalize the primitive at a common point of $U$. Vanishing on $U$ costs at most one further condition per component of $U$ since it is constant on each. Any resulting primitive vanishes on all the boundaries in the list. On each $W$ it is a constant plus the corresponding coefficient times $f_W$, forcing that coefficient to vanish. This bounds the length of every list.

For each remaining $W$ the normal on $\partial W$ is a single vector $n_W$ by connectedness and Sard applied to its scalar components. The same theorem applied to height in that direction shows the boundary is in a fixed tangent plane $\Pi_W$. Except for finitely many further $W$, $N\cdot n_W>1/2$ throughout $W$. A violation gives a ball of uniformly positive radius inside $W$ by uniform continuity of $N$ and the distance to its boundary. Such balls are disjoint. Designate also as exceptional the component containing a chosen elliptic point. We now have a finite nonempty list of exceptional regions.

Normalize the realizations by one common position and frame at that elliptic point. On every $W$ they agree with $X$ up to one proper rigid motion per phase since the second forms coincide. Project the reference immersion orthogonally onto $\Pi_W$ on each nonexceptional $W$, and perform the same projection in the corresponding rigid copies. Keep all other positions. These again give immersions of one common metric by the normal bound and rigid agreement.

To check smoothness even at accumulation points, at each point of $\partial W$ the center $A$ vanishes to infinite order by approach from $U$ and $P$ vanishes to infinite order by approach from $W$. Thus the height above $\Pi_W$ vanishes there with every derivative by the Gauss and normal equations. On $W$ the correction is this scalar times a fixed vector up to sign. Its derivatives in fixed charts have bounds of all orders uniform over the regions, using only the original reference immersion. At any point outside the projected open regions the piecewise corrections have zero jets of every order. Indeed a short segment to a point inside a projected region has a last entry to that region. Taylor's bound from that entry controls each derivative by any prescribed power of the segment length. This proves the gluing assertion by induction. For the new common metric the second forms still describe an ellipse. They are unchanged on $U$ and the exceptional regions and zero on the projected regions and $E$. From now on use these modified fields and metric. This auxiliary operation needs neither embeddedness nor a tube estimate.

### Finite dimension by the maximum principle

On $U$ both $B,C$ are annihilated by contraction against a common positive definite tensor, since they span a negative plane for the determinant. Locally choose it smoothly by normalizing its trace. Every scalar coordinate of every phase thus solves the same elliptic equation contracting the covariant Hessian on $U$. Elsewhere outside the exceptional open regions the entire Hessian vanishes.

Restrict the real linear span of all scalar coordinates to the exceptional regions, and add the value at one point of each component of $U$. These are finite dimensional data since each exceptional restriction is a linear combination of the reference coordinates and a constant. They determine the function. Otherwise a member $Y$ with zero data has, after changing sign if necessary, a positive maximum. No maximizing point belongs to $U$ by the local strong maximum principle and the evaluation on each component. Nor can one lie on an exceptional closure. All maximizing points are therefore planar points of the modified reference immersion. The covariant Hessian of $|X|^2$ is $2g$ there, hence positive definite in a neighborhood of the compact maximum set disjoint from the exceptional closures. For small $\delta>0$ a maximum of $Y+\delta|X|^2$ is in this neighborhood. There the Hessian of $Y$ vanishes or contracts to zero against a positive definite tensor, contradicting negative semidefiniteness at the new maximum. Thus the full coordinate span is finite dimensional.

Continue normalized frames and positions to complex $z\ne0$ by the path ODEs. All loop identities extend holomorphically. The frames are complex orthogonal for the bilinear dot product. Positions belong to the complexification of the same finite dimensional space by interpolation at finitely many unisolvent points and analytic continuation at each point.

Let $z$ tend to positive real infinity. On $U$, $\nabla^2X_z=b_zN_z$. At a fixed point there some normal component has absolute value at least $1/\sqrt3$. Along a subsequence one coordinate has unbounded second derivatives. Divide that scalar coordinate by its $C^2$ norm. Finite dimensionality gives smooth subsequential convergence to a nonzero function $Y$. Its value and differential vanish at the anchoring point. On compact subsets of $U$ the corresponding normalized normal component and first derivatives are $O(1/z)$ by dividing a Hessian entry by a coefficient of $b_z$ with nonzero leading term locally. The Hessian and Weingarten equations give
$$
                     \nabla^2Y\in\mathbb CP,\qquad P(\nabla_gY,\cdot)=0 .
$$
Before normalization the coordinate and normal component obey $g^{-1}(dY_z,dY_z)+n_z^2=1$ by complex orthogonality. Thus $g^{-1}(dY,dY)=0$ on $U$. Wherever $dY\ne0$ there the kernel of $P$ is null for $g$, forcing $\operatorname{tr}_g P=0$. Thus $Y$ is harmonic there. It is harmonic on the interior of $dY=0$ as well and hence throughout $U$ by continuity.

In fact $Y$ is harmonic off the union of the exceptional closures since elsewhere outside $U$ its Hessian vanishes. On each exceptional closure there is one complex rigid transformation matching the reference immersion and frame, by analytic continuation. If $Y=dY=0$ at just one point of the closure, the normalized row of the transformation for the chosen coordinate tends to zero. Its two tangential components tend to zero by convergence of differentials. Its normal component tends to zero by the bilinear square identity divided by the square of the diverging normalization. The normalized translation of that component tends to zero as well. Hence $Y$ vanishes on the entire closure.

Let $O$ consist of points where $Y$ vanishes locally. It contains the anchored exceptional region. At any boundary point of $O$ we have $Y=dY=0$. A neighborhood meets only exceptional closures containing this point, by finiteness. On each of those closures $Y=0$, hence also $\Delta_gY=0$ by continuity from their interiors. Thus $Y$ is harmonic throughout the neighborhood. Harmonic continuation forces the point into $O$. Consequently $O=M$, contradicting the nonzero limit. This excludes the last ellipse and proves finiteness.

## At most four on the sphere

Suppose five distinct forms lie in one affine plane. Three collinear ones would give a Gauss line by quadratic interpolation, excluded above. Five with no three collinear determine a unique projective conic. Each point can be singled out by a product of the two lines joining two pairs of the other four, proving independence of the five conditions on six coefficients. The conic cannot split into lines. All pointwise Gauss equations therefore vanish on this real conic and Codazzi holds on the plane. On the simply connected sphere the fundamental theorem of surface theory realizes every point on its real affine part. This gives infinitely many forms, a contradiction.

For positive genus the period equations are essential and this argument gives finiteness without the numerical bound. The theorem does not exclude paths with higher affine dimension or convert an affine dimension requirement to a quantitative metric residual.
