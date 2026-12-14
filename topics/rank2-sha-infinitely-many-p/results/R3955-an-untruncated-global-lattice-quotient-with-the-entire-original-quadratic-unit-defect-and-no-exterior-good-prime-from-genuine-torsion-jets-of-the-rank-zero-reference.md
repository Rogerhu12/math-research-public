# R3955 — An untruncated global lattice quotient with the entire original quadratic unit defect and no exterior good prime from genuine torsion jets of the rank-zero reference

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-an-untruncated-global-lattice-quotient-with-the-entire-original-quadratic-unit-defect-and-no-exterior-good-prime-from-genuine-torsion-jets-of-the-rank-zero-reference.md)。以下保留全部证明正文。

# An untruncated global lattice quotient with the entire original quadratic unit defect and no exterior good prime from genuine torsion jets of the rank-zero reference

Keep the unchanged source $G_A=G_{225}^{[90]}$, the rank-zero source $G_C=G_{5625}^{[90]}$, and the fixed exclusions $S$ of the [truncated determinantal comparison](../notes/2026-12-14-exact-finite-place-cancellation-against-the-genuine-rank-zero-reference-in-the-truncated-determinantal-content-of-the-original-elliptic-moment-matrix.md). The following lattice uses the same original $n$ principal columns as that calculation. It has three kinds of supplementary columns. The first enlarge the actual weight window. The second use fourth differences of CM dilations of the rank-zero row. The third are positive Hasse jets of that reference at actual prime-to-level torsion. There are no formal independent matrix entries in the lattice.

For every sufficiently large $n$ put
$$
 \Sigma_n=\{p\notin S:\ p\ {\rm split},\
                   n/(\log n)^{1/3}<p\le12n\},\qquad
 S_n^0=\{p\in\Sigma_n:[X^2]C_{A,p}\equiv0\bmod p\}.
$$
There is a finite-rank sublattice $\Lambda_n\subset\mathbf Z[1/S]^n$, defined below by genuine rational columns, with the exact ordinary finite abelian quotient
$$
          \mathbf Z[1/S]^n/\Lambda_n
              \simeq\bigoplus_{p\in S_n^0}(\mathbf Z/p^2)^n .         \tag{1}
$$
This is the whole quotient of this lattice. Every good prime outside the stated set has zero length. The formula detects the first digit; a nonunit nonzero quadratic coefficient is included in $S_n^0$. The supplemental isogenies and torsion fields are not required to have small height or degree. An upper-bound application can use an unmodified choice of columns from the original arithmetic window, without paying for their saturation witnesses.

## The original and differenced weight columns

Use the notation $a_{V,k}$, $y_{V,k}$, $S(w)$, $U_i$ of the truncated comparison. The notation $S(w)$ here is the fixed rational selector with its $q^{-5}$ weights, and $a_{V,k}$ includes the divided factorial. For $0\le i<n$, $0\le j<3n$, put $k=i+j+1$, $w=6k$. Use the original column
$$
                     c_{n,j} P_{n,j}^3 U_iU_j\,y_{A,k}.              \tag{2}
$$
For $j<n$ take precisely $c_n,P_n$ of the square comparison; otherwise let $P_{n,j}$ be the product of retained split primes up to $6(n+j)+1$, and take the same inert and excluded-prime denominator bound with this new maximum weight. Thus every $p\in\Sigma_n$ divides $P_{n,j}$ exactly once and is prime to $c_{n,j}$.

For each integer $1\le h\le12n+1$ add the reference columns
$$
 c_{n,j}P_{n,j}^3 U_iU_j\,a_{C,k}(1+S(w))h^w(h^w-1)^4 .             \tag{3}
$$
There is no rounding of the reference in (3). The factor $h^w(h^w-1)^4$ is the actual fourth dilation difference followed by another dilation. Each finite window of the rational selector $1+S(w)$ itself can, if desired, be taken as a rational polynomial in the one CM dilation $[2]$: interpolate its finitely many prescribed rational values at the distinct integers $2^w$. The resulting operator is not used for a height estimate.

The columns are integral. The argument for (2) is that of the square comparison. At a retained split prime $q$ the off-center factorial deficit after the two row factors is at most one. On the central ray $q-1\mid w$ it is zero. If $q\nmid h$, then $h^w-1$ is divisible by $q$ there. If $q\mid h$, the initial $h^w$ has valuation at least four. Thus even the $q^{-5}$ part in (3) is covered. The other places obey the same scaler bounds as before.

At $p\in\Sigma_n$, all columns (3) lie in $p^2\mathbf Z_p^n$. Take the available special value $h=1+p$. After division by $p^2$ all entries off the central residue blocks still vanish modulo $p$, since this time the fourth difference contributes at least four digits at every weight. Write $l=(p-1)/6$, $i=al+u$, $j=bl+v$. On a central block $v=l-1-u$ write $T=a+b+1$, so $w=(p-1)T$. Then
$$
       h^w\equiv1,\qquad (h^w-1)/p\equiv -T\pmod p .
$$
The unit mass of the physical reference, the selector $T^{-5}$, and the exact factorial normalization in the square comparison show that the scaled residual block is proportional, up to unit row and column factors, to $(1/(a+b+1))_{a,b}$. All the relevant cardinalities are $O((\log n)^{1/3})$. Its leading square is a Hilbert Gram matrix and has unit determinant outside the same size bound, either by the Cauchy formula or the rational positive Gram estimate. Every row residue has enough columns: $3n\ge n+l$, so even the least populated column class has at least the maximal row class size. These genuine columns therefore generate $p^2\mathbf Z_p^n$ by Nakayama.

If the original quadratic coefficient is a unit the same rectangular argument on (2), with the true kernel $(a+b+1)^{-3}$, gives all of $\mathbf Z_p^n$. If it is a nonunit all entries of (2) lie in $p^2\mathbf Z_p$ by the full ordinary convolution square. Thus the columns so far generate exactly the desired local lattices at all the prescribed primes, and already have full rank over $\mathbf Q$.

## Saturation at every exterior good prime by reference torsion jets

Normalize the rank-zero elliptic function to $g\in\mathbf Q(E)$ by fixed scaling of its positive jets and subtraction of its value at the origin, as in the rational descent of the square comparison. Its old poles are simple and retain a nonzero residue outside $S$. Use an integral formal parameter $v$ and write $V(v)$ for the formal point at the origin. Set
$$
             B=\prod_{p\in\Sigma_n}p,\qquad b=B^{12n}.
$$
For actual torsion points $T$ of order prime to $90B$, take the coefficient vectors
$$
                \bigl([v^{6(i+1)}]g(T+[b]V(v))\bigr)_{0\le i<n}.     \tag{4}
$$
They lie in a finite division field $F$. Allow columns $m\operatorname{Tr}_{F/\mathbf Q}(\alpha\,(\text{vector (4)}))$, with $\alpha\in\mathcal O_F$ and positive integers $m$ clearing the denominators of (4). Take the span over $\mathbf Z[1/S]$ of these columns and (2)–(3). For the argument it already suffices to use torsion of prime-power order at primes outside $90B$. Formula (4) uses formal **Hasse** coefficients for the ordinary algebraic group law here; these auxiliary coefficients are distinct from the additive-coordinate Mellin readings in (2).

At each $p\in\Sigma_n$ the reduction of $T$ avoids the primitive old poles, by prime-to-$p$ torsion injectivity. The formal group on the nilpotent ideal $(v)$ of $(\mathbf Z/p^2)[v]/(v^{6n+1})$ has $p^{12n}$ elements. Hence $[b]V(v)$ vanishes in this group, so every positive coefficient in (4) is divisible by $p^2$ in the local integers. This persists under integral trace and the allowed multiplier. These columns do not change the prescribed lattices.

Fix now any good $q\notin S\cup\Sigma_n$. In characteristic $q$, regard the $n$ coefficient functions in (4) as rational functions of the variable $T$. At any one fixed original simple pole, with local translation parameter $t$, their respective leading terms are
$$
             r(-b)^{6(i+1)} t^{-6(i+1)-1},\qquad r\ne0 .
$$
Indeed the formal addition has linear terms $t+bv$. To get the highest possible pole in the coefficient of $v^d$ in its reciprocal one must take $d$ copies of the linear $v$ term; all higher terms give lower pole order. Since $q\nmid b$, the $n$ orders are distinct with nonzero coefficient in every characteristic at issue, even for indices exceeding $q$. The coefficient functions are therefore linearly independent. Their values on prime-power torsion of any fixed prime $\ell\nmid90Bq$ span over $\overline{\mathbf F}_q$, because these torsion points are infinite and a nonzero rational function on the elliptic curve has only finitely many zeros.

These witnesses give a full span already over $\mathbf F_q$ after the indicated rational traces. Lift the needed points through the finite étale $\ell$-division groups, and take a full division field, unramified at $q$ by good reduction. The entries of (4) are integral at every place above $q$, since these torsion points and their conjugates avoid the old pole divisor. Thus $m$ can be taken prime to $q$. If a nonzero row over $\mathbf F_q$ annihilated all the traced integral vectors, choose $\alpha$ with arbitrary reduction in one residue factor of $\mathcal O_F/q$, zero in the others. Nondegeneracy of the finite-field trace pairing would make that row annihilate every one of the original reductions. This contradicts the independence just proved. Nakayama now gives the whole exterior local lattice.

The span is a finitely generated module, as it lies in the Noetherian module $\mathbf Z[1/S]^n$. Equivalently one can choose a full-rank finite set first, then use the torsion construction only for the finitely many exterior primes of its index. Adding columns cannot introduce another prime in that index. This proves (1). Under the cofinite order-four hypothesis its logarithmic order is $(12+o(1))n^2$, by the split prime number theorem. For every nonzero original principal determinant from (2), this index divides its integer absolute value outside $S$. Its signed size relative to the new lower bound is not controlled here.
