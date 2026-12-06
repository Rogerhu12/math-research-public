# Optical head and complete finite complement elimination on the fixed R487 field

The full 54-, 74- and 98-row transmission matrices use physical Fourier cutoffs $M=24,34,46$ and the same first N46 field, clock, metric amplitude, two polar means, scalar parameters and amplitude anchor as [the normalized low Schur calculation](2026-12-06-e68bc6c3-R487-low-schur-normalized.md). There are 3104 time pieces in each case. Interior angular quadratures have 145, 161 and 193 points respectively. Each numerical polar tangent includes its $M$ nonconstant input modes plus six padding modes and 144 radial Volterra steps. The source takes the held finite C9 harmonic KW column. The field and flux chart over all 847 time panels are certified separately in [the continuous type proof](2026-12-06-e68bc6c3-R487-low-schur-type.md).

On the northern turn choose the stored base $H_{\rm out}$ with 64 odd sine terms as a coordinate. On the present field propagate its two labels separately with $c_\pm=(E\mp h)/D$, $h=\sqrt{-K}/W$. The observed northern root is $\tau=6.23093107582274$, the working cut $\tau=5.44979216741113$. A quadratic radial-time change regularizes the root in the 608-piece RK4 observation. With $\theta=\Phi(\alpha)$ the outgoing branch, retain the physical mean of $y$ and the complete real Fourier coefficients of
$$ F=\Phi' \left[(\pi+h y_\theta)/(2\sqrt h)\right]\circ\Phi .$$
Reflection gives the other branch. Scale these density coefficients (including their mean) by $\sqrt2/(1+9j^2)^{1/4}$ and retain all four border coordinates. The physical and label midpoint maps are evaluated in both directions on 512-grid circles. For synthesis, the cosine coefficient of $\pi$ is twice the integral of $\sqrt{h(\Phi)}F(\alpha)e_j(\Phi)$, with $e_j$ the normalized physical cosine. The sine coefficient of $y_\theta$ is twice the integral of $F(\alpha)s_j(\Phi)/\sqrt{h(\Phi)}$. This change of variable avoids differentiating a numerical ray map. Using a fixed boundary label makes no claim of exact conjugacy at this field.

Write $S=[Q_s,-Q_n]$ for the finite matching matrix, $P_s,P_n$ for the orthogonal projections onto its two actual finite column spaces, and $C=Q_s[I,0]S^{-1}$ for the projection onto the south along the north. Then
$$L=P_s-P_n,\qquad L^{-1}=C+C^\top-I.$$
In fact $P_sC=C$, $P_n C^\top=0$, $P_sC^\top=P_s$ and $P_n C=P_n-I+C$, the last equality following by applying $P_n$ to $(I-C)x$. For the optical head through $j=k$ let $U$ be the binary64 QR columns of its physical synthesis, $G=U^\top U$ and $R=U^\top L^{-1}U$. The compression $G^{-1/2}RG^{-1/2}$ to the orthonormal head is exactly the inverse of the effective Schur complement when $R$ is invertible. Equivalence with invertibility of the entire complementary block follows from block elimination or the identity
$$ T=L^{-1}-L^{-1}UR^{-1}U^\top L^{-1}. $$
Here $T$ vanishes on the head and restricts to the inverse complementary block since $LT$ is the identity modulo the head.

| Physical cutoff | Optical head | Real head / eliminated | Effective inverse upper | Effective norm upper | Complement inverse upper |
|---:|---:|---:|---:|---:|---:|
|24|6|18 / 36|28.8470|1.2388|142.746|
|34|6|18 / 56|28.8483|1.0534|1262.410|
|34|7|20 / 54|75.0479|1.0244|45.535|
|46|3|12 / 86|28.8477|1.0013|53.405|
|46|6|18 / 80|28.8485|1.1377|561.875|
|46|7|20 / 78|34.0972|1.0353|53.420|

The directed $2^{-160}$ audit works with binary64 dyadics as input. For each approximate $P$ first bound $\|S^{-1}-P\|\le\|P\|\|SP-I\|/(1-\|SP-I\|)$. This gives a true error for $X=Q_s[I,0]P+(Q_s[I,0]P)^\top-I$. Evaluate the interval product $U^\top X U$, add the error from $X$, and check the stored head trial with a second geometric-series inverse test. The Gram error $\|G-I\|$ is also bounded. For the complementary price evaluate $X-X U P_R U^\top X$ and propagate the certified errors of $X$ and $P_R$. Norms use $\|A\|_2\le[\operatorname{tr}((A^\top A)^{16})]^{1/32}$. These statements apply to the precise finite matrices and numerical label subspaces selected, with no assumption on the complementary row directions. [Selected receipts](2026-12-06-e68bc6c3-R487-low-schur-effective-receipt.json)

In the physical-cutoff 34-to-46 comparison the numerical effective inverse changes by .00054 at optical $k=1$, .00838 at $k=3$, 2.50 at $k=6$, and 40.84 at $k=7$ in normalized spectral norm. At $M=34$ the weakest seam direction has about 60% of its tested optical energy in $j=7$. At $M=46$ its largest components are at $j=28,29,16,18$. The table identifies the finite effect of moving $j=7$ across the split but does not prove a persistent infinite-dimensional resonance. The intervening physical buffer, true high return, continuous transport, and full KW pairing remain open here.