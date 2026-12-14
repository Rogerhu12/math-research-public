# R4144 — One common unit logarithm against two fixed finite quaternionic functions gives the original Fermat derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-common-unit-logarithm-against-two-fixed-finite-quaternionic-functions-gives-the-original-fermat-derivatives.md)。以下保留全部证明正文。

# One common unit logarithm against two fixed finite quaternionic functions gives the original Fermat derivatives

Let $\mathcal R=\mathbf Z[\omega]+\mathbf Z[\omega]j$, $H=(\mathcal R/3)_{N=1}$, $U=\mathcal R^\times\bmod3$ and $\mathcal C=U\backslash H$. Use the [three-colour measures](../notes/2026-12-14-the-full-four-shell-projector-is-an-exact-three-colour-ordinary-edge-measure-for-both-rank-two-fermat-cubics.md) of $F_{19},F_{37}$. Their rational functions $R_t$ and different projective domains can all be removed from the test. Both regulators are then read by the same multiplicative coordinate on the full unit group.

For $J\in\mathbf P^1(\mathbf F_n)$ let $r_J$ generate the left ideal with rows in $J$ modulo $n$, with $Nr_J=n$. Its old coset $U(r_J\bmod3)$ is independent of the generator. Write $w_n(u:v)=\xi_n(u/v)$ off the axes and zero on them. For $x$ invertible modulo $3n$ with $Nx\equiv1\bmod3$, put
$$
       \phi_n(x)=\sum_{\substack{J\in\mathbf P^1(\mathbf F_n)\\
                                     r_Jx\bmod3\in U}}
                         w_n\big(J M_n(x)\big),                          \tag{1}
$$
where $M_n(x)$ is the split quaternion matrix. The row action is on the right. Left multiplication of $x$ by a global unit preserves (1), by right multiplication on the norm-$n$ left-generator classes. Multiplication by a rational scalar prime to $3n$ has no effect.

Use $s=b+1$ and the generator $t_L$, $Nt_L=p^s$, of the line $L$ at the study prime. Set
$$
 \mu_{n,p}(L)=\alpha^{-s}\big(\alpha\phi_n(t_L)-\phi_n(t_{L^-})\big).     \tag{2}
$$
With $\ell_p(z)=\log_p(z)/\log_p(1+p)$ and $[m]$ the basis element for $m\bmod p^b$, the full regulator in the finite wild group ring is
$$
 \widetilde L_n\bmod((1+T)^{p^b}-1)=
 \frac32\,\xi_n(3)^{-1}\frac{\alpha-1}{(\alpha+1)(\alpha-\beta)}
      \sum_{z\in(\mathbf Z/p^{b+1})^\times}
                 \mu_{n,p}((z:1))[\ell_p(z/3)].                         \tag{3}
$$
Its first moment gives the true raw first derivative modulo $p^b$. At $b=1$ the parent term integrated against the logarithm vanishes modulo $p$: each unit modulo $p$ has $p$ lifts with all possible logarithmic indices. The normalization at zero in the preceding note restores the unmodified original derivative.

## Switching the two actual norm factors

For each $Nt=n$ its matrix acts invertibly at $p$ and fixes the tree root. In the previous finite sum use $L'=L M_p(t)$, so $R_t(L)=z'/3$ and $(L')^-=L^- M_p(t)$. For this $L'$ there is a factorization in $\mathcal R$
$$
                   t_{L'M_p(t)^{-1}}t=r\,t_{L'},\qquad Nr=n.             \tag{4}
$$
Indeed the product has rows on $L'$ modulo $p^s$, hence belongs integrally to $\mathcal R t_{L'}$. Its row at $n$ is $J(t)=J(r)M_n(t_{L'})$, since the left factor has norm a power of $p$. As $t$ traverses all $n+1$ left-unit orbits, $J(r)$ runs over the lines bijectively. Each orbit has twelve representatives and the old condition becomes $r t_{L'}\bmod3\in U$. Replacing any generator changes at most a left unit. The same formula holds at the parent. Thus pointwise in $L'$,
$$
 \sum_{Nt=n}w_n(t)
     \left(\mathbf1_{t_{L'M_p(t)^{-1}}t\bmod3\in U}-\tfrac13\right)
                  =12\phi_n(t_{L'}).
$$
Here $\sum_{Nt=n}w_n(t)=0$. The three-colour formula now gives (3), and identifies (2) with the sum of the old bounded edge measures transported by the fixed rotations $M_p(t)$ with their indicated weights. In particular (2) is bounded and compatible.

## The distinguished old class

For $x\bmod3\in U$ the subset in (1) consists of the lines with a norm-$n$ generator having a coordinate divisible by $3$. At $n=19$ these are exactly the axes. A nonzero coordinate $3u$ would have norm $9$ (norm $18$ would require a norm-$2$ Eisenstein integer). The complementary norm $10$ is impossible since $2$ is inert. The twelve norm-$19$ generators in $\mathbf Z[\omega]$ and their $j$-multiples give the axes. Hence on this old class
$$
               \phi_{19}(x)=w_{19}(\operatorname{row}_1 M_{19}(x))+
                            w_{19}(\operatorname{row}_2 M_{19}(x)).
$$
The other two subsets have nine lines each by the old counts. At $n=37$ a nonzero coordinate divisible by $3$ can have norm $9,27,36$, with complementary norms $28,10,1$. There are twelve elements of norm $28$ since $7$ splits and $2$ is inert; the norm-$10$ count is zero. Including interchange of coordinates gives $144+72=216$ nonaxis generators and $24$ axis generators, so the subset sizes are $20,9,9$.

Each $\phi_n$ is a nonzero function on the norm-one matrix subgroup at $n$ with the old class prescribed. Each selected subset is proper and nonempty, and $w_n$ is a nonzero mean-zero vector on the projective line. By double transitivity, the zero-sum representation of $\mathrm{SL}_2(\mathbf F_n)$ in characteristic zero is absolutely irreducible. The translates of $w_n$ therefore pair nontrivially with the subset indicator, and their average is zero. The two finite components at $19$ and $37$ may be chosen independently. Formula (3) requires the actual values along the norm-$p^s$ vertices for the original primary finiteness test.
