# A weak positive-curvature window excludes the three-parameter mantle after a straight marked oval

Replace the $.105$ material ring of the [three-parameter signed-curvature mantle](R938-a-thick-closed-reference-with-a-finite-negative-curvature-layer.md) by a straight cylinder, as in the [two-trace reconstruction](R938-exact-Fourier-matching-of-both-cap-shape-traces-and-scalar-Gauss-reconstruction.md). For **every** allowed $h,g,c$, the terminal marked R938 convex oval with a vertical collar has no $C^2$ common-metric extension of reach at least $.1D$ to this mantle. The contradiction is already at physical distance $.04$ into its positive bend from the flat side. It is independent of the pole, of an interior pose, and of all computational solutions. This statement concerns the straight-ring substitution. It does not assert that the original physical anisotropic ring is rigid.

## Propagation through any remaining flat collar

Let $t$ increase inward, $u$ be the oval arclength, and $l,m,n$ denote the signed shape entries from the two-trace result. The material flat collar has $p=1,K=0$. At its clamped marked waist edge $l=\kappa_w(u)>0$, $m=n=0$. By compactness of the circle and continuity, $l>0$ on an initial whole strip. Its weak Codazzi equations are $l_t=m_u$, $m_t=n_u$. On local coordinate rectangles there are $C^1$ functions $A,P$ with
$$
 A_u=l,\quad A_t=m,\qquad P_u=m,\quad P_t=n.
$$
Indeed continuous weakly closed one-forms have $C^1$ primitives on rectangles, for example by mollification followed by integration and uniform convergence on smaller rectangles. Since $A_u>0$, use $(t,A)$ as local coordinates. There $(\partial_t P)_A=n-m^2/l=0$ by Gauss. Locally above the initial edge $P$ is constant since $P_u=m=0$ on that edge. Thus $m=n=0$, and $l_t=0$ weakly gives $l=\kappa_w$. Compactness gives a common positive-width strip with those values. At the supremum of widths already reached, continuity gives the same data and $l\ge \min\kappa_w>0$ on the new circle, so the same local argument restarts. It reaches the whole connected flat collar. Its unit axial direction has zero derivative there by its frame equation and remains the original vertical direction. In particular inclusion of a longer initially flat interval does not change the starting data for the positive bend.

## A positive angular test on the first curved strip

Reset $t=0$ at the flat-to-positive transition. Here $p(0)=1,p_t(0)=0$, $p_t\le0$, and $K>0$ on the open strip. With $D\ge2$, the reach assumption gives $|\mathrm{II}|_{\rm op}\le B=5$. By continuity and $ln=K+m^2>0$, both $l,n$ are positive on the connected open strip. In particular $l\ge K/B$ and $0<n\le B$.

For a nonnegative triangular angular test $\varphi(u)=(1-|u-u_0|/w)_+$ with $w<\pi$, its integral is $w$ and $\varphi''=(\delta_{u_0-w}-2\delta_{u_0}+\delta_{u_0+w})/w$. Integrate the two weak Codazzi identities from the true initial data. With $\Xi(t)=\int_0^t p(r)\int_r^t p(z)^{-2}\,dz\,dr$, this gives
$$
\begin{split}
p(t)\int\varphi l(t)
&=\int\varphi\kappa_w+\int_0^t p_t(r)\int\varphi n(r)\,dr\\
&\quad+\int_0^t p(r)\int_r^t p(z)^{-2}dz\int\varphi''n(r)\,dr .
\end{split}
$$
The second term is nonpositive, and $\int\varphi''n\le 2B/w$. Smooth nonnegative approximations to the triangle justify the same identity for continuous second forms, since $n$ is continuous and the second derivative is a finite measure. It follows that
$$
\frac{p(t)K(t)}B\le \frac1w\int\varphi\kappa_w+\frac{2B}{w^2}\Xi(t).
$$

Take the window with $w=.60$, centered at the terminal oval's upper short-axis point. Within arclength $s$ of this point, the magnitude of its horizontal coordinate is at most $s$. With $b=.035$, $c_e>1.10$, its support representation gives horizontal coordinate $.24\cos\phi+c_e\cos\phi/e$ where $e^2=\cos^2\phi+b^2\sin^2\phi$. These summands have the same sign. Hence $|\cos\phi|/e\le s/c_e$ and $e^2\le b^2/(1-(s/c_e)^2)$. Its true curvature is $1/(.24+c_e b^2/e^3)$. Therefore on the central half-window $s\le.30$ it is $<.036$, and on $s\le.60$ it is $<.0545$, by substitution of $c_e=1.10$. The inner half carries three quarters of the triangle's mass. The weighted initial curvature is thus $<.040625$. The [original oval construction](R938-released-three-dimensional-caps-with-the-original-pole-to-seam-distance-and-area-form.md) supplies these constants and the material arclength parametrization.

For $0\le t\le .04$, $1-.908(.04)<p\le1$, so $2B\Xi(.04)/w^2\le 5(.04)^2/[.60^2(1-.908\cdot.04)^2]<.0240$. The right hand side is $<.0647$. On the other hand write $r=.04/T$, where $.596<T<.679$ is the true active positive turn length. Then $r(1-r)>.055$ and $A>.892$. The explicit profile derivative in the signed-curvature result yields
$$
\frac{pK}{5}
=\frac{2A}{5T}r(1-r)\bigl(3-c[-1+5r(1-r)]\bigr)
>\frac{2(.892)}{5(.679)}(.055)(2.5)>.0722 .
$$
This contradiction excludes the whole declared straight-ring family. The exact linear trace projection remains valid as a statement about the two Codazzi equations; the positive-window estimate also uses the pointwise Gauss sign and the physical curvature bound.
