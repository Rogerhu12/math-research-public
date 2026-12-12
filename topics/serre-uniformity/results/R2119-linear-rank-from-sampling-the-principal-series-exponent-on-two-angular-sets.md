# Linear rank from sampling the principal series exponent on two angular sets

**Theorem (proved).** Let $p\equiv2\bmod3$, $N=p+1$, $T=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$, and work in $\overline{\mathbf F}_3$. Let $\xi$ be a primitive character of $\mathbf F_p^\times$, $\kappa$ a character of $T$ of order $d$ prime to three, $g=N/d$. For a projectivity $h$ set
$$
               r_h(x)=\frac{\mathrm{Nm}(hx)}{\det(h)\mathrm{Nm}(x)}
                           \in\mathbf F_p^\times,\qquad x\in T .
$$
Choose at most $M$ projectivities outside the normalizer of the multiplication torus. Require one of them, $h_0$, to belong to a different torus double coset from all the others. Use arbitrary edge weights $w_h(x)$ independent of the indices, nonzero on $h_0$. Consider
$$
        F_s(a,b)=\sum_{h,x}w_h(x)\,\xi(r_h(x))^s
                            \kappa(x)^a\kappa(hx)^{-b}.                \tag{1}
$$
Put $l=2M$, let $D$ be a fixed divisor of $d$ bounded in terms of $M$, and suppose $d/D$ is sufficiently large in terms of $M$. Let $U,V\subset\mathbf Z/d$ contain respectively all
$$
           a+jD,\quad b+jD,\qquad a\in A,\ b\in B,\quad 0\le j<l ,
$$
where $A,B$ are nonempty, each in one residue class modulo $D$. Put $\rho=|A|/d$, $\sigma=|B|/d$. Then there are lists $I,J$ in $\mathbf Z/(p-1)$ of lengths
$$
                       k_1=\lceil C_M g/\rho\rceil,\qquad
                       k_2=\lceil C_M g/\sigma\rceil
$$
such that the matrix
$$
          \big(F_{i+j}(u,v)\big)_{(i,u)\in I\times U,\ (j,v)\in J\times V}
$$
has rank $\gg_M p$. One may require every $i+j$ to avoid any prescribed set of density $\le1/(4k_1k_2)$ in $\mathbf Z/(p-1)$. No information on individual character sums is needed.

## 1. The middle matrix

Write $\lambda=\xi(r_h(x))$. Each fixed $\lambda$ occurs on at most $l$ edges: a nonconstant ratio of binary quadratics takes any given value on at most two projective points. Constancy would mean that $h$ preserves the unordered pair of geometric zeros of the norm, hence normalizes the torus.

For each $\lambda$ group its edges on the left by $z=\kappa(x)^D$ and on the right by $z'=\kappa(hx)^D$. Choose the common residues $a_0,b_0$ of $A,B$ modulo $D$. Form a block matrix $C$ with left nodes $(\lambda,z)$ and right nodes $(\lambda,z')$. Give each edge coefficient $w_h(x)\kappa(x)^{a_0}\kappa(hx)^{-b_0}$, adding repeated entries within each block. This is the middle matrix in the factorization of the sampled matrix on the indicated progressions: the two evaluation factors have entries
$$
             \lambda^i z^{(u-a_0)/D},\qquad
             \lambda^j (z')^{-(v-b_0)/D}.
$$

All but $O_M(gD)$ edges of $h_0$ are alone at their left node. Indeed a competing input has the form $sx$ with $s\in\ker\kappa^D$ of size $gD$. Equality $r_{h_0}(x)=r_h(sx)$ costs at most two directions unless identical. In the latter case $h s h_0^{-1}$ is a norm similitude with multiplier its determinant, by cancellation of the common norm denominator. Such a transformation is a multiplication: a conjugate multiplication has multiplier **minus** its determinant. Thus $h$ has the same double coset, and if $h=h_0$ the non-normalization forces $s=1$ projectively. Indeed two distinct nonsplit tori intersect trivially in projective multiplications, since any nonscalar multiplication generates its quadratic algebra. This proves the isolation. As $gD/N=D/d$ is small and each block has at most $l$ edges, $\operatorname{rank}C\ge N/(2l)$ for large enough $d/D$. Both node sets have size $\le MN$.

## 2. Sampling on one side

Let $W$ denote the left angular evaluation matrix for the progressions alone and $R$ the diagonal matrix of the node labels $\lambda$. For a subspace $K$ of the node column space define
$$
              f(K)=\frac1{p-1}\sum_i\dim(WR^i K),\qquad
                     \gamma=\frac{\rho}{l M g}.
$$
We claim $f(K)\ge\gamma\dim K$ for every $K$. Each image dimension is submodular on subspaces, because the image of the intersection lies in the intersection of the images. Thus the minimizers of $f(K)-\gamma\dim K$ are closed under sums and intersections. The largest minimizer is $R$-invariant by cyclic translation of the average. It suffices to verify the claim on invariant subspaces, since the zero space has value zero.

For such a subspace write $K=\bigoplus_\lambda K_\lambda$. Let $Z$ denote the diagonal of the $z$ labels. On each $\lambda$ block these labels are distinct and the size is at most $l$. By interpolation $\sum_{j=0}^{l-1} Z^j K$ contains all the coordinate axes active in $K$. At least $\dim K/(M gD)$ distinct $z$ labels occur, as each $z$ comes from $gD$ inputs on each graph. Restrict to angular rows indexed by the starts $A$. On any set of $s$ distinct labels these rows have rank at least
$$
                             |A|s/(d/D).
$$
Indeed the full cyclic Fourier matrix of size $d/D$ on these columns has rank $s$. Every additive translate of a basis of $s$ row indices is again a basis, by column scaling. Average the intersection of these translates with the start indices $(A-a_0)/D$. The bound follows, in particular without a full-minor assumption. But the rank of the start rows on $\sum_j Z^jK$ is at most $l\dim(WK)$, by the progression hypothesis. This gives $\dim(WK)\ge\gamma\dim K$ and proves the claim.

Choose $k_1$ independent uniform radial indices $i$. The kernel remaining after each new row block has expected dimension conditionally at most $1-\gamma$ times its previous dimension. Thus after sampling its expected dimension is at most $MN\exp(-k_1\gamma)$. The right side has the same estimate with $\sigma$ by using the inverse angular labels; the bound on multiplicity there follows since each $h$ is bijective.

## 3. Recombination

Take $C_M$ large enough that the expected sum of the two kernel dimensions is below $N/(16l)$. With probability at least $3/4$ their sum is below $N/(4l)$ by Markov. For independent left and right lists the probability of any forbidden sum is at most $1/4$ by the union bound. There is a choice satisfying both requirements. Multiplication of the middle matrix by the two evaluation factors (the second transposed) loses at most the sum of the two kernel dimensions in rank. Restricting to the progressions has therefore already given rank $\ge N/(4l)$. This proves the theorem.
