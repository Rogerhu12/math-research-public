# Unit complementary minors throughout a prime window and their height in a pure elliptic matrix

Use the original $E:y^2=x^3+17$, $g(w)=\sum_{n\ge0} b_nw^{6n}$, and $dw=dx/(2y)$. Let $\mathcal P$ be any finite study window of sufficiently large split primes. For $1\le t<s$ assume $\min\mathcal P>6s+1$. There is a single nonzero $s$ by $s$ matrix determinant having $t$ rows of the actual elliptic samples $b_{a_i+k}$ and $s-t$ auxiliary rows. **Every** complementary minor on any $s-t$ columns of the auxiliary rows is a unit at every place above every $p\in\mathcal P$. The index $t$ is arbitrary if the $a_i$ can be selected in a linearly bounded interval. For unbounded special $t$ one may use a prescribed consecutive interval beginning at a fixed shift.

Let $S$ be a fixed finite set of exceptional rational primes for the integral formal-group bounds below, containing the primes of bad reduction and of the fixed elliptic model and source denominators. For $q\notin S$ let $f_q=1$ at split primes and $f_q=2$ at inert primes. Define the positive integers
$$
 F_k=\prod_{q\notin S}q^{\lfloor 6k/(q^{f_q}-1)\rfloor},\qquad k\ge0.
$$
Take any prime $N>\max(\max\mathcal P,s^3+2)$ and a primitive $N$-th root $\zeta_N$. With columns $k=0,\ldots,s-1$, use
$$
 \mathcal A_{i,k}=b_{a_i+k}\quad(1\le i\le t),\qquad
 \mathcal A_{t+r,k}=\frac{\zeta_N^{rk}}{F_k}\quad(1\le r\le s-t).
 \tag{1}
$$
Put $W=\sum_i a_i+\sum_{k=0}^{s-1}k$. If $1\le a_i\le C s$ then, for every complex embedding $\sigma$,
$$
 \log|\sigma(\det\mathcal A)|\le -3W\log s+O_C(s^2).
 \tag{2}
$$
There is a common rational integer $D_s>0$ with $D_s\det\mathcal A$ an algebraic integer and
$$
 \log D_s\le3W\log s+O_C(s^2).
 \tag{3}
$$
All constants may depend on the fixed curve, source and $S$. They do not depend on $N$, $t$, the ambient degree or the primes in the study window. Thus introducing flexible complementary minors into (1) uses no additional leading $s^2\log s$ in the combined estimate. The $O_C(s^2)$ terms remain in the comparison. A place-by-place unit statement about the auxiliary minors does not state any divisibility of the determinant of the original mixed matrix.

## Moving complements and nonvanishing

On a set of $s-t$ columns $J$, the auxiliary minor is, up to sign,
$$
 \left(\prod_{k\in J}\zeta_N^k/F_k\right)
 \prod_{\substack{k,l\in J\\k<l}}(\zeta_N^l-\zeta_N^k).
$$
The norm of $1-\zeta_N^{l-k}$ is $N$, since $0<l-k<N$ and the $N$-th cyclotomic polynomial takes the value $N$ at one. Every prime divisor of $F_k$ is at most $6k+1$. The unit assertion follows for every place over the study window. In particular it allows the selected $J$ to depend on $p$ without choosing a single place above $p$ or selecting one complex embedding.

Suppose the $t$ by $t$ minor of elliptic rows on the first $t$ columns is nonzero. Put $X$ in place of $\zeta_N$ in (1). In the determinant polynomial the largest exponent is obtained by assigning the $s-t$ largest column labels to the strictly positive Fourier row exponents $1,\ldots,s-t$ in increasing order. Exchanging a selected label for a bigger one strictly increases the exponent, and removing an inversion strictly increases it as well. Thus the coefficient of the largest power of $X$ is the first elliptic minor, up to sign, divided by the product of the selected $F_k$. The polynomial is nonzero and has degree at most $(s-1)s(s+1)/2<s^3<N-1$. The minimal polynomial of $\zeta_N$ has degree $N-1$, proving that (1) has nonzero determinant.

For every $t$, apply [the linear column bound for the five original Hankel row types](2026-12-05-a-linear-column-window-for-the-five-original-hankel-rows.md) at $m=t+1$. Its pure rows with shifts $1,\ldots,t$ are independent on the columns $0,\ldots,10d(t+1)$, where $d$ is the fixed number of poles of $g$. Selecting $t$ independent columns $v_i$ and transposing gives the required first minor with $a_i=v_i+1$. Alternatively fix $u\ge1$ and take $a_i=u+i-1$. The series $\sum b_n Z^n$ has infinitely many genuine poles since its substitution $Z=w^6$ is $g(w)$ and each polar orbit is finite under rotation. Removing a finite initial segment leaves those poles. The orthogonal-polynomial argument of [the pure fourth subsequence](2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md) therefore applies to this unextracted series as well. It gives an unbounded sequence of $t$ with first minor nonzero for these prescribed consecutive shifts. It does not require a bound on gaps between those $t$.

## Finite and infinite estimates on the same determinant

For the fixed source the [split and inert formal-group denominator bound](2026-12-05-two-fixed-rational-coefficients-for-the-entire-original-test.md) gives
$$
 v_q(b_n)\ \ge\ -\left\lfloor\frac{6n}{q^{f_q}-1}\right\rfloor\quad(q\notin S),
 \qquad v_q(b_n)\ge -c_q(n+1)\quad(q\in S)
$$
with fixed $c_q$. In any permutation product in (1) the elliptic entry in column $k$ contributes weight $a_i+k$, and an auxiliary entry contributes just $k$. The total is always $W$. At a good $q$ the sum of denominator exponents is consequently at most $\lfloor 6W/(q^{f_q}-1)\rfloor$. There are no such denominators for $q>6(\max a_i+s)+1$. For the finite set $S$ clearing costs $O_C(s^2)$ in logarithmic size, since $W+t=O_C(s^2)$. For the other primes use the prime number theorem in the two residue classes modulo three in its usual Mertens form
$$
 \sum_{\substack{q\le x\\q\ {\rm split}}}\frac{\log q}{q-1}
 =\tfrac12\log x+O(1),
 \qquad
 \sum_{q\ {\rm inert}}\frac{\log q}{q^2-1}<\infty .
$$
Multiplying the individual bounds for $q\le 6(\max a_i+s)+1$ proves (3). The same estimates, and $\sum_{q\le 6k+1}\log q=O(k)$ for the floor errors, give
$$
 \log F_k=3k\log(k+1)+O(k).
 \tag{4}
$$
For instance the lower bound in (4) already follows from the split primes $q\le6k+1$ alone.

For (2), the original [simple-pole expansion](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md) gives
$$
 b_n=\sum_{\ell\ge1}c_\ell x_\ell^n\quad(n\ge1),\qquad
 |x_\ell|\le C_0\ell^{-3},\qquad \sum_\ell|c_\ell x_\ell|<\infty .
$$
Indeed $x_\ell=w_\delta^{-6}$ and $c_\ell=-6r_\delta/w_\delta$ on the primitive conductor-pole orbits modulo $\mu_6$. The absolute convergence and node bound follow from the two-dimensional lattice count, as in the pure fourth-subsequence proof with exponent six in place of twenty-four.

Expand (1) along its elliptic rows. For a set $K$ of $t$ column labels, let $k_1\ge\cdots\ge k_t$ list that set and order the $a_i$ decreasingly. Expand the corresponding elliptic minor by Cauchy--Binet on the nodes. Absorb one power of each chosen node into the summable weights $c_\ell x_\ell$. For the selected nodes with ordered indices $\ell_1<\cdots<\ell_t$, use $|x_{\ell_j}|\le C_0 j^{-3}$. The rearrangement inequality on this last bound and a permutation expansion give
$$
 \log|\det(b_{a_i+k})_{1\le i\le t,\ k\in K}|
 \le -3\sum_{j=1}^t(a_j-1+k_j)\log j+O_C(s^2).
$$
Here $C_0^{\sum_i(a_i-1)+\sum_{k\in K}k}$, the factorials from both alternants and the product sum of absolute weights all fit the indicated error; finite truncation followed by absolute convergence justifies the expansion. By Hadamard and (4) the complementary factor contributes at most $-3\sum_{k\notin K}k\log(k+1)+O(s^2)$ in every embedding. The difference between these two main sums and $W\log s$ is $O_C(s^2)$, uniformly in $K$. Indeed each $a_j,k_j$ is $O_C(s)$ and
$$
 \sum_{j=1}^t\log(s/j)\le t\log(s/t)+t=O(s),\qquad
 \sum_{k=1}^{s-1} k\log(s/k)=O(s^2).
$$
The absorbed powers cost at most $t\log s$. Summing over all $\binom st$ choices proves (2).

The exact determinant in (1) supplies unit complementary minors and a nonzero original elliptic minor at the stated size cost. For the [joint fourth-order test](2026-12-05-the-complete-test-in-a-two-dimensional-pure-elliptic-matrix.md), identifying the actual mixed central residue after both axis corrections is an additional condition. No positive remaining balance for that test follows from (2) and (3).