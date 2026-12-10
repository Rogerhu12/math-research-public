# The faithful energy of the actual division logarithms at every large ordinary prime

Let $p=\pi\bar\pi$ be an ordinary prime of $K=\mathbf Q(\sqrt{-3})$. At **every sufficiently large such prime**, and for either marking, the three numbers
$$
             1,\qquad\log_p(1+p),\qquad
             \sum_{P\in E_1[\bar\pi]\setminus\{O\}}s(P)
                              \log_p(B(P)^{p-1}/\bar\pi)
                                                                    \tag{1}
$$
are linearly independent over $\overline{\mathbf Q}$. The algebraic weights $s(P)$ come from the original degree-$90$ section for $E_{225}$ and $B(P)=D^2\psi_{\bar\pi}(P)/(2D\psi_{\bar\pi}(P))$. Thus the finite logarithmic component of the native tame-trivial tangent and every one of its normalized finite Hurwitz approximations are transcendental at each of these study primes. The [previous primitive-component proof](2026-12-10-a-transcendental-logarithmic-component-of-the-native-tangent-at-ordinary-primes.md) had required the prime divisors of $(p-1)/6$ to be large. Here the full additive Fourier transform on the actual opposite isogeny replaces that hypothesis.

## The norm of the faithful projection

Fix $\Lambda=\Omega\mathcal O_K$ for $E_1:y^2=x^3+1$, and write $T_{\mathbf C}=\mathbf C/\Lambda$. Let $A=(\mathcal O_K/\bar\pi)^\times/\mu_6$, $m=|A|=(p-1)/6$, $\rho_m=\varphi(m)/m$. Denote by $e_m$ the orthogonal rational idempotent for all faithful characters of $A$. On a rotation-invariant function on the ray $G=\bar\pi^{-1}\Lambda/\Lambda$, it acts by dilation of the variable. Normalize the squared norm on the full additive ray by $p^{-1}$ and use Haar probability on $T_{\mathbf C}$. Define
$$
   f(z)=\log|\zeta(z)-\bar z/A_\Lambda|,\qquad
   A_\Lambda=\operatorname{area}(\Lambda)/\pi_{\mathbf R}.
$$
Use $f_p$ for the restriction to $G$, assigning value zero at the origin. Then
$$
       \lim_{p\to\infty,\ p\ {\rm split}}
       \frac{\|e_m f_p\|_{2,G}^2}{\rho_m}
       =
       \int_{T_{\mathbf C}} \left|f-\int_{T_{\mathbf C}} f\right|^2>0 .
                                                                    \tag{2}
$$
Both numerator and denominator in (2) refer to the same finite cyclic multiplicative dilation action. The norm probes all points of the one ray, including all six rotations. The variance is positive since $f$ has a logarithmic pole at the origin.

To prove (2), let $L=\log\log p$ and $\eta=L^{-2}$. The singular set consists of the origin, the three nonzero two-division points, and the two nonzero $\sqrt{-3}$-division points. This is [Lin and Wang, Theorem 1.3, Lemma 2.3 and Example 2.6](https://arxiv.org/pdf/math/0608358). As in the preceding source, the logarithm has size $O(1+|\log r|)$ at distance $r$ from this set. By the isolated-zero real analytic Łojasiewicz inequality, away from its $\eta$-neighborhood the derivatives of orders at most four are bounded by $O(\eta^{-C_0})$ for some fixed $C_0$. Indeed the gradient and its derivatives before taking the logarithm are bounded near its zeros and it is bounded below by a fixed power of the distance. At the origin the Laurent expansion gives the bound directly.

Multiply $f$ by a smooth $\mu_6$-invariant cutoff which is zero within distance $\eta$ and one beyond $2\eta$; use the value zero at each singularity. The fourth derivatives of the resulting function $f_\eta$ are $O(\eta^{-C_1})$ for a fixed $C_1$. Its continuous $L^2$ error is $O(\eta(1+|\log\eta|))$. For the discrete error, the rotated homothetic lattice $\bar\pi^{-1}\Lambda$ has spacing $\asymp p^{-1/2}$, so a disk of radius $r$ contains $O(1+pr^2)$ sample points. The nonzero ray avoids all singularities by distance $\gg p^{-1/2}$ since multiplying the singularities by six gives zero and $p>3$. Summing dyadic annuli gives
$$
 \|(f_p-f_\eta|_G)\|_{2,G}^2
       \ll \eta^2(1+|\log\eta|)^2+(\log p)^3/p .
$$
The value assigned at the origin is consistent with the cutoff. In particular the error in norm is $o(\sqrt{\rho_m})$, by the elementary lower bound $\varphi(m)/m\gg1/\log\log(3m)$.

Form the trigonometric polynomial $F$ by retaining the Fourier series of $f_\eta$ on the disk $|n|\le R=L^{C_2}$ in the fixed dual lattice $\Lambda^*$. Integration by parts four times bounds the sup-norm error by $O(\eta^{-C_1} R^{-2})$. Choose the absolute $C_2$ large enough that this is $o(L^{-1/2})$. We obtain
$$
             \|F|_G-f_p\|_{2,G}=o(\sqrt{\rho_m}),\qquad
             \|F-f\|_{2,T_{\mathbf C}}=o(1).                            \tag{3}
$$
The disk cutoff preserves rotation invariance. The restriction of its frequencies to the additive ray is injective for large $p$, because the annihilator of the ray in $\Lambda^*$ is a homothety of norm $p$ with shortest length $\gg\sqrt p$. It follows that these distinct frequencies are orthonormal in the discrete norm.

Group nonzero frequencies into six-element rotation orbits. The normalized sum of their six characters is a unit vector. On the full nonzero dual ray the vectors of this kind form the usual orthonormal basis of a regular representation of $A$, permuted by dilation (up to common inversion). The zero frequency is killed by $e_m$. On the orbit basis the diagonal entries of this idempotent are $\rho_m$, and the entry between two distinct orbits divided by $\rho_m$ is
$$
                      \frac{\mu(o)}{\varphi(o)},                       \tag{4}
$$
where $o$ is the multiplicative order of their ratio in $A$. Indeed the orthogonal projector averages over the $\varphi(m)$ faithful characters after division by $m$. In a generator of $A$ this is the Ramanujan sum formula, also following by Möbius inversion on the divisors of $m$.

For frequencies of size $\le R$ in different rotation orbits one has $o\gg \log p/\log(2R)$. To verify it, identify the hexagonal trace-dual lattice with a fixed scalar multiple of $\mathcal O_K$. The annihilator corresponds to a prime ideal of norm $p$. If the order is $o$, then $a^o-\varepsilon b^o$ lies in that ideal for some $\varepsilon\in\mu_6$, where $a,b$ are the integral representatives of the two frequencies with $|a|,|b|\ll R$. This element is nonzero because the only roots of unity in $K$ are $\mu_6$ and the orbits are distinct. Its norm is at least $p$ and is bounded above by $4(CR)^{2o}$. This proves the order bound without any assumption on primitive roots. Since $\varphi(o)\gg\sqrt o$, the ratios (4) have absolute values $O(\sqrt{\log(2R)/\log p})$ off the diagonal.

Write $v$ for the vector of the nonconstant coefficients of $F$ in the normalized orbit basis. Its squared norm is $\|F-\int F\|_{2,T_{\mathbf C}}^2$ and $\|v\|_1^2\ll R^2\|v\|_2^2$. Therefore
$$
 \frac{\|e_m F|_G\|_{2,G}^2}{\rho_m}
   =\|v\|_2^2 + O\!\left(R^2\sqrt{\frac{\log(2R)}{\log p}}\|v\|_2^2\right).
$$
For the fixed choice of $C_2$ the error is $o(1)$. Orthogonal projection has norm at most one, so both estimates in (3) now give (2).

## Consequences for the native arithmetic component

On $G\setminus\{O\}$ the true division logarithm satisfies $B(P)=-p(\zeta(z)-\bar z/A_\Lambda)$. Consequently (2) proves that $e_m$ is nonzero on the archimedean logarithms of the multiplicative classes $t(P)=B(P)^{p-1}/\bar\pi$. The constant summand disappears, and the arbitrary value at $O$ also disappears, since $O$ is fixed. Nonzero at any one ray point suffices: full opposite-ray Galois action implies that the map $[a]\mapsto[t(aP_*)]$ from $\mathbf Q[A]$ is injective on its simple faithful summand. Adjoining $1+p$ keeps this injectivity. The earlier proof that the faithful component of $s(P)$ is nonzero used the primitive tame positive-sign average at every sufficiently large split prime; it made no roughness assumption. Applying the additive and multiplicative $p$-adic analytic subgroup theorem as there gives (1).

The [doubling identities for the full centered Hurwitz series](2026-12-10-independent-changes-of-center-in-the-native-ordinary-hurwitz-series-under-doubling.md) likewise apply to every sufficiently large split prime. If $q=\operatorname{ord}_A(2)$, then $q\gg\log p$ by the norm bound just used with $a=2,b=1$. The first $\varphi(q)\gg\log p/\log\log p$ changes of center therefore give linearly independent differences of the genuine infinite Hurwitz series modulo $\overline{\mathbf Q}+\overline{\mathbf Q}\log_p(1+p)$. All these decompositions share one original tangent. The faithful energy and the independence theorem determine its finite logarithmic component; the value of its full difference from the infinite Hurwitz sum remains open.
