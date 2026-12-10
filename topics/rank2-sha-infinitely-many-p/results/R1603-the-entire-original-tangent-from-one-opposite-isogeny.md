# R1603 — The entire original tangent from one opposite isogeny

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-complete-native-logarithmic-tangent-at-an-ordinary-prime-from-one-opposite-isogeny.md)。以下保留全部证明正文。

# The complete native logarithmic tangent at an ordinary prime from one opposite isogeny

Let $C=\sigma^d R$ be the original marked numerator on $E_1:y^2=x^3+1$, with $d=90$, $C(0)=0$, $D=d/\omega$ and $\omega=dz$ in the Néron additive parameter. Take a sufficiently large good ordinary study prime $p=\pi\bar\pi$ with $\pi$ inducing arithmetic Frobenius on the special fibre. Put $\phi=[\bar\pi]$ and $\kappa=\eta_{\pi,C}/\bar\pi$. Use the native tame-trivial tangent
$$
                M=\int_{\mathbf Z_p^\times}
                       \frac{\log\langle x\rangle}{\log(1+p)}
                                      \,d\nu_{\pi,C}(x).
$$
At the retained ordinary markings the original reference has unit mass, so the derivative of the bounded ratio differs from $M$ by a unit and the fixed sign of the generator convention.

For $P\in G=E_1[\bar\pi]\setminus\{O\}$ let
$$
    w_P=\sigma_{\bar\pi}(P)^d,\qquad
    B(P)=\frac{D^2\psi_\phi(P)}{2D\psi_\phi(P)},\qquad
    b(P)=\frac{\bar\pi B(P)^{1-p}-1}{p}.
$$
The theta value uses the actual opposite rigidification transported to the study completion. All these points are étale at the study place. Both $w_P$ and $B(P)$ are units there, and $b(P)$ is integral. Define fixed rational functions $H_k$ on the punctured elliptic curve by the derivatives
$$
 H_k(P)=\left.\frac{d^k}{dz^k}\right|_{z=0}
 \left(R(P+z)
         \exp\!\left(-d\int_0^z(z-v)x(P+v)\,dv\right)\right).
                                                                    \tag{1}
$$
In particular $H_0=R$, $H_1=DR$, and $H_2=D^2R-dxR$. The integrals in (1) specify formal Taylor coefficients. Each $H_k$ is independent of the prime. In terms of just this first opposite ray the full equality in the local field is
$$
 \boxed{\displaystyle
 M=\frac{\kappa}{\log(1+p)}\sum_{P\in G} w_P
   \left\{ -\frac{R(P)}{p-1}\log(1+p\,b(P))
           -\sum_{k\ge1}\frac{p^k H_k(P)}{k(dB(P))^k}\right\}.}      \tag{2}
$$
Only logarithms on $1+p\mathcal O$ occur. The finite sum is the unweighted Galois trace on the actual étale kernel, including all six rotations. For precision modulo $p^n$ in $M$ one may discard from either series all terms with $k-v_p(k)\ge n+1$. Thus the geometric point set is the same for every digit.

## The translated germ of each original cylinder

Use the Igusa period $\Omega$ characterized by the equality of formal exponential transforms $\int e^{xz}\,d\mu_{\pi,C}(x)=C(\Omega z)$. It is a unit in the completed unramified Igusa coefficient ring. For $u\ne0\bmod p$ let $P_u=Q'_{1,u}$ be its actual opposite point under the [Weyl transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). Write $C^{P}(z)$ for the translated germ at $P$ in the opposite sigma frame with additive Néron variable $z$. The whole cylinder germ satisfies
$$
         \int_{u+p\mathbf Z_p}e^{xz}\,d\mu_{\pi,C}(x)
                       =\kappa C^{P_u}(Wz),\qquad
                             W=\Omega\frac{\pi}{\bar\pi}
                                      =\frac{p\Omega}{\bar\pi^2}.    \tag{3}
$$
Here is the extension of the value identity to all derivatives. In (7) of the Weyl transform proof translate the complex variable by the same lattice period $\lambda$ that induces the Fourier character $u$. In each summand the quasi-period contributes exactly the constant character of (8) and a common exponential $\exp(d\bar\lambda z/A)$ times the common real Gaussian, with $A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$. On the right the lift of $P_u$ is $v'=(\pi/\bar\pi)\lambda$. It has the same norm as $\lambda$, and $\overline{v'}(\pi/\bar\pi)=\bar\lambda$. Removing the common exponential and Gaussian gives precisely the translated germ (6) at $v'$, with the already determined torsion phase (5). Fourier inversion on the connected ray gives the entire derivative identity in the additive parameter. Passing from that parameter to the exponential transform restores the factor $\Omega$ in (3).

For these opposite division points one has exactly
$$
       \zeta_{\bar\pi}(P)=-B(P)/p,\qquad
       C^P(z)=w_P e^{d\zeta_{\bar\pi}(P)z} R(P+z)
                      \exp\!\left(-d\int_0^z(z-v)x(P+v)\,dv\right).
                                                                    \tag{4}
$$
The first identity is the Laurent constant at a simple zero of $\psi_\phi$ in its division logarithm. The second follows by taking two logarithmic derivatives of sigma and using $\zeta'=-x$. It includes a zero of $R$ by multiplication. In particular the single-ray algebraic factors suffice for all Taylor coefficients. Also $w_P^p=(\bar\pi/D\psi_\phi(P))^d$ follows by differentiating the opposite sigma division identity at a simple kernel zero before transport. The rigidified value itself is in the unramified-at-study ray algebra by the descent in the Weyl transform proof.

## Choosing the center and removing its period

Put $a_{P_u}=Wd\zeta_{\bar\pi}(P_u)=-d\Omega B(P_u)/\bar\pi^2$. This unit satisfies
$$
                             a_{P_u}=u\bmod p.                        \tag{5}
$$
In fact the constant in the true cylinder germ is $\kappa s(P_u)$ with $s(P)=w_P R(P)$. Its first moment is congruent to $u\kappa s(P_u)$ modulo $p$ by the support of that cylinder. By (3)–(4) the first moment also equals $\kappa(a_{P_u}s(P_u)+W w_{P_u}DR(P_u))$. The second term vanishes modulo $p$. At least one $s(P_u)$ is a unit for $p-1>d$, by the degree of the original zero divisor and good étale reduction. For all $u$ the reduction of $B(P_u)$ is $u B(P_1)$ by the additive translation character of the division logarithm, proved in [the first-digit formula](../notes/2026-12-10-the-first-ordinary-logarithmic-digit-as-an-unweighted-trace-on-the-single-opposite-p-isogeny.md). This proves (5) for the entire grid.

On $u+p\mathbf Z_p$ the ratio $x/a_{P_u}$ belongs to $1+p\mathcal O$. The logarithm there is its uniformly convergent elementary series. By (3),
$$
 \int_{u+p\mathbf Z_p}(x/a_{P_u}-1)^k\,d\mu_{\pi,C}(x)
       =\kappa\left[(W a_{P_u}^{-1}\partial_z-1)^k C^{P_u}(z)\right]_{z=0}
       =\kappa w_{P_u}\left(\frac{-p}{dB(P_u)}\right)^k H_k(P_u).
                                                                    \tag{6}
$$
Indeed the scalar $W a_{P_u}^{-1}$ equals $-p/(dB(P_u))$, and applying the operator after removing the single exponential in (4) cancels its constant $-1$ exactly. The integral Hurwitz derivatives in (1) may also be checked directly. The first derivative of the logarithm of that exponential correction is zero, and each derivative of order $j\ge2$ is $-d D^{j-2}x(P)$. The product and exponential rules for derivatives have integer coefficients. All derivatives of $R$ and $x$ are regular away from the origin with integral coefficients at good primes. Hence every $H_k(P)$ is integral uniformly in $k$.

Use the unit logarithm, zero on Teichmüller factors in the unramified completion. On the given cylinder $\log\langle x\rangle=\log(a_{P_u})+\log(x/a_{P_u})$. For the first term in the whole sum, $a_P/B(P)$ is constant. The physical target mass gives the exact equality $\sum_{P\in G}w_PR(P)=0$, so the logarithm of that common scalar drops out. The same zero mass allows subtraction of $\log(\bar\pi)/(p-1)$ from every $\log B(P)$. Thus the center contribution is
$$
 \frac1{p-1}\sum_{P\in G} w_PR(P)\log(B(P)^{p-1}/\bar\pi)
                 =-\frac1{p-1}\sum_{P\in G}w_PR(P)\log(1+p b(P)).
$$
Here $B(P)^{p-1}/\bar\pi=1\bmod p$ on every point by Frobenius on the opposite étale line. Combining this identity with the alternating logarithm series and (6) gives (2). The individual terms have valuation at least $k-v_p(k)$ before division by $\log(1+p)$, proving the uniform cutoff.

For example for $p>3$ the next digit is given without any $p^2$-division point by
$$
 \begin{split}
 M/\kappa\equiv\sum_{P\in G}w_P\bigg(&R b-\frac{H_1}{dB}\\
 &+p\left\{R\left(\frac{3b}{2}-\frac{b^2}{2}\right)
              -\frac{H_1}{2dB}-\frac{H_2}{2d^2B^2}\right\}\bigg)
                       \pmod {p^2},
 \end{split}
$$
with every function evaluated at $P$. In particular reducing to the first digit recovers the trace with $b$, $DR$ and the original rigidification. Equation (2) expresses the full native zero condition as a concrete equality between a linear form in logarithms of algebraic units and a convergent series of traces of rational functions on the same first division scheme. Nonvanishing of either contribution separately does not decide equality.