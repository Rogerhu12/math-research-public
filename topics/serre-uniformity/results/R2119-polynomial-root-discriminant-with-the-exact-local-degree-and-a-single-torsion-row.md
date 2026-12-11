# Polynomial root discriminant with the exact local degree and a single torsion row

Fix $r=17$ or $19$ and $p$ sufficiently large with $a_p(X_0(r))\ne\pm1$. Keep $D_n,N_n$ of [the exact local preselection](R2119-one-preselected-tower-at-the-exact-local-degree-with-every-original-direction-retained.md), for either one type or all types, and $R_n,c_n$ of [the invariant row](R2119-a-single-invariant-row-saves-two-powers-per-depth-and-is-optimal-among-mixed-intermediate-fields.md). Write $\operatorname{rd}(B)=|\operatorname{disc}(B)|^{1/[B:\mathbf Q]}$. For any rational quadratic twist $E'$ of the original curve let $\mathcal N$ be its conductor.

**Theorem.** At each fixed depth $n\ge1$ one can preselect a field $S/\mathbf Q$ of the same degree $N_n$, with its unique completion $D_n$ at $p$ and the same simultaneous disjointness and splitting properties, satisfying
$$
                      \log\operatorname{rd}(S)\le 40\log N_n .
                                                                    \tag{1}
$$
The choice works for every original curve in the specified range and every $u$. With $A=X_0(r)$, take either $B=S R_n L_u$ or $B=S\mathbf Q(A[p^n])L_u$. Both the corresponding class quotients and the exact degrees of the two cited results hold, and
$$
         \log\operatorname{rd}(B)
             \le \log\operatorname{rad}(\mathcal N)+O_r(u+n\log p).   \tag{2}
$$
The same estimate holds for the whole abelian extension cut out by the corresponding class quotient. These choices of $S$ for different $n$ are made separately. The estimate concerns the actual base and its unramified extension. It does not require a discriminant estimate on the symmetric normal closure.

In particular for a countersequence with $H=h(j(E))$ and $u+n\log p=o(H)$ these fields and extensions have log root discriminant $o(H)$, by [the small conductor bound](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md). For the first guaranteed level of [the cubic bound](R2119-one-complete-auxiliary-line-layer-already-at-degree-cubic-in-the-original-exceptional-prime.md) and $n=1$, one obtains fields of degree $O_r(p^7)$ carrying class quotients of rank $\gg_r p$ after deleting the primes over $p$ and all true poles, with the right hand side of (2) just $\log\operatorname{rad}(\mathcal N)+O_r(\log p)$.

## 1. A small polynomial for the exact local completion

Put $D=D_n$ and $N=N_n=p^a$. The $\mathbf Q_p$-extension $D$ is totally ramified. Indeed in the orbit construction every conjugate of the section is reached already by absolute inertia, so inertia acts transitively on the local embeddings. Take a uniformizer $\pi$ of $D$ and its minimal polynomial $f$ over $\mathbf Q_p$. It has degree $N$ and is Eisenstein. For the valuation normalized by $v_p(p)=1$ one has
$$
                        v_p(f'(\pi))\le a+1-1/N .
$$
The nonzero derivative terms have pairwise distinct fractional valuations and the right hand side is the valuation of the leading term. Take $b=2a+3$. Every monic integral polynomial $g$ of the same degree congruent to $f$ modulo $p^b$ is Eisenstein, and $v_p(g(\pi))>2v_p(g'(\pi))$ with the obvious convention at a root. Hensel's lemma produces a root in $D$, necessarily generating $D$.

Take two distinct primes $l_1,l_2$ between $N$ and $4N$ by Bertrand's postulate applied twice. At these primes require squarefree reductions with factor degrees $(N-1,1)$ and $(2,1,\ldots,1)$ respectively. By coefficientwise Chinese remaindering choose $g\in\mathbf Z[X]$ satisfying all three conditions with coefficients bounded in absolute value by
$$
                          p^b l_1 l_2\le16 N^4 p^3.
$$
The root field has a unique completion at $p$, namely $D$. Its normal closure has group $\mathfrak S_N$ by transitivity and the two cycle types, so the simultaneous disjointness of §2 of the exact local preselection applies directly with base $\mathbf Q$.

For completeness let $M(g)=\prod_\alpha\max(1,|\alpha|)$ over the complex roots. By the circle mean formula for each linear factor, Jensen's inequality and Parseval, $M(g)$ is at most the Euclidean norm of the coefficient vector. Hadamard's inequality on the Vandermonde matrix bounds the absolute polynomial discriminant by $N^N M(g)^{2N-2}$. Since the field discriminant divides it, we obtain
$$
                 \operatorname{rd}(S)\le N(N+1)(16N^4p^3)^2 < N^{40}.
$$
This proves (1).

## 2. The compositum

For a Galois number field $V/\mathbf Q$ of degree $d$ ramified only at primes in $\Sigma$ one has
$$
               \log\operatorname{rd}(V)\le\sum_{q\in\Sigma}\log q+\log d .
$$
Indeed after the maximal unramified local extension inside its completion, the derivative argument of §1 with a uniformizer gives normalized different valuation at most $1-1/e_q+v_q(e_q)$, using $e_q\mid d$. Subfields have no larger root discriminant by transitivity of the different. For linearly disjoint fields the root discriminant of the compositum is bounded by the product, by taking the order given by the tensor product of their integer rings.

The projective field $L_u$ is unchanged on twisting and is unramified outside $r\mathcal N$ by good reduction. Its degree is $r^{3(u-1)}r(r^2-1)$. The full target torsion field is unramified outside $p r$, with degree at most $p^{4n}$, using good reduction of $X_0(r)$ outside $r$. The two fields are linearly disjoint by §1 of the invariant row theorem, and $S$ is disjoint from their compositum. Thus (1) and $\log N_n\le8n\log p$ give (2). The class quotient arguments only use the local and disjointness properties at this fixed $n$ and so give their full stated ranks and degree formulas. Relative unramifiedness preserves root discriminant. Finally at the indicated first guaranteed level the top summand alone has rank $(r^2-1)r^{u-2}\gg_r p$ and the row base has degree $p^2(p^2-1)[L_u:\mathbf Q]\ll_r p^7$, as claimed.
