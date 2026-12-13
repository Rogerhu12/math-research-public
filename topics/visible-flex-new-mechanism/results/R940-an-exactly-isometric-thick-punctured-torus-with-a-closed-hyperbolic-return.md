# An exactly isometric thick punctured torus with a closed hyperbolic return

**Proved.** There is one compact once-punctured torus with a continuous motion of $C^2$ embeddings and a **single exactly induced metric**, such that

* every ordered pair of feet satisfies both opposite center inequalities at $R=.87$, hence both ordinary surface-normal ball inequalities,
* the initial diameter is below $8.655$ and the two endpoint marked bounds are strictly above $.30D_0$,
* a material closed geodesic of length $2\pi$ has strictly negative Gauss curvature on an entire open annular neighborhood and crosses the material screw meridian orthogonally once,
* that geodesic bounds an embedded disk on the inward side, disjoint in its interior from the material surface.

Both strips have positive width fixed for the film. An open part of the old screw persists, so the [pitch argument](./R940-an-area-packing-rule-for-unmarked-motion-with-arbitrarily-thin-screw-data.md) gives simultaneous positive unmarked change near the end. No bound against the conormal cone of the free edge is asserted. There is still a disk to fill. The internal disk of this result compresses the handle and does not fill that edge.

The [unflattened crossing](./R940-an-unflattened-material-crossing-with-a-fixed-six-unit-compressing-loop.md) used a physical tube and a small common-metric tolerance. Here we change the screw itself and solve the Gauss and Codazzi equations on a complete new return strip. The isometry holds before taking any limit of widths or frequencies.

## The limiting right-angle frame

Use the [revised screw](./R940-a-new-initial-screw-phase-and-meridian-fit-the-inward-hull-and-marked-displacement-after-the-four-ball-obstruction.md) and the [all-pitch old tests](./R940-a-positive-width-material-arm-with-six-terminal-rigid-motion-controls-attaches-to-the-revised-screw.md#the-complete-original-rolling-test-has-returned). Write $X(w),N(w)$ for the zero-coordinate meridian and outward normal, $-.245\le h\le1.557$, $w_*=121\pi/48$, $P=X(w_*)$, $e=X'(w_*)/|X'(w_*)|$, $N_*=N(w_*)$, $J=e\times N_*$. For the limiting return use
$$
   L_0(x)=O+N_*\cos x+J\sin x,\qquad O=P-N_*,\qquad N_0(x)=L_0(x)-O .
$$
The circle plane is perpendicular to the old tangent at every pitch. We first prove strict opposite center inequalities for all its feet against all old feet except the common foot. For the circle alone this follows from the two radii $1\pm R$.

Run [the directed calculation](../scripts/r940_orthogonal_unit_return_and_an_exact_hyperbolic_crossing_with_revised_screw_jets.js) in Node. The remote part uses the [offset return integration](./R940-a-variable-axis-return-through-an-entire-old-arc-with-all-mixed-rolling-tests.md) with $e$ in place of the offset tangent, $\lVert P-O\rVert=1$, radii $1.87,.13$ and threshold $1.741^2$. All other grid and subdivision choices are as there. The lower bounds on squared distances use the exact angular minimum. There are 86 integrations and 82 positive final pitch intervals.

|Pitch times 1000|Visits|Final intervals|Old minus, new plus|Old plus, new minus|
|---|---:|---:|---:|---:|
|-245 to 0|8|8|3.2389|3.4575|
|0 to 300|8|8|3.249|3.4511|
|300 to 600|8|8|3.217|3.4049|
|600 to 900|8|8|3.1834|3.3574|
|900 to 1100|8|8|3.2274|3.3868|
|1100 to 1250|8|8|3.2564|3.406|
|1250 to 1350|8|8|3.2859|3.4378|
|1350 to 1420|6|5|3.0715|3.3987|
|1420 to 1470|8|8|3.2535|3.4768|
|1470 to 1510|4|4|3.0639|3.4445|
|1510 to 1540|4|4|3.0994|3.4629|
|1540 to 1557|8|5|3.1056|3.4903|

For either old center $C=X\pm RN$ put $b=1\mp R$, $c=1\pm R$ and $u=w-w_*$. Write
$$
   C(w)-C(w_*)=u A e+u B J+u^2 D N_*,\qquad
   z=c+u^2 D,\qquad p=\sqrt{z^2+u^2 B^2}.
$$
The squared minimum minus $4R^2$, divided by $u^2$, is
$$
              A^2+(p+c-2b)\left(D+\frac{B^2}{p+z}\right).
$$
On each side of the anchor use 64 equal intervals up to $|u|=.20$, with 12 negative and 72 positive pitch bins. The frame is rotated using relative angular integration as in the remote part. Enclose $A,B$ by averages of $C'$ along the segment. For $D$ use $N\cdot C'=0$, hence
$$
    u^2 D=-\int_0^u\int_0^v N'(w_*+l)\cdot C'(w_*+v)\,dl\,dv .
$$
In units of the cell width squared the integral through $i$ whole cells and a fraction $t$ of the next has enclosure $Z+tB_1+t^2 D_1$, with $Z$ the previous sum, $B_1$ the negative product of the accumulated normal increments in cell units with the current $C'$, and $D_1$ the negative half product of the two current derivatives. Divide by $(i+t)^2$. For $i>0$ take the hull of the three ratios of corresponding degree-two Bernstein coefficients, whose denominators are $i^2,i(i+1),(i+1)^2$. For $i=0$ use $D_1$ directly. The code checks $p+z>0$. The normalized minima exceed $9.47$ and $15.83$ in the table order. The near and remote tests cover all old latitudes.

At the initial pitch the [old anchor calculation](./R940-a-complete-rolling-meridian-on-the-moving-screw-forms-a-punctured-torus-with-an-embedded-compressing-disk.md) gave $|X-RN-(P-.90N_*)|+.03<6.571$ for every old foot. Increasing the radius to 1 adds at most $.20$ here independently of the plane. The old initial inward diameter bound $6.914943$ still controls the union, giving surface diameter at most $8.654943$ in the limit.

## Change the common screw metric

Use $S=dN$ in physical tangent vectors throughout. In the old notation the first form in screw coordinate $\sigma$ and latitude $w$ is
$$
          j(w)^2(d\sigma+dL)^2+K_0(w)\,dw^2,\qquad
          K_0=(j')^2+(Z'_0)^2 .
$$
In this formula $K_0$ is now retained as an independent fixed coefficient. Write $\mathcal K$ for Gauss curvature. Set
$$
 \mathcal K=-\frac{j''-j'K_0'/(2K_0)}{jK_0},\quad
 D_0^*=(\mathcal K(w_*)+.10)j(w_*)K_0(w_*).
$$
In a shrinking window around $w_*$ and its translates by $2\pi$ change only $j$ to
$$
                 j_\delta=j+\tfrac12D_0^* u^2\chi_\delta(u)
$$
where $u$ is distance with sign to that translate. Here $0<\delta<1$, and $\chi_\delta$ is one through $|u|=\delta^2$ and zero from $\delta$ on, a fixed smooth cutoff of $\log(|u|/\delta^2)/\log(1/\delta)$ between. Thus $j_\delta\to j$ in $C^1$ and
$$
          j_\delta''=j''+D_0^*\chi_\delta+o(1)
$$
uniformly. At each center the new Gauss curvature is exactly $-.10$. The first jets and the meridian tangent and normal there are preserved in the local cylindrical frame.

Keep the certified screw frequency $\omega(h)$ unchanged. Indeed with $g^2=j_\delta^2-h^2$, $r=g/\omega$, use the old signed branch in
$$
 Z'^2=(j_\delta^2/g^2)(K_0-r'^2),\qquad U'=-h Z'/j_\delta^2.
$$
The phase and height are $\omega(\sigma+L+U)$ and $Z+h(\sigma+L+U)$. The radicand has strict positive margin at the two centers as seen also from the nonzero $q$ below. Compactness and the first-jet bound preserve this in the windows, and off them the old signed formulas are unchanged. The $2\pi$ period of the coefficients and the sign change of $Z'$ give antiperiodicity of both derivatives and exact $4\pi$ closure. Direct differentiation gives exactly the indicated first form with $j_\delta$ at every pitch. The physical positions converge in $C^1$ and the normals uniformly. Additive constants in the primitives do not affect these statements when fixed at a common old base point. Outside the windows the local geometry is unchanged up to rigid motion.

Here are the signed shape computations. Take the oriented orthonormal directions $T_0,T_1$ of the screw and the meridian with $d\sigma+dL=0$, in that order. In this frame $S$ has entries $-q,-m,-l$, where
$$
 q=-\omega g N_r/j_\delta^2,\qquad m=\omega h/j_\delta^2,
 \qquad l=(\mathcal K_\delta+m^2)/q .
$$
These follow by differentiating the unit normal and using Gauss. In the following bounds all entries without a tilde are old values at the anchor. In the frame $(e,J)$ write the entries of $S$ as $A,B,C$. Put $p=\sqrt{K_0}/|X'|$, $r_1=\sqrt{1-p^2}$. The script checks $e\cdot T_0<0$ so that $T_1=p e+r_1J$. The new entries at the center are
$$
        (\widetilde A,\widetilde B,\widetilde C)
          =(A,B,C)+\frac{\mathcal K+.10}{q}(p^2,p r_1,r_1^2).
$$
The directed jet calculation in 384 equal pitch bins gives
$$
 \begin{gathered}
 .25256<\mathcal K<.25258,\qquad .2719<q<.3112,\qquad
 -.248<\widetilde A<-.209,\\
 .126<\widetilde B<.261,\qquad .1508<\widetilde C<.341 .
 \end{gathered}
$$
On the translated window $q,l$ reverse sign and $m$ is unchanged in the screw frame, so the absolute eigenvalue bounds are the same. In either window the actual second form is within $o(1)$ of the segment between the original and changed matrices in the corresponding frames. This follows directly from the formula for $j_\delta''$. Both ends have strict norm margin under $1/R$, the old by the original calculation and the changed by the displayed entries. Hence the screw retains strict uniform focal margin. All regularity statements refer to each fixed smooth cutoff and the full compact pitch range.

## Close an actual geodesic with its frame

Use the changed screw. From the new anchor start its intrinsic unit geodesic in direction $J$, with transverse unit direction $e$. All these initial choices correspond under the common metric. Use signed geodesic length $x$ and signed transverse Fermi distance $y$. Write $V,W$ for the geodesic tangent and transverse vector on $y=0$. The frame is oriented by $V\times W=N$. Its Darboux equations are
$$
  L'=V,\quad V'=-cN,\quad W'=-bN,\quad N'=cV+bW .
$$
Initially $c=\widetilde C$, $b=\widetilde B$. For fixed $\delta$ take a common tiny window $|x|<\eta$ of this actual screw geodesic, with $\eta\to0$ sufficiently fast that throughout it $c,b$ differ uniformly from the anchor values by $o(1)$ and the old-strip Gauss curvature there differs from $-.10$ by $o(1)$. This is possible by compactness of the pitch interval. We use only that local geodesic, not a presumption that its continuation in the screw closes.

Take $x$ modulo $2\pi$. On $|x|<\eta$ interpolate $(c,b)$ from the screw data to $(1,0)$ by the same logarithmic cutoff rule with outer radius $\eta$ and inner radius $\eta^2$. Use $(1,0)$ elsewhere for now. On $|x|<\eta^2$ the resulting frame and position issuing from the anchor still solve the original equations there. For matching on both sides of zero we must also close the frame.

There are six fixed smooth scalar controls supported off a neighborhood of zero making this possible. At the constant data $(1,0)$, perturbing $c$ at a point of the unit circle rotates the subsequent arc around the line through that point parallel to $W$. Perturbing $b$ rotates it around the line tangent there. This follows by inserting the infinitesimal skew generator of the frame ODE at that point and propagating the remaining solution by its ambient rigid motion. With origin at the center of the circle, the infinitesimal rotation about the line of unit direction $d$ through $p$ has rotation and translation components $(d,p\times d)$ up to sign. Choose three distinct circle points away from zero. The three normal-axis rotations span the rotation about $W$ and both translations in the circle plane, since the points are noncollinear. The three tangent rotations span both in-plane rotations and translation along $W$, since the moments $p\times V$ are constant and the three unit tangents are affinely independent. Sufficiently narrow fixed smooth unit-integral bumps around the three points in each of the two controls therefore give an invertible endpoint differential.

In the initial frame, the position and frame residuals in a rigid-motion chart are smooth functions of these six amplitudes. The uncorrected data converge in $L^1$ uniformly to $(1,0)$, so the maps and their first two amplitude derivatives converge uniformly on a fixed small ball, by the linear ODE and its differentiated equations. The inverse function theorem, or contraction with the inverse limiting derivative, gives six amplitudes tending to zero uniformly and varying continuously with pitch. The exact length is still $2\pi$. The frame is now closed, so backward integration at zero also gives the true screw data on the negative side. We obtain a closed curve with periodic normal, $C^1$ close in position and uniformly close in frame to the limiting circle. Its two control functions retain the indicated bounds up to $o(1)$.

## One periodic metric and a whole annulus

Prescribe a smooth negative curvature function $K(x,y)$, equal on a neighborhood of the crossing to the curvature in the changed screw Fermi chart and equal to $-.10$ away from that chart. Use a smooth cutoff supported on $|x|<\eta^2$ in a sufficiently small transverse neighborhood, identically one on a smaller rectangle around zero. It is the **same** function for all pitches. We can take $|K+.10|=o(1)$ by the choices just made and further transverse restriction. Define
$$
    g=dy^2+H(x,y)^2dx^2,\qquad H_{yy}=-KH,\quad H(x,0)=1,\quad H_y(x,0)=0 .
$$
This is a positive smooth periodic metric on a common small strip. By the Jacobi equation it equals the actual first form of the changed screw on the crossing rectangle.

In the moving orthonormal basis $V=H^{-1}\partial_x,W=\partial_y$ take $S$ with entries $c,b,a$. On $y=0$ use the just-closed data and $a=(K+b^2)/c$. They give strict focal margin. Indeed in the transition $c\ge .1508-o(1)$, $c\le1+o(1)$ and $|b|\le .261+o(1)$. Hence $-.664-o(1)<a<0$ for small choices. For both signs the symmetric matrix $(1/R)I\pm S$ is positive definite, by the diagonal bounds and
$$
  (1/R-1)(1/R)>.261^2,\qquad
                (1/R)(1/R-.664)>.261^2 .
$$
The same argument applies in the corrected part.

We include the local existence argument because the return is periodic and its first form must be identical on the overlap. With $\alpha=H_y/H$ the two Codazzi equations are
$$
   c_y=Vb+\alpha(a-c),\qquad b_y=Va-2\alpha b .
$$
They follow from $\nabla_V V=-\alpha W$, $\nabla_V W=\alpha V$, $\nabla_W V=0$. Put $\kappa=\sqrt{-K}$, $u=(b+\kappa)/c$, $v=(b-\kappa)/c$. The leading matrix acting on $(Vc,Vb)$ is
$$
                     \begin{pmatrix}0&1\\-uv&u+v\end{pmatrix}.
$$
Its left vectors $(-u,1),(-v,1)$ have eigenvalues $v,u$, respectively. Therefore
$$
      u_y-(v/H)u_x=f(x,y,u,v),\qquad
      v_y-(u/H)v_x=g_1(x,y,u,v)
$$
with smooth lower-order terms obtained by the chain rule, since $c=2\kappa/(u-v)$ and $b=c(u+v)/2$. The initial range is compact in $u>v$ uniformly over pitch.

For clarity, iterate by using the preceding iterate in both velocities and right sides, starting with the initial data extended constantly in $y$. Integrate the two resulting scalar transport equations along their characteristics on the circle in either time direction. On a fixed compact enlargement of the initial range and for any bound $B$ on spatial derivatives through order three of the preceding iterate, the new spatial derivatives through order three satisfy linear transport estimates. Differentiating $j$ times, the derivative of order $j$ of the new function has coefficient at most $j$ times the first velocity derivative. All other terms are products of bounded coefficients and lower derivatives of the new function. Thus their maximum including the function values is bounded by $(B_0+C_B |y|)\exp(C_B |y|)$, where $B_0$ bounds the initial data. Choose $B>2(B_0+1)$ and then a sufficiently small common width. The range condition follows also from the uniform first derivative and bounded right sides. Subtracting consecutive equations and integrating gives a sup difference bounded by $C_B |y|$ times the preceding sup difference, using that same first derivative bound. This gives uniform convergence and, by interpolation, convergence through two spatial derivatives. The equations supply the corresponding time derivatives. This proof also gives continuous dependence on the family parameter, and local uniqueness on smaller characteristic cones by the same difference estimate. All constants at this step may depend on the **fixed** choices of $\delta,\eta$ and the control bumps.

Integrate the frame and position along $y$ from the periodic initial data by $F_y=W$, $V_y=-bN$, $W_y=-aN$, $N_y=bV+aW$ in ambient coordinates. The required $x$ equations are $F_x=HV$, $V_x=-H_y W-HcN$, $W_x=H_y V-HbN$, $N_x=HcV+HbW$. Commutation follows by substitution of $ca-b^2=K$, $H_{yy}=-KH$ and Codazzi. Equivalently the errors of the $x$ equations satisfy a homogeneous linear ODE in $y$ and start at zero. This gives a genuine periodic immersion with the prescribed metric and second form. On a smaller crossing rectangle local uniqueness gives the actual screw second form because both initial data and the metric agree there and the characteristic speeds are bounded. The frame and position then agree there as well, with no transition strain. Focal margin persists after restricting the transverse width. This argument gives at least the required continuous dependence in spatial $C^2$.

## Strict two-foot inequalities before choosing the widths

It remains to show uniformity near the crossing while the two localized changes shrink. Use the position and normal on the two central curves. For two points converging to a common point, the identity for the opposite residual is
$$
 |\Delta F|^2-R^2|\Delta N|^2
             \ \pm 2R\,\Delta F\cdot(N_1+N_2).
$$
Here the two differences use the same order. Both curves have uniformly bounded normal derivatives and uniformly equicontinuous unit tangents. For the screw this follows from the bounded second derivatives in the changed profile and regular angular and vertical data there. For the return it follows from its bounded controls.

We spell out the effect of a logarithmic transition. On any sequence of intervals of length $l\to0$ the cutoff differs from some constant of $[0,1]$ by $o(1)$ in normalized $L^1$ as the outer radius goes to zero. Indeed let $r$ be the largest absolute argument on the interval. If $r>2l$ all radii differ by a factor at most two. Otherwise discard $|u|<\epsilon r$ of relative measure at most $4\epsilon$. On the remainder the oscillation is at most a constant times $|\log\epsilon|/|\log\delta|$, with $\eta$ replacing $\delta$ on the return. The proof works also in arc coordinates because the screw speed is uniformly bounded above and below. This applies to the derivatives of the normal, by the affine description of the change of second form and the interpolation of the return data. The small control corrections give a uniformly vanishing error.

For two points of one curve approaching each other, use the unit tangent $T(t)$ and $N'$ along the intervening arc. After taking a subsequence their limits in normalized $L^1$ are a fixed $T$ and a fixed vector $D$ with $|D|<1/R$ by strict margin. Since $T(t)\cdot N(t)=0$, the last product in the residual divided by $l^2$ tends to zero. In fact write it as the integral of $T(t)$ against $N(0)+N(l)-2N(t)$, replace the derivatives of $N$ by $D$, and integrate $l-2t$. The first two terms divided by $l^2$ tend to $1-R^2|D|^2>0$. This handles also the other changed screw window. Away from the diagonal the old strict tests and convergence suffice.

For one point on each curve converging to the anchor use signed arc coordinates $s,t$, with tangent displacements $U=se$ and $V=tJ$. In the common frame write the limiting directional derivatives as $D_1=X_1 e+Y_1 J$ and $D_2=X_2 e+Y_2 J$. The first lies on the segment from $(A,B)$ to $(\widetilde A,\widetilde B)$, the second on the segment from $(\widetilde B,\widetilde C)$ to $(0,1)$. These are independent segments. The same chord expansion, now integrating each leg from the anchor, gives the quadratic part
$$
       |U-V|^2-R^2|sD_1-tD_2|^2
                     \ \pm 2R st(Y_1-X_2)
$$
up to $o(s^2+t^2)$, allowing either order of signs. Indeed each leg alone has a vanishing second-order normal-sum product as above, and the two cross terms only involve the first tangent and first normal increments. The estimate covers one vanishing leg. The expression is jointly concave in the two directional derivatives for fixed $s,t$. At the four corners and for both signs the script evaluates
$$
 (1-R^2|D_1|^2)(1-R^2|D_2|^2)
       -\big(R^2 D_1\cdot D_2\pm R(Y_1-X_2)\big)^2 .
$$
The diagonal entries exceed $.903$ and $.243$ respectively and the determinant exceeds $.0425$. Thus the limiting quadratic form is uniformly positive. This is why changing the second form on the two legs at different scales is allowed.

Any sequence of failures on the central curves as the changes shrink has a subsequence with limiting pitch and feet. The only coincident old and limiting circle feet are the anchor, by the remote and near proof. All distinct limiting feet have strict separation. The preceding arguments therefore preclude all failures, including across the two matching ends of the return. Coincident positions with different labels would give an opposite distance at most $2R$, so there are no extra intersections. The diameter estimate and the two strict signed [old endpoint bounds](./R940-both-entire-endpoint-material-circles-of-the-revised-screw-band-pass-the-ordinary-and-opposite-ball-conditions.md) persist under these uniformly small position changes. Fix the changes once and for all.

## A single thick material neighborhood

Use the common material chart on the overlap, a thin strip of the changed screw and the annular solution above. The identifications of both labels and charts are independent of pitch by the common geodesic initial data. On sufficiently thin strips all pairs retain the required rolling tests. Otherwise let widths decrease and take limiting feet and pitch. Different limiting feet are covered by strict separation on the central curves. At one foot, including the crossing, both points eventually lie in a common local surface extension with strict focal margin. There the opposite residual in orthonormal tangent displacement $u$ has expansion $|u|^2-R^2|Su|^2+o(|u|^2)$, uniformly at this fixed choice of profiles by compactness and $C^2$ continuity. It is positive for distinct sufficiently close feet. The ordinary ball bounds follow by the triangle inequality. Restrict to a fixed positive-width regular neighborhood with rounded free corners. Two circles crossing transversely once with compatible orientations give one handle and one boundary component. By compactness and the strict margins the initial diameter and displacement tests still hold.

Finally the return curve and its tangent are arbitrarily close to their unit-circle data, and the normals are close to the radial normals. In the limiting disk plane use polar angle about $O$ to label the perturbed curve by projection, possible by the uniform $C^1$ bound. Add the difference of this boundary curve from the circle to the standard closed unit disk, multiplied by a smooth radial cutoff equal to one near the rim and zero near the center. This is a small $C^1$ perturbation of an embedded disk, transverse at the boundary to the material surface. Its open interior lies in the union of the return's inward balls. For the unperturbed disk the radial distance to the same-angle inward center is $|r-.13|<.87$ for $0\le r<1$, uniformly away from the rim. Near the rim the derivative of the squared distance in increasing radial coordinate is strictly positive uniformly and the boundary value is exactly $.87^2$, which persists for the perturbed data. Thus the ordinary tests exclude every material foot from the open interior. The disk depends continuously on pitch. Its boundary is essential by the single transverse intersection. This proves the compression assertion and completes the construction with boundary.
