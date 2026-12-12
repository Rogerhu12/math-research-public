# Geodesic defect and first derivative separation of the two focal signs on singular pressure

**Proved.** Use the [quantitative calibration estimate](./R940-more-than-half-a-derivative-of-mean-square-directional-control-at-charged-focal-points.md) on a compact subpatch of one smooth material chart off the mirrors and net. Write $S=dX^{-1}dN$, $B=GS$ in covariant form and $S_h=G^{-1}(\varphi_h*B)$, with smooth nonnegative even mollification as there. Use the connection of the actual $G$. For every fixed real polynomial $P$ and tagged $G$-unit material vector $a$ of contact sign $\epsilon$,
$$
\begin{split}
 \int |P(S_h)a-P(-\epsilon k)a|^2\,d\rho&\le C_P h^{5/4},\\
 \int |(\nabla_a P(S_h))a|\,d\rho&\le C_P h^{1/4}.                  \tag{1}
\end{split}
$$
This includes double saturation and arbitrary measurable switches. In particular the second estimate tends to zero **with one spatial derivative**, even though ordinary uniform bounds on these derivatives can grow like $1/h$.

For one application choose $P_s(t)=(1-st/k)/2$, $s=\pm1$, and a compactly supported $C^1$ vector field $W$. The signed stress applied to the covariant derivative of $P_s(S_h)W$ satisfies
$$
 \int \epsilon\,\langle a,\nabla_a(P_s(S_h)W)\rangle_G\,d\rho
        = s\int_{\epsilon=s}\langle a,\nabla_a W\rangle_G\,d\rho
                                           +O_W(h^{1/4}).           \tag{2}
$$
Thus in a first derivative test one sign can be isolated in the material plane. This complements the [opposite-center separation](./R940-directional-first-jets-on-singular-focal-stress-and-separation-by-the-opposite-center.md) on the spatial offset.

## Bounds before integration

Extend the components of $a$ constantly in the chosen chart. At the tagged base $p$ put
$$
   d=d_h(p,a,\epsilon)
       =\int\varphi_{2h}(p-y)\,(kG_y+\epsilon B_y)(a,a)\,dy .
$$
The averaged nonnegative deficit has $\int d\,d\rho\le C h^{5/4}$ by the bound for $D_{2h}$ of the quantitative calibration proof. Use a fixed kernel positive on the inner half of its defining disk. The tensor $Q=kG+\epsilon B$ is positive semidefinite and bounded. Hence $|Q_y(a,\cdot)|^2\le C Q_y(a,a)$ and, using the kernel at $2h$ to dominate averages at $h$,
$$
   |(S_h+\epsilon k I)a|\le C(\sqrt d+h).
$$
For any unit vector $b$ at $p$ covariant differentiation gives
$$
 \begin{split}
 |(\nabla_b B_h)(a,a)|&\le C(d/h+\sqrt d+h^{1/2}),\\
 |(\nabla_b B_h)(a,\cdot)|&\le C(\sqrt d/h+1),
 \qquad \|\nabla B_h\|\le C/h,                                   \tag{3}
 \end{split}
$$
where $B_h=\varphi_h*B$. For the first inequality use $Q_h$ first: the ordinary derivative on its frozen diagonal costs $C d/h$, and each connection correction uses $Q_h(a,\cdot)$, of size $O(\sqrt d)$. For the second differentiate under the integral and use Cauchy–Schwarz. Subtraction of $k(\varphi_h*G)$ in the first line incurs an error $O(h^{1/2})$ in general by $G\in C^{1,1/2}$.

In particular we have
$$
   |(\nabla_b B_h)(a,a)|\le C(d/h+\sqrt d+h^{1/2}),\qquad
   \|\nabla_a S_h\|\le C(\sqrt d/h+1),\qquad
   |(\nabla_a S_h)a|\le C(d/h+\sqrt d+h^{1/2}).                    \tag{4}
$$
The last two follow by Codazzi. The covariant derivative of $B_h$ is symmetric in all three slots up to $O(h^{1/2})$: convolve weak Codazzi, commute coordinate derivatives exactly and bound connection commutators by the $1/2$-Hölder modulus of the Christoffels times $\|B\|_\infty$. The weak identity itself follows from commuting weak derivatives of $N$ in the Lipschitz tangent frame and using the Gauss formula. Raising an index commutes with covariant differentiation. This proves (4).

The value estimate for any fixed power follows by telescoping. For $\nabla_a S_h^m$ expand the product derivative. In each term replace the power on the right applied to $a$ by the corresponding power of $-\epsilon k$ times $a$. The error costs
$$
               C_m(\sqrt d/h+1)(\sqrt d+h)
                       \le C_m(d/h+\sqrt d+h).
$$
The main term is bounded by the final estimate of (4). Integrating yields (1), and self-adjointness of the covariant derivative in its endomorphism slots gives (2).

## Actual directions of the smoothed fields under a gap

Suppose on this patch the smaller absolute eigenvalue of $S$ is a.e. at most $k-\delta$. With the sole exception of a set of tags of mass $O_\delta(h^{5/4})$, $S_h$ then has a unique largest absolute eigenvalue $\lambda_h$ with sign $-\epsilon$ and absolute spectral gap at least $\delta/2$. Write $a_h$ for its unit eigenvector locally, oriented at the point in question towards $a$. On the retained tags
$$
 \int |a_h-a|^2\,d\rho\le C_\delta h^{5/4},\qquad
 \int |\nabla_{a_h}a_h|\,d\rho\le C_\delta h^{1/4}.                 \tag{5}
$$
In fact discard $d$ above a small fixed threshold depending on $\delta$. The sum of absolute eigenvalues of $S_h$ is at most $2k-\delta+O(h)$ by convexity of the trace norm with the metric frozen. The residual on $a$ gives an eigenvalue within $C(\sqrt d+h)$ of $-\epsilon k$, giving the stated gap and $|a_h-a|\le C_\delta(\sqrt d+h)$. In the pair of contracted slots of $\nabla B_h$ replace $a$ by $a_h$. A single change costs at most $C_\delta(\sqrt d+h)(\sqrt d/h+1)$ by (3) and the approximate slot symmetries. Two changes cost at most $C_\delta(\sqrt d+h)^2/h$. This bounds $|(\nabla_{a_h} S_h)a_h|$ by $C_\delta(d/h+\sqrt d+h^{1/2})$. Differentiating the simple eigenvector equation in its own direction bounds the covariant acceleration by this quantity divided by the eigenvalue separation, proving (5).

For dyadic $h$, summability gives a.e. eventual admissibility and vanishing geodesic defect with respect to the charged tags. The proof does not assume pressure is absolutely continuous in area. Estimate (5) alone gives no flow on a neighborhood of a singular tag, since it controls the direction derivative only on the charged set.
