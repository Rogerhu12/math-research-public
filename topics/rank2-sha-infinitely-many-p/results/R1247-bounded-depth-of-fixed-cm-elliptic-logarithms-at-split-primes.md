# R1247：固定 CM 椭圆对数在指定分裂素数集上的统一有限深度

日期：2026-12-07。会话：Astra-rank2-Sha-405cb21f-20261207。

**已证明。** 对类数一虚二次域 \(K\) 上固定全 CM 椭圆曲线和固定非挠 \(K\)-点，分裂素数处椭圆对数过深的素数上密度随所要求深度趋于无穷而趋于零。在任意预先指定的正密度分裂素数集内，任意固定有限点列的全部这些对数可同时保留正下密度，并使深度小于一个与素数无关的常数。

根逐项审查：二维整格的各素幂剩余类计数及分母范数、积分整值多项式的所有 Taylor 系数、平移 \(e\le D^2+1\) 的无公共分量、经水平曲线商得到的局部交数下界、同一个非零最大 minor 在全部深素位的整除、复绝对值上界和极限取序。下文给出全部构造与证明。这里不以单个椭圆对数逐素数非零替代统一深度估计。

本定理的输入是**固定点、分裂素数**。它可用于原 \(E_{17}\) 的固定点因素；还未给整个原 Katz 或通常 Selmer 读值的比较。它不直接覆盖当前 \(E_{37}\) 惰性射线、固定 torsion Coleman 双积分或随 \(\ell\) 变化的非 CM Heegner 点。


Let $K$ be an imaginary quadratic field of class number one. Let $E/K$ have all endomorphisms by $\mathcal O_K$ defined over $K$, and fix a point $P\in E(K)$ of infinite order. Use the CM embedding on invariant differentials to identify $\mathcal O_K$ with its acting copy. Fix an invariant differential $\omega$ and discard the finitely many primes of bad reduction or nonintegral normalization.

**Theorem.** Write $v_{\mathfrak p}(p)=1$ at the primes above a split rational prime $p$, and $\log_{\omega,\mathfrak p}$ for the formal elliptic logarithm extended by division to $E(K_{\mathfrak p})$. Then
$$
 \lim_{S\to\infty}\limsup_{Y\to\infty}\frac1Y
 \sum_{\substack{Y<p\le2Y,\ p\ {\rm split}\\
   v_{\mathfrak p}(\log_{\omega,\mathfrak p}P)\ge S
       \ {\rm for\ some}\ \mathfrak p\mid p}}\log p=0. \tag{1}
$$
Consequently, in any prescribed positive-density set of split primes, a positive lower density remains on which all the elliptic logarithms of any fixed finite list of such points have depth bounded by one constant. The constant may depend on the list and on the density. This is a bounded-depth assertion and does not specify that the first possible digit is nonzero.

## Frobenius and points in the interpolation array

At each good split $\mathfrak p$ above $p>3$ there is a generator $\pi$ of $\mathfrak p$ whose endomorphism reduces to the $p$-power Frobenius. Indeed, any generator has degree $p$, and zero differential in the reduction, so its reduction is the relative Frobenius followed by an automorphism. The residue field is $\mathbf F_p$. Outside finitely many primes the automorphisms fixing the origin are the reductions of the CM units, as follows from the Weierstrass equation and the classification at $j=0,1728$ and at other $j$. Multiplying the generator by a unit gives the assertion. In particular $|\pi|=\sqrt p$. The same normalization is stated in A. Silverberg, *Group order formulas for reductions of CM elliptic curves*, p. 12 of the author's version: the Hecke character value generates the norm prime and reduces to its Frobenius endomorphism. [Author's text](https://www.math.uci.edu/~asilverb/bibliography/silverbergagct.pdf)

As the reduction of $P$ is rational, $(\pi-1)P$ is in the formal subgroup. The formal logarithm of a good integral model is an isometry on this subgroup when $p>2$ and $K_{\mathfrak p}=\mathbf Q_p$. Indeed its linear term is a unit and its degree-$i$ coefficient has valuation at least $-v_p(i)$ by integration of the invariant differential. Since $\pi-1$ is a unit,
$$
  v_{\mathfrak p}(\log_{\omega,\mathfrak p}P)\ge S
 \quad\Longleftrightarrow\quad
  (\pi-1)P=O\pmod{\mathfrak p^S}. \tag{2}
$$
This holds also when $p$ divides the order of the reduction.

Fix an integral basis $1,\theta$ of $\mathcal O_K$. Let $B=64$ and $M$ be a sufficiently large constant depending only on this basis and $B$. For an integer $Y$ put
$$
 A=\{a_1+a_2\theta:\ |a_i|\le\lfloor M\sqrt Y\rfloor\},\quad
 L=|A|,\quad
 P_{a,b}=(a+b)P,\qquad a\in A,\quad 0\le b<B .
$$
For fixed $a$ the $B$ points are distinct. Fix a large $S$, let $D=3\lfloor\sqrt S/3\rfloor$, and put
$$
 R=LBS,\qquad N=\lfloor R/(3D)\rfloor,\qquad
 W=ND,\qquad k=\lceil N/S\rceil.
$$
We take $S$ sufficiently large that $D>B$ and $k<Y$ for large $Y$. All limits in $Y$ are taken first. Embed a fixed Weierstrass cubic in $\mathbf P^2$. Choose a basis $s_1,\ldots,s_D$ of $H^0(E,\mathcal O_E(DO))$ consisting of degree-$D/3$ monomials restricted to this cubic. Such a basis exists by the exact sequence for a plane cubic. For each $P_{a,b}$ choose primitive integral homogeneous coordinates; they exist since $\mathcal O_K$ is principal. Their largest complex absolute value has logarithm $O_{P,K,E}(1+M^2Y)$. In fact primitivity and the single complex place identify this logarithm with the projective height; height on this embedding is $3\hat h(P_{a,b})+O_E(1)$ and $\hat h((a+b)P)=|a+b|^2\hat h(P)$. These estimates include $P_{a,b}=O$.

## Integral additive polynomials

Here are the integer-valued polynomials needed over the quadratic lattice. For every $t\ge1$, choose a nested list $A_t$ of $t$ lattice points by adding successive square shells about $0$ in the integral basis. For any prime-power ideal $I$ of norm $m\le t$, each residue class modulo $I$ occurs at least
$$
  t/m-C_K(\sqrt{t/m}+1)
$$
times in $A_t$. The last complete square has $t-O(\sqrt t)$ sites. A fundamental parallelogram of the lattice $I$ has diameter $O_K(\sqrt m)$ since $I$ is a complex scalar multiple of $\mathcal O_K$. Tiling the square gives the claimed boundary error, including the loss from its incomplete shell.

For $m=N\mathfrak q^h\le t$ put
$b_{t,m}=\max(0,\lfloor t/m-C_K(\sqrt{t/m}+1)\rfloor)$.
Let $d_t$ generate the product of the ideals $\mathfrak q^{b_{t,m}}$ over these prime powers. Then
$$
 B_t(X)=d_t^{-1}\prod_{v\in A_t}(X-v),\qquad B_0=1,
 \qquad \log|d_t|\ge (t\log t-O_K(t))/2. \tag{3}
$$
For the bound, $\Psi_K(x)=\sum_{N\mathfrak q^h\le x}\log N\mathfrak q\ll_K x$ follows from the rational Chebyshev bound. Counting elements of the planar lattice in a disk and dividing by its number of units gives $I_K(x)=\#\{\mathfrak a:N\mathfrak a\le x\}=c_Kx+O_K(\sqrt x)$ for integral nonzero ideals. Partial summation gives $\sum_{N\mathfrak a\le x}\log N\mathfrak a=c_K x\log x+O_K(x)$. Factoring each ideal rewrites the same sum as $\sum_{m=N\mathfrak q^h\le x}(\log N\mathfrak q)I_K(x/m)$. Its total error is $O_K(\sqrt x\sum_{m\le x}(\log N\mathfrak q)/\sqrt m)=O_K(x)$ by $\Psi_K$. It follows that $\sum_{m\le x}(\log N\mathfrak q)/m=\log x+O_K(1)$. Substitution into $\log N(d_t)$ proves (3); the boundary and rounding errors cost $O_K(t)$.

Let $\ell$ generate $\prod_{N\mathfrak q^h\le k}\mathfrak q$. Then $\log|\ell|=O_K(k)$ and
$$
 B_t(a+\ell U)\in\mathcal O_K[U]\quad(0\le t\le k,\ a\in\mathcal O_K).
$$
In each term of the coefficient of $U^j$, removing $j$ linear factors loses at most $j$ occurrences of each congruence $a-v\in\mathfrak q^h$ at every counted level. The factor $\ell^j$ replaces these losses. All $\mathfrak p\mid p$ with $p>k$ have $v_{\mathfrak p}(\ell)=0$. Set $F_i=B_k^{\lfloor i/k\rfloor}B_{i\bmod k}$ for $0\le i<N$. Their degrees are $0,\ldots,N-1$, and each involves at most $S$ nonconstant factors.

## Global rank

Use the $R$ rows $(a,b,j)$ with $0\le j<S$ and the $W$ columns $(i,l)$, and form the integral matrix
$$
 \mathcal M_{(a,b,j),(i,l)}
       =s_l(P_{a,b})[U^j]F_i(a+\ell U). \tag{4}
$$
We show that it has column rank $W$ for all sufficiently large $Y$ at the fixed $S$. A nontrivial column dependence would give a nonzero section $F$ on $\mathbf P^1\times E$ of bidegree $(N-1,D)$ which vanishes to additive order at least $S$ at each $(a,P_{a,b})$ along the curve $Z=P_{a,b}$. Remove all vertical components $X=\mathrm{const}$, including infinity, of total degree $v$. Write their multiplicities at the finite sites as $m_a$. The residual section has bidegree $(N-1-v,D)$, with at most $D$ distinct irreducible divisor components, since each dominates $\mathbf P^1$.

There is a positive integer $e\le D^2+1$ for which the residual divisor and its translate by $(e,eP)$ have no common component. For any ordered pair of components, two distinct such matches would give an irreducible curve in $\mathbf G_a\times E$ stable under a nonzero multiple of $(1,P)$. The subgroup generated by such a multiple is Zariski dense. Indeed its closure has positive-dimensional projections on both factors; if its identity component had dimension one, its surjection to $E$ would have finite kernel and be an isogeny of algebraic groups, making that component proper, inconsistent with its nonconstant map to $\mathbf G_a$. Thus each ordered pair excludes at most one $e$.

The two residual divisors have intersection number $2D(N-1-v)$. For $a,a+e\in A$ and each $b$, both local equations at $(a,P_{a,b})$ vanish along $Z=P_{a,b}$ to order at least $\max(0,S-m_a-m_{a+e})$. The local intersection length is at least this order by quotienting by the equation of that smooth curve. The sites with distinct $b$ are distinct, and $|A\cap(A-e)|=L-O_{S,K,M}(\sqrt Y)$. The sum of the lower bounds is at least
$$
 B\bigl(S(L-O_{S,K,M}(\sqrt Y))-2v\bigr)>2D(N-1-v)
$$
for large $Y$, since $2DN\le2BLS/3$ and $D>B$. This contradiction proves the assertion. Fix a nonzero $W$-row minor $\Delta\in\mathcal O_K$.

## Divisibility and size of the same minor

Suppose (2) holds at $\mathfrak p$ for $Y<p\le2Y$. Partition $(a,b)$ by the value $u=a+\pi b\in\mathcal O_K$. Its two integral-basis coordinates belong to $[-(M+c_KB)\sqrt Y,(M+c_KB)\sqrt Y]$. Choose $M$ so large that for large $Y$ the number of groups is at most $2L$. In a group, $P_{a,b}=uP+b(1-\pi)P$ is independent of $(a,b)$ modulo $\mathfrak p^S$. The primitive homogeneous coordinate vectors of two such points therefore differ modulo $\mathfrak p^S$ by a single local unit factor. Their degree-$D/3$ monomial vectors also differ by a single unit factor.

Keep one site's $S$ rows in each group. For every other site, subtract a local integral linear combination of the representative jets. More explicitly, the Taylor translation through degree $S-1$ from $a'$ to $a$ uses coefficients $\binom{h}{j}((a-a')/\ell)^{h-j}$ for $j\le h<S$, together with the common projective scaling. Here $(a-a')/\ell$ is in $\mathfrak p$, the jets of all orders are integral, and the omitted terms for $h\ge S$ belong to $\mathfrak p^{S-j}$. The new row $j$ belongs to $\mathfrak p^{S-j}$ in every column. The row transformation is invertible over the local ring.

There are at most $2LS=R/32$ retained rows, and at most $R/16+O(R/S)$ rows with $S-j<S/16$. As $W/R\to 1/3$, every maximal minor after transformation is in $\mathfrak p^{cRS}$ with an absolute $c>0$, for all sufficiently large $S,Y$. Cauchy–Binet applied to the inverse transformation shows $v_{\mathfrak p}(\Delta)\ge cRS$. This divisibility holds simultaneously, with the same $\Delta$, at all deep primes in the dyadic interval.

For $|z|\le1$, $a\in A$, (3) bounds $\log|B_t(a+z)|$ above by $t(\tfrac12\log(Y/t)+O_{M,K}(1))$, since the roots lie in a disk of radius $O_K(\sqrt t)$. For $t\le k<Y$ this is $O_{M,K}(k(1+\log(Y/k)))$. Cauchy's estimate at radius $1$, followed by multiplying the $j$-th coefficient by $\ell^j$, bounds the additive entries of (4) by the exponential of $O_{M,K}(Sk(1+\log(Y/k)))$. The monomial entries add $O_{P,K,E,M}(DY)$ to the logarithm. Consequently
$$
 \log|N_{K/\mathbf Q}\Delta|
 \ll_{P,K,E,M}W\bigl(DY+Sk(1+\log(Y/k))+\log W\bigr).
$$
Combining this upper bound with $cRS\sum_{p\ {\rm deep}}\log p$ gives
$$
 \limsup_{Y\to\infty}Y^{-1}\sum_{p\ {\rm deep}}\log p
 \ll_{P,K,E,M} \frac{D}{S}+\frac{1+\log D}{D}.
$$
Here $k/Y\to 4M^2B/(3D)$ for each fixed $S$. Both terms tend to zero. Dyadic summation converts (1) to an upper natural prime-density bound tending to zero. A finite union proves the simultaneous assertion.

## Application range

For the ordinary $j=0$ curve $E_{17}$, each fixed Mordell–Weil point appearing in the logarithmic wedge of the rank-two enhanced regulator supplies such a factor. The proof controls its precision on prescribed split sets. A comparison with the entire original Selmer or Katz coefficient, including the remaining height or extension factors, is still needed to deduce finiteness for infinitely many primes. On the supersingular conductor-$37$ branch the prime is inert in the same CM field, whereas (2) and the collision count here use a split prime. The growing Heegner point $Y_\ell$ on the non-CM curve $389{\rm a}1$ likewise does not satisfy the fixed input of this theorem.


## 审校时固定的量词

先固定 \(K,E,P\)（或有限点列）以及候选正密度素数集；再取使最终密度损失小于该集密度的一个充分大整数 \(S\)，随后令区间参数 \(Y\to\infty\)。证明中的 \(D,N,k,R\) 依照正文选择，\(M\) 只依赖固定整基与 \(B=64\)，不随 \(S,Y,p\) 变化。由有限并可同时控制两个分裂素位及有限点列。最终保留下来的素数无穷且有正下密度，不能据此断言第一位非零。

研究稿：[固定 CM 椭圆对数深度](../notes/2026-12-07-bounded-depth-of-a-fixed-cm-elliptic-logarithm-at-split-primes.md)。
