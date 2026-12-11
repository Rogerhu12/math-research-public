# Canonical logarithmic scales under an arbitrary interior registration

**Proved.** Here is a necessary quantitative estimate for the [single-measure comparison](./R940-one-signed-gaussian-measure-gives-uniform-whole-sphere-control-from-weak-moments-under-a-thickness-bound.md). It justifies using the canonical **logarithmic scale** as a physical error signal even when the final material registration need not be conformal. The loss for any fixed regular pair of disks is linear in the allowed Gram error. There is also a phase-free version involving just the moments.

## Registration hypotheses

Use the two regular canonical charts, denoting their metrics by $e^{2u_i}|dz|^2$, $i=0,1$. Suppose both physical placements have relative Gram error at most $\epsilon$ against one common metric, with an orientation preserving $C^1$ matching of upper disks. Only on the boundary require that the matching send antipodes to antipodes. This includes preserving the arclength marking, and also identifying the two canonical circles by the identity. In the interior any registration is allowed. A reversal of orientation reduces by conjugating one chart.

Let $f:\overline{\mathbb D}\to\overline{\mathbb D}$ be this change of coordinates from the first to the second disk, and put
$$
 \lambda=\frac{1+\epsilon}{1-\epsilon},\qquad
 d=\epsilon^2/(1-\epsilon^2),\qquad
 a_n=\frac1{2\pi}\int_0^{2\pi} f(e^{i\theta})e^{-in\theta}\,d\theta.
$$
Take $2d<1$. The scale norm below uses $d^2z/\pi$. Write $R=a_1/|a_1|$, $\eta=1-\sqrt{1-2d}$,
$$
  B=\max(1,\sqrt\lambda\,e^{\max u_1-\min u_0}),\qquad
  b=\frac{\log B}{1-1/B}
$$
with $b=1$ if $B=1$. Let $L_1$ bound $|\nabla u_1|$ in the Euclidean unit disk. Then
$$
 \boxed{\ 
 \|u_1(Rz)-u_0(z)\|_2
 \le \tfrac12\log\lambda+
       b\sqrt{3d+\eta^2}+
       L_1\left(\sqrt{d+\eta^2/2}+\sqrt d\right) .\ }       \tag{1}
$$
The same test applies in reverse. If the boundary matching is known, use its actual $R$. For an unknown matching the existence of **one** common phase in (1) is required. In particular the Euclidean norm of the vector of any finite orthonormal moment differences is at most the right side at that phase. For real Zernike sine/cosine pairs each coefficient pair rotates with its own frequency times the same phase. Comparing just the lengths of the pairs and retaining the ordinary signed differences for all radial terms gives a phase-free lower test by the triangle inequality. These are also tests for physical Gaussian moments via (7) of the single-measure comparison, with the boundary constant restored.

## Proof

The singular values of $Df$ are $|f_z|\pm|f_{\bar z}|$. After multiplying by $e^{u_1(f)-u_0}$ they lie in $[\lambda^{-1/2},\lambda^{1/2}]$ by the two common-metric inequalities. Their ratio gives $|f_{\bar z}|\le\epsilon |f_z|$. The integral of the Jacobian is $\pi$, so
$$
             \|f_{\bar z}\|_2^2\le d,\qquad \|f_z\|_2^2\le1+d .
$$
The circle trace has only odd frequencies, unit squared norm and degree one. Thus $\sum |a_n|^2=\sum n|a_n|^2=1$. Let $h$ be its harmonic extension. On subtracting $h$, the zero-trace remainder has zero integrated Jacobian by integration by parts. Its Dirichlet cross term with $h$ vanishes by harmonicity. Equivalently, using twice the squared antiholomorphic derivative as half the Dirichlet density minus the Jacobian,
$$
       \sum_{n<0}|n|\,|a_n|^2+\|(f-h)_{\bar z}\|_2^2
              =\|f_{\bar z}\|_2^2 .
$$
This follows as well by inserting the harmonic series $a_n r^{|n|}e^{in\theta}$. Subtracting the two trace identities gives
$$
 \sum_{n\ge3}(n-1)|a_n|^2=\sum_{n<0}(1-n)|a_n|^2\le2d .
$$
Hence $1-|a_1|^2\le2d$ and $1-|a_1|\le\eta$. In particular $R$ is defined. The disk mean of $f_z$ is $a_1$ by the boundary integral, so
$$
 \|f_z-R\|_2^2\le d+1-|a_1|^2+(1-|a_1|)^2\le3d+\eta^2 .
$$
The harmonic extension satisfies $\|h-Rz\|_2^2\le d+\eta^2/2$ since each squared coefficient gets a weight $1/(1+|n|)\le1/2$. For each component $w$ of $f-h$, Cauchy–Schwarz along radii gives
$$
 |w(r,\theta)|^2\le\log(1/r)\int_0^1 |w_s(s,\theta)|^2s\,ds .
$$
The integral of $r\log(1/r)$ is $1/4$. Since $\|D(f-h)\|_2^2=4\|(f-h)_{\bar z}\|_2^2$ in Frobenius norm, $\|f-h\|_2\le\sqrt d$.

Finally the singular value bounds give
$$
   |u_1(f)-u_0+\log|f_z||\le\tfrac12\log\lambda,\qquad
   |f_z|\ge 1/B .
$$
For every $x\ge1/B$, $|\log x|\le b|x-1|$ by the monotonicity of the chord slopes of the logarithm. Apply this with $||f_z|-1|\le|f_z-R|$. The displacement estimate above followed by the Lipschitz bound for $u_1$ finishes (1).

## Additional information from the trace

If $f(1)=1$, one can bound the allowed phase without prescribing the full boundary matching. For each integer $N\ge1$,
$$
 |R-1|\le\eta+\sqrt{8d(1+\log N)}
             +\sqrt{2/N}\sqrt\lambda\,e^{\max u_0-\min u_1}.
$$
In fact the sum of $|n||a_n|^2$ off frequency one is at most $4d$: for positive $n\ge3$ use $n\le3(n-1)/2$. Apply Cauchy–Schwarz with these weights up to $N$. Above $N$ use the squared boundary speed bound $\sum n^2|a_n|^2\le\lambda e^{2(\max u_0-\min u_1)}$ and $\sum_{|n|>N}1/n^2\le2/N$. Absolute convergence permits evaluating the series at 1.

If the whole boundary is identified pointwise then $a_1=1$, $h=z$. In (1) one can replace the two square-root factors multiplying $b,L_1$ by $\sqrt d,\sqrt d$ respectively.

The derivative bound for (1) can also come from the physical curvature calculation. In the notation of (4) of the single-measure comparison one may take $L_1=4M_1$: the gradient norms of the two log kernels are at most $1/|z-w|$ and $|w|/|1-z\bar w|\le1/|z-w|$. Their integrals against bounded density are controlled by the integral of inverse distance on a disk of radius two. Truncating a small ball and using local integrability justifies the potential derivative, or the same estimates hold directly for the weak gradient. This last bound may be much coarser than a direct estimate of the chart. Computed finite elements still require error bounds before one can infer a strict exclusion from (1).