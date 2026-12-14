# R4067 — The entire original ordinary second derivative is one fixed old functional of a global integral vector with a finite algebraic approximation at every precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-entire-original-ordinary-second-derivative-is-one-fixed-old-functional-of-a-global-integral-vector-with-a-finite-algebraic-approximation-at-every-precision.md)。以下保留全部证明正文。

# The entire original ordinary second derivative is one fixed old functional of a global integral vector with a finite algebraic approximation at every precision

Keep $R,L,P,Z,h,e=p-1,c=-1/e!$, the unit spectral summand $PR$, and the actual old residue labels $r_U$ of the [twice-divided vector](../notes/2026-12-14-the-twice-divided-genuine-ordinary-vector-is-integral-on-the-whole-affine-curve-and-has-a-pole-of-exact-order-three-p-minus-two.md). Write $M_2=\int_{\mathbf Z_p^\times}(\log\langle u\rangle)^2\,d\mu_G^\times(u)$ in the original multiplicative formal coordinate. Then in characteristic zero
$$
 W_p=\frac{(\log L)^2Z}{2p^2}\in PR,\qquad
 \boxed{\displaystyle \sum_U r_U W_p(U)=\frac{h e^2}{2}\frac{M_2}{p^2}.}       \tag{1}
$$
Thus this time the fixed functional reads the entire derivative. Indeed on the original unit measure $\log L$ has multiplier $\log k_0+e\log\langle u\rangle$ and the genuine translated identity is $\sum_U r_UZ(U+Q)=hG^\times(Q)$. The two lower moments vanish exactly, leaving (1). Since $L-1$ maps $PR$ into $pPR$, the square of the convergent logarithm gives
$$
 W_p\equiv\frac{(L-1)^2Z}{2p^2}\equiv K_p\pmod {pR}.
$$
In particular $\overline W_p$ has the exact pole $3p-2$ from the preceding calculation. In that calculation the entire term $Z$ has zero old weighted evaluation in characteristic zero. At each old $U$, $DB(U)=(1+\pi B(U))Z(U)$; the leading $B^2 DB$ term alone cannot be used in the old functional after dropping the lower integral terms.

All values of the vector in (1) can be approximated in the same fixed old number field. Let $b\ge1$, $p\ge7$, and put
$$
       J=b+2+2\lfloor\log_p(2b+6)\rfloor.
$$
For $k\ge1$ use the algebraic numbers
$$
 M_{U,k}=(c/h)^k
 \left(h (D^{ke-1}x)(U)-\pi^{ke}(D^{ke-1}x)(\pi U)\right),\qquad
 M_{U,0}=J_{\pi U}-hJ_U .
$$
Here $J_U$ denotes the fixed torsion zeta coordinate, whereas the integer $J$ is the cutoff above. The formula is exact at every label because $M_{U,k}=(L^kZ)(U)$. Then
$$
 W_p(U)\equiv\frac1{p^2}\sum_{j=2}^{J}
       \frac{(-1)^j H_{j-1}}j
       \sum_{k=0}^j(-1)^{j-k}\binom jk M_{U,k}\pmod {p^b},
 \qquad H_n=\sum_{i=1}^n i^{-1}.                                      \tag{2}
$$
Every inner sum belongs to $p^j\mathcal O$ at the study place, individually for every old label. This follows from $\|(L-1)^jZ\|\le p^{-j}$ on the integral spectral summand. In particular the estimates do not rely on canceling the original residue weights. Expanding $\tfrac12\log^2(1+X)$ proves (2), since its coefficient at $X^j$ is $(-1)^jH_{j-1}/j$. Each summand after division by $p^2$ has valuation at least $j-2-2\lfloor\log_p j\rfloor$. For $J<j\le2b+6$ this lower bound is at least $b$. For $j>2b+6$ use $2\lfloor\log_pj\rfloor\le j/2$ for $p\ge7$, giving the same bound. These estimates prove the uniform precision on the whole affine completion as well.

Taking the fixed sum over $U$ first in (2) removes $M_{U,0}$ exactly. With the Frobenius marking $t(\pi)=1$, the $k$th nonconstant column becomes precisely
$$
                 \sum_U r_U M_{U,k}
                      =(c/h)^k(h-\pi^{ke})(ke)!\,g_{ke}.
$$
This follows from the pure pole of $-D^{ke-1}x/(ke)!$ and the global residue theorem, including the permutation of the old marks by $\pi$. Thus (2) can also approximate the full native derivative using only the first $J$ positive old coefficients and their exact Euler factors. At precision one digit, the individual old values use two genuine positive-weight columns and the fixed old zeroth column. Formula (1) leaves the nonvanishing of their weighted limit as the arithmetic question.
