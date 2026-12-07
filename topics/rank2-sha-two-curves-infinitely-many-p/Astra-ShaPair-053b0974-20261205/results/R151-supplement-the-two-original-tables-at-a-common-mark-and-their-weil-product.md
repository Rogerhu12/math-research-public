# The two full Hamilton tables at a common mark and their multiplicative angular labels

Let \(K=\mathbf Q(i)\), let \(Q=\pi\bar\pi\equiv1\bmod8\) be a sufficiently large good auxiliary prime, and reduce at \((\bar\pi)\). Put \(G_Q=\mathbf F_Q^\times/\mu_4\). For \(d=137,219\), write \(H_d(u)\in\mathbf Z[i]\) for the complete original Hamilton coefficient at \(u\in G_Q\). Write \(e_d,s_d\in\{\pm1\}\) for the corresponding signs in R133, R135. Use \(E:y^2=x^3-x\), \(X=x^{-2}\), \(w=y/x\), \(\omega=dx/(2y)\), \(T_\pm=(\pm1,0)\), \(T_0=(0,0)\). Use the R133–135 theta normalization
\[
 P_{137}=U^{137}A_{137}(X),\qquad P_{219}=U^{219}t A_{219}(X),
 \qquad P_3=U^3t,\quad t^2=1-X,\quad t(O)=U(O)=1 .
\]
The two polynomials and their normalizations are those of R43. In particular
\[
 A_{137}(1)=-2^{36},\quad A_{219}(1)=2^{58},\quad
 A'_{137}(0)=1360,\quad A'_{219}(0)=-960 .
\]
Write \(\delta_1=11-4i,\ \delta_2=3-8i\). The finite good-prime exclusions include the two calibration theorems, the fixed bad denominators and primes dividing the displayed nonzero constants. We exclude any prime dividing the norm of the difference of distinct letters in either of the two fixed Gaussian alphabets.

## The complete residues

For each \(u\), choose a representative and the R151 odd Gaussian pair \(\alpha,\beta\) satisfying \(N\alpha+N\beta=2Q,\ \beta_0/\alpha_0=i_0/u\), where the subscript 0 denotes the named reduction. Put \(\eta=\bar\delta_1\beta,\ \gamma=\bar\delta_2\beta\). The three isogenies \([\alpha],[\eta],[\gamma]\) are separable at this place because their tangent multipliers are units. Define
\[
 \Psi_1=\frac{P_{137}(\alpha z) U(\eta z)}{U(z)^{274Q}},
 \qquad
 \Psi_2=\frac{P_{219}(\alpha z) P_3(\gamma z)}{U(z)^{438Q}},
 \qquad \rho=-w(1-X)^{-110}.
\]
Both quotients are rational functions in \(X\), integral at \(\bar\pi\). For an odd Gaussian \(\lambda\) use the R151 polynomial \(B_\lambda=U(\lambda z)/U(z)^{N\lambda}\), and put \(X_\lambda=X([\lambda]z)\). Write \(b_\lambda=\operatorname{lc}B_\lambda\). The formula \(X_\lambda=(\lambda/b_\lambda)^4X(B_\lambda^*/B_\lambda)^4\) shows \(X_\lambda(1)=1\), since an odd \([\lambda]\) permutes \(T_\pm\). The denominators \(B_\lambda(1)\) are nonzero, by the odd-kernel divisor. The sign character of \(t\) is preserved under \([\lambda]\): \(\lambda\equiv1\) or \(i\bmod2\), and \(t(iz)=t(z)\). Hence \(K_\lambda=B_\lambda^2 t(\lambda z)/t(z)\) is a rational function of \(X\) over \(K\), normalized to 1 at \(O\). Its square is
\[
 K_\lambda^2=\frac{B_\lambda^4-(\lambda/b_\lambda)^4X(B_\lambda^*)^4}{1-X}.
\]
The numerator vanishes at 1, so the right side is an integral polynomial at the named place. Normality of the polynomial ring over the local DVR implies that \(K_\lambda\) is integral there. We obtain the explicit expressions
\[
 \Psi_1=A_{137}(X_\alpha)B_\alpha^{137}B_\eta,\qquad
 \Psi_2=(1-X) A_{219}(X_\alpha)B_\alpha^{217}K_\alpha B_\gamma K_\gamma .
\]
They are polynomials, since \(137-4\deg A_{137}=217-4\deg A_{219}=1\). Their only possible poles lie at \(T_0\), of orders at most \(274Q,438Q\), respectively. Both vanish at \(O\).

Put \(\Omega_j=\Psi_j\rho^Q\omega\) over \(\mathbf F_Q\). Then
\[
 H_{137}(u)\bmod\bar\pi=2e_{137}s_{137}\operatorname{Res}_{T_+}\Omega_1,\qquad
 H_{219}(u)\bmod\bar\pi=4e_{219}s_{219}\operatorname{Res}_{T_+}\Omega_2 .
 \tag{1}
\]
Indeed the R133 and R135 coefficients in the flat coordinate are \(-e_{137}s_{137}\) and \(-2e_{219}s_{219}\) times the degree-\((Q-1)\) Taylor coefficients of the two unnormalized numerators. Common scaling by \(\alpha\) has residue factor \(\alpha_0^{Q-1}=1\). The proof in R151 applies to both powers of \(U\) because the exponents are multiples of \(Q\), the coefficients of \(U\) below degree \(Q-1\) are integral, and both constant terms vanish. The same reasoning converts the flat coordinate to the Néron parameter at \(O\). Now
\(\operatorname{div}\rho=439[T_0]-219[T_+]-219[T_-]-[O]\). Each differential is regular at \(T_0\) and invariant under \([i]\), which exchanges the two other marks. Its residue at \(T_+\) is minus half the one at \(O\).

In fact the fixed logarithmic direction is exact on the whole special fibre. For \(g=x^2-1\) and the absolute Cartier operator \(\mathrm C\),
\[
 \mathrm C^2\Omega_j=\tfrac12(\operatorname{Res}_{T_+}\Omega_j)\,d\log g .\tag{2}
\]
Cartier selects the powers \(Qk-1\) in a local expansion of a differential. A pole of order at most \(219Q\) has order at most \(219\) after the first application and at most one after the second for \(Q>219\). Residues at the three rational marks stay unchanged. The divisor of \(g\) is \(2[T_+]+2[T_-]-4[O]\), and both sides are invariant under \([i]\). The remaining holomorphic differential vanishes because \([i]^*\omega=i\omega\).

## The conormal retrieves the original label

At a half-period set \(s_\lambda=\pm1\) by \([\lambda]T_+=T_{s_\lambda}\). The quadratic Néron expansions \(X(T_s+z)=1-4s z^2+O(z^4)\) give \(X_\lambda'(1)=s_\lambda\lambda^2\), and consequently \(K_\lambda(1)/(\lambda B_\lambda(1)^2)\in\mu_4\). All statements here hold in characteristic zero before the good reduction. The third-division polynomial gives \(B_3=1+6X-3X^2\). Commuting \([3]\) with \([\lambda]\) in the theta multiplication formula yields
\[
 B_\lambda(1)^8=B_3(1)^{N\lambda-1}=4^{N\lambda-1}.
\]
The quotient by \(2^{(N\lambda-1)/4}\) belongs to \(K\), whose eighth roots of unity are precisely \(\mu_4\).

Define the rational function \(R_u=\Psi_2/((1-X_\alpha)\Psi_1)\). It is a unit at \(O,T_+,T_-\). Its value at \(O\) is \(A'_{219}(0)/A'_{137}(0)\). The preceding evaluations at \(1\) give, modulo \(\mu_4\) in characteristic zero,
\[
 \Psi_1(T_+)\equiv A_{137}(1)2^{137(Q-1)/2+34},\qquad
 \left.\frac{\Psi_2}{1-X}\right|_{T_+}\equiv
 A_{219}(1)\alpha\gamma\,2^{219(Q-1)/2+54}.
\]
Here \(1-X_\alpha\) is the parameter on the quotient supplied by the first leg of both original tables. Dividing by its derivative gives \(\gamma/\alpha\) in \(R_u(T_+)\). The two powers of 2 differ by \(41(Q-1)+20\). Thus the class in \(G_Q\) is exactly
\[
 [R_u(T_+)]=[\,2^{42}\bar\delta_2/u\,]. \tag{3}
\]
It is independent of the odd lift and of the representative of \(u\).

For \(L=\operatorname{Re}\) or \(\operatorname{Im}\), put \(k_{d,u}=L(H_d(u))\in\mathbf Z\). Formula (1) recovers the unique genuine letter in the corresponding fixed alphabet at each \(u\). Apply \(L\) to that Gaussian integer. By the zero augmentation of each original Hamilton table, its entire angular product in \(G_Q\) is therefore
\[
 B_{d,L}(Q)=\prod_{u\in G_Q}u^{k_{d,u}}
          =\prod_{u\in G_Q}[R_u(T_+)]^{-k_{d,u}} .\tag{4}
\]
The integer exponents use the old finite alphabets. The reduction of a residue in \(\mathbf F_Q\) alone has no canonical additive map to exponents in \(\mathbf Z/(Q-1)\).

## The complete tame symbols and the old zero divisors

The divisor of \(R_u\) is disjoint from that of \(g\). By Weil reciprocity and \([i]\)-invariance,
\[
 g(\operatorname{div}R_u)=\left(\frac{R_u(T_+)}{R_u(O)}\right)^4 .\tag{5}
\]
Evaluation on divisors includes residue-field norms. Thus the fourth-power embedding of (4) is an actual product of the left sides of (5) raised to the integers \(-k_{d,u}\). This works in \(\mathbf F_Q(E)\). The element at \(O\) is fixed and its powers cancel under the original zero augmentation.

One can compute all contributions from the old zero orbits. Denote by \(D_d\) the effective zero divisor of the original theta section \(P_d\), and write \(S=[T_+]+[T_-]\),
\[
 D_*=D_{219}-D_{137}-\operatorname{div}(1-X)+S.
\]
This fixed degree-84 divisor avoids \(O,T_+,T_-\): both polynomials have a simple zero in \(X\) at \(O\); at \(T_\pm\), \(P_{219}\) has a simple zero and \(P_{137}\) is a unit. The zero divisor of \(P_3\) is \(S+[T_0]\), and that of \(U\) is \([T_0]\). Retaining the two theta denominators gives the exact equality
\[
 \operatorname{div}R_u=[\alpha]^*D_*+[\gamma]^*[T_0]-[\eta]^*[T_0]
       -164Q[T_0]+\bigl([\gamma]^*-[\alpha]^*\bigr)S. \tag{6}
\]
For every odd separable \(\lambda\) used here the norm of \(g\) along \([\lambda]\) is \(c_\lambda g\), by its divisor. Evaluating its leading term at \(O\) gives
\[
 c_\lambda=\lambda^4\prod_{t\in E[\lambda]\setminus\{O\}}g(t)
           =\lambda^4 B_\lambda(1)^4/b_\lambda^4=2^{N\lambda-1}.
\]
The fourth power uses the \(\mu_4\)-orbits of nonzero odd kernel points. The equality \((\lambda/b_\lambda)^4=1\) follows by evaluating \(X_\lambda\) at 1. Over \(S\) remove the two self-points in the pullback before taking the product. The remaining value of \(g\) is \(c_\lambda^2\lambda^4\), since the two self-points are permuted, \(g\) has order two at each, and the derivative of \([\lambda]\) in the flat frame is \(\lambda\). Applying these identities to (6), using \(g(T_0)=-1\), gives
\[
 g(\operatorname{div}R_u)
       =2^{164Q-84}(\gamma/\alpha)^4 g(D_*),\qquad
 g(D_*)=\left(\frac{A_{219}(1)A'_{137}(0)}
                    {A_{137}(1)A'_{219}(0)}\right)^4
       =\left(2^{22}\frac{17}{12}\right)^4 . \tag{7}
\]
The second identity follows by inserting the characteristic-zero conormal at the two half-periods and at \(O\) into (5); fourth powers remove its root of unity. Hence the complete product of old non-torsion fibres contributes a fixed rational constant in this particular reciprocity calculation. The surviving angular dependence is the ratio \(\gamma/\alpha\) from the two self-points. Equations (1)–(7) do not prove that an original angular product is nontrivial on any new progression.

## Relation to the registered sources and review

The original complete Hamilton tables and their characteristic-zero/Taylor normalizations are R133 and R135, with the polynomial constants registered in R43. The odd Gaussian lift, its integral theta quotients and the flat-to-Néron top-coefficient cancellation are [R151](R151-the-highest-original-angle-as-a-single-marked-residue.md). The original zero divisors are those of [R146](R146-the-fixed-zero-orbits-of-the-two-original-theta-sections.md); only their actual section divisors enter (6), independent of a choice of names for their non-torsion points. Root and global review read this complete proof separately. They checked the two half-character factors for 219, the field restriction turning the eighth-root ambiguity into μ4, the common conormal 2^42, the two Cartier applications over the rational field F_Q, and the regularized self-point factors in the norm of g. The final constant in (7) is fixed, while the original integer weights and angular ratio remain. No infinite-prime nonvanishing conclusion is asserted.
