# 真 own 固定场的整像 held 验收入口

日期：2026-11-29。会话：Astra-held10-7c4e33ee-20261128 / tail_closure。

**状态：已证明的原 R3/R54 应用及有限求值误差传递；新实际来源消费入口已完成源码检查，尚无真正 own 场输入。** 不把设计阶段的 $\lambda=.256$、原 RMS 收敛或 $\lambda=1$ 标签当成完整闭族。主设计的唯一实际数值 owner 保持运行，没有新 BVP、native、Jacobian、求积或连续区间盒。

## 1. 补的是哪个实际缺项

已有 `qr_fixed_geometry_entry.py` 的真完整几何报告显式保留
`exact_lambda_one_held_arc_claimed=False`；
`material_circle_phase_contract.py` 检查材料扫窗并给有限圆心求值；
R87 和 binary-cylinder 文件支付的是条件标量预算。
这些不能独立变成同一新闭图的
$\operatorname{diam}F_0(H)\ge D/5$、
$\delta_{\rm hold}\ge D/10$。

本次增加：

- `tail/held_complete_image_bounds.py`：R3/R54 的准确有理标量消费，以及有限查询的明确误差债；
- `tail/qr_fixed_complete_held_bound.py`：只接受真正 own fixed actual-DN 场及它已完成的同图连续几何，重新核原标量/来源、真角核心、全谱、均值和全部闭合组件后支付 held 两门。

它不替代全域 metric、全 E(3) 活动矩、同一 $g$ 的空间/频率/时间精化或严格等距解的存在证明。新入口未执行任何实际场。

## 2. 完整像集合下界，不是材料点位移

沿用 [R3](../results/R3-rigid-arc-regripping-and-Hausdorff-amplification.md) §1 和
[R54](../results/R54-transverse-held-arc-and-short-cylinder-window.md) §§2–4。
设完整未换握持像 $G_\alpha(M)$ 对绕同一原点轴的 $2\pi/3$ 旋转不变。
对任意两个这样的紧集 $A,B$ 和水平向量 $v$，两相差 $2\pi/3$ 的支持方向给

$$
d_H(A,B+v)\ge\frac{\sqrt3}{2}|v|.
$$

此式不要求两像彼此全等、最近点保材料标签或全曲面凸；它在**整个像集合**上成立。

实际中央柱的数学定义是

$$
G_\alpha(u,z)=\bigl(R_\alpha\Gamma(u-\alpha),z\bigr),\qquad |z|\le h,
$$

其中 $h>0$ 是真实字面半柱长，不把 binary64 的 $.0025$ 或 $.005$ 改写成相等的十进制分数。材料圆弧是

$$
\Gamma(L+x)=O+\frac1k e^{i(L+kx)},\qquad L=\pi/3,\quad |x|\le S.
$$

$k$、$S$、过渡宽 $b$ 都取真实固定问题中的字面二进制有理数。声明的相位是
$\alpha(t)=\Omega t$，完整 $t\in[0,1]$ 不缩短。取明确有理宽度 $w>0$，

$$
H=\left(L+\frac{\Omega-w}{2},L+\frac{\Omega+w}{2}\right)\times(-h,h).
$$

条件 $(\Omega+w)/2<S$ 保证全部扫窗严格位于准确圆弧。
$w,h>0$ 使 $H$ 有二维内点。使用

$$
F_\alpha=R_{-(1-k)\alpha}G_\alpha+O-R_{k\alpha}O
$$

后，$F_\alpha|_H=F_0|_H$ 对全部相位准确成立。每时刻只是一个全空间刚体变换，因此不改变该时刻的完整度量误差、嵌入性、reach 或全 E(3) 取商距离。

真单位材料速度和 C3 协变给

$$
\sqrt3|\Gamma(u)|=|\Gamma(u+2\pi/3)-\Gamma(u)|
\le 2\pi/3.
$$

所以 $|O|\ge 1/k-2\pi/(3\sqrt3)$。这里可以直接用弧长界，不需要从有限曲率样本推核心凸性。结合支持函数引理，在原终点 $t=1$ 得

$$
\delta_{\rm hold}\ge
\left(\frac{\sqrt3}{k}-\frac{2\pi}{3}\right)\sin(k\Omega/2).
$$

H 的水平弦给

$$
\operatorname{diam}F_0(H)\ge \frac2k\sin(kw/2).
$$

开 H 的直径是上确界，内部点趋近两端即给同一弦长，不把边界误当内点。

当前有理支路使用 $\sqrt3>433/250$、$\pi<22/7$ 和
$\sin x>x-x^3/6$（$0<x\le1$）。另外用 $\pi>3$ 验 $S+b<1$，足够覆盖现 R87 的完整实际窗口；不会用浮点 $\pi$ 放宽条件。得到严格有理下界 $L_H,L_{\rm hold}$。
消费**同一完整初态**的已证上界 $D_*$，只在

$$
L_H-D_*/5\ge0,\qquad L_{\rm hold}-D_*/10\ge0
$$

时标相应门通过。若同图直径太大或扫窗不足，会返回实际未付的门，不借旧 $D\le2.69004$ 放行。

完整相位端点从已付几何报告读取；$w$ 是显式有理 CLI 参数。
因此以后在原保护窗内选择别的合法 $\Omega,w$ 不需要改变 $g$，但必须使用声明该完整相位范围的实际几何及后续时间记录。本次不选择新范围、不做优化。

## 3. 为什么真圆弧不由单个 lambda 标签推出

核心的实数定义是 [R53](../results/R53-material-flattening-homotopy-and-positive-domain.md) 的真积分：

$$
T=2\pi/3,\quad
\beta=\frac{\int_0^T\chi(\kappa_0-k)}{T-\int_0^T\chi},\quad
\kappa_\lambda=\kappa_0+\lambda\chi(k-\kappa_0)+\lambda\beta W,
$$

以及真材料相位、旋转中心和位置积分。对称性和准确均值给
$\phi(L)=L$、$\phi(u+T)=\phi(u)+T$；
$\lambda=1$ 且 curvature_blend=1 时保护窗上准确 $\kappa=k$。
真归一化位置积分给单位速度和 C3 协变，从而前节圆弧恒等成立。

`actual_cartesian_prefix.py` 的既有类文档已明确：数学核心是该 true phase/position integral，原 `core.evaluate` 是数值求积 oracle。径向 shared-Hermite 系数、有限投影和 GL6 生成的 mean 系数则是声明的字面常数。这两种身份不能互换。

新 consumer 不仅检查 $\lambda$。它从已通过原 fixed 实际来源门的记录取得完整 M 个 support 系数，并要求：

- 同实际 cut 所引用的完整 angular-three-jet 表已完成，source/physical/mean/GL6 完全一致；
- oracle 明确为 `true-R53-material-support`、真周期 `2*pi/3`、zero-phase specialization，所有相位控制准确为零，无来源重标签；
- oracle 的全部 support 有理数和真实返回的完整字面系数逐项相同；
- 以全部系数计算 $A=\sum_j|(1-9j^2)a_j|<1$，并核 oracle 的准确 $\rho_{\min}=1-A$；
- $\lambda,S,b,k$ 与固定问题逐项准确相同，blend=1；
- 完整表、实际 defining-jets 文件及其实际 source hashes 均原位匹配。

这不是重新构造 core、均值或任何 angular box；只消费已付的同一实数定义。没有真实同源真核心表时，入口拒绝，不能以有限 GL 曲线“近圆”替代。

## 4. 全部 11 组件和同一 g 的来源

入口先执行 `qr_fixed_geometry_entry.setup` 的原完整 own 来源门，再原样调用其 `geometry` 标量/来源重验，要求复算 JSON 与旧完整报告准确相等。原 native full-H/J/audit、保存的 physical H 和 raw H 各自来源都保留。

补充核：

- 同一实际 atlas 定义、cut 宽、真实半柱长及 canonical R67 帽；
- prefix 小模式表确为平面 $1\bmod3$、高度 $0\bmod3$，保全高度零模；
- 整个 tail bundle 的全部模式保持同一 C3 表示；
- 原完整均值、全部保存谱、共享 Cartesian 两 jet、真弧长 cut、deep collar 和正规 Cartesian 双盘均已由同完整几何付清；
- canonical 帽的全部有理谐波、C3 对称与边界二 jet 消失，保持既有实际参数。

因此原支持函数引理作用于 upper/lower prefix+cut、中央柱、完整 finite tails、deep collars、旋转内环和两个 Cartesian 帽盘的完整并集。中心柱直接使用真 $\Gamma$；prefix 的 literal mean 是竖向零模，不产生改变旋转中心的水平平移。角 chart、完整核心 lift 和公共 cut Hermite 修补都保持原 C3 协变。

这里证明的是**该 finite Cartesian 实数图**的 held 性质，不声称 BVP 残差为零或存在其精确等距极限。其完整连续几何证书仍是必要输入；本次不能仅凭源码或候选参数代替它。

## 5. 有限 GL 查询的误差不得静默取零

原数值查询/网格不因前述实数定义自动逐字满足准确圆弧。对一个真正已支付的、同源的有限求值器，设

$$
\|\widetilde G_0-G_0\|_{C^0}\le E_0,\qquad
\|\widetilde G_\Omega-G_\Omega\|_{C^0}\le E_1,\qquad
|\widetilde O-O|\le e_O.
$$

$E_0,E_1$ 必须覆盖整个曲面，不能只取中央 core、角采样最大值或已有 supplied jets。
另令 $r_0,r_1$ 支付有限相位、三角函数、旋转及刚体线性运算误差。
因为 $\|I-R_{k\Omega}\|\le k\Omega$，同一 held 公式给

$$
\eta_0=E_0+r_0,\qquad
\eta_1=E_1+k\Omega e_O+r_1.
$$

于是

$$
D_{\rm query}\le D_*+2\eta_0,\quad
\operatorname{diam}\widetilde F_0(H)>L_H-2\eta_0,\quad
d_H(\widetilde F_\Omega(M),\widetilde F_0(M))
>L_{\rm hold}-\eta_0-\eta_1.
$$

两比例门需要扣去的准确余量分别为

$$
\frac{12}{5}\eta_0,\qquad
\frac65\eta_0+\eta_1.
$$

但数值片的固定性这里只得到
$\sup_H|\widetilde F_\Omega-\widetilde F_0|\le\eta_0+\eta_1$，
**没有把它写成准确为零**。相关 API 为 `query_transfer`；它拒绝未经明确转换的浮点标量，并显式标条件误差输入尚未认证。

若有限中心使用
$\widetilde O=\widetilde\Gamma(\widehat L)-e(\widehat L)/k$，
同真 $L=\pi/3$ 的误差还可用

$$
e_O\le E_\Gamma+(1+1/k)|\widehat L-L|+e_{\rm arithmetic}.
$$

$E_\Gamma$ 必须已经包含真 beta、位置 primitive、旋转归一化中心等完整责任；不能以局部 supplied tangent 误差替代。API 为 `center_query_error`。

当前新报告不会从用户数字或有限样本自动生成这类正向证书。它明确记录尚无完整 query C0/圆心/刚体误差输入。数值 mesh 的接近性和真实数图的准确 H 是不同结论。

若后续采用 R98 的理想分段线性时间插值，所有时间样本在 H 上本来相同，故插值保持准确固定 H；保留 $t=0,1$ 的网格也原样保留本条终点整像见证及初态 D。完整插值的 metric/reach 则必须另交实际同图时间证书，本入口不代付。

## 6. 实际执行范围和复现入口

本次只执行两源码 compile、consumer 的 help/describe/certify-help，以及新标量 API 的准确误差扣减一致性检查。已有 R87 的两个分数只作为新函数实现的转录核，不登记为新几何计算。

实返0，0.4098337609975715 s，进程峰12544 KiB。完整记录：

`/workspace/library-files/held10-execution-7c4e33ee17de-20261129/dn-work-20261129-a/held-complete-image-source-preparation-20261129-a/execution.json`

SHA-256 `c5265891bda1aeefe4c9c4db8176406927df8d37a28cd77b26c7b3d12065fd45`。
三个原 CLI 返回和 source refs 在相邻 command-1/2/3.json 中；对应完整 SHA 见本 note 的 JSON。
没有实际 own source、无新 field、无 BVP/J/native/continuous-box。

未来真正同源输入齐备后的直接命令形状如下；这些变量现在没有被填成未接受场，也没有执行候补：

~~~bash
python topics/visible-flex-held-10pct/scripts/resume_20261128/tail/qr_fixed_complete_held_bound.py certify \
  --source-run "$OWN_RUN" \
  --geometry-report "$WHOLE_GEOMETRY" \
  --held-width 27/50 \
  --outdir "$HELD_REPORT_DIR"
~~~

实际 phase 由完整几何报告取得，不另改时间端点。只读来源 recheck 保旧报告，另写新 held summary。新报告的两个 held 门可以成功或明确未付；任何结果都不自动把 README 全部标准标成完成。

