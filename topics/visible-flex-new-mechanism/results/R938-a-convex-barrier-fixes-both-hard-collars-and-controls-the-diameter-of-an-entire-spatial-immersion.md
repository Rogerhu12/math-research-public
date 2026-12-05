# A convex barrier fixes both hard collars and controls the diameter of an entire spatial immersion

**Proved.** A single smooth change of the ambient space can put an entire immersion inside a diameter-controlled polytope while fixing open neighborhoods of both prescribed hard pieces. Its derivative is a positive definite contraction. The principal curvatures of the new immersion admit a two-dimensional exact formula using the old second fundamental form and the derivatives of the barrier. The bounds below also quantify what happens to a certified old normal tube.

## Slabs for two reflected caps and the free ball

Write $B(c,R_f)$ for the free ball, with horizontal center $c$. Suppose the two reflected hard caps and their prescribed open extensions are contained in both $B(c,R_p)$ and $B(d,R_d)$, with horizontal $d$. Allow physical cap padding $\delta>0$. For a symmetric finite direction set $\mathcal Q$ with $0<|q|\le1$ set
$$
 u_q=\max\{q\cdot c+R_f,\ \min(q\cdot c+R_p,q\cdot d+R_d)+\delta\}-e,
 \qquad e\ge0 .
$$
Let $\chi>0$ satisfy $\max_{q\in\mathcal Q}q\cdot v\ge\chi$ for every unit $v$. Then the closed polytope $P=\{x:q\cdot x\le u_q,\ q\in\mathcal Q\}$ has
$$
 \operatorname{diam}P\le\frac{\max\{2R_f,R_f+R_p+\delta,2R_d+2\delta\}-2e}{\chi}.             \tag{1}
$$
Indeed $u_q+u_{-q}$ is bounded by that numerator by considering which maximum is attained at each sign. Apply the width bound in a direction approximating an actual diameter chord. The hypotheses only use upper estimates for the two cap supports, so (1) continues to hold when the slab polytope contains points outside the convex hull of the original generators.

Every point of the cap extensions has unnormalized slack $u_q-q\cdot x\ge\delta-e$. If the full native shoulders lie in $B(c,S_f)$ their slack is at least $R_f-S_f-e$. One may also use the exact support bound of a shoulder or cap for individual rows. Choose $b_q>0$ strictly smaller than the common slack for every hard piece in its row. This gives an open neighborhood of all hard pieces on which the map below is exactly the identity. In particular the reflected halves may use a single map by including the reflected directions and coefficients.

## A global change of coordinates and its two derivatives

Let $\psi(t)=0$ for $t\le0$ and $\psi(t)=t^6/(1-t)^2$ for $0<t<1$. This function is $C^5$, convex and nondecreasing on $(-\infty,1)$, as follows also by its positive power series for $0<t<1$. Choose $\alpha_q>0$, pair them under the required reflections and on $\operatorname{int}P$ put
$$
 f(y)=\sum_q\alpha_q b_q^2\,\psi(t_q),\qquad t_q=1+(q\cdot y-u_q)/b_q .
$$
For any $x$ the function $|y-x|^2/2+f(y)$ has a unique minimizer $y=\Phi(x)$ in the interior. Existence follows from divergence at each boundary face and compactness of the closed polytope. The inverse map $y\mapsto y+\nabla f(y)$ consequently gives a global $C^3$ diffeomorphism of $\operatorname{int}P$ onto $\mathbb R^3$. At points of the hard neighborhoods $t_q<0$ for all $q$, so $\Phi(x)=x$ there. In particular ordinary and mixed derivatives of every attached hard chart are preserved. The same ambient map sends each member of a family into the same polytope.

Writing $H=I+\sum_q\alpha_q\psi''(t_q)q\otimes q$ and $T=D^3 f=\sum_q(\alpha_q/b_q)\psi'''(t_q)q^{\otimes3}$ gives
$$
 D\Phi=H^{-1},\qquad D^2\Phi[\xi,\eta]=-H^{-1}T[H^{-1}\xi,H^{-1}\eta].
                                                                    \tag{2}
$$
The singular values lie in $[1/\lambda_{\max}(H),1]$. The exact spatial position and both orders of derivatives at a chart follow by solving linear systems with this same $3\times3$ matrix.

Here are bounds before solving any nonlinear equation. If each old point $x$ has some $z$ with $f(z)=0$ and $|z-x|\le d_0$, minimization gives $|\Phi(x)-x|\le d_0$ and $f(\Phi(x))\le d_0^2/2$. For example, shrink about $c$ into the ball of radius $R_f-e-\max b_q$ if this is positive. For all old positions in $B(c,R_*)$ take $d_0=(R_*-R_f+e+\max b_q)_+$. On the whole convex sublevel $f\le d_0^2/2$ one has $t_q\le\tau_q<1$, with $\psi(\tau_q)=d_0^2/(2\alpha_q b_q^2)$. Thus one can take
$$
 M=1+\sum_q\alpha_q\psi''(\tau_q)|q|^2,\qquad
 N=\sum_q(\alpha_q/b_q)\psi'''(\tau_q)|q|^3
$$
as upper bounds on $\|H\|$ and $\|T\|$. The third derivative is nonnegative and increasing there. Box-wise active-row estimates or direct use of (2) give sharper bounds.

## Curvature and ordered normal balls

Let $x=X(p)$, $y=Y(p)=\Phi(X(p))$ and let $n$ be the original unit normal. The transported normal is $Hn/|Hn|$. With the convention $II_{ij}=n\cdot X_{ij}$, differentiating $X=Y+\nabla f(Y)$ twice proves
$$
 II^Y_{ij}=\frac{II^X_{ij}-\sum_q(\alpha_q/b_q)\psi'''(t_q)
                      (n\cdot q)(q\cdot Y_i)(q\cdot Y_j)}{|Hn|}.                \tag{3}
$$
Both signed principal curvatures are the generalized eigenvalues of (3) relative to $DY^\top DY$. Equation (3) retains the signed directional derivatives of the barrier even when the coordinate derivatives of the old chart are large.

If the old closed embedded surface has reach at least $r_0$, two distinct positions $x_i,x_j$ satisfy $2|n_i\cdot(x_j-x_i)|\le |x_j-x_i|^2/r_0$. Set $D=y_j-y_i$ and $v=D/|D|$. With $\bar H=\int_0^1 H(y_i+tD)\,dt$, Taylor's formula gives
$$
 \frac{2|N^Y_i\cdot D|}{|D|^2}
 \le\frac{|\bar H v|^2/r_0+
       2\int_0^1(1-t)|n_i\cdot T(y_i+tD)[v,v]|\,dt}{|H(y_i)n_i|}.           \tag{4}
$$
The entire segment lies in the convex sublevel if both endpoints do. In particular (4) gives $\operatorname{reach}Y\ge (M^2/r_0+N)^{-1}$ by the two-sided normal-ball characterization. The change of coordinates preserves embeddedness. Without an old global tube bound, the pointwise identity (3) and the two actual ordered-ball tests still apply to the new body. Neither shrinking the diameter nor preserving the hard neighborhoods supplies the requested reach on its own.

The [four directed polar hulls](../notes/R938-four-complete-nonconcentric-hard-cap-hulls-meet-the-wide-diameter-limit-and-the-first-eight-interpolations-exceed-the-bending-budget.md) supply actual $c,d,R_f,R_p,R_d,\delta$ for (1). The [finite Cartesian curvature condition](R938-one-four-by-four-hermitian-gram-matrix-controls-the-actual-principal-curvatures-of-a-finite-cartesian-shape-change.md) can then be applied about the resulting actual immersion.
