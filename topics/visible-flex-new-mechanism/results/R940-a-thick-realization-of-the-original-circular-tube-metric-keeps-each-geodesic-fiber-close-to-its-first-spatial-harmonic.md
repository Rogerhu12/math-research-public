# A quantitative constraint on arbitrary realizations of the original circular-tube metric

Let a closed material torus have the circular-tube metric
$$
g=A(s,u)^2\,ds^2+(du+\tau(s)\,ds)^2,\qquad A=1-\kappa(s)\cos u>0,\qquad u\in\mathbb R/(2\pi\mathbb Z).
$$
Assume $\int(1-|\kappa|)\,ds>\pi$. In every $C^2$ realization of this same metric with reach at least $r$, each complete material meridian is close to its actual spatial first Fourier harmonic. Its opposite marked points remain at distance at least $2r$. These conclusions permit noncircular, nonplanar meridians and arbitrary physical motion of their centers.

For fixed $s$ put $C(u)=F(s,u)$ and decompose
$$
 C=c+p\cos u+q\sin u+R,\qquad \eta=r^{-2}-1.
$$
Since $\partial_u$ is a unit geodesic field, $C''$ is a normal vector and $|C''|\le1/r$. Periodicity and $\int C'\,du=0$ give $\langle|C''|^2\rangle\ge\langle|C'|^2\rangle=1$, where brackets denote the normalized integral over the fiber. In particular $r\le1$. With complex spatial coefficients $c_n$, Parseval gives
$$
\sum_{|n|\ge2}(n^4-n^2)|c_n|^2\le\eta .
$$
Cauchy–Schwarz and the identities $1/(n^4-n^2)=1/(n^2-1)-1/n^2$, $\sum_{n\ge2}1/(n^2-1)=3/4$ yield
$$
\|R\|_\infty\le\sqrt{(7/2-\pi^2/3)\eta},\qquad
\|R_{\rm odd}\|_\infty\le\sqrt{(5/2-\pi^2/4)\eta}.
$$
For the odd sum, $\sum_{n=3,5,\ldots}1/(n^2-1)=1/4$. At $r=.95$ the bounds are less than .151 and .060 respectively.

The intrinsic distance between opposite points of the same meridian is exactly $\pi$. A path with zero longitudinal winding has zero integral of $\tau\,ds$ and length at least the absolute net integral of $du+\tau\,ds$, which is at least $\pi$. A nonzero longitudinal winding costs at least $\int(1-|\kappa|)\,ds$. A semicircle realizes length $\pi$. The local chord bound for a surface of reach $r$ gives $d_M\le2r\arcsin(|x-y|/(2r))$ whenever $|x-y|<2r$. Consequently every opposite pair has world separation at least $2r$. Subtract the odd remainder from the half chord to obtain
$$
 \sigma_{\min}[p\ q]\ \ge\ r-\sqrt{(5/2-\pi^2/4)\eta}.
$$

There is also a constraint on how much the transverse direction can vary. Write $T=F_u$ and $Z=(F_s-\tau T)/A$. Since the unit orthonormal tangent vectors $T,Z$ are parallel intrinsically along each meridian, $\partial_u T=lN$ and $\partial_u Z=mN$. The ambient shape bound gives $l^2+m^2\le r^{-2}$. The preceding geodesic calculation implies $\langle l^2\rangle\ge1$, so $\langle|\partial_u Z|^2\rangle\le\eta$. It follows directly by integrating $F_s=A Z+\tau T$ through the first three harmonics that
$$
\begin{aligned}
 c'&=\langle Z\rangle-\kappa\langle Z\cos u\rangle,\\
 p'+\kappa c'-\tau q&=\langle [(2-\kappa^2)\cos u-\kappa\cos2u]Z\rangle,\\
 q'+\tau p&=\langle [2\sin u-\kappa\sin2u]Z\rangle .
\end{aligned}
$$
Here primes mean derivatives along the material axial coordinate. Integration by parts bounds the last two right sides by $\sqrt{\eta[(2-\kappa^2)^2/2+\kappa^2/8]}$ and $\sqrt{\eta[2+\kappa^2/8]}$.

The initial tube used by the [continuously curvature-preserving torus](R940-a-continuous-thick-macroscopic-torus-motion-preserves-its-full-material-area-and-both-principal-curvature-functions.md) has axial curvature below one half. Its length is at least $2\pi(20/7)$ by projecting its true initial tangent derivative onto $(-\sin t,\cos t,0)$ and integrating. Thus it satisfies the winding hypothesis. The estimates apply to arbitrary future realizations of this fixed initial metric. Quantitative first-harmonic constraints leave room for spatial changes of the higher harmonics and do not establish global rigidity or a finite flex. The physically deformed sixteenth field has its own initial metric and requires its own geometric checks.
