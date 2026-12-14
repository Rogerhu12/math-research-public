# A single saturated circular geodesic forces a Jacobi inequality and a second equality test

**Proved.** Let $F$ be a $C^{1,1}$ isometric immersion of a smooth surface, with the two principal curvatures of magnitude at most $1/r$ a.e. Suppose an open unit speed material geodesic $\gamma(s)$ maps to a circle of radius $r$. Let $K$ be the intrinsic Gauss curvature and suppose $r^2 K<1$ on this geodesic. Then along it
$$
         f=\frac{K}{1-r^2K},\qquad f''+\frac{f}{r^2}\le 0 .                    \tag{1}
$$
On any open subinterval of equality, take either parallel transverse unit field $\nu$ along the geodesic. There is a further necessary equality
$$
         h=\frac{\partial_\nu K}{(1-r^2 K)^3},\qquad h''+\frac{h}{r^2}=0.       \tag{2}
$$
The derivatives in these statements are with respect to material arclength. No transverse family of contact curves, second derivative trace of the immersion, or sign condition on $K$ is needed. For an exact isometric image of a smooth metric, every open arc in [the pressure decomposition](./R940-an-exact-price-on-genuine-contact-arcs-at-positive-radius.md) has the geodesic property locally. Indeed a short circular subarc has the sharp chord lower bound for its length. A shorter intrinsic minimizing path would violate that bound, since its smooth material geodesic maps to a curve of curvature at most $1/r$. To see the last assertion even along exceptional curves, along the image of any such geodesic the acceleration is normal by first variation of energy on the $C^{1,1}$ surface, and the local rolling inequalities give the bound when reach is at least $r$.

For instance, on an arc of angular length $\ell<\pi$ the value of $f$ at angle $t$ from the first endpoint is at least
$$
                  \frac{\sin(\ell-t)f(0)+\sin t\, f(r\ell)}{\sin\ell}
$$
whenever the endpoint values exist. This follows by the nonnegative Dirichlet kernel of $-\partial_t^2-1$ in angle coordinates. Positive $f$ cannot have a local minimum in the interior.

## Longitudinal saturation in a strip

Rescale lengths by $1/r$. This multiplies the curvature and its transverse derivative by $r^2$ and $r^3$ respectively and changes the independent variable to $s/r$. Work at $r=1$ and use Fermi coordinates $t,y$ along and across the geodesic. On compact subintervals take a sufficiently narrow two-sided strip. The metric is
$$
             dy^2+J(t,y)^2dt^2,\qquad J_{yy}=-K(t,y)J,\quad J(t,0)=1,\quad J_y(t,0)=0 .
$$
Write $k(t)=K(t,0)$ and $l(t)=K_y(t,0)$. Use the Lipschitz orthonormal frame $T=F_t/J$, $E=F_y$, $n$ with normal chosen so that on the circle $T_0'=n_0$, where subscript zero means the trace on $y=0$. The transverse vector $E_0=e$ is constant since the circle is planar and the acceleration is normal. In fact the $C^1$ isometry with locally Lipschitz differential carries the minimizing subarcs to geodesics of its image. For first variation there, vary the material path in its coordinates, use the smooth metric for the energy derivative, and integrate the linear velocity term by parts on the image. The squared change of the velocity is $O(\varepsilon^2)$ under a smooth coordinate variation of size $\varepsilon$ since $DF$ is Lipschitz. This proves normality without restricting a weak Hessian to a path.

Let $a,b,c$ be the entries of the second form in this frame, with sign $a=n\cdot T_t/J$. Almost everywhere
$$
 \begin{aligned}
 T_t&=-J_y E+Ja n,& E_t&=J_y T+Jb n,& n_t&=-Ja T-Jb E,\\
 T_y&=b n,& E_y&=c n,& n_y&=-b T-c E .
 \end{aligned}                                                                  \tag{3}
$$
Thus the Gauss and Codazzi equations are
$$
     ac-b^2=K,\qquad (Ja)_y=b_t+J_y c,\qquad (Jb)_y=c_t-J_y b .                  \tag{4}
$$
They hold a.e. for Gauss and distributionally for Codazzi. For example, equate mixed derivatives of $T$ paired successively with $E$ and $n$, and of $E$ paired with $n$. The integrations by parts allow Lipschitz frame factors by approximation because all first derivatives are bounded.

All estimates below are local in $t$, as $y$ tends to zero on either side through a full measure set. Write $O_{\rm w}(|y|^j)$ for a bound after integration against any fixed smooth compactly supported function of $t$, with the constant controlled by finitely many seminorms on its fixed compact support. We have
$$
       F(t,y)=F(t,0)+ye+O(y^2),\qquad T(t,y)=T_0(t)+O_{\rm w}(y^2).
$$
The second formula follows by differentiating in $t$ as distributions and using $J=1+O(y^2)$. In particular $T_t\cdot n_0=1+O_{\rm w}(y^2)$. In (3) we have $E\cdot n_0=O(|y|)$, $n\cdot n_0=1+O(y^2)$, $J_y=O(|y|)$ and $|a|\le 1$. It follows that $1-a=O_{\rm w}(y^2)$. This quantity is nonnegative. Using nonnegative cutoffs and then (4) gives on compact subintervals
$$
   \|1-a\|_{L^1}=O(y^2),\qquad \|b\|_{L^2}=O(|y|),\qquad
                      \|c-K(t,y)\|_{L^1}=O(y^2).                                 \tag{5}
$$
Indeed $b^2\le (1-a)(1-c)\le2(1-a)$ by the curvature bound, and $c-K=(1-a)c+b^2$.

## The two orders of the test

Pair (4) with smooth compactly supported functions of $t$ before integrating in $y$. These pairings of $Ja,Jb$ have absolutely continuous representatives, with limiting values $1,0$ in the distributional sense by (5). The last equation of (4) and $c=k+ly+O_{L^1}(y^2)$ yield
$$
                     b=k' y+\tfrac12 l' y^2+O_{\rm w}(|y|^3).                    \tag{6}
$$
Here $J_y b=O_{L^1}(y^2)$ and $Jb-b=O_{L^1}(|y|^3)$. Use
$$
 J=1-\tfrac12 k y^2-\tfrac16 l y^3+O(y^4),\qquad
 J_y c=-k^2y-\tfrac32 kl y^2+O_{L^1}(|y|^3)
$$
in the middle equation of (4). Integrating and dividing by $J$ gives
$$
   1-a=\tfrac12(-k''+k^2-k)y^2
                   +\tfrac16(-l''+(3k-1)l)y^3+O_{\rm w}(y^4).                  \tag{7}
$$
All integrations use the same test seminorm bounds, so these statements allow further smooth factors and $t$ derivatives in distributions.

Set $v=k'/(1-k)$. Positivity of the matrix given by the identity minus the second form yields
$$
                   0\le 1-a-2yv b+y^2 v^2(1-c).
$$
Its quadratic coefficient by (5)–(7) is
$$
 \tfrac12\left(-k''-k(1-k)-\frac{2(k')^2}{1-k}\right)
    =-\tfrac12(1-k)^2\left[\left(\frac{k}{1-k}\right)''+\frac{k}{1-k}\right].
$$
Testing against nonnegative functions and dividing by $y^2$ proves (1). If this coefficient vanishes identically on an interval, then the cubic coefficient must vanish there as well, since the inequality holds on **both** sides. This gives
$$
                    l''+6v l'+(1-3k+6v^2)l=0 .
$$
Equality in (1) gives $v'=-k-v^2$. For $L=(1-k)^{-3}$ we have $L'/L=3v$ and $L''/L=3v'+9v^2=-3k+6v^2$. Hence $(Ll)''+Ll=0$, proving (2). Restoring the length scale gives exactly the displayed assertions.
