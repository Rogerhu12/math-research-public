# R4619 — Hecke contractions at unshifted indices remove the actual exterior valuations and converge to the original Fermat eigenspace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-hecke-contractions-at-unshifted-indices-remove-the-actual-exterior-valuations-and-converge-to-the-original-fermat-eigenspace.md)。以下保留全部证明正文。

# Hecke contractions at unshifted indices remove the actual exterior valuations and converge to the original Fermat eigenspace

Fix $q=19$ or $37$, $K=\mathbf Q(\omega)$, the conductor-$27$ weight-two CM form $f_0=\theta(D)$, and its original norm-one row $W_q(n)$. For the split primes $r=\pi\bar\pi$ of nontrivial cubic rotation $\kappa_r$ write $a=\pi+\bar\pi$. Put $A_0=1,A_1=X$, $A_{k+2}=X A_{k+1}-rA_k$. At an $r$-prime index evaluating $A_k(T_r)$ on the complete sequence reads its coefficient at $r^kn$. All these operations on products use additive notation for the multiplicative group. The [three-shell identity](../notes/2026-12-14-one-unweighted-second-shell-removes-every-genuine-exterior-fermat-prime-at-every-foreign-depth.md) says that the valuations at $\pi$ are periodic with slots $(v_0,v_1,0)$ at every initial $n$ prime to $r$. For $H=\sum c_kA_k$ set $L_iH=\sum_{k=i\bmod3}c_k$.

**Proved.** There are an absolute degree $2d$ and rational polynomials $H_r$ of that degree, for all such good $r$, satisfying
$$
 L_0H_r=L_1H_r=0,\quad H_r(a)=1,\quad
 |H_r(x)|\le 1-\frac{(x-a)^2}{64r}\quad(|x|\le2\sqrt r).               \tag{1}
$$
The positive common coefficient denominator of $H_r$ is $O_d(r^{O_d(1)})$. Every one of its prime factors is $2,3$, or at most $2\sqrt{r/3}$. More precisely one can take a power of two of size $O_d(r^{\max(d,20)})$ times an explicitly specified minors gcd $e_r=O(r^2)$. For every finite $S$ of eligible exterior primes, their product at an index coprime to $S$ preserves the native eigenvalue exactly, has zero valuation at each prime of $S$ and is an operator of norm at most one on every joint tempered spherical spectrum at $S$. This uses the original $S$-prime index, without an initial level shift. As $S$ exhausts the eligible primes outside any fixed bad level, the operators on its trivial-character holomorphic cuspidal weight-two spectrum converge in norm to the projector to the full $f_0$ isotypic space. All eigenvalues and denominators here are in arithmetic Hecke normalization.

## Integral deletion constraints and their real interpolation

For $t=x/\sqrt r$, let $U_j(t/2)=r^{-j/2}A_j(x)$. These are the orthonormal Chebyshev polynomials for $d\mu(t)=\sqrt{4-t^2}\,dt/(2\pi)$ on $[-2,2]$. The functionals $L_0,\sqrt r L_1$ are integration against the respective densities
$$
 K_i(t)=\sum_{j\ge0}r^{-3j/2}U_{3j+i}(t/2),\qquad i=0,1.               \tag{2}
$$
Both converge uniformly with absolute bounds since $|U_k|\le k+1$. In fact $K_0>0$ for $r\ge5$, by bounding its nonconstant terms by $\sum_{j\ge1}(3j+1)r^{-3j/2}<1$. At an actual private shell with valuation triple $(\pm144,0,0)$ this is the positive spectral measure giving its entire signed polynomial reading $\pm144\int H K_0\,d\mu$. Consequently an everywhere nonnegative nonzero polynomial cannot perform this deletion there. The sign of the filter matters.

Take a power of two $B$ in $[16r,32r]$, set $u=a/\sqrt r$, $D_0=(t-u)^2$, and put $G(x)=(1-(x-a)^2/B)^d$. Its values are between zero and one. For $L=(L_0,\sqrt r L_1)$ the matrix with columns $L(D_0),L(tD_0)$ is
$$
 \begin{pmatrix}1+u^2&r^{-3/2}-2u\\-2u&2+u^2\end{pmatrix}.           \tag{3}
$$
It follows by expanding the first three powers of $t$ in the basis in (2). Its determinant $2-u^2+u^4+2ur^{-3/2}$ is bounded below by $7/4-4r^{-3/2}>1$ for $r\ge5$. Both components of $L(G)$ are $O(d^{-1/2})$ uniformly: integrate $\exp(-d(t-u)^2/32)$ against the bounded densities. Thus real $v,w$ make $G-D_0(v+wt)$ satisfy both constraints, with $|v+wt|\le1/256$ for every $t$ upon fixing $d\ge4$ sufficiently large. The adjustment below retains $|v+wt|\le1/64$ with a polynomial in place of that linear function. Since $1-G\ge D_0/32$, the final polynomial is at most $1-D_0/64$ and at least $-D_0/64\ge-1/4$. This proves the absolute bound in (1), as well as the strict peak and zero first derivative at $a$.

## Removing large primes from the normalization

Put $D_a=(X-a)^2$ and form the integer $2$-by-$5$ matrix
$$
 M_{ij}=L_i(D_a A_j),\qquad i=0,1,\quad 0\le j\le4.
$$
Its first two columns have determinant $a^4-a^2r+2r^2+2a$, which is the determinant in (3) times $r^2$. All entries are $O(r^2)$ by the three-term recurrence. Let $e_r>0$ be the gcd of its two-column minors. For a prime $l>3$, in $\overline{\mathbf F}_l[s]/(s^3-1)$ consider multiplication by $(s+r/s-a)^2$. The last three columns of $M$ are exactly its first two coefficient rows, in cyclic order: for $j=2,3,4$ there is no lower-bound reflection in multiplying $A_j$ twice by $X$. If at most one cube root is a zero of that multiplier, its image projects onto the first two coordinates. Indeed in the one-zero case the sole relation on the three coordinates is evaluation at that root, whose last coefficient is nonzero. Thus $l\mid e_r$ forces two *distinct* cube roots to be roots of $s^2-as+r$. Their ratio is a nontrivial cube root, so $a^2-r=0\bmod l$. With $\pi=x_0+y_0\omega$, the previous paper gives $a^2-r=3x_0(x_0-y_0)$ and $|x_0|,|x_0-y_0|\le2\sqrt{r/3}$. This proves the asserted prime support.

There is an integer right inverse up to index, $MB_0=e_r I_2$, with $\|B_0\|_\infty\ll r^6$. Each pair of columns gives such an inverse times its signed minor by the adjugate. The finitely many minors have size $O(r^4)$, and their gcd has a Bézout expression with all coefficients $O(r^4)$: reduce coefficients of all but one largest absolute minor modulo that minor, then solve for the last coefficient. Now take the real coefficients in $D_a\sum_{j=0}^4 b_jA_j$ from (3), with $b_2,b_3,b_4=0$. Round them with absolute error at most $c r^{-20}$ to a common dyadic mesh, for a sufficiently small absolute $c$. The residual vector $(L_iG)_i-Mb$ is dyadic, has size $O(cr^{-18})$ and is corrected *exactly* by applying $B_0/e_r$. In $r\sum b_j A_j$ this changes values by $O(cr^{-9})$ on the entire interval. The earlier bound $1/256$ therefore stays below $1/64$. This produces the claimed polynomial with denominator dividing $e_r\operatorname{lcm}(B^d,2^{\lceil\log_2(r^{20}/c)\rceil})$. Its highest $A_{2d}$ coefficient is exactly $(-1)^d/B^d$ since the correction has degree at most six. Integers, including all signed Bézout coefficients and the dyadic approximations, are the only choices in this construction.

## The whole original spectrum

For a normalized weight-two cusp eigensystem $f$ of trivial central character write $u_r(f)=a_r(f)/\sqrt r$ at a good prime. Let $f_\pm=\theta(D\kappa^{\pm1})$, interpreting the rotation as the anticyclotomic order-three character on prime ideals, with either fixed orientation. These two newforms and $f_0$ are pairwise distinct. At every unramified rational prime,
$$
 \mathbf 1_{\{r\ {\rm split},\,\kappa_r\ne1\}}u_r(f_0)
       =\frac{2u_r(f_0)-u_r(f_+)-u_r(f_-)}{3}.                         \tag{4}
$$
At a split place use the two CM eigenvalues and $\kappa_{\bar\pi}=\kappa_\pi^{-1}$. At an inert place all three coefficients are zero. This exhibits the original cubic marking in the spectral projection.

To see the separation, use the Rankin–Selberg Euler products for fixed pairs of these weight-two forms and $f$. In Abel mean, as $\sigma\downarrow1$, the sum of $u_r(f)u_r(g)/r^\sigma$ has leading coefficient $\mathbf1_{f=g}$ times $\log(1/(\sigma-1))$ with bounded remainder. This follows from the pole on the diagonal, nonvanishing at one off the diagonal, and absolute convergence of all the higher prime-power terms by temperedness. See [J. Liu and Y. Ye, *The prime number theorem for Rankin–Selberg L-functions*, 2006](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1511-6.pdf). Excluding the finitely many bad primes has bounded cost. By (4) the leading coefficient of the restricted cross term with $f_0$ is $2/3$ for $f_0$, $-1/3$ for either old cubic twist, and zero otherwise. Therefore, for any $f\ne f_0$,
$$
                 \sum_{r\ {\rm split},\,\kappa_r\ne1}
                       |u_r(f)-u_r(f_0)|^2/r=\infty .                   \tag{5}
$$
Indeed the $u_r(f)^2$ contribution is nonnegative and the other two terms have positive total Abel leading coefficient. By (1) this implies that the product of the real filter eigenvalues tends to zero. Its value is one on the entire $f_0$ isotype, including its oldvectors. Simultaneous self-adjoint diagonalization at the good primes proves the claimed limit on every fixed finite level. More generally it gives strong convergence on a Hilbert direct sum of these fixed-level spaces whenever all primes used are spherical throughout, by dominance by one. This argument does not supply a rate uniform in the other form's conductor.

## The actual valuation vectors and their Fourier coefficients

For a fixed split $\ell$ of nontrivial rotation, reserve $\ell$ from the filter set. The full valuation row $F_\ell=\sum_n v_{(\ell)}W_q(n)Q^n$ has a realization in the adelic Petersson completion, using either oriented prime of $K$ above $\ell$. Precisely it is the absolutely **norm-convergent** sum furnished by (4) and (5) of the [true valuation-series formula](../notes/2026-12-14-the-sharp-mean-denominator-exponent-of-the-original-fermat-norm-one-products-and-their-genuine-determinantal-columns.md). Its terms are a bounded finite old combination of products $F_C(\ell^jz)F_{\bar C}(z)$ or with the two inputs exchanged, also with fixed old translations. Here $F_C$ and $F_{\bar C}$ are both cuspidal weight-one theta series of the one-sided characters $C,\bar C$ at $q$. Neither input is the trivial theta series. They have bounded adelic functions in weight-one unitary normalization. The classical dilation of the first input is $\ell^{-j/2}$ times a unitary right translate in that normalization. Multiplying by the other bounded input, then taking the fixed old operators, gives norm $O_q(\ell^{-j/2})$ for the term on the finite adelic quotient with probability-normalized Petersson measure. The old extraction $U_q$, the projection to $1\bmod3$, and the old dilations are finite linear combinations of fixed local translations with fixed constants. The series also converges in the classical holomorphic topology on compact subsets of the upper half-plane by its cusp Fourier expansions, giving the stated coefficients there.

Each finite term pairs to zero with the full $f_0$ isotype. In the [triple product period formula of A. Ichino, *Trilinear forms and the central values of triple product L-functions*, 2008, Theorem 1.1](https://doi.org/10.1215/00127094-2008-052), the relevant three cuspidal representations are generated by $\theta(D),\theta(C),\theta(C^{-1})$. The archimedean weight-one inputs are tempered and their holomorphic product has weight two. Tensor induction gives
$$
 {\rm AI}(C)\otimes{\rm AI}(C^{-1})
       =\mathbf 1\oplus\epsilon_K\oplus{\rm AI}(C/C^c).
$$
Thus the central value contains $L_K(D,1)^2 L_K(D\kappa,1)L_K(D\kappa^{-1},1)$ in elliptic normalization. One of the last two is the zero central value of the original rank-two Fermat cubic. This forces the global period to vanish for every choice of the local vectors, including the old operations and arbitrary finite translates of the $f_0$ testing vector. It does not require nonzero local trilinear factors. Passing to the Hilbert limit, the same orthogonality holds for the whole $F_\ell$. Consequently the products of (1), excluding $\ell$ and the fixed old level, send this complete valuation vector to zero in adelic Petersson norm, even though the original local reading has multiplier one on $f_0$.

There is also a uniform coefficient bound at a **moving** exterior prime. For a finite filter set $S$, put $R_S=\prod_{r\in S}r^{2d}$. At an initial $(m,\prod S)=1$ and any split $\ell\notin S$ of nontrivial rotation with $\ell>q m$ and outside the fixed old level,
$$
 \left|v_{(\ell)}\big((\prod_{r\in S}H_r(T_r))W_q(m)\big)\right|
 \ll_q \sqrt m\left\lfloor\frac{\log(qmR_S)}{\log\ell}\right\rfloor . \tag{6}
$$
Only terms with $\ell^j\le qmR_S$ can reach the coefficient in the exact valuation-series expansion. Each term after filtering has probability-normalized Petersson norm $O_q(\ell^{-j/2})$, because all the $r$ are good for that term. It lies at level dividing $N_0\ell^j$ for fixed $N_0$; all the old operations away from $\ell$ may be included in $N_0$. The projection onto $1\bmod3$ can be taken by additive translation, at worst adding a fixed level factor. The inputs before that operation have inverse nebentypen, and on $\Gamma_0$ their products have trivial character. Alternatively use a fixed small-index old covering at the primes dividing $N_0$: this costs only an old constant. The modular index is $O_q(\ell^j)$. At cusp infinity the strip $0\le x<1,\ y>1/(N_0\ell^j)$ embeds, since a non-stabilizing lower-left entry has absolute value at least $N_0\ell^j$. Integrate the squared weight-two Fourier expansion over the strip with $dx\,dy$. The term at $m$ contributes $|a_m|^2 e^{-4\pi m/(N_0\ell^j)}/(4\pi m)$, and the unnormalized norm of the form is $O_q(1)$. This proves (6) by summing over $j$. A fixed number of original old index shifts or original prime-to-$\ell$ depletion masks on each theta input can be incorporated by increasing the old constant and norm cutoff. The estimate is for each place separately. A coefficient functional at a fixed cusp is not automatically continuous along this unbounded tower of levels.

Finally the true leading shell of the unshifted filter has norm $QmR_S$ on an old mixed product of highest initial norm $Qm$, with rational coefficient $\prod_{r\in S}((-1)^d/B_r^d)$. It must retain that exact coefficient in any height comparison; the absolute-contraction estimate supplies no cancellation of its private valuations. More generally, if any finite polynomial solves $L_0=L_1=0,H(a)=1$, then
$$
                 \sum_{j\ge2}|c_j|r^j\ge r/3.                           \tag{7}
$$
Replace its initial coefficients by the signed sums in their two residue classes. For $j=2$ use $|A_2(a)|\le3r$. For $j\ge3$ use $|A_j(a)|\le(j+1)r^{j/2}$ and for its possible subtracted initial coefficient use $\max(1,|a|)\le2\sqrt r$. The combined coefficient divided by $r^j$ is at most $3/r$ for $r\ge5$. This proves (7) by the triangle inequality. The rational tensor in these estimates represents an actual product after clearing its displayed integer denominator. Neither Hilbert convergence nor (6) estimates the sum of all exterior log norms tightly enough to establish the required finiteness on infinitely many marked primes.
