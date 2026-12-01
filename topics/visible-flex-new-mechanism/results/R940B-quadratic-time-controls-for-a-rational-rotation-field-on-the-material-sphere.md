# Rational rotation fields with a quadratic closedness numerator on the fixed material sphere

Use the oriented round sphere from the exact-part construction and the same three-dimensional reference position $X$. The objective is to recover a physical position from an almost closed field $A=R\,dX$. For scope, $X$ is an immersion with two Hölder-continuous derivatives, and the material rotation fields below have two continuous spatial derivatives with the uniform time regularity used in that construction. The spin-transform formulation is classical; see Kamberov, Pedit and Pinkall, *Bonnet pairs and isothermic surfaces*, [original preprint](https://arxiv.org/abs/dg-ga/9610006). Here the time polynomial belongs to a homogeneous rotation coordinate. Dividing by its squared length produces a rational rotation and does not make the recovered position a polynomial in time.

## 1. Three quadratic numerators and a scalar denominator

Write a nonzero real quaternion as $q=(w,v)$, with $v\in\mathbb R^3$. It acts on physical vectors by $R(q)y=q(0,y)\bar q/|q|^2$, taking the imaginary part. Let $e_1,e_2$ be a local oriented round orthonormal frame, $T_i=dX(e_i)$, and set
$$
 b_i=2(w\partial_i v-v\partial_i w-v\times\partial_i v),\qquad
 n=b_1\times T_2-b_2\times T_1,\qquad d=w^2+v\cdot v.
$$
Then
$$
 *d(R(q)dX)=R(q)n/d.
$$
Indeed the imaginary part of $\bar q\partial_iq$ is $b_i/2$. Differentiating quaternion conjugation by $q/|q|$ gives $R^{-1}\partial_iR(y)=(b_i/d)\times y$. The derivatives of $dX$ cancel in its exterior differential, including the frame-bracket term. Both $n$ and $d$ multiply by the same square if $q$ is multiplied by a nonzero scalar function. The projected position and its relative metric estimates use the norm $|n|/d$. This identity remains regular at rotations of angle $\pi$.

A genuine continuous rotation field on $S^2\times[0,1]$ has a single-valued unit quaternion lift, after choosing one of the two signs at one base point, by the double covering of $SO(3)$ and simple connectivity. This existence concerns the topological field. A fitted list of samples needs its own nonvanishing check and finite rotation replay. A global constant quaternion at initial time fixes its rigid frame.

## 2. Bernstein cells in time

On each physical interval take $q(x,t)=\sum_{i=0}^m q_i(x)B_i^m(t)$, with $t$ normalized to $[0,1]$. An interval keeps its original material field $X$ and its original interval duration in the final family. Let $N(p,q)$ be the symmetric polarization of the quadratic expression $n(q)$, including the derivatives of both arguments, and set $D(p,q)=p\cdot q$. The Bernstein coefficients of $n(q)$ and $d(q)$ at degree $2m$ are respectively
$$
 N_k=\sum_{i+j=k}\frac{\binom mi\binom mj}{\binom{2m}k}N(q_i,q_j),
 \qquad D_k=\sum_{i+j=k}\frac{\binom mi\binom mj}{\binom{2m}k}q_i\cdot q_j .
$$
If $D_k>0$ and $|N_k|\le E D_k$ on the spatial region in question for every $k$, then $d>0$ and $|*dA|\le E$ throughout that entire product region and temporal interval: the Euclidean norm cone is convex. A sometimes stronger denominator lower bound follows directly from the distance of zero to the convex hull of the $q_i$. For example a verified functional $a(x)$ of norm one with all $a\cdot q_i\ge c>0$ gives $d\ge c^2$; the constant functional may depend on the spatial point or region. Subdivision by de Casteljau preserves the exact polynomial before applying either test. A negative individual $D_k$ is inconclusive. For a piecewise temporal representation, continuous endpoint spatial two-jets and uniform control on the pieces give continuity of the family into $C^2$. There is also an explicit stronger construction with two continuous time derivatives taking values in $C^2$. If the actual time interval has duration $h_i$, match the full spatial two-jets of $h_i^{-r}\partial_s^r q_i$ across each interface for $r=0,1,2$, where $s$ is local normalized time, and use the analogous conditions for the true physical-position fields. Uniform spatial two-jet control of these derivatives on each closed piece gives the stated joint temporal regularity. For arbitrary already matched endpoint fields another option is to substitute $s=10u^3-15u^4+6u^5$ on every piece, with $u$ its normalized physical time. Its first two time derivatives vanish at both ends; the physical fields and the rotation then match through time order two in their spatial $C^2$ jets. This increasing clock fixes the interval and the traversed family of shapes and does change the position at a general interior material time. Choose and record the clock once if it is used in a fixed-input refinement. The spatial-and-all-time bounds proved over $0\le s\le1$ continue to hold because the clock is onto.

For a finite coefficient increment $u$, $n(q+u)=n(q)+2N(q,u)+n(u)$ and $d(q+u)=d(q)+2q\cdot u+|u|^2$. A linearized fit can use these differentials. The full quadratic coefficients after the finite step are the ones that bound the actual field. At finitely many spatial quadrature points these time controls give finitely many spatial bounds. A whole-sphere conclusion further requires verified spatial coverage and, for a Galerkin recovered instead of exact primitive, the actual divergence residual from the exact-part theorem.

## 3. A finite rotation target from a material moment

For signed material weights with total mass zero let $h(x)=\sum_j w_j G(x,p_j)$ be the round Green combination in the preceding exact-part theorem. A fixed physical direction $u$ extracts the moment of the exact-part primitive $Y$ as
$$
 u\cdot\sum_jw_jY(p_j)=-\int u\cdot R(q)\,dX(\nabla h)\,dA.
$$
Thus the same finite rotation can balance a real displacement direction with a complete two-column physical fit. At a regular point define $T_i=dX(e_i)$ and two desired physical tangent rows $U_i$. For $\lambda\ge0$, the pointwise objective
$$
 \sum_i U_i\cdot R T_i-\lambda u\cdot R\,dX(\nabla h)
$$
has an actual proper-rotation maximizer. Put $L=\sum_i U_iT_i^{\mathsf T}-\lambda u(dX(\nabla h))^{\mathsf T}$. If $L=U\Sigma V^{\mathsf T}$ with decreasing singular values, one maximizer is $U\operatorname{diag}(1,1,\det(UV^{\mathsf T}))V^{\mathsf T}$. This follows by maximizing $\operatorname{tr}(R^{\mathsf T}L)$ over the two fixed determinant classes of the orthogonal factor after SVD. The Green load is integrable even at its poles; the earlier subtracted local formula gives a regular quadrature for evaluating the resulting moment. A bounded smooth approximation of the load, or a procrustes tie with no smooth maximizing selection, produces a proposal. Neither pointwise maximization nor quaternion fitting asserts that the fitted differential is closed. Its complete curl, reconstructed physical sphere, labeled motion modulo both rigid components, all Grams and both ordered rolling partners are separate checks.
