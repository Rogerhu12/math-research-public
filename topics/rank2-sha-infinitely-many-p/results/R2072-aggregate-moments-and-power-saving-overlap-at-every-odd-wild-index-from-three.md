# R2072 — Aggregate moments and power saving overlap at every odd wild index from three

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-aggregate-moments-and-power-saving-overlap-at-every-odd-wild-index-from-three.md)。以下保留全部证明正文。

# Aggregate moments and power saving overlap at every odd wild index from three

Use the same three curves $A=E_{225}$, $C=E_{25}$ and $R=E_{5625}$ and the exact order $p^n$ orbit of the [individual positivity theorem from index three](../notes/2026-12-11-individual-positive-values-at-every-odd-wild-index-from-three-onward.md). Write $m_D$ for the unweighted counting mean of $L_K(\psi_D\chi,1)$, and $\nu_D$ for the probability measure proportional to these actual values on the primitive characters. For any two distinct curves among these three, uniformly at all sufficiently large inert primes and all odd $n\ge3$, we have
$$
     \sum_\chi \sqrt{\nu_D(\chi)\nu_{D'}(\chi)}
                        \le(\log\log p)^{-1/4+o(1)}.                       \tag{1}
$$
For odd $n\ge10000\log\log p$ the upper bound can be replaced by $(\log p)^{-1/8+o(1)}$. In particular the separation occurs at every fixed odd depth starting at three, in the **original unweighted** orbit before forming the two different central-value probabilities. The two normalizing means are kept separate.

## The aggregate moment comparison

Write $L=\log p,\ B=\log L,\ k=n+1$. Use $H,b_D,K_j,S_p,M_j$ as in [the folded primitive moment](../notes/2026-12-11-primitive-wild-central-values-at-logarithmic-depth-and-separation-at-every-positive-power-of-the-study-prime.md). In particular the Fourier moment at direction $a$ before normalization is $2(pM_k(a)-M_{k-1}(a))/(p-1)$, where
$$
    M_j(a)=\sum_{v\in K_j} b_D(av) S_p(c_D H(av)^2/p^k).
$$
Here $c_D>0$ is fixed, and $|b_D(v)|=H(v)^{-1}$. The proof works with the two choices below.

* For $n\ge3$ use $X=\exp(L\log B/B)$, $d=\lceil100\log B\rceil$.
* For $n\ge10000B$ one can instead take $X=\exp(\sqrt L\,B)$, $d=\lceil100B\rceil$.

In either case take $Y=p^{1/(100d)}$ and retain the split rational primes $X^2<\ell\le Y$ with nontrivial relative cubic phase for the given pair of curves, choosing one prime ideal $\mathfrak l$ above each. Put
$$
 D_\ell=b_D(\mathfrak l)-b_{D'}(\mathfrak l),\quad
 M=\sum_\ell |D_\ell|^2,\qquad
 W(\chi)=\sum_\ell\operatorname{Re}\bigl(\overline{D_\ell}\chi(\mathfrak l)^{-1}\bigr).
$$
The distinct twists here have a nontrivial order-three quotient over $K$. The split rational primes where this quotient is nontrivial have density $1/3$: over $K$ the two nonidentity classes have combined density $2/3$, they are exchanged by conjugation, and the degree-two primes contribute zero to the prime-ideal density. At each retained prime $|D_\ell|^2=3/\ell$. By the prime theorem for this fixed Chebotarev set and partial summation over the interval (both endpoints tend to infinity),
$$
 M=(1+o(1))(\log\log Y-\log\log(X^2))
  =\begin{cases}
         (1+o(1))\log B&\text{in the first choice},\\
         (1/2+o(1))B&\text{in the second choice}.
    \end{cases}                                                           \tag{2}
$$

For each curve compare its moments of $W$ to those of the same statistic on independent unit-circle variables of Poisson parameters $b_D(\mathfrak l)$, with negative first moment $b_D(\mathfrak l)$. Denote this expectation by $E_D^0$. For $0\le t\le 2d$ we claim
$$
        |\mathbb E_{\nu_D}W^t-E_D^0 W^t|\le
       \begin{cases}
         \exp(-c L\log B/B)&\text{in the first choice},\\
         \exp(-100\sqrt L)&\text{in the second choice}
       \end{cases}                                                        \tag{3}
$$
for some fixed $c>0$ and all sufficiently large $p$. The assertions hold for $D'$ with the same $W$.

Here are the details. Expand the moment as a sum over ordered lists of $t$ signed prime directions, with product $a$. Each list has absolute coefficient at most $\prod_i\ell_i^{-1/2}$, since $|D_\ell|/2\le1/\sqrt\ell$. Thus $H(a)\le Y^d=p^{1/100}$, and the total absolute coefficient mass is at most $(4\sqrt Y)^{2d}\le p^{.02}$ for large $p$. Below $H(v)\le X$ the supports of $v$ and $a$ are disjoint. Hence $b_D(av)=b_D(a)b_D(v)$ for each list. The smoothed factor may be replaced by $S_p(0)$ there, with total error saving a fixed power of $p$: the argument is at most $c_D(p^{.01} X)^2/p^4$, the error is bounded by a constant times its cube root, and the crude absolute direction sum below $X$ is $O(X)$.

For either depth range the lower projector contributes $O(p^{-.48})$ to the expanded moment, by the uniform absolute bound $O(\sqrt p+p^{2-k/2})$ for $M_{k-1}$ from the individual positivity theorem. For the upper projector discard $H(av)>p^{1.05}$ with total error $O(p^{-.03})$ by the smoothed tail $O(p^{-.05}+p^{1-k/2})$. In the remaining part $H(v)\le p^{1.06}$. To sum over lists for a fixed $v$ one has the bound
$$
 \sum_{\text{lists}}\left(\prod_i \ell_i^{-1/2}\right)
                      \frac{H(v)}{H(av)}
      \le \left(C(1+L)\right)^t .                                         \tag{4}
$$
Indeed apply the triangle bound one letter at a time. At the current vector $u$, summing $\ell^{-1/2}H(u)/H(u\mathfrak l^{\pm1})$ over both signs costs at most two per supporting prime and $2/\ell$ at each other prime. Every intermediate height is at most $p^{1.07}$, so the number of supporting primes is $O(L)$. The resulting product telescopes exactly. This argument keeps all repeated primes, in particular those that cancel inside the list. It also bounds the sum of the absolute list coefficients times $|b_D(a)|$ by taking $v=1$.

For the first choice, $\log X>L^{.95}$ eventually. The unrestricted count $T^{.96}$ for $X\le T\le p^{1.08}$ in the individual positivity theorem gives total $1/H(v)$ in the tail of (4) at most $O(X^{-.04})$ by dyadic summation. For the second choice use [the unweighted Euler-polynomial estimate (2)](../notes/2026-12-11-a-positive-euler-polynomial-for-the-unweighted-wild-mean-and-aggregate-angular-separation.md), giving $O(\exp(-290\sqrt L))$. The list loss in (4) is at most $\exp(O(B^2))$ in either case. We may now replace the remaining low sum in the main term by the empty-test mean, using the very same estimates at $a=1$ and (4) at $v=1$. Thus before division the moment equals $m_D E_D^0 W^t$ up to the indicated aggregate errors. Use $m_D\ge\exp(-C L/B)$ from the individual positivity theorem in the first case, and $m_D\ge\exp(-10\sqrt L)$ from the unweighted estimate in the second. These give (3).

## Two positive polynomials at opposite arguments

For $T_{2d}(x)=\sum_{i=0}^{2d}x^i/i!$, one has
$$
                 T_{2d}(x)>0,\qquad T_{2d}(x)T_{2d}(-x)\ge1
                         \quad(x\in\mathbf R).
$$
The first assertion follows for $x<0$ by Taylor's theorem with signed remainder. For the second, the odd coefficients vanish, and the positive even degrees through $2d$ have coefficient zero. For $2d<j\le4d$ even, the coefficient multiplied by $j!$ is the alternating sum of $\binom ji$ over $j-2d\le i\le2d$, equal by Pascal's identity to $2\binom{j-1}{2d}>0$.

In the independent model the mean of each summand of $W$ under $D$ is $|D_\ell|^2/2$, since the two parameters have equal absolute value. Under $D'$ the mean is its negative. The variance under either measure is $|D_\ell|^2/2+O(\ell^{-2})$ by the second Fourier coefficient of the Poisson density. Each summand is bounded by $|D_\ell|$. For fixed real $s$ in $[-2,2]$ it follows by Taylor expansion of each factor and independence that
$$
 \log E_D^0 e^{sW}=(s/2+s^2/4)M+o(1),
 \qquad \log E_{D'}^0 e^{sW}=(-s/2+s^2/4)M+o(1).
$$
Indeed $\sum_{\ell>X^2}\ell^{-3/2}=o(1)$. Replacing $e^{\pm W}$ by $T_{2d}(\pm W)$ costs in expectation at most $2^{-2d}(E^0 e^{2W}+E^0 e^{-2W})=o(e^{-M/4})$ by (2). Comparing the polynomial expectations by (3), we conclude
$$
   \mathbb E_{\nu_D} T_{2d}(-W)\le e^{-M/4+o(1)},\qquad
   \mathbb E_{\nu_{D'}} T_{2d}(W)\le e^{-M/4+o(1)} .
$$
The pointwise product inequality followed by Cauchy–Schwarz gives overlap at most $e^{-M/4+o(1)}$. Equations (1) and (2) now give the claimed rates. In particular the true companion quotient divided by its root mean square under the reference distribution tends to zero in reference probability and to infinity in target probability, by the exact likelihood ratio identity. This concerns the full primitive orbits in these positive layers and does not alone force a nonzero coefficient at the trivial character.
