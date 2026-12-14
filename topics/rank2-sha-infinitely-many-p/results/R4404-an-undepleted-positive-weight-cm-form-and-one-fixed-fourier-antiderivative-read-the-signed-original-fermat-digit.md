# R4404 — An undepleted positive-weight CM form and one fixed Fourier antiderivative read the signed original Fermat digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-an-undepleted-positive-weight-cm-form-and-one-fixed-fourier-antiderivative-read-the-signed-original-fermat-digit.md)。以下保留全部证明正文。

# An undepleted positive-weight CM form and one fixed Fourier antiderivative read the signed original Fermat digit

Let $q=19$ or $37$, $K=\mathbf Q(\sqrt{-3})$, and let $p>q$ be a sufficiently large inert prime. Use the signed first-orbit period $U_{q,p}$ of the rank-two Fermat cubic $x^3+y^3=q$, with its original real cubic origin. The period has $U_{q,p}\in p\mathbf Z_p$. We give its first digit as two characteristic-zero Fourier coefficients with a fixed old antiderivative on the second input. All levels of the input newforms are $3q$.

Fix $\lambda\bar\lambda=q$ in $\mathcal O_K$, where $\lambda$ also denotes the chosen prime generator, and fix a nontrivial cubic character $\xi$ of $\mathbf F_q^\times$, extended by zero. For $\tau=\lambda,\bar\lambda$ use the reduction to $\mathbf F_q$ fixing the rational residues. For $\epsilon=\pm1$ and $s=0,p+1$ set
$$
 f_{\tau,\epsilon,s}(Z)=\frac16\sum_{0\ne a\in\mathcal O_K}
       \xi^\epsilon(a\bmod\tau)\,a^s Z^{Na}.
$$
The two exponents are divisible by six and $\xi$ is trivial on the image of the six units. These are the normalized Hecke theta newforms of weight $s+1$ and conductor-level $3q$. Indeed the defining ideal character has exact finite conductor $(\tau)$, and differs from its conjugate there. This uses the classical Hecke theta construction, including the weight-one Artin case. Write $g_\epsilon=f_{\lambda,\epsilon,0}=f_{\bar\lambda,\epsilon,0}$, where equality follows by conjugating each ideal generator. Its Fourier antiderivative $\mathscr E g_\epsilon=\sum_{n\ge1}a_n(g_\epsilon)Z^n/n$ is fixed in characteristic zero for each original color. For a series $F$ let $F_{(9)}$ retain exactly its indices divisible by $9$, and put
$$
 {\cal B}(F,H)=-\tfrac12 FH+
               \tfrac32(F_{(9)}H+FH_{(9)}),\qquad
 C_\tau(m)=\tfrac12\sum_{\epsilon=\pm1}
     [Z^m]\,{\cal B}(f_{\tau,\epsilon,p+1},\mathscr E g_{-\epsilon}).
$$
Then the following combination is rational and integral at $p$, with its indicated factor:
$$
 \boxed{\quad \frac{U_{q,p}}p\equiv
             \frac2p\left(C_\lambda(qp^2)
                   +\frac{\lambda^{p+1}}q C_{\bar\lambda}(p^2)\right)
                   \pmod p .\quad}                                      \tag{1}
$$
Changing $\lambda$ by a unit preserves $\lambda^{p+1}$. Both true CM inputs have their full Fourier expansions, including all $p$-power coefficients. No primitive at the varying weight is needed.

## The signed physical shell

Use the [single primitive shell, equation (2)](../notes/2026-12-14-one-inert-sphere-and-fixed-rational-functions-with-disjoint-divisors-read-both-original-fermat-digits.md) and the [independent passive calibration](../notes/2026-12-14-the-passive-zonal-theta-series-calibrates-the-ramified-hecke-generator-and-both-signed-fermat-digits.md). In the maximal order $\mathcal O_K+\mathcal O_KJ$ of discriminant three, write $A+BJ$ with $NA+NB=qp^2$ and $p\nmid NA\,NB$. For a function on these ordered entries denote by $S$ the sum with measure $1/36$ on all actual pairs, the real cubic kernel color at $q$, and the true matrix coefficient at $3$. This convention unfolds the twelve left units and the factor $1/3$ of the old cubic period. The raw calculation applies to functions since we will use identities after summing over the whole ordered shell. The two cited results give
$$
                U_{q,p}/p=-S(Q_p(NA))\pmod p,\qquad
                Q_p(n)=(n^{p-1}-1)/p .
$$
The mass $S(1)$ is exactly zero. From each old $q$-neighbor the two forward steps at $p$ have total $-(p+1)$ times the vertex value by $T_p\phi_0=0$, and the old signed rank-two color has zero vertex period. The [integral midpoint comparison](../notes/2026-12-14-a-signed-comparison-of-the-quadratic-midpoint-with-the-original-fermat-orbit-on-the-identical-primitive-quaternion-shell.md) gives the same shell and its oriented midpoint scale.

At norm $1\bmod3$ the fixed matrix coefficient equals $1$ if the norm divisible by $3$ is divisible by $9$, and $-1/2$ otherwise, by the [old local calculation](../notes/2026-12-14-the-first-unprojected-coefficients-of-the-two-original-fermat-rows-are-the-logarithms-of-two-explicit-independent-rational-numbers.md). Precisely one norm is divisible by $3$, since a nonzero Eisenstein norm modulo three is one. Thus the operator $\mathcal B$ encodes this coefficient at each of the two indices in (1).

At $q$ write $+$ and $-$ for reduction at $\lambda,\bar\lambda$. On the first chart $(A_+,B_+)\ne(0,0)$ the real color is the average of $\xi^\epsilon(A_+)\xi^{-\epsilon}(B_+)$, including zero on the axes. On its complement use the perpendicular of the opposite row, equivalently $(B_-,-A_-)$. This gives the same real expression evaluated at $(A_-,B_-)$, since inversion and the minus sign preserve the real color. The second row cannot vanish together with the first, by the exact exponent one of $q$ in the total norm. When both rows are nonzero they give the same real color if each is used without taking the perpendicular: when all four entries are nonzero,
$$
                   A_+/B_+=-B_-/A_-
$$
by the norm equation modulo $q$, and an axial row has an axial perpendicular. In particular simultaneous conjugation of the two entries preserves the whole real color in both charts. The old matrix coefficient and primitivity are also conjugation invariant.

## Selecting one positive CM direction and moving its denominator

For a unit $A$ at the inert study prime put $w(A)=A^p/\bar A$. Both $w(A)$ and $\overline{w(A)}$ are $1\bmod p$. Since their product is $(NA)^{p-1}$, one has
$$
              p\,Q_p(NA)\equiv w(A)+\overline{w(A)}-2\bmod p^2.
$$
The conjugation just proved makes the two sums on the right equal in characteristic zero. The exact vanishing of the mass therefore gives
$$
   p S(Q_p(NA))\equiv
       2 S\left(\frac{A^{p+1}}{NA}\right)
       \equiv -2 S\left(\frac{A^{p+1}}{NB}\right)\pmod{p^2}.            \tag{2}
$$
The second equality is on the same primitive shell, using $NA+NB=qp^2$ and that both norms are units. Thus the integrand of positive algebraic degree is holomorphic in precisely one CM embedding. Its only variable denominator has moved to the fixed weight-one input. The summed last expression, prior to reduction, is rational by simultaneous conjugation.

We can restore every nonprimitive pair with $AB\ne0$ to the final sum in (2). If $p\mid NA$ or $p\mid NB$, the equation and inertness imply $p\mid A,B$. Writing $A=pa$, $B=pb$ gives $Na+Nb=q<p$, so
$$
                   \frac{A^{p+1}}{NB}=p^{p-1}\frac{a^{p+1}}{Nb}
                          \in p^{p-1}\mathcal O_{K,p}.
$$
Pairs on a coordinate axis have zero old color and are absent from the two cusp-form expansions. The same observation at total norm $p^2$ leaves no restored pairs with both entries nonzero.

Finally unfold the restored sum. The upper-row expression extended by zero on $(0,0)$ gives $C_\lambda(qp^2)$, because the two independent divisions by six give exactly $1/36$. On the remaining chart write $A=\lambda a$, $B=\lambda b$. The new norm is $p^2$ and multiplication by $\lambda\bmod\bar\lambda$ cancels from the two reciprocal finite characters. The old $3$-part is unchanged on multiplication of both norms by $q$. The integrand changes by the exact factor $\lambda^{p+1}/q$. This gives the second coefficient of (1) and accounts for every original ordered pair once. The rationality assertion also follows for the complete two-chart expression. Applying the sign from the primitive shell now proves (1).

The result represents the specified native digit at both fixed colors in terms of genuine positive CM newforms and fixed rational-index Fourier primitives. The possible simultaneous extra factor $p$ in the two rational combinations remains the arithmetic nonvanishing question. The positive weight in this formula is $p+2$, while the pure-weight-$p$ crossed Coates–Wiles bound concerns a different infinity type.
