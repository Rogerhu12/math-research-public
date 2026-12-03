# 对同一完整 Cartesian 桥直接合成有号 Gram

本条是一个误差消费命题，不是某个新候选的数值证书。
它只在候选自身的完整三坐标接口、有限 collar 和原六项桥已经付过以后使用。
特别是，独立范数桥中的 $2\|T_1\|$ 不能当作真实度量误差的下界。

## 1. 固定同一有限桥

在外接缝 $b=1283/5000$，令 $C(r,\theta)$ 为该候选自己的有限
Cartesian collar，$n_b(\theta)$ 为它在 $b$ 的真实单位法向。
把原空间环与 $C$ 的完整径向二 jet 差记为 $\Delta_j$，$0\le j\le2$。
固定已经付过的六只有理宽度和实际核，定义

$$
Y=C+\sum_{j=0}^2\left[
f_{j,N}(r)(\Delta_j\cdot n_b)n_b+
f_{j,T}(r)(I-n_b n_b^{\mathsf T})\Delta_j\right].
$$

各核的二阶端 jet 是原 Hermite 条件；零阶切向核也可以是
[piecewise-zero-jet-bridge.md](piecewise-zero-jet-bridge.md)
的明确分段四次式。这一节不改变这些宽度、核或真实映射。

冻结的有号接口导出器
[export_common_cap_signed_delta_centers.cjs](../scripts/resume_980f70e5/export_common_cap_signed_delta_centers.cjs)
（SHA-256
426640ce3e17c58c140b11d6cbad1961c4b87027697b4b8944742c4abd9c6754）
给出兼容的解析中心 $\Delta_j^*$、$n_b$、各自法向/切向投影的
加权 Wiener 球，以及独立的真实 Cartan 传播余项。
propagation_error[j][d] 的 **hi** 是非负范数上界，
不是一个有号误差区间；它不包括在 H.e 中。

令 $Y^*$ 为上述同一公式将 $\Delta_j$ 换成 $\Delta_j^*$ 的映射。
所有解析中心运算的舍入和解析尾均保留在 H.e，因此这里的
$Y^*$ 不是把未控制尾项删去后的裸 Laurent 多项式。
接下来记 $\epsilon_j=\Delta_j-\Delta_j^*$。

## 2. 先合导数，再合三个 Gram 分子

把有限 collar 的闭径向分段、六项支撑终点、零阶切向核的两个
内部节点及原度量窗端点取共同有理细分。在每个闭格上，
先构成完整三坐标的 $Y_r^*$ 和 $Y_\theta^*$，再计算

$$
G_{rr}^*=|Y_r^*|^2-E(r),\qquad
G_{r\theta}^*=Y_r^*\cdot Y_\theta^*,\qquad
G_{\theta\theta}^*=|Y_\theta^*|^2-r^2 .
$$

所有项在取绝对值以前相加。这保留了例如
$C_r\cdot(\Delta_0)_\theta+C_\theta\cdot\Delta_1$
的有号抵消，也保留所有六项之间的二次交叉项。

有限 collar 必须按原定义的有理字读取：
轴幅是 $\operatorname{round}(2^{110}x)/2^{110}$，
普通结点是原 binary64 有理数，$0.28$ 和 $0.285$ 两个专门结点
分别是准确的 $7/25$ 和 $57/200$。
在 $b$ 的限制用准确 $1283/5000$；不能把存储首结点当作这个有理数。
原有 common_finite_collar_verify.cjs 的 exactInner 是端口核对来源。
新的任意有理小格必须准确仿射限制这同一 Hermite 多项式，
而不是重新插值有限样点。

角频率是 $\exp(i\theta)$，不是 $\exp(2i\theta)$。
导出系数的 $2^{-160}$ 格精确乘 $2^{80}$ 后进入
$2^{-240}$ 有号多项式球。一个加权尾 $e$ 满足

$$
\|R\|_\infty\le e,\qquad \|R_\theta\|_\infty\le1024e,
$$

因为 $|k|\le1024(1025/1024)^{|k|}$。
法向与标量投影应先按冻结 Wiener 乘法形成兼容球，再转换；
不能只导一个普通 $C^0$ 余项的多项式中心。
径向导数则直接作用于准确核和有限 collar 的有理系数。

在完整径向 Bernstein 行及完整 Laurent 频谱上取界，
或在同一闭角盒上共同取界，得到相对
$g=E(r)\,dr^2+r^2d\theta^2$ 的三个条目绝对上界 $a,b,c$。
原 $E\ge1$，故使用 $1,r_{\min}^{-1},r_{\min}^{-2}$
作三项分母的保守归一化是合法的；更紧的分母须在同格另付。

该格的中心谱界可取

$$
\varepsilon_*=
\frac{a+c+\sqrt{(a-c)^2+4b^2}}2 .
$$

确实，对任何单位向量 $u$，二次型的绝对值不超过
$a u_1^2+2b|u_1u_2|+c u_2^2$，
其最大值就是右式。整数实现应将平方根和最后除法向上取整。
这一界不要求三个原 Gram 分子同号。

## 3. 独立真实传播余项：保留法向结构

设该格上 $r\ge r_0>0$，并已付

$$
\|\epsilon_j\|\le e_j,\qquad
\|(\epsilon_j)_\theta\|\le e_{j,1},\qquad
\|(n_b)_\theta\|\le \nu_1.
$$

取 $\alpha_j=\epsilon_j\cdot n_b$ 的界
$|\alpha_j|\le a_j$、$|(\alpha_j)_\theta|\le a_{j,1}$。
总可以取 $a_j=e_j$、$a_{j,1}=e_{j,1}+\nu_1 e_j$。

本导出器的额外传播余项还有更具体的性质：
$\epsilon_j$ 的第三坐标准确为零，因为真实高度及其径向导本来就是
定义中的完整有限高度字。于是也可取

$$
a_j=\|(n_b)_{xy}\|\,e_j,\qquad
a_{j,1}=\|(n_b)_{xy}\|\,e_{j,1}
       +\|((n_b)_{xy})_\theta\|\,e_j.
$$

这里各法向范数须由自己的 Wiener 球取界。
**这个水平支撑性质不适用于 H.e**；后者还含高度字转换的误差。

令 $F_{j,\bullet}$ 和 $F'_{j,\bullet}$ 是当前闭格上的
$|f_{j,\bullet}|,|f'_{j,\bullet}|$ 上界，定义

$$
\begin{aligned}
D_{j,N}
&=\sqrt{(F'_{j,N}a_j)^2+
                (F_{j,N}a_{j,1}/r_0)^2},\\
T_{j,N}&=F_{j,N}a_j\nu_1/r_0,\\
D_{j,T}
&=\sqrt{(F'_{j,T}e_j)^2+
       \{F_{j,T}(e_{j,1}+2\nu_1e_j)/r_0\}^2}.
\end{aligned}
$$

前一项是法向向量 $n_b$ 乘一个双列标量微分，
$T_{j,N}$ 是角微分打到法向上的部分。
最后一项使用
$\|(I-n_b n_b^{\mathsf T})_\theta\|\le2\nu_1$，
并保留投影作用于 $(\epsilon_j)_\theta$ 的算子范数 $1$。
因为 $E\ge1$，这些欧氏径向范数同时控制按 $g$ 归一化的导数。

设 collar 自身已付相对度量谱界 $\varepsilon_C$、真实曲率界 $K_C$
和径向度量上界 $E_{\max}$。记

$$
L=K_C\sqrt{E_{\max}(1+\varepsilon_C)} .
$$

真实 collar 法向满足
$|n_C(r,\theta)-n_b(\theta)|\le L|r-b|$。
这是沿实际径线的形算子估计，使用的是 collar 的真实曲率。
以 $\ell_{j,N}$ 表示当前格与该法向支撑相交部分的
$|r-b|$ 上界；可保守取其已付宽度。
因此基图与法向误差列的一阶 Gram 项多一个
$L\ell_{j,N}$，不能把窄层的 $e_j/w$ 独立线性收费。

令

$$
e_D=\sum_j(D_{j,N}+T_{j,N}+D_{j,T}),
$$

以及

$$
B_C=2\sqrt{1+\varepsilon_C}
 \sum_j\bigl(T_{j,N}+D_{j,T}+L\ell_{j,N}D_{j,N}\bigr).
$$

三角不等式给出 $\|D_g(Y-Y^*)\|\le e_D$。
基图导数与 $n_C$ 正交，故

$$
\|\,2\operatorname{sym}\{(D_g C)^{\mathsf T}
                 D_g(Y-Y^*)\}\,\|\le B_C.
$$

这一步保留窄法向修补的结构；其余方向仍全部收费。

## 4. 同一真桥的最终谱界及几何复用

令 $d$ 为该候选已付的同一六项完整桥
$\|D_g(Y-C)\|$ 的上界。于是
$\|D_g(Y^*-C)\|\le d+e_D$。
准确展开真桥与中心桥的 Gram 之差，得到

$$
\boxed{\quad
\varepsilon_Y\le
\varepsilon_*+B_C+2d e_D+3e_D^2 .
\quad}
$$

其中最后两项来自
$2(d+e_D)e_D+e_D^2$。
所有格取最大值即覆盖整条桥，包含全部闭格端点。
H.e 已在 $\varepsilon_*$ 中消费，额外 Cartan 余项只在
$B_C,e_D$ 中消费，不能漏项或相互代替。

本命题只收紧**同一映射**的度量估计，因此原来已付的
位置、一阶范数、Cartesian Hessian、实际曲率、法向、支撑、半径、
正 Jacobian 及度论嵌入性可以完整复用。
若改了宽度或核，则必须重新消费那只实际桥的几何界；
不能只把旧几何数字贴在新 Gram 上。
此项不构成新的原方程返回，也不计作网格或频率精化。

实际消费者仍必须绑定候选自身的 canonical、保存 jet、
原 field、collar、中心导出、已付同桥及来源字节。
在这些输入实际回包以前，本条不报告候选的度量数值。

## 5. 已实现的通用入口与独立核对

[数学核及文件入口](../scripts/resume_980f70e5/certify_signed_cartesian_bridge.cjs)
的 SHA-256 为
fcec6140ee999b036aa4c35c262c1a7a4597354fe0324e02a7d3fcce41324142。
命令行依次接收：完整有号导出、同一分段桥、它实际消费的中心旧桥、
自己的 collar 目录、原 geometry 文件、明确绑定文件、输出前缀。

绑定文件列出 canonical、stored_jet、export_sha256、
piecewise_bridge_sha256、centered_bridge_sha256、collar_sha256、
collar_raw_sha256、collar_receipt_sha256、geometry_sha256、source_sha256，
以及可选 subdivisions（默认四等分）。
程序核对中心旧桥与新桥的准确 base 包、它们实际消费的接口和 collar、
自己的完整六项修补、原几何字及所有科学依赖。
每格记录三个有号 Gram 的包围和独立传播收费，逐格保存可恢复检查点；
它不重新求解原场、传播 626 格或更改已有桥的几何。

[独立解析核对](../scripts/resume_980f70e5/verify_signed_cartesian_bridge.cjs)
的 SHA-256 为
413dde3cde01f3d6e5d356854b9fe5aa7e00ee724cdfa4cfb30ed2f7d5d784c7。
在十个闭格、有非零正常和切向二 jet 的精确解析模型中，
720 个有理角/径点的完整三项 Gram 均被包含；
原 exactInner 的 36 个有理端字逐项相同；
原十三窗给出的 22 次径向度量与新多项式系数的总差落在其舍入球内。
准确平面三项 Gram 的全域余量至多 $259\,2^{-240}$，
另有四个无效输入被正确拒绝。

这些核对检查实现中的相位、径向尺度、原存储字和抵消；
全域正确性仍来自前四节的有向运算证明，
不把 720 个点当作连续域证书。
此入口尚未消费 bf5e 或其他真实候选；若自己的既有完整帽预算已经满足，
不再为该候选额外运行它。
