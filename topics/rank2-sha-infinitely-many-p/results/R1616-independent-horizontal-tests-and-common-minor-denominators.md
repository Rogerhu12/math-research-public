# R1616 — Independent horizontal tests and common minor denominators

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-two-horizontal-cartier-tests-as-independent-quotients-of-geometric-periods-and-their-common-minor-denominators.md)。以下保留全部证明正文。

# Two horizontal Cartier tests as independent quotients of geometric periods, with a common denominator for their minors

Work on the fixed neat quaternionic Shimura curve of discriminant ten, at the original marked CM point $x$, with the original map $\phi=\Phi_{225}-\Phi_{225}(x)$. Enlarge its fixed number field $K_0$ once to define the marked data. Use the rational local parameter $T$ and the algebraically normalized horizontal coordinate $Z=T+O(T^2)$ from [the horizontal residue calculation](../notes/2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md). Write $G=\log_{E_{225}}\phi$, so $dG=\phi^*\omega_{225}$ and $\operatorname{ord}_x G=7$. The two fixed power series considered here are
$$
 f_+=TG\,\frac{Z'}Z,\qquad f_-=T^3G\,\frac{Z'}{Z^3},
 \qquad {}'=\frac d{dT}.                                             \tag{1}
$$
For the previously specified good split primes the required reduction of $H_p$ is $[T^p]f_+$. For good inert primes the corresponding reduction of $H_{p+2}$ is $[T^{p+2}]f_-$. The coefficient comparisons use the actual old projection at $x$. They require only the previously established integral range of coefficients.

The two series are algebraically independent over $\overline{\mathbf Q}(X)$. For any fixed total degree $d$, coefficient minors made from the monomials $f_+^i f_-^j$, $i+j\le d$, in a coefficient window of length $M+1$ have a common positive integer denominator at most $\exp(O_d(M^2))$. A sharper estimate below saves a factor of order $L/\log(2L)$ for square Hankel blocks of stride $L$.

## Fixed linear periods

In the fixed rank-two Gauss–Manin factor write the moving Hodge generator in horizontal axes as $Y_0e_0+Y_1e_1$. Choose their algebraic initials and scale the Hodge generator so that $Y_0(0)=1$, $Y_1(0)=0$, $Y_1'(0)=1$. Then $Z=Y_1/Y_0$. Set $y=Y_1/T$ and $W=Y_0Y_1'-Y_1Y_0'$. The determinant pairing is horizontal. Consequently $W\,dT$ is the Kodaira–Spencer differential of the algebraic Hodge generator times a fixed nonzero algebraic constant. Put $U=GW$. Direct differentiation gives
$$
             f_+=\frac{U}{yY_0},\qquad f_-=\frac{UY_0}{y^3}.         \tag{2}
$$
For $i+j\le d$ one common denominator and its numerators are
$$
 D=y^{3d}Y_0^d,\qquad
 N_{ij}=U^{i+j} y^{3d-i-3j}Y_0^{d-i+j},\qquad D(0)=1.             \tag{3}
$$

The components $Y_0,Y_1$ are formal solutions with algebraic Taylor initials of a geometric differential system. The quaternionic projector is constant over the fixed number field and commutes with the Gauss–Manin connection of the universal abelian surface. Restriction of scalars along the generically finite parameter map $T:X\to\mathbf P^1$ preserves geometric origin. Over an étale open it is the direct image of the relative cohomology of the same family regarded over this open. Taking duals and components gives the same assertion for the horizontal coefficient functions. The discriminant-ten family also has a [genus-two model of Hashimoto and Murabayashi](https://www.jstage.jst.go.jp/article/tmj1949/47/2/47_2_271/_article). Formal solutions with algebraic coefficients are $G$-functions by André's geometric theorem, recalled in [his account, §1](https://content.ems.press/assets/public/full-texts/serials/rlm/36/3/14299473/online/10.4171-rlm-1075.pdf). In $T$ the differential $dG/dT$ is algebraic. Its coefficients have denominators of fixed exponential type by the algebraic power series theorem, and integration costs at most $\operatorname{lcm}(1,\ldots,n)$ through index $n$.

Write $\Lambda_n=\operatorname{lcm}(1,\ldots,n)$, with $\Lambda_0=1$. The unconditional geometric case of [Fischler–Rivoal, Theorems 1–2](https://rivoal.perso.math.cnrs.fr/articles/dengfn.pdf#page=4) gives fixed $b,s,c\ge1$ for the linear series. The denominator of coefficient $n$ divides $c^{n+1}\Lambda_{bn}^{s}$ after enlarging the constants. The shift $Y_1/T$, the rational function $W$ and the primitive $G$ preserve this form of bound, as do products of a fixed number of factors. Each coefficient in (3), at every complex embedding, has absolute value at most $c_d^{n+1}$. In particular the Taylor truncations to degree $M$ of all numerators and of their common denominator have simultaneous logarithmic coefficient height $O_d(M)$. These truncations give the exact characteristic-zero jets, regardless of the prime that will read a coefficient.

## Mixed minors without coefficient inversion

For an index set $I$ of $m$ output rows in $0,\ldots,M$, take $m$ marked input columns $(j_a,i_a,k_a)$ with $0\le j_a\le M$, $i_a+k_a\le d$. Read the minor of the rectangular coefficient array whose entry in row $r$ and column $a$ is
$$
                   [T^{r-j_a}]\big(f_+^{i_a}f_-^{k_a}\big).
$$
Negative coefficient indices mean zero. Set $B=\sum_{r\in I}r-\sum_a j_a$ and $N=M+1$. Nonzero minors have $B\ge0$. For fixed $M,B$ one positive integer clears all these minors, independently of $I$ and all column labels. Its logarithm is
$$
 O_d\left((B+N)\left[1+\log^+\!\left(\frac{N^2}{B+N}\right)\right]\right).   \tag{4}
$$
The logarithmic archimedean bound for the minors before clearing is $O_d(B+N\log(2N))$.

Write $\mathcal T_h$ for truncated lower triangular multiplication by $h$ on $1,T,\ldots,T^M$. Its entries are the Taylor coefficients on the lower diagonals. The determinant of $\mathcal T_D$ is one. Adjoin the coordinate columns for the complement of $I$ to the $m$ requested columns in the original coefficient array. The determinant is, up to sign, the requested minor. Left multiplication by $\mathcal T_D$ preserves that determinant. The first columns become the $j_a$ columns of $\mathcal T_{N_{i_a k_a}}$, and the complementary columns come from $\mathcal T_D$.

In every nonzero determinant term the coefficient indices $n_\nu$ satisfy $0\le n_\nu\le M$ and $\sum_{\nu=1}^N n_\nu=B$. At each prime power $u=\ell^h>1$ no more than $\min(N,bB/u)$ coefficients can use the $\ell$-factor of $\Lambda_{bn_\nu}$ belonging to $u$. The factors $c^{n_\nu+1}$ have product $c^{B+N}$. These termwise bounds give one common integer denominator. Sum $\log\ell\,\min(N,bB/u)$ over prime powers $u\le bM$. Splitting at $\max(1,bB/N)$, Chebyshev's estimate for $\sum_{\ell^h\le z}\log\ell$ and partial summation give (4), also when $B=0$. At a complex embedding each nonzero product is bounded by $c_d^{B+N}$ and there are at most $N!$ such products. Without fixing $B$ one may use $\Lambda_{bM}^{sN}c^{N(M+1)}$, giving the common $\exp(O_d(M^2))$ denominator. For an $m$ by $m$ block of indices $r_0+L(i+j)$, $0\le i,j<m$, use rows $r_0+L(m-1+i)$ and input columns $L(m-1-j)$. Here $B=mr_0+Lm(m-1)$ and $M=r_0+2L(m-1)$. For $0\le r_0\le Lm$, the leading bound as $m$ grows is $O_d(L(1+\log(2L))m^2)$, with constants independent of $L$.

## Independence and joint finite windows

The uniformizing arithmetic Fuchsian group has Zariski dense image in $\mathrm{PSL}_2(\mathbf C)$. It is non-elementary, whereas proper algebraic subgroups have solvable identity component. Its commutator is also Zariski dense: the quotient by the closure of the commutator is commutative and $\mathrm{PSL}_2$ is perfect. The period integral $G$ has additive monodromy and hence no monodromy on this commutator. At a general fixed value of the local parameter, analytic continuation through the commutator sends
$$
 (Z,Z')\longmapsto\left(\frac{aZ+b}{cZ+d},\frac{Z'}{(cZ+d)^2}\right).
$$
The full group acts transitively on the nonzero tangent vectors of the projective line. Its dense subgroup gives a Zariski dense set in this two-dimensional tangent bundle with the zero section removed. At the fixed point of evaluation, $G,T,Z'$ are nonzero. The rational map $(z,v)\mapsto(TGv/z,T^3Gv/z^3)$ is dominant, since its two outputs recover $z^2$ and then $v$ up to the same finite choice. A polynomial relation over the function field would contradict density at a point where its coefficients are defined and not all zero. This proves the independence, also after any fixed finite algebraic base extension by the same finite-index monodromy argument.

There is a polynomial-size coefficient window in the degree $d$ witnessing linear independence of the unshifted monomials in (3). On the fixed base take the vector consisting of $1,G$ and the four entries of a horizontal fundamental matrix in a fixed rational frame regular near $x$ (one may take the inverse fundamental matrix for horizontal coefficient functions). Its derivative is a rational matrix times this vector, since $dG/dT$ is a rational multiple of $1$. Its degree-$4d$ symmetric power has rank $r=O((1+d)^5)$ and pole divisor for its connection matrix bounded independently of $d$. Tensor differentiation introduces only integer scalar factors. For every polynomial $P$ of degree at most $d$ with constant coefficients, the series $T^{3d}D\,P(f_+,f_-)$ is a rational row applied to the symmetric power. The factor $T^{3d}$ clears every $T^{-1}$ in $y$. The rational $W$ and the changes of frame contribute coefficient poles bounded by $O(1+d)$ times a fixed divisor. The factor $1$ permits homogenization.

Successive derivatives of the row, with differentiation of the underlying vector via the connection, produce rows $l_0,l_1,\ldots$. The first $k$ independent rows occur consecutively for $k\le r$. Once their span ceases to grow it is stable under connection differentiation. Their entries are regular at $x$ and the poles of $l_i$ are bounded by $O(1+d+i)$ times a fixed divisor: differentiation with respect to $T$ increases the pole bound by a fixed divisor accounting also for the ramification of $T$. A nonzero $k$ by $k$ minor of the first $k$ rows has order at $x$ at most $O(k(1+d+k))$ by its pole divisor.

Multiplication by an invertible local analytic fundamental solution matrix preserves the minimum order of the $k$ by $k$ minors. The resulting minors are Wronskians of projected scalar solutions. These functions span a scalar solution space of dimension at most $k$ by the row relation of order $k$, and of dimension at least $k$ by a nonzero Wronskian. Their nonzero full Wronskians therefore differ by constants. If a nonzero scalar solution has order $v$, extend it to a basis. Its Wronskian has order at least $v-(k-1)$. Taking the minor bound gives $v=O(r(1+d+r))$. Dividing out $T^{3d}D$ cannot increase this bound. The independence just proved thus yields full column rank for the $\binom{d+2}{2}$ monomials from the first $O((1+d)^{10})$ Taylor coefficients over the fixed number field.

The two decomposition types of the study prime read different entries of this joint array. Vanishing of the one marked entry at its corresponding prime has not been shown to force high divisibility of a nonzero joint minor. The estimates concern the Taylor quotients (2). A quotient of two physical coefficients taken separately at every index is a different sequence.
