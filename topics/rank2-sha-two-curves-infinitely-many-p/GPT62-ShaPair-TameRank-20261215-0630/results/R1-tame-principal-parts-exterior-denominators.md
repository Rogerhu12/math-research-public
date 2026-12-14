# R1. Tame principal parts bound the entire native exterior denominator: no linear dimension amplification of the extra central order

2026-12-15. Complete intermediate result for the actual signed Robert germs of the two original curves, not G1 or G2. Continue PoolJet R1 (c2259c48e0290a14c199e62080ce6da016119ba4). Its fixed positive fraction of integral columns is far from the optimal local estimate, even *without* simultaneous usual-primary infinity. We give a length estimate for the entire denominator module, valid for all minors of the actual jet matrix, and isolate exactly how much of this estimate can benefit from the two extra central zeros. This is a limitation on the **linear exterior-denominator** strategy, not an impossibility theorem for global product-formula methods.

## 1. Set-up and statement

Use the original $f_d$, $d=137,219$, the centered signed Robert derivative on $E_1:y^2=x^3-x$, with the same marking and norm recovery as 93e06dda R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f). The input from the actual ordinary comparison is that the unit measure's trivial tame Mellin factor is divisible by $T^2$ unconditionally, and by $T^4$ if the corresponding original usual $\Sha[p^\infty]$ is infinite. Here $T=[1+p]-1$. Do not change the tame character, the row, or the Kummer conditions.

Let $N=\lfloor X\rfloor$, $L=\log X$, $k=\lfloor L\rfloor$, $y=L^C$ with $C>18$, and fix $1/2<\epsilon<1$. Let $R\ge 2$ be fixed, in particular $R=4$. The pool consists of $k$ distinct rational primes $b_i$ in $[y/2,y]$ on the fixed marking ray of R32. Take every exact-total-depth linear column
$$
Y_{\mathbf r,d}=\prod_i([b_i]^*-1)^{-r_i} f_d,\qquad
|\mathbf r|=R,\qquad m=2\binom{k+R-1}{R}.
$$
All inverse germs are centered. At an eligible ordinary study prime $X^\epsilon\le p\le X$ work at the actual ordinary native place, over its unramified complete coefficient DVR $\mathcal O$, fraction field $F$, $v_p(p)=1$. The native parameter is $t=-x/y_{\rm ell}$ (the elliptic ordinate $y_{\rm ell}$ is unrelated to the pool scale $y$). Put
$$
V=t\mathcal O[[t]]/(t^{N+1}),\quad V_F=V\otimes F,\quad
Q=(V+\sum_{\mathbf r,d}\mathcal O Y_{\mathbf r,d}^{[N]})/V,
\quad L_p=\lfloor N/(p-1)\rfloor+2R.
$$
Superscript $[N]$ denotes the exact native truncation. Let $Q_0,Q_*$ denote the images of $Q$ under the integral projections onto the trivial and the sum of nontrivial tame blocks of $V_F/V$. Let $\ell$ denote DVR length. Assume every $b_i$ is non-Teichmuller mod $p^2$. For each center put $I_p(b_i)=[\mathbf F_p^\times:\langle b_i\rangle]$.

**Local theorem.** If $g$ centers have index at most an integer $H\ge1$, and $m_g=2\binom{g+R-1}{R}$ (zero for $g=0$), then
$$
\begin{aligned}
 \ell(Q_*)&\le
   \left(m-m_g+2R\sum_{e=2}^{H}\varphi(e)\right)L_p,\\
 0\le \ell(Q)-\ell(Q_*)&\le\ell(Q_0)\le 2(R-2)L_p. \tag{1}
\end{aligned}
$$
The first line makes no Mellin order assumption. If both original Mellin orders are at least $R$, then $Q_0=0$. In particular for $R=4$ the only quotient length specifically eliminated by the extra central two zeros is bounded by $4L_p$, independently of $m$. This assertion concerns the denominator quotient, not the valuation of an arbitrary determinant after changing its entries.

For every minor $\Delta$ of the original $N$-row matrix, including the nonzero full-column tail minor from PoolJet R1, we have
$$
  v_p(\Delta)\ \ge -\ell(Q). \tag{2}
$$

**Common pool theorem.** For sufficiently large $X$ there exists one fixed pool and a set $\mathcal P_X$ of eligible ordinary study primes in $[X^\epsilon,X]$ whose weighted mass misses at most $O(L^{3/4})$ from the entire eligible ordinary set in this interval. Every pool center is non-Teichmuller at every retained prime. For this pool, unconditionally at depth $R=4$ (indeed any fixed $R\ge2$),
$$
 \sum_{p\in\mathcal P_X}\ell(Q_p)\log p
       \ll_R m X L^{3/4}=o(mX\log X). \tag{3}
$$
The same bound holds with $\max(0,-v_p(\Delta_X))$ in place of the length for one fixed nonzero full-column native tail minor $\Delta_X$, chosen independently of $p$. Under simultaneous infinity at all these primes, the extra central zero condition removes only the central contribution in (1), whose total bound is $O_R(X\log X)$, not order $mX\log X$. We count the specified native place, not every conjugate place of the marking field.

## 2. Integral tame action and uniform individual clearing

Write $b_i=\omega_i(1+p)^{h_i}$, $\omega_i$ Teichmuller, $h_i\in\mathbf Z_p^\times$. The tame idempotents are integral; use $\chi$ to denote the tame character of a block, with the convention in which $[b_i]-1$ acts on that block by
$$
 D_{\chi,i}(T)=\chi(\omega_i)(1+T)^{h_i}-1.
$$
Taking inverse characters instead makes no difference. On a finite native jet, $T$ is an integral topologically nilpotent operator, since the invariant formal logarithmic coordinate has eigenvalues $(1+p)^n-1$ for $1\le n\le N$. Thus evaluation of $\mathcal O[[T]]$ is well-defined and integral. If $\chi(\omega_i)\ne1$, $D_{\chi,i}$ is a unit of $\mathcal O[[T]]$. Otherwise it is $T$ times a unit, as $h_i$ is a unit. The inverse product has the Laurent expansion
$$
 S_{\chi,\mathbf r}(T)=\prod_i D_{\chi,i}(T)^{-r_i}
 =\sum_{j=1}^R a_{\chi,\mathbf r,j}T^{-j}
      + B_{\chi,\mathbf r}(T),\quad
 a_{\chi,\mathbf r,j}\in\mathcal O,\ B_{\chi,\mathbf r}\in\mathcal O[[T]].
 \tag{4}
$$
This is a Laurent expansion in the group-algebra variable, not a Taylor expansion in the native parameter. In particular the $a$ are scalars constant on the entire native jet.

For clarity we recall the finite inverse estimate of PoolJet R1 §5. On a tame block of rank $q\le \lfloor N/(p-1)\rfloor+1$, the valuations of the characteristic roots of $T$ are $1+v_p(n)$. Because $N<p(p-1)$, at most one $n$ in a given tame class is divisible by $p$ and none by $p^2$. Their sum is at most $\lfloor N/(p-1)\rfloor+2$ and their maximum is at most 2. For an integral operator with nonzero characteristic roots having positive valuations, let their sum be $A$ and maximum $B$. The coefficients up to degree $j-1$ of the reciprocal characteristic polynomial have valuations at least $-A-(j-1)B$. If $P$ is the characteristic polynomial and $U$ is that truncated reciprocal, $(1-UP)/Z^j$ is a polynomial whose evaluation at the operator equals its inverse $j$th power by Cayley-Hamilton. Hence $p^{A+(j-1)B}T^{-j}$ is integral on the block. We obtain, for every $\chi$, every $j\le R$, and the actual integral native row,
$$
 p^{L_p}\,T^{-j}P_\chi f_d^{[N]}\in V. \tag{5}
$$
Here $P_\chi$ denotes the integral projection. Equations (4) and (5) clear every column by $p^{L_p}$, even without primitive tame generators. The same statement holds for the projections of all columns.

## 3. The only central bad vectors

The actual R32 comparison gives $T^{-2}P_0 f_d$ integral in the full native formal disk. Here is explicitly how the unit statement passes to the full row in this projected situation. Project the integral unit measure to its trivial tame component, divide it by $T^2$ and take its centered Amice transform in the original ordinary frame. Apply R32's norm recovery
$$
 V(Z)\longmapsto\sum_{a\ge0}u^a\big(V([\pi^a]Z)-V(O)\big),
 \qquad u=(p/d)/\bar\pi
$$
(with $(p/d)$ the original quadratic character). It preserves integral coefficients, commutes with the tame projection and with $T$; it is coefficientwise convergent on positive-degree jets since $\pi$ has positive valuation. The defining identity $f_d^\times=f_d-u f_d\circ[\pi]$ then gives the assertion by telescoping and uniqueness of the centered inverse. The identical argument gives $T^{-j}P_0 f_d$ integral for all $j\le R$ if the actual Mellin order is at least $R$. Centering is harmless because all operators act on positive-degree coefficients and the original row is centered.

Now (4), in the trivial block, has negative powers of order at most $R$. Its coefficients are integral, and its terms with $j\le2$ applied to $P_0 f_d$ are integral, as is the $B$ term. Thus the images of **all** columns in the trivial tame quotient are generated inside $V_F/V$ by just the classes
$$
  T^{-j}P_0 f_d^{[N]},\qquad 3\le j\le R,\quad d=137,219 . \tag{6}
$$
These are at most $2(R-2)$ generators, each killed by $p^{L_p}$ by (5). This proves the bound on $\ell(Q_0)$. Under order at least $R$ all these classes are zero. The kernel of the surjection $Q\to Q_*$ injects into $Q_0$ by the trivial tame projection, since the ambient quotient is a direct sum of the tame blocks. This proves the second line of (1), including the sign.

This argument does not pretend that the actual dimension of the span in (6) equals its upper bound. Nor does it compare two hypothetical values of the same arithmetic determinant. It bounds the actual quotient length that can be attributed to the trivial tame component alone.

## 4. Small-index centers and the nontrivial tame blocks

For a tame character of exact order $e$, the condition $\chi(b_i)=1$ is equivalent to $e\mid I_p(b_i)$: write $b_i$ as a power of a generator of the cyclic group $\mathbf F_p^\times$. Therefore every column supported entirely on the $g$ small-index centers is integral on every tame block of order $e>H$. On the remaining nontrivial blocks, (4) shows that the images of all such columns together lie in the span of the at most $2R$ classes
$$
  T^{-j}P_\chi f_d^{[N]},\quad 1\le j\le R,\quad d=137,219
$$
for each $\chi$. There are at most $\sum_{e=2}^{H}\varphi(e)$ such nontrivial characters (some orders do not divide $p-1$). By (5) each class is killed by $p^{L_p}$. The $m-m_g$ remaining columns contribute at most one generator each to the nontrivial-block projection of the quotient, each also killed by $p^{L_p}$. Taking lengths proves the first line of (1). This uses the actual full integral row, not a separate fictitious measure on the nontrivial characters.

For (2), diagonalize the rectangular jet matrix over the DVR after clearing by $p^{L_p}$, using unimodular row and column matrices. Undo the common clearing: the nonzero elementary entries are $p^{s_i}$ with integers $s_i$ (unit factors absorbed). The image modulo the integral ambient lattice has length $\sum_i(-s_i)_+$. Every minor of the diagonal rectangular matrix has valuation at least minus that sum. The same holds after the unimodular operations by Cauchy-Binet and integrality of their entries. This proves (2) for every row and column choice simultaneously. It is stronger than bounding each bad column's clearing exponent and multiplying by the column count.

## 5. Average index control on the entire ordinary study interval

The candidate list $\mathcal B$ is the same ray of rational primes in $[y/2,y]$ throughout $[X^\epsilon,X]$. Use the character estimate already proved in R32 §A single dilation, equation (3) and following paragraph: in each dyadic subblock $[U,2U]$ outside $U^{18/C+o(1)}$ exceptional primes all nontrivial character averages over $\mathcal B$ have absolute value $O(L^{-4})$. The estimate is uniform over these subblocks because $\log U\asymp_\epsilon L$. We use the estimate for **all** characters, not only the primitive-root indicator. Outside another $O(U/L^2)$ primes in each block one has $\tau(p-1)\le L^3$, by the elementary bound $\sum_{n\le2U}\tau(n)\ll U\log U$. The total weighted mass $w_p=\log p/p$ lost by these two exclusions is $O(1)+o(1)$ over the $O(L)$ subblocks, since $18/C<1$ and $U\ge X^\epsilon$. Fixed bad primes are below the interval for large $X$.

For a remaining prime, let $a_p$ be the proportion of candidates with index $I_p(b)>H$. For any divisor $e\mid p-1$, the indicator that $e\mid I_p(b)$ is the average of the $e$ characters of order dividing $e$ evaluated at $b$. Thus
$$
 a_p\le\sum_{\substack{e\mid p-1\\e>H}}\big(1/e+O(L^{-4})\big)
      \le\sum_{\substack{e\mid p-1\\e>H}}1/e+O(L^{-1}). \tag{7}
$$
This is a union bound (take $e=I_p(b)$ if the index exceeds $H$). It is not an independence hypothesis.

On one subblock, for $H<e\le\sqrt U$ the Brun-Titchmarsh bound gives at most $O(U/(\varphi(e)\log U))$ primes $p\equiv1\bmod e$ up to $2U$. Consequently their total weighted contribution to (7), summed over $e$ in that range, is $O(\sum_{e>H}1/(e\varphi(e)))=O(H^{-1/2})$. The last elementary bound follows from $\varphi(e)\ge\sqrt{e/2}$: on prime powers, $\varphi(q^a)^2/q^a=q^{a-2}(q-1)^2\ge1$ except possibly $q=2,a=1$, which contributes $1/2$, and multiply. For $e>\sqrt U$ the pointwise sum is at most $\tau(p-1)/\sqrt U\le L^3/\sqrt U$. The total weight of a dyadic subblock is $O(1)$ by Chebyshev's bound. Summing (7) over all remaining eligible study primes yields
$$
 \sum_p w_p a_p\ll L H^{-1/2}+1. \tag{8}
$$

Take $H=\lfloor L^{1/2}\rfloor$ (rounding does not affect the estimates). Choose a uniform $k$-subset of $\mathcal B$. If $g_p$ is its number of small-index centers, the expectation of $1-g_p/k$ is exactly $a_p$. At each prime the probability of including any Teichmuller candidate is at most $k\eta_X$ with $\eta_X\ll L^{1-C/2+o(1)}$ by R32 (2) uniformly on the interval. Thus the expectation of the sum of the weighted bad-center fractions plus the weighted indicators of any Teichmuller candidate is $O(L^{3/4})$. There exists one tuple satisfying that combined bound. Remove primes having any Teichmuller candidate in this tuple and retain the other eligible study primes not previously excluded. This gives
$$
 \sum_{\text{eligible }p\notin\mathcal P_X}w_p=O(L^{3/4}),
 \qquad
 \sum_{p\in\mathcal P_X}w_p(1-g_p/k)=O(L^{3/4}). \tag{9}
$$
The weight statement is only over the stated interval. R32 supplies eligible ordinary weighted mass $\gg L$, so almost all of that mass is retained. No assertion about a fixed pool at all scales is made.

## 6. One determinant, actual denominator and the residual budget

For fixed $R$,
$$
 \frac{m-m_g}{m}
   =1-\prod_{j=0}^{R-1}\frac{g+j}{k+j}
   \le R(1-g/k).
$$
This follows from the union bound for products of numbers in $[0,1]$ (and also holds for $g=0$). Furthermore $\sum_{e\le H}\varphi(e)\le H(H+1)/2=O(L)$. On the interval $p\le X$, $L_p\ll_R X/p$ for large $X$. Combining (1) with (9),
$$
\begin{aligned}
 \sum_{p\in\mathcal P_X}\ell(Q_p)\log p
 &\ll_R X\left[m\sum_{p\in\mathcal P_X}w_p(1-g_p/k)
        +(H^2+1)\sum_{p\in\mathcal P_X}w_p\right]\\
 &\ll_R X(mL^{3/4}+L^2)\ll_R mXL^{3/4}.
\end{aligned}
$$
The final step uses $m\asymp_R L^R$, $R\ge2$. This is an **unscaled** bound on the actual native denominator quotient; no charge for an artificially chosen common scalar has been subtracted. It works even for $R=4$ without the order-four assumption.

PoolJet R1 §3–4 proves the quantitative tail-rank estimate for every tuple of distinct ray primes in this interval, using the actual surviving poles of the two original rows. Apply that estimate to the tuple just selected, obtaining a nonzero full-column minor on one fixed high-degree window. If desired, discard primes above that window's lower endpoint $h$, losing only $O(\log\log X)$ further weight as in PoolJet R1 §6. Inequality (2) on the unscaled minor proves (3)'s assertion for this particular $\Delta_X$. The argument actually bounds all other minors too.

Finally, the second line of (1) gives
$$
 \sum_{p\in\mathcal P_X}(\ell(Q_p)-\ell(Q_{*,p}))\log p
       \ll_R (R-2) X\log X.
$$
At $R=4$, simultaneous original usual-primary infinity makes this difference exactly zero. But even without that assumption, the entire possible denominator contribution of the central two additional Laurent powers is controlled by only four fixed vectors per prime, not by the number $m$ of columns. Thus the previous order-$mX\log X$ saving against a scalar clearing cannot be regarded as a gain supplied specifically by the simultaneous-infinity hypothesis. Almost the full saving against that scalar is already available for the same depth-four linear matrix unconditionally.

This is an obstruction to a particular accounting argument, not a prohibition on a sharper determinant proof: positive valuations and global correlations of the actual minors are not controlled by the length bound. Nonlinear columns also require a new proof; (6) is a linear span statement and does not directly bound products of germs. At other finite places (especially primes dividing dilation eigenvalues outside the selected interval) and at the complex embeddings, no new global net estimate is supplied here. Do not infer G1 or G2.

## Inputs and scope

- 93e06dda R32, 46fab499cfa58a69cb87482e519ea0d18d93b64f: original measure, ordinary comparison, character estimates and full norm recovery.
- PoolJet R1, c2259c48e0290a14c199e62080ce6da016119ba4: exact-depth columns, native tail-rank bound and all-block individual finite-jet inverse bound (recalled above).
- Standard Brun-Titchmarsh, Chebyshev, and DVR Smith theory. No unpublished external theorem, numerical assertion, or new Lean axiom is used. The original usual-Selmer-to-Mellin order comparison is inherited from the stated repository inputs, not independently reproved in this session.
