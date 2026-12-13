# Common ramification needed to lower the real quadratic conductor

Take two distinct actual nonsplit normalizer fields $K_1,K_2$ at any selected attained levels of a non-CM elliptic curve over $\mathbf Q$, at primes above 37. Write $P_i$ for the product at $K_i$, $D_i$ for the absolute discriminant, $U=\min(P_1,P_2)$, $D$ for the conductor of the product sign, and $M=\gcd(D_1,D_2)$.

**Theorem (proved).** For an absolute $C$, uniformly as $U\to\infty$,
$$
       \frac{\log D}{\log U}
       + C\frac{(\log M)\log\log U}{(\log U)^2}
                           \ge 8\sqrt e-o(1).                        \tag{1}
$$
In particular if $D\le U^{8\sqrt e-\epsilon}$ with fixed $\epsilon>0$, the common ramification is at least $\exp(c\epsilon(\log U)^2/\log\log U)$ for an absolute $c>0$ and sufficiently large $U$ depending on $\epsilon$. This quantifies the loss beyond the polynomial range in [the even conductor theorem](R2119-an-eight-root-e-conductor-gap-for-any-two-large-actual-fields.md). There is no additional height, denominator or cube-class hypothesis.

## 1. A gap starting at a positive exponent

Let $\psi$ be a nonprincipal primitive quadratic Dirichlet character, varying with $X\to\infty$ with conductor $D=X^{d+o(1)}$, $d$ finite. Let $0<a<2$. If
$$
                \sum_{\substack{X^v<q<X^w\\\psi(q)=-1}}\frac1q=o(1)
                  \quad(a<v<w<2)
$$
for all such fixed intervals of primes, then
$$
                             d\ge 8\sqrt e-C_0a                      \tag{2}
$$
for an absolute $C_0$. The signs at primes below $X^a$ are unrestricted. It suffices to prove (2) for sufficiently small $a$.

Use §§1–2 of [the negligible-mass Vinogradov lemma](R2119-the-burgess-vinogradov-bound-with-negligible-negative-prime-mass.md) through the transform formula. The argument up to Fourier inversion uses only the first moment at zero, with no support hypothesis there. In detail, after subsequence extraction the normalized Dirichlet measures converge in tempered distributions to $\mu$ supported on $[0,d/4]$, with
$$
     \widehat\mu(x)=\frac1{1+ix}
        \exp\left(-\int_{(0,\infty)}(e^{-ixt}-1)e^{-t}\,d\Delta(t)\right),
         \qquad 0\le d\Delta\le2\,dt/t .
$$
Here the support assertion uses Burgess cancellation above $d/4$, and the Euler product limit uses the vague limit $\Delta$ of the measures putting mass $2/q$ at $\log_X q$ for negative primes. The polynomial bound for the normalized transforms in that proof also holds without a gap, so the distributional limit is valid even if $\Delta$ has infinite mass at zero.

By hypothesis $\Delta$ splits into $\Delta_0$ on $(0,a]$ and $\Delta_1$ on $[2,\infty)$. Write $\rho$ for the inverse transform with only $\Delta_1$ retained. It has a globally bounded density, by expanding the exponential and convolving the exponential density with a signed measure of total variation at most $\exp(2m)$, where $m=\int e^{-t}\,d\Delta_1(t)\ll1$. For $0<t<4$ the density is
$$
                    \rho(t)=e^{m-t}(1-\Delta_1([2,t])).
$$
Consequently it is uniformly Lipschitz on $[5/2,15/4]$, and
$$
                \rho(t)\ge c_1(t_0-t),\qquad
                3\le t\le t_0=2\sqrt e ,
$$
for an absolute $c_1>0$, by $\Delta_1([2,t])\le 2\log(t/2)$.

Fix a nonnegative smooth function $\kappa$ of mass one supported in $[-1,1]$. Put $\kappa_a(t)=a^{-1}\kappa(t/a)$. We have
$$
   \mu*\kappa_a=\rho*(a^{-1}K(\cdot/a)),\qquad
   \widehat K(x)=\widehat\kappa(x)
    \exp\left(-\int(e^{-ixt/a}-1)e^{-t}\,d\Delta_0(t)\right).
$$
The functions $K$ belong to a bounded set in Schwartz space. Indeed the modulus of the exponential is $\ll (1+|x|)^4$ by integrating $2\min(2,|x|t/a)\,dt/t$ up to $a$. Every positive-order derivative of its exponent of order $j$ is bounded by $2/j$ using $(t/a)^j$. Multiplication by the fixed rapidly decreasing transform and Fourier inversion give the claim. In particular $\int K=1$ and $\int |yK(y)|\,dy\ll1$.

For $3\le t\le t_0$, the bound $|\rho(t-ay)-\rho(t)|\ll a|y|$ follows from the local Lipschitz and global density bounds, so
$$
                        (\mu*\kappa_a)(t)=\rho(t)+O(a).
$$
Taking $t=t_0-C_2 a$ with sufficiently large absolute $C_2$ and then $a$ small, the left hand side is nonzero. But its support ends at most at $d/4+a$. This proves (2).

## 2. Mixed signs

Pass to a sequence with $U\to\infty$ and
$$
      \log_U D\to d,\qquad
      \frac{(\log M)\log\log U}{(\log U)^2}\to\gamma .
$$
We may assume both limits are finite and $\gamma<4$, enlarging $C$ for the other cases. Since every prime above three ramified in just one field divides $D$, we have
$$
              \log D_i\le(\gamma+o(1))(\log U)^2/\log\log U .
$$

Fix $\gamma/2<a<v<w<2$. For each $K_i$ the reciprocal mass of split trace-zero primes in $(U^v,U^w)$ is $o(1)$. Indeed apply [the growing product estimate](R2119-split-trace-zero-sparsity-beyond-every-fixed-power-of-the-attained-level.md) with $X=U,N=P_i$, since $\log N/\log\log N\ge\log U/\log\log U$. Its condition on $\log\log N$ follows from [the enhanced product bound](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md) when the class number exceeds one. For class number one we may assume $P_i\le U^{13}$ since otherwise the set is empty by [the principal split-prime argument, §1](R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md).

The primes dividing $6D_1D_2$ have negligible mass by the displayed bound. Pole primes in the interval have negligible mass by $P_1P_2\mid q^2-1$ as in §2 of the even conductor theorem. At all remaining negative primes of the product sign, a degree-one good-model trace vanishes by divisibility by the negative product $\ge U>2\sqrt q$ or by potential supersingularity at a coefficient prime. One of the two fields splits. Thus the hypothesis of (2) holds with $X=U$ and the product sign. Taking $a\downarrow\gamma/2$ proves (1).
