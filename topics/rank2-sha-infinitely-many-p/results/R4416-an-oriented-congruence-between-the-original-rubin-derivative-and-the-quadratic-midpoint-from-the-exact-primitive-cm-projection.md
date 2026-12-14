# R4416 — An oriented congruence between the original Rubin derivative and the quadratic midpoint from the exact primitive CM projection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-an-oriented-congruence-between-the-original-rubin-derivative-and-the-quadratic-midpoint-from-the-exact-primitive-cm-projection.md)。以下保留全部证明正文。

# An oriented congruence between the original Rubin derivative and the quadratic midpoint from the exact primitive CM projection

For the Fermat cubics $F_q:x^3+y^3=q$, $q=19,37$, use the original definite markings of the [global norm-one product](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md). Write $K=\mathbf Q(\omega)$, $\delta=\omega-\bar\omega$, and fix the reduction $\omega\mapsto7,10$ at the first prime over $19,37$, respectively. At every sufficiently large inert study prime $p$, put $s=p+1$, $h=s/2$. Let $\gamma$ be the positive wild generator in that product, and $U_{q,p}$ the integral, marked real first-orbit period of the [extreme comparison](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md). Then
$$
             \frac{\log_p\gamma}{p}B'_q(0)
                   \equiv -\frac{U_{q,p}}p\pmod p .                     \tag{1}
$$
In particular, at $\gamma=(1+p\delta)$ up to a unit-norm correction trivial modulo $p^2$ (equivalently $\log_p\gamma/p\equiv\delta$), the coefficient is $-1/\delta$ on the right when solving for $B'_q(0)$. For example, the exact norm-one generator $(1+p\delta/2)/(1-p\delta/2)$ has this normalization. This identifies the signs of the two readings and uses the entire usual primary implication of the original signed definite series.

The underlying identity is in characteristic zero. Let $f_s=\theta(D^{s+1})$ be the normalized CM newform of weight $s+2$, where $D$ is the conductor-$27$ character of the Fermat curve $F_1$. Write $e_{\rm CM}$ for its projector in level $27$. In the [integral angular difference](../notes/2026-12-14-one-integral-angular-cm-difference-at-level-twenty-seven-reads-the-signed-original-rubin-derivative-on-a-single-classical-cm-line.md), $J$ is zero outside $n\equiv1\bmod3$ and its other coefficients are the raw sums
$$
       \sum_{N\beta=qn}2\phi(\beta_3^{-1})\,e_q(\beta)
                     \frac{A^s-\bar A^s}{p\delta},\qquad \beta=A+BJ_0 ,
$$
where $J_0^2=-1$, the projective coordinate is the first coordinate divided by the second in the kernel of $\beta\bmod q$, and $e_q=(\xi(t)-\xi(t)^{-1})/\delta$. The value on either horizontal axis or the zero reduction is zero. Define a passive form $L^0$ by
$$
       a_n(L^0)=\frac1{12}\sum_{N\beta=n}\phi(\beta_3^{-1})A^s
                       \quad(n\equiv1\bmod3)
$$
and zero otherwise. Let $e_{\rm CM}L^0=c_0 f_s$, $e_{\rm CM}J=c_q f_s$. For the signed rational period $r_q(s)$ of the extreme comparison with kernel origin $t=1$ we have
$$
              c_q=\frac{144q^h}{p\delta^2}r_q(s)c_0,\qquad
              c_0\equiv\tfrac12\pmod p.                                  \tag{2}
$$
The common passive coefficient retains the Petersson or Brandt norm of the actual eigenvector. It is a unit independently of $q$.

## The old orientation and the vanishing extreme

Write $C_+,C_-$ for the ideal characters $\xi(a_+),\xi(a_-)$ on generators $a$, in the fixed reduction convention; units act trivially. Take $\eta=C_+/C_-$. By cubic reciprocity $\eta((a))=(q/a)_3$ on primary generators. Indeed $(a/\lambda)_3$ uses $\omega$ in the specified first component whereas $(a/\bar\lambda)_3$ uses its inverse in the rational residue field, and $q=\lambda\bar\lambda\equiv1\bmod9$. Arithmetic Frobenius thus acts on $\sqrt[3]q$ by $\eta$. In the model $y^2=x^3-432q^2$, the map $I:F_q\to F_1$ scales $(x,y)$ by $(q^{-2/3},q^{-1})$. It has $\sigma I=[\eta(\sigma)]I$ for the CM convention $[\omega](x,y)=(\omega x,y)$. Consequently its elliptic character is $D\eta^{-1}$. The central value with $D\eta^{-1}$ vanishes and the inverse-cubic value with $D\eta$ is nonzero, as in the extreme comparison. This calculation distinguishes the Kummer field of the relative twist from the full two-division field.

In the upper chart the actual slope is $t=-B_+/A_+$. Hence the weight $\xi(t)A^s$ has high character $C_+^{-1}$ on $A$ and low character $C_+$ on $B$. The full finite trace gives this same kernel color in the perpendicular lower chart; the finite Fourier transform interchanges the two residual coordinates there. This is the [two-chart computation](../notes/2026-12-14-a-cubic-character-of-one-projective-line-computes-the-full-tame-trace-in-the-rank-two-fermat-derivative.md) with the row character inverted to obtain the kernel character. The two low factors of the CM projection are $D$ and $D C_-^{-1}C_+=D\eta$. One can read them by conjugating the high input in the low archimedean pair and allowing both conjugates of the weight-one input. For $\xi(t)\bar A^s$ the low factors are $D$ and $D\eta^{-1}$. Equivalently these are the two extreme toric evaluations of the definite representation, as in (3) of the extreme comparison. The second evaluation vanishes in characteristic zero, and the first is the surviving one.

Moreover conjugating $A,B$ together induces $t\mapsto-1/t$ on the kernel, including the switch of charts. Indeed this conjugation on $\beta$ is $J_0\beta J_0^{-1}$ and $\xi(-1)=1$. The old $3$-scalar is unchanged. Thus the raw $\xi(t)A^s$ and $\xi(t)^{-1}\bar A^s$ sums coincide, as do the other two sums. All four sums are real after this symmetry. Taking the passive origin on the outgoing line $t=1$, the transport by $J_0$ changes it to $-1$, whose cubic phase is one. This is the physical real phase used to define $r_q(s)$ and $U_{q,p}$. In particular the two surviving terms have the same positive coefficient in expanding $(\xi-\xi^{-1})(A^s-\bar A^s)$.

## Recovering the absolute comparison from Hecke coefficients

For clarity one can extract the two projected coefficients using just the good Hecke algebra. In the class-number-one definite model let $\Gamma=\mathfrak O^\times$, of size $12$. At the real place use the two unit pure monomials of $\det^{-h}\operatorname{Sym}^s$, with diagonal matrix coefficients $A^s/(N\beta)^h$ and $\bar A^s/(N\beta)^h$. At $3$ tensor by the old toric vector with matrix coefficient $\phi$. The high local type differs from the old type by the unramified sign $\delta_h\circ{\rm nrd}$, which is one on the norms prime to $3$ in this calculation. Write $v$ for the tensor using the first extreme and $v_0$ for its $\Gamma$-average. The corresponding statements for the other extreme use its conjugate. Hermitian transposition of the entire model gives the same real coefficients.

For $(n,3q)=1$, write each $\beta$ of norm $qn$ as $l g$ with $Ng=q$, $Nl=n$, choosing one representative for each left-unit class of $g$. This is the factorization by the kernel at $q$ in the principal left-ideal model. In particular $l$ preserves that kernel. Dividing the raw sum over $l$ by twelve averages its left-unit frame and gives the good Brandt Hecke coefficient between $v_0$ and the $\Gamma$-average of the translate by $g$. The archimedean denominator removed from this sum is $(qn)^h$. In the passive sum it is $n^h$. Thus, upon projection onto the multiplicity-one CM eigenvector $b$, the coefficient of an active normalized input divided by its passive counterpart is $q^h$ times the ratio
$$
 \frac{\displaystyle\sum_{[g]}\xi(\ker g)
                     \langle b,\rho(g)v\rangle}
      {\langle b,v_0\rangle}.
$$
Here $\rho(g)$ uses the unitary archimedean normalization and the indicated old marking. This follows also by inserting the one-dimensional spectral projector into the Hecke matrix coefficient: the common left evaluation of $b$ and the norm of $b$ cancel. The factors $n^h$ restore exactly the classical good Hecke normalization. Taking $n\equiv1\bmod3$ is harmless: the sieve away from $3$ is the half-sum of the identity and the twist by $\chi_K$, and the target has this CM self-twist. No other primitive representation can enter the target under this sieve. Multiplicity one and the exact conductor $27$ of the target identify its Fourier coefficient scalar on the full level-$27$ new line from good indices, without using a factorization at $q\mid n$. The Fourier forms themselves have the full two-chart trace there.

In the displayed numerator the split outgoing directions number $q-1$ after omitting the axes. The proper ring class sum has $(q-1)/3$ terms. The right action of the old units modulo rational units identifies the three directions in each term. It preserves $\xi$ since the six units are cubes modulo $q$, and preserves the extreme since $6\mid s$. The denominator is the single passive class. Therefore the ratio equals $3r_q(s)$ for the surviving extreme and equals zero for the other. The passage from $L^0$ to a raw sum contributes $12$. The prefactor $2\phi$ supplies another $2$, and the two equal surviving terms supply another $2$. Division by $p\delta^2$ now yields the first identity (2).

The passive form is a genuine level-$27$ holomorphic form: use $3$ times the old product operator and the sieve at $3$ in the [holomorphic trace construction](../notes/2026-12-14-a-holomorphic-rankin-cohen-trace-at-level-twenty-seven-and-a-passive-calibration-of-two-on-its-ramified-hecke-block.md), here with bracket order zero and trivial finite characters. The weight-one Eisenstein theta includes its zero vector. At $p$, $A^s\equiv NA$. Interchanging the two coordinates preserves the passive old scalar, so
$$
          a_n(L^0)\equiv\tfrac12 n\,a_n(f_0)
                               \equiv\tfrac12 a_n(f_s)\pmod p .
$$
The passive mass divided by $12$ is the ordinary Brandt coefficient of the normalized level-$27$ weight-two form $f_0$. The last congruence follows on ideals from $D(\mathfrak a)^p\equiv\overline{D(\mathfrak a)}$. Both sides also vanish at the excluded old indices. The integral localized Fourier block of weight $p+3$ here has just the one CM line by the integral angular difference, or by the extreme coefficient calculation there. Projecting the congruence therefore proves the second part of (2).

## The signed digit

The extreme comparison gives $r_q(p+1)\equiv-(q/p)U_{q,p}\bmod p^2$. Euler's criterion gives $q^h\equiv q(q/p)\bmod p$. Equation (2) therefore reads
$$
                   c_q\equiv-\frac{72q}{\delta^2}\frac{U_{q,p}}p
                           =24q\frac{U_{q,p}}p\pmod p.                  \tag{3}
$$
On the same raw sum the integral angular difference gives $c_q\equiv(72q/\delta^2)(\log_p\gamma/p)B'_q(0)\bmod p$. Substitution gives (1). In particular the unit tests on the derivative and on the divided first-orbit value are the same. For the characteristic-zero assertion, the extreme formula squares $r_q(s)$ to a fixed nonzero multiple of $L_K(D^{2s+1}\eta^{-1},s+1)/L_K(D^{2s+1},s+1)$. The fixed multiplier uses $L_K(D\eta,1)/L_K(D,1)$, both known nonzero rank-zero values. The two high values are genuine central values. Apply R. Greenberg, *On the critical values of Hecke L-functions for imaginary quadratic fields*, Invent. Math. **79** (1985), 79–94, Theorem 1, pp. 79–80: among primitive algebraic Hecke characters of bounded finite conductor, the non-forced critical zeros form a finite set. Here $6\mid s$ and relative to $D\xi$, $\xi=1,\eta^{-1}$, the unitary weight change is $(D/\bar D)^s$. This is unramified at every finite place, equals one on the prime above $3$, and has inverse values at the two conjugate primes above $q$. Thus the local epsilon changes at $q$ cancel (equal conductor exponents); there is no change at $3$ or in the different and the archimedean sign ratio is $(-1)^s=1$. Both starting signs are $+1$, as verified for these two characters in [the fixed-conductor central-value comparison](../notes/2026-12-14-one-rational-sequence-of-central-value-ratios-converges-to-the-powers-of-the-original-fermat-orders-at-every-retained-prime.md). The characters have growing infinity type $(2s+1,0)$, so the finite exceptional set excludes only finitely many of our weights $s=p+1$. This proves $c_q\ne0$ for every remaining inert prime by (2). [Greenberg, Theorem 1](https://doi.org/10.1007/BF01388657). Equation (1) concerns its specified residue. An independent upper bound on its $p$-adic valuation for infinitely many primes would give the required conclusion for the entire usual primary.
