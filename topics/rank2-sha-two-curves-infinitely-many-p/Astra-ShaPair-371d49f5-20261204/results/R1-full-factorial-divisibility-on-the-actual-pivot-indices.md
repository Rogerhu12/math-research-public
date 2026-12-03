# R1: Full split factorial divisibility on the actual original pivot indices

**Proved.** Fix $d=137$ or $219$. We use the first independent minor $D_n$ and its complex/denominator estimates from [the other session's R1](../../Astra-ShaPair-94578025-20261204/results/R1-first-independent-minor-and-complex-height.md), and its bounded integral raw moment representation from [its R2](../../Astra-ShaPair-94578025-20261204/results/R2-ordinary-valuation-of-the-same-nonzero-minor.md). Its exact row indices are $4i$, $1\le i\le n$, and its exact pivot column indices are $4j_s$, $1\le s\le n$. Put
$$
 J_n=\prod_{i=1}^n(4i)!\prod_{s=1}^n(4j_s)!,\qquad
 W_n=2\sum_{i=1}^n i\log i+2\sum_{s=1}^n j_s\log(j_s\vee1).
$$
At **every place above** each sufficiently large prime $p\equiv1\pmod4$,
$$
                         v_p(D_n)\ge v_p(J_n).                        \tag{1}
$$
Valuations are normalized by $v_p(p)=1$. The value on the left is common to all places of the coefficient field above $p$. If $\mathcal P$ denotes these split primes with a fixed finite exceptional set removed, then
$$
 \sum_{p\in\mathcal P}v_p(J_n)\log p=W_n+O_d(n^2).                 \tag{2}
$$
The selected minor and its archimedean estimate are already proved in the cited session; this result adds the exact factorial bound on its actual pivot indices and checks every coefficient-field place.

**The projected falling factorial.** For $a\ge0$ define $(X)_m=X(X-1)\cdots(X-m+1)$, $(X)_0=1$, and
$$
               P_a(X)=\frac14\sum_{\zeta\in\mu_4}(\zeta X)_{4a}.
$$
By fourth-root orthogonality this discards precisely the monomials of degree not divisible by four. Hence $P_a\in\mathbf Z[X^4]$ is monic of degree $a$ in $X^4$, and $P_a(0)=0$ for $a>0$. At any split odd $p$ the four roots lie in $\mathbf Z_p$. For every $x\in\mathbf Z_p$ the binomial $\binom{\zeta x}{4a}$ is integral by continuity from the nonnegative integers, and $4$ is a unit. It follows uniformly that $P_a(x)\in(4a)!\mathbf Z_p$.

In the embedding of the cited R2 the raw moment array is, after separate unit row/column scalings, the matrix of a bounded integral measure on $\mathbf Z_p^2$. Those scalings preserve its pivot profile. Replace $x^{4i},y^{4j}$ in that matrix by $P_i(x),P_j(y)$, respectively, on **all** rows and the entire column prefix through $j_n$. The changes are unit triangular, and no absent row of degree zero occurs. The first-independent-minor identity (2) of the cited R1 preserves the pivot determinant exactly even when lower discarded columns occur in the change. The new $(i,j)$ entry is divisible by $(4i)!(4j)!$. Factoring those powers along the actual pivot rows and columns proves (1) at this place.

**Passage to every place.** Write $L=\mathbf Q(i,\sqrt d)$. For the raw differentiated residue with $-k![u^k]$ in the defining equation (2), the paragraph immediately following that equation in [R68](../../Astra-TwoSha-421b40c0-20261203/results/R68-all-depth-original-ordinary-trace-from-fixed-tame-residues.md) proves $S_{k,l,d}\in\sqrt d\,\mathbf Q(i)$, so every element of $\operatorname{Gal}(L/\mathbf Q(i))$ acts on all entries by the same sign. For complex conjugation use the actual real square period $\beta$. The dyadic mark $\mathcal C=\beta/(1-i)^3$ satisfies $\overline{\mathcal C}=i\mathcal C$. The odd-part measure in the original R17 marked convolution is preserved by conjugation and by multiplication by $i$, since its coefficients depend on the Gaussian norm. Thus $\bar r=[i]_*r$; equivalently, see [R17's complex conjugation of the original Coleman units](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md). In [R70 (1)](../../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md) conjugation of both variables and all coefficients sends $H_r$ to $H_{\bar r}$ in the sense $\overline{H_r(\bar u,\bar z)}=H_{\bar r}(u,z)$, since $c$ and the lattice's normalized sigma series are real. The relation $\sigma(iz)=i\sigma(z)$ gives
$$
                       H_{[i]_*r}(u,z)=i^{-1}H_r(u/i,z/i).
$$
For $k>0$ the coefficients of $H_r$ are the actual raw $S_{k,l,d}$ after differentiation. On $4\mid k,l$ this gives $\overline S=-iS$, whence $\overline D_n=(-i)^nD_n$. Thus each element of $\operatorname{Gal}(L/\mathbf Q)$ sends $D_n$ to a root-of-unity multiple of itself. In particular all embeddings have identical absolute value and every finite place over a given rational prime gives the same normalized valuation. This proves (1) without a conjugate-place loss, also after any field extension. Equivalently all these raw entries lie in the single rational line $(1+i)\sqrt d\,\mathbf Q$.

**The global sum.** For $a\ge1$, the fixed-modulus prime number theorem with its classical error gives $\sum_{p\le x,\,p\equiv1(4)}\log p/p=\frac12\log x+O(1)$. The first term in Legendre's formula therefore contributes
$$
 \sum_{p\in\mathcal P}\lfloor 4a/p\rfloor\log p=2a\log a+O_d(a)
$$
by the Chebyshev bound for $\sum_{p\le4a}\log p$. The higher terms contribute at most $4a\sum_p\log p/[p(p-1)]=O(a)$. The case $a=0$ contributes zero. Summing over the actual indices, which are $O_d(n)$ by the cited R1, proves the first estimate in (2).

These estimates are unconditional. Their number-field product-formula consequence and the distribution of the remaining excess are proved separately in R2. No extra determinant valuation has been deduced here from joint infinitude of the original usual primary groups.
