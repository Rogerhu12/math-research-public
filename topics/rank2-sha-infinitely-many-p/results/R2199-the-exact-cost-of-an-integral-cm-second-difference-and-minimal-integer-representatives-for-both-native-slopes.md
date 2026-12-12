# R2199 — The exact cost of an integral CM second difference and minimal integer representatives for both native slopes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-cost-of-an-integral-cm-second-difference-and-minimal-integer-representatives-for-both-native-slopes.md)。以下保留全部证明正文。

# The exact cost of an integral CM second difference and minimal integer representatives for both native slopes

Keep the real degree-$90$ section $C$ and the projective ratios $R_n=u_n(C)/u_n(B)$ of the [two-type slope](../notes/2026-12-12-one-projective-slope-for-both-reduction-types-and-simultaneous-linear-precision-at-a-fixed-step.md). We keep $19$ as an ordinary witness of valuation one. At a finite set of study places and the witness, a single rational CM second difference realizes integral representatives of the true translated interpolation. We determine its exact cost at those places and match this cost by proving a stronger precision bound for the original input itself. The common step need only contain the tame lengths.

## The reference and its bounded Mellin quotient

Write $\mathcal T=\mathcal P\cup\{19\}$ for a finite set of retained places, with $19\notin\mathcal P$. At split $p$ use the unit-ball measures and $b_p=f_{B,p}(0)$ as in the two-type slope. First use its fixed holomorphic rational reference and take $b_p$ a unit at the split places in $\mathcal T$. This retains all the inert places and all but $O(\sqrt X)$ of the split primes up to $X$. Indeed there are only finitely many $z=(W(a)B)(O)\in K$ in the trace formula $b_p=1-z/a$, $a\bar a=p$, with $a$ a unit at the chosen place. For a nonunit $b_p$ and $z\ne0$ the cleared norm of $a-z$ is divisible by $p$. Upon subtracting the cleared $N(a)$, this gives divisibility by $p$ for a fixed multiple of $N(z)-{\rm Tr}(a\bar z)$, of size $O(\sqrt p)$. For large $p$ it is zero. Each fixed nonzero $z$ gives a line in the lattice of $a$ and therefore $O(\sqrt X)$ possibilities. For $z=0$ one has $b_p=1$.

Alternatively, for every specified finite set including the exceptional split places one can take one rational reference regular on the entire formal neighborhood at each chosen prime. In the algebraic parameter $w=x^{-1/2}$ use $B=(\sigma/w)^{90}P(w^6)$ with $P(0)=1$. At each split $p$, including $19$, adding the monomial $w^{p-1}$ to this polynomial expression changes $u_{p-1}(B)$ by $(p-1)!$, a unit. Choose a polynomial modulo $p$ with $u_{p-1}(B)$ a unit in this way and lift the finitely many polynomial vectors at once by ordinary integer CRT, keeping constant one. These expressions are ordinary integral formal test sections at all the selected primes. The multiplicative-group parametrization at a split place gives an integral measure, and $b_p\equiv\Omega_p^{p-1}u_{p-1}(B)\pmod p$. At inert places the arbitrary regular formal test comparison of the [complementary signed determinant](../notes/2026-12-11-every-nontrivial-tame-moment-of-the-full-inert-derivative-as-one-complementary-central-determinant.md) applies. This second choice can have poles away from the formal neighborhood. Its inert mass depends only on $B(0)=1$, and its split slope is the original $f'_{C,p}(0)$ divided by the indicated nonzero reference mass. Either choice detects the same original usual-primary criterion in characteristic zero.

Let $W$ be a positive multiple of $6$, of $p+1$ for inert $p\in\mathcal T$, and of $p-1$ for split $p\in\mathcal T$. There is no additional requirement $p\mid W$. Write $\lambda_p$ for the limiting slope in the two-type note with the reference just specified. We require the following stronger fact about the models for $R_n$ on the positive multiples of $W$. At every place in $\mathcal T$ there is an integral power series $A_p(Y)$ with $A_p(0)=0$, and a principal unit $\xi_p$ with $v_p(\log_p\xi_p)=1$, such that
$$
 R_n=A_p(\xi_p^n-1) \quad(p\text{ inert}),\qquad
 R_n=A_p(\xi_p^n-1)+O(p^n) \quad(p\text{ split}).                    \tag{1}
$$
At an inert place use the free trivial tame Iwasawa component on $E_0$. The central coordinate of $B$ is one. Thus $A_p=d_{0,C}/d_{0,B}$ is integral. In Lie weight $n$ the wild generator acts by $\xi_p^n$, and the coefficient of $E_0$ is nonzero by the unit Newton reference, as in the proof of the complementary determinant. This gives the exact formula at every positive multiple of $p+1$. At a split place take $\xi_p=1+p$. The pushforward of the unit restriction by $x\mapsto\log\langle x\rangle/\log(1+p)$ gives the integral Iwasawa series of each input on the trivial tame branch. The reference has unit constant, so the ratio is in the integral Iwasawa algebra. Discarding the nonunit ball in the two original moments costs $O(p^n)$ in the ratio, since the reference model is a unit on the entire weight disk. The common periods cancel.

The series $H_p(X)=A_p(\xi_p^X-1)/X$ has constant $\lambda_p$, and satisfies
$$
 v_p([X^k]H_p)\ \ge\ k+1-v_p((k+1)!)\qquad(k\ge0).                 \tag{2}
$$
Indeed an integral Iwasawa series is the transform of a bounded integral measure on $\mathbf Z_p$. Its value on $\xi_p^X$ integrates $\exp(Xt\log_p\xi_p)$ against that measure. Taking the coefficient before division by $X$ gives (2). Equivalently, expand each $(\exp(X\log_p\xi_p)-1)^j$ and use the integral coefficients of $j!$ times the Stirling numbers of the second kind after multiplying the degree-$n$ term by $n!$. Only $j\le n$ contribute. Bound (2) is valid on the full closed weight disk, also when $W$ is a unit at the study place.

## The Catalan factor in the actual precision

Use odd interpolation orders
$$
                      s=\left(2\prod_{p\in\mathcal T}p\right)^h-1
$$
for all sufficiently large $h$. At the integers $s+1,\ldots,2s$ let $L_j$ be the cardinal coefficient at zero belonging to $s+j$, $1\le j\le s$. These are the explicit integers in the two-type slope. Write
$$
  n_j=W(s+j),\qquad Z_s=\sum_{j=1}^s L_j R_{n_j}/n_j,\qquad
  b_{p,s}=s(1+v_p(W))+1+
               v_p\left(\frac1{s+1}{2s\choose s}\right).
$$
Then the actual reading satisfies
$$
                         Z_s\equiv\lambda_p\pmod {p^{b_{p,s}}}
                                 \qquad(p\in\mathcal T).               \tag{3}
$$
In particular all the $Z_s$ have valuation one at $19$. Every selected prime contributes at least $s+1$ available digits even if it does not divide $W$.

We record why the leading coefficient bound in (2) controls all the later coefficients on these orders. For each fixed $p\in\mathcal T$, if $0<v<p^h$ then
$$
 v_p((s+1+v)!)-v_p((s+1)!)=v_p(v!)<v .
$$
For $v\ge p^h$, Legendre's digit-sum formula bounds the same difference by $v/(p-1)+1+\log_p(s+1)$. This too is strictly less than $v$ for all sufficiently large $h$, simultaneously in the finite set. Thus $k+1-v_p((k+1)!)$ at $k>s$ is strictly larger than its value at $k=s$.

For a monomial $X^k$ with $k\ge s$, the interpolation error at zero is a multiple of $\prod_j n_j=W^s(2s)!/s!$ in $\mathbf Z$. This follows by division by the monic $\prod_j(X-n_j)$; at $k=s$ the quotient is one. Orders $1,\ldots,s-1$ cancel exactly. Applied to (2), these observations give precision at least
$$
     s v_p(W)+v_p((2s)!/s!)+(s+1)-v_p((s+1)!)=b_{p,s}.
$$
The equality uses the integer Catalan number in the definition. For the ordinary nonunit-ball errors in (1), division by $n_j$ leaves valuation at least $n_j-v_p(n_j)\ge n_j/2$. This exceeds the required precision for all sufficiently large $s$: the Catalan valuation is $O(\log_p(s+1))$ since the binomial valuation counts carries, and $W/2>1+v_p(W)$ for $6\mid W$, $p\ge5$. This proves (3) for the actual input.

## One integral CM correction with exactly these valuations

Choose a nonzero rational integer $t$ with $v_p(t)=1$ for every $p\in\mathcal T$. It may also have fixed old divisibilities away from these places. Set $\delta^2=-3$ and $g=(1+t\delta)/(1-t\delta)$. It has norm one, is a unit at the selected places and satisfies $v_p(\log_p g)=1$ there. Define the real CM second difference in the original Lie frame by
$$
              B_g(z)=B(gz)+B(g^{-1}z)-2B(z).
$$
It has value zero at the origin. At the selected places the two rotations act integrally on the local test modules. For split places this is pushforward on the ordinary measure by the two units. For inert places these principal norm-one units are wild powers of the integral $T$ on the angular module. The Lie-weight coefficient is multiplied by $g^n+g^{-n}-2$. These statements concern the common rigidified formal inputs, or the commensurable CM level at which the rotations are geometric. In particular both the augmentation and its first derivative vanish in the central branch for the correction at each place. Adding any scalar integral there preserves the bounded local class and its original first slope. In fact at every other retained place where $g$ is a unit the zero-character projection has the same double zero, regardless of the tame part of $g$.

In the projective reading with denominator $B$, the contribution of this correction is the explicit rational number
$$
       D_s(g)=\sum_{j=1}^s L_j \frac{g^{n_j}+g^{-n_j}-2}{n_j}.
$$
It is nonzero and has the exact valuations
$$
                      v_p(D_s(g))=b_{p,s}\qquad(p\in\mathcal T).       \tag{4}
$$
Indeed the analytic function before evaluation has Taylor coefficient $2(\log_p g)^{k+1}/(k+1)!$ at $X^k$ for odd $k$, and zero for even $k$. At $k=s$ its valuation attains (2) because $s$ is odd. Its sum against the cardinal coefficients has valuation exactly $b_{p,s}$: for the monic degree-$s$ polynomial, the interpolation error at zero is its constant product up to sign. Every higher term has strictly greater valuation by the factorial-gap argument. This proves (4) in both reduction types with the same rational correction. It also shows that (3) cannot in general be improved for all bounded inputs with a given native slope, since adding $B_g$ preserves the slope and changes its reading by precisely (4).

## Integer representatives and the precise remaining freedom

Let $Q_s=\prod_{p\in\mathcal T}p^{b_{p,s}}$. The original $Z_s$ is a rational number integral at all these places. Let $z_s$ be the unique integer in a half-open centered interval of length $Q_s$ congruent to $Z_s$ modulo the listed powers. Then
$$
             C_s=C+\frac{z_s-Z_s}{D_s(g)}B_g
$$
is integral at every selected place. Its exact finite reading (8) of the two-type slope is $z_s$ and its native slopes at all these places are exactly the original $\lambda_p$. Conversely, among the family $C+\alpha B_g$ with all $\alpha$ integral at the selected places, the possible integer readings form the entire residue class $z_s+Q_s\mathbf Z$. This uses (4) in both directions. Thus the centered integer has $\log\max(1,|z_s|)\le\log Q_s$ and is nonzero by (3) at $19$. For fixed $\mathcal T,W$,
$$
          \log Q_s
             =s\sum_{p\in\mathcal T}(1+v_p(W))\log p+
                                  O_{\mathcal T}(\log(s+1)).
$$
This is an estimate for the integer realized by the modified test. Neither the rational coefficient of $B_g$ nor the original unmodified positive-weight reading is given this height bound.

There is an exact further calibration if a known common unit multiple of all native slopes is allowed. Compute
$$
            d_s=\gcd(z_s,Q_s)
               =\prod_{p\in\mathcal T}p^{\min(v_p(\lambda_p),b_{p,s})},
                                                                         \tag{5}
$$
assigning a zero slope infinite valuation. Choose an integer $u_s$ prime to $Q_s$ such that $u_s Z_s\equiv d_s$ modulo its prime powers. Such a choice exists: where the capped order is below $b_{p,s}$ divide both sides by that prime power and match the remaining units; where it is at the cap the two sides already vanish. The Chinese remainder theorem joins these choices. Then
$$
              C_s^*=u_s C+\frac{d_s-u_s Z_s}{D_s(g)}B_g
$$
is integral at all selected places and its exact finite reading is the positive integer $d_s$. Its native slopes are $u_s\lambda_p$, with the same explicitly chosen unit at every place. Every nonzero integer reading achievable with this freedom is divisible by $d_s$, so (5) gives the minimum absolute value. Dividing the test by $u_s$ restores the original exact slopes, with finite rational reading $d_s/u_s$.

In (5) the ordinary witness costs exactly one factor of $19$ independently of the requested precision. Every other nonvanishing native slope also contributes only its actual valuation once the cap exceeds it. If all the slopes at $\mathcal P$ vanish, the minimum integer is exactly $19\prod_{p\in\mathcal P}p^{b_{p,s}}$. Thus for these integral CM changes of representative the improved true precision matches the correction cost, and common unit rescaling removes the positive-proportion cost of protecting a nonzero witness. The exact minimum is compatible with vanishing at every place in $\mathcal P$. An independent bound on the fixed input or on its correction coefficient is still required for a cross-prime contradiction.
