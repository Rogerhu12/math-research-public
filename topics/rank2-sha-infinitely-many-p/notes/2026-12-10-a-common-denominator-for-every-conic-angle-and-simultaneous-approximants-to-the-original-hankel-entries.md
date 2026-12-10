# A common denominator for every conic angle and simultaneous approximants to the original Hankel entries

Let $K=\mathbf Q(\sqrt{-3})$ and $N=\prod_{p\in P}p^{h_p}>1$ have only sufficiently large good inert study primes. Use the actual primitive norm-$N^2$ quaternion shell $\mathcal V_N$, modulo its twelve integral left units, as in [the simultaneous conic formula](2026-12-10-simultaneous-local-tangents-of-one-global-marked-conic-point-and-the-split-place-height-bound.md). Set $X=N^2$, $P_b=\prod_{\ell\mid b}(1+1/\ell)$ for positive integers $b$. For the original representative $Q=Q(\alpha,\beta)$ put
$$
 z_Q=\frac{\alpha\beta}{\bar\alpha\bar\beta}.
$$
Both coordinates are units at every $p\mid N$, and the quotient is unchanged on the twelve left lifts. The following statements concern the original integral shell with no rotations of individual representatives.

## The least common denominator on the whole shell

Let $D_N$ be the smallest positive rational integer with $D_Nz_Q\in\mathcal O_K$ for all $Q\in\mathcal V_N$. The same integer clears all the inverses, by conjugation. Its entire finite support satisfies
$$
 \log D_N\ll X P_N
       \sqrt{\frac{\log\log(10X)}{\log(2X)}} .                       \tag{1}
$$
This estimate concerns the maximum of each split-prime exponent over all representatives, summed with its logarithmic weight. It requires no cancellation of the theta weights. In particular it applies simultaneously to all the marked tensors on this shell.

Indeed a rational prime with a single place in $K$ has valuation zero on $z_Q$. For a split $\ell$ write $A=\mathrm N\alpha$, $B=\mathrm N\beta$. They are positive, $A+B=X$, and $\ell\nmid X$ since $N$ is supported on inert primes. Thus $\ell$ divides at most one of $A,B$ and the absolute value of the valuation at either prime above $\ell$ is at most $\lfloor\log X/\log\ell\rfloor$. Powers beyond the first in the sum for $\log D_N$ therefore cost $O(\sqrt X\log(2X))$ by the elementary prime-power bound. First powers with $\ell\le X/Z$ cost $O(X/Z)$ by Chebyshev. Take $Z=\sqrt{\log(2X)}$, increasing an absolute constant for small $X$.

A remaining prime occurs only if $A=a\ell$ or $B=a\ell$ with $1\le a\le Z$. The integer $a$ is itself an Eisenstein norm: dividing the represented integer by a split prime leaves all inert prime exponents even and the Eisenstein ring has class number one. Moreover $X-a\ell$ is a positive norm. We bound the count of all primes $\ell\le X/a$ subject to this last condition by
$$
                  \ll \frac{X P_aP_N}{a(\log(2X))^{3/2}}.           \tag{2}
$$
Here is a uniform upper sieve proof. Put $U=X/a$ and sieve the integers $l\le U$. At each small prime $q$ suppress $q\mid l$, and at inert $q\nmid 6aN$ also suppress $q\Vert X-al$. At the latter primes the two excluded sets are disjoint modulo $q^2$ and their total density is $2/q-1/q^2$. At every other prime the density is $1/q$. Denote these densities by $g(q)$. At a squarefree $d$ the count in the simultaneously excluded sets is $U\prod_{q\mid d}g(q)+O(2^{\omega(d)}d)$ by the Chinese remainder theorem, using at most $2q$ congruence classes modulo $q^2$ at each prime. The product bound defining the upper sieve dimension $3/2$ holds uniformly in $a,N$, since suppressing the second exclusion only decreases $g$. This follows from Mertens' product for the two prime classes modulo three for the maximal densities. The upper-bound sieve at level $U^{1/6}$ with sieving limit $U^{1/30}$ consequently gives $O(U\prod_{q<U^{1/30}}(1-g(q)))$ and an error $O_\epsilon(U^{(2+\epsilon)/6})$. The remainder bound follows even with a fixed divisor-function power on the sieve errors. The same product condition holds with the integer upper dimension $2$. Thus one can use the upper sieve with $F_2(5)$ and its actual local product, retaining the exponent $3/2$ there. The remainder in that version has weight $4^{\omega(d)}$, which the stated estimate absorbs. [Franze–Kao, §4, equation (19), citing Diamond–Halberstam, Theorem 9.1](https://arxiv.org/pdf/1812.11280). The primes below the sieving limit cost another $O(U^{1/30})$. One can use the upper fundamental sieve theorem of [Diamond and Halberstam, Theorem 9.1](https://doi.org/10.1017/CBO9780511542909).
 
The maximal-density product is $O((\log U)^{-3/2})$. For every exceptional inert $q\mid aN$ its correction factor is $(1-1/q)^{-1}$, bounded in the whole product by $O(P_aP_N)$ using the convergent product of $(1-1/q^2)^{-1}$. The old primes cost a fixed constant. Since $\log U\asymp\log(2X)$, this proves (2). Independently the norm restriction on the cofactor gives
$$
            \sum_{\substack{a\le Z\\a\ \mathrm{a\ norm}}}
                        \frac{P_a}{a}\ll\sqrt{\log(2Z)} .
$$
In the Euler upper product a split prime contributes $1+1/q+O(q^{-2})$, an inert prime contributes $1+O(q^{-2})$ because only even exponents occur, and three contributes a bounded factor. Multiplying (2) by $\log X$ and summing over these cofactors proves (1), including all the earlier small-prime and higher-power costs.

## A simultaneous angular quotient with the physical reference

Use $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$, in their original degree-ninety line with the high ternary and quinary labels. For $A,B\in\{C,V\}$ write
$$
  w_{A,B}(s)=\operatorname{ev}\rho(s^{-1})(A\otimes B),\qquad
  S_N^{A,B}(k)=\sum_{Q\in\mathcal V_N}w_{A,B}(Q/N)z_Q^k
       \quad(k\in\mathbf Z).
$$
Here $\rho$ is the signed level-$180$ action, $\operatorname{ev}$ evaluates at the two origins, and $Q/N$ is reduced using the old inverse of $N$. All weights belong to a fixed finite alphabet. The two sections are defined over $\mathbf Q$, and the correspondences giving these values are defined over $K$. Coefficient conjugation sends $Q$ to $\bar Q$ and $z_Q$ to $z_{\bar Q}$. This also follows directly by conjugating the period lifts and their rigidifying multipliers in the graph formula, with the real index normalization unchanged. Consequently the complete sums are rational. All assertions below would equally hold over the common fixed coefficient field without this descent.

Fix $n>0$ with $p+1\mid n$ for each $p\in P$. With $v_p(p)=1$ put
$$
       d_p=h_p+1+v_p(n)
                      -\sum_{\substack{q\mid N\\q\ne p}}v_p(q+1).
$$
If all $d_p>0$, the denominator in the following expression is nonzero and the same algebraic ratio at every one of the indicated places satisfies
$$
 \frac{ S_N^{C,V}(-n/2)}{ S_N^{V,V}(-n/2)}
       \equiv \frac{h_n(C)}{h_n(V)}\pmod {p^{d_p}}
                            \qquad(p\in P).                          \tag{3}
$$
The quantities $h_n$ are the actual Hermite derivatives in the marked coefficient-one scalar-five chart. The nonvanishing reference and exact native evaluation are those of [the integral Hankel numerator ideal, native inert interpolation](2026-12-10-the-integer-numerator-ideal-of-the-original-hankel-minors-at-all-primes-and-both-native-reductions.md). The minus sign and the factor $1/2$ in (3) refer to the slope and pullback conventions specified below. They keep the target in the first factor, the same physical reference in both rows, and the positive input weight $n$. The constraint on $n$ makes it even.

To prove the congruence, fix $p\mid N$, let $h=h_p$, and fix the right primitive factor $M$ of norm $p^{2h}$. Every $Q$ above it has the same right-kernel slope $\theta=-\beta/\bar\alpha\bmod p^{2h}$, so $z_Q\equiv\theta/\bar\theta\bmod p^{2h}$. On taking the power $k=-n/2$ the precision is $2h+v_p(n)$. The sum of the remaining old weights over the left choices is exactly
$$
                   e_p\,w_{A,B}(M/p^h),\qquad
                   e_p=\prod_{q\mid N,\,q\ne p}(-q)^{h_q}(1+1/q).
$$
For completeness the primitive radius-two spherical sum at $q$ acts on the **whole evaluation functional** as $-(q+1)$ by the complete norm-minus-one graph and the angular orthogonality of its principal lifts. This includes the evaluation after any old intertwiner, for any tensor. Equivalently on the full finite-level vertex function the single-step Brandt operator is zero: the sphere polynomial $A_q^*A_q-(q+1)$ on even vertices and the radius-two identity give zero squared norm for $A_qw_{A,B}$. The subsequent even spheres multiply this eigenvalue by $-q$ at each step. The right-factor uniqueness, coprime multiplicities and the twelve-unit quotient are exactly the ones in the simultaneous conic formula. [Full evaluation identity (1)](2026-12-10-the-exact-cm-space-of-the-centered-first-moments-and-their-one-hundred-eight-old-coordinates.md)

Set $g=(1+p\delta)/(1-p\delta)$ with $\delta^2=-3$. The slopes are $\theta=\theta_0\epsilon g^j\bmod p^{2h}$ for fixed Teichmüller $\theta_0$ of norm $-1$, $\epsilon\in\mu_{p+1}$, and $j\bmod p^{2h-1}$. The common factor $(\theta_0/\bar\theta_0)^k$ is a unit, $\epsilon^{2k}=1$, and the principal factor is $g^{-nj}$. The sign of the graph is $(-1)^h$ relative to the signed old action. Thus, with $\tau$ the group variable and the rows $b_h$ of [the all-depth graph, (1)–(5)](2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md),
$$
 S_N^{A,B}(k)\equiv (-1)^h(\theta_0/\bar\theta_0)^k e_p\,
                           b_h^{A,B}(g^{-n})\pmod {p^{2h+v_p(n)}}.  \tag{4}
$$
Choose polynomial representatives in the group ring. Changing a representative by $\tau^{p^{2h-1}}-1$ changes its evaluation by a multiple of $p^{2h+v_p(n)}$.

The coefficient of a tame eigenspace of character $\gamma$ of $C$ relative to $V$ is $F_{C/V}(\gamma-1)$ in the common integral angular coordinate. The denominator is a unit there: relative to the cyclic unit frame it has a unit power series because $V(0)=1$. This argument applies also to the trivial eigenspace and both rows vanish on the missing eigenspaces. The inverse characters in the bilinear pairing therefore give $b_h^{C,V}(\tau)=F_{C/V}(\tau^{-1}-1)b_h^{V,V}(\tau)$. The latter reference row has the factorization $P_h a_h$ with $P_h=\prod_{i=1}^{h-1}\Phi_{p^{2i}}(\tau)$ and $a_h(1)=p+1$ in the constant-term normalization (equivalently modulo the signed annihilator). Indeed the mass of the full reference pairing is $p^{h-1}(p+1)V(0)^2$. At $\tau=g^{-n}$ each factor of $P_h$ has valuation one while $a_h$ evaluates to a unit. The interpolated value of the ratio is exactly $F_{C/V}(g^n-1)=h_n(C)/h_n(V)$ on this progression. Applying (4) to the two rows, the common leading denominator has valuation $v_p(e_p)+h-1<2h+v_p(n)$. Division gives (3).

## Common scales for a matrix window

A fixed integer $d_0$ clears the old alphabet, independently of $k,N$. All archimedean embeddings give $|S_N^{A,B}(k)|\ll|\mathcal V_N|$ since $|z_Q|=1$. Thus $d_0D_N^{|k|}S_N^{A,B}(k)$ is an algebraic integer, and the projective height of the physical quotient in (3) is at most
$$
           \frac n2\log D_N+\log|\mathcal V_N|+O_{C,V}(1).
$$
This uses the same denominator for both coordinates, including every split place.

For a stride $L$ divisible by $90$ and all $p+1$ in $P$, take $s_{ij}=x_i+y_j>0$ from the true Hankel window and $n_{ij}=Ls_{ij}$. Approximation of the entries $h_{n_{ij}}(C)/(s_{ij}^2h_{n_{ij}}(V))$ by (3) divided by $s_{ij}^2$ retains $d_p(n_{ij})-2v_p(s_{ij})$ digits. Each of the two undivided power-sum matrices has a genuinely common row and column scaling. Its $m$-row determinant has denominator dividing
$$
        d_0^mD_N^{(L/2)(\sum_i x_i+\sum_j y_j)} .                    \tag{5}
$$
For the physical entrywise quotient one must keep the integers $d_0D_N^{n_{ij}/2}S_N^{V,V}(-n_{ij}/2)$ as additional possible divisors, and retain the explicit $s_{ij}^2$. Formula (5) alone gives no denominator bound of that shape for the quotient determinant. The normalized sphere precision increases with the exponents $h_p$, while (1) also grows with $N$. These facts leave open the averaged quadratic capacity estimate for the original numerator ideal and the infinitude of study primes with finite usual primary group.