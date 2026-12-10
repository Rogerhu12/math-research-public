# R1661 — All derivative content at each precision and the normalized length formula

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-derivative-content-at-each-depth-and-the-normalized-length-formula.md)。以下保留全部证明正文。

# The full derivative content at each depth and the normalized length formula

**Proved.** Use the notation of [the all-length theorem](../notes/2026-12-10-all-original-primary-lengths-from-the-actual-heegner-derivatives-in-arbitrary-residual-dimension.md), with $n=2k>0$. Fix $M\ge1$ and use only primes deep to $M$ with primitive negative point reduction. For each $m\ge1$ let $v_m(M)$ be the largest $0\le b\le M$ such that every actual class of size $m$ on these primes reduces to zero at precision $b$. Write
$$
                         \nu(M)=\min_{m\ge1}v_m(M).
$$
This is the content of **all** first-derivative products, with no bound on the number of distinct conductors. Then without a nonvanishing assumption
$$
 \begin{aligned}
 v_m(M)&=\nu(M) && (m\ge 2k+1),\\
 v_{2t-1}(M)=v_{2t}(M)&=\min\left(M,\nu(M)+\sum_{i=t}^{k}a_i\right)
                                      &&(1\le t\le k).                \tag{1}
 \end{aligned}
$$
In particular $v_1(M)=\min(M,v_p(\gamma_p))$. The function $\nu(M)$ is nondecreasing. Thus with $\nu_\infty=\sup_M\nu(M)$ in the extended nonnegative integers,
$$
                    v_p(\gamma_p)=\nu_\infty+\sum_{i=1}^k a_i .     \tag{2}
$$
A nonzero product at any fixed depth determines $\nu(M)<M$ there. To replace $\nu_\infty$ by a finite number one needs uniform control as the depth grows, not just a single such product.

## The first nonzero size after division

If $\nu(M)=M$ there is nothing to prove at this depth. Otherwise divide every class by the common block $\nu(M)$ in the sense of the coefficient inclusions in the all-length theorem. The resulting system at precision $M-\nu(M)$ has nonzero reduction somewhere. It has the same sign, local conditions and finite-to-transverse comparisons, including comparisons with new primes still deep to $M$. All arguments below use this one prime set.

Let $r$ be the least size with a nonzero residual class $X$ on a tuple $J$. The class for the empty tuple is zero by the conductor-one normalization. Thus $X$ is ordinary and strict at its support. Even $r$ is impossible since the old negative point is primitive at every retained prime. The rank argument gives $r\ge d-1$; the opposite switched group at $J$ is zero, since a negative class detected together with $X$ would contradict reciprocity against the next derivative. Consequently on removing any $v\in J$ the negative switched group becomes one line with nonzero finite value at $v$. These statements only use the proof for a nonzero residual tuple in the all-length theorem, not its size. In particular one may replace $v$ by a new prime with **any** prescribed positive row not annihilating $X$, retaining nonvanishing by detecting the negative line simultaneously. Old and new primes can all have the required extra depth.

If $r\ge d$, use $d$ successive replacements, always keeping the rows assigned by previous replacements. Require the next row both to avoid their span and to be nonzero on the current nonzero class. Two proper subspaces cannot exhaust the dual. The resulting $d$ independent rows kill the final class because it is ordinary and strict (minimality of $r$ holds for the whole prime set). This is impossible. Thus $r=d-1=2k+1$. A nonzero residual class at any size can be propagated to the next size by a fresh prime with nonzero finite evaluation, so every larger size has a nonzero residual product too.

## Retaining the exact precision

Apply the two truncated arguments in the all-length theorem to the divided system. At any level $b\le M-\nu(M)$, reduction is defined simultaneously on these same primes. The descending free-subgroup argument gives vanishing through size $2t$ if $b\le\sum_{i=t}^k a_i$. If the sum is finite and $b$ is greater, replace the residual nonzero tuple just obtained by a Vandermonde tuple **still deep to $M$**. All choices are available because residual evaluations can be imposed with this extra depth. If either size $2t-1$ or size $2t$ vanished universally at level $b$, the ordinary strict classes on the next odd subsets would be killed by $p^{a_t}$; subtract this precision and continue up to the terminal tuple, exactly as in the upper-bound proof. That would kill the nonzero residual reduction on the tuple. This proves the two thresholds for the divided system. Under coefficient inclusion a class with vanishing depth $h$ has depth $\nu(M)+h$, truncated at $M$. This proves (1).

A higher-depth prime set is contained in each lower one, and the genuine classes reduce compatibly. Thus $\nu(M)$ cannot decrease. A probe having primitive rational row as well as primitive negative point row can be chosen at any depth, so the one-prime scalar ideal is unchanged by this choice of primes. Passing to the limit in the $t=1$ equality gives (2). In particular if the original primary is finite then unbounded common content is the **only** additional reason for vanishing of the one-prime scalar in this formula. The argument alone does not establish that either summand in (2) is finite.
