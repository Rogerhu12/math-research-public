# A strict saving below one quarter for trilinear forms on the actual ideal table

Use the notation and hypotheses of [the angular rank theorem](R2119-angular-rank-and-six-independent-products-for-every-selected-triple-of-ideal-rows.md). Write the generator in the reduced basis of the corresponding ideal as
$$
    \alpha_{ib}=\xi_i x_{ib}+\eta_i y_{ib},\qquad
    v_{ib}=(x_{ib},y_{ib}),\qquad a_i=\mathbf Z\xi_i+\mathbf Z\eta_i .
$$
Select $m$ rows as there, with $m$ arbitrarily large but fixed in the limit in $D$. Discard small row norms and small column norms before selection, so
$$
 Na_i=D^{1/2+o(1)},\qquad Nb=D^{\beta+o(1)},\qquad
                      \gcd(Na_i,Nb)=D^{o(1)}
$$
on the chosen rectangles. This is allowed by the ideal divisor bound, choosing the cutoff losses tending to zero sufficiently slowly, and by §2 there.

**Theorem (proved).** For every triple of selected rows $i,j,k$ there are three linearly independent integral trilinear forms $F$ in the three coordinate pairs with
$$
       \|F\|_\infty\le D^{23/100+o(1)},\qquad
                 F((-\eta_l,\xi_l)_{l=i,j,k})=0.                    \tag{1}
$$
On every dense subset of the common columns at least one of these three has nonzero evaluation somewhere. For each column a common integer $n_b\mid Nb$ with $n_b=D^{\beta+o(1)}$ divides the values of **all** these forms on that column.

Suppose additionally that $|x_{ib}|,|y_{ib}|\le D^{A+o(1)}$ and that the $2m$-row integer matrix of the coordinates factors modulo $P=D^{\theta+o(1)}$ in fixed dimension $s$, with $\gcd(P,Nb)=1$. If
$$
                  \theta>A+\frac{23/100-\beta}{3},                 \tag{2}
$$
then the joint rational rank of the evaluated forms is $O_{s,\theta,A,\beta}(1+m^2)$ for all sufficiently large $D$ depending on $m$. The same upper bound applies if one takes **all** the forms satisfying (1) with a uniform size bound. In particular for the common-value table with $\beta=1/4$, $A=3/8$, the right side of (2) is $221/600$.

## 1. Three short forms

Fix the triple. The vanishing in (1) is a homomorphism from $\mathbf Z^8$ to the product ideal $J=a_i a_j a_k$. It is surjective because its eight coefficients generate that product additively. In an integral basis of $J$ this is a two-row integer matrix $T$. Its kernel lattice has rank six and covolume $\sqrt{\det(TT^t)}$. Indeed, lift a basis of the codomain and append it to a lattice basis of the kernel to get a unimodular basis. The orthogonal projections of the two lifts to the row plane have area $1/\sqrt{\det(TT^t)}$, giving the formula.

Each basis vector of each $a_l$ has absolute value at most $D^{1/2+o(1)}$. The shortest length is at least $Na_l$ by minimality and the equality of the minima of inverse classes. The reduced basis angle is bounded away from zero and $\pi$, and the ideal area is $Na_l\sqrt D/2$. Consequently the eight products have absolute value at most $D^{3/2+o(1)}$. Every two-row minor of $T$ is a signed area of two such products divided by $NJ\sqrt D/2=D^{2+o(1)}$, thus is $O(D^{1+o(1)})$. By Cauchy–Binet the covolume is at most $D^{1+o(1)}$.

Let $\lambda_1,\ldots,\lambda_6$ be the successive Euclidean minima. By the extra basis condition in the angular rank theorem, $\lambda_1>D^{1/25}$, since the same signed coordinate permutation on each pair preserves integral coefficient size. Minkowski's second theorem gives
$$
              D^{2/25}\lambda_3^4\le\prod_{l=1}^6\lambda_l
                           \ll D^{1+o(1)} .
$$
This proves (1). On any dense subset the tensor evaluation has rank at least six by the angular rank theorem, so its kernel in the eight-dimensional coefficient space has dimension at most two. It cannot contain all three independent forms.

## 2. The column divisor

Modulo the column ideal $b$ one has
$$
   \xi_l v_{lb}\equiv y_{lb}(-\eta_l,\xi_l),\qquad
   \eta_l v_{lb}\equiv -x_{lb}(-\eta_l,\xi_l).
$$
Thus $J F(v_{ib},v_{jb},v_{kb})\subset b$ by (1). All values lie in the ideal $b'=b/\gcd(b,\prod_{l=1}^m a_l)$, where the ideal gcd takes minimum exponents. This divisor of a primitive ideal is primitive and has norm $D^{\beta+o(1)}$. For a primitive quadratic ideal $b'$ one has $b'\cap\mathbf Z=Nb'\mathbf Z$: at a split prime only one side occurs, at a ramified prime the exponent is at most one, and inert primes do not occur. This proves the claim with $n_b=Nb'$.

## 3. A rank ceiling at the enhanced modulus

Lift the factorization modulo $P$ to integer matrices, writing each column of the coordinate matrix as $Lz_b+P e_b$ with $L$ of size $2m$ by $s$. Expand the trilinear evaluations by total degree in $e_b$. The terms of degrees zero, one and two together form a matrix of rational rank at most
$$
                 J_m=\sum_{j=0}^2\binom{2m+j-1}j
                                   \binom{s+2-j}{3-j}.
$$
Indeed their column dependence is through these monomials in $e_b,z_b$. The remaining entries are divisible by $P^3$. If the full rational rank is $R>J_m$, take a nonzero $R$-square determinant. Expanding in columns shows it is divisible by $P^{3(R-J_m)}$. It is also divisible by the product of the $R$ corresponding $n_b$, coprime to $P$. Comparing with the entry bound gives
$$
              3\theta(R-J_m)+\beta R
                   \le (3A+23/100)R+o(1).
$$
Here one may restrict first to linearly independent coefficient forms, so $R\le8\binom m3$ is bounded in the inner limit. This proves the stated rank bound by (2).

For the [common-value table, §1](R2119-three-eighths-for-every-enhanced-product-by-excluding-the-entire-common-ideal-fibre.md) the size bound is $A=1/4+\beta/2$ when $NI_x\le D^{1+o(1)}$. The residue factorization there, after keeping a single root on a dense graph, has $s=2$ by expressing the column residue in an integral basis and applying the linear row maps, since $a_i$ is prime to $P$. The primitive columns are also prime to the inert factors of $P$. The present theorem forces a large number of relations across triples if (2) holds. The individual rank-six estimates alone do not contradict that joint rank bound.
