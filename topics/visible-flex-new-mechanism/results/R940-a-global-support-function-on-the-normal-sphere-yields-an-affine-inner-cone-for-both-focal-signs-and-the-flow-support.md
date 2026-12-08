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
