# R1229：原实际 CM 核的全局 Cartier 原函数及准确 Frobenius 交叉 trace

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；global_route / root。

**已证明，保持原 $p\equiv11\pmod{12}$、$p>37$ 行。** 本篇对 R1223 已实际识别的 CM Lie 核，构造一个唯一、次数有界的原 Igusa 曲线全局原函数。由此将原 actual CM cross-Gram 化成同一 Frobenius 轨道上的无分母多项式 trace。还给出指定 CM-profile 核输入 $T_\star$ 的全素数闭式，以及原实际 $Q_{\mathcal H}$ 与同一中心 Cartier 算子的准确字典。

本文不预设 CM 自配对为单位，不由有限素数读数推出全素数非零。R1224 的完整 MW 消灭已可消费；这里继续处理同一原法向与原 CM Abel profile 的实际评价。

## 1. 原曲线、归一与两个实际输入

保持 R1204、R1214、R1220–R1223 的
$$
p=12g-1=6n+5>37,\qquad n=2g-1,\qquad
m=3n+2=\frac{p-1}{2}.
\tag{1229.1}
$$
特别 $n$ 是奇数。置
$$
B=b^3,\quad r=1-B,\quad A(b)=bQ(B),\quad Q_0=\binom mn,
$$
$$
Q(B)=Q_0\sum_{j=0}^{n}
\frac{\binom nj^2}{\binom{2n+2+j}{j}}B^j,\qquad
Q_n=1,\qquad Q(1)=-Q_0.
\tag{1229.2}
$$
原中心曲线 $I$ 是
$$
u^m=h(b)=r^{n+1}A(b)
\tag{1229.3}
$$
的光滑射影正规化。$A$ 有 $m-1=3n+1$ 个简单根，均在 $\mathbf F_{p^2}$，它们与 $r=0$ 不相交。自然 deck 作用是
$\delta^*b=\zeta^2b,\ \delta^*u=\zeta u$。所有系数仍是原 $\mathbf F_p$ 系数，不换 $A$ 的 leading 或节点标度。

原算子是
$$
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b,\qquad
\mathscr DA=0.
\tag{1229.4}
$$
在正高 PS 输入 $T\in k[B]_{\le n}$ 上，
$$
\mathscr D(B^j)
=b\left(3j(3j-1)B^{j-1}-9(j+\tfrac12)^2B^j\right).
\tag{1229.5}
$$
显示对角全部为单位。因此存在唯一 $T_A,T_\star\in\mathbf F_p[B]_{\le n}$ 使
$$
\mathscr DT_A=A,\qquad
\mathscr DT_\star=S_+:=b(B-1)^n=-br^n.
\tag{1229.6}
$$
R1223 已证明 $v_{T_A}$ 是同一个实际模型的 CM Lie 核向量。原完整 CM profile 核 $S_+$ 的 actual return 输入为 $T_+=-T_\star/(3\gamma^2)$；该缩放始终保留。

## 2. 同一 high-PS 微分的完整 Cartier 矩阵

对任意 $T\in k[b]_{\le m-2}$，记
$$
\beta_T=\frac{uT}{rA}\,db.
\tag{1229.7}
$$
它是原中心的全纯微分。其在 SS、CM、无穷点的阶分别由 R1204 (1204.3) / R1214 (1214.2) 的原 divisor 直接给出。这些微分恰是 $u\mapsto\epsilon u$ 的 $\epsilon$-角色全纯空间。

因为 $p=2m+1$，$u^p=uh^2$。故原函数域内准确有
$$
\beta_T
=\left(\frac{u}{rA}\right)^p
T\,r^{4n+2}A^{p-3}\,db.
\tag{1229.8}
$$
ordinary Cartier 算子满足 $\mathcal C(f^p\omega)=f\mathcal C(\omega)$，于是
$$
\boxed{\quad
\mathcal C\beta_T=\frac{u\,C_T(b)}{rA}\,db,\qquad
C_T(b)=\sum_{j\ge0}
\left([b^{pj+p-1}]\,T r^{4n+2}A^{p-3}\right)^{1/p}b^j.
\quad}
\tag{1229.9}
$$
原分子的次数至多
$$
(m-2)+3(4n+2)+(m-1)(p-3)=pm-2,
$$
所以 $\deg C_T\le m-2$。这是完整 Cartier 矩阵，不只某个局部首项。一般系数上它是 $p^{-1}$-半线性的。

同一结论也可从全纯性和 $\mu_m$ 角色看出：$m\mid p-1$，故 Cartier 保持该 $u$ 角色；这个角色的全部全纯微分正由 (1229.7) 给出。该角色与 $\delta$ 角色不同，不能因 $\delta$ 的三次根在 $\mathbf F_{p^2}$ 中便省去 Cartier 半线性。

原 SS 参数的局部读数仍须保留。设
$$
\mathfrak B_s=2r_s^{n+2}A'_s,\qquad
\tau_s=\mathfrak B_s^2,\qquad
\mathfrak B_s^2\in\mathbf F_p^\times.
\tag{1229.10}
$$
R1204 (1204.19) 的 $[W_s^{p-1}]$ 系数和 $\beta_U$ 的首系数
$m\tau_sU(s)/(r_sA'_s)$，给
$$
\boxed{\quad
C_T(s)=
\frac{2r_sA'_s}{\mathfrak B_s^2}
\frac{(\mathscr DT(s))^{1/p}}{(A'_s)^{1/p}}.
\quad}
\tag{1229.11}
$$
这里使用 $m=-1/2$ 于 $\mathbf F_p$ 以及
$\mathfrak B_s^2=4r_s^{2n+4}(A'_s)^2$，没有任设节点单位为一。全部 $s$ 的评价锁定 (1229.9)，因为 $\deg C_T\le m-2<\deg A$。

## 3. 实际 CM 输入的 Cartier 消失

将 (1229.6) 代入 (1229.11)，全部 $A(s)=0$ 上均有 $C_{T_A}(s)=0$。由完整次数界，
$$
\boxed{\qquad \mathcal C\beta_{T_A}=0.\qquad}
\tag{1229.12}
$$
这不是只在 SS 节点杀掉一个 leading 项：Cartier 像本身已是次数小于 $A$ 的全局 high-PS 微分。

函数域 Cartier 判据在此可直接有限证明。$b$ 是 $K=\mathbf F_p(I)$ 的 separating 参数，$K/K^p$ 的基为 $1,b,\ldots,b^{p-1}$。将 $\beta_{T_A}$ 唯一写为
$$
\sum_{i=0}^{p-1}f_i^p b^i\,db.
$$
(1229.12) 迫 $f_{p-1}=0$，因而
$$
\sum_{i=0}^{p-2}\frac{f_i^p b^{i+1}}{i+1}
$$
就是定义在同一 $\mathbf F_p$ 函数域内的有理原函数。全部显示分母为 $p$ 单位。

## 4. 去有限极、全部无穷点与唯一次数界

从上一节的有理原函数 $f$ 出发。因 $df$ 在每一个有限几何点正则，$f$ 的负 Laurent 项只有 $p$ 倍指数。因此其有限 principal parts 分别是某些 principal parts 的 $p$ 次幂。

这些数据只涉及有限多个点。取包含全部无穷点的有效 divisor $D_\infty$。Riemann–Roch 的 principal-parts 正合列，在允许足够大 $N D_\infty$ 后满射，故存在一个全局有理函数 $g$，匹配这些 $p$ 次根 principal parts，且除原有限点外只许在无穷点产生极。减去 $g^p$ 后，$f$ 在所有有限点正则，仍有同一个 $df$。原有限数据的全部共轭一并加入，Riemann–Roch 的满射线性系统可在 $\mathbf F_p$ 上求解；不需任选单点后扩大常数域。

再按 $\mu_m\subset\mathbf F_p^\times$ 的 $u$ 角色平均。其阶为 $p$ 单位，平均保持有限正则性和原导数，所得函数必为 $uH(b)$。在 SS 分歧点，$u$ 阶为一而 $b-s$ 阶为 $m$；在 CM 点，$u$ 阶为 $n+1$ 而 $b-\xi$ 阶为 $m$，且 $n+1<m$。这些阶数迫 $H$ 不能在任一有限 $b$ 处有极，故 $H\in\mathbf F_p[b]$。

必须逐一保留原曲线的无穷点。$\deg h=2m=p-1$ 且 leading 为一，正规化上有 $m$ 个几何无穷点；$b$ 在每一点均为一阶极，而
$$
u=\epsilon b^2(1+O(b^{-1})),\qquad \epsilon^m=1.
\tag{1229.13}
$$
所以非零 $H$ 的次数若为 $d$，$d(uH)$ 的最高项在每一个无穷点都是同一非零系数乘 $(d+2)\epsilon b^{d+1}db$。全纯性迫
$$
d+2\equiv0\pmod p.
\tag{1229.14}
$$

本角色的有限正则 $p$ 次幂也可完全确定。若 $uH=g^p$，则 $g$ 在有限点正则；因 $p\equiv1\pmod m$，它仍是 $u$ 角色，故 $g=uK(b)$、$K\in\mathbf F_p[b]$。于是
$$
\boxed{\quad
\ker\bigl(H\mapsto d(uH)\bigr)
=h^2\,\mathbf F_p[b^p]
=r^{2n+2}A^2\,\mathbf F_p[b^p].
\quad}
\tag{1229.15}
$$
非零最小次数为 $2p-2$。

若 $d\ge2p-2$，(1229.14) 使 $d=2p-2+pj$，$j\ge0$。减去适当常数倍 $(ub^j)^p$，可以同时在全部无穷点消去最高项：$\epsilon^p=\epsilon$，故一次首系数选择在 (1229.13) 的所有分支都正确。继续降次得到 $\deg H<2p-2$；原导数非零，(1229.14) 再迫 $\deg_bH=p-2$。(1229.15) 同时证明此次数范围内的唯一性。

自然 $\delta$ 对 $\beta_{T_A}$ 的角色是 $\zeta$。对唯一原函数应用 $\delta$，其差仍是次数小于 $2p-2$ 的上述 $p$ 次幂，故差为零。于是 $H(\zeta^2b)=H(b)$。最终得到唯一
$$
\boxed{\quad
H_A\in\mathbf F_p[B],\qquad
\deg_BH_A=2n+1,\qquad
d(uH_A)=\frac{uT_A}{rA}\,db.
\quad}
\tag{1229.16}
$$
系数下降由唯一性锁定；没有待选常数或 CM 根相位。

## 5. 可逐系数读取的原函数方程

由 (1229.3) 直接求导，
$$
\frac{du}{u}=\left(\frac{b^2}{r}-2\frac{A'}A\right)db.
$$
故 (1229.16) 等价于整多项式身份
$$
\boxed{\quad
rA H_A'+(b^2A-2rA')H_A=T_A.
\quad}
\tag{1229.17}
$$
在 $B$ 坐标中是
$$
3BrQ\,\partial_BH_A+
\big((3B-2)Q-6BrQ'\big)H_A=T_A.
\tag{1229.18}
$$
这是 $\deg_BH_A\le2n+1$ 上的唯一可解过定线性系统，可独立于任何 SS 数值和求解；剩余所有系数方程是实际校验。在每个 SS 点，
$$
\boxed{\qquad H_A(s)=\frac{mT_A(s)}{r_sA'_s}.\qquad}
\tag{1229.19}
$$
号来自 $-2r_sA'_sH_A(s)=T_A(s)$ 和 $m=-1/2$，不能另改。

## 6. 同一实际 Gram 的无分母 Frobenius trace

保持 R1223 的同一 actual Lie 向量和 Gram：
$$
v_T=-m\sum_{A(s)=0}\frac{T(s)}{r_sA'_s}e_{s^p},\qquad
\mathscr B_{\mathcal H}(e_s,e_t)
=\frac{3\gamma^2\mathfrak B_s^2}{2}\mathbf1_{t=s^p}.
\tag{1229.20}
$$
对任意 $T\in\mathbf F_p[B]_{\le n}$ 定义
$$
F_T=r^{2n+3}(AT'-TA').
\tag{1229.21}
$$
原 Picard–Fuchs 方程给
$$
\boxed{\qquad F_T'=r^{2n+2}A\,\mathscr DT.\qquad}
\tag{1229.22}
$$
确实 $-3(2n+3)=-4$ 于 $\mathbf F_p$，导数的交叉项正为
$-4b^2(AT'-TA')$。$F_T$ 是 $B$ 多项式，$\deg_bF_T\le2p-1$。

原实际交叉配对先是
$$
\frac{\mathscr B_{\mathcal H}(v_T,v_{T_A})}{\gamma^2}
=\frac{3m^2}{2}\sum_{A(s)=0}
\frac{\mathfrak B_s^2T(s)T_A(s^p)}
{r_sA'_s\,r_{s^p}A'_{s^p}}.
\tag{1229.23}
$$
用 (1229.19)、$\mathfrak B_s^2=4r_s^{2n+4}(A'_s)^2$ 和
$F_T(s)=-r_s^{2n+3}T(s)A'_s$，得到同源等号
$$
\boxed{\quad
\frac{\mathscr B_{\mathcal H}(v_T,v_{T_A})}{\gamma^2}
=-6m\sum_{A(s)=0}F_T(s)H_A(s^p).
\quad}
\tag{1229.24}
$$
没有对外部 $T$ 系数再施一次 $\sigma$，也没有将这一轨道改成两个独立 trace。两边均在 $\mathbf F_p$，因为原系数和 SS 集在 Frobenius 下稳定。右边完整乘积满足
$$
\deg_b(F_TH_A^p)\le(2p-1)+p(p-2)=p^2-1.
\tag{1229.25}
$$
取 $T=T_A$ 给同一实际 CM 自配对，但不声称其为单位。取 $T=T_\star$ 后，actual $S_+$ 输入的交叉值是 (1229.24) 的 $-1/3$ 倍，$\gamma^2$ 已按 $T_+$ 的原定义消去。

## 7. 指定 $T_\star$ 的闭式及更强 CM 消失

置
$$
h_j=\frac{(1/2)_j^2}{(4/3)_j\,j!}
=\frac{\binom mj^2}{\binom{2n+2+j}{j}}\in\mathbf F_p^\times
\quad(0\le j\le n).
$$
在 $r=1-B$ 中，$\mathscr D/9b$ 是
$$
r(1-r)\partial_r^2+(\tfrac43-2r)\partial_r-\tfrac14.
$$
相邻系数递推给
$$
\mathscr D\left(\sum_{j=0}^nh_jr^j\right)
=-9(n+\tfrac12)^2h_n\,b r^n.
$$
而 $9(n+1/2)^2=1$、$h_n=Q_0$，所以
$$
\boxed{\quad
T_\star(B)=Q_0^{-1}\sum_{j=0}^n
\frac{\binom mj^2}{\binom{2n+2+j}{j}}(1-B)^j,
\qquad T_\star(1)=Q_0^{-1}.
\quad}
\tag{1229.26}
$$
这是原三角反解的同一个 $T_\star$，不是另选局部周期。

全正规周期在所需有限范围亦可由原 $A$ 写出：
$$
F_0(r)=Q_0^{-1}(1-r)^{2n+2}Q(r).
\tag{1229.27}
$$
它等于 $b^pA(b)/A(1)$，故满足同一齐次方程；在 $r=0$ 值为一，而到次数 $m$ 的递推分母均为单位。因此其 $r^j$ 系数为上述 $h_j$，特别 $T_\star=Q_0^{-1}[F_0]_{\le n}$。这只用于所示正规 jet，不将单槽任意 framing 设为零。

对本输入，(1229.22) 进一步成为 $3\partial_BF_{T_\star}=-r^mQ(B)$。
写 $Q(1-r)=\sum_{j=0}^nq_j^{\,r}r^j$，准确有
$$
\boxed{\quad
F_{T_\star}
=r^{m+1}\sum_{j=0}^n
\frac{q_j^{\,r}}{3(m+j+1)}r^j.
\quad}
\tag{1229.28}
$$
$\partial_B=-\partial_r$，所以显示号为正；所有 $m+j+1$ 在
$1,\ldots,p-1$ 内。两边次数至多 $4n+3<p$，导数相等只差常数；
它们在 $r=0$ 都为零，常数亦零。实际 CM 因子已提高到 $r^{m+1}$。
本篇不据 $(r^{m+1})^2=r^{p+1}$ 任意删去平方相位。

## 8. 原实际 $Q_{\mathcal H}$ 与 Cartier 的新模型字典

本节消费 R1223 的实际 first-PD 矩阵，不重造已登记的
Hecke/$Q$ 交替族。本节只取 R1223 的同一个 new 输入
$T\in\mathbf F_p[B]_{\le n}\oplus b^2\mathbf F_p[B]_{\le n-1}$；
R1223 (1223.20) 给
$$
Q_{\mathcal H}v_T=-2m\sum_s
\frac{\mathscr DT(s)}{\mathfrak B_s^2A'_s}e_s.
$$
(1229.11) 在这些系数上则成为
$$
C_T(s)=\frac{2r_sA'_s\,\mathscr DT(s^p)}
{\mathfrak B_s^2A'_{s^p}}.
$$
在 $v_{C_T}$ 中重标 $s\mapsto s^p$，并用
$\mathfrak B_{s^p}^2=\mathfrak B_s^2$，得到
$$
\boxed{\qquad Q_{\mathcal H}v_T=v_{C_T}.\qquad}
\tag{1229.29}
$$
这是实际 Lie 算子和原中心 Cartier 的同源识别，不是有限矩阵同谱类比。
所有 high-PS 系数次数小于 $\deg A$，故没有“只在 SS 相等、尚差 $A$”
的问题；该 $A$ 歧义属于返回的首中心 $S$，不属于这里的输入 $T$。

若系数扩到 $k=\mathbf F_{p^2}$，记 $\sigma_{\rm coeff}$ 只对 $T$ 系数施 $a\mapsto a^p$，则准确式是
$$
Q_{\mathcal H}v_T=v_{C_{\sigma_{\rm coeff}T}}.
\tag{1229.30}
$$
所以 $Q_{\mathcal H}$ 的 $k$-线性与 Cartier 半线性并不冲突。
特别对本文指定的 $\mathbf F_p$ 输入，
$Q_{\mathcal H}^2v_{T_\star}=v_{C_{C_{T_\star}}}$。

### 8.1. 同一矩阵的两个原 B 坐标块

对 $\mathbf F_p$ 系数置
$$
K_0(B)=(1-B)^{4n+2}Q(B)^{p-3}.
$$
由 (1229.9) 的同一分子，正输入 $P(B)$ 与负输入 $b^2P(B)$ 分别给
$$
\boxed{\quad
C_{P(B)}=b^2\sum_{l=0}^{n-1}
 [B^{pl+4n+4}]\bigl(P(B)K_0(B)\bigr)B^l,
\quad}
\tag{1229.31}
$$
$$
\boxed{\quad
C_{b^2P(B)}=\sum_{l=0}^{n}
 [B^{pl}]\bigl(P(B)K_0(B)\bigr)B^l.
\quad}
\tag{1229.32}
$$
第一式 $\deg P\le n$，第二式 $\deg P\le n-1$。
确实，第一分子有外部 $b^{p-3}$，Cartier 所选指数满足
$p-3+3k=pj+p-1$，即 $3k=pj+2$；因 $p\equiv2\pmod3$，
恰有 $j=3l+2$、$k=pl+4n+4$。第二分子有外部 $b^{p-1}$，
故 $3k=pj$，恰有 $j=3l$、$k=pl$。全部求和界来自已付的
$\deg C_T\le m-2$。这没有删除一个 $A$ 系数，也没有换用另一个有限矩阵。
一般 $k$ 系数仍按 (1229.30) 先施 coefficient Frobenius，再读半线性 Cartier。

## 9. 已付范围与后继判据

(1229.16)–(1229.24) 给任意本支素数上的唯一原函数和准确 actual CM
交叉 trace；(1229.26)、(1229.28) 进一步闭式化指定输入。
它们没有证明 (1229.24) 在 $T_\star$ 上恒非零。

(1229.29) 把后继 $Q_{\mathcal H}^2v_{T_\star}\notin k v_{T_\star}$
变成同一原 high-PS Cartier 的指定向量问题，但不提前宣称该非本征结论。
R1063 已登记的交替族在新实际模型上的 MW 消灭按 R1224 消费，
不将这段既有线性代数另立新结论。

固定 $59,71,83$ 的新 actual Gram 探针仅核对两种实现及方向，
真实公开 Actions 回执另行登记。本篇为纸面推导，没有本地数学执行，
没有扩展旧有限窗口。Serre 主目标仍 OPEN。

## 来源与核验范围

- R1204 (1204.2)、(1204.15)–(1204.20)：同一中心、真实局部 Cartier、
  完整 Hasse 方程及原节点标度。
- R1214 §§1、6–8：正 high-PS 全空间、实际返回的 $A$ 系数、
  $S_+$ 与同原完整 CM profile。
- R1220、R1223：同一实际 one-$p$ 模型、主拟极化、Lie 基、
  $q_s=3\gamma^2\mathfrak B_s^2$、Frobenius 指标和原 CM 核。
- R1201/R1204 的原 Jacobi 归一：$Q_0$、$Q(1)=-Q_0$ 和 (1229.4)；
  不用旧完整 $V$ 的未修正节点推论。
- §3 以原函数域的 $p$-基自证 Cartier 原函数；§4 用原正规化曲线的
  principal parts 与全部无穷点支付去极与唯一性。

o2_high_coefficient 独立纸核 (1229.19)、(1229.22)、(1229.24) 的显示尺度、
负号和 $s^p$，并核 (1229.8)–(1229.9)、(1229.29)–(1229.30) 的
实际矩阵/半线性字典。该窄核不扩大为未声明的全素数单位。
