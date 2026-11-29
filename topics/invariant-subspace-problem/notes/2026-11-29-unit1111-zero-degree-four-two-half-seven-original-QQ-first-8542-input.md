# R150：四约化单位点、零点全四邻、两半权族的七个完整原条件——唯一首次输入

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root；AI-assisted GPT-6 Astra Pro  
日期：2026-11-29  
状态：仅文本构造、静态阅读及 AST 解析；**数学尚未执行**。

## 1. 唯一范围、目标与预算

本输入仅处理原 rank-H4、孤立零单点、单位补空间 $1+1+1+1$ 的下列命名图：

- 四个活动点及零点是五个不同的真实物理点，五个原列线性独立；允许物理参数为无穷远。
- 零点恰邻接全部四个活动点，四个真实邻值均为单位，原 $m=\tau U$ 为单位。
- 权为 $(a,-a,1/2,1/2)$，$a\ne0$。三半权边界、半权点间边为零、四循环中心及 $D_0=0$ 均使用本族既刊原证明。
- 使用下文完整四 mean 双向图，保留全部八个活动节点值、零点 mean、零点最高值和原 $N(w)$。这是完整原系统的必要子系统，没有预称充分。

新目标为固定七个纯参数必要式在 $\mathbb Q(\omega)[v]$ 的同点联合理想及其**全部实际终端纯 $\omega$ 分母**。若得非恒定覆盖，再处理每个完整 $\mathbb Q[\omega]/(\phi)$ 上全部 $v$ 根及原重数。终端目标仅为 $1$ 或按固定原单位顺序选出的字面积 $S_{\rm sel}^{24}$。不反演 $\zeta$、任意支持范数、未知首项或新覆盖。

源名：2026-11-29-unit1111-zero-degree-four-two-half-seven-original-QQ-first-8542.py。准确字节和 SHA256 见元数据。源码零数学文件依赖、零系数缓存，不导入先前 degree2、unit211 或冻结源。

唯一完整预算：**120 秒、1 GiB**，从源码第一处时钟开始；外层 135 秒。实际驱动为 Python 3.12.14 / python-flint 0.9.0，根设置实际 PYTHONPATH。不得试跑、换序、换域、加首项、加时、续尾或改目标。超时、异常、资源界均只登记实际返回记录；未返域/标签/重数层保持未返回。

## 2. 已刊原来源与去重

以下均是同一分支，不移用别的规范：

1. R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md：四权真实 $E_i,P,N$、节点 $C_i,H_i$、零点值和完整物理列来源。
2. R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-reducible-weight-families-original-neighbor-quadratics-and-contact-bound.md：两半权原最高式、邻值及全部碰撞/无穷远范围。
3. R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-half-weights-four-mean-normal-form-and-half-pair-edge-unit.md：四 mean 精确理想、$CD=0$ 整面排除。
4. R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-half-weights-original-four-cycle-center-exclusion.md：$\eta+ax=0$ 整面排除，含 CRT 厚度。
5. R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-half-weights-complete-node-table-and-opposite-neighbor-sum-unit.md：完整一般 $N$、八个 $P_i,N_i$、$D_0$ 普通原单位证书。

源内四 mean、八节点表及标签乘回是这次七原输入的定义运输；没有重跑旧 CD0 的 $R_6/E_5$、四循环或任何旧投影。

## 3. 四 mean 图及真实尺度

设 $x=G_{AB}$、$y=G_{CD}$，其余边 $p=G_{AC},q=G_{AD},r=G_{BC},s=G_{BD}$。令

$$
g=1-2a,\quad h=1+2a,\quad\Delta=gh,
$$

$$
P=(p+q)/2,\ R=(r+s)/2,\ U=(p-q)/2,\ V=(r-s)/2,
$$

$$
L=P-R,\quad Z=U-V,\quad B=gP+hR,\quad M=gU+hV,
$$

$$
T=2B-\Delta x,\quad\eta=L-2ax,\quad
Y=y+\Delta\eta/(4a),\quad Q=Z^2-\eta^2-\Delta x^2/4.
$$

既刊普通来源给四 mean 理想精确为 $(M,T,Y,Q)$。写

$$
C=a[(2ax-L)B-2axy],\qquad
S=-B^2/2-\Delta L^2/2+\Delta Z^2/2-4a^2xB+2a\Delta xL,
$$

$$
\begin{aligned}
E_A&=S/2+axT+C/(2a)+M^2/4+MZ/2,\\
E_B&=S/2-axT-C/(2a)+M^2/4-MZ/2,\\
E_C&=C+M(aZ+2a^2x),\qquad E_D=C+M(aZ-2a^2x).
\end{aligned}
$$

反向只用已付 $a,x,\Delta$：

$$
\begin{aligned}
M&=(E_C-E_D)/(4a^2x),\\
C&=E_C-M(aZ+2a^2x),\qquad S=E_A+E_B-M^2/2,\\
T&=(E_A-E_B-C/a-MZ)/(2ax),\\
Y&=-C/(2a^2x)+(T/2)(1-L/(2ax)),\\
Q&=\frac2\Delta\left[S+T\left(\frac{B+\Delta x/2}{4}+2a^2x\right)\right].
\end{aligned}
$$

没有加入任意自由 Gram 参数偏导。令

$$
\omega=a^2,\qquad v=1+\eta/(ax),\qquad\zeta=Z/x,
$$

则完整关系为

$$
a^2=\omega,\qquad \zeta^2=\omega v(v-2)+1/4. \tag{1}
$$

源保完整四基 $1,a,\zeta,a\zeta$，不把此代数当域，不选任何根。$\zeta=0$ 及关系全部厚度均保留。

把旧单位 $x$ 同次除去后，完整六边为

$$
\begin{aligned}
G_{AB}&=1,&G_{CD}&=-\Delta(v-1)/4,\\
G_{AC}&=h[a(v-1)+\zeta]/2+h^2/4,&
G_{AD}&=h[a(v-1)-\zeta]/2+h^2/4,\\
G_{BC}&=-g[a(v-1)+\zeta]/2+g^2/4,&
G_{BD}&=-g[a(v-1)-\zeta]/2+g^2/4 .
\end{aligned} \tag{2}
$$

后文 $G,U_i,m$ 都为除 $x$ 后量。真实 $E_i,E_w$ 的尺度是 $x^2$，$C_i,H_i,P_w,N_w$ 是 $x^3$，定义 $m-\tau U$ 是 $x$。恢复只乘旧单位 $x$。源实际计算并返回四 mean 为零；参数图反向由上列普通乘子给出。

## 4. 真 $N,P$ 与八节点

令 $\tau X=\sum a_iX_i$、$D=G\operatorname{diag}(a_i)$、$d=D1$、$F=\tau d/2$。始终使用

$$
N(X)=\tfrac12\tau((d-F)X^2)-\tau X\,\tau(dX)
 +F(\tau X)^2+\tfrac14\tau(XDX),
$$

$$
P(X)=\tfrac12\tau X^3-\tfrac32\tau X\,\tau X^2+(\tau X)^3. \tag{3}
$$

四 mean 为 $E_i=\sum_j a_jG_{ij}^2-2(Dd)_i-2d_i^2+4Fd_i$。当前四点全约化；没有以普通 singleton mean 替代任何 dual 项。

设 $P_i=P(G_i),N_i=N(G_i)$，并记

$$
c=a\Delta,\ H=6\omega v-1,\ Y=3av,\ D_0=6\omega v-(v+1)/2,
$$

$$
X_*=a[(3+4\omega)v-1],\qquad k_\pm=a(v+1)\pm\zeta .
$$

完整表为

$$
\begin{array}{c|c|c}
i&P_i&N_i\\ \hline
A&c(H+Y)/8&c(D_0+X_*)/16\\
B&-c(H-Y)/8&-c(D_0-X_*)/16\\
C&c k_+(4k_+^2+3\Delta v)/32&
c[8avk_+^2+\Delta(3v+1)k_+-2a\Delta v]/64\\
D&c k_-(4k_-^2+3\Delta v)/32&
c[8avk_-^2+\Delta(3v+1)k_--2a\Delta v]/64 .
\end{array} \tag{4}
$$

源从 (2)(3) 真算每行、与 (4) 完整返回；从同一 $N$ 建真实极化矩阵 $B_N$，四行再次乘回。

八值是**原节点理想中的条件单位**：$C_i=P_i+U_i^3=0$、$H_i=N_i+mU_i^2=0$，且 $m,U_i$ 已付。没有把 $P_i,N_i$ 声称为裸权环单位。

## 5. 固定七原顺序与下降

定义

$$
r_i=P_i/N_i,\qquad n_i=64N_i^3/(cP_i^2).
$$

| 序号 | 源码标签 | 必要式 |
|---:|---|---|
| 0 | same_m_cube_AB_div_a | $(n_A-n_B)/a$ |
| 1 | zero_first_moment | $\tau r-1$ |
| 2 | same_m_cube_CD_times_zeta_div_a | $\zeta(n_C-n_D)/a$ |
| 3 | same_m_cube_pair_sum | $n_A+n_B-n_C-n_D$ |
| 4 | zero_second_moment | $\tau r^2-2$ |
| 5 | zero_third_moment | $\tau r^3-4$ |
| 6 | original_zero_N_value | $N(r)$ |

$a\mapsto-a$ 交换 A/B 与 C/D；$\zeta\mapsto-\zeta$ 交换 C/D。源逐四基系数返回七式纯在 $\mathbb Q(\omega,v)$。第2式只正乘 $\zeta/a$，**没有消去 $\zeta=0$**。不宣这七式单独充分恢复原节点。

每个逆只用实际配对节点原单位，例如 $P_A^{-1}=P_B/(P_AP_B)$、$P_C^{-1}=P_D/(P_CP_D)$。四配对乘积是纯参数量；源逐个乘回为1。没有对一般四元系数代数求逆的算法。

## 6. 明列原标签及普通运输

源暂以独立 $m$ 工作，保留 $T_{\rm def}=m-\tau U$。十二标签依次为

$$
C_A,C_B,C_C,C_D,\ H_A,H_B,H_C,H_D,\ E_w,P_w,N_w,T_{\rm def}. \tag{5}
$$

严格采用真实值

$$
C_i=P_i+U_i^3,\quad H_i=N_i+(\tau U)U_i^2,\quad
E_w=\tau U^2-2(\tau U)^2,\quad P_w=P(U),\quad N_w=N(U).
$$

四 mean 的来源另由 §3 完整双向式保留。$P_w,N_w$ 是原全最高式和全 H 的真实零点值；原 $B_w=3N_w$ 的常数3可逆。定义不是附加梯度。

令

$$
Z_i=U_iH_i-mC_i+T_{\rm def}U_i^3=N_iU_i-mP_i, \tag{6}
$$

所以

$$
r_i-U_i/m=-Z_i/(mN_i). \tag{7}
$$

同一 $m^3$ 的完整原来源为

$$
\begin{aligned}
F_i&=N_i^2(H_i+T_{\rm def}U_i^2)
 -m(U_iN_i+mP_i)Z_i\\
&=N_i^3+m^3P_i^2.
\end{aligned} \tag{8}
$$

乘 $64/(cP_i^2)$ 后，三个值差的 $m^3$ 项真正消掉。第2条再正乘 $\zeta/a$。源逐式返回 (6)(8)，再返回七式的十二原标签。

第一矩为 $\tau r-1=-T_{\rm def}/m+\tau(r-U/m)$。

第二矩保完整定义误差：

$$
\tau U^2-2m^2=E_w-2T_{\rm def}(m+\tau U).
$$

第三矩令

$$
J_P=m^2+m\tau U+(\tau U)^2-\frac32\tau U^2,
$$

则

$$
m^3-\frac32m\tau U^2+\frac12\tau U^3=P_w+T_{\rm def}J_P.
$$

与普通平方、立方差商

$$
r_i^2-(U_i/m)^2=(r_i-U_i/m)(r_i+U_i/m),
$$

$$
r_i^3-(U_i/m)^3=(r_i-U_i/m)
[r_i^2+r_iU_i/m+U_i^2/m^2]
$$

一起给两个矩的完整标签。最后用真实极化

$$
N(r)=N_w/m^2+B_N(r-U/m,r+U/m)
$$

给第6条来源，$B_N(X,Y)=[N(X+Y)-N(X)-N(Y)]/2$。

源在四基系数代数的普通 $U_A,U_B,U_C,U_D$、Laurent-$m$ 多项式环逐项乘回全部七个十二标签。负 $m$ 次数不低于 $-3$。每条按**实际全部系数分母**取公倍数 $D_j$，检查只含 §7 旧支持，再真实返回

$$
D_jm^3\,\mathrm{RAW}_j
=\sum_{\ell=1}^{12}\mathcal B_{j\ell}\,\mathrm{Original}_\ell, \tag{9}
$$

全部 $\mathcal B_{j\ell}$ 的 $U,m$ 次数非负，四基系数为普通 $\mathbb Q[\omega,v]$ 多项式。十二原值本身也检查为此环中的普通多项式。

四基运算仅施加首一关系 (1)。若展开到独立 $a,\zeta$ 的普通环，各次乘法误差由

$$
a^2\zeta^2-\omega D_\zeta
=\zeta^2(a^2-\omega)+\omega(\zeta^2-D_\zeta),
\qquad D_\zeta=\omega v(v-2)+1/4
$$

及单因子版本给出。这给完整有限普通运算 DAG；前关系是定义，后关系就是 §3 真 $Q/x^2$。不把模关系零冒称自由环字面零，不为展开可再生大系数另开计算。

## 7. 旧单位、实际分母与事前固定指数24

固定旧支持顺序为

$$
\omega,\Delta,v,v-1,D_0,\ 
\operatorname{num}(P_AP_B),\operatorname{num}(P_CP_D),
\operatorname{num}(N_AN_B),\operatorname{num}(N_CN_D). \tag{10}
$$

后四项严格按 P-AB、P-CD、N-AB、N-CD 构造；num 是实际约分后的分子，不是另取范数或删内容。

$\omega$ 来自 $a$ 单位；$\Delta$ 来自已闭三半权面；$v-1=\eta/(ax)$ 来自已闭 CD0；$v=(\eta+ax)/(ax)$ 来自已闭四循环；$D_0$ 来自完整原节点证书。后四项是八节点原单位的真实配对乘积，其实际分母先由旧支持付清，所以分子也是条件原单位。

**不包括** $\zeta,D_\zeta,H,X_*$、任何泛域主元、新覆盖或支持范数。所有 RAW_DEN 与 (9) 的实际系数分母均按旧顺序逐 gcd 精除、乘回；若仍有非常数未付因子，即停止并保持未返回，不追加单位。

次数界在执行前证明。赋 $\deg v=\deg\zeta=1$、$a,\omega$ 度0，(1) 不增加此度。A/B 节点值度≤1，C/D 节点值度≤3。四 $r_i$ 可共用

$$
D_r=(N_AN_B)(N_CN_D),\qquad \deg D_r\le8,
$$

且各分子度≤8。三矩分子度≤8、16、24；$N$ 的系数度≤1，所以 $N(r)$ 分子度≤17。AB同值差的分子度≤5；CD同值差正乘 $\zeta/a$ 后≤16；两对同值和差共用 P 配对平方积，其分母度≤16、分子度≤19。因此**全七实际纯 $v$ 分子次数≤24**。实际约分不能增加此界；源随后检查该界，但不依实际值改变指数。

每个整域特殊化都不能提高次数。若至少一个原式非零，则全一元 gcd 度≤24；若全部为零，保整个 $v$ 纤维。若完整 gcd 的每个因子都在固定旧顺序选出的支持积 $S_{\rm sel}$ 内，则

$$
g\mid S_{\rm sel}^{24}. \tag{11}
$$

这是全重数界，不是平方自由根集判断。源真实长除 (11) 并乘回；支持选择只是预写固定算法的一部分，不临时改目标或次序。

## 8. 唯一泛域阶段与所有例外

全七普通分子依 §5 固定次序进入 $\mathbb Q(\omega)[v]$。每次除法实际返回 $A=qB+r$；七标签按此递推，每加入一原式后全式回乘。若已返1可不做后续无用除法，七个输入及其原桥此前已全部构造返回。

非恒定 gcd 仅按 (10) 顺序剥其与旧支持的全部 gcd 主分量：

- 仍有未付因子：保完整 gcd、未付余因子和全部特殊 $\omega$；不称纯参数覆盖，不继续替代目标。
- 全在旧支持内：唯一目标字面 $S_{\rm sel}^{24}$，完整除以 gcd 后乘回。
- 全七零：保整个参数图。

成功目标的七乘子**先完成约分**，再清其最终实际纯 $\omega$ 分母，得

$$
C(\omega)\,T(\omega,v)
=\sum_{j=0}^6 A_j(\omega,v)\,\mathrm{RAW\_NUM}_j(\omega,v), \tag{12}
$$

其中 $T=1$ 或旧单位字面正幂。源乘回 (12)，并再实际返回

$$
CT=\sum_j A_j\,\mathrm{RAW\_DEN}_j\,\mathrm{RAW}_j. \tag{13}
$$

中间主元不被宣布为原单位。中间分母若已在真实终端消掉，(12) 就是普通全图式，不需再虚加例外；所有未取消分母完整进入 $C$。

若 $C$ 非恒定，执行一次完整 QQ 因式分解及乘回，按“次数、规范系数字符串”排序。每个原重数保留，不选复根或重排。

## 9. 每个完整 QQ 域与字面普通返回

每个因子取整个 $K_\phi=\mathbb Q[\omega]/(\phi)$。每次域系数逆都真实返回乘积1。不选嵌入、$v$ 单根或 $\zeta$ 单根。

直接特殊化七个**普通分子**，保所有零首项、降次、恒零原式。泛域首项和 gcd 次数不得沿用。若一个字面旧支持在整域上恒零，直接以该原单位为目标并返回其 $\phi$ 倍。否则固定七序取全 $K_\phi[v]$ gcd：

- gcd1：目标1；
- 非恒定而全部原重数在旧支持：目标 $S_{\rm sel}^{24}$；
- 有未付因子：保完整未付 gcd 的全部根和重数；
- 全七恒零：保整个 $v$ 纤维。

终端的域乘子取普通规范代表，但**目标始终取原多项式字面乘积**，不用其模 $\phi$ 代表代替原单位。源完整精除并返回

$$
T_\phi-\sum_j\widetilde A_j\,\mathrm{RAW\_NUM}_j
=Q_\phi\phi, \tag{14}
$$

再乘全部实际 RAW_DEN 返回七原有理值。$T_\phi$ 是真实旧单位，所以该普通等式的单位解释无新增支持。

$v=1+\eta/(ax)$ 在已付 $a,x$ 的图上是普通仿射坐标，参数 $v=\infty$ 不是该原局部化环中的点。没有以固定容量删原有限点：各特殊化都保实际完整原多项式及所有降头。**物理参数的无穷远从未排除**，因为这里仅用真实 Gram 与齐次尺度；活动点和零点都允许在物理无穷远。全部有限权参数异常由 (12) 的完整因子处理。

## 10. 原重数与完整全局普通合成

若各整域闭合，(14) 在原商中使每个 $\phi_i$ 成单位：$T_{\phi_i}$ 已是单位。同时 (12) 使 $C=0$。完整分解

$$
C=\kappa\prod_i\phi_i^{e_i}
$$

却把它写成单位积，矛盾。没有把约化纤维空直接冒充全厚度空。

要展开普通证书，取字面目标积 $\prod_iT_{\phi_i}^{e_i}$，按 (14) 逐项展开。含原式项保其标签，余项为 $(\prod_iQ_i^{e_i})C/\kappa$，再用 (12)。结合 (9) 的有限分母积、$m^3,x$ 正幂，就给四 mean、八节点、$E_w,P_w,N_w$ 的旧单位正倍数普通返回。这是完整有限构造，不为生成可再生巨型系数再开计算。

若只关闭部分域，未闭因子保原 $e_i$ 并给剩余必要覆盖；超时处未终端返回的域也全部保。不得推测内部进度。

## 11. 输出边界

stdout 只含 stage、真实时间、统计、次数、项数、规范 SHA、原单位标签和普通终端元信息；不输出系数缓存。仓库仅保源、参数、真实运行身份和小 metadata，不以完整 stdout 为数学依赖。

可能得到整命名图排除、纯覆盖或未付余图，只以实际返回为准。**目前数学执行次数为0。** 不由泛域 gcd、单嵌入、未返字段宣布闭合；不由本两半权子图推出整个四约化单位图、R150 或不变子空间问题已完成。
