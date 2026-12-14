# R3919 — Two genuine adjacent columns remove the entire leading excess from the simultaneous positive ordinary test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-genuine-adjacent-columns-remove-the-entire-leading-excess-from-the-simultaneous-positive-ordinary-test.md)。以下保留全部证明正文。

# Two genuine adjacent columns remove the entire leading excess from the simultaneous positive ordinary test

Use the original positive integral columns $V_w=(A_w,B_w)$ at large sixfold weights from the [termwise simultaneous construction](../notes/2026-12-14-a-positive-common-integer-for-all-ordinary-central-windows-with-the-exact-half-factorial-cost-left-after-inert-division.md). In particular $A_w/B_w=\theta+O(e^{-cw})$ with $\theta=(|\Omega|/90)^6>0$, and each coordinate has logarithm $\tfrac12w\log w+O(w)$. There are explicit positive integer combinations $(N,H)$ of these same columns and a target modulus $M$ depending on $W$, with
$$
 \log M=\tfrac12W\log W+O(W),\qquad
 N,H\le M e^{O(W)},\qquad H\equiv1\bmod M,\qquad
                    |N/H-\theta|\ll e^{-c'W/\log W}.                \tag{1}
$$
At every active ordinary prime the first coordinate still reads the original central moment to the complete assigned precision. If all ordinary orders outside the fixed exceptional set are at least four, $N=kM$ and $H=1+lM$ with integers $1\le k\le e^{O(W)}$ and $1\le l\le e^{O(W)}$ for large $W$. In particular $\log N=\frac12W\log W+O(W)$ under that hypothesis. The half-factorial excess in the previous positive lift is removed by lifting the two coordinates together. Positivity and the remaining exponential budget are consistent with $M\mid N$.

## A short interval containing two independent actual columns

Put $u=6\lceil W/(6\log W)\rceil$. For all large $W$ there are two adjacent occupied weights $i,i+6$ in $[u,u+O(1)]$ with $\delta=|\det(V_i,V_{i+6})|\ne0$. To see the bounded gap, write $g_m=J_{6m}/(6m)!$. The sixfold symmetry groups the simple poles of $G$ into orbits. The single nearest orbit has a nonzero coefficient. Choose the next radius with a pole. Distinct orbits there give distinct sixth powers, and none has zero residue. Subtract the principal parts through this radius, use Cauchy's estimate on a circle strictly before the next pole, and divide by the leading geometric term. This gives
$$
       g_m/(C h^m)=1+\sum_{j=1}^d c_j b_j^m+O(\lambda_2^m),
       \qquad |b_j|=\lambda<1,\quad 0<\lambda_2<\lambda ,
$$
where all $c_j$ are nonzero. The normalized determinant $g_mg_{m+2}-g_{m+1}^2$, after dividing by $C^2 h^{2m+2}$, has first correction $\sum_jc_j(1-b_j)^2 b_j^m$ and error $O(\max(\lambda_2,\lambda^2)^m)$. The Vandermonde matrix on the distinct $b_j$ is invertible. Among $d$ consecutive values the maximum modulus of the correction is therefore at least a fixed positive constant times $\lambda^m$. Distinct successive ratios $g_m/g_{m+1}$ give independent columns, since those ratios are exactly $A_{6m}/B_{6m}$. This also gives $\log\delta=O(W)$ from the sizes of the two low columns.

## Assigning all the local targets

For split $p\notin S$ take
$$
     a_p=\left\lfloor\frac{W-u}{4p}-2\right\rfloor
$$
and retain those with $a_p\ge1$. Set $M=\prod p^{4a_p}$. The split Mertens estimate gives the first formula in (1), because replacing $W$ by $W-u$ costs $O(u\log W)=O(W)$. For $a=a_p$ put $r=\lceil(u+4a)/(p-1)\rceil$, $b=r+4a+5$, $T=p^a$, and use weights $j(p-1)$ with $r\le j\le b$. They are at least $u$ and $4a$. They are at most $u+4ap+6(p-1)\le W$.

Use the integer local trace coefficients in the preceding construction. Multiply all the prescribed coefficients at each $p$ by one common unit modulo $p^{4a}$, the inverse of the locally computed second coordinate. That coordinate is a unit by the sixth moment. The normalization uses just the genuine finite sums. Lift each coefficient to $[0,M)$ as there, obtaining a vector $X$ which is an integer combination of $V_w$, $u\le w\le W$. Its second coordinate is $1\bmod M$. Its first coordinate, modulo $p^{4a}$, is the genuine unit multiple of $J_{(p-1)p^a}$ from the preceding calculation. All subsequent steps preserve $X$ modulo $M$ in both coordinates.

## Reduction in an actual two-column lattice

Let $L=\mathbf Z V_i+\mathbf Z V_{i+6}$. The adjugate identity gives $\delta\mathbf Z^2\subset L$. Replace every coefficient in $X$ by its least nonnegative residue modulo $\delta$ and call the resulting vector $Y$. Thus $X-Y=h_1V_i+h_2V_{i+6}$ for uniquely determined integers $h_1,h_2$. Taking residues in $[0,M)$ gives
$$
                 (N,H)=Y+[h_1]_M V_i+[h_2]_M V_{i+6}.
$$
This operation preserves the full marked congruences. The vector has nonnegative coefficients, and $H\equiv1\bmod M$ ensures it is nonzero. Positivity of both coordinates follows. The sum $Y$ has at most $W$ terms with coefficient below $\delta$, so both its coordinates are at most $\exp(\frac12W\log W+O(W))$. The two remaining terms have coordinates at most $M\exp(O(W))$ by their low weights. This proves the size estimate. The period approximation survives by positivity, since every column used has weight at least $u$.

Under the stated fourth-order hypothesis every required power divides $N$. Write $N=kM$, $H=1+lM$. Positivity and $N/H\to\theta$ give $l\ge1$ for large $W$. In particular $|k/l-\theta|\ll e^{-c'W/\log W}+O(M^{-1})$. The height bound for $k,l$ is exponential in $W$; these rational approximations do not preclude the hypothesis.
