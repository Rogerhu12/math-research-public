# Coherent rational generators with small coordinates and the ordinary Hermite character

**Proved.** Use the [ordinary lattices and linear functional](2026-12-10-one-rational-ordinary-lattice-with-an-exact-global-logarithmic-denominator.md). One can impose compatibility at **all** multiples of six, coefficient bounds independent of subsequent degrees, and removal of every external denominator, simultaneously. In fact the full quotient has an explicit identification with the split part of $\mathbf Q/\mathbf Z$, not just an abstract isomorphism.

At a retained $p$ write $F=B_pP$, $r=1+p$. Define
$$
           \lambda_p(P)= \frac{F(r)-F(1)}{p-1}\pmod R,
       \qquad R=\widehat{\mathbf Z_p^{\rm nr}} .
$$
Here $p-1$ is the value of $\ell(t^{p-1})$ at $r$ for $\ell(Y)=\log_p Y/\log_p r$. This is independent of the ordinary isomorphism: replacing the formal parameter by a unit rescaling changes the numerator by a second difference, integral on $J_N$. Consequently $\lambda_p(P)$ is fixed by Frobenius modulo $R$. The fixed group in $\operatorname{Frac}(R)/R$ is $\mathbf Q_p/\mathbf Z_p$ (reduce to a finite power of $p$ and use the Witt coordinates, each fixed in $\mathbf F_p$). Its kernel on $J_N$ is exactly the $I_{p,N}$ condition. By the local lengths proved there, taking the sum of the primary parts in $\mathbf Q/\mathbf Z$ yields
$$
   \lambda:J_N/I_N\xrightarrow{\sim}B_N^{-1}\mathbf Z/\mathbf Z .
                                                                    \tag{1}
$$
This respects the natural inclusions with no choice of a local unit.

The scalar $A_p$ is itself in $\mathbf Z_p$: in the integral against the unit-restricted measure of $C$, conjugating the ordinary isomorphism translates the logarithm by a constant and does not change the integral, by mass zero. More directly, the homomorphism on units represented by $F(t)-F(1)$ modulo $R$ is precisely $\lambda_p(P)\ell(t^{p-1})$. Integration gives the **oriented** equality
$$
                          H(P)\equiv \lambda_p(P) A_p\bmod R.       \tag{2}
$$
As the right multiple is rational modulo $R$ on the left for every class $1/p^b$, this also proves the rationality assertion by taking $b\to\infty$.

## Representatives and the complete finite places

Write $w=x^{-1/2}$ on $E_1$. As in the fixed rational chart, $C$ is a fixed rational combination of terms
$$
                \sigma^{6i}(x\sigma^2)^{45-3i},\qquad 0\le i\le15 .
$$
In the reduced additive frame $x\sigma^2=(\sigma')^2-\sigma\sigma''$. By Y. Ônishi, [*Universal elliptic functions* (2010), Theorem 2.10](https://arxiv.org/pdf/1003.2927#page=7), the normalized $\sigma$ for $y^2=x^3+1$ is Hurwitz integral over $\mathbf Z$: the parameter $\mu_1$ is zero. Differentiation and multiplication preserve this ring by the binomial rule. Hence a single positive integer $c$ clearing the rational chart coefficients makes every $c h_n$ an integer. Enlarge $S$ once by its prime factors. Thus $cH(I_N)\subset\mathbf Z$, and $cH(J_N)$ is integral at every place not retained.

Choose the class $1/B_N$ in (1), with $B_0=1$. There is a unique representative $P_N=\sum_{6\mid j,\ 0<j\le N}c_{N,j}X^j$ satisfying
$$
                 -1/(2B_j)\le c_{N,j}<1/(2B_j).                    \tag{3}
$$
Indeed, reduce in descending order using the leading coefficient lattices of $I_j$. The highest nonzero coefficient of a difference proves uniqueness. The leading coefficient need not have numerator one: $B_N M_N c_{N,N}$ is an integer prime to $M_N$ when $M_N>1$, since the specified class generates the quotient by the preceding degree. If $M_N=1$, the entire polynomial agrees with $P_{N-6}$.

Define $b_N$ by $0\le b_N<B_N$ and
$$
             cH(P_N)\equiv b_N/B_N\pmod{\mathbf Z}.
$$
By (1)–(2) one has
$$
 \begin{split}
    b_N&\equiv c A_p\bmod p^{e_p(N)}\qquad(p\ {\rm retained}),\\
    b_N&\equiv b_{N-6}\bmod B_{N-6},\qquad
       M_N P_N-P_{N-6}\in I_N,\\
    \operatorname{den}(cH(P_N))
         &=\prod_{p\ {\rm retained}}p^{(e_p(N)-v_p(A_p))_+}.         \tag{4}
 \end{split}
$$
These are identities at all finite places, with the same $c$ at every degree. In the first line it is the rational fraction $1/B_N$ in the $p$-component that is multiplied by $A_p$, not $1/p^{e_p(N)}$ without the complementary unit.

## The archimedean cost

The Hermite evaluation of this representative is at most exponential:
$$
               \sum_{6\mid j,\ 0<j\le N}|c_{N,j} h_j|\le \exp(O_S(N)).
                                                                    \tag{5}
$$
Indeed in its reduced additive frame the absolute value of the original section times its Gaussian metric is lattice periodic and bounded on a compact fundamental parallelogram. Thus $|C(z)|\le C_1\exp(C_2|z|^2)$ with fixed constants. Cauchy's inequality at radius $\sqrt j$ gives $|h_j|\le\exp(\tfrac12 j\log j+O(j))$. By (6) of the local second difference calculation, $\log B_j=\tfrac12 j\log j+O_S(j)$. Apply (3) term by term. This estimate does not require cancellation between rows or an unknown sign of a central value.

If only a finite list $T$ contributes ordinary finite primary groups among the retained primes, then for every $N$ the nonzero integer
$$
         \prod_{p\in T}p^{e_p(N)}=\exp\left(
           N\sum_{p\in T}\frac{p\log p}{(p-1)^2}+O_T(\log(2N))\right)
$$
clears the denominators for the entire prefix through $N$. Indeed $e_p$ is monotone and Legendre's formula gives the displayed asymptotic. Equivalently every $b_N$ is divisible by the complementary factor of $B_N$. When $b_N\ne0$, this forces both $b_N$ and $B_N-b_N$ to be at least $B_N\exp(-O_T(N))$. An upper bound on the untreated **real** reading as in (5) is not a corresponding bound on its distance to an integer. Neither the compatibility nor (5) alone excludes these divisibilities.
