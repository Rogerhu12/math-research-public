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


## 补证：Sharp half-factorial costs of the opposite denominators

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-exact-half-factorial-cost-of-the-opposite-horizontal-denominators-at-the-original-cm-point.md)。以下保留全部证明正文。

# The exact half-factorial cost of the opposite horizontal denominators at the original CM point

Use the fixed integral parameter $t$ on the marked old cover, the horizontal Hodge solutions $Y_0,Y_1$, $y=Y_1/t$, $W=Y_0Y_1'-Y_1Y_0'$ and $U=GW$ of [the joint period calculation](../notes/2026-12-10-the-two-horizontal-cartier-tests-as-independent-quotients-of-geometric-periods-and-their-common-minor-denominators.md). Here $W$ is a rational unit at the marking, the differential is the original coefficient-$225$ differential, and its Abel integral $G$ has order seven and nonzero fixed initial coefficient. With the normalization using $dt$ one has $W=1$. Introduce three actual series
$$
 f_+=\frac{U}{yY_0},\qquad f_-=\frac{UY_0}{y^3},\qquad
 f_0=\frac{U y}{Y_0^3},\qquad f_-f_0=f_+^2.                       \tag{1}
$$
The two native residual coefficients are $[t^p]f_+$ at the specified split study primes and $[t^{p+2}]f_-$ at the inert ones. The third series factors the square of the first in (1).

For a series $v$ in the fixed number field, write $D_v(N)$ for the least positive rational integer making all its coefficients through $N$ algebraic integers. Then
$$
 \begin{split}
 \log D_{f_+}(N)&=N\log N+O(N),\\
 \log D_{f_-}(N)&=\tfrac12 N\log N+O(N),\\
 \log D_{f_0}(N)&=\tfrac12 N\log N+O(N).                           \tag{2}
 \end{split}
$$
The main term for $f_-$ comes from primes split in $K=\mathbf Q(\sqrt{-3})$, the main term for $f_0$ from primes inert in $K$. This is a bound for the common denominator of the horizontal coefficient series themselves. In particular it does not assume any Selmer group finite.

## The two integral charts

We explain the local estimates at an arbitrary sufficiently large prime $\ell$ of either type, irrespective of whether it is the study prime indexing a coefficient. Work at a marked place above $\ell$, extending the unramified constants if necessary. The deformation parameter and the rational uniformizer $t$ differ by composition by an integral invertible change with unit linear coefficient. Hodge frames differ by integral unit series. These assertions use the smooth marked Shimura model at large $\ell$, the Kodaira–Spencer isomorphism at the marking and the prime-to-$\ell$ old level. They apply to every conjugate marking after a finite set of primes is removed. The two initial CM axes are the Hodge line and its other CM eigenline, in that order, also after a change of embedding.

At a split prime write $1+u$ for an integral Serre–Tate coordinate. The marked horizontal coordinate $Z=Y_1/Y_0$ is a constant unit times $\log(1+u)$, as in [the ordinary comparison](../notes/2026-12-10-the-serre-tate-hecke-depletion-and-the-integral-mellin-square-of-the-original-ordinary-katz-branch.md). Since $Z'$ is a unit multiple of the logarithmic derivative of an integral parameter and $Z'=W/Y_0^2$, the series $Y_0^{\pm1}$ are integral units. Taking a square root of a unit with unit constant only divides by powers of two in this local argument. The series $y$ is the product of an integral unit and $\log(1+u)/u$.

At an inert prime use the canonical supersingular fiber and the integral height-two deformation chart $u$. The coefficients of its Hodge generator in the horizontal CM axes are the Gross–Hopkins periods $\Phi_0,\Phi_1/c_\ell$ with $c_\ell$ a unit. For the genuine Morita factor this is the calculation in [Gross–Hopkins, §§13, 21–22](https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf) in an integral frame; equivalently use the period normalization in the existing supersingular comparison. The first coefficient transfers to $Y_0$ times an integral unit, the second divided by $u$ to $y$ times an integral unit. Explicitly, $u/t$ is a unit and the chosen rational Hodge generator is an integral unit times the standard invariant differential. All constants comparing the two CM axes are units for sufficiently large $\ell$; the two distinct tame eigenspaces split integrally and the two initial frames are primitive. Changing the uniformizer in the height-two logarithm from $\ell$ to a unit multiple changes only unit coefficients below.

Here are the estimates directly from the Gross–Hopkins recursion. Put $\pi$ equal to the uniformizer in the height-two normalization, $b_{-1}=0,b_0=1$ and
$$
  \pi b_k=b_{k-2}+u^{\ell^{k-1}}b_{k-1},\quad
  \Phi_0=\lim_j\pi^j b_{2j},\qquad
  \Phi_1=\lim_j\pi^{j+1}b_{2j+1}.                                  \tag{3}
$$
Expand a coefficient by tilings with steps of length two or one. A step of length one at position $i$, counting from zero, contributes $u^{\ell^i}$. A tiling with $2s$ single steps in even length has coefficient $\pi^{-s}$ after normalization, and its exponent is at least $\sum_{i=0}^{2s-1}\ell^i\ge s(\ell+1)$. For odd length and $2s+1$ single steps the coefficient is also $\pi^{-s}$ and the exponent after division by $u$ is at least $\sum_{i=0}^{2s}\ell^i-1\ge s\ell(\ell+1)$. The coefficientwise limits preserve these bounds. Thus the negative valuation of coefficient $n$ in $\Phi_0$ is at most $\lfloor n/(\ell+1)\rfloor$, and in $\Phi_1/u$ it is at most $\lfloor n/(\ell(\ell+1))\rfloor$. Both constant terms are units. Each such bound also holds for the reciprocal by the formal inverse recursion. It is preserved by the integral change of parameter and by multiplication by an integral unit.

More precisely, with $\varpi^{\ell+1}=\ell$ and $t=\varpi z$, the reduction of the normalized $Y_0$ is $1+c z^{\ell+1}$ up to a nonzero constant, with $c\ne0$. In (3) equality on the boundary for a nonconstant term occurs only for the two initial single steps at positions $0,1$. Every later pair and every tiling with at least four single steps gives a strict inequality. The reduction of $y$ there is a nonzero constant. For a split prime use $\varpi^{\ell-1}=\ell$: the reduction of $y$ is a nonzero constant times $1+c z^{\ell-1}$, with $c\ne0$, and that of $Y_0$ is constant. Indeed $u^n/(n+1)$ in $\log(1+u)/u$ can attain equality on the boundary only when $n=0$ or $n=\ell-1$. If $h=v_\ell(n+1)\ge2$, then $n\ge\ell^h-1>h(\ell-1)$. All these reductions are coefficientwise formal reductions. Inverting $1+c z^r$ is valid in the formal series ring.

## The marked Abel factor and the sharp denominator

Both $GWY_0$ and $GWy$ have common denominator of logarithm $O(N)$ through degree $N$, by the linear geometric period bounds and the fixed-number-of-factors calculation in the joint period proof. The same holds for $GW$. For the reciprocal factors at split primes use the bound $\lfloor n/(\ell-1)\rfloor$ for the inverse of $\log(1+u)/u$, from the preceding coefficient bound and the inverse recursion. Fixed powers preserve these bounds. For $f_-$ the tame contribution at inert primes is bounded by
$$
                 N\sum_{\ell}\frac{\log\ell}{\ell(\ell+1)}=O(N).
$$
The contribution at split primes is at most $\sum_{\ell\le N+1,\ {\rm split}}N\log\ell/(\ell-1)$. For $f_0$ only the inert primes contribute the main term with denominator $\ell+1$. For $f_+$ both contributions occur, using the maximum of the two reciprocal slopes at each prime; multiplying weighted series with the same linear bound does not double its slope. The finitely many excluded places cost $O(N)$ since the series and their unit reciprocals have positive local radius of convergence. The prime number theorem in the two fixed reduced classes modulo three gives $\sum_{\ell\le N,\ {\rm one\ class}}\log\ell/(\ell\pm1)=\tfrac12\log N+O(1)$. This proves all upper estimates in (2).

For the lower estimates it is important that the numerator is the actual ramified map. In a fixed integral parameter $v$ at $O$ of the elliptic curve, $v(\phi(t))$ has a unit initial coefficient of degree seven. The coefficient of degree $n$ in its elliptic logarithm as a series in $v$ has negative valuation at most $v_\ell(n)$, by integrating the regular integral invariant differential. On either boundary above, $\varpi^{-7}G(\varpi z)$ consequently reduces to a nonzero constant times $z^7$: for $n>1$ one has $7(n-1)>(\ell+1)v_\ell(n)$ for all sufficiently large $\ell$. At split $\ell$ the two reductions of $\varpi^{-7}f_+$ and $\varpi^{-7}f_-$ are therefore respectively
$$
       C_1 \frac{z^7}{1+c z^{\ell-1}},\qquad
       C_2 \frac{z^7}{(1+c z^{\ell-1})^3},
       \qquad C_1 C_2 c\ne0.
$$
At inert $\ell$ the same statement holds for $f_+,f_0$ with exponent $\ell+1$. For the simple denominator the coefficient of $t^{7+kr}$ thus has valuation exactly $-k$ for every $k\ge0$, with $r=\ell\mp1$ as appropriate. For the triple denominator this holds whenever $k\not\equiv-1,-2\bmod\ell$, since its coefficient involves $\binom{k+2}{2}$. For $N\ge7+r$ some $k$ within two of $\lfloor(N-7)/r\rfloor$ satisfies the condition. The resulting error after summing $\log\ell$ times the lost bounded number of digits over all primes through $N+1$ is $O(N)$ by Chebyshev's bound. This proves (2).

The same leading terms give a restriction on polynomial combinations. Let $P$ be any nonconstant polynomial in the two independent variables $f_+,f_-$, with fixed algebraic constant coefficients. Remove its constant and let $d$ be the smallest positive total degree of its homogeneous terms. At a sufficiently large split prime the leading boundary reduction of $\varpi^{-7d}P(\varpi z)$ has the form $z^{7d}R(1+c z^{\ell-1})$ where the distinct monomials of degree $d$ give the distinct strictly negative powers $-d-2j$, $0\le j\le d$, of the argument. The constants multiplying the terms are units at the marked place outside the fixed exceptions. The highest pole therefore survives. For every sufficiently large index $k$ in this series in $z^{\ell-1}$, its coefficient divided by $(-c)^k$ is a polynomial in $k$ over the residue field, of degree one less than that pole order, with nonzero leading coefficient. Its degree is bounded in terms of $P$. Within a fixed number of consecutive $k$ at least one coefficient is nonzero for every sufficiently large $\ell$. This gives
$$
                  \log D_{P(f_+,f_-)}(N)
                   \ \ge\ \tfrac12N\log N-O_P(N).
$$
Thus a nonconstant polynomial combination with fixed constant coefficients does not have an exponential common Taylor denominator. The denominator bounds for joint minors use cancellation inside determinants and remain valid. Formula (2) concerns the entire initial coefficient window. The arithmetic condition asks about a marked sparse coefficient or a full $p$-adic moment, and needs an additional argument.
