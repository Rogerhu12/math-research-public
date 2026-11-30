# R1576：原 CM 静态 normal 的两端读数、N=m 整角与 actual 初值

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；global_route / root。已证明所列原静态读数及两个新增 normal 的一次 $p$ 整角；全文纸证，未运行数学程序。

**范围更正（R1597）。** 本篇原两端 $3/2$ 比只适用于端点近似单位；完整静态单位在一次 $p$ 的 $f_2$ 槽还有非零修正。下文已按 [R1597](R1597-original-complete-CM-static-unit-and-first-p-kernel-correction.md) 同批改正 actual 读数，保留近似等式的准确范围。

本篇接 R1573，支付另一条原 static 读数。N=m 的实际一次 p 纯核仍为两维；完整 CM 静态读数是 $S_{0,\xi}u_m+S_{2,\xi}^{\rm actual}v_m$。证明保留同参考 old/top、全部 Weil/CM 标记和有限 log 精度。末式只计算所列 normal block，不替代 FP.10 的完整整
Čech 类，不声称 whole-MW 的末配对非零。

## 1. 同一参考与所需两个 normal

保持
$$
p=12g-1>37,\quad m=(p-1)/2,\quad d=p-1,\quad r=m-1,\quad
e=p^2-1,\quad\varpi^e=p .
\tag{1576.1}
$$
r 偶。R1467 的同一未改/已改 level 坐标、微分及有限群为
$$
A=\alpha,\quad B=\beta-pD_\alpha(\beta)\pmod{p^2},\quad
C=A^pB-AB^p=\widehat c_M,\quad \widehat c_M^d=1,
$$
$$
\eta_d={d d_{\rm src}\over p-1},\quad
\mathscr D=(p-1)\partial_{d_{\rm src}},\quad
\bar\eta_d=\eta,\quad\bar{\mathscr D}=\Theta
=A^p\partial_A+B^p\partial_B .
$$
C 的等式只在原真实 radial affine 上按已付 normal/node 运输使用；
全部 level 作用先在所有 Weil 支上施行。

仍取原
$$
U_m=p e_{V_m}e_{\mathcal N},\qquad
E_m=(e_{V_m}+e_{P_{m-1}})e_{\mathcal N},
$$
以及 R1467.24 的固定 actual-N 参考
$$
\Omega_N^{\rm ref}
=E_m^{\rm actual}a_N^{-1}\mathscr D^N R_0,\qquad
a_N=(-1)^N(N+2)!/2,\qquad
F_r=(A^2+3B^2)^r .
\tag{1576.2}
$$
原 R0 包括全部非线性 level、pointed frame、Jacobian 和实际 N 平均。
不另造一个线性提升。它满足
E_m Omega_ref=Omega_ref、U_m Omega_ref=p Omega_ref mod p²，
并有约化 (4/a_N)C^-r Theta^N F_r eta。

## 2. N=m 和 m+1 的完整一次 p 角

置
$$
D_N=(N+1)d-2,\qquad
\mathcal P_N=\operatorname{Sym}^{D_N+e}(\mathbf k^2)\otimes\det^{-r}.
\tag{1576.3}
$$
这里明确使用
$
W_r=\operatorname{Sym}^{2r}(\mathbf k^2)\otimes\det^{-r},
\qquad 2r=p-3,\qquad \eta_{\rm fin}=\det^m .
$
这正是 R1467 同一整尖点格约化中的 W_r，非另一个未扭 Sym^{p-3}。

沿 C 的 Dickson 过滤，非终端的两个因子仍按原 R1467§7 由
a=-2-2j mod d 决定。与 Wr 的次数和 determinant 同时比较，
可见位置须 j=0 mod d 或 j=-2 mod d。

当 N=m,m+1 时，终端都在 jmax=d+N-1，而非旧区间的 d+N。
两个终端连同全部 determinant 指数准确为
$
N=m:\quad
\operatorname{Sym}^{d}\otimes\det^{\,d}
=\operatorname{St},
$
$
N=m+1:\quad
\operatorname{Sym}^{d-2}\otimes\det^{\,p}
=\operatorname{Sym}^{p-3}\otimes\det
=W_r\otimes\eta_{\rm fin}.
$
这里 twist 是 jmax-r；前者等于 d，后者等于 p，均先写整数指数再约化。
两者在原 nonsplit Cartan 上均无固定向量：其 projective Cartan
（阶 p+1）字符分别为 1,2,...,p，以及 2,3,...,p-1，
没有零字符。因此 e_N 已杀它们，不须猜中心幂等元的剩余作用。
区间内可见的非终端仅 j=0,d-2,d；j=d-1 的 eta_fin 线
在同一 Cartan 上亦非平凡。其余因子按 R1467 的原整角不被 E_m 看见。
故 E_m P_N 仍为三维。

原三个向量仍是
$$
H_N=\Theta^NF_r,\quad
f_0=C^dH_N,\quad
f_2=\Delta_2H_N,\quad
f_{\rm PS}=C^{d-2}\Theta^NF_1,\qquad
\Delta_2=A^{p^2}\partial_A+B^{p^2}\partial_B ,
\tag{1576.4}
$$
其中 F1 是 R1467.27 的同一向量。真实群环恒等式继续给
Ubar f0=Ubar f2=0、Ubar fPS=-3f0/2。
又 D_N=-N-3 和 a_N 在这两个指标均为单位，f2 在每个非零 Fp
射影代表的值为 D_N a_N F_r，非零；因此不被 C 整除。
所以三者独立，完整纯核仍恰由 f0,f2 张成。

这给同一实际 Omega 的比较
$$
[\Omega]_{N,\le1}
=\varpi^{Nd}\left\{
\widehat\gamma_N\Omega_N^{\rm ref}
+p{4\over a_N}C^{-r}(u_Nf_0+v_Nf_2)\eta
\right\}.
\tag{1576.5}
$$
这里先按原整来源减参考再除 p。原 dualizing polynomial bound 随
normal 增 e/2 恰增 degree e；R1467 的 raw 改元、Jacobian 与
mathscr D 首 p 项也只增 e。没有以 affine 同余代替整节点极界。

R1563 的 old 与 R1477 的 top 读取也延到此区间。对 old 槽
q^(Nd)w² dq/q，全部 normal 层的真实 torus 字符仍唯一选择 nu0；
归约前 q 次数至多 e+(m+1)d，而
$$
p^2d-4d>e+(m+1)d .
\tag{1576.6}
$$
所以同一 raw 深尾和有界根余项不能返回；p² ordinary 尾仍需归约
两次才达到该槽。有限 Taylor 只到 N+3≤m+4<p。
f2 的 old 槽为零的原证明不变：惟可能的 B^d 项须由种子 B^0
经一次 B^(p²)partialB 产生，而导数恰杀掉它。

因此在 N=m，记同一 actual old 读数为 mathfrak B_m，
仍严格有
$$
L_m^{\rm old}
=L_0^{\rm old}\{1+p(-m+2\mathsf H_{m+2}-3)\},
$$
$$
u_m={c_M^r\over4}\,
\overline{{\mathfrak B_m(\Omega)
-\widehat\gamma_m L_m^{\rm old}\over p}},
\tag{1576.7}
$$
$$
v_m=\gamma_m\left(\mathsf H_{m+2}-{11\over6}\right)
-{c_M^r\over m+3}\Gamma_{m+p+1}.
\tag{1576.8}
$$
old 的整数差先已属于 pW。top 式仍由全部 g/E 的最高项筛与第一
中心给出；N+3<p，没有跨越其递推分母。真正高 Hodge、CM lift、
原 theta 和 Hensel tau 均按 R1477/R1555 运输，不以短周期代高 jet。

## 3. 三个支持 CM 处可计算的实际零段

此处只处理原支持 CM 点，不能推广到一般 SS 点。

R1442 CMF.1–3 固定的是原物理 mu3 与标准 Honda Teich 子群相容的
source framing，其 u=0 是原 j=0 的整 CM section。
原 Honda 商靶札记 HT.3 给靶的标记为源标记的 p 共轭，相对 Frobenius
真为 T映T^p。因此 source 的物理 mu3 生成元在靶对应其 p 共轭；
不能把源、靶的生成元不经共轭认作同一个。

靶 Honda t=0 有完整 Teich 自同构。由同一 marked Serre–Tate
变形等价，以上物理 mu3 在对应的椭圆曲线上整提升；prime-to-p
六标记同时按原 H6 运输。R1555 的实际 good 族上，该自同构是
$$
(z,X,Y)\longmapsto(\zeta_t z,\zeta_t^2X,Y),\qquad b\text{ 固定},
\quad b^3+z^3=1 .
\tag{1576.9}
$$
因为 zeta_t-1 是单位，其固定形式截面恰为 z=0。
于是原实际 z=mathcal S_xi(t) 的零点不是另选的 Hasse 零点：
$$
\mathcal S_\xi(0)=0,\qquad b(0)=\xi,\qquad \xi^3=1 .
$$
mathcal S'_xi(0) 为单位，故 t、z 有相同非平凡 mu3 字符。
物理与 Honda 微分的常字符由其在 t=0 处的单位比锁定为相同；
从而
$$
\mathcal S_\xi(t)\in tW[[t^3]],\qquad
L_\xi(t)=\Lambda_\xi(t)/\Lambda_\xi(0)\in W[[t^3]].
\tag{1576.10}
$$

该实际零点处的字面 good Hasse 是
$$
H_F(0)=[X^{p-1}](X^3-1)^m=0\quad\text{于 }W,
\tag{1576.11}
$$
因为 p-1 不被 3 整除。这给支持 CM 处真实 H0=0、
B2=L1=0；不是把一般 H(B_s(0))/p 默作零。
若更换成不保持以上物理 mu3 的任意 Morava framing，则本节不能沿用，
仍须保 R1563 的全部 H0。

同一 good-frame old reader可明确写成：令
$$
H_1={d\over dt}H_F(\mathcal S_\xi(t))\big|_0,\qquad
C_\xi(t)={H_F(\mathcal S_\xi(t))\over H_1t},\qquad
\widehat\tau_\xi^m=c_{\rm cyc}H_1\vartheta_\xi ,
$$
初始根取原 bounded character，且
F_F=nu_F(Omega)=-z²b^-2 nu_b(Omega) 为 R1555 的真整运输。
则本节的实际读数为
$$
\mathfrak B_{m,\xi}(\Omega)
=\vartheta_\xi^m[t^m]
\left\{
{d\,\mathcal S_\xi'(t)\over\widehat\tau_\xi H_1}
 C_\xi(t)^{-1-1/m}F_F(\mathcal S_\xi(t))
\right\}\pmod{p^2}.
\tag{1576.12}
$$
F_F 包含其实际 p 位与允许简单极，不取任意 regular 修正。
一般 SS 的原 reader 仍保 literal pH0 校正。

## 4. 端点近似的两核比与完整静态单位的更正

以下先在同一 full CM 分支上计算。取 s²=-3，写
$$
a=A+sB,\quad b=A-sB,\quad
V=ab=A²+3B²,\quad
U=(a^{p+1}+b^{p+1})/2,\quad
\mathfrak a=-3C² .
$$
则
$$
U²=V^{p+1}+\mathfrak a,\quad
\Theta V=2U,\quad\Theta U=V^p,\quad
\eta={dV\over2U}.
\tag{1576.13}
$$
同一 C^d=1 给 mathfrak a^m=-1，因为 p=11 mod12。
物理 tail 常数回原图时仍按实际 Cartan/Weil 相位运输。

置 L=r/2，并定义真正多项式
$$
P=\Theta^{m-1}V^{m-1}=Q(Z,\mathfrak a),\qquad Z=V^{p+1}.
\tag{1576.14}
$$
由
$$
\Theta^2V^j
=2j\{(2j-1)V^{j+p-1}+2(j-1)\mathfrak a V^{j-2}\}
$$
逐步可知 Q 关于 Z、mathfrak a 齐次 L 次；Theta P=Hm。

必须先施加 Delta2，再限制到 C 常值分支。实际上
Delta2 C=-C^p，不为零。因此
$$
\Delta_2\mathfrak a=-2\mathfrak a,\qquad
\Delta_2Z=2\{(Z+\mathfrak a)^{m+1}+\mathfrak a\},
$$
而 Euler 齐次式给
$$
\boxed{
\Delta_2P=
2\{(Z+\mathfrak a)^{m+1}+\mathfrak a+Z\}Q_Z-rQ.
}
\tag{1576.15}
$$
在 Z=-mathfrak a 和 Z=0，花括号均为零；后一处恰用
mathfrak a^m=-1。两个端点值因此均为 -rP 的相应值。

R1208.17 的端点近似 static 单位为 $\widetilde\sigma_\xi=(1+\mathfrak a/Z)^{-3a_\xi}$；其原首层窗口合法，扩大至一次 $p$ 的实际 $f_2$ 读取时须保留 R1597 的更正。以下 (1576.16–17) 的 $\sigma_\xi$ 专指这一近似单位。
对所用 degree<p 的多项式，原无穷有限 residue 直接为
$$
\operatorname{Res}_\infty\log(\sigma_\xi)dQ
=-3a_\xi\{Q(-\mathfrak a)-Q(0)\}.
\tag{1576.16}
$$
这是 centre-overlap 的合法有限 log。P 的 Z 次数 L，
Delta2P 次数至多 L+m=(3m-1)/2<p，故全部 log 分母为单位。
不在整个 node 对非 1+I 的 static 单位另定义无限对数。
从 Z=V^(p+1) 读到一个 (U,V) 无穷点时，residue 乘 p+1；本节在
特征 p 中计算，此因子准确为一，未另漏一个 ramification 因子。

由于 Delta2 与 Theta 对易，在选定分支上
f2 eta=d(Delta2P)，f0 eta=dP。两端值给
$$
\boxed{
\operatorname{Res}_\infty\log(\sigma_\xi)f_2\eta
=-r\,\operatorname{Res}_\infty\log(\sigma_\xi)f_0\eta
={3\over2}\operatorname{Res}_\infty\log(\sigma_\xi)f_0\eta .
}
\tag{1576.17}
$$
没有反除右侧可能为零的 residue。式 (1576.17) 的主语是端点近似 $\widetilde\sigma_\xi$，不是完整实际静态单位。

尺度可直接检查：P(0)=2^r r!mathfrak a^L。
在 U=0 点用 Theta=V^p partialU、r<p，得
P(-mathfrak a)=c_m r!mathfrak a^L。
故对 omega_m=(4/a_m)Hm eta，在一个 (U,V) 无穷点有
$$
S_{0,\xi}:=\operatorname{Res}_\infty
\log(\sigma_\xi)\omega_m
=-32a_\xi(2c_m-2^m)\mathfrak a^L.
\tag{1576.18}
$$
到原粗 CM 尾在该点 ramification3，所以粗尾除3；
若按全部 full 分支计算，则先取原 trace 再除6，结果相同。
这也与 R1209.35 原 dH_(n+1) 的规范吻合。R1597 证明完整单位对 $f_0$ 没有差项，所以 $S_{0,\xi}$ 不变；对 $f_2$ 的同一 $(U,V)$ 尺度则准确为
$
S_{2,\xi}^{\rm actual}:=\operatorname{Res}_\infty\log(\bar\sigma_\xi)\frac4{a_m}f_2\eta
=\frac32S_{0,\xi}-48a_\xi c_m\mathfrak a^L
=-48a_\xi(3c_m-2^m)\mathfrak a^L.
$
完整单位为 $\bar\sigma_\xi=(1+(A/B)^2/3)^{-6ma_\xi}$；差项及全部高尾、方向与 ramification 详 R1597，仍不除 $S_0$。

## 5. 同参考的静态 normal 消元及尚未读取的整类

由 (1576.5) 及 R1597 的完整静态两核，该 normal 的 pure 剩余部分的实际读数为
$$
p c_M^{-r}\{u_mS_{0,\xi}+v_mS_{2,\xi}^{\rm actual}\}.
\tag{1576.19}
$$
令 R_(m,xi)^(st,ref) 是同一实际 CM frame 和 Omega_m_ref 的这一
有限 static normal 读数，包括 R1442/R1446 指定的第一 p
frame/Weil/node 运输。它是确定的参考输入，不是实际 Omega 的自由项。
代 (1576.7–8) 得该 block 的完整 same-reference 式：
$$
\boxed{\begin{aligned}
&\widehat\gamma_m R_{m,\xi}^{\rm st,ref}
+{S_{0,\xi}\over4}
 \{\mathfrak B_{m,\xi}(\Omega)-\widehat\gamma_m L_m^{\rm old}\}\\
&\qquad
+p c_M^{-r}S_{2,\xi}^{\rm actual}
\left\{\gamma_m(\mathsf H_{m+2}-11/6)
-{c_M^r\over m+3}\Gamma_{m+p+1}\right\}.
\end{aligned}}
\tag{1576.20}
$$
这是一次 p normal 的实际 reader，仍未将参考静态数求成闭式。
更高 normal 与 log 的 p 分母若组成返回，也不在本 block 内自动消失；
必须与 FP.10 的所有 transitions、两接口和 twister 一起，先取完整
Picard 类及原整投影，再除 p。

R1573 已付双 deck 的 SS_RC+CM_analytic。本篇的 (1576.17) 保留为端点近似恒等式；完整静态两核组合及 (1576.19–20) 的 actual old/top 接口已按 R1597 更正。
后续代入 R1560 的 actual odd-Hecke F 时，仍只允许同一 M^sat、
I/pI 和 V_M；不以普通空间的任意 regular 补偿代替 whole-MW。

## 来源与独立窄核

- R1467 §§2、7–8：实际参考、非线性群作用、完整 normal 模和 pure 核。
- R1477 §§2–6、R1546、R1563 §§1–5：同 node 的深尾、old/top 来源；
  本篇明确补足 N=m,m+1 的终端及全部分母。
- R1442 CMF.1–3；notes/2026-11-29-original-Honda-quotient-target-and-Hodge-frame.md
  HT.3、HT.5–7、HT.22–24；R1555 §§2–3：原物理 CM 嵌入、
  p 共轭靶标记、strict 坐标、bounded root 与 actual good 图。
- R1209 §§7–8、R1446：原静态有限 log、真实 quotient 和两个 frame。
- o2_gaussian_resume 独立纸核两个新增 Dickson 终端、三维角、Delta2C、
  两端、所有有限 log 分母及共同 ram3/6；另核 (1576.9–11) 须按
  原物理 mu3 与 p 共轭靶生成元运输，本文已明示。

root 独核：新增终端的实际 determinant 指数及非分裂 Cartan 全字符、$N+3<p$ 与 raw 深尾界、$\Delta_2C$ 后才限制分支的顺序、两个端点及 $p+1\equiv1$ 的 residue 因子均已核准。CM 零段另逐读 R1442 CMF.1–3 和原 Honda 靶札记 HT.3、HT.22–25，保留 $p$ 共轭生成元；只在这三个实际 CM 支上使用 $H_F(0)=0$，一般 SS 的 $pH_0$ 不变。原参考首 $p$ 静态数及完整 FP 返回仍保留，未据此判 whole-MW 非零。


**2026-11-30 后续根核更正。** 原稿将 R1208.17a 的有限近似扩大到了 $p f_2$ 的更深极窗；R1597 直接回读 R1208.15 的完整单位，独核新增 $+2a_\xi(A/B)^{p+1}$ 及其非零 residue。已改正开头和 (1576.19–20)，原整角/CM 零段/old/top/近似端点式与 $S_0$ 保留。R1584/86/95 未消费此静态 $3/2$ 比，原未知 reference 和全图仍保。
