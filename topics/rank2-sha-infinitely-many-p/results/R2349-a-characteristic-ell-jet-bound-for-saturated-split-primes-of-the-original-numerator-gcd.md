# R2349 — A characteristic-ell jet bound for saturated split primes of the original numerator gcd

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-characteristic-ell-jet-bound-for-saturated-split-primes-of-the-original-numerator-gcd.md)。以下保留全部证明正文。

# A characteristic-ell jet bound for saturated split primes of the original numerator gcd

Use the true degree-$90$ section $C=s_{225}$ in the additive Néron coordinate on $E_1:y^2=x^3+1$. Write $u_j=C^{(j)}(0)$. As in the [norm-one factorial calculation](../notes/2026-12-12-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md), $C$ is invariant under sixth roots of unity, has zero constant, has integral Hurwitz coefficients outside a fixed set, and in the reduced frame is
$$
                    C(z)=\sigma(z)^{90}x(z)^{45}P(x(z)^{-3}).
$$
We need only these facts, with $P$ the fixed target polynomial. Write $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$. Use the [original common numerator](../notes/2026-12-12-a-power-saving-for-the-proper-tame-overlap-of-the-original-numerator-gcd-and-a-logarithmic-gap-before-its-saturated-exterior-primes.md) $G(m)$ of the reduced rational samples $q_{6ma}$, $a\ge1$.

**Theorem.** Suppose $m\ge2$, $\ell$ is a sufficiently large prime with $\ell\equiv1\bmod 6m$, and
$$
                     u_j\equiv0\bmod\ell
                   \quad(0<j<\ell,\ 6m\mid j).
$$
Then, with an absolute constant for this fixed section,
$$
                  \ell^{1/r}\le C_0 m^{14},\qquad
                        r=\varphi(6m)/2.                                \tag{1}
$$
In particular for large $m$ every **individual split** prime in the saturated part of $G(m)$ satisfies
$\log\ell\ll\varphi(6m)\log(2m)$. For both types of actual study prime $p$ there are infinitely many $p$ such that for $6m=e_p=p-\chi_{-3}(p)$ this gives
$$
               \log\ell\ll\frac{p\log p}{\log\log p}
             \quad\text{for all split }\ell\mid G(m),\quad 6m\mid\ell-1. \tag{2}
$$
These primes $p$ will have a highly divisible $e_p$, a different range from rough $e_p/6$. We make no claim here about the product of the external primes or about inert external primes.

For the deduction concerning $G(m)$, the reference derivatives are nonzero in all sufficiently large positive six-divisible degrees by the [two physical rows](../notes/2026-12-12-the-physical-split-prime-eigencharacters-and-two-sided-growth-of-the-original-rational-weight-quotient-on-each-fixed-native-row.md). They are integral at the retained primes. Thus divisibility of all the reduced numerators implies the displayed jet hypothesis.

## Short lifts of the angular multipliers

Fix a prime $\mathfrak l\mid\ell$ in $\mathcal O$ and a primitive $6m$-th root $\zeta$ in $L=\mathbf Q(\zeta)$ with a chosen reduction $\theta$ to $\mathbf F_\ell$ above $\mathfrak l$. The $r$ embeddings over $K$ give distinct reductions of $\zeta$. We construct $a_i\in\mathcal O$, $0\le i<m$, such that
$$
 a_i\bmod\mathfrak l=c\theta^i,\quad c\ne0,\qquad
 N_i=a_i\bar a_i\le C_1m^{10}\ell^{1-1/r},\quad
                N_i\text{ pairwise distinct}.                           \tag{3}
$$
Throughout the proof assume $\ell^{1/r}>C_0m^{14}$ with $C_0$ sufficiently large. In particular all the norms in (3) will be strictly less than $\ell$.

In the basis $1,\zeta,\ldots,\zeta^{r-1}$ take a nonzero $x_0$ with coefficients in $\mathcal O$ of size $O(\ell^{(1-1/r)/2})$ whose reductions at the other $r-1$ embeddings all vanish. Indeed use two distinct coefficient vectors with the same reductions there, taking the two integer coordinates in each Eisenstein coefficient from a box of side greater than $\ell^{(1-1/r)/2}$. The remaining reduction is nonzero since otherwise the invertible Vandermonde matrix would force all coefficients into $\mathfrak l$, impossible by the size bound. Every complex conjugate of $x_0$ has size $O(r\ell^{(1-1/r)/2})$.

Put $x_1=x_0\sum_{j<r}b_j\zeta^j$ and $a_i=\operatorname{Tr}_{L/K}(x_1\zeta^i)$. Use both integer coordinates of the $b_j$ as variables. For $i\ne i'$ the two trace functionals on $L$ are independent over $K$, since $\zeta^{i-i'}\notin K$. Hence $N_i-N_{i'}$ is a nonzero polynomial over $\mathbf Q$ in these integer variables. The product of all such pair differences and all $N_i$ has total degree at most $m(m+1)$. By univariate interpolation in turn in each coordinate there is a choice from $0,\ldots,m(m+1)$ where the product is nonzero. The resulting sizes of the $a_i$ are $O(r^3m^2\ell^{(1-1/r)/2})$, proving the norm estimate. Reduction of the trace gives the required common scalar $c$, which cannot vanish by $0<N_i<\ell$.

## One quasi-period variable

Write $\partial$ for the invariant derivation, $x(z)=\wp(z)$, $Z_0(z)=\sigma'(z)/\sigma(z)$, so $\partial Z_0=-x$. For each $i$ put $F_i(z)=C(a_i z)$. We have
$$
     \frac{\partial F_i}{F_i}=90N_i Z_0+g_i,\qquad g_i\in K(E_1)
                                                                         \tag{4}
$$
up to a fixed extension of the coefficient field if needed. Indeed $H_i=F_i/\sigma^{90N_i}$ is elliptic. The sigma multiplier has quasi-period proportional to the conjugate period in the equianharmonic lattice, and its possible sign disappears at this even power. See the [sigma identities](https://dlmf.nist.gov/23.2). Equivalently the divisor of $H_i$ is the pullback of the fixed zero divisor of $C$ by $[a_i]$ minus $90N_i[O]$, and $g_i=\partial H_i/H_i$. This logarithmic derivative is defined over the field of the divisor. Its polar divisor has degree at most $90N_i+1$.

These bounds and the formal identity can be reduced at the chosen prime. Here are details on uniformity in the $a_i$. The fixed effective divisor of the section extends at every good prime outside a fixed finite set, with no extra point specializing to $O$ from its support off $O$. The maps $[a_i]$ are étale on the good model since $\ell\nmid N_i$. Over the local discrete valuation ring one may scale the rational function $H_i$ to remove the whole special fiber from its divisor, since that fiber is geometrically integral. Its expansion at $O$ is then a power of a local parameter times a unit of the completed local ring. In fact the pullback through $O$ is étale there, and no other horizontal component meets that point. This proves reduction of $g_i$ at the germ as well as on the function field. Its reduced poles are at most simple and remain bounded in number by the same estimate.

Let $t$ be an integral uniformizer at $O$, with $dz$ the invariant differential. Its formal logarithm $z(t)$ has integral coefficients through degree $\ell-1$ by integration. Likewise $Z_0(z(t))$ has integral coefficients from degree $-1$ through $\ell-1$, from integrating $-x\,dz$ with zero residue and the usual constant (use the odd parameter $t=-x/y$). Choose a Laurent polynomial $Z$ over the residue field given by this truncation. Then $\partial Z+x$ has order at least $\ell-1$. Write $b_0=\operatorname{ord}_0 C$, a fixed positive integer. For large $\ell$ the functions $F_i(z(t))$ have integral coefficients through degree $\ell-1$ and their reductions $f_i$ through that degree have order $b_0$. Equation (4) gives the truncated identity
$$
         \partial f_i=(90N_i Z+g_i)f_i+O(t^{\ell-1}).
$$
The jets hypothesized zero imply
$$
                          \sum_i f_i=O(t^\ell),                         \tag{5}
$$
by the geometric sum of $\theta^{ij}$ in degrees $6\mid j$, since $c$ in (3) is common.

In the geometric residue function field set $\mathcal D=\partial-x\partial_Y$. Define polynomials
$$
     P_{i,0}=1,\qquad
     P_{i,j+1}=(\mathcal D+90N_iY+g_i)P_{i,j}.
$$
They have degree $j$ at step $j$ and leading coefficient $(90N_i)^j$. Their polynomial coefficients have pole divisors bounded by $j$ times the sum of the reduced pole support of $g_i$ and $2[O]$. Indeed differentiation adds at most one at an existing pole, and $x$ has only a double pole at $O$. At $Y=Z$ the order is at least $-4j$. Induction gives
$$
            \partial^j f_i=P_{i,j}(Z)f_i+O(t^{\ell-1-5j})
                                \quad(0\le j<m).
$$
The error from $\partial Z+x$ has order at least $\ell-1-4j$, and differentiating an old error costs at most one. Therefore
$$
           Q(Y)=\det(P_{i,j}(Y))_{0\le j,i<m}
$$
is a polynomial of degree $D=m(m-1)/2$ with nonzero constant leading coefficient by the Vandermonde determinant. Divide by that coefficient to make it monic. Let $H$ be the degree of the common pole divisor of its coefficients, taking the maximum at each point. Then
$$
              H\le C_2 m^2\max_i N_i,\qquad
                   \operatorname{ord}_t Q(Z)\ge\ell-O_C(m^2).           \tag{6}
$$
For the lower bound take the determinant of the derivatives of the $f_i$ and add the other columns to the first by (5). Its order is at least $\ell-m$. Replacing columns by the polynomial evaluations costs the displayed errors, even after using the pole bounds for the other columns. Dividing by $\prod_i f_i$ costs just $mb_0$.

## A zero estimate with no characteristic-sized primitive

Factor $Q$ into monic irreducibles over the geometric elliptic function field. For a factor $R$ let $s$ be its degree and $h$ the degree of the common pole divisor of its coefficients. With multiplicities the $s$ sum to $D$ and the $h$ sum to $H$, by multiplicativity of the Gauss norms. Under the assumed contrary inequality, $\ell$ exceeds any fixed required multiple of $D(H+D+1)$ by making $C_0$ large.

We claim $\mathcal D R\ne0$. Otherwise the coefficient of $Y^{s-1}$ gives a rational function $b$ with $\partial b=s x$. Since $s<\ell$ and $h<\ell$, the order of a pole of $b$ would increase by one under $\partial$. Thus its only possible pole is a simple pole at $O$. There is no nonconstant such function on a genus-one curve. The nonzero $\mathcal D R$ has smaller degree, so its resultant with $R$ is nonzero.

For explicit bounds let $D_R$ be the common pole divisor of the coefficients of $R$. The coefficients of both polynomials have poles bounded by $2D_R+2[O]$. A Sylvester determinant and its cofactors give
$$
        0\ne B=U R+V\mathcal D R
$$
with $B$ rational on the curve, the two polynomial multipliers of degrees at most $s$, and all coefficient pole divisors bounded by $2s(2D_R+2[O])$. This works also for a nonzero constant in the $Y$ variable. Hence $\operatorname{ord}_t B\le4s(h+1)$ and each evaluated multiplier has order at least $-4s(h+1)-s$. With $w=\operatorname{ord}_t R(Z)$ we have
$$
         \operatorname{ord}_t(\mathcal D R)(Z)
                    \ge\min(w-1,\ell-1-h-s),
$$
by the chain rule. The resultant identity now gives $w\le 12s(h+1)$, since the second argument of the minimum exceeds $9s(h+1)$ under the assumed size of $\ell$. Summing with multiplicity gives $\operatorname{ord}_t Q(Z)\le12D(H+1)$. This contradicts (6) since $D(H+D+1)\ll m^{14}\ell^{1-1/r}$. This proves (1).

## Actual primary weights with small totient ratio

Take $W$ the product of primes up to $y$. For each sign $\sigma$ take the least prime $p\equiv\sigma\bmod W$. Then $p\ge W-1$ and $\log p\ll\log W\ll y$ by [Linnik's theorem](https://www.impan.pl/shop/en/publication/transaction/download/product/83078). The study type is $\sigma$ once $3\mid W$, and $W\mid6m$ for $6m=p-\sigma$. Thus $\varphi(6m)/(6m)\le\prod_{q\mid W}(1-1/q)\ll1/\log y$. Applying (1) proves (2). The estimate controls the largest possible split prime on these rows. It leaves open the total size with multiplicities and the original principal derivative valuations.
