# R157 second supplement — Small rational smoothing on the original packet

**Status: proved.** The original full Robert product can use the small smoothing integer 5 in the fixed-function comparison. The exponent is 120, which is a unit at all sufficiently large study primes. This does not supply nonpower values.

Use the original $E_{137}$, $g$, positive packet $\mathcal P$, ray fields and multiplicative operator $W_h$ of the [fixed odd Miller theorem](R157-supplement-the-fixed-odd-miller-function-in-the-original-robert-derivative.md). Let $t>1$ be any positive integer prime to $6\cdot137$, and let
$$
 s=\begin{cases}1&t\equiv1\pmod4,\\-1&t\equiv3\pmod4.\end{cases}
 \qquad
 H_t(Z)=\prod_{P\in\mathcal P}{}_t\theta_E(Z+P)^{12}.
$$
Here $\,{}_t\theta_E$ is the exact Kato normalization; all old factors occur once. At $p$ also omit the fixed prime divisors of $t(t-s)$.

## The entire old packet

The original CM character gives
$$
 \epsilon(t)^{-1}=u_2(t)\left(\frac{t^2}{137}\right)=s.
$$
Equivalently, in the explicit packet
$P_{a,b}=\chi(a)\chi(b)J+[a]C+[b]D$, multiplication by $t$ sends $J$ to $sJ$, and multiplication by $t$ permutes both nonzero 137-coordinates. Their product character is unchanged. When $s=-1$ reindex both coordinates also by $-1$. Therefore
$$
                    [t]\mathcal P=s\mathcal P
$$
as entire packets. No pointwise congruence $t\equiv1\bmod\mathfrak f$ is needed.

The divisor of $\,{}_t\theta_E$ is
$t^2[O]-\sum_{R\in E[t]}[R]$. It follows that
$$
 \operatorname{div}\frac{H_t(Z)}{H_t(-Z)}
       =12\bigl(t^2D_{\rm old}-s[t]^*D_{\rm old}\bigr).
$$
The quotient is defined and equals one at $O$: every old point has order prime to $t$ and is nonzero. The same divisor and normalization hold on the right below, so uniqueness of a normalized rational function gives the exact identity
$$
 \boxed{\quad
 \frac{H_t(Z)}{H_t(-Z)}
       =\left(\frac{g(Z)^{t^2}}{g([t]Z)^s}\right)^{12}.
 \quad}                                                        \tag{1}
$$

## The derivative weight and its fixed exponent

For $v$ prime to $p$, the established ray reindexing is
$$
 [W_h(f\circ[v])]=[W_h(f)]^v
       \quad\hbox{in }F^\times/F^{\times p^h}.
$$
It follows by substituting $a'=va$ in the inverse-twist weight
$-i[a^{-1}]$, which becomes $-iv[(a')^{-1}]$ modulo $p^h$. Scalar $v$ on both $p$-coordinates acts trivially on the anticyclotomic ratio. This applies to the actual functions in (1), after their full old norm has already been taken.

Apply $W_h$ to (1), and use this relation with $v=-1,t$. The result is
$$
 [W_h(H_t)]^2=[W_h(g)]^{12(t^2-st)}.
$$
Since $p$ is odd, multiplication by two is invertible on this power quotient. Consequently
$$
 \boxed{\quad [W_h(H_t)]=[W_h(g)]^{6t(t-s)}.\quad}                \tag{2}
$$
The exponent is independent of $p,h$. It is a unit for every $p\nmid6t(t-s)$. If one retains an initial smoothing integer $d\equiv1\bmod\mathfrak f$, comparison with the original theorem gives
$$
 [W_h(H_t)]
 =[W_h(H_d)]^{\,t(t-s)/(d(d-1))}
$$
with the quotient interpreted modulo $p^h$, outside the fixed excluded primes. Thus the same original power test is being computed.

For the actual twisted Euler system, its rational smoothing factor at augmentation in the Agboola–Howard convention is
$$
 \lambda_{(t)}(0)=\overline{\psi((t))}-N(t)=st-t^2=-t(t-s).
$$
Indeed $\psi((t))=\epsilon(t)t=st$, and a rational ideal has trivial anticyclotomic projection. This is the same sign convention as the $d-d^2$ factor in [R153](R153-the-original-angular-series-and-the-anticyclotomic-robert-class.md); no period quotient has been set to one.

In particular, $t=5$ has $s=1$, $\lambda_{(5)}(0)=-20$, and (2) has exponent $120$. It allows the literal Kato function of level five, with the entire original old packet, to replace the larger pointwise-trivial smoothing integer. The unknown nonpower of the designated $W_h(g)$ is unchanged.

## Sources

The exact Kato normalization and its norm law were identified with Agboola–Howard in [R157](R157-the-marked-isogenies-in-the-original-robert-derivative.md). The complete character is [R104](R104-the-actual-half-period-action-on-the-original-robert-source.md). Equations (1) and (2) above use the actual full packet, the same fields, and the same inverse ray weight as the fixed-function theorem.
