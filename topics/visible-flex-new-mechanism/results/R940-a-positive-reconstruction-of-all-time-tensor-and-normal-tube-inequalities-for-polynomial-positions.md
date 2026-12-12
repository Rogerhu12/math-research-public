# Finite positive tests for the whole time interval of a polynomial disk motion

**Proved.** For the physical polynomial interpolants in [the direct disk calculations](../notes/R940-nonlinear-waist-reconstruction-and-the-original-comparison-on-enlarged-physical-families.md), strict full-tensor, signed focal, height and cylindrical tube tests at all times can be certified by finitely many **modified** polynomial evaluations in the material variables. This includes a convergent hierarchy for the exact tube tests, without a loss in the permissible tube radius. The degree bounds below apply to a polynomial in physical positions. If a nonlinear rim or polar jet is rebuilt after interpolation of its parameters, polynomiality of the positions must be established separately.

## Polynomial inequalities for a normal tube

Use the [scaled derivatives in the chord proof](./R940-a-single-fixed-full-tensor-on-an-entire-thick-motion-by-physical-chords.md#whole-cells-in-material-space-and-time), including removal of the polar factors. In a fixed material frame let $U,V$ be the two first derivatives, $G$ their Gram matrix, $T=V\times U$, $\Delta=\det G=|T|^2$ and $B$ the symmetric matrix pairing $T$ with the scaled second derivatives. Adding tangent combinations to the second derivatives leaves $B$ unchanged. Fix a time independent positive comparison $W$, a relative tolerance $0<\epsilon<1$ and tube radius $R>0$. Suppose the physical coordinates are polynomial in $t$ of degree at most $d$. Then
$$
 \epsilon W\pm(G-W)\succ0
$$
has degree at most $2d$. It implies $G\succ0$. The two signed focal tests $\sqrt{\Delta}\,G\pm RB\succ0$ together are **equivalent** to
$$
 \begin{pmatrix}\Delta G& RB\\ RB&G\end{pmatrix}\succ0 .
$$
Indeed congruence by $\operatorname{diag}(\Delta^{-1/2} I,I)$ and passage to the sum and difference subspaces give $G\pm RB/\sqrt{\Delta}$. The entries of the block test have degree at most $6d$.

Let $P$ and $Q$ denote the horizontal projection of the position and of $T$ respectively, both divided by the same vanishing factor $1-v$ on the last span as in the chord proof. Put $a=P\cdot Q$ and $b=Q\cdot Q$. The cylindrical inequality $\sqrt{\Delta}\,a>Rb$ is **equivalent** to
$$
 \begin{pmatrix}\Delta a&Rb\\Rb&a\end{pmatrix}\succ0,
$$
since $b\ge0$. This has degree at most $7d$. The divided vertical speed and the pole height minus $R$ have degree at most $d$. Thus positivity of these polynomial tests, with the spatial hypotheses of the [cylindrical criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md), suffices for a full normal tube. Direct bounds on the initial radius require only the initial position. For a number of polynomial pieces apply the tests on each closed piece separately.

## An exact positive reconstruction

Consider any one of the required scalar or symmetric matrix polynomials $P(t)$ of degree at most $D$, keeping its material argument implicit. Write
$$
 P((1-\cos\theta)/2)=\sum_{\ell=-D}^{D} A_\ell e^{i\ell\theta}.
$$
Choose $N>D$, $m=2N-1-D$, $h=\pi/(m+2)$ and $u_j=\sqrt{2/(m+2)}\sin((j+1)h)$ for $0\le j\le m$. Define
$$
 K(\theta)=\left|\sum_{j=0}^m u_j e^{ij\theta}\right|^2,\qquad
 \rho_\ell=\sum_{j=0}^{m-\ell}u_j u_{j+\ell}
 =\frac{(m+1-\ell)\cos(\ell h)+\sin((\ell+1)h)/\sin h}{m+2}.
$$
The last formula follows by summing the product-to-sum identity. Thus $\rho_0=1$ and each coefficient through $D$ is positive. At $\theta_j=\pi j/N$ compute
$$
 P^\sharp_j=\sum_{\ell=-D}^D \frac{A_\ell}{\rho_{|\ell|}}e^{i\ell\theta_j}.
$$
All the matrices are real. Checking $0\le j\le N$ suffices by evenness. Then exactly
$$
 P((1-\cos\theta)/2)=\frac1{2N}\sum_{j=0}^{2N-1} K(\theta-\theta_j)P^\sharp_j .
$$
Expand the right hand side. The frequency difference summed over the grid has absolute value at most $m+D=2N-1$, so only zero difference survives. The factors $\rho_{|\ell|}$ cancel. The weights are nonnegative and sum to one, as seen by the constant polynomial. Therefore strict positive definiteness at the modified evaluations proves it at **every** time. The unmodified nodal test alone has no such implication.

This works uniformly on a compact material patch if its coefficient functions are continuous and the original inequalities hold strictly, including at its boundary in the divided variables. Indeed for each fixed $\ell$, $\rho_\ell\to1$ as $N\to\infty$. The difference between modified and ordinary grid evaluations tends uniformly to zero by the finite coefficient sum. A positive minimum eigenvalue over the compact product guarantees eventual success. Each frequency coefficient can be recovered exactly from $D+1$ ordinary cosine nodes by polynomial interpolation. With outward enclosures of those coefficients the same finite test is sufficient whenever the enclosures prove positivity.

## A shorter test when the metric error is already small

Let $s=\sqrt{\det W}$, $E=W^{-1/2}(G-W)W^{-1/2}$, $q=\operatorname{tr}E/2$ and
$$
 \gamma=\epsilon^2\left(\tfrac18+\frac{1+\epsilon}{2(1-\epsilon)}\right).
$$
After verifying the metric bounds, a sufficient signed focal test of degree at most $3d$ is
$$
 s\,[G+(q-\gamma)W]\ \pm RB\succ0 .
$$
For the eigenvalues $x,y$ of $E$ we have
$$
 0\le 1+q-\sqrt{(1+x)(1+y)}
 =\frac{(x-y)^2}{4(1+q+\sqrt{(1+x)(1+y)})}
 \le\frac{\epsilon^2}{2(1-\epsilon)}.
$$
Also $qx=x(x+y)/2\ge-y^2/8$, and likewise for $qy$. Diagonalizing in the $W$ frame now gives $\sqrt{\Delta}\,G\succeq s[G+(q-\gamma)W]$. A sufficient cylindrical test of degree at most $4d$ is $(1-\epsilon)s\,a>Rb$, which already gives $a>0$. The exact block tests remain available at tighter contacts.

For example with $d=18$ the shorter tests have degrees $36,54,72$ for the comparison, focal and cylindrical inequalities. At $\epsilon=.0022$ the focal allowance $\gamma$ is below $3.04\cdot10^{-6}$. These are reductions of the verification problem. No finite design is taken to have passed the inequalities here.
