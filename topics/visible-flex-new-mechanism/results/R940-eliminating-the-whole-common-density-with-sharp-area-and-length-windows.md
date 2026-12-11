# Eliminating the entire common density, including its area and length targets

**Proved.** Work on a given family of [regular logarithmic disk charts](./R940-a-regular-logarithmic-disk-a-linear-conformal-system-and-an-exact-finite-Gram-test.md), jointly continuous with their indicated derivatives and limits. Keep the physical shapes and registrations fixed. This result decides strict tolerance for the whole class of common radial densities in those charts. It does not prescribe the material maps.

## One-dimensional test for the full time and angular supremum

Put $b=2U-\log m$ and let $l$ be the nonnegative logarithmic singular-value ratio of the chart. At a given common radius $r$, let
$$
 P(r)=\max_{a,t}(b+l),\qquad N(r)=\min_{a,t}(b-l),
$$
including both caps if different. These functions are continuous up to $r=0,1$. Indeed the inversion for $u$ is continuous on the compact domain and the limiting jets at the pole remove the apparent polar singularities. The physical relative log eigenvalues are $b\pm l-2\lambda(r^2)$. Consequently, for $0<\epsilon<1$, strict feasibility at this radius is exactly
$$
 d(r)<x(r)<u(r),\qquad
 d=\frac{\exp(P/2)}{\sqrt{1+\epsilon}},\quad
 u=\frac{\exp(N/2)}{\sqrt{1-\epsilon}},\quad x=e^{\lambda(r^2)}.
$$
A single scalar can work at that radius iff
$$
 \epsilon>\tanh\big((P-N)/2\big).
$$
Here $u(r)$ denotes only the upper bound. For the common pole and waist jets, the required endpoint values are automatically strictly inside these intervals. Without moment constraints, $\max_r \tanh((P-N)/2)$ is therefore the infimum of uniform strain over regular densities. The upper direction follows by smoothing a continuous interior selection while preserving endpoint jets, as shown below. Finite values at different angles cannot simply be paired at equal physical height. They must be taken at the **same material radius**.

## Two exact moments

Suppose $d<u$ everywhere, $d,u$ continuous and positive. Prescribe normalized area $A$ and length $L$. We require
$$
 \int_0^1 x\,dr=L,\qquad \int_0^1 r x^2\,dr=A .
$$
There exists an $x(r)=\exp(\lambda(r^2))$ strictly between the bounds, with all the prescribed finite jets from the disk construction and with both moments **exact**, if and only if
$$
 \int d<L<\int u,\qquad A_{\min}(L)< A < A_{\max}(L).
$$
The two tests on the right require only one-dimensional threshold operations.

1. Choose $c>0$ so that $x_-=\min(u,\max(d,c/r))$ has integral $L$, taking $x_-(0)=u(0)$. Set $A_{\min}=\int r x_-^2$. Such a $c$ exists by continuity and the limiting integrals. Pointwise $x_-$ minimizes $r x^2-2cx$ on the closed interval. Integration proves minimality and uniqueness almost everywhere for the fixed length. This optimizer hits the upper bound near zero.
2. Use the nonatomic measure $d\mu=(u-d)\,dr$, the score $s=r(u+d)$ and the mass $M=L-\int d$. Take $E$ of $\mu$-mass $M$ consisting of the largest scores, allowing an arbitrary subset of a tie level to obtain exact mass. Set $x_+=u$ on $E$, $d$ otherwise, and
$$
 A_{\max}=\int r d^2\,dr+\int_E s\,d\mu .
$$
Indeed $\theta=(x-d)/(u-d)$ belongs to $[0,1]$ and has $\int\theta\,d\mu=M$. By the secant inequality for the square,
$$
 \int r x^2\,dr\le \int r d^2\,dr+\int s\theta\,d\mu .
$$
For any threshold $\tau$ defining $E$, the integral of $(s-\tau)({\bf1}_E-\theta)$ is nonnegative against $\mu$. This proves the maximum formula and the bang-bang choice gives equality. A strict interior selection has strict secant inequality for positive $r$.

These facts prove necessity, including strictness. They also apply if the weight $u-d$ is very uneven.

## Sufficiency with regular endpoint data

The continuous interior reference $x_0=d+\gamma(u-d)$, $\gamma=(L-\int d)/\int(u-d)$, has exact length and a positive uniform margin. Mix each of $x_\pm$ with a small positive fraction of $x_0$. The two mixtures keep the exact length, acquire uniform margins, and still have areas on opposite sides of $A$. Approximate these bounded mixtures in $L^1$ by continuous functions and clip to $[d+\delta,u-\delta]$ with $\delta$ less than the margins. This preserves $L^1$ approximation. Boundedness makes the quadratic areas continuous under this approximation. Length errors can be made arbitrarily small at fixed margin.

Near $0$ and $1$, use fixed positive local models with the required endpoint data for $x$ in the variable $q=r^2$. They lie strictly between the envelopes on sufficiently short endpoint intervals by continuity. Blend each continuous approximation to these models using a continuous cutoff. This costs arbitrarily little in the two moments. Smooth in $q$ in the interior, with the models kept in smaller endpoint intervals. For instance one can uniformly approximate the continuous function of $\sqrt q$ by a polynomial in $q$ and use a smooth cutoff to the fixed models inside the overlap. All uniform perturbations can be made smaller than half of the remaining margin. Correct the small length error by a fixed smooth interior bump with unit integral in $dr$. The two regular functions now have exact length, the same endpoint models, positive margins, and areas strictly on the two desired sides. Along their convex segment the length and endpoint models are fixed and area is continuous. An intermediate point has exactly the desired area. Its logarithm in $q$ gives $\lambda$. The local model at the waist may be chosen so that $\log J$ is even in signed $\ell$, making the doubled metric smooth.

Thus at fixed physical charts the whole scalar comparison can be tested by two one-variable envelopes and two moment bounds. In the exact zero-error case the open test is replaced by the identities $P=N=2\lambda(r^2)$, the required endpoint regularity, and direct equality of the moments. The argument does not convert a small nonzero tolerance into an exact solution.
