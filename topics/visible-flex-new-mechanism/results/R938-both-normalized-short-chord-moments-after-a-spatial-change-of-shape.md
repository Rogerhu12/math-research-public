# Both normalized short-chord moments under a spatial change of shape

Consider one physical time and a material segment $s\mapsto X(s)$, $0\le s\le h$, in one regular chart of the surface. Use the same curve on both sides of a chart seam by transforming its endpoint labels and tangent directions. The parameter need not be physical arclength. Write $p=X(0)$, $q=X(h)$ and
\[
 U=\frac{q-p}{h},\qquad F=\int_0^1(1-v)X''(hv)\,dv,\qquad B=\int_0^1vX''(hv)\,dv.
\]
Hence $U=X'(0)+hF=X'(h)-hB$. If the two endpoints have unit normals $n_0,n_1$, the two absolute normal-ball ratios at radius $\tau$ are $2\tau|n_0\cdot F|/|U|^2$ and $2\tau|n_1\cdot B|/|U|^2$. These are the normalized integrals already used on the actual helical and translating spheres. The following formulas pass the two quantities through a physical spatial change without differentiating a small difference of positions.

## 1. Transfer along the spatial chord

Let $\Phi$ be $C^2$ on a neighborhood of the closed chord $[p,q]$. Use subscripts $\Phi$ for moments of exactly the same material path after changing its position to $\Phi\circ X$. For $j=0,1$ set
\[
 K_0=\int_0^1(1-v)D^2\Phi(p+vhU)[U,U]\,dv,\qquad
 K_1=\int_0^1vD^2\Phi(p+vhU)[U,U]\,dv .
\]
Then
\[
 \begin{split}
 U_\Phi&=D\Phi(p)U+hK_0=D\Phi(q)U-hK_1,\\
 F_\Phi&=D\Phi(p)F+K_0,\qquad B_\Phi=D\Phi(q)B+K_1 .
 \end{split}
\]
Taylor's integral formula on the straight **spatial** chord proves the first two expressions for $U_\Phi$. At the first endpoint subtract $D\Phi(p)X'(0)$ from $U_\Phi$ and divide the identity by $h$. At the second subtract $U_\Phi$ from $D\Phi(q)X'(h)$. This yields the stated positive signs in both weighted curvature terms. On a regular transformed surface, its new normal at either endpoint is the normalized cross product of its two transformed material tangents. The formulas recover both ordered balls even at a negative signed normal projection. A true pair with $U_\Phi=0$ and distinct material labels remains a coincidence.

For a quadratic map
\[
 \Phi(x)=b+Ax+\tfrac12 H[x,x],
\]
where $H$ is a constant symmetric vector-valued bilinear form, both $K_i$ equal $H[U,U]/2$. All three transformed moments use only $(p,q,U,F,B)$ and the coefficients of the map. Each component is affine in these coefficients. At a material two-jet the position, tangents and second derivatives are
\[
 \Phi(X),\qquad D\Phi(X)X_i,\qquad D\Phi(X)X_{ij}+H[X_i,X_j].
\]
The quadratic columns in the whole surface observer and the columns in the short-pair observer therefore vary the same position. The formulas also apply to finite compositions by updating the endpoints, tangents and all three moments after each stage. Coefficients can depend $C^2$ on physical time. Choosing their deviations from the identity to vanish near both endpoints preserves the entire initial and terminal positions, their fixed-label amplitude and their independent image separation.

## 2. Error carried by a measured parent

Let $\hat p,\hat q,\hat U,\hat F,\hat B$ be parent values with respective absolute errors $e_p,e_q,e_U,e_F,e_B$. Fix $M\ge\max(\|D\Phi(p)\|,\|D\Phi(q)\|)$ and $K\ge\|H\|$ on unit pairs. For a quadratic map, compute hatted child values by the formulas of §1 and put $E=\tfrac12K(2|\hat U|+e_U)e_U$. Direct subtraction gives
\[
\begin{split}
 |F_\Phi-\hat F_\Phi|&\le Me_F+K e_p|\hat F|+E,\\
 |B_\Phi-\hat B_\Phi|&\le Me_B+K e_q|\hat B|+E,\\
 |U_\Phi-\hat U_\Phi|&\le Me_U+K e_p|\hat U|+hE .
\end{split}
\]
The last line uses the first-end formula. The second-end formula gives the corresponding bound with $e_q$. This computation assumes a common exact material length $h$ and exact arithmetic on the hatted inputs. An interval representation of $h$, of the spatial coefficients and of the arithmetic can be inserted directly in the formulas. In particular, no bound grows like $e_p/h^2$. The quadratic update itself is exact on true inputs. Applying it to the fourth- and eighth-order parent quadratures carries both numerical readings forward independently. A difference of quadratures supplies a diagnostic. A rigorous ratio requires certified input errors, a positive lower bound on $|U_\Phi|$ and an enclosure of the new normal.

## 3. Global geometry of a quadratic step

Let a convex set $C$ contain the original closed surface. On $C$ suppose $\sigma_{\min}(D\Phi)\ge s>0$ and $\|D\Phi\|\le M$. For **every** $x,y\in C$,
\[
 \Phi(y)-\Phi(x)=D\Phi\big((x+y)/2\big)(y-x).
\]
Thus all Euclidean chords have distortion between $s$ and $M$. This proves global injectivity on $C$ and preservation of immersion there. To obtain a sufficient lower singular bound on a box, one may require $\operatorname{sym}(Q^T D\Phi)\succeq s I$ at all its vertices for a fixed orthogonal $Q$. Affinity of $D\Phi$ proves the same bound everywhere on the box. The vertex bounds $\|D\Phi\|\le M$ similarly extend by convexity of the operator norm.

For completeness, if the original embedded surface has reach at least $r>0$, the same spatial step gives
\[
 \operatorname{reach}(\Phi(\Sigma))\ \ge\ \frac{s^2 r}{M+Kr}.
\]
Indeed the two-sided tangent-ball condition bounds the distance of $d=y-x$ to the source tangent plane by $|d|^2/(2r)$. Its tangential component maps into the new tangent plane under $D\Phi(x)$. Taylor's quadratic remainder has norm at most $K|d|^2/2$. The new chord has length at least $s|d|$. Substitution in the two-sided tangent-ball condition at both ordered points proves the bound, including the limit of short chords. General reach and tangent-ball criteria are used in [the closed-shell reach test](R937-short-double-normal-chords-and-a-complete-closed-shell-reach-test.md). A failed reach test on a parent cannot be repaired by invoking this inheritance estimate. The actual updated material two-jets and both ordered moments of §1 instead give the new shape quantities for a repair.

In the translating-sphere application a single global quadratic vector polynomial supplies independent horizontal and vertical corrections over the moving body. Three linear and six quadratic scalar columns each have three independent output components. Central material supports and the previous translating coordinate fields may remain in the parent. The two orders retain the original material segment and sign conventions. The preceding global reach estimate applies only where its uniform hypotheses hold.

## 4. A movable terminal surface with a uniform amplitude reserve

The run [46620728133](https://github.com/Rogerhu12/math-research-public/actions/runs/46620728133) attained its largest ordered-ball ratio at physical time one. At this endpoint the two previously proved absolute amplitude lower bounds are $a=.21538749$ and $b=.08430253$, while the same unchanged initial surface has diameter $D_0<.600$. An interior time support cannot alter this terminal observation. We give an explicit spatial family that can change it while retaining strict margins on both amplitudes.

For $s\ge0$ define $c(s)=s$ for $s\le1$, $c(1+z)=1+z-\tfrac52z^4+3z^5-z^6$ on $0\le z\le1$, and $c(s)=3/2$ for $s\ge2$. Extend by oddness. Its derivative on the transition is $1-(10z^3-15z^4+6z^5)$, so $c$ is monotone, $C^2$ and bounded in absolute value by $3/2$. In any fixed frame and at any positive scale, let $v_i$ be $c$ applied to the three normalized coordinates. Use the nine scalar fields $v_i$, $\tfrac12 v_i^2$ and $v_iv_j$ for $i<j$. They have whole-space absolute bounds $3/2$, $9/8$, $9/4$, respectively. Multiple frames at the actual contact or transverse strip sites can be combined. Let their vector coefficients at time one be $b_j$. If
\[
 E=\sum_j C_j\|b_j\|_1\le .027
\]
with the appropriate bounds $C_j$, the terminal correction has norm at most $E$ over the entire continuous material surface, independently of where that surface lies. Use zero coefficients at time zero. For any rigid pose, the labelwise comparison distance loses at most $E$ by the triangle inequality. The same inequality for Hausdorff distance gives a loss of at most $E$ after minimization over rigid poses. The new endpoints therefore satisfy
\[
 \delta_{\rm mat}\ge .18838749>.3D_0,\qquad
 \delta_{\rm E}\ge .05730253>0 .
\]
The choice of spatial centers, scales and intermediate-time coefficients is free. Spatial two-jets, injectivity and the required reach of a repaired shell still depend on those choices and must be established for the new spatial field.

The nine fields are quadratic wherever all three clipped coordinates are affine. On other subsegments the general §1 identities apply. Each coordinate along the straight spatial chord is piecewise polynomial of degree at most six, splitting only where a normalized coordinate crosses $\pm1,\pm2$. For the quadratic products, the directional Hessian along each subsegment has degree at most ten in the chord fraction. Both weights in §1 raise the degree by at most one. Six-node Gauss integration on each such subsegment therefore integrates the mathematical polynomial exactly. No division by $h$ or $h^2$ is needed to form either transformed moment. Root finding in a nonconstant affine coordinate only locates its crossings. Finite binary input and rounded Gauss data require their own error enclosures if used to certify normal-ball inequalities. The uniform amplitude reserve itself uses the whole-space scalar bounds and the binary coefficients as exact rationals.
