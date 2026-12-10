# Independent changes of center in the native ordinary Hurwitz series under doubling

Retain the primes, fixed degree-$90$ section and torsion marks of [the logarithmic component of the native tangent](2026-12-10-a-transcendental-logarithmic-component-of-the-native-tangent-at-ordinary-primes.md). Let $m=(p-1)/6$, $A=\mathbf F_p^\times/\mu_6$ and let $q$ be the order of $2$ in $A$. At the primes of that result, the actual native Hurwitz series can be centered on the same residue disks using the successive applications of the single fixed isogeny $[2]$. Write $U_j$ for the resulting full Hurwitz contribution at the $j$th center, with the sign and normalization below. The differences $U_j-U_0$, $1\le j\le\varphi(q)$, are linearly independent over $\overline{\mathbf Q}$ modulo the span of $1,\log_p(1+p)$. For $p$ in the exhibited family, $q\ge p^{1/13}$ and $\varphi(q)=(1-o(1))q$. Thus the conclusion also holds for any fixed number of consecutive doublings, at all sufficiently large primes of the family.

## The translations of the actual algebraic factors

Use the notation $B(P),w_P,s(P),t(P),H_k(P),\kappa$ of the preceding source and its [complete single-ray formula](2026-12-10-the-complete-native-logarithmic-tangent-at-an-ordinary-prime-from-one-opposite-isogeny.md). The physical weight has *every* faithful Mellin component over $\overline{\mathbf Q}$. Indeed the shifted-prime theorem there applies separately on each Galois orbit of the faithful characters over the fixed old coefficient field $F$ containing $K$. In each orbit at least one coefficient is nonzero. All $s(P)$ belong to $F(E[\bar\pi])$: the actual rigidification $\sigma_{\bar\pi}(P)$ belongs to $K(P)$ by the Bézout formulas in the [opposite-ray Weyl identity](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). For sufficiently large $p$ the field $F(\mu_m)$ is unramified over $K$ at $\bar\pi$, whereas $K(E[\bar\pi])/K$ is Galois of degree $p-1$ and totally ramified at $\bar\pi$. After unramified base change to $F$ it is still totally ramified of the same degree there. Hence $F(E[\bar\pi])$ and $F(\mu_m)$ are disjoint over $F$. Every automorphism on the roots of unity over $F$ extends fixing the actual theta values pointwise. This proves the assertion for every character in each orbit, with either reciprocity orientation.

Let $a_P=-d\Omega_\pi B(P)/\bar\pi^2$ be the original center for $P=P_u$ in the disk $u+p\mathbf Z_p$. For any positive integer $b$ prime to $p$, its replacement
$$
                  a_P^{(b)}=b^{-1}a_{[b]P}
$$
has the same reduction $u$. Multiplication by $b$ on the étale kernel is the ordinary scalar action. Write $z_P^{(b)}=bB(P)/B([b]P)-1\in p\mathcal O$ and $\lambda_P^{(b)}=-bp/(d B([b]P))$. The exact $k$th centered moment in that disk is
$$
 \int_{u+p\mathbf Z_p}\left(\frac{x}{a_P^{(b)}}-1\right)^k d\nu(x)
   =\kappa w_P\sum_{i=0}^k\binom{k}{i}
              (z_P^{(b)})^{k-i}(\lambda_P^{(b)})^iH_i(P).
                                                                    \tag{1}
$$
This follows by conjugating $(\lambda_P^{(b)}D-1)^k$ by the exponential of slope $-dB(P)/p$ in the actual translated germ. The constant after conjugation is exactly $z_P^{(b)}$. All quantities on the right are algebraic and each moment divided by $\kappa$ has valuation at least $k$. This proves convergence of the centered logarithmic series for every $b$.

Define $U^{(b)}$ as the sum over $k\ge1$ and all disks of the right side of (1), multiplied by $(-1)^k/(k\kappa)$. Thus $U^{(1)}$ is the genuine infinite Hurwitz sum with the positive sign of its definition in the preceding source, which occurs subtracted from the pure logarithm. The contribution of the new center is the same formula using $t([b]P)$ in place of $t(P)$: the scalar $1/b$ has logarithm independent of $P$ and $\sum_P s(P)=0$. The original integral consequently gives the exact identities
$$
 \frac{\log_p(1+p)}{\kappa} M
   = \frac1{p-1}\sum_P s(P)\log_p t([b]P)-U^{(b)},\qquad
 U^{(b)}-U^{(1)}
   = \frac1{p-1}\sum_P s(P)\log_p\frac{t([b]P)}{t(P)}.              \tag{2}
$$
In particular one has not replaced the measure by translated sections or changed its tame projection. No new fiber outside the first opposite isogeny occurs.

## Independence for consecutive iterations of one isogeny

Put $U_j=U^{(2^j)}$. Use the rational multiplicative map $T$ and the faithful idempotent $e$ of the preceding source, and write $s$ for its vector of weights on $A$. On $e\overline{\mathbf Q}[A]$ the coordinates of $s$ at all the faithful characters are nonzero, as proved above. Let $b_0$ be the residue class of $2$ in $A$. As $\chi$ ranges over these characters, $\chi(b_0)$ ranges over all primitive $q$th roots of unity, since the reduction map $(\mathbf Z/m)^\times\to(\mathbf Z/q)^\times$ is onto. A linear combination of the vectors $e([b_0]^j-1)s$, $1\le j\le\varphi(q)$, can vanish only if the polynomial $\sum_{j=1}^{\varphi(q)}c_j(X^j-1)$ vanishes on all those roots. It is then a scalar multiple of $\Phi_q(X)$, by its degree. Its value at $1$ is zero while $\Phi_q(1)\ne0$ for $q>1$. Therefore every $c_j$ is zero.

The faithful summand maps injectively under $T$, also after adjoining the invariant multiplicative generator $1+p$ and extending scalars to $\overline{\mathbf Q}$. The additive and multiplicative analytic subgroup argument in the preceding source preserves this independence after taking $p$-adic logarithms modulo the span of $1,\log_p(1+p)$. Equation (2) proves the assertion for the full convergent corrections, including the six equal rotations in each orbit. For $p>7$ the residue of $2$ does not lie in $\mu_6$ because $p$ does not divide $2^6-1$. The roughness condition on $m$ gives $q\ge p^{1/13}$ and $\varphi(q)/q\ge(1-p^{-1/13})^{13}$. The result concerns differences of full corrections to one and the same tangent. Their high rank is compatible with cancellation in the single center-invariant quantity $M$.
