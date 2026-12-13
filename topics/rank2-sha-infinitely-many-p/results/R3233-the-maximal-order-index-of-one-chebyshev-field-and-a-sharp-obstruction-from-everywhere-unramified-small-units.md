# R3233 — The maximal order index of one Chebyshev field and a sharp obstruction from everywhere unramified small units

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-maximal-order-index-of-one-chebyshev-field-and-a-sharp-obstruction-from-everywhere-unramified-small-units.md)。以下保留全部证明正文。

# The maximal order index of one Chebyshev field and a sharp obstruction from everywhere unramified small units

Take $k=j!$, $m$, $T$, $D_j$, $K_j$, $B_j$, $\epsilon_j$ and $L_j$ from the [two-type real quadratic construction](../notes/2026-12-13-a-single-real-quadratic-unit-detects-both-usual-primary-sets-by-all-the-ramification-of-one-cyclic-extension.md). In particular $T$ is odd, $\gcd(T,m)>1$, $v_p(T)\ge 1+v_p(k)$ for each $p\mid m$, and $T^2-4=D_j f_j^2$ with $f_j>0$. Use the monic polynomial $P_m$ given by $P_m(z+z^{-1})=z^m+z^{-m}$, let $x=\epsilon_j^{1/m}+\epsilon_j^{-1/m}$ with the positive root, and set $F=\mathbf Q(x)$. Define the positive integer
$$
 H_j=f_j^{(m-1)/2}\prod_{p^\ell\parallel m}p^{(m/p^\ell)(p^\ell-1)/(p-1)} .
$$
Then $P_m(X)-T$ is irreducible. The full index of its order divides $H_j$ and
$$
 \frac{H_j}{[\mathcal O_F:\mathbf Z[x]]}
     =\prod_{p^\ell\parallel m}
                    p^{(m/p^\ell)(p^{c_p}-1)/(p-1)},
 \qquad c_p=(1+v_p(j!)-t_p)_+ .                                       \tag{1}
$$
In particular there are **no** unspecified square factors from primes of bad reduction in this formula. Put $R_j=m^{-1}\log(H_j/[\mathcal O_F:\mathbf Z[x]])$. Then
$$
 0\le R_j\ll 1/j,\qquad
 \lim R_j^{1/j}=\sup_{\substack{p\ {\rm retained}\\t_p<\infty}}
                                     p^{-1/(p-1)},                     \tag{2}
$$
with empty supremum zero. The limit is one if and only if $E_{225}$ has finite whole usual primary at infinitely many primes of either type together. A small-height obstruction to full index fails even for a sequence of simultaneous unramified radicals of nearly minimal height, as shown below.

## The global index

Write $z=\epsilon_j^{1/m}$. The $m$ automorphisms over $B_j$ send $x$ to $\zeta z+(\zeta z)^{-1}$, $\zeta\in\mu_m$. These are distinct since $z>1$, proving irreducibility. The polynomial discriminant in absolute value is
$$
        m^m(T^2-4)^{(m-1)/2}.
$$
Indeed differentiation gives $P_m'(v+v^{-1})=m(v^m-v^{-m})/(v-v^{-1})$. In the product over $v=\zeta z$, the denominator product is $z^m-z^{-m}$ since $m$ is odd.

For $p\mid m$, make the unramified base change to a field $U$ containing both quadratic roots and $\mu_4$, as in the real quadratic construction. The trace map $v\mapsto v+v^{-1}$ identifies the roots of $X^m-\epsilon_j$ with those of $P_m(X)-T$ equivariantly over $U$. Hence it identifies the étale algebras, and unramified base change preserves the normalized discriminant exponent. Using the principal unit $\epsilon_j/\iota$ with $v_p(\epsilon_j/\iota-1)=v_p(T)$, the [local algebra computation](../notes/2026-12-13-the-wild-inertia-and-absolute-discriminant-of-small-radicals-of-the-native-ordinary-moments.md) gives
$$
 \frac1m v_p(|{\rm disc}(F)|)=\ell-\frac{2(1-p^{-h_p})}{p-1},
       \qquad h_p=\min(\ell,v_p(T)-1)=\ell-c_p .                       \tag{3}
$$
The shifted Eisenstein argument and the cyclotomic different there are unchanged over unramified $U$.

At any finite $l\nmid m$ the cyclotomic field is unramified and the radical extension over $B_j$ is unramified. Thus the field discriminant can only have contributions there from $l\mid D_j$. Such $l$ are odd. Inertia then has order two, acts trivially on $\mu_m$ and by inversion on $\epsilon_j$. Its permutation on the $m$ roots of $P_m(X)-T$ is $i\mapsto b-i$ on $\mathbf Z/m$ for some $b$, with one fixed point and $(m-1)/2$ pairs. The tame discriminant exponent is therefore $(m-1)/2$ by summing the residue degrees times ramification indices minus the residue degrees. There is no contribution at two. Dividing polynomial by field discriminant and taking square roots proves (1).

## Exponential rate

We obtain
$$
 R_j=\sum_{p^\ell\parallel m}
        \frac{\log p}{p-1}(p^{-h_p}-p^{-\ell}),\qquad h_p\ge v_p(j!).
$$
For $p\le\sqrt j$ the sum is $O(\log j\cdot 3^{-\lfloor\sqrt j\rfloor})$. For larger primes group by $r=\lfloor j/p\rfloor$. On $j/(r+1)<p\le j/r$ the total weight $\log p/(p-1)$ is bounded by Chebyshev, while $p^{-h_p}\le (r+1)j^{-1}j^{-(r-1)/2}$. This proves the asserted upper bound. An infinite $t_p$ gives zero identically. For fixed finite $t_p$ one eventually has $h_p=v_p(j!)+t_p$ and $c_p\to\infty$. Thus the individual summand has $j$-th root tending to $p^{-1/(p-1)}$. Finitely many terms give the maximum, and in the infinite case the lower bounds approach one. This proves (2).

## The unramified alternative really occurs for small quadratic units

For the same $m$ replace the odd input $A'$ in the real quadratic construction by
$$
                        A'_0=m\,{\rm rad}(m).
$$
Keep the **identical** auxiliary prime and congruence rules applied to this new input. The proof of primitivity uses only oddness and the size and congruences for $l$. It therefore again gives a quadratic unit $\epsilon_0$ generating a cyclic Kummer extension of degree exactly $m$ over the corresponding quadratic-cyclotomic field. This time $v_p(T_0)=\ell+1$ for every $p^\ell\parallel m$, so $h_p=\ell$ everywhere. The extension is unramified at all finite places, every place above $m$ splits completely, and the index attains the corresponding $H_j$. Moreover
$$
        \frac{\log m}{2m}\le h_{\rm abs}(\epsilon_0^{1/m})
                                  \ll\frac{\log m}{m},
$$
since $m\le A'_0\le m^2$, $T_0\ge A'_0$ and $T_0\ll (A'_0m)^3$ (for the lower bound $\epsilon_0>T_0-1\ge m$). The order of magnitude is forced for this trace condition since $m\mid T_0$ and a real unit of trace $T_0\ge m$ has log size at least $\log(m-1)$. Thus a general small-height argument on these quadratic unit radicals, even imposing full degree, complete splitting above $m$ and no other relative ramification, allows the exact zero alternative. The remaining lower bound in (2) requires information special to the original section.
