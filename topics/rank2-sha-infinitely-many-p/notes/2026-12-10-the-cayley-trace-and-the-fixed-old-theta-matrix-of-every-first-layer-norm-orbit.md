# The Cayley trace and the fixed old theta matrix of every first-layer norm orbit

Use the original $C,B$ on $E_1$, the admitted inert prime $p$ and the unit-norm fiber convention of [the primitive-height calculation](2026-12-10-heights-of-the-primitive-torsion-values-of-the-original-theta-quotient.md). We work at one complex embedding. Rescale the lattice to $\Lambda=\mathcal O_K$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, with area $V=\sqrt3/2$ and $\operatorname{Im}\delta>0$. Put $d=90$, $[x,y]=(\bar xy-x\bar y)/\delta$, $n(x)=x\bar x$ and $e_q(t)=\exp(2\pi i t/q)$. Brackets, including their modular reductions, are in the integral basis $1,(-1+\delta)/2$. Subscripts in the exponential always denote the full stated modulus.

For $C$ take the holomorphic section with the complete old polynomial and both seven cutoffs as in the linked paper. Set $v=C|_{E_1[p]}$ and $w=\sum_{\epsilon\in\mu_{p+1}}R_\epsilon v$. We choose the inverse-action convention for the pullback so that $R_u W_s R_u^{-1}=W_{us}$ for the translations below. Inversion permutes the tame indices and changes the sign of the wild labeling if the opposite convention is used. For $c\in\mathbf F_p^\times$, let $w_c$ denote the value of $w$ at any $x/p$ of norm $n(x)=c\bmod p$; its norm is well defined. Its vanishing is precisely vanishing of the corresponding original primitive numerator. All such numerators vanish together by Galois descent.

There are fixed old constants $H_k$ for $k\in\Lambda/2d\Lambda$, independent of $p$. Put $\gamma_p(b)=\exp(-\pi n(b)/(2dVp^2))$. For each $\epsilon\in\mu_{p+1}\setminus\{1\}$ define its actual Cayley lift by
$$
       t_\epsilon=\frac{1+\epsilon}{\delta(1-\epsilon)}
                         \quad\bmod p^2.
$$
It lies in $\mathbf Z/p^2$, its reductions range once over $\mathbf F_p$, and $t_{\epsilon^{-1}}=-t_\epsilon$. The following formula is exact:
$$
\begin{split}
 \|w_c\|^2={}&
    \sum_{\substack{x\in\Lambda/p\Lambda\\n(x)=c}}\|C(x/p)\|^2\\
 &+\sum_{b\in\Lambda}H_{-p^{-1}b}\,\gamma_p(b)
       \sum_{\substack{\epsilon\ne1\\
           (1-\delta^2t_\epsilon^2)n(b)=4d^2c\bmod p}}
        e_{p^2}\left(-\frac{t_\epsilon n(b)}{2d}\right).
                                                               \tag{1}
\end{split}
$$
The old index uses $p^{-1}\bmod 2d$. The innermost sum has at most two terms; opposite nonzero Cayley reductions give conjugate phases. The first sum is strictly positive at every retained prime: by its original division divisor, the zeros of $C$ have order supported at $2,3,5,7$. The second line retains the full phase at modulus $p^2$. Its sign is not specified by positivity of the left hand side.

## The fixed complex matrix and the exact sampling formula

In the unitary constant-curvature frame put
$$
 (W_h f)(z)=e^{\pi i d[h,z]} f(z+h),\qquad
 (G_y f)(z)=e^{-\pi i d[y,z]} f(z+y).
$$
The first is parallel translation of sections for every $h\in\mathbf C$; the second acts on the same holomorphic line when $dy\in\Lambda$. On the finite grid write $W_s$ for $W_{s/p}$, with label $s\bmod p^2$. The transformation law $f(z+\ell)=e^{\pi i d[\ell,z]}f(z)$, the evenness of $d$ and $z\in p^{-1}\Lambda$ show $W_{s+p^2\ell}=W_s$ exactly. Thus pullback through a norm-one ratio $a/\bar a$ agreeing with $u\bmod p^2$ gives the exact covariance above: lift the path by the inverse denominator modulo $p^2$ and use preservation of parallel transport by the rigidified equal-degree isometry. The construction sends the fiber at $O$ by the identity.

With the continuous Hermitian product normalized by probability Haar measure, set
$$
                  H_k=\langle C,G_{k/d}C\rangle .
$$
The translations $G_{k/d}$ only depend on $k\bmod 2d$. Each $H_k$ is real: inversion fixes $C$ and interchanges $G_{k/d}$ with its adjoint. The $H_k/H_0$ are algebraic. Indeed the finite Heisenberg lifts with the indicated half phases are algebraic: a translation by $d$-torsion preserves $L$, and its lift of order dividing $2d$ differs from any algebraic finite-order lift by a $2d$-th root of unity. On the $d$-dimensional space of holomorphic sections this Heisenberg action is irreducible, as seen by diagonalizing one cyclic group and using its transverse group to permute the $d$ character lines. Average the standard Hermitian form in an algebraic basis over the finite group. Its values on algebraic sections are algebraic, and irreducibility makes the invariant $L^2$ form a positive scalar multiple. One may rescale the analytic representation of $C$ by the fixed period normalization; all ratios $H_k/H_0$ are unchanged.

For holomorphic $C,C'$ the parallel translation has the continuous matrix element
$$
        \langle C,W_h C'\rangle=
                 e^{-\pi d|h|^2/(2V)}\langle C,C'\rangle .         \tag{2}
$$
For clarity use the unitary covariant derivatives
$\nabla_x=\partial_x+\pi i d y/V$, $\nabla_y=\partial_y-\pi i d x/V$ in real coordinates $z=x+iy$. Set $D=\nabla_x+i\nabla_y$. Holomorphic sections satisfy $D C=D C'=0$ in this frame. One has $[D,D^*]=4\pi d/V$ and $W_{th}$ is generated by $(\bar h D-hD^*)/2$. Commuting $D$ past $W_{th}$ gives $D W_{th}C'=-(2\pi d/V)t h W_{th}C'$. When differentiating $\langle C,W_{th}C'\rangle$ the term containing $D^*$ on the second entry vanishes by integration by parts. The resulting scalar differential equation gives (2).

Let $a_s=\langle v,W_s v\rangle$ in the discrete probability inner product. Summing the Fourier series of $\langle C(z),W_{s/p} C(z)\rangle$ over the grid gives frequencies $p k$, $k\in\Lambda$. For the multiplier $M_m=e^{2\pi i[m,z]}$ use $M_{-pk}=W_{-pk/d}G_{pk/d}$, and $G$ commutes with all parallel translations. The Weyl product contributes $(-1)^{[k,s]}$. Hence (2) gives an absolutely convergent sum over $b=ds-p^2 k$. For each term we may choose $k\equiv-p^{-2}b\bmod 2d$, so that the representative $s=(b+p^2k)/d$ has even coordinates. Changing to this representative does not change the grid translation; the change in the Weyl sign is compensated by the lattice law for $G$. This gives the exact fixed-matrix formula
$$
           a_s=\sum_{b\equiv ds\bmod p^2}
                         H_{-p^{-1}b}\,\gamma_p(b).                \tag{3}
$$

## Cayley completion and each individual norm

If $1-u$ is invertible modulo $p$, $R_u$ as a fiber permutation fixes exactly the origin, there with scalar one. Thus $\operatorname{Tr}R_u=1$. Use
$W_s W_t=e_{p^2}(-d[s,t]/2)W_{s+t}$. Conjugating $R_u$ by $W_z$, $z=(1-u)^{-1}s$, yields
$$
 \operatorname{Tr}(W_{-s}R_u)
       =e_{p^2}(-d[z,uz]/2)
       =e_{p^2}\left(-\frac d2\,\frac{1+u}{\delta(1-u)}n(s)\right).
                                                                    \tag{4}
$$
The change from $s$ to $-s$ leaves its norm unchanged. Expand $R_u$ in the orthogonal basis $W_s$ of the complete matrix algebra, each of squared Hilbert–Schmidt norm $p^2$. Combining (3) and (4) computes $\langle v,R_u v\rangle$ as $p^{-2}\sum_b H_{-p^{-1}b}\gamma_p(b)e_{p^2}(-t_u n(b)/(2d))$.

For $u=g^j$, $g=(1+p\delta)/(1-p\delta)$, the actual action on the grid is diagonal multiplication by $e_p(2dj\,n(x))$ at $z=x/p$. Indeed the latter diagonal matrix conjugates $W_s$ to $W_{(1+2pj\delta)s}$ by the unitary transformation law; the scalar ambiguity is one at the origin. These Weyl operators span the full matrix algebra. For $\epsilon\ne1$ one has exactly
$$
 t_{\epsilon g^j}=t_\epsilon+
                   p j(\delta^2 t_\epsilon^2-1)\pmod {p^2}.
$$
Finally $\langle v,R_{g^j}w\rangle=(p+1)^{-1}\langle w,R_{g^j}w\rangle$, since $w/(p+1)$ is the orthogonal tame projection of $v$. Take its Fourier coefficient in $j$ with weight $e_p(-2djc)$. The norm-$c$ orbit has $p+1$ elements, all of equal norm in $w$. On multiplying by $p^2$ the diagonal term gives the first line of (1), and (4) on the other $p$ indices gives its second line. This proves the formula. For $c\ne0$ a contributing $b$ is a unit modulo $p$, and the quadratic equation in $t_\epsilon\bmod p$ has at most two roots.

## A stronger common projective height bound at the first layer

For completeness the shortest vectors in the same finite Heisenberg estimate sharpen the first-layer height of the linked source. For either of its fixed sections put
$$
 L_\epsilon=\{(x,y)\in\Lambda^2:y\equiv\epsilon x\bmod p^2\}
$$
and let $D_\epsilon$ be the length of a shortest nonzero vector, with a fixed Euclidean norm on $\mathbf C^2$. One has $D_\epsilon\ll p$ by the lattice volume $O(p^4)$. A complex independent vector has length $\gg p^2/D_\epsilon$, since the nonzero determinant with a shortest vector lies in $p^2\Lambda$. In a complex line the $\mathcal O_K$-lattice is a rank-one ideal; translates contain $O((1+R/D_\epsilon)^2)$ points in a ball of radius $R$. The orthogonal projection to the complementary complex line has separation $\gg p^2/D_\epsilon$ by the same determinant argument. Consequently for $R=p^{1+\delta}$ the number of lattice points is
$$
     \ll (1+R/D_\epsilon)^2(1+RD_\epsilon/p^2)^2 .
$$
Apply the short-label bound and the rank-one Weyl expansion (4) in the linked height source separately to each $\epsilon$. The tails have arbitrarily fast power decay. Taking square roots yields, for every $\eta>0$ by choosing $\delta$ sufficiently small,
$$
          |\langle v,R_\epsilon v\rangle|
                 \ll_\eta p^\eta(p^{-1}+D_\epsilon^{-1}).           \tag{5}
$$

Here the count of short Teichmüller rotations is smaller than the count of all norm-preserving congruences. Let $S(B)$ count the distinct rotations with $D_\epsilon\le B$, where $B$ is less than a sufficiently small constant times $p$. For a shortest label pair its norms are congruent modulo $p^2$ and differ by less than $p^2$, so they are equal as integers. Its coordinates are units at $p$. The fraction $y/x$ is a rational point of the norm-one torus reducing to $\epsilon\bmod p^2$. In lowest terms it is a unit times $a/\bar a$ for an Eisenstein integer $a$ with $|a|\ll B$, with coprime numerator and denominator ideals. This follows by splitting the prime ideals in the reduced fraction into conjugate pairs, using unique factorization. We may retain a fixed one of the six unit factors at the cost of a constant in the count. The crude bounds are $S(B)\ll\min(p,B^2)$.

There is also the bound
$$
            S(B)\ll p^{o(1)}\sqrt p\,\max(1,B^2/p).                \tag{6}
$$
Choose one orientation for each conjugate pair of split primes with norm $\ll B^2$. Retain numerators $a$ whose prime factors all have the chosen orientations. There is an orientation retaining at least $p^{-o(1)}S(B)$ of them: use independent fair choices, and the fact that a number of norm $O(p^2)$ has $o(\log p)$ distinct prime factors, uniformly. For any ordered pair retained, the product ratio remains in lowest terms and has numerator of size $O(B^2)$. A given reduced product ratio has at most $p^{o(1)}$ ordered decompositions, by the divisor bound in $\mathcal O_K$. Every product reduces to one of $p+1$ Teichmüller rotations. For one such rotation, two distinct reduced numerators $a,b$ of size at most $R$ with the same ratio modulo $p^2$ satisfy $a\bar b-\bar a b\in p^2\Lambda\setminus\{0\}$. Apart from the bounded unit ambiguity, distinct directions are therefore separated modulo $\pi$ by $\gg p^2/R^2$. There are $O(1+R^2/p^2)$ possibilities. Taking $R\ll B^2$ and counting all retained pairs proves (6).

For $B\le p^{1/4}$ the bound $S(B)/B\ll p^{1/4}$ is trivial. For $p^{1/4}<B\le\sqrt p$ use (6); for $\sqrt p<B\ll p$ use the smaller of $p/B$ and $p^{o(1)}B/\sqrt p$. Its maximum is $p^{1/4+o(1)}$. The remaining lengths $D_\epsilon\gg p$ contribute $O(1)$ to the sum of their reciprocals. Dyadic summation in (5) gives $\sum_\epsilon|\langle v,R_\epsilon v\rangle|\ll_\eta p^{1/4+\eta}$. Consequently the two genuine unnormalized tame sums satisfy a common squared-mean bound $O_\eta(p^{5/4+\eta})$ on the primitive grid. The same all-place projective pair, descent and Jensen argument as in the linked height source now give
$$
 h_{\rm abs}(F(\zeta_p-1))\le (5/8+\eta)\log p+O_\eta(1),\qquad
 \lambda_p\le(5/8+\eta)(p-1)
                                                                    \tag{7}
$$
for the degree inequality at sufficiently large $p$ with $F(\zeta_p-1)\ne0$. This improves the lower bound on the rank of the true first residual matrix in its anti-diagonal range by replacing $3/4$ with $5/8$.

Formula (1) tests the missing nonvanishing using the fixed old matrix, the positive marked diagonal and the genuine Cayley lifts. A positive uniform lower estimate for one of these orbit values, or another exclusion of exact cancellation at infinitely many primes, is still needed to apply (7) there without the first-layer condition.
