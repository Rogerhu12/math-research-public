# R1928：一个反型投影有挠时，原有理 j 的全高度

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。以下为从 R1917、R1919 重建的证明。全高度包括有理分母及实绝对值。

令 $p>37$ 为素数，$E/\mathbf Q$ 非 CM 且其模 $p$ 像包含于非分裂 Cartan 正规化子。用 R1917 的 $Y=X_{\rm ns}^+(p)$、$H=\ker(\operatorname{sgn}_2\varepsilon_p)$、$X=X_H$、覆盖对合 $s$。原点 $P_Y$ 在 $X$ 上的提升 $P$ 定义于 $[L:\mathbf Q]\le2$，角色恰为 $\chi=\delta_2\varepsilon_p$。记 $d_P=[P-sP]\in J_X(L)$。任取 R1917 的一个双负、准确水平 $4p^2$ 的有理 Hecke 简单因子 $A_f$。本文的假设是 **$d_P$ 在这个因子上的像为挠**。这一定义不依赖在有理同源类中选取的非零投影。充分条件为 $L(A_f^\chi,1)\ne0$。下述常数均为绝对的。

**结论（已证）**。写 $j(E)=a/b$，$b>0$，$(a,b)=1$。则

$$
 h(j(E))=\log b+\log^+|j(E)|\ll p^2\log p .
 \tag{1}
$$

对整 $j$ 同样成立，此时第一项为零。非整与整两种情形都允许 $L=\mathbf Q$，且不限制 $\chi$ 的导子。若高度超过绝对门槛，则所有此类有理简单因子的原像都非挠。不能从一个未指定的扭有秩零或从 R1917 的一个非挠像推导本条的有挠假设。

## 1. 同一尖点的型域迹

置 $m=2p$，$N=N_{\rm ns}(p)$，$U$ 为标准上幺幂群。对 $\psi(u_x)=\zeta_p^x$ 及有限型 $\pi$，置
$$
 e=|N|^{-1}\sum_{n\in N}\varepsilon_p(n)n,\quad
 u_\psi=p^{-1}\sum_x\psi(-x)u_x,\qquad
 \alpha_{\pi,\psi}=p|N|\operatorname{tr}_{\pi}(u_\psi e).
$$
在每个满标记尖点取 R1919 §§1–2 的参数 $x$。对 $f$ 每个系数嵌入，使用该尖点归一化的平移微分 $h_x$（$dx$ 首系数为一），而非在另一尖点对它作代数共轭。其 $\omega=e u_\psi h_x$ 属于该嵌入在 $X$ 的反型，在 $dx$ 下首系数为 $\alpha_{\pi,\psi}/(p|N|)$。这是 $u_\psi e u_\psi=\operatorname{tr}(u_\psi e)u_\psi$ 及首槽投影公式。改变尖点把 $U$ 共轭、$\psi$ 换成 $\psi^t$；Cartan 在线上传递且保 $e$，余下为上三角共轭。可以选取传送自标准尖点的参数，保上述首系数。以下每次在同一所选尖点、同一加性角色上改变系数嵌入。

设 $F$ 为 $\pi$ 的普通特征标域。R1919 §2 的有理满标记群作用使 $h=f|_2\operatorname{diag}(1,m)$ 的群轨道在 $K_f$ 上生成表示，复化恰为 $\operatorname{sgn}_2\boxtimes\pi$（$T$ 不变线重数一）。故 $F\subseteq K_f$，任何 $F$ 的嵌入都由某个 $f^\sigma$ 实现。群角色取值落在 $\mathbf Q(\zeta_{p^2-1})$：半单阶整除 $p^2-1$，非半单在中心平凡后为幺幂而其非平凡次幂共轭。因此 $F$ 与 $\mathbf Q(\zeta_p)$ 线性无交，且 $[F:\mathbf Q]\le p^2$。令
$$
 B_\psi=\sum_{\tau:F\hookrightarrow\mathbf C}\alpha_{\pi^\tau,\psi}
 \in\mathbf Z[\zeta_p],\qquad
 D=|N_{\mathbf Q(\zeta_p)/\mathbf Q} B_\psi|.
$$
整数性来自群特征标求和；迹中固定 $\psi$。每个复嵌入下每一被加项都在 $(0,p|N|]$，因为两个算子为正交投影、幺幂槽秩一，非零由 R1919 §1 的共轭及 $\langle C,U\rangle=G$。故
$$
 1\le D\le([F:\mathbf Q]p|N|)^{p-1},\qquad
 B_{\psi^t}\ge([F:\mathbf Q]p|N|)^{-(p-2)}\quad(t\in\mathbf F_p^\times).
 \tag{2}
$$
特别地，每个实际复尖点有一个可依该尖点选择的 $f^\sigma$ 和相应 $\omega$，其 $dx$ 首系数绝对值至少 $\exp(-C p\log p)$。参数乘单位根只改变绝对值。这里未把 $K_f$ 的嵌入强行取作固定 $\psi$ 的自同构；先选取共轭形式，再对它施加指定 $u_\psi$。

## 2. 全部有限位

若 $q\mid b$，Zywina 定理 1.5 与 R1917 §2 给 $q\ne p$、$q\equiv\pm1\pmod p$、$p\mid v_q(b)$，因而 $q\ge2p-1$ 且 $q\nmid p|N|$。在原局部域解扭后 $P$ 与 $sP$ 同归一个分歧尖点，$A_f$ 约化核无挠（$e\le2<q-1$），故原投影为零。任意放大定义满标记的域以后这个零关系保持。宽 $m$，$v_q(x(P))=t=v_q(b)/m\ge1/2$，赋值规定 $v_q(q)=1$。

对 §1 中每一个 $\sigma$，未除 $q$ 的整群环作用保持 $h_x$ 的处处 $q$ 整性，故写 $\omega=(a_1+a_2x+\cdots)dx$ 时各 $a_n$ 整。令 $F_f(R)=\mathrm{pr}[R-sR]$。在该尖点处 $F_f=0$，在 $P$ 处也为零，且 $F_f^*\Omega^1(A_f)$ 含 $\omega$。因此拉回的形式阿贝尔对数为同一零常数项原函数，有 $\sum_{n\ge1}a_n x(P)^n/n=0$。无需商上的微分整。对 $n\ge2$ 有 $(n-2)t\ge v_q(n)$，迫 $v_q(a_1)\ge t$。全部 $\pi^\tau$ 于此处用同一 $\psi^u$ 且可同时在一个代数闭包中取系数；故 $v_q(B_{\psi^u})\ge t$。余处均整，$B_{\psi^u}$ 的普通范数仍为 $D$，从而
$$
 b\mid D^{2p},\qquad \log b\ll p^2\log p .
 \tag{3}
$$
无分母时直接取 $b=1$。有限位步骤仅将 R1919 的局部微分用于同一有理简单因子的所有系数嵌入。

## 3. 小范数、整系数的同源对应

以下构造 $V\in\mathrm{End}_{\mathbf Q}(J_X)$，其作用在 $A_f$ 整包上是同源，在其它简单 Hecke 包上为零，在 Petersson–Hodge 度量的算子范数至多 $\exp(Cp\log p)$。该度量由 $\|\eta\|^2=(i/2)\int_X\eta\wedge\bar\eta$ 的对偶给出。这里「整」指实际阿贝尔簇同态，因此保存 $H_1(X,\mathbf Z)$。

取模 $m$ 的满标记曲线去标量、保全部 Weil 配对分支，记为 $\widetilde X$；几何上允许不连通。标记变换群 $G=S_3\times\mathrm{PGL}_2(\mathbf F_p)$ 全部定义于 $\mathbf Q$，$r:\widetilde X\to X$ 为相应商。去掉 $j=0,1728,\infty$ 后，$\widetilde X\to X(1)$ 是几何 $G$-主挠子；几何一般纤维是一份正则 $G$ 集。穿三点球面收缩到两环图，其提升的复一次胞上链为 $\mathbf C[G]^2$。紧化曲线的一阶上同调嵌入去点曲线的一阶上同调，后者为一次上链的子商。有限群特征零半单性给固定 $\rho=\operatorname{sgn}_2\boxtimes\pi$ 的重数至多 $2\dim\rho\le2(p+1)$。每个 **单独的复** 新形式 $g$ 若型为 $\rho$，就在该上同调贡献一份 $\rho$，远 Hecke 系统不同则直和。于是固定 $\pi$ 的反型系统个数 $\ll p$；这是控制接下来乘积长度的地方。

在 $X$ 上用 R1919 §2 的远 Hecke 整对应 $T_n$，$(n,m)=1$。它与满级标记群交换，准确新形式特征值是 $a_n(g)$。用一个整数线性组合 $T=\sum_{n\le K,(n,m)=1}t_n T_n$ 分离反型中 **所有** 复系统，可以取 $K=O(p^2)$、$|t_n|\le p^C$。理由是准确水平 $m^2$、平凡 nebentype 给 $a_n(g)=0$ 若 $n$ 与 $m$ 不互素；特征零价数公式给不同 $g$ 的某个不同系数指标 $\le[\mathrm{SL}_2(\mathbf Z):\Gamma_0(m^2)]/6+1$（也可乘遍陪集后用级一价数公式）。反型共 $O(p^2)$ 个系统；有限网格 $\{0,\ldots,M\}^K$ 上每个不同之差的一条非平凡线性方程占比至多 $1/(M+1)$，取 $M$ 大于系统对数。各 $T_n$ 是有限拉推的和，两个投影的总度数为 $\sum_{d\mid n}d$（在远处按标准 Hecke 对应计复合指标），故其 Hodge 算子范数至多此数：拉回的范数是度数平方根、推下为伴随。由此 $\|T\|\ll p^C$，各 $\lambda_g=\sum t_na_n(g)$ 为共轭大小 $\le p^C$ 的实代数整数。

令 $S_\rho$ 为具有此精确复有限型的反型系统（含 $f$），
$$
 Q_f(Z)=\prod_{g\in S_\rho,\ g\ne f}(Z-\lambda_g),\qquad
 B_\rho=r_*\Big(\sum_{u\in G}\operatorname{tr}_\rho(u^{-1})u\Big)r^*.
$$
因 $\rho$ 定义于 $K_f$，$S_\rho\setminus\{f\}$ 被固定 $K_f$ 的自同构保持，故 $Q_f\in\mathcal O_{K_f}[Z]$。$B_\rho$ 在 $r^*$ 后的 $\rho$ 部为 $\deg(r)|G|/\dim\rho$ 倍、在其它型为零，这是中心特征标正交及 $r_*r^*=[\deg r]$；对偶表示的约定无碍，此处的 $\rho$ 自对偶（平凡中心的二维有限线性群型的特征值表或元素与其逆在射影群共轭）。定义
$$
 V=(1-s)\sum_{\sigma:K_f\hookrightarrow\mathbf C}
   \big( B_\rho\,Q_f(\lambda_f)\,Q_f(T)\big)^\sigma .
 \tag{4}
$$
展开为 $r_*u r^*$ 与 $T^i$ 的整数线性组合，因为每一系数是代数整数的普通迹。$s$、有限标记作用及 $T$ 的相应中心对应彼此交换；全部是有理对应。先限制 $s=-1$，再限制到指定有限型，最后由 $Q_f(T)$ 消去同型的其余系统，每个目标嵌入留下非零实数平方 $Q_f(\lambda_f)^2$ 的正倍数。$s=+1$ 处由 $1-s$ 消去。复嵌入总数 $\ll p^2$，$\|B_\rho^\sigma\|\le\deg(r)|G|\dim\rho\ll p^C$，每个乘积只有 $O(p)$ 个范数 $\le p^C$ 的因子。因而 $\|V\|\le\exp(Cp\log p)$。$VJ_X$ 为目标有理 Hecke 包的阿贝尔子簇，它与标准 $A_f$ 远 Hecke 相容地有理同源。这条同源也可直接选为远 Hecke 等变：记 $r_T:\widetilde X\to X_T\simeq X_0(m^2)$ 为分裂 Cartan 商。各 $r_* u r_T^*$（$u\in G$）都定义于 $\mathbf Q$ 且与远 Hecke 交换。在微分的逆向映射中，把 $X$ 的一个 $f$ 型反型向量提升到 $\rho$，其 $G$ 轨道张满 $\rho$；$T$ 不变线非零，故某个 $u$ 将它投到非零 $T$ 不变向量。该对应因此从标准 $f$ 部到 $B$ 非零（可后复合 $V$）；两端均为同一系数域次数维数的有理简单包，故为有理同源。参数方向反过来时取转置对应也得相同结论。此说明仅用 R1917 的反型重数一和 R1919 §2 的满级实现。某一投影有挠即 $Vd_P$ 有挠。

## 4. 有挠点的有界算子消子

在未扭的 $B=VJ_X$ 上工作。$B$ 与标准模阿贝尔簇 $A_f$ 有理同源，故在 5 好约化，且 $Vd_P\in B(L)$。在其特殊纤维上，标准远算子满足 $F^2-T_5F+5=0$，$F$ 为 5 次 Frobenius。这是在 $J_0(4p^2)$ 上的 Eichler–Shimura 关系（平凡 nebentype），经远 Hecke 相容有理同源移到 $B$；好约化同态可约化，且特殊纤维的同态群无整数挠，故实际的整等式成立。亦可在 $\ell$-进有理 Tate 模上按每个 $f^\sigma$ 使用特征多项式，再由自同态作用忠实得到该等式。

在 $w\mid5$，$e(L_w/\mathbf Q_5)\le2<4$，好约化核在 $L_w$ 中无挠（包括 5 部；R1917 §2 的形式群证明）。剩余域包含于 $\mathbf F_{25}$，故 $F^2$ 固定约化的挠点 $t$；于是 $T_5Ft=6t$、$T_5t=6Ft$。因此
$$
 W=(T_5^2-36)V\in\mathrm{End}_{\mathbf Q}(J_X),\qquad W d_P=0 .
 \tag{5}
$$
所有目标复嵌入上 $|a_5|\le2\sqrt5<6$，故 $W^*$ 在同一目标微分包仍双射，$\|W\|\le\exp(Cp\log p)$。这步保留实际有理挠点的阶所含的所有素数。若 $d_P$ 投影本已为零，可直接用 $W=V$。

## 5. 全 Jacobian 的整周期下界

设 $Z\to\mathbf P^1(\mathbf C)$ 是连通、度 $\mu$ 的有限覆盖，分支值在固定三点 $0,1728,\infty$。其 Jacobian 的任意非零整周期，在上节的 Hodge 对偶范数中至少为 $c/\mu$，其中 $c>0$ 绝对。

为证明该界，在穿三点球面上选固定光滑加厚的两环图，位于避开三点的紧集。它的提升为 $\mu$ 顶点、$2\mu$ 边的图。取生成树，每条非树边及树上连接其端点的唯一路径给一简单图闭路（允许单环），长度至多 $\mu+1$。这些闭路张成去点曲面一阶整同调，其像张成 $H_1(Z,\mathbf Z)$。在提升的固定边条与顶点圆盘内平滑闭路，各顶点只经过一次。每种转弯取基底模型上的一种固定光滑弧；类型有限。故每个闭路有嵌入窄管，由至多 $O(\mu)$ 个固定模型图表拼成，在各图表中横向坐标 $t\in(-c_0,c_0)$ 与固定背景度量一致有界。具体可在每一条边条及每种转弯选固定带坐标的嵌入矩形，靠端点的带坐标取成相同，提升后逐段粘合；不同边、不同顶点内部分离，简单闭路保证其带嵌入。取紧支撑 bump $\phi$ 且 $\int\phi(t)dt=1$，闭一形式 $\phi(t)dt$ 延零为 $Z$ 上的光滑闭形式，是该闭路的 Poincaré 对偶。其 $L^2$ 范数 $\ll\sqrt{\mu+1}$；计算只在管内，用基底背景度量的保角拉回，故在曲面 Hodge 范数下同样成立。该类的实谐代表 $\theta$ 范数至多此数。给定非零 $z\in H_1(Z,\mathbf Z)$，交配对完备，某个上述生成闭路与它相交非零，故 $|\int_z\theta|\ge1$。取以 $\theta$ 为实部的全纯形式，范数至多常数倍 $\|\theta\|_{L^2}$，得到所称界，实际上可得 $c/\sqrt{\mu+1}$。这里检验的是整周期在全部全纯微分上的同一泛函。

对 $Z=X$，$\mu=p(p-1)$。每个尖点 $C$ 宽均为 $m=2p$ 且 $sC=C$。在选定 $C$ 的参数 $x=\exp(2\pi i z/m)$ 下，$\Im z>1$ 给嵌入圆盘 $|x|<\exp(-2\pi/m)$，绝对地包含半径 $3/4$ 的盘（$p>37$）。这来自整数矩阵的非抛物元不把两个高度大于一的点等同。任单位 Hodge 范数的微分 $\eta$ 限制到这个固定半径的盘，其系数在 $|x|\le1/2$ 有绝对上界（圆盘上 $L^2$ 均值估计）。因此在该圆盘取从 $C$ 到 $P$ 的路径，若 $|x(P)|\le1/2$，则
$$
 z_P(\eta)=\int_C^P(1-s^*)\eta,\qquad \|z_P\|\le C_1 |x(P)|.
$$
它是 $d_P$ 的一个具体复对数，因为 $s$ 固定尖点。由 (5)，$Wz_P$ 是 **一个全 $J_X$ 的整周期**。若 $|x(P)|<\exp(-C_2p\log p)$，取足够大绝对 $C_2$，则 $\|Wz_P\|<c/\mu$，从而 $Wz_P=0$ 作为整个对偶空间中的向量。$W^*$ 在目标反型包上双射，$s^*$ 在此为负，故
$$
             \int_C^P\omega=0
 \quad\text{对该包每一个复嵌入的每一个反型微分均成立。}
 \tag{6}
$$
(6) 是选定同一路径上在 $\mathbf C$ 中的等式。单个形式的周期群未必离散，无须给它单独选 Shimura 周期。

## 6. Cauchy 余项与实绝对值

取 §1 在此尖点选出的嵌入和微分 $\omega=g(x)dx$，$|g(0)|\ge\exp(-C_3p\log p)$。在标准化的同一坐标圆 $|x|=1/2$ 上有 $|g(x)|\le p^{C_4}$，可直接依 R1926 §3 的短代表论证：任满级群元先用 $T$ 的行列式补偿回标准配对分支，再取系数 $O(m^3)$ 的 $\mathrm{SL}_2(\mathbf Z)$ 代表 $\gamma$；因此每项是归一化 $h=f^\sigma(z/m)/m$ 的斜线变换（也可取系数共轭）。在此圆上取 $0\le\Re z\le m$、$\Im z=m\log 2/(2\pi)$。于是 $\Im(\gamma z/m)=\Im z/(m|cz+d|^2)\gg m^{-8}$，且 $|cz+d|^{-1}\ll1$。由 $|a_n(f^\sigma)|\le d(n)\sqrt n\le2n$ 得 $|f^\sigma(w)|\ll(\Im w)^{-2}$。从 $2\pi i h(z)dz$ 换成 $dx$ 的因子是 $m/x$，在此圆为 $O(m)$。有限群平均的项数是 $p^{O(1)}$，系数绝对值至多一。故全部嵌入的上界一致；这只使用一个固定半径的圆。

Cauchy 给 $\int_0^x g(u)du=g(0)x+O(p^{C_4}|x|^2)$（$|x|\le1/4$）。因 $P$ 非尖，$x\ne0$。若 $|x|<\exp(-C_5p\log p)$，同时满足 (6) 和首项严格大于余项，矛盾。实嵌入取 $j$ 的标准基本域代表；$\Im z\le1$ 的紧部有 $|j|=O(1)$，其余归于相应尖点，有 $j=x^{-m}+O(1)$（标准 $q=x^m$，$\Im z>1$）。故
$$
                 \log^+|j(E)|\ll p^2\log p .
$$
与 (3) 相加得到 (1)。

## 7. 两项直接应用

在 R1920 的原导子区，若 $\chi$ 为奇导虚二次字符、$p\nmid D=\operatorname{cond}\chi$ 且 $D\le c p^4/(\log p)^4$，则该记录的一次矩给双负新包的一个中央非零。二次扭的临界值零性在系数嵌入下同时成立（R1919 末段的有理模符号说明），故对应有理简单商秩零。于是对这样的原数据，整与非整均满足 (1)。

另外，若实际 $\delta_2=1$ 或 $\chi_{-4}$，则所有充分大的 $p$ 都有
$$
             j(E)\in\mathbf Z,\qquad \log\max(1,|j(E)|)\ll p^2\log p .
$$
证明使用 [R1923](../results/R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md) 的互补判别式覆盖 $X^0=X_{A_3\times N}$。R1923 已证整性，其 §§2–3 的矩在这些真实 $\delta_2$ 上给一个真正的 $(-,+)$、$4p^2$ 新商中央非零。可以取来自非平凡偶 $\mu$ 的主系列型（对所有充分大的 $p$ 均存在）。实际扭为 $\delta_2$，所以 $X^0$ 上原差点在所选商投影有挠。为核对 (1) 的证明在本覆盖上的输入，R330 给 $X^0$ 各尖宽 $2p$，均由对合固定，几何指数仍为 $p(p-1)$，准确反型谱有重数一。§1 换 $e$ 为 $|N|^{-1}\sum_{n\in N}n$。若所有非平凡 $u_\psi e$ 为零，则 $e\pi\ne0$ 的像被 $U$ 及 $C$ 同时固定，二者生成整个群，矛盾于所选主系列型非平凡；固定型域且循环搬动 $\psi$ 的共轭说明每个 $\psi$ 均非零。因而 (2) 的正性、同一点首槽下界全保留。§3 只将 $r$ 换成到 $X^0$ 的商，$s=-1$ 先选出真 $(-,+)$ 新空间；规范化满标记、固定型计数、迹整性及 $T_5$ 消子未变。在 §5 的整周期论证中 $\mu$ 相同。§6 遂给所称实界。这个推论只用已支付的两个实际角色，不需要关于这些曲线的另一扭的秩假设。

## 8. 同一曲线上的全部大异常深度

若同一原 $E,p$ 满足 (1)，对它的每个异常素数 $q>37$，令 $b_q$ 为非分裂 Cartan 正规化子的最大真实层深度。Serre 开像定理使这些深度有限。对全部充分大的这个 $p$，有
$$
 \sum_{q\ge p}b_q\le2.
$$
若左边至少三，选择总深度恰三的有限子乘积 $M=\prod q^{e_q}$；涉及至多三个不同 $q$，真实商二次域的合成次数至多八。[R1838](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) 的整层周期界给
$ p^3\le M\ll h(j)+1\ll p^2\log p$，矛盾。因此此范围若有另一个 $q\ge p$，则 $p,q$ 深度均一，且同理 $pq\ll h(j)+1$，所以 $q\ll p\log p$。

对第7节的两个固定二挠符号，可取其最小充分大异常素数作为 $p$，从而同一条曲线的所有充分大异常深度之和至多二。该结论不禁止变化曲线各自只有一个随曲线增大的异常素数，不是绝对异常素数上界。

## 来源与范围

- [R1917](../results/R1917-original-nonintegral-sign-twist-Prym-and-non-CM-newquotients.md) §§1–3 与 [R1919](../results/R1919-original-nonintegral-denominator-divisibility-and-all-anti-packet-ranks.md) §§1–3 给原差点、远 Hecke 相容识别及尖点首槽。R1917 的几何构造对整 $j$ 的原点也成立，原非挠证明才需要分母。R1926 的 CM 接触假设未用于本文。
- Pietro Mercuri、René Schoof，*Modular forms invariant under non-split Cartan subgroups*，Math. Comp. 89 (2020)，命题 5.1–5.2、§6。满标记先保全部分支，特征域含于新形式系数域；本文的 $2p$ 推广由 R1919 §2 的分裂 Cartan 共轭及重数一给出。[作者原文](https://reneschoof.github.io/mcom3503.pdf)
- David Zywina，*On the surjectivity of mod ℓ representations associated to elliptic curves*，定理 1.5。[作者原文](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)
- Brian Conrad，*Arithmetic moduli of generalized elliptic curves*，定理 3.2.7，满级在远离水平处的好模型。[作者原文](https://math.stanford.edu/~conrad/papers/kmpaper.pdf)
- $J_0(N)$ 在良素处的 Eichler–Shimura 同余，见 Ribet–Stein，*Lectures on modular forms and Hecke operators*，定理 12.6.4；其良约化对应的两个分支来自 Deligne–Rapoport，*Les schémas de modules de courbes elliptiques* (1973)，第五章第一节。[原文](https://publications.ias.edu/sites/default/files/Number22.pdf#page=93)。本文从 $J_0(4p^2)$ 的平凡中心特征因子传送，毋须在选定单个 Weil 配对分支上使用无 diamond 的公式。[全文](https://www.wstein.org/books/ribet-stein/main.pdf)
- 程度较弱的独立交叉核查为 Min Sha，*Bounding the j-Invariant of Integral Points on Modular Curves*，IMRN (2014)，定理 1.2–1.3。在 $Y$ 的原有理点取 $M=2p$、$S=\{\infty\}\cup\{q:q\mid b\}$。由 (2)–(3)，$|S|\ll p$，$\log\max(1,\max_{q\mid b}q)\ll p\log p$（空集按 1），$\sum_{q\mid b}\log\log q\ll p\log p$。有 $(p-1)/2\ge3$ 个几何尖点，直接代入给 $\log(2+h(j))\ll p^2\log p$。此核查中的左边多取一次对数，强式 (1) 的无穷位来自 §§3–6。[作者原文](https://arxiv.org/pdf/1208.1337)

结论 (1) 在所述有挠投影条件下统一控制完整高度。若所有投影均非挠，则没有可代入 (1) 的 $f$；即使原数据有一个这样的 $f$，上界随 $p$ 增长，也仍需独立论证来限制异常素数。
