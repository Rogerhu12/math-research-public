# R3120 — Sharp linear height for the first anticyclotomic norm unit and quadratic height for its global Fermat quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-sharp-linear-height-for-the-first-anticyclotomic-norm-unit-and-quadratic-height-for-its-global-fermat-quotient.md)。以下保留全部证明正文。

# Sharp linear height for the first anticyclotomic norm unit and quadratic height for its global Fermat quotient

For the rank-two curve $A:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, keep the actual units $\epsilon_1,\epsilon_2,V_2=\epsilon_2^p/\epsilon_1$ and the global integer $W_2=(V_2-1)/p$ of [the anticyclotomic trace formula](../notes/2026-12-13-one-global-integer-in-the-pure-degree-p-anticyclotomic-layer-reads-the-original-katz-degree-at-the-marked-prime.md). Write $h$ for the absolute logarithmic Weil height. For every sufficiently large split prime on the strong old ray there are two-sided bounds
$$
               h(\epsilon_2)\asymp p,\qquad
                 h(V_2)\asymp p^2,\qquad h(W_2)\asymp p^2.              \tag{1}
$$
All constants depend only on the fixed complex curve and its fixed rational function $F_1$. In particular the growing height of this specific norm system persists after its exact global congruence $V_2\equiv1\bmod p$. The proof works on the set of genuine Galois conjugates, for which both division coordinates are primitive.

## A Fourier expansion valid at every division point

View $A(\mathbf C)=\mathbf C/\Lambda$ and let $g(Z)=\log|F_1(Z)|$ with probability Haar measure. It has finitely many logarithmic singularities at the fixed old $f$-division points ($f=90$). It has mean zero because $F_1(-Z)=F_1(Z)^{-1}$. Write $\Lambda^*$ for the real Fourier lattice with characters $e_\ell(Z)$. The distributional Laplacian of $g$ is a fixed linear combination of point masses. Hence $|\widehat g(\ell)|\ll|\ell|^{-2}$ for $\ell\ne0$. Some fixed $k\ne0$ has $\widehat g(k)\ne0$, since $F_1$ has a nontrivial divisor.

Convolve with a smooth radial probability kernel supported in radius $\rho=c/p^2$ with sufficiently small fixed $c>0$. Every point of $A[p^2]$ is at least $2\rho$ from the old poles and zeros, by their coprime denominators and the length of the shortest nonzero lattice vector. The harmonic mean-value identity therefore gives $g_\rho(Z)=g(Z)$ exactly at all these points. The smooth Fourier coefficients $a_\ell$ have zero constant and satisfy, for each fixed $N$,
$$
    |a_\ell|\ll_N |\ell|^{-2}(1+\rho|\ell|)^{-N},\qquad
                           a_k\longrightarrow\widehat g(k).
$$
All ensuing finite-orbit sums can thus be evaluated by absolutely convergent Fourier expansions.

Choose the generating points $T,Q$ of the two level-two lines. On $Z=uT+vQ$ the character $e_\ell$ is
$$
          \exp\big(2\pi i(A_\ell u+B_\ell v)/p^2\big).
$$
Here $(A_\ell,B_\ell)$ are the two dual coordinates modulo $p^2$. Requiring $A_\ell=A_{\ell'}\bmod p$ puts their difference in an index-$p$ ideal sublattice of the fixed CM Fourier lattice, of minimum length $\gg\sqrt p$ and fixed similarity shape. Indeed this condition is the annihilator of the order-$p$ connected line under the natural dual pairing. It is a CM submodule of index $p$; identifying the dual with a fixed fractional ideal, the quotient is by one of the two ideals above $p$, each principal. Both residues vanish precisely when $\ell\in p\Lambda^*$. At all sufficiently large $p$ both residues of the fixed nonzero $k$ are nonzero.

## The norm subgroup and the upper bound

The complex logarithms of the absolute values of all the actual conjugates of $\epsilon_2$ are the values
$$
  S(u,v)=\sum_{j\bmod p}\sum_{t\in\mu_{p-1}\bmod p^2}
        g([\gamma^j u]T+[t\gamma^j v]Q),\qquad \gamma=1+p,
$$
with $u,v$ independently uniform on $(\mathbf Z/p^2)^\times$. The CM division group is the full product and these are exactly the cosets of the norm subgroup $H$ of order $p(p-1)$, counted uniformly, as in [the norm-coherent construction](../notes/2026-12-13-one-norm-coherent-global-elliptic-unit-on-the-first-tame-and-anticyclotomic-tower-reads-the-full-original-katz-lambda.md). Let $B_\ell(u,v)$ denote the identical sum with $e_\ell$ in place of $g$, so $S=\sum a_\ell B_\ell$.

When both $A_\ell,B_\ell$ are units modulo $p$, summation over $j$ vanishes unless $A_\ell u+tB_\ell v=0\bmod p$. Exactly one $t$ satisfies this, and $|B_\ell(u,v)|=p$. If only one dual coordinate is a unit the whole sum is zero. The terms with $\ell\in p\Lambda^*$ have total absolute contribution $\ll\log p$, since $|B_\ell|\le p(p-1)$ and the smoothed sum of $|\ell|^{-2}$ there is $\ll p^{-2}\log p$.

For the unit-coordinate frequencies the sums $B_\ell$ are orthogonal across distinct classes of $A_\ell\bmod p$ on our probability space. In fact averaging a single exponential over the units modulo $p^2$ vanishes unless its index is divisible by $p$. All connected multipliers in $H$ are one modulo $p$. In each class $\mathcal A$, choose a shortest representative among all lattice points in the class. The absolute sum of the Fourier bounds in that class apart from the shortest representative is $\ll(\log p)/p$ uniformly. To see this, all other points have length $\gg\sqrt p$, by the separation just proved and minimality. The count in a disk of radius $R\ge c'\sqrt p$ is $O(1+R^2/p)$ by the fixed lattice shape. Summing dyadically up to the smoothing scale and using rapid decay beyond it proves the assertion. The sum over the $p$ classes of the squares of the shortest-representative contributions is $O(1)$ by convergence of $\sum_{\ell\ne0}|\ell|^{-4}$. The tails contribute $O((\log p)^2/p)$ to the sum of squares. Orthogonality across classes and the triangle inequality within each class now give $\|S\|_2\ll p$, hence $\mathbf E|S|\ll p$.

## A nonzero Fourier component on the primitive orbits

Pair $S$ with $B_k$ on the same unit-coordinate probability space. Invariance under $H$ gives
$$
 \frac{\mathbf E[S\overline{B_k}]}{|H|}
      =\sum_\ell a_\ell w_\ell,\qquad
  w_\ell=\sum_{(s,t')\in H}
       r(A_\ell-sA_k)\,r(B_\ell-t'B_k),
$$
where $r(d)$ is the average of $\exp(2\pi i d u/p^2)$ over $u$ prime to $p$. Its values are $1$ if $p^2\mid d$, $-1/(p-1)$ if $p\mid d$ but $p^2\nmid d$, and zero otherwise. Thus $w_\ell=0$ unless $A_\ell=A_k\bmod p$ and $B_\ell$ is a unit. When these conditions hold, the reduction of the opposite tame factor is uniquely determined. In the sum over $j$ there is exactly one index for which the connected Ramanujan factor is one, and likewise exactly one for the opposite factor. If the indices agree their product sum is $p/(p-1)$; if they differ it is $-p/(p-1)^2$. In particular $w_k=p/(p-1)$ and the weights are uniformly bounded. For large $p$ the shortest representative in this connected class is $k$. The preceding Fourier tail estimate gives
$$
       |H|^{-1}\mathbf E[S\overline{B_k}]
                  =\frac{p}{p-1}a_k+O((\log p)/p).
$$
The right side stays bounded away from zero. Since $|B_k|=p$ throughout the primitive set, this yields $\mathbf E|S|\gg p$.

The global number $\epsilon_2$ is a unit. Its mean complex log modulus is zero, and conjugate complex embeddings of $K$ give identical absolute-value distributions. Hence $h(\epsilon_2)=\mathbf E|S|/2$. At level one the norm over all nonzero opposite points gives
$$
              \epsilon_1=F_1(\bar\pi T_1)/F_1(T_1)
$$
by the old distribution relation and $t(\bar\pi)=1$. The values of a fixed rational function at torsion points away from its poles have uniformly bounded absolute height, by the elliptic height comparison and the vanishing of canonical height on torsion. Thus $h(\epsilon_1)=O(1)$. The height inequalities for multiplication and division give $h(V_2)=p h(\epsilon_2)+O(1)$; translation by one and division by $p$ change this height by $O(\log p)$. This proves (1). These bounds do not supply an upper bound of two on the marked local Katz degree for infinitely many $p$.
