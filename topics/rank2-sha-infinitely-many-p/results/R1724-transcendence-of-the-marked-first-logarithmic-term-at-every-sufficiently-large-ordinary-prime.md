# R1724 — Transcendence of the marked first logarithmic term at every sufficiently large ordinary prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-transcendence-of-the-marked-first-logarithmic-term-at-every-sufficiently-large-ordinary-prime.md)。以下保留全部证明正文。

# Transcendence of the marked first logarithmic term at every sufficiently large ordinary prime

For a split prime $q=\pi a$ of $K=\mathbf Q(\sqrt{-3})$, retain the opposite sigma marking $s_a$ on $E_1[a]$, where $E_1:y^2=x^3+1$. Write $C_a(U)=s_a(U)^{90}P_{225}(x(U)^3)$ for the actual original section. In the [complete ordinary tangent](../notes/2026-12-10-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-differential-equation.md), whose logarithm is taken at $\pi$, put
$$
 L_\pi=\sum_{U\in E_1[a]\setminus\{O\}}C_a(U)\log_\pi\Gamma(U),
 \qquad \Gamma(U)=-q Z(U),\qquad
 Z(U)=\zeta(z_U)-\bar z_U/A_\Lambda .
\tag{1}
$$
For **every sufficiently large split prime**, $L_\pi$ is transcendental over $\overline{\mathbf Q}$. This holds for the original untwisted sum on both ordinary rays. In particular no finite truncation of the higher-derivative terms can cancel (1). The proof detects the same faithful tame character in two different algebraic objects at the opposite completion, then reads the original logarithms at the native completion.

## The opposite-place computation on the actual division readings

Set $N=(q-1)/6$ and $G=\mathbf F_q^\times/\mu_6$. The full Galois action over $K$ on $E_1[a]$ is $\mathbf F_q^\times$. Indeed, at $a$ the connected height-one formal kernel has a nonzero parameter of valuation $1/(q-1)$, which forces ramification degree at least $q-1$. The CM action bounds the degree of $K(E_1[a])/K$ by this same number. Fix $0\ne U_0\in E_1[a]$ and let
$$
 \Phi:\mathbf Q[G]\longrightarrow
        K(E_1[a])^\times\otimes_{\mathbf Z}\mathbf Q,\qquad
 [g]\longmapsto [\Gamma(gU_0)] .
$$
The brackets in the target indicate the class in the rationalized multiplicative group. The division-jet formula makes $\Gamma(U)$ algebraic in $K(U)$ and equivariant. A sixth root of unity rotates $\Gamma$ by a sixth root of unity, so the image factors through $G$ and is a rational representation of $G$.

For each prime $r\mid N$ let $P_r$ be the rational group-ring average over the unique subgroup of order $r$ and put
$$
                  e_N=\prod_{r\mid N}(1-P_r).
\tag{2}
$$
In the cyclic group algebra, $e_N\mathbf Q[G]\simeq\mathbf Q(\zeta_N)$ is the simple summand of all characters of exact order $N$. We show that $\Phi$ is injective on this entire summand.

To do this use the completion at $a$, where $U_0$ belongs to the formal group. Let $T=-x/y$ be its Néron parameter and put $T_0=T(U_0)$. The genuine ordinary sigma has $s_a(T)/T\in\mathcal O_a[[T]]^\times$ with constant one. Its invariant logarithmic derivative $\mathcal Z_a=D\log s_a$ is an integral Laurent series with initial term $1/T$. On the nonzero connected torsion points it agrees with the algebraic value $Z(U)$. In detail, choose a CM multiplier $b=\pi^j$ fixing the chosen $a$-division group and use the identity
$$
            (b-Nb)\mathcal Z_a(U)=(D\log\psi_b)(U)
                                  =(b-Nb) Z(U).
$$
The second equality uses the reduced complex quasi-period at the same marked point. The first follows by differentiating the true multiplication formula for the ordinary sigma. The same normalization has no quadratic correction, since it is equivariant under the order-three CM rotation. These are the division and rigidification identities for the [opposite-ray Fourier transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md).

The formal series
$$
               h(T)=2\,\mathcal Z_a([2]T)/\mathcal Z_a(T)
$$
is integral with constant one, since $[2]T/T$ is a unit. Its leading nonconstant coefficient is fixed and nonzero. In the additive coordinate $z=T+O(T^2)$ one has $x=z^{-2}-z^4/7+O(z^{10})$ and $\zeta=1/z+z^5/35+O(z^{11})$, by the elliptic equation and $\zeta'=-x$. Therefore
$$
             h(T)=1+\frac{2^6-1}{35}\,T^6+O(T^7)
                  =1+\frac95\,T^6+O(T^7).
\tag{3}
$$
Here all further coefficients in the Néron parameter are $a$-integral by the Laurent-series quotient above. This uses the additive coordinate only to compute the first coefficient.

For all large $q$ and every scalar $g$, $T(gU_0)/T_0\equiv g\bmod\mathfrak m_a$. Since $v_a(T_0^6)=6/(q-1)>1/(q-1)$, $\log_a(h(gU_0))$ has the same leading term as $h(gU_0)-1$. Indeed for $v(y)>1/(q-1)$ each $y^j/j$, $j>1$, has valuation strictly greater than $v(y)$. The ratio of readings is a unit and
$$
 \frac{1}{T_0^6}\log_a\frac{\Gamma(2gU_0)}{\Gamma(gU_0)}
               \equiv \frac95\, g^6\pmod{\mathfrak m_a},
\tag{4}
$$
because $\log_a 2\in q\mathbf Z_q$. Unit-order roots introduced by changing representatives have zero logarithm. The function $g\mapsto g^6$ is a faithful character of $G$ over the residue field. In (2) each $P_r$ has zero reduction on this vector and its denominator is a unit. Applying (2) to (4) leaves coefficient $9/5$ at the identity. Hence $\Phi(e_N([2]-[1]))\ne0$. Simplicity of the rational summand proves the asserted injection. In particular the complete orbit of true division readings has multiplicative rank at least $\varphi(N)$, and the native unit logarithms have at least this rational rank.

## The original marked sum and the entire finite part of the correction

Consider the algebraic vector $w=\sum_{g\in G}C_a(gU_0)[g]$. Its entries belong to $K(E_1[a])$ by the exact division-value descent of the opposite sigma. They are invariant under $\mu_6$ since the sigma factor has degree ninety and $x^3$ is invariant. At the same connected completion the fixed original section starts $35T^6+O(T^7)$ in an integral Néron expansion. Thus
$$
                C_a(gU_0)/T_0^6\equiv35g^6\pmod{\mathfrak m_a}.
\tag{5}
$$
The identity coefficient after applying $e_N$ to this vector is $35$ in the normalized reduction. In particular $e_N w\ne0$ over $\overline{\mathbf Q}$. The injection of $\Phi$ on the rational summand stays injective after extension of scalars, and complementary summands have complementary images by equivariance. It follows that $\Phi_{\overline{\mathbf Q}}(w)\ne0$.

At the native place over $\pi$, every $\Gamma(gU_0)$ is a unit. Choose a multiplicative basis up to rational powers and torsion of their finite group of generators. The logarithms of a basis are linearly independent over $\mathbf Q$ since the local logarithm has torsion kernel on algebraic numbers that are units at this place. By the $q$-adic analytic subgroup theorem these logarithms together with $1$ are linearly independent over $\overline{\mathbf Q}$. To see the inhomogeneous assertion, apply it to $(1,\alpha_1,\ldots,\alpha_b)$ on $\mathbf G_a\times\mathbf G_m^b$ for basis elements $\alpha_i$. This point is in the domain of the group logarithm and its cyclic group is Zariski dense: each projection is dense, and an additive group and a torus have no common positive-dimensional algebraic quotient. An algebraic linear relation among the logarithms and $1$ would put its logarithm in a proper algebraic hyperplane and a positive multiple of the point in a proper algebraic subgroup. Nonvanishing of $\Phi_{\overline{\mathbf Q}}(w)$ now shows that $L_\pi=6\sum_g C_a(gU_0)\log_\pi\Gamma(gU_0)$ is transcendental. [Brumer, On the units of algebraic number fields](https://doi.org/10.1112/S0025579300003703) and [Fuchs and Pham, The $p$-adic analytic subgroup theorem revisited](https://arxiv.org/abs/1502.00768)

For any additional tame character $\rho$ of $G$ for which $\bar\rho(g)g^6$ is faithful, the same argument applied to $\rho(g)C_a(gU_0)$ in (5) proves transcendence of its logarithmic term. Such characters number $\varphi(N)$, including the trivial character. More generally the preceding algebraic argument applies to every algebraic coefficient vector whose projection by (2) is nonzero.

Finally $\log_\pi Z(U)=\log_\pi\Gamma(U)$ in the native branch $\log_\pi q=0$. Every finite sum $\sum_U\sum_{1\le k\le M}s_a(U)^{90} A_k(U)/(k Z(U)^k)$ in the exact tangent formula is algebraic. Its difference from (1) is transcendental for every $M$ and every sufficiently large split $q$. The error in replacing the full correction by this finite sum tends to zero $q$-adically; a separate estimate or arithmetic description of this infinite sum is needed to deduce nonvanishing of the full original tangent.
