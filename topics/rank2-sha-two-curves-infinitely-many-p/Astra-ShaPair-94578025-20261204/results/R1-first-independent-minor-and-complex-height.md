# A nonzero minor of the original Kronecker array with its complex and finite-place bounds

**Proved intermediate result.** Fix either original row $d=137,219$. Use the raw array $S_{k,l,d}$ of the previous session's [R68](../../Astra-TwoSha-421b40c0-20261203/results/R68-all-depth-original-ordinary-trace-from-fixed-tame-residues.md). For $n\ge1$ form the matrix with rows $k=4,8,\dots,4n$ and columns $l=4j$, $j\ge0$. Scan the columns in increasing $j$, retaining precisely each column which increases the rank over the original number field. Write $j_1<\cdots<j_n$ for the retained indices through rank $n$, $k_s=4s$, $l_s=4j_s$, and
$$
 D_{n,d}=\det(S_{k_s,l_t,d})_{1\le s,t\le n}.
$$
These choices involve no study prime. [R70, (8)](../../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md) shows that every $j_s$ exists and $j_n\le L_n=\lfloor(4n+B+8nB)/4\rfloor$, with $B$ the cardinality of the four rotated tame supports taken in union. Thus $D_{n,d}\ne0$. In the same complex uniformization as R70, with $0\log 0=0$,
$$
 \log|D_{n,d}|\le
 \tfrac12\sum_{s=1}^n (k_s\log k_s+l_s\log l_s)+O_d(n^2).           \tag{1}
$$
For this same minor, at every finite place outside a fixed finite set one has $v(D_{n,d})\ge0$. At each remaining finite place one has $v(D_{n,d})\ge-C_{v,d} n^2$.

## The effect of clearing poles on the selected determinant

Over any field let $A$ have $n$ rows and columns $0,\ldots,L$, and choose its first independent column indices $J=(j_1,\ldots,j_n)$ as above. Let $T$ be lower triangular of size $n$ with diagonal one and $U$ upper triangular of size $L+1$ with diagonal one. Then
$$
                \det((TAU)_{[:,J]})=\det(A_{[:,J]}).                 \tag{2}
$$
The left multiplier has determinant one. In Cauchy–Binet for the right multiplier, $\det U_{I,J}$ can be nonzero only for $I=(i_1<\cdots<i_n)$ with $i_s\le j_s$ for each $s$. Indeed if $i_s>j_s$, the first $s$ selected columns of $U_{I,J}$ are supported on its first $s-1$ rows. If any $i_s<j_s$, the first $s$ columns of $A_{[:,I]}$ belong to an initial segment of rank at most $s-1$ by the definition of $j_s$. The sole surviving term is $I=J$, for which $\det U_{J,J}=1$. This proves (2).

Let $A_{i,j}=S_{4(i+1),4j,d}/((4i+4)!(4j)!)$ for $0\le i<n$, $0\le j\le L_n$. Independent column indices are the same before and after these nonzero diagonal scalings. The generating function of the full normalized matrix is $F_4(u,z)/u^4$ in R70, expressed in $u^4,z^4$. Its two separate pole-clearing multipliers $\sigma(u)/u$ and $\prod_{\delta\in\mu_4} A_{\rm R70}(\delta z)$ have constant term one. Multiplication by the first convolves each row with preceding rows, hence acts on the left by a lower triangular matrix. Multiplication by the second convolves each column with preceding columns, hence acts on the right by an upper triangular matrix. Truncating at the stated row and column bounds uses no higher coefficients. Equation (2) therefore identifies the normalized selected determinant exactly with that of the entire kernel on the same indices.

The entire kernel has sup norm $\le\exp(C_d(1+R^2+R'^2))$ on $|u|\le R$, $|z|\le R'$ for $R,R'\ge1$, by R70, proof of (7). For a monomial $u^m z^l$ take separate radii of order $\sqrt{m\vee1},\sqrt{l\vee1}$. Its coefficient has logarithmic modulus at most
$$
 -\tfrac12(m\log(m\vee1)+l\log(l\vee1))+O_d(1+m+l).
$$
Here $m=k_s-4$. In the determinant expansion each row exponent and each column exponent occurs once. Since $l_n=O_d(n)$, summing the error, including $\log n!$, costs $O_d(n^2)$. Returning to the raw determinant multiplies by $\prod_s k_s!l_s!$; the shift by $4$ costs $O(n\log(n+1))$ in the summed logarithmic terms. Stirling's formula gives (1).

Finally the [R69 integrality supplement, (1) and final paragraph](../../Astra-TwoSha-421b40c0-20261203/results/R69-supplement-integrality-of-the-original-raw-kronecker-array-at-all-good-primes.md) gives raw integrality away from finitely many places and $v(S_{k,l,d})\ge-c_{v,d}(1+k+l)$ at the others. The valuation of every term in the determinant is bounded below by $-c_{v,d}\sum_s(1+k_s+l_s)$ there. This proves the claimed finite-place bounds.

The chosen indices can depend on $d,n$. An upper bound $j_n=O_d(n)$ does not identify these indices with $0,\ldots,n-1$. In particular (1) retains their actual contribution. Whether simultaneous positive usual Sha coranks for cofinally many split primes force enough additional divisibility on this same sequence of nonzero minors is open.
