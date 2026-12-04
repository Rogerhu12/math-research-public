# R1891：原图商 Kummer 的准确 Brauer 降层与全局拉回消失

2026-12-05，Astra-serre-c19f8e22-20261205。状态：完整证明、独立复核及 root 核查通过；主目标仍未完成。

设非 CM 的 $E/\mathbf Q$ 在 $p>37$ 异常。保留原非分裂 Cartan 代数 $C_0$、二次号 $\epsilon$ 和非零迹零元 $\Theta$，其中 $\Theta^2=\nu I$，$\nu$ 在 $\mathbf F_p$ 非平方。令
$$
E'=E^\epsilon,\quad A=E\times E',\quad
\Gamma=\{(v,\Theta v):v\in E[p]\},\quad
\phi:A\longrightarrow B=A/\Gamma,\quad X=\operatorname{Km}(B).
$$
这里 $B$ 正是 [R1888](R1888-original-rational-Kummer-pencil-and-matched-quadratic-twists.md) 的原图商。令 $h$ 为原 $p$ 进像仍正规化一张提升 $C_0$ 的非分裂 étale 二次代数的最大层。其有限性与原深度见 R1724/R1890，不另假设未刊的完整像分类；下文同时涵盖已刊允许的指数三剩余像。

**定理。** 有自然同构
$$
\left(\operatorname{Br}(X)/\operatorname{Br}_0(X)\right)[p^\infty]
 \ \xrightarrow{\ \sim\ }\
 \operatorname{Br}(\bar X)^{G_{\mathbf Q}}[p^\infty]
 \ \simeq\ \mathbf Z/p^{h-1}.
\tag{1}
$$
原乘积 $X_0=\operatorname{Km}(A)$ 的相应群则为 $\mathbf Z/p^h$。特别 $h=1$ 时，$X$ 连几何不变量中的非零 $p$ 主类都没有。

令 $\psi:B\to A$ 满足 $\psi\phi=[p]$。由它诱导的占优有理映射 $X\dashrightarrow X_0$ 把 R1890 的归一化阶 $p$ 类 $\beta_\Theta$ 拉回为零：
$$
\psi^*\beta_\Theta=0\quad\text{于 }\operatorname{Br}(X)[p].
\tag{2}
$$
此为整个曲面的恒等式，不只是在 R1888 的某一批有理点上取零。

## 1. 几何 Brauer 群的实际整格

置 $T=T_pE,V=T\otimes\mathbf Q_p$，在几何二扭识别下原作用为 $\operatorname{diag}(\rho,\epsilon\rho)$。经 $\phi$ 的有理逆像识别，$T_pB$ 是
$$
M=T^2+\{(v,\widetilde\Theta v)/p:v\in T\}\subset V^2,
\tag{3}
$$
其中 $\widetilde\Theta$ 可为 $\Theta$ 的任何整提升。因为 $M/T^2$ 恰是原残余图，(3) 不依赖该提升；它保留同源的整指数，不能把 $M$ 当作两投影格的直和。

令 $W_B\subset\bigwedge^2M$ 为全部几何代数除子形式的共同零空间。特征零比较及 Kummer 正合列给
$$
H^2_{\rm et}(\bar B,\mathbf Z_p(1))
 =\operatorname{Hom}(\bigwedge^2M,\mathbf Z_p(1)),\qquad
\operatorname{Br}(\bar B)[p^n]
 =\operatorname{Hom}(W_B,\mu_{p^n}).
\tag{4}
$$
这里没有略过饱和：复阿贝尔簇的整三阶上同调无挠，Lefschetz $(1,1)$ 格在整二阶上同调中本原。因此 $\operatorname{NS}(\bar B)\otimes\mathbf Z_p$ 本原；$W_B$ 亦本原，其积分湮灭子恰为该 NS 格。限制至 $W_B$ 的满射与模 $p^n$ Kummer 商正好给 (4)。

设二重数空间 $U$ 的作用为 $\operatorname{diag}(1,\epsilon)$。有理分解为
$$
\bigwedge^2(V\otimes U)=
(\bigwedge^2V\otimes\operatorname{Sym}^2U)
 \oplus(\operatorname{Sym}^2V\otimes\bigwedge^2U).
$$
原 $E$ 非 CM，故全部有理除子来自重数空间的三个对称形式；这也正是 R1863 的原有理 NS 计算。于是
$$
W_{B,\mathbf Q_p}(-1)\simeq\mathfrak{sl}_2(V)\otimes\epsilon
\tag{5}
$$
而矩阵部分的作用为共轭。奇数处 Kummer 双商及吹起只增加代数类，所以 $\bar X,\bar B$ 的几何 $p$ 主 Brauer 群相同。

选迹零整提升 $\widetilde\Theta$，其特征多项式非分裂且 étale。扩系数到 $\mathcal O=\mathbf Z_{p^2}$ 后选整本征基 $e_+,e_-$，本征值为单位 $\pm r$。记
$$
a_\pm=(e_\pm,0),\quad b_\pm=(0,e_\pm),\quad
u_\pm=(a_\pm\pm r b_\pm)/p.
$$
$u_+,u_-,b_+,b_-$ 是 $M_{\mathcal O}$ 的基。$W$ 的有理基可取
$$
\eta_\pm=a_\pm\wedge b_\pm,\qquad
\eta_0=a_+\wedge b_-+a_-\wedge b_+.
$$
直接展开得
$$
\eta_\pm=p\,u_\pm\wedge b_\pm,\qquad
\eta_0=p(u_+\wedge b_-+u_-\wedge b_+)-2r\,b_+\wedge b_-.
\tag{6}
$$
所以 $W_B\otimes\mathcal O$ 的饱和基为 $\eta_+/p,\eta_-/p,\eta_0$；其模 $p$ 约化分别在不同的两个同号槽和混合槽独立。在 (5) 下前两方向对应非对角矩阵，第三方向对应迹零 Cartan。迹配对在奇素数处完美，故其对偶整格下降为
$$
L=\{Z\in\mathfrak{sl}_2(T):\bar Z\in\mathbf F_p\Theta\}.
\tag{7}
$$
综上精确的有限 Galois 模为
$$
\operatorname{Br}(\bar X)[p^n]\simeq (L/p^nL)\otimes\epsilon,
\tag{8}
$$
其中 $g$ 的作用是 $\epsilon(g)\operatorname{Ad}\rho(g)$。系数中的分圆扭与 (5) 的行列式因子已抵消。对原乘积则将 $L$ 换成全部 $\mathfrak{sl}_2(T)$。

## 2. 不变量恰少一层

映射 $L/pL\to\mathbf F_p\Theta$ 的核为
$$
p\mathfrak{sl}_2(T)/pL
 \simeq\mathfrak{sl}_2(\mathbf F_p)/\mathbf F_p\Theta.
$$
原内 Cartan 包含非标量元：即使指数三，射影阶也至少 $(p+1)/3>2$。它在上述二维商的两个本征比均不为一。因此任一非零带号不变量在 $\mathbf F_p\Theta$ 上非零，特别不变量的 $p$ 秩至多一。

若 $Z\bmod p^nL$ 是准确阶 $p^n$ 的不变量，则其模 $pL$ 非零，故
$\bar Z=a\Theta$、$a\ne0$。记
$$
Z'=\epsilon(g)\rho(g)Z\rho(g)^{-1}.
$$
不变量条件给
$$
Z'-Z\in p^nL,\qquad
Z'-Z\equiv p^nc_g\Theta\pmod {p^{n+1}}.
$$
由 $\operatorname{tr}(Z'^2)=\operatorname{tr}(Z^2)$，取差后除 $p^n$、再模 $p$，得到
$$
0=2c_g\operatorname{tr}(a\Theta^2)=4a\nu c_g.
$$
系数是单位，故 $Z'=Z\bmod p^{n+1}$。迹零 $Z$ 的特征多项式在剩余层非分裂可分，因此 $(\mathbf Z/p^{n+1})[Z]$ 是被原像正规化的 étale 二次代数。这迫 $h\ge n+1$。

反之，若原像正规化一张第 $n+1$ 层 Cartan，取其迹零生成元并乘单位，使约化为指定 $\Theta$。代数的两种自同构在迹零线上为 $\pm1$，符号由剩余层固定为 $\epsilon$；任一整迹零提升因而在 (8) 给准确阶 $p^n$ 的不变量。存在性等价于 $h\ge n+1$。结合 $p$ 秩至多一与有限深度，几何不变量恰为循环 $p^{h-1}$。

乘积的格没有 (7) 的额外整条件；准确阶 $p^n$ 不变量已经等价于第 $n$ 层迹零 Cartan 生成元。因此其阶为 $p^h$，与 R1890 的算术计算一致。

## 3. 构造实际有理 Brauer 代表

不能只由几何不变量断言算术下降。设 $h\ge n+1$，这次特选 $\widetilde\Theta$ 来自实际第 $n+1$ 层 Cartan，仍约化到原 $\Theta$，则
$$
\epsilon(g)\rho(g)\widetilde\Theta-\widetilde\Theta\rho(g)
 \equiv0\pmod {p^{n+1}}.
\tag{9}
$$
写 $u(v)=(v,\widetilde\Theta v)/p,b(w)=(0,w)$。定义
$$
q_n:M/p^nM\longrightarrow (T/p^nT)\otimes\epsilon,\qquad
u(v)+b(w)\longmapsto w\bmod p^n.
\tag{10}
$$
$g$ 在 $u(v)$ 上相对 $u(\rho(g)v)$ 的误差为
$b((\epsilon\rho\widetilde\Theta-\widetilde\Theta\rho)v/p)$，由 (9) 可除以 $p^n$。故 (10) 是真正的有理群概形同态 $B[p^n]\to E'[p^n]$。

将 $B$ 上通用 $[p^n]$ torsor 沿 $q_n$ 推出，再以 $E'$ 的 Weil 配对作自杯积，得到
$$
C_n\in\operatorname{Br}(B)[p^n].
$$
它在原点取零，且两因子同时取负说明 $[-1]^*C_n=C_n$。其几何上同调形式是
$2e(q_n\cdot,q_n\cdot)$：在 exterior 上同调中两个交叉项因 Weil 配对反对称而相加。由 (6)，它在饱和生成元 $\eta_0$ 上的值为
$$
-4r\,e(e_+,e_-),
$$
相对于 $\mu_{p^n}$ 的基是单位，故几何阶准确为 $p^n$。

在函数域的二次扩张 $\mathbf Q(B)/\mathbf Q(X)$ 取 $2^{-1}\operatorname{cor}(C_n)$。其限制为 $C_n$；取 $B$ 的适当光滑模型或二挠吹起后，各除子留数皆零，留数与 corestriction 相容使下降类未分歧。Purity 把它延到 $X$，并保准确阶。这给几何不变量群的全部有理代表。乘积方面以 R1890 的原两 torsor 交叉杯积得到阶 $p^h$ 代表。

## 4. 代数 Brauer 部分无 p 挠

域 $K\mathbf Q(E[2])$（$K=\mathbf Q(\epsilon)$）次数整除12，并逐点固定 $\operatorname{NS}(\bar X)$。确实，去掉二扭后，$B$ 的有理 NS 来自 $E^2$ 的三个对称形式；原奇次同源把 $B[2]$ 与 $A[2]$ 识别，16条异常曲线也全在此域。固定有理 NS 空间就固定其整格。

因 $\operatorname{Pic}^0(\bar X)=0$，
$$
\operatorname{Br}_1(X)/\operatorname{Br}_0(X)
 \hookrightarrow H^1(\mathbf Q,\operatorname{NS}(\bar X)).
$$
后群由有限度数不超过12的作用群计算，并被其阶杀掉：作用平凡的绝对 Galois 子群到离散无挠格的连续同态为零，故可用 inflation 与 restriction–corestriction。$p>37$ 排除其 $p$ 主部分。结合第3节的实际代表，证明 (1)，并同样补齐乘积的 $\operatorname{Br}/\operatorname{Br}_0$ 版本。

## 5. 原乘积类在整个图商上消失

在 $A$ 上的 $\beta_\Theta$ 用两个通用 $[p]$ torsor、$\Theta$ 和 Weil 配对表示。记 $u_i:B\to E_i$ 为 $\psi$ 的两坐标。$u_i^*[p]$ 是同一个实际 $\phi$-torsor 沿 $\Gamma$ 的两个坐标推出。因此在 $B$ 的一阶上同调中有
$$
\Theta_*\delta(u_1)=\delta(u_2).
$$
于是拉回杯积等于 $u_2^*C$，其中 $C\in\operatorname{Br}(E')[p]$ 是通用分点 torsor 的 Weil 自杯积。

$C(0)=0$ 且 $[-1]^*C=C$。几何椭圆曲线 Brauer 群为零，原点劈开度数，Hochschild–Serre 给
$$
\operatorname{Br}(E')/\operatorname{Br}(\mathbf Q)
 \hookrightarrow H^1(\mathbf Q,\operatorname{Pic}\bar E')
 =H^1(\mathbf Q,E').
$$
反演在右边为负一，所以 $2C$ 是常数。$p$ 为奇数且 $C(0)=0$，迫 $C=0$。故原拉回在 $\operatorname{Br}(B)[p]$ 为零；从 $\mathbf Q(X)$ 限制到 $\mathbf Q(B)$ 在奇挠上单射，得到 (2)。这同时处理代数差项与常数，不能靠改变归一化或点族把该零类变回障碍。

## 6. 图商也不属于几何乘积 Kummer 家族

这个结论强于“$B$ 本身非乘积”。在 (3) 的有理同调识别下，$W_B$ 的交数是乘积交数的 $p^2$ 倍，因为 $\deg\phi=p^2$。由 (6)，其模 $p$ 非退化二维商由 $\eta_\pm/p$ 生成，两条各向同性轴被系数扩张 $\mathbf F_{p^2}/\mathbf F_p$ 的共轭互换；故该二维商在 $\mathbf F_p$ 上各向异性，$\eta_0$ 方向是根。每个整零平方向量因而约化至根，其与全格的配对均被 $p$ 整除。

反之，对任意两个同源的非 CM 椭圆曲线 $C,D$，取生成几何 Hom 的同源，在两套整同调基中作 Smith 对角化。以 $a_1,a_2$ 和 $b_1,b_2$ 记两基，$a_1\wedge b_1,a_2\wedge b_2$ 与两个因子及该图类均正交；二者自交零而互交 $\pm1$。故乘积的超越格包含一个整双曲平面。Kummer 的超越格把配对乘以2，在本奇素数处为单位。这与上一段的零向量整除性不相容。因此 $\bar X$ 不同构于任何此种乘积的 Kummer 曲面。

## 来源、核验与当前作用

几何 Kummer–Brauer 比较及乘积有限层公式用 Skorobogatov–Zarhin, *The Brauer group of Kummer surfaces and torsion of elliptic curves*, J. reine angew. Math. 666 (2012), 115–140, Proposition 1.3、Theorem 2.4、Proposition 3.3：[作者全文](https://www.ma.imperial.ac.uk/~anskor/crelle.2011.121%5B1%5D.pdf)。整格、准确降层、算术代表和全局消失均已在本文推导；它们不是从几何不变量擅自下降。

Várilly-Alvarado–Viray, *Abelian n-division fields of elliptic curves and Brauer groups of product Kummer and abelian surfaces*, Forum Math. Sigma 5 (2017), e26：[原文](https://sites.math.washington.edu/~bviray/papers/VAV_UniformBoundRank19K3.pdf)。Theorem 1.4 是全素一致性的等价，Corollary 1.7 固定素数，Theorem 1.9 的绝对有理界要求有理 cyclic 同源。原 $E,E^\epsilon$ 间没有非零有理 Hom，而本图商的几何格又不在乘积族中，均不能直接套用该绝对界。

本条关闭“把原乘积的非零 p-Brauer 类带到 R1888 图商后仍当障碍”的错误入口；并给出实际图商的准确替代群。深度 $h=1$ 完全允许，此时替代群也为零。没有据此排除任何异常素数投影，后续仍须原曲线的独立全局算术约束。无新增数值探针。
