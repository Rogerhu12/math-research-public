# A subpower exceptional level count through the eight-root-e discriminant range

**Theorem (proved).** With the original radical $\mathcal R$ of the [moving level theorem](R2119-an-unconditional-sparse-set-of-levels-for-moving-curves-of-superpolynomial-radical.md), let $L=\log X$. For any fixed $\epsilon,\delta>0$ the number of primes $p\in[X,2X]$ admitting an actual non-CM exceptional pair with
$$
             \log\mathcal R(E)\le \frac{L^2}{(\log L)^3},
        \qquad |\operatorname{disc}K|\le X^{8\sqrt{\mathrm e}-\delta}
                                                                    \tag{1}
$$
is $O_{\epsilon,\delta}(X^\epsilon)$. Here $\mathrm e$ is the base of natural logarithms, $K$ is the actual Cartan quadratic field, and both $K$ and $E$ can vary independently with the prime subject to (1). In particular this applies without any separate condition on $K$ when $\mathcal R(E)\le p^{8\sqrt{\mathrm e}-\delta}$, after a slight decrease of $\delta$, by the sign conductor bound.

## 1. A harmonic lower bound with small primes removed

We may take $0<\delta<1$. Write
$$
        z=\exp(L/(\log L)^{3/2}),\qquad
        Y=X^2/8,\qquad x=X^{2\sqrt{\mathrm e}-\delta/8}.
$$
For every nonprincipal primitive quadratic character $\chi$ of conductor $D\le X^{8\sqrt{\mathrm e}-\delta}$ we claim
$$
                      \sum_{\substack{z<\ell\le Y\\\chi(\ell)=-1}}
                              \frac1\ell\gg_\delta 1.             \tag{2}
$$
All sums with index $\ell$ in this proof are over primes.

Make a completely multiplicative function $g$ by setting $g(\ell)=1$ for $\ell\le z$ and using $\chi(\ell)$ elsewhere. Write $g=\chi*h$ under Dirichlet convolution. Then $h$ is supported on $z$-smooth integers and $h(\ell^a)=1-\chi(\ell)$ for $\ell\le z$, $a\ge1$. With $\beta=1/\log z$,
$$
           \sum_d\frac{|h(d)|}{d^{1-\beta}}
            \le\prod_{\ell\le z}\left(1+
                        \frac{2}{\ell^{1-\beta}-1}\right)
                 \ll (\log z)^{C}
$$
for an absolute $C$, by the prime harmonic sum and $\ell^\beta\le\mathrm e$. Thus for any fixed $b>0$ the part of $\sum_d|h(d)|/d$ beyond $X^b$ is $o(1)$, by multiplication by $X^{-b\beta}$.

Take $b=\delta/32$. For $d\le X^b$ the length $H=x/d$ exceeds $D^{1/4} X^{\delta/16}$. The classical Burgess estimate gives, uniformly here,
$$
                   \left|\sum_{m\le H}\chi(m)\right|
                              \ll_\delta H X^{-c_\delta}
$$
for some $c_\delta>0$. Indeed the cube-free modulus estimate is
$O_{k,\eta}(H^{1-1/k}D^{(k+1)/(4k^2)+\eta})$ for a positive integer $k$. Take $k$ sufficiently large in terms of $\delta$ and then $\eta$ sufficiently small. For a fundamental discriminant with a factor eight, split into classes modulo eight and apply the same shifted-interval estimate to the odd squarefree part, since the progression step is a unit there. Complete periods may be dropped when needed. A bounded conductor is handled by periodicity. See D. R. Heath-Brown, [*Burgess's Bounds for Character Sums*, 2012, opening statement of the Burgess bound](https://arxiv.org/pdf/1203.5219).

Summing the convolution, with the trivial bound beyond $X^b$, yields $\sum_{n\le x}g(n)=o(x)$. The proportion of zeros is at most $\sum_{\ell\mid D,\ \ell>z}1/\ell=o(1)$. Consequently $(1/2+o(1))x$ integers up to $x$ have negative value and each contains a prime factor $\ell>z$ with $\chi(\ell)=-1$. The union bound gives a harmonic sum up to $x$ of at least $1/2-o(1)$. The entire contribution above $Y$ is at most
$$
              \log\frac{\log x}{\log Y}+o(1)
                  =\log(\sqrt{\mathrm e}-\delta/16)+o(1)<1/2
$$
with a fixed gap. This proves (2).

## 2. Large inert mass forces a bad symmetric square

Apply §§1–3 of the moving level proof with $B=L^2/(\log L)^3$. Those sections only use that the analytic conductors are bounded by $\exp(CB)$ and that the number of candidate levels per specified symmetric square is $O(1+B/L)$. The earlier restriction on $B$ was used in §4 for the degree-one zero density argument. Here use only the degree-three test, of width
$$
                     \alpha=b_0 L/B
$$
for $b_0>0$ sufficiently small in terms of $\epsilon$. The number of primes for which $\Pi$ or $\Pi_\chi$ is exceptional for this test is $O((1+B/L)\exp(C_0 b_0 L))=O_\epsilon(X^\epsilon)$.

Otherwise apply (4) of that proof to both representations on dyadic intervals starting at $V$ between $z/2$ and $Y$, with the same nonnegative smooth majorant of $[1,2]$ and support in $[1/2,3]$. More explicitly take the intervals with starting points $Y/2,Y/4,\ldots$ down to the first at most $z$. Their supports lie below $p^2/4$ since $3Y/2<p^2/4$. Thus the Hasse implication (2) of that proof applies throughout. Subtracting the prime sums shows
$$
       \sum_{\substack{V\le\ell\le2V\\\chi(\ell)=-1}}\frac{1}{\ell}
          \ll (B+L)^3(V^{-\alpha}+V^{-1/2})+(B+L)/V .
$$
The last term restores all omitted primes. Now $\alpha\log(z/2)\gg_\epsilon(\log L)^{3/2}$, so summing over $O(L)$ intervals gives $o(1)$, contrary to (2) here. This proves the theorem.

This excludes all but a subpower number of possible levels in the specified ranges. It does not bound the largest exceptional level or the largest allowed value of $\mathcal R$.
