# R3129 — A first Fourier term proof of simple central zeros for the eleven auxiliary cubic twists

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-first-fourier-term-proof-of-simple-central-zeros-for-the-eleven-auxiliary-cubic-twists.md)。以下保留全部证明正文。

# A first Fourier term proof of simple central zeros for the eleven auxiliary cubic twists

Let $E/\mathbf Q$ have CM by $\mathbf Q(\sqrt{-3})$, conductor $N$ divisible by $9$, and root number $-1$. Suppose either

* $4\mid N$ and $N\le24300$, or
* $N$ is odd and $N\le6075$.

Then $L'(E,1)>0$. This gives a classical proof of the precise input on all eleven negative-sign curves in the positive seed of the [54-curve calculation](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). In particular the [radical count](../notes/2026-12-13-counting-metabelian-fields-with-one-local-radical-recovers-the-usual-primary-without-a-prescribed-global-character.md) and [embedding count](../notes/2026-12-13-exactly-p-plus-twelve-embeddable-prime-degree-fields-or-at-least-a-cubic-number-at-every-large-ordinary-prime.md) can both dispense with the low-corank converse, even at 2.

## Proof

Let $x=2\pi/\sqrt N$ and $I(t)=\int_t^\infty e^{-u}\,du/u$. The modular functional equation with negative sign gives
$$
               \tfrac12 L'(E,1)=\sum_{n\ge1}\frac{a_n}{n}I(nx).
$$
Indeed split the Mellin integral in the scaled variable at one. The two halves have opposite signs, and differentiation at the center gives twice the integral on $[1,\infty)$ of the scaled form times $\log t$. Integration by parts on each exponential gives the formula. All series and their derivatives here converge absolutely on the upper half of the integral.

For $n>1$, $I(nx)/I(x)$ decreases in $x$, since it is the weighted mean of the decreasing function $e^{-(n-1)u}$ on $[x,\infty)$ with positive density $e^{-u}/u$. We may therefore bound the absolute tail against the first term at a smaller rational $x_0$. We use
$$
 I(t)\le e^{-t}\log(1+1/t),\qquad
 I(t)\ge \log(1/t)-1+t\quad(0<t<1\text{ for the lower bound}).
$$
The upper bound follows by substituting $u=t-\log(1-v)$ with $0<v<1$ and using $-\log(1-v)\ge v$. The lower bound integrates $1-u$ up to one.

Because $3^2\mid N$, the terms divisible by 3 vanish. At any inert prime the odd powers have zero coefficients and an even power $l^{2j}$ has coefficient of absolute value at most $l^j$, by the good Euler factor or additive reduction. Thus only $n\equiv1\bmod 3$ occur. At every prime we can use $|a_n|/n\le d(n)/\sqrt n\le2$, with $d$ the divisor function.

For even $N$ also all even terms vanish. Take $x_0=1/25<x$. The finite majorants in the table are strict upper bounds for $(|a_n|/n)I(nx_0)$.

| $n$ | $7$ | $13$ | $19$ | $25$ | $31$ | $37$ | $43$ | $49$ |
|---|---|---|---|---|---|---|---|---|
| bound | $.89$ | $.37$ | $.19$ | $.06$ | $.07$ | $.05$ | $.04$ | $.04$ |

Here use $2/\sqrt n$ at primes, $1/5$ at 25 and $3/7$ at 49. The term at 55 vanishes by inertness at 5. The remaining tail is at most
$$
                \frac{2e^{-61/25}}{(61/25)(1-e^{-6/25})}<.35.
$$
The sum of these bounds is less than $2.1$, whereas $I(1/25)>2.2$.

For odd $N$ take $x_0=2/25<x$. Below 37 the possible noninitial terms and the corresponding majorants are

| $n$ | $4$ | $7$ | $13$ | $16$ | $19$ | $25$ | $28$ | $31$ |
|---|---|---|---|---|---|---|---|---|
| bound | $.52$ | $.45$ | $.14$ | $.05$ | $.06$ | $.02$ | $.02$ | $.02$ |

The coefficient bounds at $4,16,25,28$ are respectively $1/2,1/4,1/5,1/\sqrt7$. The other terms before 37 have an odd valuation at an inert prime or are multiples of 3. The tail is bounded by
$$
                 \frac{2e^{-74/25}}{(74/25)(1-e^{-6/25})}<.17.
$$
The total is less than $1.5$, whereas $I(2/25)>1.6$. All decimal inequalities above can for instance be checked with rational inequalities alone. For $e^{-t}$ use the reciprocal of the degree-16 Taylor sum for $e^t$ as upper bound. To bound $\log y$ for $y>1$, put $z=(y-1)/(y+1)$ and sum $2\sum_{j=0}^{80}z^{2j+1}/(2j+1)$ with error between zero and $2z^{163}/(163(1-z^2))$. The bounds prove strict dominance in both cases.

## Application to the field counts

For $m=2^i3^j5^l$ with all indices from 0 to 2 take $A_m:y^2=x^3+m^2$. The conductor and sign rows in the cited calculation (public Actions run 48055966757, script and parameters there) place all eleven negative signs in the two ranges. The fifteen positive signs other than $m=15$ have strictly positive central values by the same integral certificates. Hence for all 26 auxiliaries the analytic ranks are zero or one. Gross and Zagier, *Heegner points and derivatives of L-series* (1986), and Kolyvagin, *Euler systems* (1990), in the usual analytic-rank-at-most-one theorem over $\mathbf Q$, give finiteness of their entire usual Sha. This supplies the auxiliary input in the two counts without any converse theorem. The remaining positive-sign curve $A_{15}$ has rank two. The first-term estimate makes no assertion about its Selmer coranks.
