# Removing the spacing loss for powers of one denominator by comparing several local depths

Keep the setup and $H_i,M_k$ of [the simultaneous gap theorem](R2119-simultaneous-gaps-between-arbitrary-powers-of-one-oriented-denominator.md). In particular there are $k$ distinct exponents $d_i$ for actual denominators $B^{p d_i}$ with one common first-label tuple. Put
$$
                    L=\lfloor(\log_2 p)/8\rfloor .
$$

**Theorem.** Suppose $2\le k\le L$ and $2\le d_1<\cdots<d_k$. For every nonzero integral relation $\sum c_i d_i=0$,
$$
           \boxed{\displaystyle
             d_1\log B\ll p^3 M_k\sum_i |c_i| H_i .}                 \tag{1}
$$
If $\log B>C k p$ for a sufficiently large absolute constant $C$, the sharper bound
$$
                         d_1\log B\ll p^{3/2} M_k\sum_i |c_i| H_i     \tag{2}
$$
holds. In (1) and (2) $d_1\ge2$ can be relaxed to $d_1\ge1$ if $B$ is not a single prime, with the same bounds. In (2) the assumption on $\log B$ already suffices even for a single prime. The constants are absolute and effective.

For instance for $D\ge2$, $D\le d_i\le2D$, $H_i\le H_*$ and $3\le k\le L$, there are at most $k-1$ different exponents in that interval as soon as
$$
      D^{(k-2)/(k-1)}\log B >
          C' p^3 M_k k(4k)^{1/(k-1)} H_* .                          \tag{3}
$$
One may replace $p^3$ by $p^{3/2}$ when $\log B>Ckp$. In particular even $k$ consecutive sufficiently large exponents are impossible in the range (3). The term involving reciprocal spacing in the previous theorem is absent, including for fixed small $B$ at a given $p$ as $D$ grows. The bounds concern the actual exponents, without identifying the second labels or prescribing the sizes of gaps.

## 1. The local test

Delete zero coefficients and relabel, keeping at most $k$ indices. This can only strengthen the estimates since the first exponent can only increase and the number of possible label groups can only decrease. We use the same notation for the shortened list. Let $m_q=v_q(B)$ at a pole. In the common normalized embedding write $V_{i,j}$ for the exact product of curve $i$ in color $j$ and $a_i=a_i(q)$ for its second label. Use $w_l$, $1\le l\le k$, from (1) of [the two auxiliary colors theorem](R2119-two-common-auxiliary-colors-and-at-most-one-exceptional-pole-for-all-the-ray-depths.md) with $\epsilon=1/8$, choosing one color for each first row $l$. In particular these are the **same** weights and auxiliary colors for all curves.

Consider the ordinary units
$$
           Z_l=\prod_{i,j} V_{i,j}^{c_i(w_l)_j},
                 \qquad R_l=\prod_i(\sigma_{a_i}G(w_l))^{c_i}.
$$
The first is a unit by the denominator relation and zero sum as in the simultaneous gap theorem. The second is one when $p\equiv1\bmod4$, and is constant within each full second-label tuple otherwise. Thus we have at most $M_k$ groups of poles with a common list of $R_l$.

Suppose in one group that $Z_l=R_l$ as algebraic numbers at every one of these $k$ levels. At a pole $q$ of this group write
$$
                  U_{i,l}=\frac{\prod_j V_{i,j}^{(w_l)_j}}
                                   {\sigma_{a_i} G(w_l)} .
$$
Provided $d_1m_q>v_q(\Delta)$, where $\Delta$ is the common nonzero difference of orders in the two auxiliary colors theorem, its exact valuation formula gives
$$
                   v_q(U_{i,l}-1)=l d_i m_q+v_q(\Delta).
$$
These values are at least one, so the ordinary local logarithm preserves them because $q$ is odd. By the assumed equalities we would have
$$
                       \sum_i c_i\log U_{i,l}=0
                                      \qquad (1\le l\le k).
$$
Hence for every such $l$ the least of the numbers
$$
                            l d_i m_q+v_q(c_i)                       \tag{4}
$$
must occur at least twice. This is impossible. The minimum of $k$ affine functions of one real variable, with distinct slopes, has at most $k-1$ points of multiple attainment. Indeed the minimizing slope strictly decreases across each such point, and no slope can recur after a strict decrease.

Thus every group containing one pole satisfying the displayed depth condition has $Z_l\ne R_l$ for some $l$. When $d_1\ge2$ every pole works by the simultaneous bound $v_q(\Delta)\le1$. When $d_1=1$ omit if necessary the single pole with $m_q=1$ and $q\mid\Delta$. For a composite $B$ this leaves a total mass $\sum m_q\log q\gg\log B$: the omitted $\log q$ is at most $(3/2)\log p+O(1)$ by the size of $\Delta$, and at least $\log(p-1)$ of mass remains. This includes proper powers of one prime, which have no omission.

## 2. A single norm per group

For any group retained in §1 choose one $l$ where equality fails. For all poles in that group one still has $v_q(Z_l-R_l)\ge l d_1m_q$ by the expansion, with no need for equality of exact depths here. The norm of this nonzero difference costs
$$
       \log|\mathrm N_{F/\mathbf Q}(Z_l-R_l)|
                    \ll p^{3/2}\|w_l\|_1 \sum_i |c_i| H_i .
$$
Indeed the individual conjugate absolute logarithms of $V_{i,j}$ cost $O(\sqrt p H_i)$ and those of each leading color cost $O(\log p)$. The weights (1) of the two auxiliary colors theorem have norm $O(p^{3/2})$. Summing one bound for each retained group gives (1).

For (2) instead choose one weight of norm at most eight per level in [the original logarithmic range theorem](R2119-a-logarithmic-range-of-simultaneous-ray-congruences-for-one-nonintegral-invariant.md). We allow a perturbation in each of the valuations (4) since different second labels need not give the same valuation of the leading derivative.

At each pole let $\delta_{i,l}$ be the valuation of the corresponding conjugate of the first derivative coefficient at level $l$, namely $D_l(w_l)$ in (5) of that theorem. Write
$$
              e_q=\sum_{l=1}^k v_q\big(|\mathrm N_{F/\mathbf Q}D_l(w_l)|\big).
$$
Then $0\le\delta_{i,l}\le e_q$ and $\sum e_q\log q\ll kp$. Keep every pole with $m_q>4e_q$. At these poles the logarithms in §1 have exact valuations $l d_i m_q+\delta_{i,l}$. For equality at all levels, at each integer $l$ two distinct lines (4) must then lie within $e_q$ of the unperturbed minimum. This requires a point of multiple attainment of the unperturbed minimum in $[l-1/3,l+1/3]$. Otherwise a single line minimizes throughout, and its difference from any other at the center is at least $m_q/3$ since the slopes differ by at least $m_q$. The $k$ intervals are disjoint, again impossible. Thus each group with a kept pole allows one norm bound as before. The total discarded mass is $O(kp)$, leaving at least half when $\log B>Ckp$. The bounded weights now give (2).

Finally §3 of the simultaneous gap theorem gives a relation with $\max_i |c_i|\le\lceil(4kD)^{1/(k-1)}\rceil$ on any $k$ exponents in the indicated interval. Substitution in (1) or (2) proves the count.
