# R2187 — One tame-independent period for the entire inert Gram matrix by moving an elliptic pole between the two slots

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-tame-independent-period-for-the-entire-inert-gram-matrix-by-moving-an-elliptic-pole-between-the-two-slots.md)。以下保留全部证明正文。

# One tame-independent period for the entire inert Gram matrix by moving an elliptic pole between the two slots

Let $p$ be a retained inert prime, $e=p+1$, $N=e/6$. Use the original degree-$90$ pair $C,B$, the reciprocal moments $M_i$, and the marking of the [complementary central determinant](../notes/2026-12-11-every-nontrivial-tame-moment-of-the-full-inert-derivative-as-one-complementary-central-determinant.md). In particular $M_{i+N}=-M_i$, $M_{-i}=M_i$, and $M_0=-2\delta F'_p(0)$. Let $T$ be the wild pullback used there, and let $\xi=g^{\pm1}$ be its eigenvalue in Lie weight one. We use the convention that translating the first input multiplies the group-ring output by $\tau^{-1}$ and translating the second multiplies it by $\tau$. This specifies the sign of $\log_p\xi$ through the chosen $T$.

Put $\beta=90p[z^e]\log(\sigma(z)/z)$ and use the restricted Newton functions $D_{R,h}(X)$ there. For $0<h<e$ put
$$
 \Delta_h=D_{C,e-h}(h/e-1)D_{B,h}(-h/e)
            -D_{B,e-h}(h/e-1)D_{C,h}(-h/e).
$$
There is a single explicit unit
$$
                         \gamma_p=-\frac{\delta p}{e\log_p\xi}
$$
for all the moments, including the original mass. More precisely,
$$
       M_i=\frac{\gamma_p}{\beta}\Delta_{6i}\quad(0<i<N),
       \qquad M_0=2\gamma_p\,\frac{D'_{C,0}(0)}p .                  \tag{1}
$$
The single period is important when adding moments on different tame orbits in a determinant. We prove (1) by varying the pole orders in the two test sections while keeping their sum fixed.

## A continuous family of signed trace derivatives

Use a parameter $w$ linearizing the entire Teichmüller group $\mu_{p^2-1}$, obtained by averaging the Néron parameter with the inverse linear character. Normalize its linear term to one. Fix the norm-one tame-invariant integral frame $e_*$ with $e_*(0)=1$ as in the complementary determinant. For every integer $H$ use the meromorphic formal section $E_H=w^H e_*$. Its space $w^H\mathcal O[[w^e]]e_*$ is free over the integral Iwasawa algebra of $T$, with generator $E_H$. Indeed after reduction, $T-1$ increases the $w^e$ order by exactly one with the same nonzero leading frame coefficient at every power. The substitution ratio $w([g]x)/w(x)$ is $1$ modulo $p$ through relative degree $e$, also after raising to any integer power. This gives the same triangular lifting proof on the module with generator $w^H e_*$, including for $H<0$.

On a geometric graph of tame slope $\theta^e=-1$ and wild index $j$, test the pair $E_{e-H},E_H$ and multiply the result by $\theta^{-H}$. Take the average over the $e$ slopes. Its signed derivative at $\tau=1$ will be denoted by $u(H)$. Here are the construction and continuity at meromorphic inputs.

At a nonzero division point use the same rigidified evaluations as for regular tests. On the origin put the product equal to zero. In fact the graph product is an integral regular formal germ of order $e$: after removing the tame factor its parameter factor is
$$
                 w(x)^e\left(\frac{w([g^j]x)}{w(x)}\right)^H
$$
in the geometric labeling (replace $j$ by $-j$ for inverse index). The two marked frames give the same integral unit on a norm-$(-1)$ graph as in the normalized-trace proof. This uses $w([\theta]x)=\theta w(x)$, including the slopes outside $\mu_e$. The ratio inside parentheses is an integral formal unit with constant a principal unit; its value at every division point is a principal unit in the local division field. The total germ, extended at the origin, thus has integral normalized trace $p^{-b}{\rm Tr}$ on the kernel at depth $b$. Exactly the same conclusion holds for two integral multiples in the corresponding meromorphic modules when their minimum exponents sum to $e$ or $2e$.

For clarity, signed division uses only the nonzero strata in this argument. On the generic fiber one may give each of the two lists of evaluations the value zero at the origin, including when one slot has a pole. This convention has the same graph product as the regular extension just proved. On every nonzero stratum the monomial wild orbit and its stabilizer phases are those of the physical section space. Its primitive eigenvalue orders are $p^{2i-1}$. The normalized graph polynomials are consequently divisible by $\prod_{i<b}\Phi_{p^{2i}}$ in the integral cyclic group ring. Summing lifts of the wild index and restricting to the preceding grid gives the same compatibility as for regular tests, even when the order at one slot is negative. This proves existence of the integral signed series. Its augmentation is zero, by the missing trivial character on all nonzero strata. The cyclic first-moment formula gives its derivative modulo $p^b$ at level $b$, namely $p^{1-b}$ times the sum of the lifted indices against the graph coefficients. This error bound applies to all integers $H$ without dependence on pole order. Translations in the two input modules act by the two indicated powers of $\tau$. The action of an integral power series in $T-1$ follows by polynomial approximation: at each nonzero division point evaluation is continuous in the formal module topology and the wild operator has $p$-power order at finite level.

At any fixed level there are only finitely many evaluations. The displayed principal-unit powers extend continuously from integer $H$ to $H\in\mathbf Z_p$. All other factors of the projected graph are independent of $H$. Thus the fixed-level derivative approximation is continuous, including its fixed powers of $p$ in the denominator. The uniform congruence modulo $p^b$ proves that $u(H)$ has a continuous integral extension to $\mathbf Z_p$.

## Moving one power of $w^e$

For every integral $H$ set
$$
 \begin{split}
 L_H(X)&=\sum_{l\ge0}(X)_l(p/\beta)^l
   [z^{el}]\exp(-\beta z^e/p)(w(z)/z)^H e_*(z),\\
 A(H)&=L_H(-H/e).
 \end{split}                                                         \tag{2}
$$
Here $e_*(z)$ is written in the original Lie frame. It is $\mu_e$-invariant and the other factors have only multiples of $e$ as well. The units $A(H)$ vary continuously for $H\in\mathbf Z_p$. To see the uniform bound, scale $z=\varpi x$, $\varpi^e=p$. The corrected frame $\exp(-\beta x^e)e_*(\varpi x)$ has constant one and is $1$ modulo $p$ in the unramified restricted algebra with variable $x^e$. It converges on a slightly larger closed disk by the [corrected-frame and exponential estimates](../notes/2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md). Changing from a translated integral rigidifier to an integral formal multiple preserves this estimate: $t(\varpi x)$ has norm strictly below one on a slightly enlarged disk. Replacing its isolated coefficient by $\beta$ changes the corrected exponential by an overconvergent unit since the two isolated units agree modulo $p$. The parameter ratio $w(\varpi x)/(\varpi x)$ is also $1$ modulo $p$ there on the unit disk, with positive-degree coefficients of exponentially decreasing norm. This follows from the exponential bound $v_p([z^n]t)\ge-(n-1)/(p^2-1)$ and Teichmüller projection. On a common slightly enlarged disk this ratio differs from one by a function of norm $<1$. Its binomial powers for $H\in\mathbf Z_p$ are continuous in $H$ and bounded there. Projection to degrees $el$ therefore gives a uniform exponentially decreasing bound on the corrected, scaled coefficients in (2). Since $(X)_l$ has Gauss norm at most one on the closed weight disk, (2) defines a continuous function of $H$ at $X=-H/e$. Its reduction is one.

The inclusion of two successive modules has a unique scalar $a_H$:
$$
                   E_{H+e}=a_H(T-1)E_H,\qquad
 a_H(0)=\frac p\beta\left(-\frac H e\right)\frac{A(H+e)}{A(H)}.    \tag{3}
$$
To prove this, compare the Lie coefficient at $H+le$ for integers $l\ge1$. The ratio of the two coefficients is
$$
       a_H(\xi^{H+le}-1)
        =\frac p\beta\,l\,\frac{L_{H+e}(l-1)}{L_H(l)} .
$$
This follows by multiplying (2) by the removed formal exponential, with sequences beginning at $H$ and $H+e$, respectively. All the normalized denominators $L_H(l)$ are units. Let $l$ tend $p$-adically to $-H/e$. The identity holds just as well for negative starting exponents since the finite pole was removed before extracting coefficients.

Now pair $E_{e-H}$ with $E_{H+e}$. Their total order is $2e$. Express the second slot by inclusion from $E_H$, or the first slot by inclusion from $E_{-H}$. Both input graph derivatives before inclusion have zero augmentation. Using $\theta^{-H}=-\theta^{-(H+e)}$ to compare the two Fourier projections gives
$$
                         a_H(0)u(H)=-a_{-H}(0)u(H+e).                 \tag{4}
$$
In particular only positive total orders occur in this transfer. For each nonzero integer $H$, substitute (3) in (4) and cancel $H$. It follows that
$$
             V(H)=\frac{u(H)}{A(H)A(e-H)}
                    \quad\hbox{satisfies}\quad V(H+e)=V(H).
$$
Continuity gives the equality also at zero and at every $H\in\mathbf Z_p$. Since $e$ is a $p$-adic unit, its integer multiples are dense, and $V$ is constant.

## Evaluating the period and the original mass

At $H=0$ use the regular pair $E_e,E_0$. Its signed average is that of $E_0,E_0$ multiplied by $a_0(\tau^{-1}-1)$. The latter pair has augmentation one, and $a_0(0)=0$. Thus $u(0)=-a'_0(0)$. In the coefficient identity following (3) take $H=0$ and differentiate in $l$ at zero, using equality on the dense nonnegative integers. As $A(0)=1$, this gives
$$
 a'_0(0)=\frac{p A(e)}{e\beta\log_p\xi},
 \qquad V(H)=-\frac p{e\beta\log_p\xi}\quad(H\in\mathbf Z_p).        \tag{5}
$$
The period is a unit since $v_p(\log_p\xi)=1$. For $0<h<e$, $A(h)=D_{E_h,h}(-h/e)$. Substitution of (5) into the complementary central determinant gives the first identity of (1).

For the zero tame branch, $\Pi_0 C$ lies in the submodule beginning at $w^e$, since $C(0)=0$. Its central coordinate in the basis $E_e$ is $\beta D'_{C,0}(0)/(p A(e))$. Indeed the Newton function with coefficients starting at exponent $e$ multiplies by $(p/\beta)X$ and shifts from $X-1$ to $X$ when the initial zero coefficient at weight zero is restored. This is also the first-derivative case of the coefficient comparison in (3). The other input $B$ has central coordinate one in the $E_0$ basis by $B(0)=1$. The signed derivative of this projected pair is thus $u(0)\beta D'_{C,0}(0)/(p A(e))$. In the mass the rational trace multiplies this purely imaginary derivative by $2\delta$, proving the remaining identity of (1).

## A common rational matrix to any prescribed precision

Write $b_n=[z^n]B$, $c_n=[z^n]C$, and $B_{r,j}=(c_{r-j}b_j-c_jb_{r-j})/b_r$. Fix $r=de$, $j=ae+h$, $0\le h<e$, $0<j<r/2$. Define
$$
 Z_p(r,j)=
 \begin{cases}
 (-1)^a B_{r,j}/(p d{d-1\choose a}),&h>0,\\
 2(-1)^a B_{r,j}/(p(d-2a){d\choose a}),&h=0 .
 \end{cases}
$$
If $6\mid j$ and $p^k\mid r,j$, then the same explicit unit works everywhere:
$$
                       \gamma_p Z_p(r,j)\equiv M_{j/6}
                                                    \pmod{p^{k+1}} . \tag{6}
$$
For $h>0$ this is the complementary approximation, (1), and the sign from crossing $a$ tame blocks. For $h=0$ the resonant divided-difference formula for the [integer-index transport](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md) applies in degree $90$. Its hypotheses are the corrected-sigma estimate for this frame, $D_{B,0}(0)=1$, and $D_{C,0}(0)=0$. In particular all coefficients of degree at least two in $(D_{C,0}/D_{B,0})/p$ belong to $p\mathcal O$. The divided difference at $a,d-a$ is consequently $D'_{C,0}(0)/p$ modulo $p^{k+1}$, including all near-midpoint pairs in the indicated range. This proves (6).

For instance choose any finite set of retained inert primes with no member dividing another member plus one, and prescribe $k_p\ge0$ for each. This includes any set in $[X,5X]$ for large $X$. Choose a positive integer $U$ divisible by all $p^{k_p}$ and equal to one modulo every $2(p+1)$. Choose $r>24mU$ divisible by every $(p+1)p^{k_p}$ and put $j_l=6Ul$, $1\le l\le2m$. Then $M_{j_l/6}=M_l$ at every chosen prime. The integer divisors and signs in $Z_p(r,j_l)$ can be applied to $B_{r,j_l}$ by one rational multiplier at the prescribed finite places: for each $l$ clear the local denominator valuations by their product and use ordinary Chinese remaindering on the remaining unit multipliers modulo $p^{k_p+1}$. The resulting rational $X_l$ satisfies $\gamma_p X_l\equiv M_l$ to the prescribed precision. Thus the single rational matrix with entries $X_{i+j}+{\bf1}_{i\ne j}X_{|i-j|}$, omitting the second summand on the diagonal, agrees with the native punctured Gram matrix divided by $\gamma_p$ to that precision. At a prime with $M_0=0$ its determinant acquires at least $(k_p+1)(m-\lceil N/2\rceil)$ factors of $p$ when $m>\lceil N/2\rceil$. Indeed the unpunctured native matrix has rank at most $\lceil N/2\rceil$, and an entrywise perturbation by $p^{k_p+1}$ has the indicated determinant divisibility. A global height or exterior-denominator estimate for this common rational determinant is still needed to draw a cross-prime conclusion.