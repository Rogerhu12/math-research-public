# A finite curvature change on an osculating cylinder of the moving B0 surface

Let $x$ be a regular point of one $C^2$ physical time slice. Choose a unit principal tangent $e$, its unit normal $n$, and write $b=n\times e$. Suppose the signed normal curvature in direction $e$ is $k_0$. In the plane of $e,n$, define the unit-speed circle, its tangent, and its normal by
$$
 C_k(s)=\frac{\sin(ks)}{k}e+\frac{1-\cos(ks)}{k}n,\quad
 t_k(s)=\cos(ks)e+\sin(ks)n,\quad n_k(s)=-\sin(ks)e+\cos(ks)n .
$$
For $k=0$ take the limits $C_0(s)=s e$, $t_0=e$, $n_0=n$. For a second curvature $k_1$ use one spatial map
$$
 x+C_{k_0}(s)+y b+h n_{k_0}(s)\ \longmapsto\
 x+C_{k_1}(s)+y b+h n_{k_1}(s).
$$
Work on a ball of radius $R$ at $x$ with $|k_0|R<1$. In the original world frame let $X,Z$ be the $e,n$ components relative to $x$. For $k_0\ne0$ its single-valued inverse coordinates on the whole ball are
$$
 s=\frac{1}{k_0}\arctan\frac{k_0X}{1-k_0 Z},\qquad
 h=\frac{2Z-k_0(X^2+Z^2)}
 {1+\sqrt{(1-k_0 Z)^2+k_0^2X^2}} .
$$
For $k_0=0$, $s=X$ and $h=Z$. In particular $|h|\le R$. Set $m=1-|k_0|R$. Differentiating the original coordinates gives $\nabla s=t_{k_0}/(1-k_0 h)$ and $\nabla h=n_{k_0}$. Integration on the line segment to the center gives $|s|\le R/m$.

In the uncut central region the differential sends $b,n_{k_0},t_{k_0}$ respectively to $b,n_{k_1},\lambda t_{k_1}$, where $\lambda=(1-k_1h)/(1-k_0h)$. It is orthogonal at every point of the central sheet $h=0$. At any point of the central region the exact change of an arbitrary registered tangent Gram is
$$
 (d(\Phi\circ Y))^\top d(\Phi\circ Y)-(dY)^\top dY
   =(\lambda^2-1)(dY\cdot t_{k_0})\otimes(dY\cdot t_{k_0}).
$$
Thus the local strain is proportional to distance from the old cylinder to first order in $k_1-k_0$. At the center $D\Phi=I$, and differentiating $\Phi(C_{k_0}(s)+x)=C_{k_1}(s)+x$ twice gives $D^2\Phi[e,e]=(k_1-k_0)n$. The uncut increment is independent of $y$, hence its mixed and pure $b$ second derivatives vanish. On the true immersed surface this changes the selected principal curvature from $k_0$ to $k_1$ at the center and preserves its other principal curvature there.

For a compact change multiply the displacement by $\chi(|p-x|^2/R^2)$, where $\chi=1$ on $[0,.16]$, $\chi=0$ on $[1,\infty)$, and in between $\chi=1-S_5((v-.16)/.84)$ with $S_5(z)=10z^3-15z^4+6z^5$. This extends to a $C^2$ ambient map by identity and agrees with the preceding formulas around the center. For an optional sufficient global inverse bound, let $s_* =R/m$ and $\Delta=|k_1-k_0|$. The uncut displacement is bounded by
$$
 d=\Delta(s_*^2/2+R s_*).
$$
Indeed $|t_{k_1}(s)-t_{k_0}(s)|$ and $|n_{k_1}(s)-n_{k_0}(s)|$ are at most $\Delta |s|$ and $C_k$ is the integral of $t_k$. Its $s$-derivative has norm at most $\Delta[R+(1+|k_0|R)s_*]$ and its $h$-derivative has norm at most $\Delta s_*$. The input gradients of $s$ and $h$ are orthogonal. After including the cutoff, a Lipschitz bound for the complete displacement is
$$
 \Delta\sqrt{\left(\frac{R+(1+|k_0|R)s_*}{m}\right)^2+s_*^2}
       + d\,\frac{2(15/8)}{.84R}.
$$
A bound strictly below one proves the map is a global $C^2$ diffeomorphism. This follows from the inverse function theorem and contraction solving $u=z-(\Phi(u)-u)$ for every $z$. For any finite composition such bounds apply at each step. Whether this sufficient bound closes or not, new embedded normal radii still require a curvature and ordered-contact calculation on the new physical position.

Time-dependent proposals may replace $k_1$ by $k_0+g(t)(k_1-k_0)$ with $g$ a $C^2$ scalar window. A window with $g(0)=0$ fixes the initial position on every material label. The original B0 initial metric and diameter therefore retain their meanings, while every later changed Gram, curvature, ordered pair and both rigid-motion components of the material displacement must be read on the changed shell. For a single common map which also acts at time zero, the changed initial position enters the diameter and both ends of the material comparison. A new induced initial metric would define a separate target. The cylinder construction itself neither preserves the metric on an arbitrary off-cylinder surface nor supplies a continuous reach certificate for it.
