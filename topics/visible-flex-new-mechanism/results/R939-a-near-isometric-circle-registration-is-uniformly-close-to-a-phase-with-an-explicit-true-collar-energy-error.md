# Boundary registrations close to a phase and an explicit collar energy bound

**已证明（在明确保持对应材料边界的注册类中）。** This is a local auxiliary statement for the current two-cap route. The topic itself no longer requires a holding region; the result does not exclude maps sending these material curves to different curves elsewhere on the surface.

Let $\psi:\mathbb R\to\mathbb R$ be an orientation-preserving $C^1$ degree-one lift of a circle map, $\psi(u+2\pi)=\psi(u)+2\pi$. Suppose $k\ge1$ and
\[
 1/k\le\psi'(u)\le k.
\]
Then some real $\delta$ satisfies
\[
 \|\psi(u)-u-\delta\|_\infty
 \le \Delta_k:=\frac{\pi(k-1)}{k+1}.
\]
For $k=1$ the map is exactly a rotation. For the orientation-reversing degree, first factor out the reflection $u\mapsto-u$ and apply the statement to the remaining degree-one map.

Indeed write $f=\psi-u$, $a=1-1/k$, $b=k-1$. Its derivative lies in $[-a,b]$. If a positively oriented arc of length $\ell$ joins a minimum to a maximum, the oscillation is at most $b\ell$. The complementary arc goes from the maximum to the minimum and gives oscillation at most $a(2\pi-\ell)$. Therefore
\[
 \operatorname{osc}f\le\max_{0\le\ell\le2\pi}\min\{b\ell,a(2\pi-\ell)\}
 =\frac{2\pi ab}{a+b}=\frac{2\pi(k-1)}{k+1}.
\]
Choose $\delta$ to be the midpoint of the maximum and minimum.

Let $v$ be a $C^2$ periodic boundary value, and put
\[
 h(u)=v(\psi(u))-v(u+\delta),\quad
 M_1=\|v'\|_\infty,\quad M_2=\|v''\|_\infty.
\]
The chain rule and the preceding uniform estimate give
\[
 \|h\|_\infty\le M_1\Delta_k,\qquad
 \|h'\|_\infty\le M_2\Delta_k+M_1(k-1).
\]
For the second inequality use
$h'=[v'(\psi)-v'(u+\delta)]+v'(\psi)(\psi'-1)$.
Consequently their squared $L^2(du)$ norms are bounded by $2\pi$ times the squared displayed right sides. For finite Fourier data, $M_1,M_2$ can be bounded directly from the actual coefficients.

Assume the relevant physical surface has a true collar $0\le s\le w$ with metric
\[
 ds^2+L(s)^2du^2,\qquad 0<L(s)<\infty .
\]
For any cutoff $\chi(0)=1,\chi(w)=0$, the function $H(s,u)=\chi(s)h(u)$ has energy exactly
\[
 E(H)=
 \left(\int_0^w L(s)|\chi'(s)|^2\,ds\right)\|h\|_{L^2(du)}^2+
 \left(\int_0^w\frac{|\chi(s)|^2}{L(s)}\,ds\right)\|h'\|_{L^2(du)}^2.
\]
Both coefficients concern the actual fixed collar. On a spherical cap $L(s)$ is its true latitude coefficient in meridional arclength. For a cylindrical collar $L(s)=L_0$ and $\chi=1-s/w$, these coefficients are $L_0/w$ and $w/(3L_0)$. With finitely many disjoint boundary collars, their energies add. Extension by zero outside each collar is an admissible $H^1$ function.

Let $\mathcal E(f)$ be the least Dirichlet energy for boundary data $f$ on the physical surface with the selected boundaries. Since the square root is the norm of the harmonic extension gradient, the triangle inequality gives
\[
 \left|\sqrt{\mathcal E(v\circ\psi)}
           -\sqrt{\mathcal E(v\circ R_\delta)}\right|
 \le\sqrt{\mathcal E(h)}\le\sqrt{E(H)}.
\]
This remains valid as a seminorm when constants have zero energy. The error in the square-root energy is $O(k-1)$, with all constants explicitly given above. It does not require an optimizer for the collar extension or an optimal trace constant.

If two induced metrics are both between $(1-\epsilon)g$ and $(1+\epsilon)g$ for the same fixed material metric on a two-dimensional domain, their pulled-back Dirichlet forms and their least boundary energies are bounded in ratio by
\[
 k^2=\frac{1+\epsilon}{1-\epsilon}.
\]
To verify this, relative to $g$ diagonalize either metric with eigenvalues $\lambda_1,\lambda_2$. Its energy-density eigenvalues are
$\sqrt{\lambda_2/\lambda_1}$ and $\sqrt{\lambda_1/\lambda_2}$, lying between $1/k$ and $k$. Comparing the two forms gives $1/k^2$ and $k^2$; taking infima for identical material boundary data preserves the inequalities.

Thus any directed strict excess of
$\sqrt{\mathcal E_1(v\circ R_\delta)}$
over $k\sqrt{\mathcal E_0(v)}+\sqrt{E(H)}$, uniformly covering the allowed continuous phase choices, excludes this particular boundary-preserving registration class. A finite phase grid or ordinary approximate energy matrix alone does not verify that premise. Continuous phases, quadrature and finite-element errors must still be enclosed. Piecewise-linear boundary values also require their actual nonsmooth interpolation error; the $C^2$ estimate above cannot be silently applied to them.
