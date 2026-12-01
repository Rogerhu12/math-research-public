# Many complete original Heegner circles at one study prime

**已证明。** 有绝对常数 $\delta>0$，使无穷多个素数 $p$ 同时拥有至少 $p^\delta$ 个不同辅助素数 $q$，在每个相应的 $K=\mathbf Q(\sqrt{-7})$ 真 $p$ 次环类域中，原曲线 $E_{137}$ 上全属、全 Hall、双取向迹的残轨长度均至少 $(p+1)/2$。在这些域的同一合成域中，不同残轨间所有线性关系都在各自的一维不变子空间；这些子空间来自已确定的正号 usual 二项导数。

Use the positive-density family from [the complete Hall trace](R1082-a-long-residual-orbit-for-the-complete-hall-trace-on-the-original-elliptic-curve.md) after the further zero-density deletion in [the first surviving binomial derivative](R1082-the-first-surviving-original-hall-binomial-is-positive-usual-and-strict-at-q.md). Thus for all sufficiently large $x$ there are at least $c x/\log x$ distinct $q\le x$ inert in $K$ and $\mathbf Q(i)$, with $p\mid q+1$ and $p>x^{0.67}$, and all the asserted point and local conclusions. For such $q$ the prime $p$ is unique. Write $h=(q+1)/p$.

## Sieve out the short cofactors

Uniformly for $0<\epsilon\le1/10$, the number of those pairs with $h\le x^\epsilon$ is at most
$$
 C\,\epsilon\,\frac{x}{\log x}+O\left(\frac{x}{\log^2x}\right),
 \tag{1}
$$
with an absolute $C$. For a given $h$ apply the upper-bound sieve to the linear forms $n$ and $hn-1$ on $n\le Y=(x+1)/h$. Sift by primes $l\le Y^{1/3}$; the actual prime values counted here exceed this cutoff since $p>x^{0.67}$ and $q\ge p-1$. For $l>2$, two residue classes are forbidden unless $l\mid h$, when there is just one. The prime $2$ causes at most an absolute factor (the admissible $h$ are even). The uniform Brun upper bound and Mertens' estimate give
$$
 \ll \frac{Y}{\log^2Y}\exp\left(\sum_{l\mid h}\frac1l\right).
$$
For a precise version allowing arbitrary at most two forbidden residue classes at each prime and with a uniform implied constant, take Pollack, Theorem 1.1, Remark (iii), with no forbidden classes above the cutoff. [*Nonnegative multiplicative functions on sifted sets*, pp. 1–2](https://www.pollack-math.net/brunmultiplicative4.pdf).
The exponential factor is $\prod_{l\mid h}(1+O(1/l))$. Expanding a fixed positive multiplicative majorant by squarefree divisors shows that its sum with weight $1/h$ over $h\le H$ is $O(1+\log H)$, since $\prod_l(1+O(1/l^2))$ converges. Summing and using $\log Y\ge (1-\epsilon)\log x+O(1)$ proves (1).

Choose a fixed $\epsilon>0$ sufficiently small compared with $c/C$. At least $c x/(2\log x)$ pairs still remain, with $h>x^\epsilon$ and hence $p\le 2x^{1-\epsilon}$. For a given $p$ let $n_x(p)$ be the number of its retained $q$. The total contribution of all $p$ with $n_x(p)<x^{\epsilon/2}$ is $O(x^{1-\epsilon/2})=o(x/\log x)$, even when counting every integer $p\le2x^{1-\epsilon}$. Thus, for arbitrarily large $x$, there are study primes $p>x^{0.67}$ with at least $p^{\epsilon/2}$ different good $q$. In fact the number of these study primes is $\gg x^{0.67}/\log x$ since each contributes at most $(x+1)/p$. This selection uses no Chebotarev conditions whose fields vary with $p$.

## The integral points in the compositum

Fix one such $p$ and let $q_i$ be all of its $d=n_x(p)$ retained primes. The degree-$p$ field $L_i/K$ from conductor $q_i$ is totally ramified at the unique prime over $q_i$ and unramified at all other finite primes. Therefore $U=\prod_iL_i$ has $\operatorname{Gal}(U/K)=\prod_i G_i$, $G_i=\langle s_i\rangle\simeq C_p$: a linear dependence of the corresponding degree-$p$ characters would restrict to a nontrivial single character at any ramified prime of a nonzero coefficient. In particular the $i$th inertia factor acts trivially on every other $L_j$. For all sufficiently large $p$ there is no $E_{137}[p]$ over $U$, by the same CM scalar argument as for $L_i$: the residual Cartan over $K(i)$ has order prime to $p$ and nontrivial scalar image, whereas $U(i)/K(i)$ has $p$-power degree. Hence all maps $E_{137}(L_i)/p\to E_{137}(U)/p$ are injective by descent of $p$-division points.

Let $S_i$ denote the complete signed trace and put $V_i=\mathbf F_p[G_i]S_i$ in this common group of actual points modulo $p$. Its dimension is $\ell_i\ge(p+1)/2$, and it is a single cyclic block $\mathbf F_p[s_i-1]/(s_i-1)^{\ell_i}$. Let $y_i$ be the nonzero positive usual class over $K$ obtained from its first surviving binomial derivative. In the common Kummer cohomology over $U$, its restriction spans the invariant line $V_i^{G_i}$. There is no loss of such a line on restriction since $E_{137}(U)[p]=0$. Given any relation $\sum_i v_i=0$, with $v_i\in V_i$, apply $s_j-1$ to isolate $(s_j-1)v_j$. Thus each $v_j$ lies on its invariant line. Conversely dependencies between these lines are exactly the dependencies of the $y_i$ over $K$, by the same restriction injectivity. This proves the exact dimension formula
$$
 \dim_{\mathbf F_p}\sum_i V_i
     =\sum_i(\ell_i-1)+
          \dim_{\mathbf F_p}\langle y_1,\ldots,y_d\rangle .
$$
Over $\mathbf Q$ the corresponding original point orbits are distinct norm-zero representations of individual factors and their sum is direct, of dimension $d(p-1)$. Neither datum gives independence of the base-field classes $y_i$. Their individual strictness at $q_i$ has already been proved; no off-diagonal localization is being prescribed here.