# The first transformed conductor function on E17 has order exactly five

Let $H_1(z)=\sum_A c_A Z(A)Z(z-A)$ and $g=H_0$ as in R1140. The $\mu_6$-character already gives $\operatorname{ord}_O H_1\ge5$. On the actual E17 curve with its primitive conductor one has
$$
 D^5 H_1(O)\ne0 .
$$
This establishes a characteristic-zero leading coefficient. The valuation of $T_p$ at the selected prime remains open.

Let $a_\Lambda=\operatorname{area}(\mathbb C/\Lambda)/\pi=\sqrt3|\Omega|^2/(2\pi)$. With $X=\wp$, the equianharmonic symmetry makes the holomorphic part $s_2$ of the quasiperiod map vanish. Thus $\partial_z Z=-X$. The completion in a translated Kronecker theta differs from the corresponding periodic coefficient by a factor $\exp(\bar z w/a_\Lambda)$; this has no effect on holomorphic derivatives at the centre. At $t=-A$, its $w^0,w^1$ coefficients as functions of $z$ at $\bar z=0$ are $Z(z+t)$ and $(Z(z+t)^2-X(z+t))/2$, respectively. This follows either from the sigma representation or by expanding the exponential of its logarithmic derivative in $w$ to second order.

Since $X''=6X^2,\ X'''=12XX',\ X^{(5)}=360X^2X'$, the Leibniz rule gives exactly
$$
 \partial_z^5\bigl((Z^2-X)/2\bigr)=Z\partial_z^5Z+\partial_z^6 Z/6.
$$
Indeed the three remaining terms contribute $60+60-180=-60$ times $X^2X'$, and $\partial_z^6Z=-360X^2X'$. Put $S_0=D^6g(O)$, $S_1=D^5 H_1(O)$. Oddness $Z(-A)=-Z(A)$, and Kenichi Bannai and Shinichi Kobayashi, *Algebraic theta functions and $p$-adic interpolation of Eisenstein–Kronecker numbers* (2010), Theorem 1.17, give
$$
 S_0/6!=\sum_A c_A e^*_{0,7}(-A,0),\qquad
 S_1/5!=\sum_A c_A\{e^*_{0,7}(-A,0)-a_\Lambda^{-1}e^*_{1,6}(-A,0)\}.
$$
The signs of the two coefficients in their theorem are both positive since $a+b-1=6$.

Write $c_{\alpha T}=C\theta(\alpha)$, $T=\Omega/f$, as in R1138. For $(a,b)=(0,7),(1,6)$ the series are absolutely convergent. Regrouping
$e^*_{a,b}(x,0)=\sum_{\lambda\in\Lambda}\overline{x+\lambda}^{\,a}/(x+\lambda)^b$
by ideals of $\mathcal O_K$ gives a common nonzero scalar times
$\overline{\Omega/f}^{\,a}(\Omega/f)^{-b}L_{\mathfrak f}(\bar\psi^7,b)$. The six unit associates agree since $\theta(u)=u$ and $a+b=7$; the common sign from $-A$ cancels in the ratio. Therefore the ratio of the absolute value of the subtracted term in $S_1/5!$ to that of the first term is
$$
 \frac{2\pi}{\sqrt3 N(\mathfrak f)}
 \left|\frac{L_{\mathfrak f}(\bar\psi^7,6)}
 {L_{\mathfrak f}(\bar\psi^7,7)}\right| .
$$
The modulus of $\bar\psi^7(\mathfrak q)$ equals $N\mathfrak q^{7/2}$. The numerator is at most $\zeta_K(5/2)$, and the reciprocal denominator at most $\zeta_K(7/2)$. Each is at most $\zeta(2)^2<4$. R1136 shows that the conductor is divisible by a prime above 17; as 17 is inert, its norm is at least 289. Consequently this displayed ratio is $<16\cdot2\pi/(\sqrt3\cdot289)<1$, proving strict nonvanishing.

In the archimedean nearest-shell expansion of the raw $T_p$ in (A) of R1140, this ensures at least one of the leading coefficients $h_{j,0}=[z^{6-j}]H_j$, $1\le j\le3$, is nonzero. Take the largest such $j$. At a nearest nonzero point $z=\Omega/\bar\pi$ (and its five unit rotates), after factoring $\ell(z)^{p-1}z^6$, that coefficient has size of order $p^j$ and dominates. Higher Taylor terms of each $H_k/z^{6-k}$ are $O(|z|^6)$; their largest contribution $O(p^3|z|^6)$ is bounded. The correction $zZ(z)=1+O(p^{-1})$ pertains individually to the finite outer powers of $Z^{-1}$ after the common $\ell(z)^{p-1}$ is factored; it gives at most a relative $O(p^{-1})$ for the leading polynomial. The remaining shell has $|Z|$ bounded by $(1/\sqrt3+o(1))\sqrt p/|\Omega|$, using the second lattice minimum and the bounded difference $Z(z)-1/z$ near zero. At each other point the fixed $H_k$ have at most polynomial growth in $p$: prime-to-$p$ poles are at bounded fixed denominator, and the complex distance from a pole to the $p$-isogeny kernel is at least a fixed constant times $p^{-1/2}$. The powers $Z^{p-1-k}$ suffice for exponential suppression even at zeros of $Z$. The six nearest terms agree exactly under $\mu_6$. Thus the actual compressed $T_p\in K$ is nonzero for all sufficiently large split primes. No transcendence input is needed.

**Sources.** Kenichi Bannai and Shinichi Kobayashi, *Algebraic theta functions and p-adic interpolation of Eisenstein–Kronecker numbers*, Duke Mathematical Journal 153 (2010), §1.4, Theorem 1.17. [Primary paper](https://arxiv.org/abs/math/0610163). The conductor residues and prime-order trace are those of [R1138](../results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md) and [R1140](../results/R1140-the-entire-original-fourth-digit-on-prime-order-torsion.md). The conductor support and nonzero coefficient at weight seven are proved in [R1136](../results/R1136-noncentral-hecke-values-force-superlinear-weighted-denominators.md).
