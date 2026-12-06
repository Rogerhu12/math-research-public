# The full highest row blocks the two-height-harmonic twisted waist

Consider a genuine fourfold immersion with metric $ds^2+w(s)^2d\theta^2$ and a height of the exact finite form
$$
z(s,\theta)=h(s)+f(s)\cos4\theta+g(s)\cos8\theta.
$$
This is a statement about the whole finite ansatz, not a projection of the equations. Suppose its stationary outer circle is a nonplanar reflected-rotation waist as in [R448](../results/R448-a-genuine-nonplanar-twisted-waist-and-full-spectrum-terminal-elimination.md), with $w_s(l)=0$ and $f(l)\ne0$. The reflection-rotation height and first-derivative symmetries require
$$
g(l)=0,\qquad f_s(l)=0.
$$

The height Darboux equation of an actual isometric immersion is
$$
\det_g\nabla_g^2 z=K(1-|\nabla_gz|^2).
$$
At the waist its orthonormal Hessian entries are
$$
z_{ss}=h_{ss}+f_{ss}\cos4\theta+g_{ss}\cos8\theta,\quad
(\nabla_g^2z)_{s\theta}=-\frac{8g_s}{w}\sin8\theta,\quad
(\nabla_g^2z)_{\theta\theta}=-\frac{16f}{w^2}\cos4\theta.
$$
The product of the first and third entries has no $\cos16\theta$ coefficient. The negative square of the middle entry has coefficient $32g_s^2/w^2$. On the right the same coefficient is $-Kg_s^2/2$. Hence the complete equation forces
$$
g_s(l)\ne0\quad\Longrightarrow\quad k(l)=w(l)^2K(l)=-64.       \tag{1}
$$

There is no $g_s(l)=0$ alternative for this nonplanar fourfold waist. In that case $U_z=h_s$ is constant in angle. The exact angular equation $U_\theta=PN$ at $w_s=0$ gives $PN_z=0$. But
$$
N_z^2=1-h_s^2-\frac{16f^2}{w^2}\sin^2 4\theta
$$
is not identically zero when $f\ne0$. Its nonzero set is open and dense, so continuity forces $P=0$ everywhere. Thus $U$ is a single constant vector. Actual fourfold Euclidean symmetry makes it vertical. Orthogonality to $V$ then makes $V_z=0$, contradicting $V_z=-4f\sin4\theta/w$. Thus (1) is necessary on the stated ansatz.

In particular this exact two-height form cannot reach any positive-curvature twisted waist, or the $K=0$ shoulder of R448. This does not exclude a bridge with more height modes, an unrestricted height, or an unrestricted centered radial potential.

There is also a scale-independent quantitative failure if one tries the actual $\mu=.1$ R448 waist with $k=-64$ instead. At either mirror axis $P=0$, and the actual R448 bounds give $0<Q<1.15$. Gauss therefore implies $|S|=64/Q>64/1.15$. The waist's horizontal projection is strictly convex, its speed is at least $w\sqrt{1-\mu^2}$, and its length is at least $2\pi w\sqrt{1-\mu^2}$. The perimeter of a convex planar curve is its integral of directional widths over a half turn, at most $\pi$ times its diameter. The whole closed surface would consequently have
$$
D\ge2w\sqrt{1-\mu^2}.
$$
A closed $C^2$ surface of reach at least $.03D$ must have every absolute principal curvature at most $1/(.03D)$. At a mirror axis that would require
$$
\frac{64}{wQ}\le\frac1{.03D},
\qquad\hbox{hence}\qquad
Q\ge3.84\sqrt{1-\mu^2}>3.82,
$$
contradicting $Q<1.15$. Thus spatial scaling cannot rescue this specific endpoint and finite ansatz.

The first missing height mode is already visible in the genuine R448 data: with a freely specified waist $k$, its exact $z_{ss}=(S/w)N_z$ generally includes $\cos12\theta$. The present computation only rejects its removal in the exact two-height representation. It is not the single-centered-potential obstruction of neighboring R1241, and it does not replace the current complete bridge search.
