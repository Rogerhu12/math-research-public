# One linear feasibility set for a spatial Möbius image

Let $X$ be a fixed compact $C^2$ embedded torus in Euclidean three-space with its fixed material coordinates. Fix a positive comparison metric $g$, a radius $r>0$, and $0\leq\epsilon<1$. Translate the origin to one material point of $X$. Denote the generalized eigenvalues of $X^*e$ relative to $g$ by $\lambda_-(p),\lambda_+(p)$. Write $x=X(p)$ and $n$ for a consistent unit normal. For every ordered distinct pair put
$$
k(p,q)=\frac{2\,n(p)\cdot(X(q)-X(p))}{|X(q)-X(p)|^2}.
$$
Diagonal limiting values can equivalently be included. All these raw data are independent of the sought world transformation.

For five real unknowns $a,\beta\in\mathbb R^3,c$ (scalar $a,c$), set $W(x)=a-2\beta\cdot x+c|x|^2$. Form the closed convex set $P$ of the following affine constraints:
$$
\sqrt{\lambda_+(p)/(1+\epsilon)}\ \leq\ W(x)\ \leq\
\sqrt{\lambda_-(p)/(1-\epsilon)},\qquad
-r^{-1}\leq W(x) k(p,q)+2(cx-\beta)\cdot n(p)\leq r^{-1}.
$$
Then a world Möbius transformation with free spatial similarity scale has relative induced-metric error at most $\epsilon$ and reach at least $r$ if and only if $P$ contains a point of $ac=|\beta|^2$. Both the comparison metric and the material coordinates in this assertion stay fixed.

Indeed $a=W(0)$ has a strictly positive lower bound. At the stated equality let $b=\beta/a$. Up to a world isometry the actual map is
$$
Y(x)=\frac{x-|x|^2 b}{a(1-2b\cdot x+|b|^2|x|^2)}.
$$
For any two world points away from its pole, $|Y(y)-Y(x)|^2=|y-x|^2/(W(x)W(y))$. Its tangential metric scale is $W^{-2}$ and $W$ has a positive lower bound on the whole surface. The same identities follow for any Euclidean Möbius map with a pole away from the surface, after postcomposition by a rigid motion: a finite pole $z\ne0$ gives $W=c|x-z|^2$ and a pole at infinity gives constant $W$. The chosen origin on the surface rules out a pole at zero. Transport $n$ by the orthogonal factor of the differential. Taking minus the normal derivative of the log squared chord with respect to the new first world point yields the original derivative in direction $Wn$. The transformed signed quotient is exactly $Wk+\partial_n W$. Federer's two-point formula for reach now gives the second pair of affine conditions. At each fixed $p$ only the two extremal raw signed quotients over $q$ are needed. Changing the orientation reverses both signs.

The set $P$ is compact when nonempty. Five lifted rows $(1,-2x,|x|^2)$ span the coefficient space. Otherwise the entire compact embedded torus lies in a sphere or a plane, which is impossible by local openness and compactness. The two-sided metric intervals at five independent points bound the five coefficients. Consequently the concave continuous function
$$
f(a,\beta,c)=c-|\beta|^2/a
$$
has a minimum and a maximum on $P$. The required transformation exists exactly when $\min_P f\le0\le\max_P f$. The upper test is a convex optimization, equivalently a rotated second-order cone feasibility condition. With finitely many affine rows bounding $P$, its lower test occurs at a vertex. Two feasible points with opposite values of $f$ yield a physical transform by finding the root on their segment, a quadratic in its segment parameter. Linear feasibility alone answers a relaxation. Outward enclosures and the appropriate directions of both inequalities are needed for a certified rejection on a sampled subset. For a positive continuous result all point and chord inequalities need continuous coverage.

The material map, target and required radius may encode an already accepted torus family. Applying this per-slice result still requires one continuous parameter selection, and a fresh diameter and motion test if either physical endpoint changes. A convex interpolation of two lifted vectors need not remain on $ac=|\beta|^2$. The true area is $\int W^{-2}\,dA_X$. Enforcing a selected area $A_*$ after fitting rescales $W$ by $\sqrt{\int W^{-2}\,dA_X/A_*}$, so every scale-dependent inequality must subsequently be repriced. All members keep the true marked harmonic matrix of the original slice by conformal invariance in dimension two. A physical modification of that raw conformal class remains necessary on the certified joint half step.
