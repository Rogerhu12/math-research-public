# The reduced denominator selects the Weil multiplier on the five odd CM levels

**Proved.** For $d=11,19,43,67,163$ put $k=\mathbf Q(\sqrt{-d})$ and take the conductor-$d^2$ maximal-order CM curve $B$ of minimal discriminant $-d^3$. A common quadratic twist can put the CM reference of a given comparison in this model or its rational $d$-isogenous partner. Let $p>37$ be inert in $k$. Suppose $E/\mathbf Q$ has $E[p]\simeq B[p]$ as a $G_{\mathbf Q}$-module. Write $J=j(E)$, $s=\operatorname{sf}(\operatorname{den}J)$, the squarefree kernel of its *positive reduced denominator*. We do not prescribe its two-division field. The primes of $s$ are precisely its odd-order poles. The CM cases can be included in the multiplier calculation; the growth estimates below concern the non-CM case.

**Proved.** Let $n$ be any odd multiple of $p$, prime to $d$, for which the *same* linear comparison $E[n]\simeq B[n]$ holds. The statements apply with $n=p$. For the pole estimates and the growth inequality additionally take every prime of $n$ inert in $k$ and greater than three. This includes arbitrary simultaneous powers at all the actual large inert coefficients. The local congruences in those estimates use their entire product. Set
$$
 r=[v_d(\Delta_E^{\min})=9],\qquad
 t=\begin{cases}0&(d/s)=+1,\\1&(d/s)=-1,\end{cases}
$$
using the Jacobi symbol with value $+1$ at $s=1$. Then the Weil multiplier of every such marking lies in the **one** class
$$
                         d^r\,2^t\,((\mathbf Z/n)^\times)^2.            \tag{1}
$$
This is an actual rational-denominator test for the extra factor two in the four-class *local* odd-level criterion. After choosing between $B$ and $B^{(-d)}$ to agree at $d$, it gives the same integer $1$ or $2$ up to squares at every simultaneously compared odd prime power. The even-marked result and the direct sign at $6p^h$ were already proved by [the ramified-place theorem](R2119-the-exact-local-weil-multipliers-at-the-ramified-prime-of-the-five-fixed-cm-targets.md). Its fixed-$\delta$ square-denominator case is also [R1299, §4](R1299-original-exact-full-CM-congruence-modulus-in-five-Heegner-fields.md).

For $p=3\bmod8$, a rational noncuspidal point of the **negative** twist $X^-_B(p)$ must therefore have
$$
 (d/s)=-1,\qquad s=1\text{ or }7\bmod8,\qquad
          s\gg n^{\,12/5+\eta}                                      \tag{2}
$$
for an absolute $\eta>0$ and an ineffective absolute implicit constant in the non-CM case. The first symbol is the complete symplectic test on any genuine linear comparison at $p$, even with arbitrarily many odd- and even-order poles. In particular every denominator with $(d/s)=+1$ is excluded on the negative twist without a two-mark. The conditional assertion in [Freitas–Mocanu, *Local points on twists of $X(p)$ with applications* (2025), Theorem 10.6](https://arxiv.org/pdf/2509.04294#page=44) would remove all negative points. Their local-solubility result and its unproved global hypothesis are not used to remove the remaining denominators here.

Moreover, in (2) **an odd number** of actual odd-order poles have $(d/q)=-1$. Every such $q$ is in one of the two following situations for the entire odd comparison:
$$
\begin{array}{c|c}
q\text{ split in }k,\ q=3\bmod4
 &\pi_q=\pm1\bmod n\mathcal O_k,\quad q\ge d n^2/4\\
q\text{ inert in }k,\ q=1\bmod4
 &q=-1\bmod n,\quad q\ge 2n-1 .
\end{array}                                                         \tag{3}
$$
Here $\pi_q$ is an actual CM Frobenius of $B$ of norm $q$, and the sign at each $q$ is the Tate splitting sign. Consequently if all the odd poles inert in $k$ are $3\bmod4$, a specified odd-order split pole of size at least $dn^2/4$ is mandatory on the negative twist, regardless of all its even-order poles. In these assertions one may take the full matched odd part supported above 37; the argument for a divisor $n$ assumes only the displayed actual congruence.

## Recovering the local squareclass from the original denominator

At $p$ the curve $E$ has good supersingular reduction: a potentially multiplicative curve has a stable line on $p$-torsion, whereas the good supersingular $B[p]$ is irreducible locally; potential good follows, then [R24, Lemma 24.1](R24-quartic-parameter-and-discriminant-rigidity.md) gives equality of the minimal valuations. At $q\ne d,p$, $B$ has good reduction. If $E$ is potentially good there, the finite inertia group is detected on $E[p]$, and hence is trivial. At potentially multiplicative places the Tate quadratic character is unramified by the same module congruence, so $E$ has multiplicative reduction and $v_q\Delta_E^{\min}=-v_qJ$. The mod-$p$ Tate condition forces $q=\pm1\bmod p$, excluding $q=2,3$. At $d$ the ramified-place theorem gives tame inertia of order four and $v_d\Delta_E^{\min}\in\{3,9\}$. Thus $s$ is prime to $2dp$ and, for some $\delta\in\{+1,-1\}$,
$$
                \Delta_E^{\min}/\Delta_B=\delta s
                                     \quad\bmod\mathbf Q^{\times2}.    \tag{4}
$$
Minimal discriminants here can be taken from global rational minimal equations.

At two the good reductions of $B,E$ have the same trace by the true $p$-congruence and the Hasse bound. It is zero since two is inert in $k$. A minimal good supersingular equation over $\mathbf Z_2$ has $a_1$ even, $a_3$ odd: the first statement is the Hasse invariant in characteristic two, and the second follows from nonsingularity once $a_1=0$ on the special fiber. The integral discriminant formula gives $\Delta^{\min}=5\bmod8$: $4\mid b_2,\ 2\mid b_4,\ b_6$ is odd, and only $-27b_6^2$ survives modulo eight. Thus $\delta s=1\bmod8$; (4) uses an odd 2-adic unit square. It follows that $s=1,7\bmod8$ and
$\delta=(-1/s)$; in this formula $(-1/s)$ denotes the quadratic sign of the positive odd integer $s$. Its two possibilities also distinguish $J<1728$ from $J>1728$ because $c_6^2=\Delta_E(J-1728)$ and $\Delta_B<0$, when $E$ is non-CM.

The ramified-place theorem identifies the actual odd-level class as $d^r$ times $2$ exactly when the unit discriminant ratio is nonsquare at $d$. Indeed, after normalizing valuations to 3, the common quartic good fibers have coefficients whose cubed quotient is the quotient of their discriminant units. Multiplying by the ramified quadratic twist costs a factor $d$ in the Weil class and a square in the ratio of discriminants. Thus the deciding Legendre symbol is $(\delta s/d)$ by (4). Since $d=3\bmod4$, quadratic reciprocity gives
$$
                 (\delta s/d)=(-1/s)(s/d)=(d/s).
$$
This proves (1) at the entire odd modulus, using its local centralizer result so that every isomorphism has the same class. Replacing $B$ by its rational $d$-isogenous partner flips $r$ and preserves $t$ by the same calculation. If $p=3\bmod8$ and $p$ is inert, $(d/p)=+1$ and $(2/p)=-1$, so negative multiplier is equivalent to $(d/s)=-1$.

## The poles and the full odd modulus

At a true pole $q$, $B$ is good. For every odd $\ell^a\Vert n$ prime to $q$, the Tate character gives a primitive eigenline with Frobenius eigenvalue $\epsilon_q=\pm1$ on the étale quotient and hence trace $\epsilon_q(q+1)$ modulo $\ell^a$. No pole $q$ divides the inert-supported modulus used in these estimates, because a matched coefficient there would identify potentially multiplicative torsion with the locally irreducible good supersingular $B[q]$. At a split pole and $\ell\ne q$ with $\ell$ inert in $k$, the $\ell$-adic CM lattice is a free rank-one module over the unramified quadratic order, and its dual is likewise free. A primitive eigenfunctional from the Tate quotient identifies with a unit there, so multiplication by $\pi_q$ is the scalar $\epsilon_q\bmod\ell^a$. These facts give $q+1=0\bmod n$ in the inert case and $\pi_q=\epsilon_q\bmod n\mathcal O_k$ in the split case if $n$ is supported on inert coefficients. In the latter case write $\pi_q=\epsilon_q+n(a+b\sqrt{-d})/2$; $b$ is a nonzero integer since $q$ is prime and nonsquare, so $q\ge dn^2/4$. In the former case oddness of $n,q$ gives $q\ge2n-1$. Taking $\chi_{-d}(q)=\chi_{-4}(q)(d/q)$, one sees that the condition $(d/q)=-1$ selects precisely the two cases in (3). Their number is odd by the first assertion of (2).

For precision, in **(2)'s growth inequality and (3)** one takes $n$ supported on inert primes of $k$ greater than $3$, including $p$. This includes every product of the actual inert matched prime powers above 37 and imposes no condition on the remaining primes of the input. The multiplier formula (1) applies to *every* matched odd $n$ prime to $d$, by the composite local theorem. The restrictions on $n$ in the growth and split-pole estimates avoid assuming that an arbitrary auxiliary split coefficient has scalar Frobenius on its whole lattice from one stable line.

To see (2)'s growth, the exact binary sign field is $\mathbf Q(\sqrt{-d\delta s})$. When $(d/s)=-1$ it is quadratic and different from $k$, with discriminant of absolute value $ds$: the radicand $-d\delta s$ is squarefree and is $1\bmod4$. At every $q\ge5$, all positive valuations of $J$ are multiples of three. This holds at good places by $J=c_4^3/\Delta$ with unit discriminant and at $d$ because the potential good quartic valuation gives $v_dJ=0$; poles have negative valuation. Therefore the cubic factor $U$ in [R1325, §§1–3, (VL.5)](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) is one. That theorem expressly allows an arbitrary original coefficient when $U=1$. It gives an odd prime $v>3$ of size $v\ll_\epsilon (ds)^{5/6-2\delta_0+\epsilon}$ with $v$ inert in $k$ and a three-cycle on the original $E[2]$, for some absolute $0<\delta_0<1/24$. This place is good for both curves: the quadratic sign field is unramified there, hence $v\ne d$, and a Tate place has a rational local 2-line, excluding a three-cycle. If $v\mid n$, then $v$ is a good supersingular prime for both curves by the matched residual torsion at that coefficient. More explicitly, good ordinary and good supersingular $v$-torsion inertia have respectively niveau one and niveau two for $v>3$, so one of each type cannot be isomorphic. Since $v>3$, a supersingular trace is zero, contrary to odd trace on $E[2]$. Thus $v\nmid n$, and the exact comparison gives $n\mid a_v(E)-a_v(B)=a_v(E)$, a nonzero integer. Now $n^2\le4v$. Taking $\epsilon=\delta_0$ proves (2) with $\eta=2/(5/6-\delta_0)-12/5>0$. This uses the old analytic witness, and the conclusion still permits large squarefree kernels of the required negative symbol.
