# A positive Gram integer of quadratic logarithmic height for the five original rows

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

On $E:y^2=x^3+17$ let $g$ be the [original rational meromorphic source](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md), $w$ its Abel parameter, $D_E=d/dw$, and $b_k=[w^{6k}]g(w)$. Write $A$ for the number of distinct simple poles of $g$. For $m\ge1$ put $r=5m$ and $L=10Am+1$. Take the following $L$ by $r$ rational matrix:
$$
 H_{n,(q,j)}=(6(n+j))_{\underline q}\ b_{n+j},\qquad
 1\le n\le L,\quad 0\le q\le4,\quad 0\le j<m .
$$
Here $(v)_{\underline q}=v(v-1)\cdots(v-q+1)$. These are the [five original Hankel row types](2026-12-05-a-linear-column-window-for-the-five-original-hankel-rows.md), transposed. Starting at $n=1$ permits absolute convergence on every spectral index used below.

There are common, entrywise integral row and column scalings giving an integer matrix $M$ for which
$$
 0<G_m:=\det(M^{\mathsf T}M)\le\exp(Cm^2).
$$
The constant depends only on the fixed source and the construction below. This is one positive integer for every $m$. The bound holds without choosing a different normalization for different maximal minors. It also provides many global integer vectors with **all** their $L$ coordinates of size at most $\exp(O(m))$.

## Rank and the size of every unscaled minor

The proof of full rank in the linked five-row note also gives full rank for this window. Indeed, for a column relation use its function $\sum_{q,j}c_{q,j}W^{6(m-1-j)+q}D_E^qg(P)$ on $E\times\mathbf P^1$ and subtract its Taylor truncation on the Abel trajectory through exponent $6(m-1)$. The resulting section is nonzero by its top pole order at an original pole. Its bidegree is bounded by $(5A,6m-2)$. The contact bound $A'+B'+2A'B'$ of that note is at most $6(10A+1)m-15A-2$. The first $L$ vanished entries beginning at $n=1$ would give contact at least $6(m+L)$, a contradiction. In particular $L\ge r$.

In the fixed complex embedding the actual simple-pole expansion, or the [critical Hecke value expansion](2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md) with its fixed frame adjustment, has the form
$$
 b_k=c\,\gamma^k\sum_{\mathfrak a}u_{\mathfrak a}x_{\mathfrak a}^{\,k},\qquad k\ge1 .
$$
Here $\mathfrak a$ runs over ideals prime to the fixed conductor of the Eisenstein field, $x_{\mathfrak a}=\psi(\mathfrak a)^{-6}$, $|x_{\mathfrak a}|=(N\mathfrak a)^{-3}$, and $\sum_{\mathfrak a}|u_{\mathfrak a}x_{\mathfrak a}|<\infty$. This uses the positive curve itself; the scalar and complex period $\gamma$ are fixed. The number of ideals up to norm $X$ is $O(X)$ by counting Eisenstein lattice points. Thus in order of decreasing modulus the nodes are bounded by $Ci^{-3}$. We will repeat each node at most five times, which changes only $C$.

For any set $I$ of $r$ distinct rows, put
$$
 T_I=\sum_{n\in I}n+5\sum_{j=0}^{m-1}j .
$$
We claim uniformly that
$$
 |\det H_I|\le \exp\big(-3T_I\log m+O(m^2)\big).
$$
Factor $\gamma^n$ from each row, $\gamma^j$ from each column, and the fixed scalar accordingly; these factors contribute $\exp(O(m^2))$ since $L=O(m)$. Expand the falling factorial as
$$
 (6n+6j)_{\underline q}=\sum_{v=0}^q\binom qv(6n)_{\underline v}(6j)_{\underline{q-v}} .
$$
This is a matrix product through labels $(\mathfrak a,v)$ with $0\le v\le4$. Its row entries are $(6n)_{\underline v}x_{\mathfrak a}^{n-1}$, its diagonal weights are $u_{\mathfrak a}x_{\mathfrak a}$, and its column entries are $\binom qv(6j)_{\underline{q-v}}x_{\mathfrak a}^j$ for $v\le q$ and zero otherwise. The reserved power gives absolute summability of the weights, so one may apply Cauchy–Binet first on finite truncations and pass to the limit.

For each term of a row determinant let $t_i$ be the exponent $n-1$ assigned to its $i$-th spectral label in decreasing order of modulus. Then $0\le t_i\le L=O(m)$, and
$$
 \log\prod_i|x_i|^{t_i}
 \le -3\log m\sum_i t_i+O(m^2).
$$
Indeed $\sum_{i\le5m}(\log m-\log i)_+=O(m)$, and the term from the fixed node-bound constant is $O(m^2)$. The same bound applies to the column determinant with exponents $j$. The polynomial factors have uniformly bounded degree, and the permutations cost only $\exp(O(m\log(2m)))$. Summing the diagonal weights costs at most $(5\sum|u_{\mathfrak a}x_{\mathfrak a}|)^r$ up to increasing the constant. Restoring the single powers reserved from the rows changes the logarithmic estimate by $O(m\log(2m))$. This proves the claim, including for nonconsecutive $I$. No extra Vandermonde is attributed to repeated nodes.

## One integral scaling for the whole rectangle

Take $N_*=6(L+m-1)$. For each nonnegative integer $a$ let $(a!)_{\rm sp}$ denote the part of $a!$ supported over good ordinary split rational primes of $K=\mathbf Q(\sqrt{-3})$ outside a fixed exceptional set. Use $(6n)!_{\rm sp}$ in row $n$ and $(6j)!_{\rm sp}$ in column $(q,j)$, with notation $(6n)!_{\rm sp}=((6n)!)_{\rm sp}$. Also place in **every row** one common positive integer $E_{N_*}$ with $\log E_{N_*}=O(N_*)$ as constructed next.

For a remaining split prime the actual invariant derivative $(6k)!b_k$ is integral. Each $\binom{6n+6j}{6n}$ divides $\operatorname{lcm}(1,\ldots,N_*)$ by the prime carry formula. Include this least common multiple in $E_{N_*}$. At a good inert prime the Hasse scalar is zero, so $D_E^p/p$ preserves the integral formal local ring. Hence $v_p(D_E^N g(O))\ge\lfloor N/p\rfloor$, leaving denominators of exponent at most $\sum_{v\ge2}\lfloor N_*/p^v\rfloor$ there. The product of these powers over the inert primes has logarithm $O(N_*)$ and is included in $E_{N_*}$. At each of the finitely many exceptional primes a factor $p^{c_pN_*}$ suffices: on a fixed rescaled integral parameter disk at the good characteristic-zero origin the rational function is integral up to a fixed factor and the derivation loses at most a fixed power on each application. Also $v_p(N!)=O(N)$. Fix adequate integral $c_p$ once for this source, enlarging them for the first few indices if needed. This completes a common scaling. Equivalently, one can take the canonical single row factor
$$
 E_{N_*}=\operatorname{lcm}_{n,j,q}\operatorname{den}
 \big((6n)!_{\rm sp}(6j)!_{\rm sp}H_{n,(q,j)}\big),
$$
using positive reduced denominators: the preceding construction proves its logarithmic bound. Fix either choice throughout.

At split primes the factorial estimate by Legendre and fixed-progression Mertens is
$$
 \log(a!)_{\rm sp}=\tfrac12 a\log(2a)+O(a)\quad(a\ge1).
$$
For $0\le k\le L=O(m)$ one has $k\log(12k)=k\log m+O(m)$ for $k\ge1$. Thus **on exactly the row set $I$** the total row and column logarithmic cost is $3T_I\log m+O(m^2)$, uniformly. In particular $|\det M_I|\le \exp(O(m^2))$ for all maximal minors. Cauchy–Binet now gives the positive integer $\sum_{|I|=r}(\det M_I)^2=G_m$, because the matrix has rank $r$ and its entries are rational integers. The number of terms is at most $2^L=\exp(O(m))$.

## Integer vectors and actual lattice indices

Let $\Lambda=M\mathbf Z^r\subset\mathbf Z^L$ be the lattice spanned by the actual columns, in its real span with the induced Euclidean metric. Its covolume is exactly $\sqrt{G_m}$; replacing it by its saturation would in general change that number. Its successive minima $\lambda_i$ are at least one. By Minkowski's second theorem applied to the Euclidean unit ball, $\prod_{i=1}^r\lambda_i\le \sqrt{G_m}\exp(O(r\log(2r)))$. Therefore for each fixed $0<\theta<1$ there are at least $\lfloor\theta r\rfloor$ independent vectors in $\Lambda$ of Euclidean norm at most $\exp(C_\theta m)$. In particular all coordinates of each such integer combination are bounded simultaneously; no bound of this size on its coefficients in the original column basis is asserted.

One may require a prescribed set of $t$ coordinates to vanish, if $t\le(1-\epsilon)r$ with fixed $\epsilon>0$. For the corresponding coordinate projection $\rho$, $\rho\Lambda$ is an integer lattice in its span with covolume at least one, also in dimension zero with the usual convention. Orthogonally project $\Lambda$ in its span away from $\operatorname{span}(\ker\rho\cap\Lambda)$. The projected lattice has covolume at least that of $\rho\Lambda$, because $\rho$ is a contraction and maps the former isomorphically to the latter. The covolume multiplication identity gives $\operatorname{covol}(\ker\rho\cap\Lambda)\le\operatorname{covol}(\Lambda)$. The kernel rank is at least $\epsilon r$, so the same successive-minima argument applies, with constants depending also on $\epsilon$.

Separately, the row lattice $M^{\mathsf T}\mathbf Z^L\subset\mathbf Z^r$ is full rank. Its finite index equals the greatest common divisor of the maximal minors by Smith normal form. Its square divides $G_m$ by the sum-of-squares formula. A congruence on the *whole* rectangular matrix that raises this index would therefore apply to the same positive Gram integer at every study prime. The [two-sided fourth-difference relation](2026-12-05-five-fixed-hankel-rows-and-a-two-sided-fourth-difference.md) presently has a specified prime-dependent window and an extra digit on a central entry. The height and lattice statements do not extend that relation to all the columns or prove a new ordinary prime of finite original primary group.


## A single-factorial pair with complementary primitive poles

There is a second actual rectangle with a rank-zero reference in the same height range. In the [fixed sign pair](2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md) take $E_\pm:y^2=x^3\pm17$, $\Omega_+=i\Omega_-$, $f_-=2f_+$, $\lambda_-=\sqrt{-3}$ and $\lambda_+=1$. On $E_-$ put
$$
 G_R(w)=g_-(w),\qquad G_P(w)=-2\sqrt3\,g_+(2iw).
$$
The latter evaluation is pullback by $\phi^{-1}\circ[2]$, for $\phi:E_+\to E_-$ with Abel multiplier $1/i$. At a primitive point $w_B=-b\Omega_-/f_-$ the image has label $-b\Omega_+/f_+$. Every preimage of a primitive $f_+$-point is primitive for $f_-$, since the two conductors have the same prime divisors (including $2$). These are therefore the complete polar supports. The residues of the two functions against $dw$ are
$$
 \lambda_-\chi_-(b)^{-1},\qquad
 \frac{-2\sqrt3}{2i}\chi_+(b)^{-1}
 =\lambda_-\chi_+(b)^{-1}.
$$
Their ratio is $\eta((b))$, for $\eta(a)=(-4/Na)$. Indeed $\psi_+=\eta\psi_-$ and $\chi_\pm(b)=\psi_\pm((b))/b$. Thus $G_R+G_P$ and $G_R-G_P$ have disjoint nonempty halves of the original primitive poles. The conductor-unit character $\eta((b))$ takes both signs: the unit ideal gives one and a generator of a prime over $7$ the other. Multiplication by such a conductor-unit interchanges the two sign sets.

In the complex expansions of $G_R\pm G_P$ the corresponding ideal coefficients are multiplied by $1\pm\eta(\mathfrak a)$, with the same fixed $\gamma^k$ and nodes $\psi_-(\mathfrak a)^{-6}$. More explicitly, the two rational coefficient sequences before the real sign change are
$$
 R_k=b_{-,k},\qquad P_k=-2(-64)^k b_{+,k}.
$$
Then $G_R\pm G_P$ has coefficients $R_k\pm\sqrt3 P_k$. Their precise common period and scalar follow from $(2i)^{6k}=(-64)^k$ and the residue conversion just proved. At all sufficiently large nonanomalous split primes and indices with $p-1\mid6k$, $(6k)!\,R_k$ is a unit; $P_k/R_k$ has the [original valuation and its whole-primary strengthening](2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md). Both blocks have only a single Taylor factorial.

For $0\le j<m$ use the two column types $R_{n+j},P_{n+j}$ at $1\le n\le L'=2A'm+1$, where $A'$ counts the primitive poles on $E_-$. The rectangle has rank $2m$. To see this change to the sign columns. For a putative relation, write the two coefficient polynomials in $W$, with terms $W^{6(m-1-j)}$, against $G_R+G_P$ and $G_R-G_P$ and subtract the Abel truncation through exponent $6(m-1)$. At a pole of a sign having a nonzero coefficient polynomial, the other sign and the truncation are regular. The resulting rational section is nonzero, with bidegrees at most $(A',6(m-1))$. The contact estimate used above is smaller than $6(m+L')$, the forced contact if all $L'$ rows vanished. This proves the rank.

For every maximal row set $I$, the same spectral argument, now with two disjoint sets of ordinary nodes and no derivative multiplicity, bounds the unscaled minor by
$$
 \exp\left(-3\left(\sum_{n\in I}n+2\sum_{j=0}^{m-1}j\right)\log m+O(m^2)\right).
$$
The fixed $2$-by-$2$ transformation of each column pair contributes only $\exp(O(m))$, so this holds for the rational $R,P$ matrix. Equivalently, the two real embeddings exchange the sign blocks and change the sign-basis determinant by $(-1)^m$. The common split-factorial clearing and inert Hasse estimate apply to both fixed sources, and thus the **rational** rectangular matrix has its own nonzero positive Gram integer bounded by $\exp(O(m^2))$ and the same small-vector conclusions. This keeps the exact rank-zero reference while avoiding the second Taylor factorial that occurs in the [two-product matrix](2026-12-05-the-archimedean-and-integral-costs-of-two-original-taylor-blocks.md).
