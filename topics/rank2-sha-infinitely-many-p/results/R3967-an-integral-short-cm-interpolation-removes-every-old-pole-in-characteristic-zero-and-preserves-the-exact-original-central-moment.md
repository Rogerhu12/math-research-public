# R3967 — An integral short CM interpolation removes every old pole in characteristic zero and preserves the exact original central moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-an-integral-short-cm-interpolation-removes-every-old-pole-in-characteristic-zero-and-preserves-the-exact-original-central-moment.md)。以下保留全部证明正文。

# An integral short CM interpolation removes every old pole in characteristic zero and preserves the exact original central moment

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, and the unchanged primitive elliptic source $G$ with simple poles on the marked $90$-torsion and no pole at $O$. Let $z$ be the invariant local coordinate and $p=6n+1$ a large split prime with selected factor $\pi$. There is a rational function $H_p$ over $K$ such that
$$
 \operatorname{res}_O(-G\,dH_p)=(p-1)[z^{p-1}]G                       \tag{1}
$$
in characteristic zero. The differential has no pole at any old pole of $G$. All its possible poles belong to $O(p)$ kernels $E[a_j]$, each with $N(a_j)=O(p)$ prime to $90p$. The coefficients of its expression below are integral at $\pi$, sum to one, and have a common denominator and archimedean size $\exp(O(p))$. The constants are absolute for the fixed old chart. This controls the coefficients in the isogeny expression, without asserting the same height for an expanded rational function in $x$.

## Short nodes and the exceptional power

Pick representatives $b$ for $\mathcal O/(\pi)$ in a half-open fundamental parallelogram for $\pi\mathcal O$ of diameter $O(\sqrt p)$. From the $1+90b$ omit the unique zero residue at $\pi$. Call the remaining $p-1$ nodes $a_j$. A bounded number may be divisible by $\bar\pi$, since the points then belong to a lattice of spacing $\gg\sqrt p$ in this bounded-shape region. Move each such node by $90\pi$ to remove this divisibility. All nodes still have norm $O(p)$ and are $1\bmod90$.

Let $s_1,s_2$ be their first two elementary symmetric functions and put $B=s_1^2-s_2=(s_1^2+\sum a_j^2)/2$. Since the residues at $\pi$ are exactly the nonzero elements of $\mathbf F_p$, both $s_1$ and $B$ are divisible by $\pi$. We can and do arrange $v_\pi(B)=1$. Replacing one node by $a_j+90k\pi$ changes $B$ modulo $\pi^2$ by $90k\pi a_j$. Among a bounded number of choices of $k$ one can avoid both $B\equiv0\bmod\pi^2$ and divisibility of the new node by $\bar\pi$. These changes affect only $O(1)$ nodes and preserve distinctness modulo $\pi$.

Let $M(X)=\prod_j(X-a_j)$ and $L_j$ be the cardinal polynomials of these nodes. In division by $M$, the remainder $R$ of $X^p$ satisfies
$$
       X^p=(X+s_1)M(X)+R(X),\qquad
       R(0)=-s_1\prod_j a_j,\quad [X^{p-2}]R=B .
$$
For functions on these nodes interpolate by degree at most $p-2$ and apply the linear functional $P\mapsto P(0)-R(0)[X^{p-2}]P/B$. Its weights are
$$
               w_j=L_j(0)\left(1-\frac{s_1a_j}{B}\right).             \tag{2}
$$
All $w_j$ are integral at $\pi$ because the node differences are units and $v_\pi(s_1)\ge v_\pi(B)$. This gives the exact characteristic-zero identities
$$
  \sum_j w_j=1,\qquad \sum_j w_j a_j^k=0\quad(1\le k\le p-3),\qquad
                         \sum_j w_j a_j^p=0 .                          \tag{3}
$$

## The source and the removed poles

Put $m=(p-1)/2$ and set
$$
                 H_p(P)=\sum_j w_j\big(a_j^2x([a_j]P)\big)^m .         \tag{4}
$$
At $O$ the local Laurent expansion of each summand before multiplication by $w_j$ is $z^{-(p-1)}h(a_j^6z^6)^m$, where $h(z^6)=z^2x(z)$ has constant one. Every lower negative power has a coefficient proportional to $a_j^{6i}$ for $1\le6i\le p-7$. By (3) the complete principal part of $H_p$ is exactly $z^{-(p-1)}$. Integration by parts in a Laurent expansion gives (1).

At each primitive old pole $U$, all $[a_j]U=U$ and all terms in (4) are regular. With respect to $\omega$, their derivatives there are $a_j^{p}(\partial x^m)(U)$. The exceptional moment in (3) thus gives $(\partial H_p)(U)=0$. The simple pole of $G$ is completely removed from $-G\,dH_p$. Formula (1) retains the characteristic-zero original moment; in particular its four-digit reading is the native one in the [original polynomial family](../notes/2026-12-14-one-polynomial-family-of-the-original-elliptic-moments-with-rational-lattes-specializations-and-a-four-digit-trace-in-one-unipotent-connection.md). The number of possible remaining pole locations is at most $\sum_jN(a_j)=O(p^2)$.

## One common denominator

At either complex embedding the product of the absolute values of the $p-2$ node differences from one node is at least $c^{p}\sqrt{(p-2)!}$ for a fixed $c>0$. Indeed the $k$th nearest distinct lattice point has distance $\gg\sqrt k$. All nodes and all differences have absolute value $O(\sqrt p)$. Thus $\log^+|L_j(0)|=O(p)$ uniformly. The factor in parentheses in (2) has logarithmic height $O(\log p)$, since $a_j,s_1,B$ are algebraic integers of polynomial size and $B\ne0$.

For a prime ideal $\mathfrak l\nmid90$, valuations of $L_j(0)$ are differences of counts in the two congruence classes $0$ and $a_j$ at every power $\mathfrak l^e$, omitting node $j$. Write $q=N\mathfrak l^e$. In either class the node count is
$$
                     p/q+O\big(\sqrt{p/q}+1\big).
$$
Indeed $90$ is invertible modulo $\mathfrak l^e$. Counting $b$ in a coset of this ideal in the original parallelogram has the displayed boundary error by a fundamental-cell covering, since every Eisenstein ideal is a rotation and dilation of the fixed lattice. Omitting or moving boundedly many points preserves the estimate. In the valuation difference only $q\le Cp$ matters, by the bound for norms of nonzero nodes and differences. Consequently
$$
 \sum_{\mathfrak l\nmid90}\max_j\max(0,-v_{\mathfrak l}L_j(0))
                                         \log N\mathfrak l=O(p).
$$
For details, the Chebyshev estimate for prime ideal powers in $K$ gives $\sum_{N\mathfrak l^e\le x}\log N\mathfrak l=O(x)$, also directly from the rational-prime estimate in this quadratic field. Partial summation bounds the term with $\sqrt{p/q}$ by $O(p)$. At each of the fixed primes over $90$, the factors of $90$ in the original differences cost $O(p)$. After removing these factors the same counting estimate for the $b$ nodes, with the bounded changes made above, costs $O(p)$ there as well. Formula (2) adds only the fixed-for-this-row denominator $B$, of logarithmic norm $O(\log p)$.

In particular the common denominator ideal outside $\pi$ has logarithmic norm $O(p)$ and has zero $\pi$ valuation. It is principal in $\mathcal O$; a generator $d_p$ has $|d_p|=\exp(O(p))$ at either embedding and is a $\pi$-unit. Hence all $d_pw_j$ are Eisenstein integers of absolute value $\exp(O(p))$, and their sum is $d_p$. This budget does not bound cancellation among the residues at the other prime-to-$p$ torsion points, which is needed to force the original central coefficient to be nonzero.
