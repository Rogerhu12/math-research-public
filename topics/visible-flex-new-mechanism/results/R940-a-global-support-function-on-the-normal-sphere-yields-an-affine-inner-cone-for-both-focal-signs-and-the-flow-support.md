# One support function changes a closed sphere while giving an affine sufficient condition for both focal signs

Let $F\colon M\to\mathbb R^3$ be an oriented $C^2$ immersion of a closed connected sphere. Identify its tangent planes with their images in $\mathbb R^3$ and use $B=dN\,(dF)^{-1}$ as the signed self-adjoint shape operator. For $w\in C^3(S^2)$ set
$$
 C=\nabla^2_{S^2}w+wI,\qquad
 F_w=F+w(N)N+\nabla_{S^2}w(N).
$$
In particular a single world deformation can act on several different material points with the same normal. Set $w=0$ on an open neighborhood of the normal image of each protected material patch. Its world and its material coordinates there are unchanged.

At each point write $L=I+CB$. The Euclidean derivative of $w(n)n+\nabla w(n)$ in a tangent direction $v$ is $C v$. The two normal components $dw(v)n$ and $-\langle\nabla w,v\rangle n$ cancel. Therefore $dF_w=L\,dF$, valued in the original tangent plane, and $dN=B\,dF$. These identities need no invertibility of the Gauss map or of either principal curvature. Fix $r>0$. The pointwise cone
$$
                   I+BC+CB-r^2 B^2\succeq 0                                       \tag{1}
$$
is affine in the single scalar function and its spherical Hessian. It implies
$$
 L^TL-r^2B^2=I+BC+CB-r^2 B^2+BC^2B\succeq0 .
$$
Moreover $\operatorname{sym}L\succeq (I+r^2 B^2)/2$ by (1). Thus $I+tCB$ is invertible with positive determinant for every $0\le t\le1$. At the final point the oriented normal is the original $N$. In the new tangent coordinates the shape operator is $B L^{-1}$, self-adjoint by differentiating the common normal; the norm inequality $|Bv|\le |Lv|/r$ for every $v$ gives both principal curvature bounds. This conclusion remains valid at flat points, parabolic points and repeated principal curvatures. The cone can also be tested at a new world whose parent failed the required focal bound. A positive phase-I relaxation in (1) does not certify radius $r$.

For a fixed $A\succ0$ and $O\in\mathbb R^3$, the inner parallel support
$$
 N\cdot A(F_w-O-rN)=N\cdot A(F-O-rN)+N\cdot A(w(N)N+\nabla w(N))
$$
is affine in $w$ and its first derivative. The upper bound $2|F_w-O|\le D$ is convex. When (1) and strict support hold on the whole closed sphere, the [global positive-flow argument](R940-two-world-jets-and-a-single-positive-linear-flow-give-a-continuous-polynomial-test-for-the-reach-of-a-closed-sphere.md) gives an embedded sphere of reach at least $r$. No diameter constraint is needed on later phases of a family when only the initial diameter occurs in the problem.

The regularity of the material map and of its image enter differently here. With only $C^2$ initial $F$, the displayed material map $F_w$ is generally $C^1$. Once immersion is known, take local ambient tangent-plane graph coordinates. The graph slope is a quotient of components of $N$ composed with the $C^1$ local inverse. This slope is $C^1$ since $N$ is $C^1$, hence the new image is a $C^2$ surface. Strict positive-flow support furnishes the global smooth ray quotient. Expressing the new surface over that sphere gives a $C^2$ embedding. To use a designated material chart one must include its changed registration and re-evaluate the metric. If the initial world is $C^3$ on the support and the change is zero with an open collar around the complement, its displayed changed material map is already $C^2$.

In any fixed material basis $E=dF$ represented in an initial orthonormal tangent frame, the first form of the displayed $C^1$ map is $G_w=E^TL^TLE$. For a fixed comparator $H$ and fixed $\epsilon$, the upper Loewner restriction is exactly the convex pencil
$$
 \begin{pmatrix}(1+\epsilon)H&E^TL^T\\ LE&I\end{pmatrix}\succeq0 .
$$
A sufficient affine lower restriction is $E^T(I+BC+CB)E\succeq(1-\epsilon)H$. They remain convex if $H$ is a linear positive tensor field with specified collar. These inequalities constrain the chosen registration. They give no existence conclusion for a common metric until the full material, time, regularity and macroscopic conditions are proved together.

For implementation, if $w(n)=f(n\cdot a)$ with constant unit $a$, put $v=n\cdot a$ and $a_T=a-vn$. The needed jets are the explicit expressions
$$
 w n+\nabla w=f'(v)a+[f(v)-v f'(v)]n,\qquad
 C=f''(v)a_T\otimes a_T+[f(v)-v f'(v)]I.
$$
A compact spherical support disjoint from the normal image of the prescribed shoulder may therefore be varied with exact first-form and curvature formulas, using only the two original world derivatives.

In a regular positive-flow chart use a smooth reference ray section $Y(q)$, centered at $O$. Determine $p$ and $u$ by the actual intersection $F_w(p)=O+e^{uA}Y(q)$. Put $Z=e^{uA}Y$ and $d=N\cdot AZ>0$. With the actual recovered $N=N(p)$ and $B'=BL^{-1}$, the derivatives of that single position function obey
$$
 u_i=-N\cdot e^{uA}Y_i/d,\qquad X_i=e^{uA}Y_i+u_iAZ ,
$$
$$
 u_{ij}=-\big[\langle B'X_i,X_j\rangle+N\cdot
  (e^{uA}Y_{ij}+u_i A e^{uA}Y_j+u_j A e^{uA}Y_i+u_i u_j A^2 Z)\big]/d .
$$
These identities follow from $N\cdot X_i=0$ and $N\cdot X_{ij}=-\langle B'X_i,X_j\rangle$. They require no second material derivative of the old normal. Evaluating first derivatives in the old normal correspondence and asserting they belong to this new chart would give a different material tensor.


### Exact regularity of an admitted material registration

There is a useful distinction when testing an exact target. If $F_w^*e=g$ **as an identity** for a positive $C^1$ material metric $g$, the displayed $C^1$ map itself is $C^2$. Indeed write $F_w=K\circ\psi$ in a regular $C^2$ local chart $K$ of the recovered image and put $h=K^*e$. The $C^1$ local diffeomorphism $\psi$ obeys $\psi^*h=g$ for the $C^1$ metrics $g,h$. On a small coordinate disk $\psi$ is a weakly harmonic map. To see this, the pullback of the target area form has constant integral under small compactly supported variations (use a local primitive and the unchanged boundary), while their Dirichlet energies are at least that signed area in dimension two. At the isometry equality holds. The Euler equation therefore has scalar leading divergence operator $\partial_i(\sqrt{\det g}\,g^{ij}\partial_j)$ in each coordinate with $C^1$ uniformly elliptic coefficients and continuous right side $-\sqrt{\det g}\,g^{ij}\Gamma^\alpha_{\beta\gamma}(h)(\psi)\partial_i\psi^\beta\partial_j\psi^\gamma$. The usual interior difference-quotient estimate gives $\psi\in W^{2,2}_{\mathrm{loc}}$. Specifically test the difference-quotient equation with a cutoff squared times the difference quotient of $\psi$; uniform ellipticity absorbs its gradient, the differentiated leading coefficient is bounded, and the undifferentiated right side is $L^2$. This gives a bound uniform in the increment and hence the weak second derivatives.

Differentiating the isometry identity now uses products of continuous bounded first derivatives and $L^2$ weak second derivatives. Its three cyclic forms, combined using the torsion-free Christoffel formulas, give almost everywhere
$$
 \partial_{ij}\psi^\alpha
 =\Gamma^k_{ij}(g)\partial_k\psi^\alpha-
   \Gamma^\alpha_{\beta\gamma}(h)(\psi)\partial_i\psi^\beta\partial_j\psi^\gamma .
$$
The right side is continuous. Each first derivative thus has continuous weak gradient and is $C^1$, proving the assertion. This is a spatial regularity statement at an attained exact target; it gives no time regularity or attainment from approximate Gram inequalities. For a strict approximate inequality, the alternative is to smooth the $C^1$ registration on the unchanged $C^2$ image in the $C^1$ topology, relative to any compatible prescribed open subcollar, and account for the resulting metric error.


### Parallel tangent planes at different heights

The normal variable alone acts identically on all material points with the same normal. More freedom is available on the space of oriented affine planes. With $h=F\cdot N$ and $p=F-hN$, take a smooth function $w(n,h)$ and define
$$
 Y=F+wN+\nabla_n w+w_h p .
$$
The spherical derivatives in this formula hold the scalar height fixed. Along the original surface $dh=p\cdot dN$. The differential of the displayed position is tangent and is exactly
$$
 dY=[(1+w_h)I+CB]\,dF,\qquad
 C=\nabla_n^2w+(w-hw_h)I+\nabla_n w_h\otimes p+p\otimes\nabla_n w_h+w_{hh}p\otimes p .
$$
Indeed differentiating $\Phi n+\nabla_n\Phi+\Phi_h p$ with $\Phi=h+w$ cancels its normal part by $dh=p\cdot dN$. In the tangent part $dp$ contributes $dF-h\,dN$, and the remaining terms give $C$. This matrix is symmetric without any condition on the old principal curvatures. The earlier affine sufficient focal inequality becomes
$$
 I+2w_h I+BC+CB-r^2B^2\succeq0 .
$$
The omitted positive square is $(w_hI+CB)^T(w_hI+CB)$. As before this inequality implies positivity of the symmetric part of the actual tangent map. The diameter and the original-normal offset support use the actual $Y$. The resulting image has the same $C^2$ graph regularity as the ordinary normal-sphere construction. The support of $w$ in the space of planes must avoid the actual protected contact set. For the two hemispheres one may use reflected functions separately provided their changes vanish on an open product collar. This distinguishes a point of the free upper cap from a reflected lower normal even before varying the tangent-plane height.

There is a useful explicit height relative to the closed waist. Write $h_\Gamma(n_h)=\max_{\Gamma}\Gamma\cdot n_h$, take $y_*=h_0+Z/2$ on the upper shoulder, and put $\delta=h-h_\Gamma(n_h)-y_* n_y$. Use the estimates and notation of the [full ideal shoulder](R940-the-whole-ideal-negative-shoulder-over-the-actual-nineteenth-waist-has-a-directed-geometric-certificate-from-the-waist-alone.md). Since $V_y\ge1-\beta^2/2>0$ and the meridional coefficient in the signed second form is nonpositive (the meridional entry denoted $n$ in that result), the outward $\nu_y$ is bounded above by $\tau^2/2$. Its magnitude is at most $\delta_y$. The horizontal normal deviates from its initial direction by angle at most $\arcsin(\delta_N/|\nu_h|)$, with positive cosine. At initial arclength $x$, the deficit
$$
 0\le h_\Gamma(\nu_h)-\Gamma(x)\cdot\nu_h
 \le |\nu_h|\,[1-\cos(\arcsin(\delta_N/|\nu_h|))]/\kappa_{\min}
$$
follows by integrating the tangent of the convex curve in its normal-angle parameter, whose radius of curvature is at most $1/\kappa_{\min}$. Writing $b$ for this upper bound and $c=\delta_X+Z\delta_y/2$, the complete shoulder obeys $-b-c\le\delta\le c$. In particular $-.13<\delta<.06$ and $\nu_y<.000075$ for the cited $.45$ law and curvature floor. The literal cylindrical wall has $\nu_y=0$ and $\delta=0$.

For a mode $w=f(n)g(\delta)$ let $S=h_\Gamma(n_h)+y_*n_y$, $a$ be its support point at height $y_*$, and $v=F-a-\delta n$. On a cap bounded away from vertical normals write $C_S=(\kappa_\Gamma|n_h|)^{-1}T_\Gamma\otimes T_\Gamma$ and $C_f=\nabla_n^2 f+fI$. Then
$$
 Y-F=g(fn+\nabla f)+fg'v,\quad w_h=fg',\qquad
 C=g C_f-fg'(C_S+\delta I)+g'(\nabla f\otimes v+v\otimes\nabla f)+f g''v\otimes v .
$$
This follows from differentiating the support point of the horizontal strictly convex curve. A compact height bump wholly outside $[-.13,.06]$, or an upper signed normal cap supported above its proven positive bound, leaves the stated mathematical Cauchy shoulder unchanged. For any replacement by an interpolated physical shoulder, the heights and normals of that replacement must be checked separately.

### Measured effect and limit of the normal-only controls

On the stored thirty-second sphere, a nonzero signed curvature derivative $.0934378743$ agreed with independent differences to $4.21\,10^{-13}$. Of 27424 sampled focal violations on 110336 stations, the 175 ordinary normal caps covered 16642. The maximum sampled $r|\kappa|$ outside their supports was 1.08367832. Six true support-field changes lowered the maximum from 1.08461800 to 1.08428138. The final registered log Gram error is .24556634 and $2\max |Y|=9.5401919654$. The determinant of the full tangent map stayed at least .9483479 on the final mesh. The original closed sphere has thus changed; its complete reach and common metric remain open. The final Gram figures use the displayed normal correspondence. A smooth positive-ray registration would require a separate evaluation.

Native **48172101584**, job **147852454742**, 42.83 seconds, source **c046bfcc0de16b0b4c941c1662866fd8529aaf97**, blob **5fc0073a1eee47b31daf119d99eee3c392e0e632**, trigger **0e757ed1ed6c9c679ee968c8d44cd4953334231e**. Artifact **16221923579**, 6878 bytes, SHA-256 **458c710764672211490069d00eaf084ec881cd6b28213f4fe18f34c3cf6d0b7f** has the six-step endpoint and the exact centers, radii and coefficients. The oriented-plane extension takes this endpoint as its physical parent.

## Five further physical steps with the support height of the oriented plane

Run 48173890096, job 147858673152, restored the actual field from the 38th step. The signed normal and support-height fields provided 320 controls. They cover 19,887 of the 27,418 over-curved stations on the 110,336-point grid. The maximum $r|\kappa|$ among the remaining stations is already 1.08197772074249. The independently differenced physical tangent for a nonzero height-dependent control disagreed by at most $2.83\,10^{-10}$ in the tested direction. Five actual world steps reduced the two-sided peak from 1.08428137536828 to 1.08394735794854. The circular relative Gram log error increased from .24556634226949 to .29888194869866. The diameter proxy remained 9.54019196539783 and the minimum inward-offset flow support was .13697618658063. The last exchange added zero stations. The finite tube condition remains violated. The exact-regularity distinction above requires a smooth physical chart when using this new image in a $C^2$ construction.

Source blob `12be3e49ed4349d317ae9a5118c0e2e4718d691b`, trigger `d66f7bad0c5ca92abf393d0ac31fc248b90b8a47`, artifact 16222413912, 12,757 bytes, SHA256 `0cdda1270b41fb8a778aa711b9de2441ef5331f4fafd5580b74dc6fc9024cd01`. The preceding six steps used run 48172101584 and archive 16221923579.
