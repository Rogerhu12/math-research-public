# The first two-input iterated period and the tame trace of the original unary theta section

Let $S(z)=\sigma(z)^{90}P_{225}(x(z)^3)$ be the spherical degree-90 section on $E_1:y^2=x^3+1$, in its fixed Néron variable. Write $s_i=[z^i]S$, $u_i=i!s_i$. The order at the origin is six, $s_6=35$, and $s_i=0$ unless $6\mid i$. Use the joint Hermite series $Y(Z)=A(t)F_2(t)=\sum y_iZ^i$. With $C_*=35^2\,6!(-540)^{-6}$ its exact normalization is
$$
 y_i=C_*^{-1}(-540)^{-i}\frac{u_i^2}{i!}.
 \tag{1}
$$
Here $F_2$ includes the six oriented Eisenstein terms, each with the full orbit of 648 conductor-90 points, and the degree-three isogeny transporting the original ternary mark. Formula (1) follows from [the joint Hermite identity](2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) and its [six-term calibration](2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md). It fixes $y_6=1$.

Take a sufficiently large good inert prime $p$, put $r=p+1$ and reduce in the specified unramified ring. The coefficients $s_i,y_i$ for $0\le i<p$ are integral by integrality of the original Hurwitz derivatives and (1). The coefficient $s_r=N_p(1)$ is integral by [the positive-integer interpolation of the marked angle](2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md). In particular $y_r=C_*^{-1}(-540)^{-r}r!s_r^2$ is always divisible by $p$.

## Two fixed differentials and their iterated primitives

Set $v=-4t^3/27$, $W=(1-v)^{-1}$, $K=tB(t)$, and $Z=K/A$, with $A$ and $B$ the normalized period solutions in the cited joint identity. The Wronskian gives $dZ=W\,dt/A^2$. Use the two letters
$$
 \alpha=\frac{dZ}{Z^2}=\frac{W\,dt}{K^2},
 \qquad
 \beta=Y\frac{dZ}{Z}=\frac{F_2W\,dt}{K}.
 \tag{2}
$$
Thus both differentials in $t$ use only $K$ among the two period solutions. Write $I_{\ell w}=\int\ell\,I_w$ with $I_\varnothing=1$. Integration in $Z$ takes the Laurent primitive with zero constant whenever there is no residue. For words of length at most six this convention needs no logarithms. A suffix consisting of $a$ copies of $\alpha$ has primitive $(-1)^a Z^{-a}/a!$. A suffix containing at least one $\beta$ has positive order, since its lowest exponent is at least six times the number of $\beta$ letters minus the number of $\alpha$ letters. The shuffle identity holds through this length: a product of primitives has no missing constant, by the same bound, and the pure polar case is explicit.

For $j\le5$ the exact one-input formulas are
$$
 I_{\alpha^j\beta}(Z)=\sum_{6\mid i,\ i>0}
 \frac{y_iZ^{i-j}}{i(i-1)\cdots(i-j)},\qquad
 P(Z)=I_\beta(Z)=\sum_{6\mid i,\ i>0}\frac{y_i}{i}Z^i .
 \tag{3}
$$
At degree $p$, a word of length at most six can contribute only when it contains precisely one $\alpha$. All exponents are congruent modulo six to minus the number of such letters, and $p\equiv5\bmod 6$. For a word with one $\alpha$ and $a+b$ letters $\beta$ put
$$
 L_{a,b}=p[Z^p]I_{\beta^a\alpha\beta^b}\pmod p,\qquad 1\le a+b\le5.
$$
These residues are integral before reduction, and
$$
 L_{a,b}=(-1)^a\binom{a+b}{a}L_{0,a+b},\qquad
 L_{0,h}=\frac{1}{h!}[Z^r]P(Z)^h\pmod p .
 \tag{4}
$$
The second identity follows by integrating $\alpha P^h/h!$. Apply shuffle to $I_\beta I_{\beta^{a-1}\alpha\beta^b}$. Its right side is $aI_{\beta^a\alpha\beta^b}+(b+1)I_{\beta^{a-1}\alpha\beta^{b+1}}$. Multiplying the coefficient of its left side at degree $p$ by $p$ gives zero modulo $p$. Indeed a factor containing both letters has integral coefficients at all positive degrees below $p$. The suffix before the unique $\alpha$ is $P^j/j!$, integral up to degree $p+1$, since $y_p=0$ and $p+1$ is a unit. All subsequent integrations contributing to a degree below $p$ have positive denominator below $p$, except for the single polar primitive $-1/Z$ when $\alpha$ ends the word. Its product with $P$ also has integral coefficient at degree $p$. The resulting recurrence proves (4). In particular $L_{0,1}=y_r/r\equiv0$ at every such prime, and its next digit before reduction reads $s_r^2$ up to a unit.

## Reduction of the first new word

For $h=2$ formula (4) yields
$$
 2p[Z^p]I_{\alpha\beta\beta}
 \equiv C_*^{-2}(-540)^{-r}
     \sum_{\substack{0<i<r\\6\mid i}}(s_i s_{r-i})^2\pmod p.
 \tag{5}
$$
Let $j=r-i$ with $i,j>0$ divisible by six. Both lie between $6$ and $p-5$. Wilson's theorem gives
$$
 (p-1)!\equiv j!(-1)^{i-2}(i-2)!\equiv-1,\qquad
 i!j!\equiv-i(i-1)\equiv ij\pmod p .
$$
Consequently $y_i y_j/(ij)$ reduces to the corresponding summand in (5). In characteristic zero define the fixed series $D(X)=\sum s_i^2 X^i$. The sum on the right is the reduction of $[X^r]D(X)^2$.

Set $B_p(T)=[z^r]S(z)S(Tz)$ and let $\mathscr T=\mu_{p+1}\subset\mathbf F_{p^2}^{\times}$. All coefficients of $B_p$ are rational and $p$-integral. Orthogonality gives
$$
 [X^r]D(X)^2
  =\frac1r\sum_{\xi^r=1}B_p(\xi)B_p(\xi^{-1})
  \equiv \frac1r\sum_{\tau\in\mathscr T}
      N_{\mathbf F_{p^2}/\mathbf F_p}\!\big(B_p(\tau)\big)\pmod p .
 \tag{6}
$$
The first equality uses complex roots of unity. There are no distinct exponents congruent modulo $r$ in this polynomial: its support is contained in $[6,r-6]$. The finite-field equality uses $\tau^p=\tau^{-1}$. The norm is taken at each element and then summed, so cancellation is possible.

The trivial Fourier coefficient of $B_p$ is zero identically, before any Selmer hypothesis. For $\eta_i(\tau)=\tau^i$, the diagonal projector in (6) pairs the $\eta_i$ component with its inverse in the other factor. Every potential contribution has $i=6,12,\ldots,r-6$, hence $\eta_i\ne1$. Projecting onto the trivial character in each factor separately annihilates this same tensor. Both projectors are integral at $p$ since $r$ is a unit.

In the [complete first Hamilton shell](2026-12-09-the-complete-first-hamilton-shell-in-the-connected-theta-group-and-its-reduction-to-a-fixed-space-of-sections.md), equations (6), (10) and (12) average the first argument over the tame circle before reading its divided Hermite coefficient against the second-slot section. Its balanced conductor-seven variations recover the original order-$r$ coefficient with the calibrated reference section. Tensoring two copies of this projected identity supplies the separate trivial projectors. Applying any linear map after those projectors still loses the nontrivial component pairs in (6). A deduction of (5)'s vanishing from the original bad-prime hypothesis would require information about these components or their sum. Formulas (4)–(6) identify this additional period for the original marked input. The infinitude of primes with finite usual primary group remains open.
