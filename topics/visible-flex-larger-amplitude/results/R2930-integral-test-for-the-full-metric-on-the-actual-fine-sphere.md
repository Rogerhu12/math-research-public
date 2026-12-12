# R2930. A scalar integral criterion for constrained physical differentials on the whole sphere

**An alternative to solving the position inequalities in R2926.** Use the exact R2151 movie $F$, its initial $X$ and $g$, with $0<a<10^{-11}$. Put $\ell=\sqrt{1-a}$ and $b=\sqrt{1+a}$. Choose a continuous field of linear isometries $W_t:(TM,g)\to\mathbb R^3$, $W_0=dX$, with
$$
 \|W_t-dF_t\|_{\rm op}\le3.4\cdot10^{-6},\qquad
 \operatorname{Lip}_g(\nu_t)\le3.024
$$
for the oriented unit normals of their ranges. In particular the isometric polar factor of $dF_t$ meets both hypotheses by R2292 and R2245. No derivatives of the frame are used.

In oriented orthonormal coordinates put $J$ equal to rotation through a positive right angle. At any fixed time take any smooth vector-valued function $\phi:M\to\mathbb R^3$ and form
$$
 U=W_t^T d\phi J,\quad p=\operatorname{tr}U,\quad
 k=|U:J|,\quad d=\sqrt{(U_{11}-U_{22})^2+(U_{12}+U_{21})^2}.
$$
Use the Frobenius pairing. For $0\le r\le(b-\ell)/2$ let $R=b-r$, $L=\ell+r$, $s=\sqrt{p^2+k^2}$. Put
$$
 H(U)=\max_r\left\{dr+
 \begin{cases}
 Rs & pR\ge Ls,\\
 pL+k\sqrt{R^2-L^2}&pR<Ls .
 \end{cases}\right\}.
$$
It suffices that at each time of a dense set
$$
                  \int_M H(U)\,dA_g\ \ge 0
                  \qquad\text{for every }\phi .
$$
The scalar maximum uses just endpoints, the linear branch switch if present and, for $d+p>0$, the interior candidate
$2r=b-\ell-k^2(b+\ell)/(d+p)^2$ if it belongs to the second branch. This follows by differentiating there, with $R+L$ constant. Constant branches require only their endpoints.

**Exact meaning.** This test is equivalent at that time to the existence of a Lipschitz position $z$ with
$$
 dz=W_t Q,\qquad \operatorname{sym}Q\succeq\ell I,\qquad \|Q\|_{\rm op}\le b
$$
almost everywhere. Indeed $H$ is the support function of the allowed matrices $Q$. Write $Q=xI+yJ+T$ with symmetric traceless $T$ of spectral norm $r$. Its largest singular value is $\sqrt{x^2+y^2}+r$, by multiplication or the complex linear and antilinear parts. For fixed $r$, maximizing over the two components of $T$ contributes $dr$. The admissible $(x,y)$ form the disk of radius $R$ cut by $x\ge L$. Its support gives the remaining two branches.

Necessity follows by integrating $dz:d\phi J$ to zero by Stokes, also valid by weak differentiation. Conversely consider all essentially bounded measurable sections $Q$ in the indicated convex body. This is a nonempty weak-star compact set by the pointwise inequalities tested against nonnegative integrable weights in charts. The maximum of $\int Q:U$ is the integral of $H$. For instance use a countable dense subset of the constant matrix body in measurable orthonormal frames and take the first entry within $\epsilon$ of the pointwise maximum. For any finite list of potentials the vector of their integrals as $Q$ varies therefore ranges over a compact convex set containing zero. Otherwise a separating linear combination of potentials contradicts the test. Compactness provides a single $Q$ annihilating every test. Thus each row of $W_tQ$ is weakly closed. On a disk one may mollify on smaller disks, integrate and take a locally uniform limit of the uniformly Lipschitz normalized primitives. Overlaps differ by constants and continuation is independent of path on the simply connected sphere. This gives $z$.

**From the criterion to the physical budgets.** The test extends to all real times by continuity for each fixed $\phi$. Normalize $z$ to agree with $F_t$ at the north pole. The matrix inequalities give $\|Q-I\|_{\rm op}\le\sqrt{b^2+1-2\ell}<4.473\cdot10^{-6}$. Thus $z-F_t$ is intrinsically Lipschitz with constant at most $7.873\cdot10^{-6}$, by the almost everywhere differential bound in arbitrarily small nearly Euclidean charts. R2159 and the radii in R2589 bound every half meridian by $8.65$, so every point is within $17.3$ of that pole. The displacement is below $.000137$.

Use the weak-map part of R2926 with $c_t(v)=\ell W_tv$. Then $2c\cdot dz(v)-|c|^2\ge\ell^2$ on unit directions. At zero use $X$ itself. The sole initial-frame requirement used in that smoothing proof is that $X$ obey the same inequalities and tangency condition, which hold also with this scaled center. This gives a strongly spatial-$C^2$ continuous movie with the stated full error, reach and displacement guarantees of R2926. Whether the integral tests hold for a suitable field at the required tolerance and how to realize the corresponding numerical refinements remain open.
