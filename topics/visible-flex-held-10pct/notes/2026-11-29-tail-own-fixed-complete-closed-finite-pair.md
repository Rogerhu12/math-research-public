# 完整闭图的同一物理图册有限 C² 对比较

日期：2026-11-29。会话：Astra-held10 / tail_closure。

## 1. 本条补的实际缺口与执行范围

已有
[完整 prefix/cut 比较器](../scripts/resume_20261128/analytic/qr_fixed_complete_prefix_c2.py)
在相同物理 $(s,\theta)$ 下比较两场，已支付各自不同的有限 $e_i(s)$ 角图到同一物理角度的逆变换。
[完整 tail 比较器](../scripts/resume_20261128/tail/qr_fixed_complete_tail_c2.py)
则比较整个公共物理半径盘，包含所有 native 段、两场各自的深端 collar、旋转内环和原平盘，并保留绝对 cut 高度。
这两个已经发表的入口都明确不包含中心柱、标记帽及 held frame。
因此仅把两个 summary 放在一起，还不能声称比较了完整闭曲面。

本条新增两个独立源：

- [complete_closed_pair_c2_bounds.py](../scripts/resume_20261128/tail/complete_closed_pair_c2_bounds.py)：纯 Fraction 拼接与坐标链式界；没有实际场接受入口。
- [qr_fixed_complete_closed_pair_c2.py](../scripts/resume_20261128/tail/qr_fixed_complete_closed_pair_c2.py)：消费两个真正 own/own fixed-g 返回、上述两份真正完整 pair 证书，以及每场已经实际构造的完整 atlas definition。它补足原来排除的组件，并给整个明确时间区间的一致 C² 有限差上界。

**当前只完成源准备。尚无真正 ownfixed1/ownfixed2 输入，也没有执行正向完整 pair 聚合。** 随附小 JSON 只记录实际 source-only 返回、源码身份与外部回执。没有借用旧 q060 场的差值，没有运行 BVP/native/J/core/mean，也没有重新计算任何已付的区间包围。下文是新聚合器的完整证明与消费合同，不是某个尚未返回场的数值验收。

## 2. 必须相同的对象

令 $X^L$ 和 $X^R$ 是两个真正返回的 own fixed-QR actual-DN 场。
入口先调用原 `accepted_fixed`，保原递归来源、完整原 native/H/J/audit 和真实 physical-H 门。
两场必须有完全相同的 `fixed_problem`；完整 prefix/cut 与 tail pair report 的同问题合同还必须逐项相等，并准确对应这两个来源。
已有 pair 证书已经执行过原锚的完整字面目标重建；本聚合器继承其有哈希身份的结果，不再运行该锚的 `initial`。

固定问题确实冻结下列数据：完整 profile、字面径向 chart、物理 tail parameters/cut、$R_c=rCut$、$a=rCuff$、$wCut$、源均值节点数与 GL6 规则，以及真实核心的 $\lambda,S,b,k$。
这由原 `first_fixed_problem`、`construct`、`validate_refinement_definition` 和真正 tail reader 的逐参数检查共同保证。
然而，**cut 修补宽度、柱半长 $h$ 和 canonical 帽选择不在 `fixed_problem` 内自动冻结**。
新入口从两份真实完整 definition 再核这些量相同；要求同一非零 canonical R67 函数、同一精确半径与幅度 metadata、同一源码，不只比较两个 `own` 标签。

当前入口只消费原 canonical 帽。它的半径为字面 $a/2$，幅度是原确定性向下舍入规则产生的正 binary64 数。该 binary64 数随后作为数学函数的精确有理系数解释。
若将来选择 R89/R96 的独立新帽，须提供相应明确新来源合同，不能改变本入口的标签或在精化中偷换盘上度量。

源 mode 数、径向节点、native 步数、深端停止位置可以按原同 g 精化合同不同；所有模式和完整均值都必须保留。
特别是每场的深端半径 $R_{0,i}$ 与

$$
R_{i,i}=\frac{R_{0,i}+a}{2}
$$

只是各场自己的 collar 分段点。它们没有被固定问题冻结，也不被重标成同一局部参数。
原 `common_spans` 已在同一个 $R\in[0,R_c]$ 上取两场全部分段的精确并集并比较完整两场。

## 3. 消费的真字段，及不作的数值替换

数学对象仍是原显式有限 Cartesian 图：所有保存的径向 Hermite/Fourier 系数、完整有限均值、源投影和 chart 参数作为字面常数；核心使用已声明的真实 R53 相位、位置积分及固定三重中心。
新入口核每场完整 true-core angular certificate 的所有支持系数、正 $\rho$ 下界、真实周期 $2\pi/3$、零相位 specialization、实际 $\lambda,S,b,k$ 对应字段及 fixed mean 身份。

原 `core.evaluate` 有限 GL 位置和单独 supplied jets 是这个数学对象的数值评估接口。它们不是在本条中被重新宣布为严格积分或彼此准确微分。
原完整 pair 证书本身已经区分这两种责任，本条保持该区别。
本条也不给有限输出网格的统一 GL 查询误差。

每场的完整 atlas definition 还绑定真实 final physical-H packet、完整几何 bundle、共有节点索引、全部谱和全均值。
当前 tail pair 门明确要求

$$c_i=R_c,$$

其中 $c_i$ 是实际首段保存的字面外半径。新入口再次检查同一 bundle 的 exact node 值。
这一步不是单靠 fixed problem 推出的；若 $c_i\ne R_c$，实际 atlas 的近 cut 变换

$$\Phi_i(R)=R+(c_i-R_c)S_5(\cdots)$$

会有额外的一、二阶链项。当前消费器明确拒绝该情况，不放宽门后挪用原 raw-$R$ 比较。

## 4. 共同完整图册

中央和两侧前缀采用同一 signed $(s,\theta)$ 坐标。两场插入相同的柱半长 $h$；上前缀是 $s\in[h,h+L]$，下前缀为其反射，其中 $L$ 是同一真实物理 prefix 末端。
原 prefix/cut 证书已在同物理 $\theta$ 下比较，而不是在相同计算 $\psi$ 下比较。

在上 cut 后继续使用同一真实背景的弧长：

$$
s=L+h+\int_R^{R_c}\sqrt{1+w(v)^2}\,dv.
$$

由此

$$
R_s=-\frac1{\sqrt{1+w^2}},\qquad
R_{ss}=-\frac{w w_R}{(1+w^2)^2}.
$$

它们在 cut 上正是原 `ActualCutTarget` 的真实 `ap/app` 表达式，数值缓存不作为额外定义常数。prefix chart 在 cut 的全部两 jet 为零，所以这里的 $\theta$ 与 tail 极角准确相同。
相同背景使这个过缝坐标变换不依赖两场各自的 native 节点或 deep/collar 分段。

由原完整 tail 身份门支付的同一 R58 背景，

$$ |R_s|\le1,\qquad |R_{ss}|\le8.$$

第二式来自 $|R_{ss}|=|\kappa_{mer}|\,|w|/\sqrt{1+w^2}\le8$。
本条只在完整背景定义哈希与原 R58 完全相同时使用它，不因文件名包含 q060 而搬其他场的界。

上述共同弧长角图延至 $R\ge a/2$。两极使用相同物理 Cartesian $(x,y)$ 盘 $R\le a$，所以存在固定的正重叠环 $a/2<R<a$。
这样覆盖整个闭曲面且没有使用极点奇异极坐标。
角变量用有限个平移的普通角图覆盖圆周，所有证书均对全角成立。
下侧反射及 signed-$s$ 的符号变化不改变所用向量范数。

实际十一组件逐一登记：上下 prefix/cut、中央柱、上下完整有限尾、上下 deep collar、上下旋转内环及上下 Cartesian 标记盘。
collar/有限尾/内环比较的半径域取两场实际片域之并；不会要求两场的内部片域相同。

## 5. 完整六 jet 的拼接界

### 5.1 已付的 prefix/cut

记原完整证书给出的六个界为

$$
P_{ij}\ge\sup|\partial_s^i\partial_\theta^j(X^R-X^L)|,
\qquad i+j\le2.
$$

消费器流式读原已经完成的 span journal，核其从 $0$ 到 $L$ 的精确单覆盖、节点哈希、每个非负六 jet 和全部 maximum。
这只是核原证书的覆盖与聚合，不重新计算任何 span enclosure。

### 5.2 中心柱

原完整核心比较给出

$$ G_j\ge\sup_\theta|\Gamma_R^{(j)}(\theta)-\Gamma_L^{(j)}(\theta)|,
\qquad j=0,1,2.$$

相同 $h$ 下柱图为 $(\Gamma_i(\theta),s)$，所以按
$(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)$ 顺序的差界准确可取

$$ (G_0,\ 0,\ G_1,\ 0,\ 0,\ G_2).$$

相同的物理中心两 jet 和原反射结构保证它与两侧完整 prefix 是同一个 $C^2$ 场，而不是独立贴上的六个数。

### 5.3 整个尾盘到共同弧长图

设原完整 Cartesian tail pair 给出

$$|E|\le b_0,\quad \|DE\|\le b_1,\quad\|D^2E\|\le b_2,$$

其中 $E=X^R-X^L$，$b_1,b_2$ 来自全部 Cartesian Frobenius 范数上界，因而也界住相应 operator/bilinear norm。
绝对 $\Delta Z_{cut}$ 已包括在 $b_0$ 中，没有高度平移对齐。

写 $x(s,\theta)=R(s)e_r(\theta)$，完整链式法则为

$$D(E\circ x)=DE\,Dx,$$

$$D^2(E\circ x)=D^2E[Dx,Dx]+DE\,D^2x.$$

因为 $R\le R_c$、$|R_s|\le1$、$|R_{ss}|\le8$，同一六 jet 的充分界为

$$
\left(
b_0,\ b_1,\ R_c b_1,\
b_2+8b_1,\ b_1+R_c b_2,\ R_c b_1+R_c^2 b_2
\right).
$$

其中 mixed 项保留 $x_{s\theta}=R_s e_\theta$，角二阶项保留 $x_{\theta\theta}=-R e_r$；没有把极/Cartesian 坐标变换当成常系数旋转。
该界在两场的所有有限段、两条 collar 及旋转内环之并上成立，因为 $b_j$ 来自整个公共物理半径盘。

### 5.4 两个固定帽盘

在 $R\le a$，原深 collar 已把有限扰动的两 jet 准确压成零。
相同的 canonical 全谐波有理帽函数 $f(x,y)$ 使两盘的函数差仅为固定竖向常数：

$$
\Delta Z_{cap}
=\Delta Z_{cut}+\Delta\mu_{cut}.
$$

同一真实背景高度 $h(R_c)-h(a)$ 准确抵消；完整均值不是重设为零。
因此盘的六 jet 界为 $(|\Delta Z_{cap}|,0,0,0,0,0)$。
帽函数、梯度及 Hessian 都相同，所有标记谐波完整保留。下盘反射只改变符号。
消费器核 $|\Delta Z_{cap}|\le b_0$ 与已有整个尾盘绝对位置界相容。

## 6. 整个时间区间及 held frame

两场使用同一精确有理 $\Omega>0$、$\alpha(t)=\Omega t$、$0\le t\le1$，并登记同一正 grip 宽度 $w_H$，严格核

$$\frac{\Omega+w_H}{2}<S.$$

这些是一次共同实际 family 比较的明确参数，不从不同 report 中任取一个、不缩短时间域。它们必须与后继 mesh/time/held/E3 消费的同场合同匹配。

对 prefix/cylinder，原相位作用是共同角平移及共同 ambient rotation；对非平尾是同一物理盘旋转；两固定帽在 unheld 家族中保持固定。
上述完整各域上界在相位作用下保持。后续共同 held rotation 也不增加空间导数的范数。

真正的 held 圆心为

$$O_i=\Gamma_i(\pi/3)-\frac1k e(\pi/3).$$

两场固定相同的 $k$ 与真实材料半周期，故

$$|O_R-O_L|\le G_0.$$

两 held 图之差是共同正交变换后的 unheld 差，加

$$ (I-R_{k\alpha})(O_R-O_L).$$

因此在完整区间内位置界再加

$$ T=k\Omega G_0,$$

而一、二阶空间导数界不变。
没有为减小差值选择平移、旋转、反射、phase 或核心中心配准；不同真圆心是两场本来定义的部分，已明确付账。
有限 GL 评估的圆心误差未被偷当成零，也不进入本条的真实积分字段定义。

## 7. 范数、来源核与输出

对共同角弧长图的六个向量界 $B_{ij}$，使用

$$
\max\left\{
B_{00},\sqrt{B_{10}^2+B_{01}^2},
\sqrt{B_{20}^2+2B_{11}^2+B_{02}^2}
\right\}.
$$

mixed 两项的 Frobenius 系数 $2$ 完整保留。
两极则在真正 Cartesian 图中使用同一约定。
所有 sums/products/maximum 用 Fraction，平方根以原 tail 同样的 $10^{100}$ 有理格向上包围，并再次核平方不小于原有理输入；显示浮点不参与上界。

入口还核两份 definition 的真实来源、完整节点索引、同一全部 physical-H/mean/谱 identity；流式哈希每个已经认证的 stage 文件、原逐段证书及两个完整比较 journal，结束时再核所有消费引用。
它不重算原区间、不读取科学数组来拟合新场，也不把 cached source 字符串当接受来源。
两份完整 pair report 的 cutoff、中心 strip 和实际 source table/cut refs 必须同场一致。

正向完成时 schema 为
`genuine-own-fixed-complete-closed-same-atlas-finite-C2-pair-v1`，status 为
`complete_closed_same_material_atlas_finite_C2_pair_certified`。
输出含十一组件逐项覆盖、公共图册及正重叠、两场实际 collar 分界、所有共同参数、held 平移差及全时 C² 有理上界。

一次未来真实调用的形状如下；这些文件名是必需输入类别，不是已经存在的 positive receipt：

```bash
python topics/visible-flex-held-10pct/scripts/resume_20261128/tail/qr_fixed_complete_closed_pair_c2.py certify \
  --left-source-run OWN1_RUN \
  --right-source-run OWN2_RUN \
  --prefix-pair COMPLETE_PREFIX_CUT_PAIR \
  --tail-pair COMPLETE_CARTESIAN_TAIL_PAIR \
  --left-complete-definition OWN1_DEFINITION \
  --right-complete-definition OWN2_DEFINITION \
  --phase-end 4/5 --held-width 27/50 \
  --outdir FRESH_EXTERNAL_PAIR_DIRECTORY
```

**一次完整有限 pair 差界仍不是 Cauchy 证明。** 当前没有宣称误差已实际下降、存在一个 $C^2$ 极限、极限严格等距，或已完成全域 metric/reach/held/E3 和 README 全部要求。
实际精化链需对真正新返回的同 g 场运行该入口，再与其各自完整 metric/geometry/time/活动证书共同核对；本条不替代这些尚未付的门。

## 8. 本次真实 source-only 返回

最终两源内存编译以及 `--help`、`describe`、`certify --help` 三个 CLI 均真实返回 0，总墙钟 0.24060691900376696 秒，所记录主进程峰 RSS 为 13,568 KiB。
输出目录是本会话独占普通盘的
`dn-work-20261129-a/closed-pair-c2-source-preparation-20261129-c`；完整绝对路径和各回执 SHA 见随附 JSON。
这些调用没有进入 accepted source gate，没有加载实际 pair 或完整场，没有构造核心或执行任何数值模型。
此前草稿的 source-only 回执仍单独保存，未覆盖；最终 source hashes 以本次 `c` 回执为准。
