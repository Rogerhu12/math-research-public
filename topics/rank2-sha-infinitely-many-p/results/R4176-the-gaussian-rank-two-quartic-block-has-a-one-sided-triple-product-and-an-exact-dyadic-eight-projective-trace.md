# R4176 — The Gaussian rank-two quartic block has a one-sided triple product and an exact dyadic-eight projective trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-gaussian-rank-two-quartic-block-has-a-one-sided-triple-product-and-an-exact-dyadic-eight-projective-trace.md)。以下保留全部证明正文。

# The Gaussian rank-two quartic block has a one-sided triple product and an exact dyadic-eight projective trace

Write $E_d:y^2=x^3-dx$, $K=\mathbf Q(i)$ and $D=\psi_1$. The [previous Gaussian period calculation](../notes/2026-11-12-seventeen-quartic-family-and-primitive-blocks.md) separates the actual primitive quartic blocks at seventeen and identifies the rank-two $E_{17}$ and the rank-zero $E_{4913}$. The [fixed-support inventory](../notes/2026-11-13-fixed-2-17-quartic-twist-candidate-inventory.md) records the other dyadic types. Here the result is an actual triple-product realization of the two inverse blocks together, with a single physical projective-line character after the full tame trace and a dyadic displacement retaining its genuine local character.

## The order-eight half and the dyadic vector

Use the orientation of the earlier note, and choose the plus embedding $i=4\bmod17$. Write $\kappa$ for the quartic Kummer character of $17$ with $A=D\kappa$ belonging to $E_{17}$ and $C=D\kappa^{-1}$ to $E_{4913}$. Its dyadic component is trivial since $17$ is a fourth power in $\mathbf Q_2$. At seventeen its local character is a primitive quartic character $\xi$ on the ratio of the two residue coordinates. The oriented value in the earlier normalization is $\xi(3)=-i$, and reversing the marked embedding conjugates the formula. The dihedral character is trivial on rational ideles and hence is a character of
$$
 \operatorname{Pic}(\mathbf Z+17\mathbf Z[i])
    =(\mathbf F_{17}^\times\times\mathbf F_{17}^\times)/
                  (\mathbf F_{17}^{\times,\mathrm{diag}}\,\mu_4)
    =\mathbf F_{17}^\times/\{\pm1\}=C_8.
$$
Use class number one here. Let $\chi$ of order eight on $\mathbf F_{17}^\times$ satisfy $\chi^2=\xi$. Then $\chi(-1)=1$ and $\eta((a))=\chi(a_+/a_-)$ on ideals prime to $17$ defines a ring class character with $\eta^2=\kappa$, $\eta^c=\eta^{-1}$. On the ideal $(1+i)$ it has the exact value $\chi(i)=-1$, since $i=4=3^{12}\bmod17$. In particular unramified at two need not mean value one at its Frobenius.

Take $f$ the weight-two newform of $E_1$ and the two CM families induced by $\eta,\eta^{-1}$. The triple satisfies [Castella's (T)](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf): at seventeen $f$ is unramified, at two the inducing characters are unramified, and the modular nebentypes have product one. The two Artin root pairs are residual-distinguished at every sufficiently large split study prime with $\kappa(\mathfrak p)\ne1$. These primes have positive density. The rational base has conductor $32$ and cusp space of dimension one. Indeed $\Gamma_0(32)$ has index $48$, eight cusps and no elliptic points. On the crossed slice $W_1=0,W_2=T$ the square of the interpolation-normalized triple product is a nonzero constant times
$$
                     K_D(0)^2 K_A(\iota T) K_C(T),
            \qquad \iota T=(1+T)^{-1}-1,                                  \tag{1}
$$
up to simultaneously reversing the angular variable. In the notation of Proposition 3.3.1 the $(-+)$ character is $C$ and $(+-)$ is $A$, with opposite variables. Interchanging the labels $g,h$ reverses $T$ without changing the first-order test. The rank-zero centre ratios are $1/8$ for $32\mathrm a2$ and $4$ for $9248\mathrm f1$, by [Cremona's modular-symbol data](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allbsd/allbsd.00000-09999). Their Euler factors are nonzero. The two free generators on $9248\mathrm g1$ are $(-1,4)$ and $(-4,2)$. This is the fixed rank-two target of the earlier note.

Make the minimal reciprocal twists of the two Artin families by the rational character $\delta=\chi$ of conductor $17$ and its inverse. For principal generators prime to $17$ the resulting two finite parts are exactly
$$
  \eta((a))\chi(Na)=\xi(a_+),\qquad
  \eta^{-1}((b))\chi^{-1}(Nb)=\xi^{-1}(b_+).
$$
As primitive ideal characters these expressions extend across the unmarked prime over seventeen, and vanish on coefficients involving the marked prime. Both are trivial on the four global units. Changing the order-eight half by the quadratic character gives precisely the same primitive pair. Their full tensor and the ordinary weight-two filtration are unchanged. The dyadic local induction for the first form is the pair of characters $\rho,\rho\chi_{-4}$, with $\rho$ unramified and $\rho(2)=\xi(1+4)=\xi(5)$. This follows by pulling $\rho$ back by the local norm ($N(1+i)=2$). The second form has the inverse pair, with the same ramified quadratic. The exponents are $(5,2,2)$. At $17$ both primitive forms have principal-series exponent one and $f$ is spherical. Thus [Hsieh, Hypothesis 6.1, (3.3) and Definition 3.3](https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf) give $d_g=8,d_h=d_f=1$, with no type-II adjustment. Castella's Theorem 2.2.1 explicitly includes the case $4\mid\gcd(N_f,N_g,N_h)$ under (T). Its proof uses the same local integrals as Hsieh. The raw test uses $V_8g=8g(q^8)$, with the full inverse family on the other input. A multiplication of either theta series by a scalar depending only on an unspecified dyadic normalization would lose this identification.

## The actual finite sum

Take the self-dual critical branch whose twist on the $p$-unit coefficients of the second family at the central weights is trivial. In Hsieh's notation the weight-two $p$-branch character is trivial, and the weight-one branches each contribute $\omega^{-1}$ at $p$. Thus $\psi_1\psi_2\psi_3=\omega^{-2}$, and his $a=-1$ gives the stated choice. The variable part of that twist is trivial on the crossed slice. Write $t=(1+i)^3$, $Nt=8$, and define $w(x:y)=\xi(x/y)$ on nonaxis lines of $\mathbf P^1(\mathbf F_{17})$, zero on the two axes. For $k>0$ sum over Gaussian integers $a,b$ satisfying
$$
          8Na+Nb=17p^k,\qquad p\nmid Na\,Nb .
$$
The two rows of the matrix
$$
  \begin{pmatrix} t_+a_+&b_+\\-b_-&t_-a_-\end{pmatrix}
$$
span the same single line $L(a,b)$ modulo $17$, interpreting a zero row as imposing no condition. The determinant vanishes there and both rows cannot vanish, since the norm sum has valuation one at $17$. Put $[x]=\log_p(x)/\log_p(1+p)$ in the marked study embedding. With the unnormalized tame trace, the first angular coefficient of the full trace at Fourier index $p^k$ is
$$
      H'_{p^k}(0)=\frac{8\,\xi(t_+)^{-1}}{16}
                           \sum_{a,b} w(L(a,b))[a/b].                    \tag{2}
$$
To verify (2), realize the two primitive theta functions at $17$ by the hyperbolic Schwartz function $\xi(t_+)^{-1}w(\bar x)$ on the integral lattice of pairs $x=(t_+a_+,b_+), y=(t_-a_-,b_-)$. After partial Fourier transformation in $y$, the compact trace sums $w(u\bar x+v\bar z)$ over the projective line. The sum is zero on invertible pairs and equals $17w$ on nonzero rank-one pairs. On inverting the transform, a nonzero first row contributes its own line. At zero first row the product of reciprocal Gauss sums contributes the perpendicular to $17y$, since $\xi(-1)=1$. The calculation and the change of global lattice by a generator of the unmarked prime are detailed in [the split trace calculation](../notes/2026-12-14-a-cubic-character-of-one-projective-line-computes-the-full-tame-trace-in-the-rank-two-fermat-derivative.md); they use only nontriviality of the character and its value at $-1$. Rescaling the two generators by the same Gaussian generator of norm $17$ gives the displayed integral shell without changing $[a/b]$. At $p$ the second input is deleted on multiples of $p$ and the first norm is then automatically a unit. The variable at finite order is the character of $[a]-[b]$. Dividing by four independently on each Gaussian generator and retaining the factor $8$ from the old displacement proves (2).

For each $b_0\ge1$, take $R=b_0+4$, and let $\alpha,\beta$ be the unit and nonunit roots for $f$. The numerator of the native first derivative modulo $p^{b_0}$, up to the fixed nonzero central period and primitive normalization, is
$$
       H'_{p^{R+3}}-\beta H'_{p^{R+2}}-H'_{p^{R+1}}+\beta H'_{p^R}.
$$
Indeed the projector $U_p^R(U_p^2-1)(U_p-\beta)$ removes all forms new at $p$ and the other root on the one-dimensional tame space, exactly as in the [finite four-coefficient proof](../notes/2026-12-14-four-unprojected-fourier-coefficients-at-each-precision-give-the-original-first-derivatives-for-two-fixed-rank-two-fermat-cubics.md). Its denominator $\alpha^R(\alpha^2-1)(\alpha-\beta)$ is a unit after excluding $a_p(f)=\pm1$ for large $p$ (in fact $E_1$ has full rational two-torsion so those traces are impossible for odd $p$). Formula (2) includes the degenerate row and the ramified dyadic test. Nonvanishing at some depth for infinitely many of these $p$ would imply the assertion for the whole usual primary of $E_{17}$ by (1), ordinary CM control and its two independent rational points. The genuine inertia-three quartic phase would require an additional dyadic change of inducing characters, as in the [inert comparison](../notes/2026-12-14-an-inert-quartic-rank-two-test-with-two-rational-positive-centres-and-the-dyadic-obstruction-at-three.md).
