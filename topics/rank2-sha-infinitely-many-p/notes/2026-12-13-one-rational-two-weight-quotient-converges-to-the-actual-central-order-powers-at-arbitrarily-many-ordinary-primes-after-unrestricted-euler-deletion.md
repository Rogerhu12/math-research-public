# One rational two-weight quotient converges to the actual central-order powers at arbitrarily many ordinary primes after unrestricted Euler deletion

Let $E:y^2=x^3+225$ and use two rational functions on this one curve: a fixed rational normalization $G_0$ of the original conductor-$90$ source and the [unit reference with one six-torsion orbit](2026-12-13-all-base-field-torsion-divisor-logarithmic-derivatives-vanish-at-the-old-origin-while-one-rational-six-torsion-trace-is-a-unit-reference-at-every-ordinary-prime.md),
$$
                     h=(x^3+900)/(x^3-1800).
$$
For each sufficiently large ordinary $p$ let $d_p$ be the order at $X=0$ of the genuine unit-restricted trivial tame series $C_p(X)$ of $G_0$, with $[1+p]=1+X$. This is a finite integer. The true rank-two bound gives $d_p\ge 2+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$.

Choose any nonempty finite set $\mathcal P$ of these primes; set $L=\prod_{p\in\mathcal P}p$, $D=\operatorname{lcm}(6,\{p-1:p\in\mathcal P\})$ and $r_b=DL^b$. There is a positive rational number $U_b(\mathcal T)$ made from derivatives on the two fixed rational functions and a finite set $\mathcal T$ of prime ideals of $\mathcal O_K$, $K=\mathbf Q(\sqrt{-3})$, stable under conjugation. For **arbitrary** such sets $\mathcal T_b$,
$$
                  \lim_{b\to\infty}U_b(\mathcal T_b)=L^{d_p}
                         \quad\hbox{in }\mathbf Q_p
                         \qquad (p\in\mathcal P).                     \tag{1}
$$
If $\mathcal T_b$ contains all prime ideals of norm $<Y_b$, $Y_b\ge3$, then
$$
               |U_b(\mathcal T_b)-1|
                 \ll \frac{Y_b^{-(r_b-1)/2}}{\log(2Y_b)}             \tag{2}
$$
in the real embedding, with an absolute implied constant for all sufficiently large $b$. One can take the $Y_b$ as large as desired. In particular the numbers of (1) use no auxiliary tame label, no choice of a coefficient embedding and no bound on the number or size of the deleted Euler factors. For all sufficiently large $b$ their reduced numerators have exact valuation $d_p$ at every $p\in\mathcal P$. When (2) holds their reduced denominators are prime to $\prod_{p\in\mathcal P}p$ and have size $\gg Y_b^{(r_b-1)/2}\log(2Y_b)$.

The [one-weight comparison](2026-12-13-both-sides-of-the-genuine-six-torsion-reference-quotient-have-only-polylogarithmic-archimedean-cost-while-its-marked-valuation-reads-the-entire-original-moment.md) and its [finite Euler deletion](2026-12-13-a-finite-euler-deletion-preserves-the-exact-native-denominator-and-makes-the-archimedean-height-of-the-primitive-reading-tend-to-zero.md) control the valuation of a particular moment and archimedean absolute values. Here the readout is its central order, through two consecutive weights; their local Euler corrections are congruent even when the individual corrections fail to be units.

## The rational number

The old modulus $d_H$ for $H=h,G_0$ is $\delta=2\sqrt{-3},f=90$, respectively. Use the actual primitive residue character $\alpha_H$ of its single old orbit, zero off the old units and with $\alpha_H(u)=u$ on $\mu_6$. For a multiple $r$ of six put
$$
 E_{H,r}(\mathcal T)=
   \prod_{\substack{\mathfrak l=(a)\in\mathcal T\\\mathfrak l\nmid d_H}}
                      (1-\alpha_H(a)a^{-r-1}).
$$
All factors are independent of the generator $a$ since $6\mid r$. Define, with $r=r_b$ and $s=r_{b+1}=Lr$,
$$
 U_b(\mathcal T)=
 \left(\frac{\delta}{f}\right)^{s-r}
 \frac{\partial^rh(O)\,\partial^s G_0(O)}
      {\partial^r G_0(O)\,\partial^s h(O)}
 \frac{E_{h,r}(\mathcal T)E_{G_0,s}(\mathcal T)}
      {E_{G_0,r}(\mathcal T)E_{h,s}(\mathcal T)} .                   \tag{3}
$$
The invariant differential is $dx/(2y)$. The four derivatives are rational; the even exponent on $\delta/f$ gives a rational factor. Both old characters satisfy $\alpha_H(\bar a)=\overline{\alpha_H(a)}$. For $h$ this follows from its identification with the inverse of the six-unit reduction isomorphism modulo $\delta$. Therefore conjugation-stability gives rationality for the corrections also.

For each row the original lattice expansion at $O$ gives $\partial^rH(O)$ as its fixed nonzero residue scalar times $6r!(d_H/\Omega)^{r+1}$ times
$$
                \mathscr E_{H,r}=
                 \prod_{\mathfrak l=(a)\nmid d_H}
                        (1-\alpha_H(a)a^{-r-1})^{-1} .
$$
This follows also by differentiating the translated completed zeta sums and grouping the six associates. All products converge absolutely for $r\ge6$. Thus none of the derivatives vanishes. All period, factorial and old-residue factors cancel in (3), including the exact power of $\delta/f$ displayed there. The result is $\mathscr E_{h,r}^{>\mathcal T}\mathscr E_{G_0,s}^{>\mathcal T}/(\mathscr E_{G_0,r}^{>\mathcal T}\mathscr E_{h,s}^{>\mathcal T})$, where the factors in $\mathcal T$ have been omitted. These real products are positive: conjugate prime ideals pair, while a self-conjugate ideal contributes a real factor with positive denominator. By dyadic summation and the elementary upper bound $O(x/\log(2x))$ for the number of prime ideals of norm $\le x$ in this quadratic field,
$$
      \sum_{N\mathfrak l\ge Y} (N\mathfrak l)^{-(r+1)/2}
            \ll Y^{-(r-1)/2}/\log(2Y),\qquad r\ge6.
$$
The constant is uniform in $r$ and the same estimate bounds the logarithmic tails. This proves (2).

## Exact base-field limit at the ordinary primes

Fix $p\in\mathcal P$, its marked factor $\pi$, and the corresponding integral multiplicative marking with differential unit $\iota$. Write $X_r=(1+p)^r-1$ and use the genuine Amice measures $\nu_H$. The formal moment identity is
$$
  \iota^{-r}\partial^rH(O)
       =\int_{\mathbf Z_p}x^r\,d\nu_H(x)
       =C_{H,p}(X_r)+O(p^r)
$$
because $p-1\mid r$ and the excluded nonunit moment is divisible by $p^r$. Here $C_{G_0,p}$ is the original series and $C_{h,p}(0)$ is a unit by the six-torsion reference (equivalently its unit first positive moment has the same reduction as its mass). All measures and series are bounded integral outside the fixed old set. In particular $C_{G_0,p}$ cannot vanish identically: for example its first positive integer unit moment is a nonvanishing connected Fourier derivative at the edge of absolute convergence as in the linked one-weight comparison. If $C_{G_0,p}=a_p'X^{d_p}(1+O_p(X))$, then $v_p(X_r)=1+v_p(D)+b$ and
$$
       \frac{C_{G_0,p}(X_s)}{C_{G_0,p}(X_r)}
             \longrightarrow L^{d_p},\qquad
       \frac{C_{h,p}(X_r)}{C_{h,p}(X_s)}\longrightarrow1 .
$$
Indeed $X_s=(1+X_r)^L-1$, so $X_s/X_r\to L$. The errors $O(p^r)$ in the full moments are negligible even relatively since the true valuations grow only linearly in $b$. The differential units cancel at each weight. Also $(\delta/f)^{s-r}\to1$ at $p$, since $s-r$ is a multiple of $p-1$ whose $p$-adic valuation tends to infinity. This proves (1) for the uncorrected rational number.

## Why arbitrary corrections preserve the limit

For an allowed prime ideal $(a)\ne(\pi)$ and a row for which its Euler factor is present, $a$ is a unit in the marked copy of $\mathbf Q_p$. Set $w=\omega(a)$, $z=a/w\in1+p\mathbf Z_p$, $u=\alpha_H(a)/w\in\mu_{p-1}$. The factor of weight $r$ becomes
$$
                         F_r=1-u z^{-(r+1)} ,
$$
since $p-1\mid r$. If $u\ne1$ the denominator $F_r$ is a unit, and $F_s/F_r\equiv1\bmod p^{b+1}$ because $v_p(s-r)\ge b$. When $u=1$ the nonunit factors must be compared **before** reduction. The number $z$ is different from one because $a$ is a nonunit global ideal generator. The elementary lifting formula for $z\in1+p\mathbf Z_p$ gives
$$
 v_p(F_s/F_r-1)
  =v_p(z^{s-r}-1)-v_p(z^{r+1}-1)
  =v_p(s-r)-v_p(r+1)\ \ge b
$$
for $b\ge1$. This comparison applies to the other CM prime over $p$ as well. If $(a)=(\pi)$ itself is deleted, both old factors occur. Their ratio at weight $r$ is
$$
 \frac{\pi^{r+1}-\alpha_h(\pi)}{\pi^{r+1}-\alpha_{G_0}(\pi)}
         \equiv\frac{\alpha_h(\pi)}{\alpha_{G_0}(\pi)}
                                          \pmod{\pi^{r+1}},
$$
and the same ratio at weight $s$ removes the displayed old scalar in their quotient. Thus the complete Euler correction in (3) belongs to $1+p^b\mathbf Z_p$ independently of the finite set $\mathcal T$. The argument works separately at each of the study primes, proving (1) with arbitrary deletion.

As $v_p(L)=1$, (1) gives the numerator and prime-to-study denominator assertions. For large $b$ the numerator and denominator are different because of any one of these marked valuations. The ordinary inequality $|n/d-1|\ge1/d$ for a reduced positive rational $n/d\ne1$ now combines with (2) to prove the stated lower bound. Thus arbitrarily precise real concentration here has a genuine external denominator cost. The formula gives a rational common readout of the central orders without by itself showing $d_p=2$ infinitely often.
