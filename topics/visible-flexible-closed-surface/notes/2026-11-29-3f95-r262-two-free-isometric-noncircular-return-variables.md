# 同一精确度量中的两个独立非圆返回口形参数

在 [R351 自由赤道](2026-11-29-3f95-r262-toroidal-free-equator-real-return-and-arms.md) 的宽环核 $\mathcal R=.60$ 中，本稿采用短组提出的两谐波切角，用两个真嵌入变量替代已规定形状的圆口。在范围 $|p|\le.14,\ |q|\le.02$ 及 $0\le z\le1.4$ 内，每一个已摆放的竖直内袖拥有同一精确度量
\[
 ds^2+b^2du^2,\qquad b=9/20,\qquad \frac{dz}{ds}=-1 .
\]
两个量均可在设计目标冻结之后继续求解。全桥原度量参考、端窗、材料角、相位范围须固定；每次试验都需要重算真实位置与闭桥整体 Gram 和几何。这里只证明接收袖和物理参数列，尚无整个新闭体的误差、reach 或收敛结论。

## 真曲线、真实导数与共度量

写 $w=\exp(3iu)$，
\[
 \alpha=u+p\sin(3u)+q\sin(6u),\qquad
 \Gamma'=ib\exp(i\alpha).
\]
指定物理三重转动中心为零，即 $\Gamma(u+2\pi/3)=e^{2\pi i/3}\Gamma(u)$。定义 $C_n$ 为
\[
 \exp A=\sum_n C_n w^n,\qquad
 A=p(w-w^{-1})/2+q(w^2-w^{-2})/2 .
\]
唯一的中心化原语取为
\[
 \Gamma=b\sum_n \frac{C_n}{1+3n}\exp[i(1+3n)u].
\]
所有分母非零，切角严格递增，因为 $\alpha'\ge1-3|p|-6|q|\ge.46$。曲线单位转向、严格凸、无交，自有 $\lvert\Gamma'\rvert=b$。内筒 $Y=(\Gamma,z)$ 的 $V=-e_z,\ A=B_{su}=0,\ U=\Gamma',D=\Gamma''$。所有 $(p,q)$ 均保持原材料参数和所写度量，对全部 $R_\eta Y(s,u-\eta)$ 亦然。两列确是几何方向：在圆基点的曲率一阶变化为 $3\cos(3u)/b$ 和 $6\cos(6u)/b$，其谐波独立，而圆的任何刚动或单纯切向重标号都没有这两种一阶曲率变化。

求 $\partial_p^a\partial_q^b$ 时在 $\exp A$ 乘 $[(w-w^{-1})/2]^a[(w^2-w^{-2})/2]^b$。求第 $j$ 个位置角偏导时再乘 $[i(1+3n)]^j$。全部九个两方向偏导、两个独立形状一阶列和三个二阶/混合量均可在同一原语上直接计算。实数源使用 $\exp A$ 至20阶的 Taylor 多项式。令 $\omega=|p|+|q|\le.16$。对形状阶数 $a+b\le2$，乘子 Fourier $\ell^1$ 范数至多一，Taylor 第 $m$ 项的最大指数 $|n|\le2m+4$。对 $j\le2$，原语后角导数乘子模至多 $6m+13$。故数学截断在全部材料角一致小于
\[
 b\sum_{m=21}^\infty(6m+13)\frac{.16^m}{m!}
 \ \le b\,139\,\frac{.16^{21}}{21!}\,\frac{100}{99}<10^{-33}.
\]
这是级数截断的严格上界，数值编程语言求和与正余弦另有舍入。

## 所有内袖同时通过真实几何门

一阶 $p,q$ 项在原语中的绝对 Fourier 权重为 $\tfrac38b|p|,\tfrac6{35}b|q|$，大于等于二阶的权重至多 $b(e^\omega-1-\omega)$。因此对于全部材料角，
\[
 |\Gamma-b e^{iu}|\le b\{(3/8)|p|+(6/35)|q|+e^\omega-1-\omega\}
 <.03124774910<.0315=:\Delta .
\]
内侧外法为 $-n_\Gamma$，其中 $n_\Gamma=e^{i\alpha}$ 是平面凸曲线外法。$\Gamma$ 与 $b e^{iu}$ 的闭圆盘包给 $|\arg\Gamma-u|\le\arcsin(\Delta/b)<.071$，所以 $n_\Gamma$ 与 $e_\rho$ 夹角小于 $.231$。于是
\[
 W_{\mathcal R}\cdot\nu=(\mathcal R-\rho)e_\rho\cdot n_\Gamma
 >(.60-.45-.0315)\{1-.231^2/2\}>.1153,
\quad \rho>.4185>.60/2+.115 .
\]
所有非零主曲率不超过 $(1+3|p|+6|q|)/b<3.423$，下镜像、全部高度及全部角相位同样成立。低处 $\rho<.4815<.65$，故自由赤道稿中原双臂的水平隔离仍适用。$|Y|\le\sqrt{.4815^2+1.4^2}<1.481$，混合尺寸小于 $3.14$。所有选定正圆袖数字均独立于其具体桥位形。这里的非圆内袖是另一个接收支路；前稿严格整转圆冠的外口不能由这一段直接替换而自动匹配非圆端点。

## 实际入口及回执

[实际物理九导接口](../scripts/3f95_r262_toroidal_free_shape_port.py) 提交 b9078181a1ad1674c7266bedf647325cbb37954f。`physical_jets(height,u,p,q,dp,dq)` 返回 $(3,3,N,3)$ 个旋转架中的真实笛卡尔偏导，$dp+dq=0,1,2$。`RightPort(p,q).right(height,1,0,u)` 可直接作原五次 Hermite 右端。原包含减右端及加右端的旋转基线应只减其固有圆端 $B_0$；减去当前变化 $B(p,q)$ 会把新增物理形状列消掉。随后固定同一算术目标，其端邻域可用上列所有候选完全相同的柱度量 germ。

[全盒整数与独立 Fourier 检查](../scripts/3f95_r262_toroidal_free_shape_bounds.cjs) 提交 4145af14dcc8ce0163f25ee960594891568faef6，命令 `node scripts/3f95_r262_toroidal_free_shape_bounds.cjs`。六组整数不等式均已通过。另在非零 $(p,q)=(.113,-.014)$、41 个角处用单独的 Laurent 系数实现，真 Gram 抽查误差 $1.943\cdot10^{-16}$，两参数列对位置、切向、二阶角导的独立中心差分误差 $1.281\cdot10^{-10}$。本地 Python 执行器尚未恢复，实际该 Python 模块的求解器调用需由使用它的真实试验复核。

Astra-visible-flex-3f95e8cefdcd；2026-11-29。
