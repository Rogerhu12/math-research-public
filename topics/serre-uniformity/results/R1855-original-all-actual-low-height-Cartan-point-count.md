# R1855：全实际非 CM 点在 $o(p\log p)$ 高度内的稀疏性

2026-12-04，Astra-serre-c6b3cebf-20261204。存在绝对常数 $c,C,p_0>0$，使每个素数 $p>p_0$、每个 $0\le H\le cp\log p$ 都满足
$$
 \boxed{\quad
 \#\{x\in X_{\rm ns}^+(p)(\mathbf Q):
       x\ \text{非尖且非 CM},\ h(J(x))\le H\}
       \le Cp\left(1+\frac{H}{\log p}\right).
 \quad}                                                         \tag{1}
$$
因此 $H=o(p\log p)$ 时，实际候选数为 $o(p^2)$。这里数的是所有粗有理点，涵盖全部原曲线和全部实际二次商域；不固定一条曲线或一份有限输入。它仍允许每个变化 $p$ 有一个有理孤点，不是 Serre 一致性证明。

## 1. 两个已有的真实算术下界

每个上述粗有理点确来自非 CM $E/\mathbf Q$ 的原 Cartan 标记。因为非 CM $j$ 有有理模型，且其几何自同构 $\{\pm1\}$ 已在正规化子中，所以有理粗标记就是该模型挠点上的 Galois 稳定 Cartan 结构；二次扭曲不改变这一性质。

R1837 的真实全支撑 $R$ 满足，对固定 $\epsilon=1/10$，
$$
                  p\le C_0 R^{3/5}.
$$
令 $R'=\prod_{q\mid R,\ q\ne p}q$。因为 $R$ 平方自由，
$$
 R'\ge R/p\ge C_1p^{2/3},\qquad
                       \log R'\ge\tfrac12\log p                 \tag{2}
$$
对所有充分大 $p$ 成立。这里实际 $p$ 处是否属于支撑都已保留，没有预先删除其导子影响。

R1838 对原单素数 Cartan 图及实际二次域的周期界给
$$
             p\le C_2(\max\{h_F(E),985\}+O(1)).
$$
已核的稳定 Faltings 高度比较 $h_F(E)\le h(J(E))/12+2.38$ 因而给：若所数集合非空，充分大 $p$ 必有
$$
                              H\ge c_1p.                       \tag{3}
$$
下文 (3) 只用于吸收格的 Euclidean 球体积损失，并未将一个依赖 $E$ 的界称为一致上界。

## 2. 可变消失阶的精确行数与小截面总量

令 $\mu=p(p-1)/2$，$D_0$ 是所有约化尖点和所有阶二、三粗椭圆点之和。沿 R1853，
$$
              e=\deg D_0=c_{\rm cusp}+e_2+e_3\ll p.
$$
取 $1\le s\le\eta p$，其中绝对 $\eta>0$ 足够小。设
$$
 L_s=J^*\mathcal O(\infty)(-sD_0),\qquad
 V_s=H^0(X,L_s),\qquad d=\dim V_s.
$$
此时 $\deg L_s=\mu-se\ge2g$，所以 $L_s$ 无基点，而且
$d=\mu-se+1-g\asymp p^2$。

使用 R1853 的同一个权十二整有理生成元系。切出 $V_s$ 的全部尖与 CM jet 条件矩阵，独立行数
$$
                            m\le es\ll ps.                     \tag{4}
$$
这比一律用 $m\le\mu$ 更精确。每个行系数是代数整数，所有共轭的 log house 不超过 $C(s+1)\log(2p)$。故任一最大子式的 log house 为
$$
          \log m!+Cm(s+1)\log(2p)\ll ps^2\log p.                 \tag{5}
$$
行空间有理，R1854 的本原 Plücker 论证给核格
$\Lambda_s=V_s\cap\mathbf Z^r$ 的
$$
                           \log\det\Lambda_s\ll ps^2\log p.
$$
此处从 Plücker sup-height 转 Euclidean covolume 的损失至多
$\tfrac12\log\binom rm\le Cm\log(2r)\ll ps\log p$，已在 (5) 内。

取逐次 Euclidean 极小所给的独立整截面 $f_1,\ldots,f_d$，令
$L_i=\log\lambda_i\ge0$，递增。Minkowski 第二定理的单位球体积损失不能在可变 $s$ 时略去；完整保留为
$$
                   \sum_{i=1}^dL_i
                         \ll(ps^2+p^2)\log p.                  \tag{6}
$$
该组截面张满 $V_s$。前 $j$ 项的公共基除子由 R1854 同一
Riemann–Roch/Clifford 证明有次数至多 $2(d-j)$。

## 3. 实际低点必落在受控公共零点集

对任一被数实际点，令 $i(x)$ 是第一个非零评价指标。R1853 的全部真实局部整除对任意所取的 $s$ 均成立，并由 (2) 的 $R'$ 得
$$
             s\log R'\le h(J(x))+L_{i(x)}+C_3\log p.             \tag{7}
$$
$C_3\log p$ 只来自固定整生成元的无穷界及至多 $r$ 项相加，与 $s$ 无关。$R'$ 中每个非中心势好素数由相应椭圆点消失支付，每个分母素数由 $p\mid v_q(b)$ 支付。没有仅对某一部分 $R'$ 使用 (7)。

取足够大的绝对 $A$，令
$$
                 s=\left\lceil A(1+H/\log p)\right\rceil .
$$
选择 (1) 中绝对 $c$ 足够小，使 $s\le\eta p$。由 (2)、(7)，$A$ 可使每个被数点都满足
$$
             L_{i(x)}\ge Y:=\frac{s}{4}\log p.                  \tag{8}
$$
同时 (6) 和 $d\asymp p^2$ 给
$$
               L_1\le C_4(s^2/p+1)\log p<Y.
$$
最后一严格不等式先以 $\eta$ 吸收 $s^2/p$，再以 $A$ 吸收常数一。故第一个满足 $L_j\ge Y$ 的指标 $j$ 至少为二。所有被数点都在前 $j-1$ 个非空截面的公共零除子内，所以
$$
 \begin{aligned}
 \#\{x:h(J(x))\le H\}
 &\le2(d-j+1)
 \le\frac{2\sum_iL_i}{Y}\\
 &\ll ps+\frac{p^2}{s}.                                        \tag{9}
 \end{aligned}
$$
若被数集合为空，(1) 直接成立。若非空，(3) 使
$s\gg p/\log p$；充分大 $p$ 时 $s^2\ge p$，因此 (9) 的第二项被第一项吸收，得到 (1)。

## 4. 主量词边界

(1) 对所有实际原曲线成立，没有用有限探针外推，也没有把基除子外的估计当作全部点估计。其绝对常数和阈值来自 R1837、R1838 以及上述统一整基构造。它证明在所列高度窗中，实际有理候选相对 $\mu\asymp p^2$ 的几何度越来越稀疏。

计数为 $O(p^2/\log p)$ 或 $o(p^2)$ 都不等于零。各变化素数只剩一个真实点的情形仍与 (1) 完全相容，且高度超出该窗的点另待控制。继续推进固定非零模函数、真实全局输入或对这些孤点的算术排除；不以本条作为课题完成。

来源：[R1837](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md)、[R1838](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md)、
[R1853](R1853-original-all-Cartan-levels-and-full-bad-support-height.md)、
[R1854](R1854-original-small-sections-base-divisors-and-total-height-budget.md)。
