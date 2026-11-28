# R98 全谱尾、Cartesian 盘与完整时间常数汇总入口

本条完成新的精确代数和真正 own fixed 全图来源入口。实际通过 49 项
独立有理/符号核验、三个源编译和 collector 的 --help；**没有使用
任何实际 own fixed 场运行该 collector**，所以没有实际全图常数、
线性时间插值终态或 README 完成结论。旧 R90 尾和任何旧均值均未再生。

新增源：

* scripts/resume_20261128/tail/rational_tail_time_bounds.py；
* scripts/resume_20261128/tail/qr_fixed_complete_time_bounds.py；
* scripts/resume_20261128/tail/check_rational_tail_time_bounds.py。

## 1. 真来源与完整覆盖

collector 先执行既有真正 own fixed 接受门，随后消费
qr_fixed_prefix_time_bounds 的真实完成报告，核它的完整 s journal、
逐段正 frame 下界、准确区间并集及三个常数最大值。
它重算的仅是几个精确 core/cylinder 标量，不重建前缀均值、场或角表。

尾部直接复用 qr_fixed_complete_tail_c2.complete_tail_class 的整个
CompleteTail：原 full physical H、完整 native states/J/audit、
全部模式、共同 mean、全部 canonical two-jets、同一背景 definition、
原校准/normalization、所有完整 stage 以及实际 deep collar 都在原门内。
“旧曲率分配未过”仍保留其原真假值，本条不会修改原几何或 metric 记录。

四个真实径向区间分别是

$$
[0,a],\quad[a,R_i],\quad[R_i,R_0],\quad[R_0,R_c].
$$

它们依次是 Cartesian marker disk、旋转背景环带、实际深 collar、
完整有限尾。$[a,R_i]$ 没有被隐藏在另一个标签中。上下反射各一份，
加上上下前缀/cut 和中央柱，共 **11 个显式组件**。
finite stage 数和真实 native span 数来自实际 inventory，
不是预设 1152 或每段 16 格。只有全部覆盖完成，pending_components 才清空。

## 2. 全谱相位权重，完整零模先核后消去

相位固定为 $\alpha(t)=\Omega t$，真实圆弧曲率为 $k$。
在 held 坐标中，平面模式满足

$$
e^{ik\alpha}c_m(R)e^{im(\theta-\alpha)}
=c_m(R)e^{im\theta}e^{i(k-m)\alpha}.
$$

因此 $p$ 阶时间导、$j$ 阶角导的完整权重是

$$
\Omega^p |k-m|^p |m|^j
$$

乘以真实径向系数导数界。高度模式的相应权重是
$\Omega^p|m|^{p+j}$。所有实际模式都进入同一和，
不截断高模，也不只传递入口。

旋转背景的平面项 $R e^{i\theta}$ 先作为准确的 mode 1 多项式
加到完整有限系数，随后才用原精确 Bernstein 界。固定背景高度、
cut 的绝对高程、共同 height 零模及短柱竖向平移都与时间无关，
其时间导数严格为零。完整来源和均值链先由原 gate 检查；
新源若缺少保存的 height 0 模会直接拒绝，不能拿“最后会乘零”
作为省掉完整输入的理由。

held 平移的零阶位置项另外支付
$\Omega^2 k^2|O|$，不重置圆心。$O$ 的真实有理界继承同一前缀
报告已核的原三重归一化。

同一真实背景上

$$
g=(1+w(R)^2)dR^2+R^2d\theta^2,\qquad
(1+w^2)^{-1/2}\le1.
$$

所以归一化第一列可用完整 $R$ 导数界，第二列除以每个实际区间的正
$R_{\min}$。完整原始零模的消去不改变这里的目标度量。

## 3. 空间 $C^2$ 坐标转换也完整支付

新常数不只取不同图域裸 jet 的最大值。除了原 $(R,\theta)$ 图，
它支付与前缀相接的真实弧长图：

$$
|R_s|\le1,\qquad
|R_{ss}|=\frac{|w\,w_R|}{(1+w^2)^2}
\le |\kappa_{\rm mer}|\le8.
$$

最后一个 8 仅在原完整背景 definition、物理/校准参数和 normalization
逐项核同 R58 后使用。由此对 $T=\partial_{tt}X$，

$$
|T_s|\le|T_R|,\quad
|T_{ss}|\le|T_{RR}|+8|T_R|,\quad
|T_{s\theta}|\le|T_{R\theta}|.
$$

cut 的数值 ap/app 缓存没有被当作精确常数；真实变换就是原 cut 定义的
$-(1+w^2)^{-1/2}$ 及 $-w w_R/(1+w^2)^2$。
CompleteTail 的 $c=R_c$ 字面门同时保证现实际
$r(R)=R+(c-R_c)S(\cdot)$ 在整个修补条带恒等，不钳制不同半径。

在正半径环带的 Cartesian 图，完整 Hessian 的正交极坐标分量为

$$
H_{rr}=T_{RR},\qquad
H_{r\theta}=\frac{T_{R\theta}}R-\frac{T_\theta}{R^2},\qquad
H_{\theta\theta}=\frac{T_{\theta\theta}}{R^2}+\frac{T_R}R.
$$

两个 connection 项均保留。用完整对称 Hessian Frobenius 范数
$\sqrt{|H_{rr}|^2+2|H_{r\theta}|^2+|H_{\theta\theta}|^2}$，
以及完整 Jacobian Frobenius 范数求界，支付相应 operator/bilinear 范数。
每段的 M2 取这三个实际图的上界最大值，故跨 cut 和 cuff 不靠
未付的坐标等价常数。

## 4. 固定 Cartesian 盘保持全谐波

实际盘为

$$
D(x,y)=(x,y,\pm(Z+f(x,y))),
$$

其中 $f$ 是原 canonical R67 全谐波有理帽，半径、幅度和全部元数据不变。
它在 unheld 家族中固定。held 盘为

$$
Y_\alpha=R_{(k-1)\alpha}D+O-R_{k\alpha}O.
$$

竖向帽不随时间变化，而水平部分是 $(x,y)$ 的仿射函数，所以

$$
D^2_{x,y}\partial_{tt}Y=0.
$$

在半径 $a$ 的整个 Cartesian 盘，位置二阶时间导上界为

$$
\Omega^2\big((k-1)^2a+k^2|O|\big).
$$

Jacobian 二阶时间导的 Frobenius 上界是
$\sqrt2\,\Omega^2(k-1)^2$。原盘目标是
$I+Df\otimes Df\ge I$，因而真实 normalized operator 界可取

$$
M_{g,2}^{\rm disk}\le\Omega^2(k-1)^2,\qquad
V_{g,1}^{\rm disk}\le\Omega|k-1|.
$$

没有把盘度量改成 Euclidean 目标，也不需要截断帽的 Fourier 展开。
完整定义可来自 direct own-map 壳或 own-geometry 的扩展壳；
二者分支明确，原 status 和 JSON 不重写。direct 壳没有单列帽元数据时，
用同一个真实 cuff 和已冻结确定性 canonical 构造器重现其 metadata。

## 5. 全图报告合同

冻结入口 qr_fixed_complete_time_bounds.py 暴露 SCHEMA 和 checked(ref)。
每个实际报告都有 source=ref(__file__) 及真实 source_hashes。
预定 schema 为

~~~
genuine-own-fixed-complete-closed-map-rational-R98-time-bounds-v1
~~~

只有所有真实覆盖完成，才写终态

~~~
actual_complete_closed_map_R98_time_constants_certified
~~~

及 whole_surface_time_constants_certified=true、
all_declared_chart_domains_covered=true、pending_components=[]。
实际常数在 R98_constants 中为 M2_exact、Mg2_exact、Vg1_exact 三个
Fraction 字符串。它还保留 source_run、geometry_bundle、
actual_complete_definition、原 atlas provenance、字面 phase/held/cut/
cylinder 参数和 canonical_marker_metadata。

这是理想真实场的常数；当前 collector 不消费 endpoint metric 证书，
不产出全域 $\eta$，也不会把有限采样最大值或用户给定容差升级为 $\eta$。
父代理新分段线性数值入口可以在同源全图常数真正返回后，
用 $h_t^2M_2/8$ 说明真实场理想插值误差；有限 GL query 仍只是独立诊断。

## 6. 实际验证与执行范围

checker 真返回 0，共 49 项精确检查，包含全谱相位微分、
缺失零模的明确拒绝、完整零模的准确时间消去、
六个独立标量二jet基的 18 个 Cartesian Hessian 等式、
原 Span.provenance API、$k=1$ 盘的纯平移极限和完整 atlas 最大值。
全部是形式代数，不是“样例场通过”。

真实小 receipt：
held10-tail-preparation/rational-tail-time-20261128/algebra.json，
SHA256 6f20480fa339c5670a6c612205173652afee9855ddf970c0ffaf8bc784c206a0。
三源编译与 collector --help 返回 0；完整 SHA、命令见同名 JSON。
没有实际 own fixed 正输入、没有任何新 full-H/native/均值或旧尾计算。

未来同一真正场全部前置输入到齐后：

~~~bash
python topics/visible-flex-held-10pct/scripts/resume_20261128/tail/qr_fixed_complete_time_bounds.py \
  --source-run /absolute/actual-own-fixed/run.json \
  --prefix-time /absolute/same-field-time-prefix/summary.json \
  --tail-certificate /absolute/same-field-complete-tail-certificate/summary.json \
  --complete-definition /absolute/same-field-complete-map/definition.json \
  --outdir /absolute/scratch/same-field-complete-time-bounds
~~~

这些示意路径未被当作真实场执行。该入口只在真实全覆盖后结束数学认证，
不会以阶段最大值、未知进程终态或部分段数据伪装完成。
