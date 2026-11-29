# 完整 own fixed 闭图的两时点三阶活动矩与全 E(3) 距离界

**可信度：新两时点条件命题已证明；新来源入口、三份源码及一次独立精确复活动量检查已实际返回。没有新的实际 λ1/own fixed 活动矩或距离验收。**

本条先核 [R23](../results/R23-shared-jets-closed-c2-geometry.md)、[R82](../results/R82-actual-marked-closed-family-all-time-geometry.md)、[R89](../results/R89-sharp-marker-bernstein-and-unchanged-geometry.md)、[R90](../results/R90-complete-closed-all-phase-metric.md)、[R99](../results/R99-linear-time-complete-embedding-curvature-and-reach.md) 与现有 open。R82/R89/R90 的阳性数字仍属于原 λ=.002/raw-H 原型，不能移给新 R87/own fixed 场。现 [own 活动入口](../scripts/resume_20261128/tail/qr_fixed_activity_entry.py) 已能合并同源完整实第三活动矩，并用 R67 得到非全等存在性；其原输出明确没有数值 δE 下界。R88 的实际数值脚本锁旧场，R93 是条件高阶接口。本条补的是这个真实来源的定量消费缺口，不重登记上述已证结论。

## 1. 原验收定义和整个时间域都保留

本题引用的 [原 README](../../visible-flexible-closed-surface/README.md) 定义为

$$
D=\operatorname{diam}F_0(M),\qquad
\delta_{\rm hold}=\max_{t\in[0,1]}d_H(F_t(M),F_0(M)),
$$

$$
\delta_E=\max_{t\in[0,1]}\inf_{Q\in O(3),\,a\in\mathbb R^3}
d_H(QF_t(M)+a,F_0(M)).
\tag{1}
$$

完整 E(3) 包括反射。root 已实际从提交 43dc94d7a5196be9a71561a4e7adbcfe84ad768f 的该 README 第 15–25 段核同定义。两个变化量分别取最大，不要求同一时刻达到最大；本条不改变各自的验收责任。

完整相位仍是 $\alpha(t)=\Omega t$，$0\le t\le1$。本条的有理分支适用于 $0<\Omega\le1$，包括 R87 的准确 $\Omega=4/5$。使用原时间的中点、终点，只是在原族内寻找 (1) 的见证，不缩短时间范围，不改变参数、held 区或目标 g，也不把这两时刻之一自动认作握持变化量的见证。

## 2. 完整张量与活动分解；不加 y 反射

设同一已认证闭嵌入球面的有界内部为 $\mathcal O_\alpha$。每相位保留绕原点的三重旋转及 $z\mapsto-z$ 反射，所以其体积质心与凸包 Steiner 点均准确为原点。

沿用 [R84](../results/R84-actual-endpoint-third-tensor-separation.md) 第 3 节的完整三阶恒等式：

$$
T_3(\alpha)=\int_{\mathcal O_\alpha}X^{\otimes3}\,dV,\qquad
I_3(\alpha)=\|T_3(\alpha)\|_F^2
=\frac14\left|\int_{\mathcal O_\alpha}(x+iy)^3\,dV\right|^2.
\tag{2}
$$

这里包含全部 27 个有序分量：含奇数个 z 的项由高度反射消失；恰含两个 z 的项、水平 trace 各组成被三重旋转固定的水平向量，故也为零。此计数只需要三重旋转和高度反射，**不需要 y 反射**。

沿用 [R67](../results/R67-universal-threefold-marker-and-euclidean-noncongruence.md) 的完整活动/固定帽分解：

$$
\int_{\mathcal O_\alpha}(x+iy)^3\,dV=Ae^{3i\alpha}+B,
\qquad A=a+ib,\qquad B>0.
\tag{3}
$$

A 含同一个 cut 前缀、完整有限尾、deep collar、内旋转环、平盘和只计一次的实际总柱长项。固定双帽单独给

$$
B=\pi b_{\rm cap},\qquad
b_{\rm cap}=\frac{\varepsilon r_c^5}{140}>0.
\tag{4}
$$

真实半径、幅度、柱长、mean 和完整 atlas 必须同源。本入口只消费现有 canonical 帽；没有选择 R89/R96 的新参数或新 g。需要的实输入只是完整区间 $a\in[a_-,a_+]$ 排零，不设 b=0，也不把小的数值虚部当作准确对称性。

## 3. 原中点和终点准确消去未知虚部

置

$$
\theta=\frac32\Omega,\qquad
\Delta_1=I_3(\Omega/2)-I_3(0),\qquad
\Delta_2=I_3(\Omega)-I_3(0).
$$

由 (2)/(3)，

$$
\Delta_1=\frac B2\{a(\cos\theta-1)-b\sin\theta\},\qquad
\Delta_2=\frac B2\{a(\cos2\theta-1)-b\sin2\theta\}.
\tag{5}
$$

用 $\sin2\theta$、$-\sin\theta$ 加权，虚部准确消去：

$$
\sin2\theta\,\Delta_1-\sin\theta\,\Delta_2
=B a\sin\theta(1-\cos\theta).
\tag{6}
$$

因为 $0<\theta\le3/2<\pi/2$，两权绝对值之和为 $\sin\theta(1+2\cos\theta)$。三角不等式给

$$
\boxed{
\max(|\Delta_1|,|\Delta_2|)
\ge B|a|\frac{1-\cos\theta}{1+2\cos\theta}.
}
\tag{7}
$$

这是原 t=1/2 或 t=1 中至少一者相对初态的界，不是声称指定终点单独必然分离。未知虚部可消掉其中一个差，却不能同时消去 (6)。

仅知道 a 时，(7) 的三角函数系数还是代数上的最优统一系数。记 $c=\cos\theta>0,s=\sin\theta>0$，取

$$
b=\frac{a(c-1)(2c+3)}{s(1+2c)}.
$$

代入 (5) 即有

$$
\Delta_1=-\Delta_2=\frac{Ba(1-c)}{1+2c},
$$

达到 (7)。这只是对复系数信息的最优性，不声称实际曲面的活动虚部可任意调节。

## 4. 可直接执行的纯有理下界

四阶 Taylor 式给

$$
\cos\theta\le U(\theta):=1-\frac{\theta^2}{2}
+\frac{\theta^4}{24}<1,\qquad 0<U(\theta)<1.
\tag{8}
$$

其余项为 $-\sin(\xi)\theta^5/120\le0$，$0<\xi<\theta\le3/2$。该区间上 U 单调下降，其最小值为 $U(3/2)=11/128>0$。函数 $(1-c)/(1+2c)$ 对 c 的导数为 $-3/(1+2c)^2$。因此准确置

$$
q_\Omega=\frac{1-U(3\Omega/2)}{1+2U(3\Omega/2)}>0,\qquad
a_*=\begin{cases}
a_-,&a_->0,\\
-a_+,&a_+<0,\\
0,&0\in[a_-,a_+],
\end{cases}
$$

则当 $a_*>0$ 时

$$
\max(|\Delta_1|,|\Delta_2|)
\ge q_\Omega a_*B
>3q_\Omega a_*b_{\rm cap}=:\Lambda>0.
\tag{9}
$$

最后只用 $\pi>3$。输入区间含零时仍保留未分离状态，不推出全等，也不制造正下界。

对准确 $\Omega=4/5$，

$$
\theta=6/5,\qquad U=229/625,\qquad
q_\Omega=132/361,\qquad
\Lambda=\frac{396}{361}a_*b_{\rm cap}.
\tag{10}
$$

源对报告的准确 Fraction 相位直接求 (8)/(9)，不把字面 binary64 .8 与 4/5 混同。没有调用有限 sin/cos、libm 或角度采样。

## 5. 任意刚体作用与原初态直径

同一个真实完整几何报告必须给所有相位

$$
|X|\le R,\qquad X\cdot n\ge\sigma>0,\qquad
0<\sigma\le R,\qquad
\operatorname{diam}F_0(M)\le\overline D.
\tag{11}
$$

已有全时直径上界可作为初态的 $\overline D$，但它不是准确初态直径。共同逐时刚体握持校正不会改变全 E(3) 距离和 D。

直接调用 [R93](../results/R93-finite-high-order-phase-witness-and-euclidean-bound.md) 第 4 节已有的完整 $K_3(R,\sigma)$，其正单调项均以 $\pi<22/7$ 得有理上界 $\overline K_3$。本条没有改写该函数。它保留真实非凸体积、任意平移、全部正交变换及两个表面集合的 Hausdorff 距离，不能换成凸包体积或固定配准。

由 (9) 的一个原时间见证，

$$
\boxed{
\delta_E\ge d_*:=
\min\left(\frac{\sigma}{3},\frac{\Lambda}{\overline K_3}\right)>0,
\qquad
\frac{\delta_E}{D}\ge\frac{d_*}{\overline D}>0.
}
\tag{12}
$$

这是保守的严格下界，不是实际最优对齐距离、已达最大幅度或标记幅度的同比增益。

## 6. 同一真实 own fixed 图的严格消费

新 [有理 helper](../scripts/resume_20261128/tail/third_activity_two_time_bound.py) 没有实际场读取器；真正正向入口是 [own 全 E(3) collector](../scripts/resume_20261128/tail/qr_fixed_third_activity_euclidean_bound.py)。

collector 首先执行原 accepted_fixed 门，随后原样调用已经冻结的 geometry.geometry 与 activity.combine 对**已完成报告**做来源和准确标量重核，要求完整小 JSON 字典与原保存报告逐字段相同。原报告、执行来源、所有科学输入保持不改。这不是重新执行 BVP、native、moment 叶、全尾连续证书或核心积分。

同一个 complete geometry/activity 合同覆盖：

1. 上下完整 prefix/cut；
2. 中央柱；
3. 上下全部有限尾；
4. 上下 deep collar；
5. 上下内旋转环；
6. 上下 Cartesian 标记盘。

共 11 个图域。全部共同 Cartesian 两 jet、原 mean、final physical-H、完整谱、同 cut 宽度、字面柱长及 canonical 标记必须逐项匹配。collector 另核实际尾平面模式均为 1 mod 3、高度模式均为 0 mod 3；prefix 的真核心提升、角图、实 mean、cut 和上下全高度反射通过同一已冻结 atlas 源核同。固定双帽的 $b_{\rm cap}$ 再以准确半径、幅度核 (4)。

R、σ、D 只能取同一个 whole geometry 的 exact 行；调用者不能任意传三个数来冒实际证书。若实部区间不排零，输出无分离状态；继续 R93 高阶途径或其他真实输入，本条不预报所有新核心的三阶矩都非零。

以课题目录为工作目录，在真正 own fixed 全部报告返回后执行：

~~~bash
python scripts/resume_20261128/tail/qr_fixed_third_activity_euclidean_bound.py certify \
  --source-run "$actual_own_fixed_run" \
  --activity-report "$actual_complete_activity_report" \
  --outdir "$new_owned_E3_directory"
~~~

目录内保存小的原几何/活动重核报告及新的 summary。所有完整数据在本会话自有 ext4 执行目录，不入 Git/Release。此命令目前没有被拿未接受 λ=.256 或旧 q=.06 场执行。

## 7. 对理想线性时间加密的直接用途

若同一真实族在偶数 n 的均匀时间格上线性插值，则 t=0、1/2、1 都是原节点，三幅完整映射准确保留。因此 (12) 的同一两见证下界也适用于该理想插值族。

全部中间时刻的嵌入、reach、metric 和空间 C2 误差仍由 R98/R99 或后续真实常数独立支付。若原充分时间整数是奇数，可取下一偶数；原充分误差随加密下降。这里不把有限 GL query 的 supplied jets 认作有限位置函数导数，也不证明尚欠的同 g 空间 Cauchy 性。

## 8. 实际新检查和范围

[新 checker](../scripts/resume_20261128/tail/check_third_activity_two_time_bound.py) 使用一个独立准确复系数例子：

$$
c=3/5,\quad s=4/5,\quad a=1,\quad b=-21/22,\quad B=7/3.
$$

它给 $\Delta_1=-\Delta_2=14/33$，准确达到 (7)。此例的虚部非零，专门检查新消元符号及其信息范围；它不是曲面或实际活动矩。连同 Ω=4/5 的准确系数、来源和不支持相位范围检查，共 8 项真通过，未重跑原 R93 全阶有限列表。

三源内存编译、collector 两级 help、describe、上述一次新 checker 均真返回 0；总墙钟 0.4719584189952002 秒，内核 joined-children 最大 RSS 12288 KiB。原 π/12、π/4 版本只是一份未执行、未冻结草稿，已按完整原字节保存在自有 ext4，原 Git 工作树路径撤下；没有把它当成失败的数学输入。

真实执行回执 SHA 为 e3c75ccec78e2d7da712579d3e2608c4e2ba2816b8a255ae5b9692ae18bcdb21，位于 dn-work-20261129-a/two-time-E3-source-check-20261129-a/execution.json。完整源与路径见同名小 JSON。没有真正 own fixed 阳性输入，因此没有实际新 δE 数字、完整 held 结论、固定 g 精化极限或 README 完成声明。

