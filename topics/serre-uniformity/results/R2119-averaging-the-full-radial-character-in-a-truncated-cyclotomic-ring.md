# Averaging the full radial character in a truncated cyclotomic ring

**Theorem (proved).** Let $\ell=2$ or $3$, $p$ a large prime, $\ell^a\Vert p-1$, $a\ge1$, $N=\ell^{a-1}$ and $R=k[t]/t^N$, $k=\overline{\mathbf F}_\ell$. Put $L_1=\log p$, $L_{i+1}=\log L_i$. Fix constants $C,M\ge1$. Take $d\asymp p$ prime to $\ell$, a primitive $d$th root $\zeta$ in $k$ and at most $Mp$ coordinates $e$, with angular and radial labels
$$
             z_e\in\mu_d(k),\qquad r_e\in\mathbf F_p^\times/\mu_\ell .
$$
Here $\mu_\ell$ in the second group is in $\mathbf F_p^\times$. Each individual angular or radial value occurs at most $M$ times. Use the diagonal matrices
$$
 T_{ee}=z_e,\qquad D_{ee}=\xi_0(r_e)(1+t)^{\lambda(r_e)},
$$
where $\xi_0$ is a generator of the prime-to-$\ell$ character group of $\mathbf F_p^\times$, and $\lambda$ is a surjective logarithm to $\mathbf Z/\ell^a$ before quotienting. The power in $R$ is well defined modulo $N$. Write $W_U=(z_e^u)_{u\in U,e}$ for $U\subset\mathbf Z/d$.

Choose $A$ sufficiently large in terms of $C,M$, let
$$
 \Delta=\lfloor N/(A L_2L_3)\rfloor,\qquad
 m=\ell^h\le N\ \text{maximal with}\ w=(1-1/\ell)hm\le\Delta .
$$
Group coordinates into clusters by $(\xi_0(r_e),\lambda(r_e)\bmod m)$. Their sizes are $\le L$ with $L=O_{A,M}(L_1 L_2 L_3)$: they are at most $MN/m$, and if $m<N$ use the inequality for the next power $\ell m$. Take $L\ge2$ an integer upper bound of that size. Assume the following.

* For a divisor $D'\mid d$, within each cluster each $T^{D'}$-eigenvalue has multiplicity at most $b$ for a fixed $b$, and $T$ has distinct entries within each such fibre.
* For **any** list of at most $C_b L\log(2L)$ integers $a_i$, at least $c d/L_2$ starts $u\bmod d$ satisfy
$$
            u+j+a_iD'\in U\qquad(0\le j<b,\ \text{all }i).
$$
Here $c>0$ is fixed and $C_b$ can be any sufficiently large constant depending on $b$.

Then for every split free submodule $B\subset R^E$ of rank $r\ge p\exp(-C L_2L_3)$,
$$
        \frac1{p-1}\sum_{s\bmod p-1}
            \operatorname{length}_R(W_U D^s B)
                        \gg_{C,M,b,c} \frac{rN}{L_2^3}.              \tag{1}
$$
No regularity or distribution assumption on $B$ is required. The result is useful even when a proportion $o(L_2^{-3})$ of radial exponents must be omitted, by charging $rN$ per such exponent.

## 1. Angular expansion on the clusters

For arbitrary subspaces $C_i\subset k^{E_i}$ of the clusters $E_i$, we prove
$$
        \dim W_U\left(\bigoplus_i C_i\right)
            \ge\beta\sum_i\dim C_i,\qquad
           \beta\gg_{M,b,c}1/(L_2\log^2(2L)).
                                                                    \tag{2}
$$
For each cluster form the upper envelope
$$
     f_i(\delta)=\max_{A_i\subset E_i}
           \{\dim(C_i\cap k^{A_i})-\delta |A_i|\}.
$$
Take a largest maximizing set $A_i(\delta)$, which exists by supermodularity of the intersection dimension. Its size is nonincreasing, agrees almost everywhere with $-f_i'$, and integrates from zero to one to $\dim C_i$. The subinterval below $1/(4L)$ contributes at most a quarter of this for each nonzero space. By dyadic subdivision there is a common $\delta\gg1/L$ with
$$
                  \delta\sum_i|A_i|\gg
                       \sum_i\dim C_i/\log(2L).
$$
For $C_A=C_i\cap k^A$, $A=A_i(\delta)$, projection to any $X\subset A$ has rank at least $\delta|X|$, by comparison with $A\setminus X$.

Write $Y_A=\sum_{0\le j<b} T^j C_A$. For any $Z\subset k^A$ the average rank of the ordinary dot product of $Z$ against $T^{aD'}Y_A$ for uniform $a\bmod d/D'$ is at least $\delta\dim Z/b$. Indeed minimize that average rank minus $\delta\dim Z/b$. The largest minimizing subspace is invariant under $T^{D'}$ by submodularity and translation, as in [the field sampling proof, §2](R2119-linear-rank-from-sampling-the-principal-series-exponent-on-two-angular-sets.md). On such a subspace the rank equals the rank against $Y_A$. To bound it, take the sum of the $b$ ranks against the individual shifts of $C_A$: it is at least the rank of pairing $C_A$ against $\sum_{j<b}T^j Z$. This latter space contains every active coordinate of $Z$ by the eigenspace decomposition and Vandermonde interpolation. Thus the sum of the ranks is at least $\delta\dim Z$. Taking the largest rank gives the bound $\delta\dim Z/b$ for the rank against $Y_A$; we use that bound throughout.

Take $k_1=\lceil 4b\log(2L)/\delta\rceil$ independent uniform shifts $a_iD'$. In each selected coordinate space the expected dimension of the annihilator after these shifts is at most $|A|(1-\delta/b)^{k_1}\le (2L)^{-3}$. Hence there is one common choice for which the clusters on which the shifts span **all** of $k^A$ account for at least half of the sum of the $|A|$, by weighting the failure probabilities by $|A|$. The sum of the shifted direct sums contains all these coordinates since the input is a direct sum across clusters.

Use the common starts in the hypothesis. On any $s_0$ coordinate axes their rows have rank at least $c s_0/(M L_2)$. Indeed at least $s_0/M$ distinct labels occur; for these columns of the full Fourier matrix, every additive translate of a row basis is a basis by diagonal scaling. Average its intersection with the start set. On the other hand the rank of the start rows on all the shifted inputs is at most $bk_1$ times the original rank on $U$. Combining with the dyadic estimate proves (2).

## 2. Separating radial values at bounded cost

For a submodule $K$ let $K_i\subset k^E$ be its leading coefficients at degree $i$ for vectors divisible by $t^i$, and write
$$
  L_j(K)=\operatorname{length}\operatorname{im}(K\to (R/t^j)^E)
                   =\sum_{i<j}\dim K_i
$$
for $0\le j\le N$, with zero for $j<0$. Suppose $DK=K$. The prime-to-$\ell$ values split exactly by spectral idempotents of $D^{\ell^a}$. In one such summand divide $D$ by its constant scalar. For a residue $s\bmod m$, use
$$
             \prod_{\substack{0\le v<m\\v\ne s}}
                         (X-(1+t)^v).
$$
At $X=(1+t)^\lambda$ with $\lambda\equiv s\bmod m$, the leading valuation is $w$, with constant nonzero leading coefficient on the class. Indeed the differences have valuations $\ell^{v_\ell(\lambda-v)}$ and summing these gives $(1-1/\ell)hm$. At every other residue the valuation is higher: the product with its own matching exponent omitted would have valuation $w$, while the factor replacing the one for $s$ has valuation at least $m$ in place of at most $m/\ell$. These comparisons can be made before truncation. For $m=1$ the empty product suffices.

It follows that $K_{i+w}$ contains the direct sum of the projections of $K_i$ onto all clusters whenever $i+w<N$. As $W_U$ has constant entries, (2) implies
$$
                    L_j(W_U K)\ge\beta L_{j-w}(K).                    \tag{3}
$$

## 3. Submodule minimization

Minimize
$$
    \mathcal H(K)=\operatorname{avg}_s
         \operatorname{length}(W_U D^s K)
                      -\tfrac12\beta\operatorname{length}(K)
$$
on all submodules of $R^E$. The values form a finite set and the function is submodular by the image and intersection inequalities for length. Its unique largest minimizer $K_0$ is $D$-invariant. Comparison to $K_0\cap t^j R^E$, also invariant, gives
$$
               L_j(W_U K_0)\le\tfrac12\beta L_j(K_0),
$$
since the image of the intersection is contained in the intersection of the image with $t^j$ times the target. Hence $L_{j-w}(K_0)\le L_j(K_0)/2$. If $w=0$ then $K_0=0$. Otherwise iteration from $N$ for $\lfloor N/(2w)\rfloor$ steps gives
$$
                 L_{\lfloor N/2\rfloor}(K_0)
                     \le 2^{-\lfloor N/(2w)\rfloor} Mp N=o(rN)
$$
by the choice of $A$. Since $B$ is split free, this bounds the length of $B\cap K_0$ by $r\lceil N/2\rceil+o(rN)$. In the case $w>0$ one has $N\to\infty$. Finally submodularity and minimality give $\mathcal H(B)\ge\mathcal H(B\cap K_0)$, while the latter is at least $-\beta\operatorname{length}(B\cap K_0)/2$. This proves (1).

## 4. Integral specialization

The ring used here is obtained from an unramified coefficient ring containing the prime-to-$\ell$ roots by adjoining $\zeta_{\ell^a}$ and reducing modulo $\zeta_\ell-1$, then extending residue scalars. Indeed $t=\zeta_{\ell^a}-1$ is a uniformizer and $\zeta_\ell-1$ has valuation $N$, at most the valuation of $\ell$. Auxiliary phases of order $\ell$ disappear, and a primitive character of $\mathbf F_p^\times$ retains precisely the displayed $D$ values. An integral pairing matrix of characteristic-zero rank $s$ has reduced image length at most $Ns$ by Smith form. If its lift requires a larger coefficient ring, the base change to the corresponding quotient is flat and multiplies lengths by the relative ramification index. Thus the same bound applies whenever the reduced matrix descends to $R$.
