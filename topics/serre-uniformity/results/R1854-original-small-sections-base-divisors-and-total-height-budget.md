# R1854：小截面的公共零点、全点高度改进与总超额预算

2026-12-04，Astra-serre-c6b3cebf-20261204。沿 R1851 的同一
$X=X_{\rm ns}^+(p)$、$J$、外型除子 $B$、$\mu,e,s$ 和
$L'=J^*\mathcal O(\infty)(-sB)$。写
$$
 D'=\deg L'=\mu-se\ge2g,\qquad
 d=h^0(X,L')=D'+1-g\asymp p^2 .
$$
对每个实际非 CM 非尖有理点 $x$，令
$$
 A_x=\sum_{\substack{q\ge5\\q\mid D_x}}
          v_q(J(x)-1728)\log q,\qquad h_x=h(J(x)),
$$
$D_x$ 是其原实际 Cartan 商域的判别式。不同点无需有同一个商域。

## 1. 逐次极小的小截面及确切例外除子

用 R1851 的 $r\le\mu+1$ 个整有理权十二生成元作为固定坐标，
$V=H^0(X,L')\subset\mathbf Q^r$，$\Lambda=V\cap\mathbf Z^r$。
切出 $V$ 的完整 CM jet 矩阵的最大子式都是代数整数，所有共轭的对数绝对值至多 $C\mu p\log p$。行空间在 $\mathbf Q$ 上，故其本原有理 Plücker 坐标的 log sup-height 也不超过该数：有限位不增射影高度，再以有理性化为互素整数坐标。核格饱和，互补 Plücker 坐标给 $\Lambda$ 的本原外积。其 Euclidean covolume 满足
$$
                       \log\det\Lambda\le C\mu p\log p.         \tag{1}
$$
从 sup 坐标转 Euclidean norm 的损失至多
$\tfrac12\log\binom rd=O(r)$，已吸收。

取 Euclidean 逐次极小 $\lambda_1\le\cdots\le\lambda_d$，选取同时实现它们的一组独立格向量，对应截面 $f_i=F_i'/\Delta$。它们是有理空间的基，不需先声称为格的整基。$\lambda_i\ge1$，Minkowski 第二定理和单位球体积给
$$
 \sum_{i=1}^d\log\lambda_i\le C p^3\log p,\qquad
 \log\lambda_1\le Cp\log p,\qquad
 \log\lambda_{d-k}\le\frac{Cp^3\log p}{k+1}.                      \tag{2}
$$
这里 $0\le k<d$；球体积的 $O(d\log d)$ 损失小于右边总界。

取前 $d-k$ 个截面，其相对于 $L'$ 的公共基除子记 $Z_k$。
$$
                            \deg Z_k\le2k.                     \tag{3}
$$
证明：$h^0(L'(-Z_k))\ge d-k$。若该线丛非特殊，Riemann–Roch 立即给
$\deg Z_k\le k$；若特殊，Clifford 给
$d-k\le(D'-\deg Z_k)/2+1$，故
$\deg Z_k\le2g-D'+2k\le2k$。这包括公共零点的全部重数，不只数不同点。

在 $x\notin Z_k$，某个所选截面不零，R1851 的完整局部整除及无穷界给
$$
                s A_x\le h_x+\frac{Cp^3\log p}{k+1}.            \tag{4}
$$
例如取 $k$ 与固定 $\delta d$ 同阶，在次数 $O(\delta p^2)$ 的明确例外除子外，
$\log D_x\le h_x/s+O_\delta(\log p)$。不把一个小截面说成处处非零。

## 2. 例外有理点的总高度与正确的消元方程

最短截面 $f_1$ 出现在上述每个截面组中。取恰为几何度 $\mu$ 的函数域范数
$$
               P(J)=\operatorname{Norm}_{\mathbf Q(X)/\mathbf Q(J)}f_1 .
$$
它是非零 $\mathbf Z[J]$ 多项式，次数至多 $\mu$。证明同 R1851 的整轨道引理，但此处只取这个度 $\mu$ 的范数；不以完整群的重复轨道范数放大次数。$B$ 的粗 $J$ 不分歧，故
$$
                 (J-1728)^{se}\mid P(J),\qquad
                 Q(J)=P(J)/(J-1728)^{se}\in\mathbf Z[J].
$$
$\deg Q\le\mu-se$。在复圆 $|J|=1$ 上可把每个标记放到一个紧的水平一基本域部分；所有共轭的 $f_1$ 由 (2) 有
$\log|f_1|\le Cp\log p$。于是其 Mahler measure 满足
$$
                         \log M(Q)\le C\mu p\log p.             \tag{5}
$$
实际有限非 CM 公共零点 $x\in Z_k(\mathbf Q)$ 的 $J(x)=a/b$ 给本原线性因子 $bJ-a$；其 Mahler 对数为 $h(J(x))$。同一个 $j$ 上多个点的零重数在函数域范数中相加，故
$$
 \sum_{\substack{x\in Z_k(\mathbf Q)\\J(x)\ {\rm finite},\
                      x\ {\rm nonCM}}}h(J(x))\le Cp^3\log p.    \tag{6}
$$
可按基除子重数计，(6) 仍成立。

若要精确列出整个公共零除子的 $J$-像，应取独立不定元 $U_i$ 并形成
$$
             \operatorname{Norm}\left(\sum_{i=1}^{d-k}U_i f_i\right)
                            \in\mathbf Z[\mathbf U,J].
$$
将它按 $\mathbf U$ 展开后，取全部 $J$ 系数多项式的 gcd，再除去强制
$(J-1728)^{se}$，即得 $J_*Z_k$ 的有限部分，保推前重数。原因是在给定 $J_0$ 上，该乘积恒为零恰当至少有同一个几何点使所有 $f_i$ 为零；泛线性组合的阶是这些阶的最小值。不能改成各个单独范数的 gcd，那会把同一 $j$ 纤维上不同点的分别零值误当公共零点。

## 3. 首个非零 Serre 导数支付所有例外点

下面给对每一个实际点有效、没有例外除子的改进。取整数
$0\le k\le s/2$，选前 $d-k$ 个小截面。因 $x$ 非 CM 非尖，在 $x$ 不含强制 $B$ 或粗稳定群；(3) 使其中某个 $F$ 在上半平面参数的首个非零导数阶
$$
                           n\le2k.
$$
逐步使用正确权数的 Serre 导数，令
$$
          G=(12p\mathcal D)^nF,\quad w=12+2n,\quad
          u=G^{12}/\Delta^w.
$$
普通与 Serre 导数三角关系使 $G(x)\ne0$。$u$ 是权零有理函数，全部标记的尖展开整，相对 $J$ 的极阶至多 $w$。因此全轨道首一式严格给
$$
                          b^w u(x)\in\mathbf Z\setminus\{0\}.
$$
这里导数增加了权，不能继续用 $b$ 作唯一分母。

在每个外型 $B$ 点，$F$ 的上半平面零阶至少 $2s$，每次 Serre 导数最多降一阶。于是 $u$ 的粗零阶至少
$6(2s-n)=12s-6n$。R1851 的同一个 $W[[z]]$ 正规整性论证将其传给每个实际分歧位，得
$$
                  v_q(b^w u(x))
                       \ge(12s-6n)v_q(j-1728).
$$
在标准基本域，以固定小圆盘逐层 Cauchy，$\operatorname{Im}\tau$ 始终至少
$1/2$，而 $n\le s=O(p)$，故
$$
          \log|G|\le\log\lambda_{d-k}+C(n+1)\log p .
$$
再用 $\Delta^{-1}$ 的水平一界、对非零整数取绝对值并除十二，得到
$$
 (s-n/2)A_x
     \le(1+n/6)h_x+\log\lambda_{d-k}+C(n+1)\log p.
$$
因此
$$
 \boxed{\quad
 (s-k)A_x
  \le(1+k/3)h_x+
      C\left\{\frac{p^3\log p}{k+1}+(k+1)\log p\right\}.
 \quad}                                                         \tag{7}
$$

令 $k+1$ 与
$$
 \min\left(s/2+1,\
          \max\left(1,\sqrt{\frac{p^3\log p}{h_x+\log p}}\right)\right)
$$
同阶，整数端点分别处理。因 $s\asymp p$，得对所有实际点的
$$
 \boxed{\qquad
       \log D_x\ll\frac{h_x}{p}
                 +\sqrt{p\,h_x\log p}+p\log p .
 \qquad}                                                        \tag{8}
$$
若截在 $k=0$，由旧界及 $h_x/p$ 吸收多出的项；
若截在 $s/2$，$h_x+\log p\ll p\log p$，所得误差为
$O(p\log p)$；其余情形为两项平衡。$q=2,3$ 仍仅加 $\log24$。
可将 (8) 与 R1851 的 $h_x/p+p^2\log p$ 取小者。它没有略去孤立公共零点，但也仍有随 $p$ 增长的误差。

## 4. 所有真实有理点共用一个超额预算

固定 $p$，仍取 §1 的逐次极小基，写
$L_i=\log\lambda_i$，并对所有实际非 CM 非尖有理点定义
$i(x)$ 为第一个使 $f_{i(x)}(x)\ne0$ 的指标。无基点性保证存在。
逐点评价给
$$
                  sA_x-h_x\le L_{i(x)}+C_0\log p.               \tag{9}
$$
前 $j$ 个截面的共同基除子次数至多 $2(d-j)$，所以
$$
              \#\{x:i(x)>j\}\le2(d-j),\qquad1\le j<d.          \tag{10}
$$
该计数在几何点中已成立，无需固定曲线的有理点有限性定理。

因为 $L_1\le C_1p\log p$，所有严格正超额点都在一个有限公共零点集内。离散分部求和严格给
$$
 \begin{aligned}
 \sum_x(L_{i(x)}-L_1)_+
 &=\sum_{j=1}^{d-1}(L_{j+1}-L_j)\#\{x:i(x)>j\}\\
 &\le2\sum_{j=1}^{d-1}(d-j)(L_{j+1}-L_j)\\
 &=2\sum_{i=1}^d(L_i-L_1)\le Cp^3\log p.
 \end{aligned}
$$
故有真正覆盖所有实际点的总预算
$$
 \boxed{\quad
 \sum_{\substack{x\in X(\mathbf Q)\\x\ {\rm nonCM,\ noncusp}}}
       (sA_x-h_x-C_2p\log p)_+\le C_3p^3\log p.
 \quad}                                                         \tag{11}
$$
$\log D_x\le A_x+\log24$，把 $s\log24$ 并入阈值后，(11) 中也可用
$s\log D_x$。对任意 $Y>0$，超额超过 $Y$ 的实际点数因此至多
$C_3p^3\log p/Y$。不同 $x$ 的 $K_x$ 可全部变化，亦无额外
$\log p$ 损失。

(6)、(8)、(11) 分别控制公共零点的总高度、每个点的判别式、全族的正超额总量。它们仍允许每个变化 $p$ 有一个真实孤点，不构成绝对 Serre 一致性证明。后继须以实际全 $R$ 的下界与可变消失阶相接，或给出指定孤点不能出现的额外算术约束。

来源：[R1851](R1851-original-full-Cartan-discriminant-and-outer-elliptic-divisor-height.md) 的全部原整模型和 CM jet；
[R1853](R1853-original-all-Cartan-levels-and-full-bad-support-height.md) 的全坏支撑版本。
这里的格界由本原 Plücker 坐标及 Minkowski 第二定理直接证明，不假设任意系数域次数的高度界。
