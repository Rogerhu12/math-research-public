# R1822 — A self-dual integral Fourier law and equal denominators at both primes in the entire CM tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-self-dual-integral-fourier-law-and-equal-denominators-at-both-primes-in-the-entire-cm-tower.md)。以下保留全部证明正文。

# A self-dual integral Fourier law and equal denominators at both primes in the entire CM tower

Use $E=E_{225}$, $f=90$, $G=B\circ w$ of [the fixed difference equation](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md). Take **any** sufficiently large split prime $q$, the arithmetic CM generators $\lambda=\psi(\mathfrak q)$, $\rho=\bar\lambda$, and a topological generator $a$ of $\mathcal O_{K,\mathfrak q}^\times/\mu_6$. The old finite character is $t=\bar\epsilon$. For $d\ge0$ write $H^{[d]}_{\lambda,a}$ for the unique solution of
$$
               ([a]^*-1)^d H^{[d]}_{\lambda,a}=G
$$
with value zero at the origin and zero sum on every primitive shell of the $\lambda$-tower, invariant under rotations. For $d=0$ this is $G$. The existence proof and distribution of [the trace-normalized inverse](../notes/2026-12-11-one-trace-normalized-third-inverse-in-the-full-integral-tower-of-every-sifted-conductor.md) apply word for word. Write $H^{[d]}_{\lambda,a,n}(w)$ for the polynomial representative on $E[\lambda^n]$, including zero, of degree less than $1+(q^n-1)/6$.

For **every** $n,d$ the minimum of the valuations of the coefficients of this polynomial at $\mathfrak q$ is the same as at $\bar{\mathfrak q}$, also when the minimum is positive. There is no assumption on the size of the usual primary. The assertion concerns the full integral interpolation polynomials, with all imprimitive shells and the connected fibre at the origin.

## The transposition with all lower levels

Use $\delta=\sqrt{-3}$ with positive imaginary part, $\mathbf e(y)=\exp(2\pi i\operatorname{Tr}_{K/\mathbf Q}(y/\delta))$. Write $\Lambda=\lambda^n$, $Q=q^n$. Then
$$
 \frac1Q\sum_{b\bmod\Lambda}\mathbf e(bx/\Lambda)
                 H^{[d]}_{\lambda,a}(b\Omega/\Lambda)
 =
 \frac{(-1)^d}{\bar\Lambda}\,
       H^{[d]}_{\rho,\bar a}
            \left(\frac{[f^{-1}\bar a^{\,d}\bar x]\Omega}{\bar\Lambda}\right).
                                                                    \tag{1}
$$
Here $f^{-1}$ is taken in the target residue ring. We include the normalization of the transposition because denominators at the connected place depend on the factor $1/Q$. Compare the [one-sided primitive functional equation](../notes/2026-12-10-the-one-sided-functional-equation-and-a-rational-polynomial-for-the-whole-marked-primary-orbit.md) and [the Fourier boundary calculation](../notes/2026-12-09-the-exact-native-fourier-boundary-value-and-its-common-cm-distribution-on-shrinking-spectral-intervals.md).

First take $d=0$ and a multiplicative character $\theta$ of conductor $\Lambda$, trivial on $\mu_6$. Put $\tau_\Lambda(\theta)=\sum_{x\bmod\Lambda}\theta(x)\mathbf e(x/\Lambda)$, with zero at nonunits. The old marking gives
$$
       \sum_{b\bmod\Lambda}\theta(b)G(b\Omega/\Lambda)
        =\frac{6\Lambda}{\Omega\,\theta(f)}
                          L(\bar\psi\theta,1),                     \tag{2}
$$
by residue grouping, since $t(\lambda)=1$. The primitive functional equation is
$$
 L(\bar\psi\theta^{-1},1)
       =\theta^{-1}(f)\frac{\tau_\Lambda(\theta^{-1})}{\Lambda}
                                  L(\psi\theta,1).
                                                                    \tag{3}
$$
For a check at arbitrary exponent, let $c=f\Lambda$ and $u=t\theta^{-1}$. The completed central functional equation for the sum over nonzero $z\in\mathcal O_K$ with summand $u(z)\bar z/|z|^2$ has factor $-\tau_c(u)/c$. Indeed Poisson summation by classes modulo $c$ on $\bar z\exp(-2\pi t_0|z|^2/(\sqrt3|c|))$ gives the theta sum with $\bar u(y)y$ at $1/t_0$, times $-\tau_c(u)/(ct_0^2)$. In real coordinates the dual phase is $\mathbf e(-zy/c)$, the covolume is $\sqrt3 |c|^2/2$, and differentiation of the Gaussian contributes $-y|c|/(ct_0)$. Mellin integration at the center gives the stated factor. The old factor $-\tau_f(t)/f$ is the untwisted positive sign, and CRT contributes $t(\Lambda)\theta^{-1}(f)$ besides the two Gauss sums. This proves (3). Conjugating the ideals gives $L(\psi\theta,1)=L(\bar\psi\theta^c,1)$ with $\theta^c(y)=\theta(\bar y)$ at the conjugate modulus.

Pair the left side of (1) with $\theta(x)$ on its unit indices. The Gauss transform gives $\tau_\Lambda(\theta)/Q$ times (2) with $\theta^{-1}$. By (3) and $\tau_\Lambda(\theta)\tau_\Lambda(\theta^{-1})=Q$ this equals $6 L(\bar\psi\theta^c,1)/\Omega$. The right side gives exactly this by (2) with the opposite marking and the change of indices $x\mapsto f^{-1}\bar x$. Both arrays are rotation invariant.

For the other characters, the two arrays push forward under $x\bmod\lambda^{n-1}$ to the preceding arrays. On the left this is additive orthogonality and on the right it is the $\rho$ distribution. For $n>1$ the pushforward of the unit part therefore determines every imprimitive character there. The value of the left array at $\lambda x'$ is $\rho^{-1}$ times the preceding array at $x'$, by the distribution on the $b$-variable. The same holds on the right. At level zero the value is zero and the sum over all $x$ at each level is zero on both sides, by $G(0)=0$ and distribution. These facts supply the trivial character at level one and all nonunit indices. This proves the initial identity on the full kernel.

The transform intertwines $[a]^*$ on the source with $[\bar a^{-1}]^*$ on the target. It carries the kernel of the average of the cyclic action to the corresponding kernel. These kernels in characteristic zero are exactly the subspaces of zero sum separately on each shell, including zero at the origin. On them
$$
        ([\bar a^{-1}]^*-1)^{-d}
                  =(-1)^d[\bar a^{\,d}]^*([\bar a]^*-1)^{-d}.
$$
This proves (1) with the stated sign and translation.

## Exact integral equality

At $\mathfrak q$, over the completed unramified integers $W$, choose a multiplicative formal coordinate identifying the connected kernel with $\mu_Q$. Its ring has integral basis $1,U,\ldots,U^{Q-1}$ where $U$ is the multiplicative coordinate with value one at the origin. The point $\Omega/\Lambda$ corresponds to a primitive $Q$th root. Since $\mathcal O_K/\Lambda\simeq\mathbf Z/Q$ and $\mathbf e(bx/\Lambda)$ is a perfect pairing, the left array of (1) is precisely the vector of coefficients in this basis up to permutation, by finite inversion in characteristic zero. Its minimum valuation therefore measures the integral order in the full connected ring. For invariant functions this is the same order as in the invariant subring, by the averaging idempotent. The monomial basis in $w$ of the full integral model in the trace-normalized calculation measures exactly this order.

At this same place $\bar\Lambda$ is a unit and $E[\rho^n]$ is étale. The minimum on the right is the order of $H^{[d]}_{\rho,\bar a,n}(w)$ in the integral polynomial basis, since its orbit evaluations are an integral isomorphism after unramified extension. Finally $G^c$ is a fixed unit times $G$. Indeed conjugation permutes the old marks by $b\mapsto(\bar\Omega/\Omega)\bar b$, where $\bar\Omega/\Omega\in\mu_6$, and $\overline{t(b)}=t(\bar b)$ by the rational model. By uniqueness the same conjugation exchanges the two normalized inverses up to that unit. This proves equality of the two minimum valuations of the original polynomial.

The result allows the integral interpolation obstruction to be read solely at the separated, étale side. Without the normalization in (1), equality of the valuations of the two sets of values would not determine the connected interpolation lattice.
