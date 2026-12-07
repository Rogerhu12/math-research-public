# Every defining marker and cardinal step of the complete material isotopy is certified

Let \(S=\{F_{1/100000}=0\}\) be the entire analytic reference sphere associated with the actual 34,000 floating-point centers of the broadened \(q=43/40\) Enneper body. The [whole positive-slab certificate](R940-the-entire-positive-entropy-slab-of-the-broadened-Enneper-reference-has-a-directed-gradient-lower-bound.md) and the [entropy Hessian and gradient bounds](R940-entropy-smoothing-of-the-entire-unequal-radius-Wells-field-preserves-its-two-Hessian-bounds-and-has-a-global-gradient-error-budget.md) give
\[
 \operatorname{reach}(S)>.45728,\qquad D(S)<4.285290,\qquad
 \|\nabla^2F_{1/100000}\|\le2.
\]
The finite 64-piece material isotopy below is a diffeomorphism of the entire sphere at every time, continuous in the spatial \(C^2\) topology. At its end, the displacement of its marked materials after any Euclidean alignment exceeds **1.3046589**. Its image is fixed and \(\delta_E=0\). No common-metric deformation is asserted.

## Exact marker constants from all entropy sites

The 65 time vertices are \(t_j=3j/320\), with native marker angles \(u_{ji}=-3/10+i\pi/4+t_j\). At \(j=0\), the defining stations are the true nearest feet to the eight stored initial reference stations. At the other vertices they are the true nearest feet to the exact analytic native Enneper points. This preserves the original initial registration.

At all 520 stored points, 128-bit directed ball arithmetic evaluates all 34,000 weights. Original binary center coordinates and numerical trial means are treated as exact binary rationals. The entropy is the exact rational \(1/100000\). No omitted-site approximation enters this certificate.

For a trial mean \(v\), let \(b=c=R=1/2\), \(y=(x-bv)/c\), and
\[
 Q_x(v)=b|v|^2+c|y|^2-cs+\epsilon
       \log\sum_a\exp[-c(|a-y|^2-s)/\epsilon].
\]
The shift \(s\) is arbitrary. If \(m_v\) is the resulting full weighted mean and \(e=|m_v-v|\), strong convexity gives
\[
 \frac{|x|^2-R^2-Q_x(v)}{2R}
 \le F_\epsilon(x)\le
 \frac{|x|^2-R^2-Q_x(v)+be^2}{2R},\qquad
 \left|\nabla F_\epsilon(x)-\frac{x-v}{R}\right|\le e/R.
\]
Every point satisfies \(|F_\epsilon(x)|<2\cdot10^{-9}\) and \(|\nabla F_\epsilon(x)|>.9\). The Hessian bound gives opposite scalar signs at distance \(h=3\cdot10^{-9}\) along the true gradient direction. Thus the nearest zero \(q\) to \(x\) lies within \(h\).

For a positive-time native point \(z\), a numerical scalar \(\lambda\) gives a directed residual
\(e_N\ge|x+\lambda\nabla F_\epsilon(x)-z|\). Put
\(z'=q+\lambda\nabla F_\epsilon(q)\). The verifier proves both \(z,z'\) lie within the normal tube of radius \(u=1/500<\rho=.45728\). Hence \(\pi_S(z')=q\), and
\[
 |\pi_S(z)-x|
 \le h+\frac{\rho}{\rho-u}\bigl(e_N+(1+2|\lambda|)h\bigr)
 <2\cdot10^{-8}.
\]
The smaller initial-foot error \(h\) satisfies the same uniform bound. This uses the normal equation as well as the level equation. A level residual alone would not identify the intended nearest native foot.

## Exact Gaussian cardinal matrices

Use \(\sigma=13/20\). At each step, with exact preceding and following markers \(a_i,b_i\), define
\[
 G_{ki}=e^{-|a_k-a_i|^2/(2\sigma^2)},\qquad GC=b-a,\qquad
 u_j(x)=\sum_i e^{-|x-a_i|^2/(2\sigma^2)}C_i.
\]
Each anchor differs from its stored proxy by at most \(\eta=2\cdot10^{-8}\). Since the Gaussian gradient has global norm at most \(e^{-1/2}/\sigma\), the matrix infinity norm perturbation is at most
\[
 E_G=14\eta e^{-1/2}/\sigma.
\]
There are seven off-diagonal entries in each row; the diagonal is exactly one.

For each point-valued proxy \(G_0\), treat its numerical inverse \(B\) as an exact binary matrix. The directed checks give
\[
 \|I-BG_0\|_\infty<10^{-11},\qquad
 q_*:=10^{-11}+\|B\|_\infty E_G<10^{-3}.
\]
The exact \(G\) is therefore invertible, with
\(\|G^{-1}\|_\infty\le\|B\|_\infty/(1-q_*)\).
The stored coefficient bank \(\widehat C\) has independently verified vector residual below \(10^{-11}\). Consequently
\[
 \max_i|C_i-\widehat C_i|
 \le\frac{\|B\|_\infty}{1-q_*}
      \left(10^{-11}+2\eta+E_G\max_i|\widehat C_i|\right).
\]
All 64 exact coefficient banks satisfy
\[
 \delta_j=\sum_i|C_i|<.189,\qquad
 \sqrt{1-(2\delta_j/\rho)^2}-e^{-1/2}\delta_j/\sigma>.386.
\]
The resulting single-step projected tangent singular value is strictly greater than \(.273\).

## Entire sphere, all intermediate times and the endpoint budget

The [finite projection theorem](R940-finite-registered-translations-and-true-nearest-projections-give-a-complete-geometrically-feasible-material-isotopy.md) now applies to the exact constants:
\[
 T_{j,s}(x)=\pi_S(x+s\,u_j(x)),\qquad 0\le s\le1.
\]
It is a global smooth diffeomorphism \(S\to S\). At \(s=1\) its cardinal equations send each \(a_i\) to \(b_i\). Composing completed steps with the current partial step defines the whole material family. The next partial step is the identity on \(S\) at every time junction, including its spatial derivatives, so the family is continuous in spatial \(C^2\). Its finite time grid is fixed; it is not an approximation to an unspecified ODE.

The true initial and final native registration errors are below .00018534 and .00018563. The [two-orthogonal-orientation macro estimate](R940-two-orthogonal-alignment-branches-and-an-exact-all-time-chord-formula-shorten-the-required-Enneper-motion.md) gives
\[
 \delta_{\rm mat}>
 1.305029914-.00018534-.00018563
 =1.304658944>.3D(S).
\]
This bounds the supremum over material points after arbitrary Euclidean alignment. It is not the smaller equal-weight eight-point RMS.

The image remains exactly \(S\), retaining its complete reach, diameter, topology and embedding. The actual saved numerical map has current-mean relative Gram peak about 1.935. Thus neither a common metric nor nonzero unmarked extrinsic motion has been established. The ongoing physical solve uses \(F_t=B_t\circ\Psi_t\), with initial shape and intermediate trajectories free, and must supply these remaining properties.

## Original evidence

Single trigger **e94d0f953f4b6c9f75dc1656400cc7a626ac3ed3** produced run **47786533813**, job **146518016576**, in **52.048634436 s**. The source blob is **afcae5ed161fb5679ba56a49700037e6e046e413** and configuration blob **97055f2a50012f738f2982f750c65cdeee376077**.

Artifact **16046170088**, **150,637 bytes**, SHA-256 **f84f8bc2379b9daff9f4dfbdd0c98f3ffb34b3e5fd5607a55843b14349cfc8d4**, retains every one of the 520 full-site interval calculations and all 64 exact Gaussian inverse/coefficient bounds. The completed material-map artifact is pinned by size and digest in the configuration. The original whole material map was not recomputed.
