# R3137 — Subpower height representatives for every reduction in a growing split multiquadratic group on the original curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-subpower-height-representatives-for-every-reduction-in-a-growing-split-multiquadratic-group-on-the-original-curve.md)。以下保留全部证明正文。

# Subpower height representatives for every reduction in a growing split multiquadratic group on the original curve

Take $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$ with $\omega$ a primitive cube root of unity. Fix a finite Galois extension $L/\mathbf Q$ containing $K$ and any finitely generated $\mathcal O$-submodule $\Gamma_0\subset A(L)$. One may exclude any fixed finite set of ramified primes in the auxiliary quadratic fields away from 2 by requiring the radicands to avoid these primes. At 3 use a nonzero residue, at 5 likewise, and at primes not dividing 225 one can use zero. We prove the following statement without GRH or a conjecture on primitive roots.

For $X$ large let $r=\lfloor\sqrt{\log X}\rfloor$. One can specify $4r$ independent square classes $a_i^3+225$ with $0<a_i\ll_L (1+r)^4$ (the constant also allows the fixed exclusions). For all but $O_{L,\Gamma_0,B}(X/(\log X)^B)$ primes $X<q\le2X$ split completely in $L$, for every fixed $B$, choose **any** $r$ of these classes split at $q$. There are at least $r$ to choose. Put
$$
  F=L(\sqrt{a_i^3+225}:i\in I),\quad
  R_i=(a_i,\sqrt{a_i^3+225}),\quad
  \Gamma=\Gamma_0+\sum_{i\in I}\mathcal O R_i,\qquad |I|=r .
$$
For every place $w\mid q$ of $F$, every $Y\in\Gamma$, every integer $N\ge1$, and every element $S$ of the image of $Y+N\Gamma$ in $A(\mathbf F_q)$, there exists $W\in Y+N\Gamma$ with
$$
     \widetilde W_w=S,\qquad
     \widehat h(W)\le N^2\exp(C\sqrt{\log q}).                       \tag{1}
$$
Here and below constants may depend on the fixed input. In a fixed basis modulo torsion of $\Gamma_0$ extended by the displayed $R_i$, the two integer coordinates of every coefficient of $W$ are bounded by $N\exp(C\sqrt{\log q})$. The field $F$ itself has relative degree $2^r$ and is split at $q$; its auxiliary ramification is supported on primes $\ll(1+\log q)^6$. In particular if $L/K$ is abelian the representatives are still in $A(K^{\rm ab})$.

No assertion that $\Gamma$ surjects onto $A(\mathbf F_q)$ is needed. Bounding a representative in a *specified congruence class* will allow one to keep the original global Kummer class.

## Producing the quadratic points

For each large $r$ choose distinct primes $\ell_i\equiv2\bmod3$ in $[r^2,2r^2]$, avoiding the fixed primes and the discriminant of $L$. At each step also avoid divisors of all earlier radicands. There are $O(r)$ such additional exclusions in this interval since each earlier radicand is $O(r^{12})$. The prime number theorem in this fixed progression suffices. Cubing is bijective modulo $\ell_i$, so arrange $a_i^3=-225\bmod\ell_i$ and choose a lift with valuation exactly one. Use the fixed congruences above and the Chinese remainder theorem to take $a_i=O(r^4)$. The quadratic field at each step ramifies at a new prime unramified in the previous compositum, so the signs are independent even over $L$. For large $r$ the points are nontorsion by $\widehat h(R_i)=\tfrac12\log a_i+O_A(1)$ and $a_i^3+225\ge r^2$. They have height $O(\log r)$. Changing just one sign proves independence over $\mathcal O$ modulo torsion and the old group.

For the splitting assertion, write $\chi_i$ for the quadratic Dirichlet characters. For any fixed $k$, expand the $2k$-th power of $\sum_{i\le4r}\chi_i(q)$ over the primes in the dyadic interval. The principal terms use each index an even number of times and there are $O_k(r^k)$ of them. For all other terms the product character is nonprincipal and has modulus at most $(\log X)^{O_k(1)}$. The Siegel–Walfisz theorem makes their combined contribution $O_{k,D}(r^{2k}X(\log X)^{-D})$ for every fixed $D$ (increase the saving to sum over residue classes). Fewer than $r$ split classes requires an absolute sum at least $2r$. The exceptional count is $O_k(X/(r^k\log X))+O_{k,D}(X(\log X)^{-D})$. Take $k,D$ sufficiently large. This absolute exception estimate persists on restricting to primes split in $L$.

## A simultaneous lower bound for short relations

The quotient of $\Gamma_0$ by its torsion is free over the Euclidean ring $\mathcal O$. Lift a basis to points in $\Gamma_0$. Together with the $r$ chosen points these generate a free subgroup with basis $B_1,\ldots,B_d$, $d=r+\operatorname{rank}_{\mathcal O}\Gamma_0$. Identify its coefficient lattice with $\mathbf Z^{2d}$ using $1,\omega$. For a place $w$ as above let $\Lambda_w$ be the kernel of reduction on this lattice. It has index at most $\#A(\mathbf F_q)\le 4X$ for large $X$.

Use the sup norm and put
$$
                      T=\exp\left(\frac{\log X}{2d+2}-10\right).
$$
Outside $O(X\exp(-c\sqrt{\log X}))$ rational primes in the interval, the least nonzero length in $\Lambda_w$ exceeds $T$ **for every** indicated $I$ and $w$. Indeed a nonzero vector of norm at most $T$ gives a nontorsion point $V$ with $\widehat h(V)\ll d^2(1+\log r)T^2$ by the height triangle inequality. If it reduces to zero at any place over a good $q$, then $x(V)$ has a denominator there. Thus the sum of $\log q$ over all such rational primes is at most
$$
           [L:\mathbf Q]\,2^r\,\big(2\widehat h(V)+O_A(1)\big)
$$
by the absolute height of $x(V)$. Sum over at most $2^{4r}$ subsets and $(3T)^{2d}$ vectors. The resulting weight is at most a fixed multiple of
$$
              2^{5r}3^{2d}d^2(1+\log r) X e^{-10(2d+2)}.
$$
This proves the lower bound, including all choices of the prime over $q$. The degree of the field in this estimate is important.

## A covering bound that keeps the congruence

Write $\lambda_i$ for the successive minima of the unit cube for $\Lambda_w$. Minkowski's second theorem gives $\prod_{i=1}^{2d}\lambda_i\le4X$ with no factor exponential in $d\log d$. Multiplication by $\omega$ preserves the kernel and has sup norm at most two. The real span of any $2d-1$ independent vectors cannot be stable under this multiplication since its minimal polynomial $x^2+x+1$ has no real root. Consequently $\lambda_{2d}\le2\lambda_{2d-1}$. It follows that
$$
        \lambda_{2d}\le\sqrt{8X}\,T^{-(d-1)}
          \le\sqrt8\exp\left(\frac{\log X}{d+1}+10(d-1)\right).
$$
Fix any preimage of the desired reduction in the indicated coset. Preserve its torsion component and subtract from its free coordinates a vector in $N\Lambda_w$. Rounding in the real basis given by $2d$ independent vectors of $\Lambda_w$ of length at most $\lambda_{2d}$ leaves sup norm at most $dN\lambda_{2d}$. This only needs the sublattice they generate. Neither the congruence nor the reduction changes. The same height triangle inequality proves (1), after enlarging $C$.

For a fixed positive integer $N$ the added field degree is prime to every odd prime dividing $N$. In particular for odd $N$ restriction from $A(L)/N$ to $A(F)/N$ is injective by trace. This construction can lower the size of representatives of an original class without lowering its order.
