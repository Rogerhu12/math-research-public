# Global reach of a mixed sphere from the horizontal normal curvature of its true immersion

**可信度：已证明。** 假设必须作用于同一真实完整浸入；数值二形拟合不代替此前提。

Let $X:S^2\to\mathbb R^3$ be a $C^2$ immersion. Choose a continuous unit normal $n$ and use the shape operator $S$ with $dn=-S\,dX$, viewed on the Euclidean tangent plane. The choice will be the **inward** normal for the embedded sphere supplied by the theorem. Fix a unit vector $a$ and a radius $r>0$. Define $K=\det S$ and $v=a\times n$. Wherever $v\ne0$, $k_h=\langle Sv,v\rangle/|v|^2$ is the normal curvature in the horizontal direction perpendicular to the given axis.

Assume the following pointwise conditions on the actual immersion:
$$
 \|S\|_{\mathrm{op}}\le1/r,\qquad
 S>0\ \text{where }v=0,\qquad
 k_h>0\ \text{and }\ k_h\ge r|K|\ \text{where }v\ne0. \tag{1}
$$
Then $X$ is an embedding, its entire open normal map is injective and regular for $|d|<r$, and its image has reach at least $r$. All normal distances are measured in physical Euclidean length. A positive-definite part needs only the principal bound; there $k_h\ge\lambda_{\min}=\det S/\lambda_{\max}\ge r|K|$. A cylindrical or hyperbolic part is allowed. This is a sufficient test and uses the topology of the material sphere.

## All signed parallels have the same two critical material labels

Set $Y_d=X-dn$, so positive $d$ points outwards. The differential of this immersion is $(I+dS)dX$. For each $|d|<r$ the two eigenvalues of $I+dS$ are positive, its tangent plane and normal $n$ agree with those of $X$ at the same label, and the inward shape on that tangent plane is
$$
 S_d=S(I+dS)^{-1}
     =\frac{S+dK I}{\det(I+dS)}. \tag{2}
$$
The second equality follows in an orthonormal eigenbasis or from the two-dimensional characteristic identity. The signed surface is initially $C^1$ in the given labels when $X$ is $C^2$. It has $C^2$ local graph parameters: project to a tangent plane and invert the resulting $C^1$ local diffeomorphism. Its unit normal field in these parameters is $C^1$; the graph gradient is the negative quotient of its horizontal and vertical normal components, and hence $C^1$. All local second-form and plane-curvature assertions below use these graph coordinates. The reference height on the original $C^2$ material atlas is itself $C^2$.

For $H=a\cdot X$ the critical labels are exactly $v=0$. At such a label the Hessian on the tangent plane is $(a\cdot n)S$. It is definite by (1): each critical point is a nondegenerate maximum or minimum, each has index $+1$, and there are finitely many by compactness and isolation. The Poincaré--Hopf theorem gives the sum of their indices as two. Since the nonconstant height has both a minimum and a maximum, there is exactly one of each. Write their labels as $q_-,q_+$ and heights $h_-,h_+$; the chosen normal is $n(q_-) = a$, $n(q_+)=-a$. A constant height would force the compact immersion locally into one plane as an open map and is impossible.

The height $H_d=a\cdot Y_d$ has the same critical labels because $I+dS$ is invertible. At these points $S_d$ is positive definite, so they are still the unique minimum and maximum. Their exact heights are
$$
 h_-(d)=h_- -d,\qquad h_+(d)=h_+ +d. \tag{3}
$$
In particular $h_-(d)<h_+(d)$ throughout $|d|<r$. Each intermediate level on the material sphere is one circle. Near the unique minimum this follows from the nondegenerate minimum in a $C^2$ local graph. Across a compact band of intermediate heights the nonvanishing height gradient gives a level-set continuation by its normalized flow. One can use the $C^2$ atlas of the immersed signed surface defined by the above graph parameters (with material sheets kept distinct); transitions between graph parameters are $C^2$. Its normalized gradient is $C^1$ there. This argument precedes any global injectivity assertion.

## Physical horizontal sections are strictly convex and their supports separate in signed distance

Fix an intermediate height $z$ for a given $d$. The single material level circle immerses regularly in the plane $a\cdot y=z$. Its inward normal curvature on the signed surface is
$$
 \frac{k_h+dK}{\det(I+dS)}>0 . \tag{4}
$$
If $K\ne0$ the inequality follows from $|d|<r$ and (1); if $K=0$ it follows directly from $k_h>0$. The plane component of $n$ never vanishes on that level. Thus its signed plane curvature is never zero. Its turning number has absolute value one. For a level close to the minimum, compactness and uniqueness put the whole level in the one regular graph near $q_-$, where its plane projection is a simple oval with plane normal given by the height gradient. Continuing a level through intermediate heights preserves its turning number. A closed regular plane immersion with nonzero curvature and turning number of absolute value one is a simple strictly convex oval: its tangent direction goes around strictly monotonically once, so each direction has a unique supporting maximum. These supporting points describe the boundary of its convex hull without repetitions.

Write $n_{\rm out}=-n$. Its normalized plane projection is the exterior unit normal of the oval. It has this sign near $q_-$: in a graph $y\mapsto y+f(y)a$ there $n$ points like $(-\nabla f,1)$ and the exterior direction in the convex sublevel oval is $+\nabla f/|\nabla f|$. The sign persists on every intermediate level since the plane projection never vanishes. At a fixed plane-normal angle $\theta$, let $h_d(\theta,z)$ be the physical support function, with the horizontal plane identified with $a^\perp$ by orthogonal projection. For $z$ strictly between the endpoint heights it is differentiable in $d$ with
$$
 \partial_d h_d(\theta,z)=\frac1{|(n_{\rm out})_{\rm hor}|}\ge1. \tag{5}
$$
Indeed the equations fixing the height and the normal angle have an invertible material Jacobian by the regular level and its strictly positive plane curvature in its convex orientation. They are $C^1$ in the original material variables and $d$, using $n\in C^1$ and $Y_d\in C^1$. The implicit function theorem now permits differentiating the support point at fixed $(z,\theta)$. Its total velocity is $n_{\rm out}$ plus a tangent vector, its component along $a$ is zero and its inner product with $n_{\rm out}$ is one. Taking the exterior planar component gives (5).

For $d_1<d_2$ the open height ranges are nested by (3). At every common interior height, integration of (5) shows that the convex $d_1$ section plus the horizontal closed disk of radius $d_2-d_1$ lies in the convex body of the $d_2$ section. Therefore the two section boundaries are disjoint. At $z=h_\pm(d_1)$ the first section is a single point. Let $z$ tend to that height from the interior; the ovals on the first surface shrink to this point by compactness and uniqueness of the extremum, and the second supports remain continuous because that height is strictly interior for $d_2$. The same inclusion with positive radius separates this point from the second boundary. The heights of either extreme of $d_2$ lie strictly outside the entire first height range. This accounts for all pairs of different signed distances. For equal signed distances, distinct heights separate points, each interior section is simple, and its two extreme labels are unique. Thus $(p,d)\mapsto X(p)+d n_{\rm out}(p)$ is jointly injective; its differential is nonsingular by (2). At $d=0$ compactness makes $X$ an embedding.

Finally a physical point at distance $<r$ from this compact embedded sphere has a nearest point. The minimizing difference is perpendicular to the tangent plane of this boundaryless surface, so each nearest point supplies a signed normal representation with $|d|<r$. Injectivity gives uniqueness. This proves the asserted global reach, including distant points, both poles and pairs contained in distinct parts of a proposed assembly.

## Application to the two-sided shoulder and a true closed bridge

For the [actual fixed half-length shoulder and waist](R938-the-full-half-length-true-shoulder-has-a-signed-tube-to-its-first-focal-distance.md), take $a$ vertical and the physical inward orientation. On the extended portion used in that proof, hence on the requested $0\le t\le.50$, $|S|_{\rm op}\le25/8$, $|K|<.355$, $v\ne0$ and $k_h>.258>.32(.355)$. At the waist $K=0$ and $k_h=\kappa>0$. The lower reflected shoulder has the same bounds with its own inward orientation. Thus (1) holds on this actually developed part for $r=.32$. A truly attached positive spindle disk with the same oriented second form passes (1) as soon as its own principal magnitudes are bounded by $1/r$, irrespective of its rigid registration. In a parameterization of an outstanding mixed annulus the tested quantity may be written without normalizing the horizontal direction as
$$
 \langle S(a\times n),a\times n\rangle-r\,|K|\,|a\times n|^2 .
$$
Where $a\times n=0$ test positive definiteness directly. Where $K=0$ and $a\times n\ne0$ test strict positivity separately. One can instead enclose the domain by patches with $S>0$ or with $|a\times n|$ bounded below and the displayed horizontal inequalities. The diameter of an accepted complete carrier must be its own diameter.

The input to this theorem is one **physical global immersion** with a regular pole and matching jets. Tensors from a Gauss--Codazzi fit and different meridian copies of a fitted disk do not substitute for the shape of that immersion. For a time family the same criterion may be checked for each actual $X_t$ with a single radius; in a phase motion on an unchanged image the unmarked reach is unchanged. Inserting five transported physical marks requires either fresh pointwise bounds or the previously established uniform stability under sufficiently small $C^2$ changes with a strict radius reserve. The conditions decide whole-sphere normal separation once they hold. They do not establish the remaining mixed bridge isometry, the full material displacement, or convergence of a metric fit.
