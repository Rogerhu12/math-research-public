# 同一完整图的切向法线界：收紧 R99 的支撑与曲率传递

**可信度：已证明的条件估计；新增纯有理实现及一次独立点 jet 代数核验已经实际返回。** 本条不需要比 [R99](../results/R99-linear-time-complete-embedding-curvature-and-reach.md) 更多的真实场常数，也不改变实际场或其目标度量。新增内容是从新法线方程直接控制其原切平面分量，替代 R99 在曲率项中使用整个法线差的较宽界，并用位置的法向/切向分解收紧正支撑传递。

这不是已付新场的全域证书。真正同源、同 $g$ 的完整 metric、几何、空间 Hessian 和时间常数仍须实际取得；没有采用旧 $q=.06$ 或旧低 $\lambda$ 原型的数字。

## 1. 完整场、度量和两阶坐标合同

沿用 R99 的假设。$M$ 是已付全部公共两阶接缝的定向闭 $C^2$ 球面，$g$ 是同一个固定正定度量，所有映射使用同一时间无关的 atlas。基础场 $Y_t$ 的外向法线为 $n_t$，以同一个中心 $c(t)$ 有

$$
|Y_t-c(t)|\le R,\qquad
(Y_t-c(t))\cdot n_t\ge\sigma>0,\qquad
|\kappa_i(Y_t)|\le K,
$$

$$
0<\sigma\le R,\qquad
\|g^{-1/2}(DY_t)^TDY_tg^{-1/2}-I\|_{\rm op}\le\eta<1.
\tag{1}
$$

对 $C^2$ 误差 $E_t$，已证全域全时

$$
|E_t|\le e_0,\qquad
\|DE_tg^{-1/2}\|_{\rm op}\le e_1.
\tag{2}
$$

在每个指定坐标图中，对每个该点的 $g$ 单位向量 $v$，要求

$$
|D^2_{\rm coord}Y_t[v,v]|\le B_2,\qquad
|D^2_{\rm coord}E_t[v,v]|\le b_2.
\tag{3}
$$

这里是完整向量值普通坐标 Hessian，包含切向部分。不能用第二基本形式或其 PSD 界替换 $B_2$。若真实来源给完整 Frobenius 上界 $H_2,h_2$ 和 $\gamma\ge\|g^{-1}\|_{\rm op}$，仍取原 R99 的

$$
B_2=\gamma H_2,\qquad b_2=\gamma h_2.
\tag{4}
$$

混合二阶项的 Frobenius 权重为 $2$。在点上归一坐标向量不需要对移动正交标架求导。全部接缝两侧和极盘的合法 Cartesian 图都必须在这些常数的真实覆盖内。

令 $s=\sqrt{1-\eta}$，选择任何已认证上界

$$
\mu\ge e_1/s,\qquad 0\le\mu<1.
\tag{5}
$$

本条控制完整直线同伦 $Y_{t,u}=Y_t+uE_t$，$0\le u\le1$，而不只控制误差端点。

## 2. 从实际法线方程取得更紧的夹角界

固定 $(t,x)$，以 $g$ 正交坐标向量表示

$$
A=DY_tg^{-1/2},\qquad B=DE_tg^{-1/2}.
$$

由 (1)，$\sigma_{\min}(A)\ge s$。由 (2)/(5)，对所有单位 $z$，

$$
|(A+uB)z|\ge s-ue_1\ge s(1-u\mu)>0.
\tag{6}
$$

所以同伦始终浸入。令 $n_u$ 为从 $n_0=n_t$ 连续选择的单位法线，$P_T$ 为原切平面的正交投影。新法线方程给出

$$
A^Tn_u=-uB^Tn_u.
\tag{7}
$$

写薄 SVD $A=U\Sigma V^T$。由于 $U$ 的两列张成原切平面，

$$
s|P_Tn_u|=s|U^Tn_u|
\le |\Sigma U^Tn_u|=|A^Tn_u|
\le ue_1.
$$

因此

$$
|P_Tn_u|\le u\mu.
\tag{8}
$$

写 $n_u=c_un_t+\tau_u$，$\tau_u=P_Tn_u$。在 $u=0$ 时 $c_0=1$，而 (8) 和 $u\mu<1$ 排除 $c_u=0$，故沿整个同伦

$$
c_u>0,\qquad c_u\ge\sqrt{1-u^2\mu^2}.
\tag{9}
$$

这同时支付选向，不是先验任选新法线的符号。统一取

$$
c_*=\sqrt{1-\mu^2},\qquad
|n_u-n_t|\le\nu_*:=\mu\sqrt{\frac{2}{1+c_*}}.
\tag{10}
$$

最后一式来自 $|n_u-n_t|^2=2(1-c_u)=2|\tau_u|^2/(1+c_u)$。特别是法线差的一阶成本为 $\mu$；更关键的是，曲率计算只需 (8) 的切向分量上界 $\mu$。

## 3. 正支撑的法向/切向分解

记 $X=Y_t-c(t)$，$h=X\cdot n_t\ge\sigma$，$X=h n_t+X_T$。由 (1)，

$$
|X_T|^2=|X|^2-h^2\le R^2-\sigma^2.
\tag{11}
$$

结合 (8)/(9) 与 $|uE_t|\le e_0$，得到所有 $x,t,u$ 的统一界

$$
(Y_{t,u}-c(t))\cdot n_u
\ge \sigma\sqrt{1-\mu^2}
       -\sqrt{R^2-\sigma^2}\,\mu-e_0
=:\sigma_*.
\tag{12}
$$

位置仍满足

$$
|Y_{t,u}-c(t)|\le R_*:=R+e_0.
\tag{13}
$$

中心 $c(t)$ 完整保留；没有通过重新定位误差图来降低位置成本。条件 $\sigma\le R$ 是 (11) 的必要前提，源码也明确检查它。

## 4. 完整主曲率：只付法线的切向部分

固定图中的一个 $g$ 单位向量 $v$，记 $H=D^2_{\rm coord}Y_t[v,v]$。将它分解为

$$
H=\mathrm{II}_t(v,v)n_t+H_T.
$$

原曲率界、完整二阶界分别给

$$
|\mathrm{II}_t(v,v)|\le K|DY_tv|^2,
\qquad |H_T|\le|H|\le B_2.
$$

因此在新法线下

$$
\begin{aligned}
|n_u\cdot D^2_{\rm coord}(Y_t+uE_t)[v,v]|
&\le c_u K|DY_tv|^2+|\tau_u|B_2+u b_2\\
&\le K|DY_tv|^2+u\mu B_2+u b_2.
\end{aligned}
\tag{14}
$$

另一方面，$|DY_tv|\ge s$ 且 $|DE_tv|\le e_1$，故

$$
|D(Y_t+uE_t)v|\ge(1-u\mu)|DY_tv|.
\tag{15}
$$

对正定第一基本形式取 Rayleigh 商，由 (14)/(15) 得

$$
|\kappa_i(Y_{t,u})|
\le\frac{K+(u\mu B_2+u b_2)/(1-\eta)}{(1-u\mu)^2}
\le K_*:=\frac{K+(\mu B_2+b_2)/(1-\eta)}{(1-\mu)^2}.
\tag{16}
$$

式 (16) 的新增点是 $\mu B_2$。R99 原来的 $\nu B_2$ 对整个法线差求模；这里法向部分与原第二基本形式合并，只有切向部分乘完整 $H_T$。没有丢弃坐标加速度，也没有把 $B_2$ 偷换成法向曲率界。若用连接改写普通坐标 Hessian，完整新图的 $D(Y_t+uE_t)\Gamma[v,v]$ 是新切向项，其与 $n_u$ 的内积为零。不能将原图的 $DY_t\Gamma[v,v]$ 单独对新法线丢弃；上述完整 $H_T$ 成本已经保留这项。

## 5. 全局嵌入、reach 与两种精化的使用

若 (12) 给 $\sigma_*>0$，所有同伦成员同时满足 [R23](../results/R23-shared-jets-closed-c2-geometry.md) 的闭球面正支撑和曲率假设。因此整个同伦都是嵌入，且

$$
\operatorname{reach}(Y_{t,u})\ge
\min(\sigma_*,1/K_*),\qquad
D\le2(R+e_0),
$$

$$
\frac{\operatorname{reach}}D\ge
\frac{\min(\sigma_*,1/K_*)}{2(R+e_0)}.
\tag{17}
$$

这里仍使用 R23 已证的全局法向偏移层/径向覆盖机制；局部正 Gram 不能单独替代这一结论。所有误差按同一个 atlas 比较，线性组合保留公共两阶接缝。

对真实同 $g$ 的空间精化对，可在完整 prefix/cut 和全尾 $C^2$ 比较已实际支付 (2)/(3) 后使用本条。仅有有限 pair 或若干小差不能由此推出无限序列 Cauchy。

对 [R98](../results/R98-linear-time-refinement-complete-c2-and-relative-metric.md) 的同场线性时间插值，$h=1/n$ 时直接沿原转换

$$
e_0=\frac{M_2}{8n^2},\quad
e_1=\frac{M_{g,2}}{8n^2},\quad
B_2=\gamma H_2,\quad
b_2=\frac{\gamma M_2}{8n^2}.
\tag{18}
$$

全域相对 metric 仍用原端点 Gram 恒等式

$$
\eta_{\rm lin}\le\eta+\frac{V_{g,1}^2}{4n^2}.
\tag{19}
$$

没有改变度量门、时间范围或端点。已有端点 held/$\delta_E$ 及逐点固定 held 区仍按 R99 的原结论保留。本条改善的是充分认证界，不声称实际曲面、实际 reach 或实际最优网格因此改变。

## 6. 纯有理执行与单调性

新增 [tangent_normal_geometry_transfer.py](../scripts/resume_20261128/tail/tangent_normal_geometry_transfer.py) 接收与 R99 相同的有理输入。先用原向外平方根取有理 $s_-\le\sqrt{1-\eta}$，再置 $\widehat\mu=e_1/s_-<1$。下面以 $\mu$ 记这个已付上界。

为了保持整数网格搜索的单调性，不能简单对变化的 $q=1-\mu^2$ 使用 $q/\sqrt{q}_{+}$：随着向上二进格点切换，该表达可能出现微小向下跳。新实现准确取

$$
L(q)=2^{-80}\lfloor2^{80}\sqrt q\rfloor\le\sqrt q,
\qquad
c_-:=1-\frac{\mu^2}{1+L(1-\mu^2)}\le\sqrt{1-\mu^2}.
\tag{20}
$$

平方根 floor 用整数 `isqrt` 对有理分子/分母求出并核其平方不大于 $q$。$\mu$ 随加密下降时，$L$ 单调上升、分子 $\mu^2$ 下降，故 $c_-$ 单调上升。而且 $c_-\to1$，没有固定精度的非零误差底。源取

$$
T_+=\min(R,\sqrt{R^2-\sigma^2}_{+}),\qquad
\sigma_- =\sigma c_- -T_+\mu-e_0.
\tag{21}
$$

保留 $\min(R,\cdot)$ 使非常小的尺度也不会因固定 dyadic 精度给切向位置一个比 $R$ 更宽的无用上界。法线差可取 $\mu\sqrt{2/(1+c_-)}_{+}$，仍随 $\mu\to0$ 趋零。

按 (18) 加密时，位置界下降，$\sigma_-$ 上升，(16) 的曲率界下降，(17) 的充分比例上升，(19) 下降。因此原 R99 的倍增/二分及前驱检查仍合法；新源直接复用原 `at_time_grid` 和 `minimal_time_grid` 的**同一 code object**，只显式替换其中几何函数。原 $\gamma$ 因子、metric 公式及整数搜索没有另写近似版。

这一有理实现也不劣于旧 R99 的相同输入充分界。旧法线界满足 $\nu_{99}\ge\min(2,4\mu)\ge\mu$，故旧曲率分子不小于新式。又 $c_-\ge1-\mu^2$、$T_+\le R$，且

$$
\mu+\mu^2\le\min(2,4\mu),\qquad 0\le\mu<1,
$$

所以新支撑下界至少为 $\sigma-R(\mu+\mu^2)-e_0$，不小于旧 $\sigma-R\nu_{99}-e_0$。若原充分门有严格极限余量，新界同样在某个有限时间层通过。但 metric 门可能仍决定所需层数，不声称每个输入的整数必然变小。

## 7. 实际新代数检查及范围

[check_tangent_normal_geometry_transfer.py](../scripts/resume_20261128/tail/check_tangent_normal_geometry_transfer.py) 用一次独立有理点 jet 检查 (7) 的符号与 (12) 的可达到性：取原正交切列，$n_*=(3/5,0,4/5)$，新切列为 $(I-n_*n_*^T)A$。此时扰动算子范数、原切平面法线分量均准确为 $3/5$。取位置 $(-3/5,0,4/5)$，其新支撑准确为 $7/25$，达到法线锥式。

检查保留非零切向 Hessian，并核新曲率两侧 PSD、零误差准确回原几何、浸入余量丢失时不宣称通过，以及原 R98 转换/搜索 code object 身份。共 14 项真实返回 0，0.14606174499931512 秒，内核 joined-child 最大 RSS 11520 KiB。没有重跑旧 R99 的 46 项夹具。

首次新 checker 的内存编译曾因一个遗漏右括号返回 `SyntaxError`；当时尚未启动任何子进程或代数检查，真实失败回执 SHA 为 `eceb9fa91e1b2ac95f92f08e8e3e62c58300f8fff4bea4ed99353183c0772966`。只修该语法后，两源内存编译和上述一次新检查均通过。

最终源 SHA-256：

- transfer 当前文档修正版：`ea9f0a837fd90478df838d9401614c11fc4214f3d05d0eeaccff7a149f8fb92b`。
- checker：`c40e791508ef86e45d51e5fff48e0783b31c8fe7c9dbc9b0cbcbabbef6dd2e4c`。

上述实际 14 项执行绑定的 transfer 源为 `ceab6b64e9eb52c4b607a1944736366444f38f341363544fe6499b58b256f5e6`。执行后只把该源函数 docstring 中误写的 `s>=sqrt(1-eta)` 改为正确的 `0<s<=sqrt(1-eta)`；真实函数与证明原本即取向下界。原执行字节已另存本地，剥除 docstring 的完整 AST 逐项相同，当前源内存编译通过；没有为这一文字修正重跑代数。

完整代数回执 `dn-work-20261129-a/tangent-normal-geometry-check-20261129-b/algebra.json` 的 SHA 为 `c87c3905b0ff5ac51a58c51c59987bb9c9357fd257eb4a7aa615cb1dffd5c7aa`；真实执行回执 SHA 为 `36690b710c41743b1cc517ba0acc88612362ab2e7bf57d969a2ac2f96ce96790`。精确路径及命令见同行小 JSON，完整可再生检查列表留在本地。

这个点 jet 不是闭曲面。没有真实新场常数、同 $g$ 空间 pair、时间网格、native 或 BVP 由本条认证。现有实际 collector 没有被改写；使用新公式时须显式绑定本源并继续核同一真正 full-H/mean/帽/柱/atlas 的全部输入。[R102](../results/R102-true-material-core-finite-Fourier-tail.md) 等真核心尾或后续点值误差只能在已付完整组合传播后成为这些输入，不能将有限 GL supplied jets 当位置函数的一致导数。
