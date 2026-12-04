# One convex endpoint equation per angle prescribes the physical speed of every meridian

Let $X(t,u)$ be a regular annulus with $0\le t\le L$ and $u$ periodic. Assume $X_t\ne0$. Write $T=X_t/|X_t|$, and suppose $T$ has continuous $t$, $u$, and $uu$ derivatives. These hypotheses hold for the finite wide graphs built from radial quintics with common two-jets and finite angular Fourier series. The earlier [prescribed-speed construction for the hinge shoulder](R938-prescribed-radial-speed-over-the-entire-earlier-hinge-shoulder.md) used the normalized direction $T+wc$ to solve a short-time endpoint problem. Here its convex potential supplies a finite-radius criterion, the least-change characterization, and both angular derivatives for one physical position $Y$. It addresses the short meridians seen after [continuing the registered polar disk](../notes/2026-12-04-47303954719-the-archived-polar-collar-removes-the-proved-wide-curvature-spike.md).

Choose a positive speed $v(t,u)$ with the same differentiability as $T$, equal to $|X_t|$ on open collars of both ends. Choose a nonnegative smooth weight $w(t)$ supported strictly between the two hard circles. The prescribed endpoints are $X(0,u)$ and $X(L,u)+d$, where $d$ is one constant world translation of the right donor. On a chosen interior band one may set $v=\sqrt{g_{tt}(t)}$ for the same rotational metric at every angle.

## Solving the world endpoint equation

At a fixed angle let $D=X(L,u)+d-X(0,u)$. Define a convex function of the three real variables $c$ by
$$
 \Phi(c)=\int_0^L v\,\frac{|T+w c|-1}{w}\,dt-D\cdot c .
$$
At $w=0$ take the continuous integrand $vT\cdot c$. Convexity follows from the norm, and the absolute value of the integrand before the linear endpoint term is bounded by $v|c|$. A solution with $|T+w c|>0$ satisfies
$$
 D=\int_0^L v h\,dt,\qquad h=\frac{T+w c}{|T+w c|},\qquad
 M(c)=D_c^2\Phi=\int_0^L\frac{vw}{|T+w c|}(I-hh^t)\,dt .
$$
Subtract from $D$ the fixed contribution $\int_{w=0}vT\,dt$. If the norm of that difference is strictly below $\int_{w>0}v\,dt$, then $\Phi$ is coercive and attains a minimum. Indeed along any sequence $|c|\to\infty$ extract a limiting unit direction and apply dominated convergence after dividing the integrand by $|c|$. Coercivity alone does not give a regular unit tangent at a zero of $T+w c$. The following local test avoids this issue.

Set $m=\lambda_{\min}M(0)$, $W=\max w$, $J=\int vw^3\,dt$ and $e=|D-\int vT\,dt|$. If there is $r>0$ with
$$
 Wr<1,\qquad r\sqrt J<\sqrt m,\qquad
 e< mr\frac{2+Wr}{2(1+Wr)^2},
$$
there is a unique minimizer and it lies in $|c|<r$. For $|c|=r$ use $c\times(T+swc)=c\times T$ to write
$$
 c\cdot(\nabla\Phi(c)-\nabla\Phi(0))
 =\int_0^1\int_0^L \frac{vw|c\times T|^2}{|T+swc|^3}\,dt\,ds
 \ \ge\ mr^2\frac{2+Wr}{2(1+Wr)^2}.
$$
The gradient points outward there. For every unit $a$ and $|c|\le r$, the reverse triangle inequality in weighted $L^2$ gives
$$
 a^t M(c)a\ge
 \frac{(\sqrt m-r\sqrt J)^2}{(1+Wr)^3}.
$$
Hence the minimum on the closed ball is interior and has positive Hessian. Convexity then makes it the only global minimum. More generally one can continue any family of nonsingular roots with positive Hessian. A strict lower bound on $|T+w c|$ and a strict lower bound on the least Hessian eigenvalue along the family certify that continuation locally by the implicit function theorem. Point samples alone do not give either bound on the entire angle circle.

## A single clamped spatial annulus

Suppose these roots exist regularly at every $u$. Uniqueness and the implicit function theorem give one periodic $C^2$ function $c(u)$. Take
$$
 Y(t,u)=X(0,u)+\int_0^t v(z,u)h(z,u)\,dz.
$$
Then $|Y_t|=v$ on every meridian. On the left open collar $Y=X$. On the right open collar $Y=X+d$. These identities preserve the positions and all first and second derivatives of the actual hard pieces, with the prescribed common translation. A reflection or rotation respected by the data, speed, weight, and endpoint translation is respected by $Y$, by uniqueness of $c$. The construction at the original speed and $d=0$ returns $c=0$ and $Y=X$. When $m$ has a positive uniform lower bound on all meridians, a sufficiently small common speed change and donor translation always admit a regular continuation. The numerical smallness test only uses the uniform norm. The stated regularity of the angular and time derivatives gives a $C^2$ position. Continuous input data alone give continued roots without that spatial differentiability conclusion.

There is an extremal interpretation. Among all measurable unit directions $k(t)$ having the same fixed directions wherever $w=0$ and satisfying $\int vk=D$, the solution minimizes $\int_{w>0} v(1-T\cdot k)/w$. The minimizing integrand is integrable near $w=0$ because $1-T\cdot h=O(w^2)$. For every competing field with finite cost the difference of costs equals $\int_{w>0}v(T/w+c)\cdot(h-k)\ge0$. Thus $h$ makes the least weighted change of the original direction among all such curves.

For direct evaluation of the two angular derivatives, first solve $M c_u=D_u-\int \partial_u(vh)|_c\,dt$. Differentiating the same endpoint equation again gives
$$
 M c_{uu}=D_{uu}-\int
 [\partial_u^2(vh)+2\partial_u\partial_c(vh)c_u+
          \partial_c^2(vh)[c_u,c_u]]\,dt ,
$$
where the partial derivatives hold $c$ fixed. Integrating these derivatives to variable $t$ gives $Y_u,Y_{uu}$. The other columns follow from $Y_t=vh$. At a nonsingular solution every derivative belongs to the same physical map. Finite quadrature and finite angular interpolation require their own endpoint and speed residuals. Even with exact meridian speed, the mixed and angular metric entries, immersion, whole diameter, and both orders of the normal-ball condition still have to be verified on $Y$.
