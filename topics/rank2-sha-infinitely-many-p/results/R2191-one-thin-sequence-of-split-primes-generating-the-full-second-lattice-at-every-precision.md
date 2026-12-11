# R2191 — One thin sequence of split primes generating the full second lattice at every precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-thin-sequence-of-split-primes-generating-the-full-second-lattice-at-every-precision.md)。以下保留全部证明正文。

# One thin sequence of split primes generating the full second lattice at every precision

Keep the degree-$90$ lattices $\mathcal M_N,\mathcal B_N$, the localized coefficient ring $R$, $r_p=p-\chi_K(p)$, $e_p$ and the integral prime rotation operators
$$
         D_{\ell,N}=\ell^{2e_\ell}\bar\pi_\ell^N(1-\rho(g_\ell)),
        \qquad g_\ell=\pi_\ell/\bar\pi_\ell
$$
of [the small-factor and large-sieve comparison](../notes/2026-12-11-generating-the-second-jet-lattice-by-small-prime-rotations-with-subexponential-loss.md). Write $e=\exp(1)$ in the numerical exponents below.

**Theorem.** Given any $\alpha>1/(2\sqrt e)$, there is a single increasing sequence of rational split primes $\mathcal P$ with
$$
       \#\{\ell\in\mathcal P:\ell\le x\}
                  \ll_\alpha \log(2x)
$$
such that for every sufficiently large $N$
$$
 \boxed{\quad \mathcal B_N=\sum_{\substack{\ell\in\mathcal P\\\ell\le N^\alpha}}
                          D_{\ell,N}\mathcal M_N .\quad}                \tag{1}
$$
One may use a fixed multiplicative constant in the cutoff to include all $N\ge6$. The choice is independent of the section being tested and works after any further deletions. The largest operator norm in additive Euclidean degree coordinates, at either embedding, is at most
$$
                    \exp\big((\alpha/2)N\log N+O(N)\big).
$$
In particular the exponent of $N!$ can be taken arbitrarily close from above to $1/(4\sqrt e)$. This size bound concerns the operators themselves, without a bound on the size of an integral lift in the domain. There is no error factor in (1).

We prove the short character estimate used in the argument, including the split algebra case. The amplification is the Burgess method, with a Vinogradov smooth-number step. The only input for complete character sums is the classical Weil bound for multiplicative characters over a finite field.

## Cancellation on a short norm disk

Let $p$ be a large prime prime to $6$. Pull a nontrivial character of the residual norm-one group back by $z\mapsto z/\bar z$ to $\chi$ on $\mathcal O_K/p$, extended by zero on nonunits. At a split prime the two factors are nontrivial inverse characters. Fix $0<\delta<1/16$ and set $H=p^{1/4+\delta}$. Then
$$
                   \sum_{|z|\le H}\chi(z)=o_\delta(H^2)               \tag{2}
$$
uniformly in these characters, with $z$ ranging over the Eisenstein integers.

Take an integer $s$ sufficiently large that $1/s<\delta$, $B=\lfloor p^{1/s}\rfloor$ and $D=H p^{-3\delta/2}$. Average the sum under shifts $ab$ where $a\in\mathcal O_K$, $0<|a|\le D$, and $1\le b\le B$ is a rational integer. The boundary cost is $O(HDB+H)=o(H^2)$ by unit lattice cells. Every $a$ is invertible modulo $p$ since $|a|^2<p$. Let $\nu(u)$ count the pairs $(z,a)$ with $0<|z|\le H$ and $z/a=u\bmod p$. Omitting $z=0$ in the shifted averages costs at most one. Then
$$
     \sum_u\nu(u)\ll H^2D^2,\qquad
     \sum_u\nu(u)^2\ll H^2D^2 p^{o(1)} .
$$
Indeed equality of ratios implies the genuine equality $z_1a_2=z_2a_1$, as $2HD<p$. Given $z_1,a_2$ there are $p^{o(1)}$ factorizations of the nonzero product by the ordinary divisor bound and unique factorization.

For $S(u)=\sum_{b\le B}\chi(u+b)$ we have
$$
          \sum_{u\in\mathcal O_K/p}|S(u)|^{2s}
                    \ll_s p^2 B^s+pB^{2s}.
$$
In the expansion the $O_s(B^s)$ tuples with no singleton are bounded trivially. Any singleton gives a simple zero or pole of the rational function, ruling out a power of the character order. The Weil bound gives $O_s(p)$ over the field of size $p^2$, or $O_s(\sqrt p)$ in each of the two prime-field factors separately. Deleting zero arguments in the rational function incurs only the same order of error. Hölder applied to $\sum\nu(u)|S(u)|$, divided by the number of shifts, bounds the normalized average relative to $H^2$ by
$$
        \ll_s p^{o(1)}
          \left(\frac{p^2/B^s+p}{H^2D^2}\right)^{1/(2s)} .
$$
Since $H^2D^2=p^{1+\delta}$ this proves (2).

## Keeping witnesses among primes of comparable logarithmic size

Fix
$$
  1/(2\sqrt e)<\theta<\min(\alpha,1/2).
$$
Take $\delta$ in (2) so small that $\log((1/2+2\delta)/\theta)<1/2$. We claim there are fixed $\beta,c>0$ such that for every large $p$ and every nontrivial residual torus character $\xi$ trivial on $\mu_6$,
$$
       \sum_{\substack{p^\beta<\ell\le p^\theta\\
              \ell\ {\rm split},\ \xi(g_\ell)\ne1}}\frac1\ell\ge c.     \tag{3}
$$
A lower cutoff is important for selecting a single sparse sequence.

Here is the sieve detail. Put $x=p^{1/2+2\delta}$, $z=p^\beta$ and
$$
      V(z)=\prod_{N\mathfrak q\le z}(1-1/N\mathfrak q)
                        \asymp 1/\log z
$$
over prime ideals of $\mathcal O_K$, by the ordinary Mertens estimates in progressions and convergence at the inert prime ideals. Call an element rough if it is nonzero with no prime ideal divisor of norm at most $z$. Let $c_K$ denote the area of a unit disk divided by the covolume. Given any small $\epsilon>0$ we can fix $L$ large enough, and then $\beta>0$ sufficiently small, to have
$$
 \begin{split}
 \sum_{|w|^2\le x,\ w\ {\rm rough}}(1-\operatorname{Re}\chi(w))
       &\ge (1-\epsilon)c_K x V(z),\\
 \#\{w:\ |w|^2\le y,\ w\ {\rm rough}\}
       &\le (1+\epsilon)c_K y V(z)\qquad (z^L\le y\le x).
 \end{split}                                                        \tag{4}
$$
For completeness group prime ideals by $z^{2^{-j-1}}<N\mathfrak q\le z^{2^{-j}}$, $j\ge0$, ending at the last nonempty group. In each group take the inclusion-exclusion upper and lower polynomials $U_j,L_j$ for no divisor, truncated at even order $2(h+j)$ and the next odd order. Then $\prod U_j$ is an upper bound, and a lower bound is given by
$$
            \prod U_j-\sum_j(U_j-L_j)\prod_{i\ne j}U_i .
$$
This follows by telescoping against the actual indicators, since each upper bound is nonnegative. In the independent model with prime ideal probabilities $1/N\mathfrak q$, each group's reciprocal sum is bounded by an absolute constant $B$ and its survival probability is bounded below by an absolute positive constant. The expected gap of that group is at most $B^{2(h+j)+1}/(2(h+j)+1)!$. Taking $h$ large makes both products with the indicated error agree with $V(z)$ to any prescribed relative accuracy, by independence and summability of the relative gaps.

All resulting squarefree ideals have norm at most $z^{C_h}$ since $\sum_j(2(h+j)+1)2^{-j}<\infty$, and coefficients are bounded by $1+$ the number of groups. There are $O(z^{C_h})$ such ideals by the planar lattice bound. Multiples of an ideal of norm $d$ have nonzero count $c_K y/d+O(1+\sqrt{y/d})$ in that disk. Thus $L>4C_h+4$ suffices for the unweighted estimate. In the weighted estimate at $x$, the character sum on multiples has power saving relative to $x/d$, uniformly for $d\le z^{C_h}$ once $\beta C_h<\delta$. Indeed factor out a generator and apply the proof of (2) at radius $\sqrt{x/d}$, with its exponent above $1/4$ in $[\delta/2,\delta]$, using $1/s<\delta/2$. The reciprocal ideal sum up to $z^{C_h}$ is $O(\log z)$ by lattice counting. Thus the total character error is $o(x V(z))$, proving (4).

We bound the rough elements of norm at most $x$ with a prime ideal divisor of norm $q>p^\theta$. For $q\le x/z^L$ the unweighted count in (4) on the cofactor gives, after summing, an upper bound
$$
        (1+\epsilon)c_K x V(z)
             \left(\log\frac{1/2+2\delta}{\theta}+o(1)\right).
$$
This uses the reciprocal sum of **prime ideals**, with both orientations at split primes. For $q>x/z^L$ sum instead over rough cofactors of norm $d\le z^L$. There are $O(x/(d\log x))$ possible prime elements for each when $\beta L$ is small enough, by the rational prime number bound including the finitely many associates. The reciprocal sum of these cofactors is $O_L(1)$, by the Euler product of primes in $(z,z^L]$ with the unit multiplicity. Hence the latter count is $O_L(x/\log x)=O_L(\beta x V(z))$.

Each discarded element has weight at most two. By the strict inequality in the choice of $\delta$, choose first $\epsilon$ small, then $L$ as above, then $\beta$ small. The remaining total weight is $\gg x V(z)$. Every element with positive weight among these has a split prime factor counted by (3), since rational factors and units have trivial character. For each such factor the upper estimate (4) applies to the cofactor, since $x/p^\theta\ge z^L$ after decreasing $\beta$. Counting both orientations and using the weight bound two proves (3).

## The principal part and large exterior primes

We record a supply of primitive directions with **all** their prime factors in a power interval. For each fixed $0<b<1$ there are $a>0$ and $\gg_b X/\log X$ distinct directions represented by products of a fixed number $k\ge2$ of distinct chosen generators of split primes in $[X^a,X^b]$, of product norm between $X/2$ and $X$. Moreover each specified prime $\ell$ participates in at most $O_b(X/(\ell\log X))$ of these directions.

Indeed choose $k$ so $1/k<b$ and pick the first $k-1$ primes distinctly with exponents in a fixed narrow interval just below $1/k$ so that for their product $h$ the last prime interval $[X/(2h),X/h]$ has exponents strictly between $1/k$ and $b$ for large $X$. Take $a$ smaller than all these exponents. The progression prime number theorem gives $\gg_b X/(h\log X)$ choices at the last step and the sum of $1/h$ is bounded below by the reciprocal prime sum on the first interval. The multiplicity is at most $k!$ by factorization. With any one prime prescribed, leave any other one to the end, use the upper prime number bound and bounded reciprocal sums in $[X^a,X^b]$ for the remaining factors. This proves the assertion.

For a large $p$ use $X=p^2/4$ and $b$ so small that $X^b\le p^\theta$. The resulting directions are distinct modulo $p^2$, by separation of cross products, and $\gg p^2/\log p$ in number. Only $p+1$ at most can have trivial principal component there. Thus, by the participation bound, the reciprocal sum of the split primes $\ell\in(p^\beta,p^\theta]$ giving nontrivial first principal digit is bounded below absolutely, decreasing $\beta$ as needed. One such digit generates the principal group.

For an integer window bound $M$ put $X=M(\log M)^2$. At every $p>4X$ all the directions from this construction are distinct modulo $p$ and there are $\gg X/\log X$ of them. Given **any** subgroup of order at most $M$ in the residual group, all but at most $M$ of the directions are outside it. Thus the split primes whose rotations are outside the subgroup have reciprocal sum bounded below uniformly in the power interval $(M^{\beta'},M^\theta]$, for fixed $\beta'>0$, by taking $b<\theta$. This step concerns actual orders, without any analytic estimate for large moduli.

## Sampling a single sparse sequence

Fix $\kappa>1$ with $\kappa\theta<\alpha$. Let $M_i=\lceil\exp(\kappa^i)\rceil$ and $Z_i=4M_i(\log M_i)^2$. In block $i$ impose for $Z_{i-1}<p\le Z_i$ the first principal digit requirement and the requirement of escaping each proper maximal tame subgroup containing $\mu_6$. Each latter condition is of the form (3) by cyclicity. For $p>Z_i$ impose the requirement of escaping each subgroup of order at most $M_i$. For this last step include one fixed nontorsion prime rotation $g_0$ of split prime norm $\ell_0$ in the sequence from the beginning. Only consider those subgroups containing its reduction. The primes in question divide the absolute norm of the nonzero product
$$
               \prod_{j=1}^{M_i}(\pi_0^j-\bar\pi_0^j),
$$
with $\pi_0$ a generator at $\ell_0$, since $p>Z_i$ and we start at large $i$. This integer norm has logarithm $O(M_i^2)$. There are at most $M_i$ subgroups of order at most $M_i$ in each cyclic group. Thus all conditions together are polynomially many in $M_i$.

Every condition in the block has a set of witness primes of reciprocal sum bounded below by a positive constant, all in
$$
                       [M_i^{c_1}, Z_i^\theta]
$$
for some fixed $c_1>0$, since $Z_{i-1}=M_i^{1/\kappa+o(1)}$. The witness primes for a condition at $p$ always avoid $p$. The total reciprocal sum of the candidate primes in this interval is bounded above by a constant. Sampling independently with probability proportional to the reciprocal, a sufficiently large constant times $\log M_i$ draws therefore suffice by the union bound. Equivalently choose the prime covering most remaining conditions at each step and use averaging. Include the resulting primes for all blocks, and add finitely many prime directions for the initial bounded set of study primes by lifting generators and factoring. The union has counting function $O_\alpha(\log(2x))$ since only blocks with $c_1\log M_i\le\log x$ contribute and their logarithms grow geometrically.

For $M_{i-1}<N\le M_i$, the primes used through block $i$ lie below $N^\alpha$ once $N$ is large. For every retained $p\le Z_i$ they generate the entire local group together with $\mu_6$, omitting the direction of norm $p$ itself. For $p>Z_i$ their joint residual order exceeds $M_i$. By the local image calculation of the small-factor comparison these conditions give (1). Additional directions remain in the second lattice. Enlarging the cutoff by a constant for small $N$ is legitimate by the same argument for a larger block. The operator bound follows directly from the scalar in $D_{\ell,N}$.

Consequently, for any fixed deletions, the physical vector $P$ has order in the quotient of the first lattice by (1) equal to $\prod_{p\notin S}p^{(e_p-t_p)_+}$ with the true two-type valuations. The distinguished vector is the same at every precision. A proof that a multiplier is necessary at some window after every finite deletion would yield the desired infinitude. The generation and operator estimates do not establish such a lower bound.
