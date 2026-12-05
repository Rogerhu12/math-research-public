# R1 — Fourier completion reduces the height of the actual R27 Gaussian trace

**Proved intermediate estimate, not a nonvanishing theorem.** Use the exact trace prescribed in [93e06dda R27](../../Astra-ShaPair-93e06dda-20261205/results/R27-original-ordinary-digit-from-a-fixed-unit-and-connected-haar.md), commit 0a1ae25ae4b7e43892ec8b6bd790cbcf250a0cfa. Keep the same fixed primitive integer A, ordinary primes in its specified family, old marked points and weights, and the same nearest Gaussian representatives. Put L=1+log p. For both original d, its cleared Gaussian integer satisfies

$$
 |c\alpha^2\widehat D_{d,p}/\sqrt d|\ll_A p^9 L^6.
$$

This improves the exponent 10 in R27 without changing its finite-flat congruence. In fact the first and second full Haar summands, before the scalar $\alpha^3/2$, are respectively $O_A(p^5 L^{19/2})$ and $O_A(p^{11/2} L^{17/2})$, instead of $O_A(p^{15/2} L^3)$. The cubic endpoint is now the limiting term. The estimate concerns this specified trace itself, not the existence of a short representative of an arbitrary residue.

## 1. Fourier completion of nearest Gaussian representatives

Write $\pi=b+ic$, $N\pi=p$, $s(t)$ for the unique centered fractional part in $(-1/2,1/2)$ of $t$ when $t\in p^{-1}\mathbf Z$. The nearest Gaussian representative of $t\in\mathbf F_p=\mathbf Z[i]/(\pi)$ is
$$
 C(t)=\pi\{s(bt/p)+i s(-ct/p)\}.
$$
Here $t$ on the right is any rational integer lifting its residue. Both coordinates are uniquely rounded since $p$ is odd. The map satisfies $C(-t)=-C(t)$ and $C(it)=iC(t)$, where $i$ on the left is its residue in $\mathbf F_p$ (multiplication by $i$ preserves the lattice and Euclidean distance). Both $b,c$ are nonzero modulo $p$.

Let $e_p(t)=\exp(2\pi it/p)$ and normalize the additive Fourier transform by $p^{-1}$. The function $s(t/p)$ has zero mean by oddness. Its cyclic forward difference equals $1/p$ except at the one jump, where it is $1/p-1$. Thus the absolute value of its nonzero Fourier coefficient at $k$ is $1/(p|1-e_p(k)|)$, giving an $\ell^1$ bound $O(L)$. Multiplication of the arguments by $b,-c$ permutes frequencies. Consequently
$$
 \widehat C(0)=0,\qquad
 \sum_{k\ne0}|\widehat C(k)|\ll\sqrt p\,L. \tag{1}
$$
For every multiplicative character $\chi$ of $\mathbf F_p^\times$, additive completion using (1) gives
$$
 \left|\frac1{p-1}\sum_{t\ne0}C(t)\chi(t)\right|\ll L. \tag{2}
$$
For completeness the nontrivial character Gauss sum with nonzero additive frequency has absolute value $\sqrt p$: expand its squared modulus, write the two nonzero arguments as $x=uy$, and sum the additive character in $y$. The inner sum is $p-1$ for $u=1$, and $-1$ otherwise; the character sum vanishes. For a trivial multiplicative character the sum is $-1$ at any nonzero frequency. Thus (2) holds uniformly, with no exceptional frequency or analytic hypothesis.

## 2. The actual lifted logarithm on the Gaussian grid

Let $G=E[\pi](\mathbf C)$, $E:y^2=x^3-x$, and use normalized counting norms on $G$ and on its fixed tame translates. Put $m=p-1$, $n=m/4$. R27 defines
$$
 Z(T)=\widehat z(T)=\sum_{a\ne0}C(m^{-1}a^{-1})w([a]T),\qquad w=-x/y.
$$
Here all residues in $C$ are computed in $\mathbf F_p$ and $Z(O)=0$. On the nonzero grid choose any generator $T_0$ and identify $T=[t]T_0$ with $\mathbf F_p^\times$. The displayed sum is multiplicative convolution, with one possible inversion of the kernel. Its normalized $\ell^2$ operator norm is at most $m$ times the supremum of the absolute normalized multiplicative Fourier coefficients of the kernel. Inversion and multiplication by $m^{-1}$ preserve the bound (2).

The complex grid spacing is $\asymp p^{-1/2}$. Its distance to a fixed nonidentity tame point is $\gg p^{-1/2}$, since multiplication by $\pi$ sends that point to another nonidentity point of the same fixed tame order. The count in radius $r$ is $O(1+pr^2)$. Applying dyadic annuli to the simple poles of $w$ yields $\|w\|_1\ll1$ and $\|w\|_2\ll L^{1/2}$. Hence
$$
 \|Z\|_2\ll p L^{3/2},\qquad \|Z\|_1\ll p L^{3/2},\qquad
 \|Z\|_\infty\ll p^{3/2}. \tag{3}
$$
The last bound is R27's direct estimate, using $|C|\le\sqrt{p/2}$ and the absolute first moment of $w$ over the nonzero grid. The distinction between normalized counting on $G$ and on its nonzero subset changes these bounds by bounded factors. Exact equivariance gives $Z([i]T)=iZ(T)$ by reindexing the sum and using $C(it)=iC(t)$.

## 3. Completion for the actual polynomial inverse in R27

On the invariant summand of the group algebra of the cyclic action $M=[A]^*$, R27 uses the polynomial $R(X)$ modulo $X^n-1$ which is zero at $1$ and equals $((X-1)(X-A^2))^{-1}$ at other roots. Let $e=n^{-1}\sum_{j=0}^{n-1} X^j$, $B=n^{-1}\sum_{j=0}^{n-1}jX^j$, and $J_0=\sum_{j=0}^{n-1}A^{2(n-1-j)} X^j/2$. Then $(X-1)B=1-e$, $(X-A^2)J_0=1$ in the cyclic ring, since $A^{2n}=-1$. With $B_0=B-B(1)e$,
$$
 R(X)=\frac{B_0-J_0+J_0(1)e}{1-A^2}.
$$
This is checked at each $n$th root (they are distinct in $\mathbf F_p$). Its coefficient at $j$ is of the form $u j+v A^{-2j}+w_0$ in $\mathbf F_p$ with $v\ne0$. Here $u,v,w_0$ can depend on $p$; no estimates on them as complex numbers are needed.

Let $r_j=C(u j+v A^{-2j}+w_0)$, the exact nearest representatives defining $\widehat R$ in R27. Uniformly in the character index $k$,
$$
 \left|\frac1n\sum_{j<n} r_j e^{2\pi i k j/n}\right|\ll L^2. \tag{4}
$$
To prove this insert the additive Fourier expansion (1). For each nonzero frequency $\nu$ the resulting inner sum, before division by $n$, is
$$
 \sum_{j<n} e_p(\nu v A^{-2j})e_p(\nu u j)e^{2\pi i k j/n}.
$$
The order of $A^{-2}$ is $2n$. Complete the truncated linear phase $1_{0\le j<n}e_p(\nu u j)e^{2\pi i k j/n}$ on the cyclic group of order $2n$. Its normalized Fourier coefficients have $\ell^1$ norm $O(L)$ uniformly: the geometric sum formula bounds the coefficient at frequency $h$ by the minimum of $n/(2n)$ and $2/(2n|1-\exp(2\pi i(\theta-h/(2n)))|)$ for the real phase frequency $\theta$; sum over the distances to the nearest cyclic frequency. Each complete sum of $e_p(\nu v A^{-2j})$ against a character of this cyclic group has absolute value at most $\sqrt p$. Indeed $A^{-2j}$ runs over the squares, the cyclic character extends to $\mathbf F_p^\times$, and multiplying by the square-subgroup indicator gives one half of the sum of two Gauss sums. This proves the bound $O(\sqrt p L)$ for the truncated sum. Combine with (1) and divide by $n\asymp p$ to obtain (4). There is no use of a conjectural cancellation estimate.

The characteristic-zero function $u_A=D\log e_A$ in R27 has $u_A([i]T)=i^{-1}u_A(T)$, since $e_A$ is invariant and $[i]^*\omega=i\omega$. Thus $\widehat{\mathcal I}u_A(T)=H_Z[Z(Z)u_A(T+Z)]$ is invariant under $[i]$ by changing the summation variable. On precisely that invariant function space, the permutation $M$ has order dividing $n$ because $[A^n]$ agrees with one of the Gaussian units on $G$. It is unitary for the normalized counting inner product. Its eigenvalues are $n$th roots of unity, and (4) therefore gives the operator bound
$$
 \|\widehat R(M)\|_{2\to2}\ll p L^2. \tag{5}
$$
This step is for the exact lifted polynomial and actual finite group, not a claim about the residual polynomial alone.

## 4. Full three-term estimate

Use the notation of R27, writing $S=\widehat S$, $J=\widehat J$, $V=\widehat V$ and $Z=\widehat z$. Its operator $\widehat{\mathcal I}$ is normalized additive convolution with the reflected kernel $Z$. Young's inequality for normalized counting measure follows by the triangle inequality for translations: $\|f*g\|_2\le\|f\|_1\|g\|_2$, and also with $1,2$ interchanged. Reflection preserves norms. This is valid on the true finite elliptic group and its translates.

The fixed simple-pole $u_A$ has $\|u_A\|_1=O_A(1)$ on $G$; on each original tame translate $P'+G$, the fixed $x$ has $\|x\|_1=O(L)$ and $\|Dx\|_1=O(\sqrt p)$ by the same grid annuli, for double and triple poles respectively. The translates avoid the poles because their nonzero tame orders are prime to $p$. Equations (3)–(5) and the definition $V=-\widehat{\mathcal I}x$ give
$$
 \|S\|_2\ll_A p^2 L^{7/2},\quad
 \|J\|_2\ll_A p^3 L^5,\quad
 \|V\|_2\ll_A p L^{5/2},\quad
 \|V\|_\infty\ll_A p^{3/2}L. \tag{6}
$$
The last two bounds hold on every original translated coset. The fixed endpoints $x(P)$ have uniformly bounded complex absolute value. For the first term of R27 (7), Cauchy–Schwarz on the convolution $S*S$ gives
$$
 |H_{Z,W}[S(Z)S(W)V(P'+Z+W)]|
 \le \|S\|_1\|S\|_2\|V\|_2\ll_A p^5L^{19/2}.
$$
For the second use $\|V^2\|_2\le\|V\|_\infty\|V\|_2$ and the bound $\|x\|_2=O(\sqrt p)$:
$$
 |H[J(V^2-x)]|\ll_A p^{11/2}L^{17/2}.
$$
For the cubic monomial in the third use $\|Z\|_2^2\|V\|_\infty^3\ll_A p^{13/2}L^6$. The $Z^2 Vx$ term is bounded by $\|Z\|_\infty^2\|V\|_\infty\|x\|_1\ll p^{9/2}L^2$; the $Z^2 Dx$ term by $O(p^{7/2})$; and the endpoint $9\alpha^{-2}x(P)Z^2V$ by $O_A(p^{5/2}L^4)$. This retains the entire endpoint of the original expression. Since powers of $L$ are dominated by any positive power of $p$, all three full terms are $O_A(p^{13/2}L^6)$.

The finite old signed sums change only the constant. R27's external scalar $\alpha^3/2$ and denominator-clearing factor $c\alpha^2/\sqrt d$ together have absolute size $O(p^{5/2})$, so the asserted bound follows. At the other complex embedding the conjugate Gaussian grid obeys identical estimates. No new denominator is introduced, since the representatives, functions, averages and original signs were not modified.

## 5. Exact scope and remaining obstruction

R27 compares this prescribed lift only modulo $\pi$. A nonzero Gaussian integer with this height can still be divisible by $\pi$; neither the complex nonzero status of this lift nor its local nonzero status at infinitely many study primes follows from the estimate. The separate 93e06dda R28 now preserves the original fourth-divisibility threshold using a different pair of rational kernels and a different trace; its estimates must not be transferred from R27. In particular this R1 does not sharpen R28's $O(p^4)$ bound or its matched valuation. No new successful study prime or infinite family has been established. The original two usual Sha goals are open.
