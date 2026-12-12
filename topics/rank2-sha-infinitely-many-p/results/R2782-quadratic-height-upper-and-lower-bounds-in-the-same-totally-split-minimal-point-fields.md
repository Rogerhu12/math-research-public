# R2782 — Quadratic height upper and lower bounds in the same totally split minimal point fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-quadratic-height-upper-and-lower-bounds-in-the-same-totally-split-minimal-point-fields.md)。以下保留全部证明正文。

# Quadratic height upper and lower bounds in the same totally split minimal point fields

Fix $E/\mathbf Q$ and a finite set $S$ of good primes. Put
$$
A_\ell=\#E(\mathbf F_\ell),\qquad
V_S=\sum_{\ell\in S}\frac{\ell\log\ell}{(\ell-1)A_\ell}.
$$
Let $n$ be a sufficiently large odd integer prime to every $\ell A_\ell$ in $S$, and let $\pi:X\to E$ be a locally soluble $n$-covering whose usual class has exact period $n$. There exists a point $R$ of degree exactly $n$ over $\mathbf Q$ such that each $\ell\in S$ splits completely in its field, its normal closure has group $S_n$, and its image $Y=\pi(R)$ has trace zero and
$$
\hat h(Y)\le n^2V_S+O_{E,S}(n\log(2n)). \tag{1}
$$
Conversely for every degree-$n$ point $R$ whose field splits completely at $S$, with $Y_i$ the image conjugates counted from the $n$ embeddings and $\bar Y=\sum_iY_i/n$, one has
$$
\hat h(Y_i-\bar Y)\ge \tfrac12 n^2V_S-O_{E,S}(n\log(2n)). \tag{2}
$$
In particular both estimates apply to the point in (1). This gives a quantitative height upper bound in the actual splitting condition used in R2746.

## A local divisor in the prescribed line bundle

Write $L$ for the covering line bundle. At $\ell\in S$, choose a local origin on $X$ by local solubility. The depth-one disks in $E(\mathbf Q_\ell)$ are its $A_\ell$ reduction classes. Each disk divides into $\ell$ at the next integral depth. Choose $n$ distinct points spread over this tree such that at depth $k\ge1$ the occupation numbers differ by at most one among its $A_\ell\ell^{k-1}$ disks. For example number the initial disks and the children in each disk, using mixed-radix digits of the integers $0,\ldots,n-1$ in order of increasing depth. The local sum of the chosen points can be matched to the given class in $\operatorname{Pic}^n$ by a common translation because $[n]$ is an automorphism of $E(\mathbf Q_\ell)$: it is invertible on both $E(\mathbf F_\ell)$ and the formal group. This keeps every pairwise depth unchanged.

Call the resulting local points $T_i$. For points with the same reduction let $v_{ij}$ be the valuation of their parameter difference in any smooth coordinate of the residue disk; put $v_{ij}=0$ for different reductions. Write $b_i=\sum_{j\ne i}v_{ij}$ and $r_i=\max_{j\ne i}v_{ij}$. Counting shared disks by depth gives
$$
b_i\le\sum_{k\ge1}\left(\left\lceil
\frac{n}{A_\ell\ell^{k-1}}\right\rceil-1\right)
\le\frac{n\ell}{A_\ell(\ell-1)},\qquad
r_i=O_\ell(\log(2n)).
$$

The local divisor of the $T_i$ belongs to $|L|$, so choose a section $s_\ell$ inducing it and primitive on the smooth model. Its divisor has no vertical component. In the integral disk of $T_i$ it factors as a unit times the linear factors for the roots with that reduction. This follows by removing their horizontal sections in the complete regular local ring; there is no remaining horizontal or vertical divisor there. In a local coordinate centered at $T_i$, substitute $t=\ell^{r_i+1}z$. After dividing out $\ell^{b_i+r_i+1}$ the section reduces to a nonzero scalar times $z$ modulo $\ell$. Consequently every section congruent to $s_\ell$ modulo $\ell^{H_\ell}$, where
$$
H_\ell=2+\max_i(b_i+r_i),
$$
has a simple local zero in each of these disjoint smaller disks by Hensel's lemma. Its $n$ local zeros are distinct rational points, whether or not their original reductions were distinct.

## Global realization and its height

Prescribe these classes and the three auxiliary squarefree residues of R2778 at good primes outside $S$. By the spanning basis and lattice rounding there, an output rational section $s$ with these residues has finite norms at most one. In the notation of that result its archimedean log norm is at most
$$
-B_0+C_E\log(2n)+\sum_{\ell\in S}H_\ell\log\ell+O_{E,S}(1).
$$
Here the coefficient of the modulus logarithm is exactly one: rounding used $hn$ times the basis radius. The three auxiliary residues force one closed point and full symmetric normal group. Applying the exact height identity (3) of R2778, its image height is bounded by $n$ times the displayed bound with $B_0$ added back. The local depth estimate now proves (1).

## Lower bound from all residue depths

For the conjugates of any such $R$ the variance identity gives
$$
\hat h(Y_i-\bar Y)=\tfrac12\sum_{j,k}\hat h(R_j-R_k)
$$
because the covering multiplies differences by $n$ and its orbit has size $n$. The diagonal global heights are zero. At $\ell\in S$ all the $R_j$ are local rational points. At each depth $h$ their number of distinct-index ordered collisions is at least $n^2/(A_\ell\ell^{h-1})-n$ by Cauchy–Schwarz. Sum this up to $h$ of order $\log_\ell n$ and use the nonnegative remaining collisions; the local sum over distinct ordered pairs is at least
$$
\frac{n^2\ell\log\ell}{A_\ell(\ell-1)}-O_\ell(n\log(2n)).
$$
This quantity uses the good local Néron normalization, in which each shared depth contributes $\log\ell$.

All other good finite contributions are nonnegative. At a potentially multiplicative place pass to geometric split Tate reduction. The intersection part is nonnegative, and the sum of the circular Bernoulli kernel over all ordered pairs, including the diagonal, is nonnegative by its nonnegative Fourier coefficients. Omitting the $n$ diagonal Bernoulli terms loses at most $n\log^+|j(E)|_v/12$. Potentially good places have nonnegative local functions after base change. At infinity the Elkies lower bound for the sum of the normalized local Néron function over distinct pairs is $-\tfrac12 n\log n-O_E(n)$. It applies to the orbit on the torsor by choosing any complex origin. These estimates, summed over the places of a normal splitting field and normalized absolutely, prove (2).

The local condition in (1) is fixed independently of the study prime. It increases the general $O_E(n\log n)$ bound to quadratic order, and the lower estimate exhibits the same $V_S$ with half the leading coefficient. The inequalities alone do not force the usual class to vanish.

## Sources

- [R2778, the short rational basis and section realization at prescribed good places](../notes/2026-12-12-small-symmetric-splitting-points-on-every-odd-elliptic-selmer-covering-including-multiplicative-reduction.md).
- [R2746, minimum-degree splitting over one fixed totally split field](../notes/2026-12-12-a-uniform-quadratic-height-gap-for-every-nonzero-usual-sha-class-on-one-fixed-totally-split-field.md).
- M. Baker and C. Petsche, [*Global discrepancy and small points on elliptic curves*](https://arxiv.org/abs/math/0507228), for archimedean and Tate pair energies and totally local fields.
- R. Rumely, [*The Fekete–Szegő theorem with local rationality conditions on curves*](https://arxiv.org/abs/1203.1213), for capacity and splitting with varying degrees. The section construction above fixes the original minimum degree and covering line bundle.
