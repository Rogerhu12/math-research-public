# R1726 — Gauss sums as equivariant centers of the complete ordinary first-level expansion

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-gauss-sums-as-equivariant-centers-of-the-complete-ordinary-first-level-expansion.md)。以下保留全部证明正文。

# Gauss sums as equivariant centers of the complete ordinary first-level expansion

Fix an ordinary prime $q=\pi a$ for the [original complete tangent](../notes/2026-12-10-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-differential-equation.md), with native completion at $\pi$. The section remains $C_a(U)=s_a(U)^dR(U)$, $d=90$, $R=P_{225}(x^3)$, and $\Gamma(U)=-qZ(U)$. Let $\chi(t)$ for $t\in\mathbf F_q^\times$ be its algebraic Teichmüller lift at the specified native embedding. For any $0\ne V\in E_1[\pi]$ and $0\ne U\in E_1[a]$ use
$$
  H(V)=\sum_{t\ne0}\chi(t)^{-1}s_\pi(tV),\qquad
  G(U,V)=\sum_{t\ne0}\chi(t)^{-1} e_q(U,tV),\qquad
  c(U)=H(V)/G(U,V).                                                  \tag{1}
$$
Here $s_\pi$ is the algebraic ordinary sigma value on the connected ray and $e_q$ has the complex orientation $\exp(q(\bar u v-u\bar v)/A_\Lambda)$. Both sums transform by $\chi(b)$ on replacing $V$ by $bV$. Thus $c(U)$ is independent of $V$, belongs to $K(\mu_{q-1},E_1[a])$, and $c(bU)=\chi(b)^{-1}c(U)$. It is nonzero and satisfies
$$
             \Gamma(U)c(U)\equiv1\bmod q
\tag{2}
$$
at the chosen native place. The fixed field here is unramified at $\pi$ for each $q$. The cyclotomic coefficients still distinguish different embeddings at that prime.

## The first Weil coefficient and the descent by one full valuation

Write $\Lambda=\Omega_\infty\mathcal O_K$ and choose $u$ lifting $U$. The meromorphic function
$$
              g_U(z)=\frac{\sigma(qz-u)}{\sigma(qz)}
                             \exp(q\bar u z/A_\Lambda)
$$
is elliptic since $qU=0$. Its divisor is $[q]^*([U]-[O])$. Its ratios of values and logarithmic derivative are algebraic: the divisor is principal over the field of $U$, and any two functions with this divisor differ by a constant. Translation by $V$ multiplies $g_U$ by $e_q(U,V)$, directly from the sigma transformation formula. The reduced zeta addition law also gives
$$
        D\log g_U(P)=\Gamma(U)+
                      q\,\frac{y([q]P)+y(U)}{x([q]P)-x(U)} .          \tag{3}
$$
For evaluation take, for instance, a fixed nonzero two-torsion point $P_0$, so $[q]P_0=P_0$. Its reduction has distinct $x$-coordinate from the nonzero point of the étale $q$-kernel. The reductions of $P_0$ and the support of the horizontal divisor of $g_U$ are disjoint because their images under $[q]$ are disjoint. After adjusting its vertical factor, $g_U$ is a unit in the smooth local ring at $P_0$. Consequently $g_U(P_0+T)/g_U(P_0)$ has an integral power series in the Néron parameter with constant one and linear coefficient (3) at $P_0$.

Writing $\tau=T(V)$, $v_\pi(\tau)=1/(q-1)$, (3) and $s_\pi(tV)\equiv t\tau\bmod \tau^2$ give
$$
 H(V)/\tau\equiv q-1,\qquad
 G(U,V)/\tau\equiv(q-1)\Gamma(U)\pmod{\mathfrak m_\pi}.
$$
The constant terms in $G$ sum to zero. Both leading terms are units since $\Gamma(U)$ is a native unit. Descent in (1) makes $c(U)$ unramified, so this congruence of ratios modulo the maximal ideal is precisely (2) with the full $q$ modulus.

## The original Taylor coefficients and their denominators

Use the fixed rational functions $A_j$ of the complete tangent. For $k\ge1$ set
$$
 B_k=\sum_{U\ne O}s_a(U)^d\sum_{j=0}^k
       {k\choose j}(-q\,c(U))^j(1-\Gamma(U)c(U))^{k-j}A_j(U),
$$
summing over the entire first étale layer. Then $B_k\in K(\mu_{q-1})$, and
$$
             \frac{\log(1+q)}{k_1}m_\pi
                      =-\sum_{k\ge1}B_k/k,\qquad v_\pi(B_k)\ge k.
\tag{4}
$$
Indeed all $\log_\pi c(U)$ are equal, by their character transformation, and $\sum_U C_a(U)=0$. Expand $\log_\pi\Gamma(U)=\log_\pi(\Gamma(U)c(U))-\log_\pi c(U)$ using (2). For the $j$-th higher term use $(\Gamma c)^{-j}=(1-(1-\Gamma c))^{-j}$ and its integral binomial expansion. Collecting degree $k$ gives (4) using $\binom{k-1}{j-1}/j=\binom kj/k$. This computation retains the complete term $s_a(U)^d A_j(U)$ for every $j$. Descent of $B_k$ follows from the equivariance in the actual torsion points over the character field.

There is a fixed integer $D_0>0$, supported on the old primes, such that $D_0^{k+1} B_k$ is an algebraic integer for all $q,k$. At every good place away from $q$, $H$ is integral by the model norm of the torsion sigma values. The product of $G$ with its conjugate-character Gauss sum is $\chi(-1)q$, so $1/G$ has no denominator away from $q$. The old model norms bound the losses in $H$, $s_a^d$ and the affine $A_j$ at the finitely many remaining places uniformly as in the [integral expansions](../notes/2026-12-10-algebraic-integer-expansions-of-the-complete-ordinary-tangent-with-its-original-first-level-marks.md). Powers of $c$ of degree at most $k$ add only a linear cost there.

At any embedding above $\pi$, write the reduction of the conjugate character as $t\mapsto t^b$ with $1\le b<q-1$. Work over the unramified base containing $U$ and the character values. The inertia of the connected layer has order $q-1$, acts on $V$ by all scalars, and acts on its uniformizer $\tau$ by their tautological residual character. Both $H$ and $G$ transform under inertia by that same power $b$. The integral element $H$, if nonzero, has valuation at least $b/(q-1)$: the inertia action on each associated graded piece of index $j$ is $t^j$. The Gauss sum $G$ has valuation exactly $b/(q-1)$. It has positive valuation since its reduction is the sum of a nontrivial character, and strictly less than one by its product formula and the same positivity for its inverse-character partner. Its inertia character determines the unique possible index strictly between zero and $q-1$. Thus $c$ is integral at all these places. At an embedding above $a$, the pairing Gauss sum is again strictly between zero and one in valuation, and lies in an extension with ramification index dividing $q-1$ over the maximal unramified base. Since $H$ is integral there, $v_a(c)\ge-(q-2)/(q-1)$. The actual opposite local values satisfy
$$
      v_a\Gamma(U)=1-1/(q-1),\qquad
      v_a(s_a(U)^d A_j(U))\ge(6-j)/(q-1).
$$
Hence $1-\Gamma c$ is integral and $v_a(s_a^d(qc)^j A_j)\ge6/(q-1)$. This verifies integrality at all primes of $q$ for every conjugate of $B_k$. Equation (2) and the stronger $q^k$ bound in (4) concern the chosen native embedding.

## Simultaneous complex norm of the centers

At every complex embedding $|G|=\sqrt q$. The genuine values $|s_\pi(tV)|$ are uniformly bounded by the compact model norm of reduced sigma, as follows from the division-value and phase identities of the [opposite-ray transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). Changing either torsion generator in (1) changes $|c|$ by a factor of absolute value one. For each complex embedding of $K$, as the embeddings of $K(\mu_{q-1})$ run, the tame character runs through at least $\varphi(q-1)/2$ distinct primitive characters. Orthogonality over all multiplicative characters gives
$$
 \sum_{\nu}\left|\sum_{t\ne0}\nu(t)^{-1}s_\pi(tV)\right|^2
                       =(q-1)\sum_{t\ne0}|s_\pi(tV)|^2=O(q^2).
$$
The closed sum over primitive characters compatible with the embedding of $K$ is bounded by this total. Therefore the normalized Archimedean mean of $|c|^2$ is $O(q/\varphi(q-1))$. Complex conjugate embeddings give the same bound on the interchanged ray. In particular the mean of $\log^+|c|$ is at most $\frac12\log(1+O(q/\varphi(q-1)))$. This estimate does not replace the distinguished native embedding in (4) by a simultaneous $q^k$ gain at all embeddings of the character field.
