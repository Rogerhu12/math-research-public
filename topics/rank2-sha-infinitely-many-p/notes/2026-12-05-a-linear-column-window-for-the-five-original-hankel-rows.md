# A linear column window has full rank for the five original Hankel rows

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

Use the [original meromorphic function](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md) $g$ on $E:y^2=x^3+17$, with invariant differential $\varpi=dx/(2y)$, local Abel parameter $w$, and invariant derivation $D=d/dw$. Let $d$ be the number of its distinct simple poles. The function is regular at $O$, is invariant under $\mu_6$, and has a nonzero residue at each pole. Write $g(w)=\sum_{n\ge0}b_nw^{6n}$.

For $q=0,\ldots,4$ put
$$
f_q(n)=(6n)_{\underline q}b_n\quad(n\ge0).
$$
For every $m\ge1$, the rational matrix
$$
\mathcal H_m=\bigl(f_q(a+k)\bigr)_{
 \substack{0\le q\le4,\ 0\le a<m\\0\le k<10dm+1}}
\tag{1}
$$
has row rank $5m$. In particular one of its $5m$ by $5m$ minors is nonzero. Both the rows and the bound on the column window are fixed independently of every study prime.

The proof uses a contact bound on $E\times\mathbf P^1$ and is given in full below. It does not assert that the nonzero minor lies in the shorter window associated to each prime.

## A contact bound for the actual Abelian trajectory

On $X=E\times\mathbf P^1$ use the coordinate $W$ on the finite affine line, and the global regular vector field
$$
\mathscr V=D_E+\frac{\partial}{\partial W}.
$$
The second summand extends across infinity: with $V=1/W$ it is $-V^2\partial/\partial V$. Near $(O,0)$ its analytic trajectory is $\Gamma(w)=(P(w),w)$, where $\varpi(P'(w))=1$.

There is no invariant irreducible curve meeting the finite $W$ part of $X$. A vertical curve $\{P\}\times\mathbf P^1$ is not invariant because $D_E$ is nonzero. For any other such invariant curve, let $\nu:\widetilde C\to C$ be its normalization and $\phi:\widetilde C\to E$ the nonconstant projection. Tangency to $\mathscr V$ gives, on the nonempty smooth open set where the differentials are compared,
$$
d(W\circ\nu)=\phi^*\varpi.
$$
The equality extends as an equality of meromorphic differentials. Its right side is a nonzero holomorphic differential. A pole of the meromorphic function $W\circ\nu$ would give a pole of its differential in characteristic zero. Without poles that function is constant on the projective curve, and its differential is zero. Both alternatives contradict the equality. The curve $E\times\{\infty\}$ is invariant, but it does not meet $\Gamma$ near $(O,0)$.

Let $C$ be an irreducible reduced curve through $(O,0)$, with bidegrees $(a,b)$, meaning that its associated line bundle has degree $a$ on the $E$ fibres and degree $b$ on the $\mathbf P^1$ fibres. Its self-intersection is $C^2=2ab$. If $f$ is a local equation of $C$, differentiating its ideal along $\mathscr V$ gives a well-defined global section
$$
\mathscr V:I_C/I_C^2\longrightarrow\mathcal O_C,
\qquad
\sigma_C\in H^0(C,\mathcal O_X(C)|_C).
$$
Indeed, replacing $f$ by $uf$ multiplies $\mathscr V f$ modulo $f$ by the unit $u$. The section is nonzero because $C$ is not invariant. This remains valid for a singular integral curve. A nonzero section of this line bundle is a nonzerodivisor and its zero scheme has total length $C^2$.

Set $\nu_C=\operatorname{ord}_{w=0}f(\Gamma(w))$. It is finite: otherwise the trajectory lies in $C$ and makes it invariant. Pullback along the trajectory gives a surjection
$$
\widehat{\mathcal O}_{X,(O,0)}/(f,\mathscr V f)
 \ \longrightarrow\ \mathbb C[[w]]/(w^{\nu_C-1}).
$$
The images of $f$ and $\mathscr V f$ vanish on the right, and $W$ maps to $w$, proving surjectivity. Thus $\nu_C-1\le C^2$, or
$$
\nu_C\le1+2ab.
\tag{2}
$$

More generally, let a nonzero section of a line bundle of bidegrees $(A,B)$ have zero divisor $\sum_i n_i C_i$. Only components meeting $(O,0)$ contribute to its order along $\Gamma$. Their bidegrees are nonnegative integers with $a_i+b_i\ge1$, and
$\sum_i n_i a_i\le A$, $\sum_i n_i b_i\le B$. Applying (2), including multiplicities, gives
$$
\operatorname{ord}_{\Gamma,0}F
 \le\sum_i n_i(1+2a_i b_i)
 \le A+B+2AB.
\tag{3}
$$
Here $\sum_i n_i\le A+B$ and
$\sum_i n_i a_i b_i\le(\sum_i n_i a_i)(\sum_i n_i b_i)\le AB$.
An invariant component at infinity contributes neither contact nor difficulty to these inequalities.

## From a row relation to excessive contact

Suppose a nonzero row relation in (1) vanishes in its first $N$ columns, with coefficients $c_{q,a}\in\mathbb C$. The identity
$$
w^qD^qg(w)=\sum_{n\ge0}f_q(n)w^{6n}
$$
shows that
$$
L(w)=\sum_{q=0}^4\sum_{a=0}^{m-1}
 c_{q,a}w^{6(m-1-a)+q}D^qg(w)
$$
has zero coefficient at $w^{6(k+m-1)}$ for $0\le k<N$.
All its powers of $w$ are multiples of six. Subtract its polynomial truncation
$P_0(w)=[w^{<6(m-1)}]L(w)$. The resulting germ has order at least
$$
6(N+m-1).
\tag{4}
$$
It is the restriction to $\Gamma$ of the rational function
$$
F(P,W)=\sum_{q=0}^4\sum_{a=0}^{m-1}
 c_{q,a}W^{6(m-1-a)+q}D^qg(P)-P_0(W).
\tag{5}
$$
This function is nonzero. To see this, take the largest $q$ with a nonzero coefficient polynomial in $W$. At any original pole of $g$, the derivative $D^qg$ has pole order exactly $q+1$ and nonzero leading coefficient. Lower derivatives and $P_0$ cannot cancel this pole.

If $\mathcal P$ is the reduced original polar divisor, then $D^qg$ has poles bounded by $(q+1)\mathcal P$. Thus (5) is a section, after clearing these prescribed poles, of
$$
\mathcal O_E(5\mathcal P)\boxtimes
\mathcal O_{\mathbf P^1}(6m-2).
$$
Clearing the poles does not change its order at $(O,0)$. In (3) take $A=5d$ and $B=6m-2$. We obtain
$$
\operatorname{ord}_{\Gamma,0}F
\le A+B+2AB
=6(10d+1)m-15d-2.
\tag{6}
$$
For $N=10dm+1$, (4) is at least $6(10d+1)m$, contradicting (6). Hence the rows in (1) are independent, proving the assertion.

## Relation to the actual prime-dependent row operation

The [two-sided fourth-difference proof](2026-12-05-five-fixed-hankel-rows-and-a-two-sided-fourth-difference.md) also applies without extracting every fourth coefficient. Use the five row types
$$
\widetilde f_j(n)=(6n)_{\underline{4-j}}b_n,\quad 0\le j\le4,
\qquad \widetilde f_j(n)=0\quad(n<0).
$$
At every sufficiently large split $p=6h+1$, put $A_{j,p}=(jp)!/p^j$. The same factorial cancellation, now with exponent $6r$ and row shift $jh$, gives
$$
\sum_{j=0}^4(-1)^{4-j}\binom4j
 \bar\pi^{-j} A_{j,p}p^j\widetilde f_j(r+jh)\in p^4
 \qquad(-h+1\le r\le h).
$$
At $r=0$ the whole-primary infinitude hypothesis gives one further factor of $p$, from the four simultaneous original moments. Thus this version uses all sufficiently large split primes; the congruence $p\equiv1\bmod24$ is unnecessary.

The rows in (1) are precisely these five fixed types, with the order of $q$ reversed. The contact proof supplies genuine characteristic-zero minors of the common family. The local operation needs five specified row positions and an entire column window inside its stated range. The bound $10dm+1$ alone does not ensure those additional requirements or a rank drop after the single central entry gains a digit. Those are the arithmetic steps still to be proved.
