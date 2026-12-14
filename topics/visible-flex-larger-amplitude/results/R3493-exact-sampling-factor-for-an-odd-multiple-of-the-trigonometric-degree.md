# R3493. Exact sampling factor for an odd multiple of the trigonometric degree

Let $n,k\ge1$ be integers and $\alpha=\pi/(2k+1)$. For every real trigonometric polynomial $p$ of degree at most $n$, with arbitrary sine and cosine coefficients, set $A$ equal to its maximum absolute value at $(2k+1)n$ equally spaced points of the circle. Then
$$
 \|p\|_\infty\le \frac{3-\cos\alpha}{1+\cos\alpha} A
 =\left(1+2\tan^2(\alpha/2)\right) A.
$$
This is sharp even for cosine polynomials when the grid starts at zero. Indeed take
$$
 p(t)=\frac{1-\cos\alpha-2\cos(nt)}{1+\cos\alpha}.
$$
The sampled cosines range from $-\cos\alpha$ to $1$ and the continuous minimum cosine is $-1$.

**Proof.** For a nonzero polynomial divide by its norm, choose the sign and translate so the resulting $f$ has $f(0)=1$. Reflect if necessary so a nearest grid point is $t=x/n$ with $0\le x\le\alpha$. Write $M$ for the new sampled maximum modulus. For $x=0$ the result follows at once. Otherwise put $a_j=j\pi/n$. At the $2n$ points $a_j$ interpolate using
$$
 L_j(t)=\frac{(-1)^j}{2n}\sin(nt)\cot((t-a_j)/2).
$$
These are cardinal polynomials of degree $n$ since $2n L_j(t)=1+2\sum_{m=1}^{n-1}\cos(m(t-a_j))+\cos(n(t-a_j))$. Any remaining interpolation term is a multiple of $\sin(nt)$, by multiplying by $e^{int}$ and factoring $z^{2n}-1$ in $z=e^{it}$. Apply this to $f(t)-\cos(nt)$, using $f'(0)=0$ to subtract $L'_j(0)\sin(nt)/n$ from each cardinal. Thus
$$
 f(t)=\cos(nt)+\sum_{j=1}^{2n-1}w_j(t)\bigl(1-(-1)^jf(a_j)\bigr),
 \qquad
 w_j(t)=\frac{\sin(nt)\sin(t/2)}
 {2n\sin(a_j/2)\sin((a_j-t)/2)} .
$$
All weights here are positive. Inserting the constant function one shows that the odd weights sum to $(1-\cos x)/2$.

We use $|f'|\le n$. Indeed a strict violation survives shrinking $f$ slightly. Match the shrunken polynomial there by a translated unit cosine of frequency $n$ with slope of the same sign. The difference changes sign between each two successive cosine extrema. At the matching point it crosses in the opposite sense from the required crossing in that interval, forcing two additional zeros, impossible in degree $n$.

Every odd $a_j$ is a half grid step modulo the mesh spacing $2\alpha/n$, so its distance to the shifted grid is $(\alpha-x)/n$. Thus $1+f(a_j)\ge1-M-\alpha+x$ at those points. The terms with even indices are nonnegative. We obtain
$$
 M\ge f(t)\ge \cos x+\tfrac12(1-\cos x)(1-M-\alpha+x).
$$
The last expression decreases with $x$ because its derivative is $\tfrac12\sin x(\tan(x/2)-1-M-\alpha+x)$. Substituting $\alpha$ gives $M\ge(1+\cos\alpha)/(3-\cos\alpha)$ as claimed.

**Matrix form.** For a real symmetric trigonometric matrix polynomial, take an argument maximizing the spectral norm and a real unit eigenvector there whose eigenvalue attains that norm in modulus. Its fixed Rayleigh quotient is a scalar polynomial with the same maximum modulus, bounded at every grid point by the sampled spectral norm. For relative Gram errors do this after conjugation by the fixed inverse square root of the reference metric at the material label.

**Time application.** For a degree-sixteen position polynomial on $0\le y\le1$ with a fixed reference metric, each directional relative Gram error has degree at most 32. Under $y=(1-\cos t)/2$ use the 81 samples from $0$ through $\pi$ with step $\pi/80$. Reflection gives 160 distinct grid arguments and $k=2$. The exact time factor is $<1.21115$ using $\cos(\pi/5)=(1+\sqrt5)/4$. Thus sampled prices below $.5$ or $.625$ ppb yield full-time prices below $.605575$ or $.756969$ ppb respectively. This applies after certifying all spatial labels and directions.
