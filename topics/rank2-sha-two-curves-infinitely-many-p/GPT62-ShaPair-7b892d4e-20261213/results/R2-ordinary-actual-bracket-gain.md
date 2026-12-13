# R2 — Actual two-row bracket gain from ordinary interpolation and its aggregate size

**Status:** proved intermediate consequence of the original ordinary integral measure and depth inputs. This is a finite-place constraint on the pair brackets in R1, not a new prime satisfying usual Sha finiteness. The bound does not assert that the guaranteed divisibility is all the actual divisibility.

## 1. Actual bracket estimate, including the Euler corrections

Retain the actual raw pairs
$$a_j=137^{-j-1}m_{137,j},\quad b_j=219^{-j-1}m_{219,j}$$
of [R1](R1-exact-homogeneous-moment-determinantal-ideals.md). Let $p$ be sufficiently large, good, split, and choose the ordinary place $\pi$ in the convention of [period-balanced R1](../../GPT62-ShaPair-0a6e7b2c-20261213/results/R1-period-balanced-moment-amplification.md), equations (5)–(7). Normalize $v_p(p)=1$. Write $L_{d,p}(T)$ for the integral bounded Mellin transform of the actual trivial tame component of $\mu_d^\times$ in that proof, $T=[1+p]-1$. The input of 93e R32 is that $L_{d,p}\in T^s\mathcal O[[T]]$ with common $s=2$ unconditionally, or common $s=4$ when both original usual $p$-primary groups are infinite. We use precisely this input, not a claim that the two normalized leading coefficients are units.

Let $i,j$ be distinct positive multiples of $p-1$. Write $t_j=(1+p)^j-1$ and $e_j=v_p(t_j)=1+v_p(j)$. For $d=137,219$ let $\langle d\rangle$ be its principal unit factor and define
$$G_d(T)=d^{-1}(1+T)^{-\log_p\langle d\rangle/\log_p(1+p)}\,L_{d,p}(T)/T^s\in\mathcal O[[T]].$$
Indeed the exponent belongs to $\mathbb Z_p$, so its binomial series is integral. The norm/evaluation identity (5) of the cited proof gives, with $\Omega$ the common unit ordinary period and $E_d(j)=1-u_d\pi^j$ the actual Euler factor,
$$G_{137}(t_j)=t_j^{-s}\Omega^j a_j E_{137}(j),\qquad
G_{219}(t_j)=t_j^{-s}\Omega^j b_j E_{219}(j). \tag{1}$$
Here $d^{-j}=\langle d\rangle^{-j}$ because $p-1\mid j$. Each $E_d(j)$ is a unit and differs from $1$ by valuation at least $j$.

Set
$$h_j=\min\{v_p(G_{137}(t_j)),v_p(G_{219}(t_j))\}\ge0.$$
Since $t_i,t_j$ are in the open maximal ideal, the difference quotient of an integral power series at them is integral (termwise factor $X^n-Y^n$, and convergence is ensured by the positive valuations). Consequently, for the determinant $D$ of the two rows $(G_{137}(t_i),G_{219}(t_i))$ and $(G_{137}(t_j),G_{219}(t_j))$, subtraction of one row from the other gives
$$v_p(D)\ge v_p(t_i-t_j)+\max(h_i,h_j).$$
For the first choice of subtraction the retained row contributes $h_i$, for the other it contributes $h_j$; take the larger. This applies also when $D=0$.

The determinant of the rows after dividing their entries by their respective Euler factors differs from $D$ by terms each of valuation at least $h_i+h_j+\min(i,j)$. This follows by expanding the two products and using $E_d(k)^{-1}\equiv1\bmod\pi^k$. Applying (1) now yields the precise actual inequality
$$
v_p(a_i b_j-a_j b_i)\ \ge\
s(e_i+e_j)+\min\{\,v_p(t_i-t_j)+\max(h_i,h_j),\ h_i+h_j+\min(i,j)\,\}. \tag{2}
$$
In particular without knowing either $h_i$ or $h_j$ we have the strictly stronger bracket bound than separate row-content divisibility,
$$v_p(a_i b_j-a_j b_i)\ \ge\
s(e_i+e_j)+\min\{1+v_p(i-j),i,j\}. \tag{3}$$
The identity $v_p(t_i-t_j)=1+v_p(i-j)$ is the usual binomial valuation for odd $p$. The reference moments are units on the trivial branch at these positive indices, so (3) also holds for $A_iB_j-A_jB_i$ of R1.

For projective primitive coordinates, the raw row contents are exactly $s e_k+h_k$ by (1). Subtract their sum from (2) to get
$$
d_{ij}\ge\max\{0,\min(1+v_p(i-j)-\min(h_i,h_j),i,j)\}. \tag{4}
$$
In particular the collision contribution is at least one if one normalized row is a unit. Formula (3) is unconditional under the indicated common depth even if (4) is trivial. No replacement of the original moments by the auxiliary reference is used in deriving these gains.

## 2. Aggregate scale of the explicit pair bonus

Let the index window be all positive even $j\le H$, $H\ge2$. For a split prime $p$ take all distinct unordered pairs $i<j$ in this window with $p-1\mid i,j$. Define the explicit extra budget
$$
B(H)=\sum_{\substack{p\ {\rm split}\\p\ {\rm sufficiently\ large}}}\log p
\sum_{\substack{0<i<j\le H\\p-1\mid i,j}}
\min(1+v_p(i-j),i,j).
$$
This is a lower-bound budget supplied by (3), not the actual total valuation of the brackets. Its size is $O(H^2)$, independently of which study primes satisfy common depth 4.

Indeed, put $M=\lfloor H/(p-1)\rfloor$. The inner sum is bounded above by
$$\binom M2+\sum_{h\ge1}\sum_{1\le u<v\le M}{\bf1}_{p^h\mid v-u}.$$
For each $u$, at most $\lfloor M/p^h\rfloor$ choices of $v>u$ occur, so the double sum is at most $M^2/(p-1)$. This proves an upper bound $C H^2/(p-1)^2$ uniformly in $p$, and the series of $\log p/(p-1)^2$ converges even when summed over all integers $p\ge3$ in place of primes. This proves the asserted scale. The same upper bound applies to any subset of the index window or any subset of the study primes. The proof uses no prime-density conjecture.

In particular these explicit Lipschitz pair bonuses alone do not provide an extra $H^2\log H$ determinant budget in a homogeneous dense index window. The unknown actual pair valuations may be much larger; (3) cannot serve as an upper bound on them. The stronger normalized estimate (4) requires control of the real $h_i,h_j$ on the chosen weight rows if one wants a lower bound on primitive projective congruences. In conjunction with R1 this identifies exactly what is paid by the known interpolation constraints and what remains to be proved about the original pair brackets. G1 and G2 remain open.
