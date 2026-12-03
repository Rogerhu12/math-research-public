# R7. The two original inert Kronecker blocks have a common residual cokernel of dimension four

**Proved intermediate result.** For the first $p^2$ positive-and-zero indices on both axes, concatenate the two augmented matrices $H_{137}=(h_{k,l,137})$ and $H_{219}=(h_{k,l,219})$ horizontally, with the common $k$-axis as target. At every sufficiently large inert prime its residual rank is $p^2-4$. After deleting the common row $k=0$, the genuine concatenation of the two positive-row arrays has rank $p^2-5$ and cokernel dimension exactly four. These four residual coordinates come from total degrees $0,1,2$ of the explicit ring in [R5](R5-inert-kronecker-block-and-its-exact-rank.md).

## The two quadratic tangent polynomials have no common linear factor

Write $\alpha=-2d(1+i)$ and $L_d(s)=L(\bar\psi_d^3,s)$. The diagonal evaluation and the same primary lattice decomposition at $k=0,l=2$, as in the [R5 signed diagonal supplement](R5-supplement-signed-diagonals-and-noncentral-congruences.md), give
$$
 h_{1,1,d}=-4\,\frac{\pi_{\mathbf R}\alpha^2}{\beta^3\bar\alpha}L_d(2),
 \qquad
 h_{0,2,d}=-8\,\frac{\alpha^3}{\beta^3} L_d(3).
$$
In the second formula one differentiates the actual $f_d$ twice, since $h_{0,l,d}$ means the augmented row; each simple zeta pole contributes $2(z-T)^{-3}$ after the two derivatives. Combining opposite marked classes gives the factor $-4$ and the same primary representatives as in the first formula. Thus
$$
 r_d=\frac{h_{1,1,d}}{h_{0,2,d}}
       =\frac{\pi_{\mathbf R}}{16d^2}\frac{L_d(2)}{L_d(3)}.
$$
The weight-four primitive CM theta series attached to $\bar\psi_d^3$ has level $N_d=32d^2$ and trivial nebentypus. Indeed the odd-power finite character has the same conductor $(1+i)^3d$ as $\psi_d$: the finite character at two has order dividing four, cubing it preserves its conductor, and the ramified odd characters are quadratic. The CM theta-series level is $|\operatorname{disc}\mathbf Q(i)|$ times the conductor norm. On rational ideals prime to the conductor the unitarized character has finite restriction $\chi_{-4}$, unchanged on cubing, which cancels the quadratic nebentypus of the CM extension. Equivalently $(n)$ has odd primary generator $\chi_{-4}(n)n$ and $\chi_d(Nn)=\chi_d(n^2)=1$. The Hecke series of the form is $L_d(s)$ by the classical primitive CM theta-series construction; conjugating all ideals does not change the real coefficients. The conductor and the original primary marking are also verified in [R3, Exact weight](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md).

For $\Lambda_d(s)=(\sqrt{N_d}/(2\pi_{\mathbf R}))^s\Gamma(s)L_d(s)$ one therefore has
$$
        \sqrt8\,d\, r_d=\frac{\Lambda_d(2)}{\Lambda_d(3)} .
$$
The weight-four inequality of S. Jin, W. Ma, K. Ono and K. Soundararajan, *Riemann hypothesis for period polynomials of modular forms*, PNAS 113 (2016), 2603–2608, Lemma 2.1, gives $0\le\Lambda_d(2)\le\Lambda_d(3)$; the latter is positive by the Euler product. In fact equality is excluded already by R5: $r_d\in\mathbf Q(i)$ while $1/(\sqrt8\,d)\notin\mathbf Q(i)$. See the [paper, Lemma 2.1 and §3](https://arxiv.org/abs/1601.03114) or [published version](https://doi.org/10.1073/pnas.1600569113).

The quadratic initial form of $G_d$ from R5 is thus a nonzero scalar times
$$
          Q_d(X,Y)=Y^2+2r_dXY+\frac{X^2}{8d^2}.
$$
Its two slopes $Y/X$ are complex conjugates with equal modulus $1/(\sqrt8\,d)$. The moduli differ for $d=137,219$, so the two quadratics have no common complex projective zero. Their coefficients are fixed algebraic numbers. Outside the finitely many primes dividing denominators, leading coefficients or their nonzero resultant, they remain relatively prime over the algebraic closure of the residue field.

## The simultaneous residual block

R5 identifies the augmented matrices with multiplication by $G_{137},G_{219}$ in $T=\kappa[X,Y]/(X^p,Y^p)$, $\kappa=\overline{\mathbf F}_p$. The row scalings $a!\eta_p^i$ and the row permutation are common: the invariant derivation and its restricted $p$th power are those of the same $E_1$. Hence their *joint* image is exactly $J=(G_{137},G_{219})T$.

In $S=\kappa[[X,Y]]$ use the displayed representatives of $G_d$ and write $\mathfrak m=(X,Y)$. The four cubics $XQ_{137},YQ_{137},XQ_{219},YQ_{219}$ span all homogeneous cubics. A linear relation would give a linear syzygy between two relatively prime quadratics, which must be zero by divisibility. Since $\mathfrak m(G_{137},G_{219})\subset\mathfrak m^3$ and their degree-three initial forms span $\mathfrak m^3/\mathfrak m^4$, Nakayama gives $\mathfrak m(G_{137},G_{219})=\mathfrak m^3$. The quotient has dimensions $1,2,1$ in its first three degrees and zero afterwards. Indeed the two quadratics span a two-dimensional subspace of the three quadratics. Their $X^2$ coefficients differ while their $Y^2$ coefficients agree in the displayed normalization, so $1,X,Y,XY$ form an explicit basis (exclude primes at which those coefficients no longer differ). For $p\ge3$ passing to $T$ gives the same quotient. Thus $\dim T/J=4$.

As in R5, deleting the common artificial row corresponds to quotienting the target by $\kappa Y^{p-1}$. This time that line is contained in $J$, since $\mathfrak m^3\subset J$ and $p\ge5$. The rank drops by precisely one and the four-dimensional cokernel survives. Over the unramified integers this bounds the cokernel length of the genuine concatenation truncated modulo $p^h$ by $4h$ for every $h$; free summands, if any before truncation, cost $h$ each. This does not bound unrestricted finite or infinite elementary-divisor exponents.

The actual central entries $h_{j(p+1),j(p+1),d}$ for $1\le j<p$ have target monomial $X^jY^{p-1-j}$ by R5. Each lies in the common residual image because its degree is $p-1$. Thus a correction to those slots at one new precision cannot be identified directly with an obstruction in this four-dimensional cokernel. Precisely, for the integral joint block $M$, if $M'=M+p^hD$ and the reduction of $D$ has image in the span of these target monomials, choose a matrix $V$ of lifts of preimages so that $\bar D=\bar M\bar V$ in the scaled and permuted coordinates. Then $M'\equiv M(1+p^hV)\bmod p^{h+1}$, and the right multiplier is invertible. This is a statement about the effect of changing the indicated slots at that precision; it does not assert that the two genuine integral blocks differ from independent reference blocks only there. The central signed information still has to reach an actual higher obstruction or a different horizontal object to imply the required infinite set of primes.
