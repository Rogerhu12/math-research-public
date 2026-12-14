# R3951 — The exact quadratic cost of one genuine old-pole configuration in the unpadded elliptic determinant comparison

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-exact-quadratic-cost-of-one-genuine-old-pole-configuration-in-the-unpadded-elliptic-determinant-comparison.md)。以下保留全部证明正文。

# The exact quadratic cost of one genuine old-pole configuration in the unpadded elliptic determinant comparison

Use the unpadded determinant of the [reference-content comparison](../notes/2026-12-14-exact-finite-place-cancellation-against-the-genuine-rank-zero-reference-in-the-truncated-determinantal-content-of-the-original-elliptic-moment-matrix.md). Let $a_k=cD^{6k}G^{(6k)}(0)/(6k)!$ with $D$ a positive integer and $G$ the original unshifted conductor-$90$ source. The common Néron lattice is $\Omega\mathcal O$ for $\mathcal O=\mathbf Z[\omega]$. Put $\chi=\chi_{-3}$ and $d=|(\mathcal O/90)^\times|/90^2=12/25$. Retain exactly the row scalers $U_i$ of that comparison, with the ramified prime $3$ in $S$. In the actual Cauchy–Binet expansion of the original term
$$
                \det(U_i U_j a_{i+j+1})_{0\le i,j<n}
$$
take the one tuple consisting of the $n$ nearest primitive old pole orbits modulo the six units; ties may be settled arbitrarily. Denote this complex summand by $V_n$. Then
$$
 \lim_{n\to\infty}\frac{\log |V_n|}{n^2}
   = C_* =
       6\log\frac{90D}{|\Omega|}
       +3\log(2\pi d)-3\frac{L'(1,\chi)}{L(1,\chi)}
       +6\sum_{\ell\in S,\ \chi(\ell)=-1}
                       \frac{\ell\log\ell}{\ell^2-1}.                  \tag{1}
$$
In particular $C_*>0$. This is a lower bound for an estimate that takes absolute values of the separate summands, valid at every large size including the unbounded nonzero-minor indices. It gives no lower bound for the signed determinant itself.

For the scalar comparison $|\det M_A|/L_C(n)$ in the reference-content calculation, the logarithmic cost of this single absolute summand after division by the actual reference content is
$$
             (6+12\log2+C_*+o(1))n^2.                                 \tag{2}
$$
The conditional obstruction to be beaten there is $(12\log2+o(1))n^2$. Thus the absolute expansion at the original complex place cannot yield the strict upper constant, even after discarding the artificial positive square and dividing by the genuine truncated reference content. With an identical common old lattice and argument scale, a primitive rank-zero residue weight of modulus one has the same constant in (1). The equality of complex costs does not identify the untruncated vertical factors of two evaluated determinants.

## One configuration and its limiting energy

The primitive old poles are $z=\Omega\alpha/90$ for $(\alpha,90)=1$. Combining the six associates in the Taylor coefficient is legitimate since their residues transform by the tautological unit character. Their terms are equal, and the combined residue is nonzero. In the absolutely convergent positive weights used here the Cauchy–Binet nodes are
$$
                       \lambda_\alpha=(90D/\Omega\alpha)^6 .
$$
The coefficient at this node for the shift by one has modulus a fixed positive constant times $|\alpha|^{-7}$. Thus the absolute coefficient product for the displayed configuration has logarithm $O(n\log n)$.

The number of these orbits up to radius $R$ is
$$
                   n(R)=c_0R^2+O(R+1),\qquad
                   c_0=\pi d/(3\sqrt3).
$$
This is the ordinary lattice-point estimate in the fixed primitive classes modulo $90$, using covolume $\sqrt3/2$. Ties at the outer circle have size $O(R+1)$. After restoring the six associates and scaling by $R$, the empirical measure converges to normalized area on the unit disk for every such increasing configuration. In the double sum for the squared Vandermonde one can use the logarithmic kernel as well. To verify this, write the kernel as six pairwise logarithms and two single-variable logarithms, using
$$
 |z^{-6}-w^{-6}|
     =\frac{\prod_{\epsilon\in\mu_6}|z-\epsilon w|}
                   {|z|^6|w|^6}.
$$
Delete pairs in the same orbit. Different unscaled lattice points are at least one apart. Each disk of scaled radius $h$ contains $O(1+R^2h^2)$ points. Summing in dyadic disks down to $1/R$ bounds the normalized near-diagonal error at a truncation $\delta$ by $O(\delta^2(1+|\log\delta|)+(\log R)^2/R^2)$. The same estimate handles either single logarithm near zero. The discarded same-orbit pairs have no contribution to the limiting integral of any fixed bounded truncation.

For independent uniform disk points $z,w$ their angular average of $\log|z^{-6}-w^{-6}|$ is $-6\log\min(|z|,|w|)$. Since $|z|^2,|w|^2$ are uniform on $[0,1]$, its full average is $9/2$. Using $\log R=\tfrac12(\log n-\log c_0)+o(1)$ and counting each unordered pair twice gives for the unscaled determinant summand before its finite row multipliers
$$
 \frac1{n^2}\log |\text{summand}|
   =-3\log n+6\log(90D/|\Omega|)+3\log c_0+\frac92+o(1).             \tag{3}
$$

## The common finite row scale

For $w=6i$ let $b_{\rm sp}^{\rm all}(w)$ denote the split part of $w!$, including split primes of $S$. Replacing its exponents by $\lfloor w/(p-1)\rfloor$ changes the logarithm by $O(\sqrt w\log(2w))$ by the split-floor estimate in the reference-content calculation. The prime number theorem in the two reduced classes modulo three gives
$$
 \sum_{p\ne3}\chi(p)v_p(w!)\log p
      = w\sum_{p\ne3}\frac{\chi(p)\log p}{p-1}+o(w).
$$
For example for $p^j$, $j\ge2$, pass to the limit by absolute summability of $\log p/p^j$. For the first powers write the floor sum over $k\le w$ using $\sum_{p\le w/k}\chi(p)\log p$. The fixed-modulus prime number theorem with its usual decaying error, or partial summation after interchanging the order, makes the tail from primes above a cutoff $Y$ of this signed average $o_Y(1)$ uniformly in the limiting normalized sum. Explicitly the tail is bounded by $|\theta_\chi(Y)|/Y$ plus a constant times $\int_{Y/2}^\infty \sup_{v\ge t}|\theta_\chi(v)|/v\,dt/t$, where $\theta_\chi(x)=\sum_{p\le x}\chi(p)\log p$; both tend to zero.

The Euler log derivative gives
$$
 \sum_p\frac{\chi(p)\log p}{p-1}
       =-\frac{L'(1,\chi)}{L(1,\chi)}
                   -2\sum_{\chi(\ell)=-1}\frac{\log\ell}{\ell^2-1}.
$$
The inert sum cancels the additions $\lfloor w/(\ell^2-1)\rfloor\log\ell$ in $U_i$ up to $o(w)$, by absolute convergence. The ramified prime has a full row exponent and hence contributes $w\log3/4$ beyond half the factorial. Each excluded inert prime receives the extra slope $\ell\log\ell/(\ell^2-1)$. It follows that
$$
 \log U_i=\tfrac12\log((6i)!)+
 6i\left(-\tfrac12L'(1,\chi)/L(1,\chi)+\tfrac14\log3+
       \sum_{\ell\in S,\ \chi(\ell)=-1}\frac{\ell\log\ell}{\ell^2-1}\right)+o(i).
$$
Twice summing over $i<n$ and using Stirling gives the term $3\log n+3\log6-9/2$ after division by $n^2$, in addition to six times the parenthesized constant. Combining with (3) proves (1).

For an elementary lower bound, $L(1,\chi)>1/2$ by grouping $3k+1,3k+2$; similarly $L'(1,\chi)\le(\log2)/2$ since $\log x/x$ decreases at all the pairs with $k\ge1$. Thus $L'(1,\chi)/L(1,\chi)\le\log2$. The positive real period of $y^2=x^3+1$ for $dx/(2y)$ is $\int_{-1}^\infty dx/\sqrt{x^3+1}\le5$, by integrating on $[-1,0],[0,1],[1,\infty)$ separately. Scaling to $225$ contracts it; a generator of the hexagonal lattice has length no larger than this real period. Therefore (1) is strictly positive.

Finally $\log(c_nP_n^3)^n=(18+o(1))n^2$. The reference-content formula gives $\log L_C(n)=(12-12\log2+o(1))n^2$, including the subquadratic contribution from smaller primes. Expanding the modified determinant into the original term and the mixed entire correction terms includes the configuration from (1) as one actual summand. This proves (2) for the absolute sum. Cancellations among different pole configurations, and between the original term and the entire correction, remain available in the unpadded signed coefficient.
