# unit211：原总均值的固定 K 收缩、去 B/S 线性相位与非零有序 R/Z 位置式

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序、导入、AST、试算执行次数均为 0。** 本篇始终限于同一 fixed-K、general-trace、exact-e2、HB 及整个 marked 三次恒零原图。全部实际尺度、原双点 A、全部位置共轭及 nil 厚度保留。

新输入来自真实总均值。完整 N 的双变量极式与 K 的逆矩阵收缩，准确返回原 aE0+dE1+bEB+cEC。它先给一条不含 A/C、迹权重或物理尺度的线性相位行；再用实际未平方相位和 H(B) 原误差，普通消去 B/S。最后得到原有序 R/Z 曲线上的一个明确非零必要式，其来源不需要反演新对称头，也不需要挑选相位的某个根。

本篇没有求解这个位置式，没有宣布原临界图空，也没有把原 P/N、实际 A²C 或其它 mean 替换成一个自由几何模型。

## 1. 原来源、定义环与极化倍数

使用下列同图来源：

- 原完整 N、真实 Gram 及四 mean 的极化：发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**，§2(5)–(11)、§4(20)–(27)。
- 一般 HB 实际四列和 R 适配帧：**a0acaaaa3fda4492a64e5d282d83830ed9047f46**，§2(5)–(15)。
- 整 marked 零面实际四基、相位与全部剪切误差：**08eb76e9fa76eca36be2ddeeff47796ede055e06**。
- 唯一原 N 的九系数恢复及 B mean：**6314110f8ffded624ca087f1fced6c1fbbd9ecdd**，§5(14)–(18)、§9(27)–(30)。
- 真实零点和 rZ、eC 原误差：**4ea378b02b8e66b43c14c2886008b45602d3b34a**。
- 原最高相位与真实三点式：**ab092f95c8893255af86da8611b29def073b54e0**。
- 原有序 R/Z、H 恢复、全部图及几何整性：**a645638a735b9752e35d6ba16b22b49b9d9ea0c9**，特别 §6–9。
- 配套完整双三次/相位恢复稿：**24a42f36f971996bd630c2b9df162308cca7eca6**。本篇重列所用双三次与所有新的差式；其中的全局对称头单位不是本篇总均值返回所需的新逆。

原理想记 I。活动代数与迹为
$$
\mathscr A=k[\epsilon]/(\epsilon^2)\oplus k\oplus k,\qquad
\tau=(a,d;b,c),\quad a+b+c=1.
$$
坐标顺序固定为 (A0,A1,B,C)，其标准基是 eA、nA、eB、eC。迹导数权 d 与 b,c 都有同图旧单位来源；不反 a。

完整 N 仍为
$$
N(X)=\frac12\tau((\mathbf d-f_{\rm tr})X^2)
-\tau X\,\tau(\mathbf dX)+f_{\rm tr}(\tau X)^2
+\frac14\tau(XDX),
\quad \mathbf d=D1,\quad f_{\rm tr}=\tau(\mathbf d)/2.
\tag{1}
$$
下文 $\mathsf B_N=D^2N$ 是全 cross polar，不除以 2。

在同一个真实中心帧，R=∞，写
$$
H=T^2+hT+k,\quad B+S=-h,\quad
\varepsilon=H(B)=H(S),\quad BS=k-\varepsilon,\quad
j=h+2Z.
\tag{2}
$$
原 f、τ0、m、ρ、ωB、j 是同图旧单位：f、τ0 来自 08eb 的实际四基；m=UB/2 来自 4ea 的原零点一 jet；ωB、ρ 来自原物理列和零行尺度；j 来自 4ea 的整个 eC 身份。本文不把其它分支的单位迁入。

为区分 f 与原总迹 ftr，下文 f 专指实际 F* 的最高系数。令
$$
\alpha=A_\infty/(\tau_0f),\qquad
\Phi=\alpha^2+\alpha+1\in I.
\tag{3}
$$
整个二次代数保留，不选择一个复根。

## 2. 完整双变量极式和原误差

对任意次数不超过 5 的多项式 p，coef(p) 按 (1,T,…,T5) 排列；所有配对都使用同一实际 K：
$$
\langle p,q\rangle=\operatorname{coef}(p)^{\mathsf T}K^{-1}
\operatorname{coef}(q).
\tag{4}
$$
这等价于把 p、q 齐次化到次数 5 后作同一配对。

置
$$
\mathsf A=(T-B)(t-B),\quad \mathsf B=(T-S)(t-S),
$$
$$
\mathsf E=T^2t^2-S(2B+S)Tt+BS^2(T+t).
$$
配套 24a42 的完整极式为
$$
\mathscr D_\alpha=
(\alpha+2)\mathsf A\mathsf B^2
+3(\alpha+1)j^2S^2\mathsf A
+2(2\alpha+1)j^2\mathsf E,
\quad
\mathscr W_\alpha=(T-t)^2\mathscr D_\alpha.
\tag{5}
$$
每个变量在 W 中至多五次。

这里准确使用全部 N 系数，原桥为
$$
\boxed{
\frac{\mathsf B_N(Q(T),Q(t))}{\rho m}+2U(T)U(t)
=\tau_0^2f^2\mathscr W_\alpha(T,t)+\mathcal E_W(T,t).
}
\tag{6}
$$
为使普通来源完整，以下重列 E_W 的定义，而不把它当成沿曲线相等的未知误差。

写 H0=(T−B)(T−S)、s=α−1，
$$
F_0=fH_0^2+C_FT^2,\quad
U_0=\tau_0F_0+\ell H_0^2,\quad
q_0=(TF_0,F_0,TH_0,H_0)^{\mathsf T},
$$
$$
\delta_c=C_F/f+\alpha j^2=e_C/(\tau_0f).
$$
实际四基矩阵 V 与旧误差给
$$
\begin{aligned}
\delta_F&=E_*+f\varepsilon(H+H_0),\\
\delta q&=(T\delta_F,\delta_F,T\varepsilon,\varepsilon)^{\mathsf T}
+V^{-1}E_Q,\\
\delta u&=\tau_0\delta_F+\ell\varepsilon(H+H_0)
+e_\ell TH+E_U.
\end{aligned}
\tag{7}
$$
所以 V^-1 Q=q0+δq、U=U0+δu 字面成立。唯一原 N 的九系数费用准确写成
$$
N(X)=\rho m\,\mathcal N(V^{-1}X)+\mathcal E_{\rm geo}(V^{-1}X),
$$
其中
$$
\mathcal N(X)=
-\tau_0^2X_1^2
-\frac{\ell(\ell+2\tau_0f)}f(X_0-BX_1)(X_2-SX_3)
+\frac{\ell^2C_F}{f}X_2^2 .
$$
令 $\mathcal B=D^2\mathcal N$、$\mathcal B_E=D^2\mathcal E_{\rm geo}$。定义
$$
\begin{aligned}
\Delta_W={}&
\mathcal B(\delta q(T),q_0(t))+
\mathcal B(q_0(T),\delta q(t))+
\mathcal B(\delta q(T),\delta q(t))\\
&+\frac{\mathcal B_E(q_0(T)+\delta q(T),q_0(t)+\delta q(t))}{\rho m}\\
&+2[\delta u(T)U_0(t)+U_0(T)\delta u(t)+\delta u(T)\delta u(t)].
\end{aligned}
$$
再令
$$
D_\Phi=-\mathsf A\mathsf B^2+(\alpha-3)j^2S^2\mathsf A-2j^2\mathsf E,
\qquad D_c=-s^2S^2\mathsf A+2s\mathsf E,
$$
$$
\mathcal E_W=\Delta_W+\tau_0^2f^2(T-t)^2(\Phi D_\Phi+\delta_cD_c).
\tag{8}
$$
于是 (6) 是未取商身份。E_W 的每个系数均由 (7)、631 的九个 N 原系数误差、Φ、eC 普通返回。这里没有新增自由二次型。

## 3. K 逆收缩精确等于真实总均值

记实际四物理列为
$$
\mathsf U=(w_A,w_{A,1},w_B,w_C),\quad
G=\mathsf U^{\mathsf T}K\mathsf U,\quad
Q(T)=\mathsf U^{\mathsf T}Kv(T)/\omega_B,\quad
U(T)=w_Z^{\mathsf T}Kv(T)/\omega_B.
\tag{9}
$$
wA,1 是同一真实 germ 列，包含旧 kR 的导数 value 项。实际 HN=D²N 是在 (A0,A1,B,C) 坐标中的完整 Hessian。

若 Cphys 表示 (6) 左边的 6×6 双变量系数矩阵，逐项代 (9) 得
$$
C_{\rm phys}
=\frac{K\mathsf U H_N\mathsf U^{\mathsf T}K}{\rho m\omega_B^2}
+\frac{2Kw_Zw_Z^{\mathsf T}K}{\omega_B^2}.
\tag{10}
$$
原核自极性给 K(wZ,wZ)=0。矩阵 trace 的循环身份因此给
$$
\operatorname{tr}(K^{-1}C_{\rm phys})
=\frac{\operatorname{tr}(H_NG)}{\rho m\omega_B^2}.
$$
若把 wZ 暂作独立定义变量，则这一步准确保留
$2K(w_Z,w_Z)/\omega_B^2$，并回到实际零点列定义；没有删掉一个独立物理约束。

按原 G 的列顺序，
$$
\operatorname{tr}(H_NG)=
\mathsf B_N(e_A,g_A)+\mathsf B_N(n_A,g_1)
+\mathsf B_N(e_B,g_B)+\mathsf B_N(e_C,g_C).
$$
a5be §4(22) 的完整 dual 两项给
$$
\boxed{\operatorname{tr}(H_NG)=
\frac{aE_0+dE_1+bE_B+cE_C}{2}=\frac{\tau(E)}2.}
\tag{11}
$$
这里不能把前两项换成 B_N(nA,gA)、B_N(eA,g1)。前者单独返回 E0，(11) 使用的是真实总迹。

令 Cα、CEW 分别为 Wα、E_W 的双变量系数矩阵，定义
$$
\mathcal T_\alpha=\operatorname{tr}(K^{-1}C_\alpha),\qquad
\mathcal R_{\rm tr}=\operatorname{tr}(K^{-1}C_{E_W}).
$$
得到准确原桥
$$
\boxed{
\tau_0^2f^2\mathcal T_\alpha
=\frac{\tau(E)}{2\rho m\omega_B^2}-\mathcal R_{\rm tr}.
}
\tag{12}
$$
Rtr 是 (8) 每个原误差系数的明确固定线性组合。若保独立物理列定义，(9) 的差对 (10) 逐乘展开，再加上述自极误差；全部是原定义的普通差幂，没有引入新逆。

由 d 旧单位，(12) 与 24a42 的 E0、EC 两条真实隔离配对以及 631 的 EB 返回，可以反向恢复 E1。因此真实三剩余 mean 可用 E0、EC、Tα 作普通双向呈示。这一行本身不含 A/C、germ、迹权重或物理尺度。

## 4. 只有几个 K 配对的明确公式

为避免误把隐式矩阵操作当成新来源，定义
$$
\mathscr D(f)=\langle T^2f,f\rangle-\langle Tf,Tf\rangle
\quad(\deg f\le3),
$$
$$
\mathscr C(f,g)=\langle T^2f,g\rangle+\langle f,T^2g\rangle
-2\langle Tf,Tg\rangle.
\tag{13}
$$
故 D(f+g)=D(f)+D(g)+C(f,g)。在所有用处，配对的次数都不超过 5。

置
$$
q_0=\mathscr D(1),\quad q_1=\mathscr D(T),\quad
q_2=\mathscr D(T^2),\quad
s_0=\langle T^3,1\rangle-\langle T^2,T\rangle.
$$
此处 q0 是标量配对，区别于 (7) 的向量 q0；以下只使用本节标量。
再定义
$$
\begin{aligned}
X&=\mathscr D(TH)-k\mathscr D(H),\\
Y&=\langle T^3H,H\rangle-\langle T^2H,TH\rangle+h\mathscr D(H),\\
C_0&=k^2q_0-kq_1,\qquad Z_0=hq_1+ks_0,\\
W&=q_2-2kq_1+k^2q_0.
\end{aligned}
\tag{14}
$$
这些 X/Y 仅为配对标量，不是活动元或原零点坐标。

直接收缩 (5)，逐 rank-one 项给
$$
\frac{\mathcal T_\alpha}{2}
=(\alpha+2)\mathscr D((T-B)(T-S)^2)
+3(\alpha+1)j^2S^2\mathscr D(T-B)
+2(2\alpha+1)j^2E_{\rm pair},
\tag{15}
$$
其中
$$
E_{\rm pair}=q_2-S(2B+S)q_1+BS^2s_0.
$$
例如 (T−t)² f(T)f(t) 的收缩是 2D(f)；最后一项
(T−t)²(T+t) 的收缩是 2s0。倍数与 (12) 一致。

## 5. 不丢 H(B) 厚度的短除

下列均为未取商多项式身份。记
$$
f_H=H(T)(T-S),
$$
$$
\begin{aligned}
R_\phi&=\mathscr D(H)-\mathscr C(f_H,T-S)
+\varepsilon\mathscr D(T-S),\\
R_C&=q_1+Ss_0-2kq_0+\varepsilon q_0,\\
R_E&=q_1-Ss_0.
\end{aligned}
$$
利用 (2) 精确得到
$$
\begin{aligned}
\mathscr D((T-B)(T-S)^2)&=X-SY+\varepsilon R_\phi,\\
S^2\mathscr D(T-B)&=C_0-SZ_0+\varepsilon R_C,\\
E_{\rm pair}&=W-(C_0-SZ_0)+\varepsilon R_E.
\end{aligned}
\tag{16}
$$
第一式用 (T−B)(T−S)=H−ε，再对 D 的二次差展开；第二式用 BS=k−ε、S²=ε−hS−k；第三式直接相同代入。因此不需要底环约化或 H 的两根选择。

令
$$
R_H=(\alpha+2)R_\phi+
3(\alpha+1)j^2R_C+2(2\alpha+1)j^2R_E.
$$
(15) 成为
$$
\boxed{
\frac{\mathcal T_\alpha}{2}
=(\alpha+2)(X-SY)
+(1-\alpha)j^2(C_0-SZ_0)
+(4\alpha+2)j^2W+\varepsilon R_H.
}
\tag{17}
$$

## 6. 实际未平方相位消去 B/S；无需反新头

首一除法固定为
$$
k_R(T)=Q_R(T)H(T)+c_0+c_1T.
$$
定义
$$
\mathfrak d=c_0(h^2-2k)-c_1kh,\qquad
\mathfrak r=-c_0hk+2c_1k^2,\qquad
D_B=k_{RB}S^2(B-S).
\tag{18}
$$
精确余式为
$$
\begin{aligned}
E_D&=D_B-(\mathfrak r-\mathfrak d S)\\
&=\varepsilon\{c_0h-4c_1k+2c_1\varepsilon
-(2c_0+c_1h)S+Q_R(B)S^2(B-S)\}.
\end{aligned}
\tag{19}
$$
它只是原 ε 的普通倍数。这里不使用 $\mathfrak d^{-1}$。

把固定核写成 $\sum K_{ij}T^it^j$。定义
$$
p_0=2,\quad p_1=-h,\quad p_j=-hp_{j-1}-qp_{j-2},
$$
$$
\mathcal K(h,q)=\sum_iK_{ii}q^i+
\sum_{i<j}K_{ij}q^i p_{j-i}(h,q),\qquad K_*=\mathcal K(h,k).
\tag{20}
$$
对称性及 (2) 给
$$
k_{BS}=\mathcal K(h,k-\varepsilon),\quad
\delta K=k_{BS}-K_*=
-\varepsilon\,\mathcal K_q^{[1]}(h;k-\varepsilon,k),
\tag{21}
$$
差商按每个单项式的有限差幂定义。

实际未平方相位给
$$
E_\alpha=k_{BS}-\alpha j^2D_B\in I.
\tag{22}
$$
它不是任意平方后选出的符号。准确原源为：沿 ab092 与 24a42 的同一三点列，写
$$
\widetilde W=\zeta W_n+\delta W,\quad
\widetilde q=\zeta q_n+\delta q,\quad
E_W^{(n)}=\widetilde W+k_{BZ}k_{BS},\quad
E_q^{(n)}=\widetilde q-k_{BZ}D_B,
$$
$$
E_n=\tau_0fW_n+A_\infty j^2q_n.
$$
则
$$
E_\alpha=
\frac{E_W^{(n)}+\alpha j^2E_q^{(n)}
-\zeta E_n/(\tau_0f)-\delta W-\alpha j^2\delta q}{k_{BZ}}.
\tag{23}
$$
Wn/qn 是实际 n 的指定两坐标，δW/δq 来自真实 RV 的两坐标；其余是旧 HB²、U 和最高相位原误差。所有分母 kBZ、τ0、f 已由同图原支持付款。

为了保持下面定义完全不用 j 的分母，直接定义两个纯位置标量
$$
\boxed{
\begin{aligned}
\mathcal A={}&j^2\{\mathfrak dX-\mathfrak rY
-j^2(\mathfrak dC_0-\mathfrak rZ_0)+4\mathfrak d j^2W\}\\
&-K_*(2Y+j^2Z_0),\\
\mathcal B={}&j^2\{2(\mathfrak dX-\mathfrak rY)
+j^2(\mathfrak dC_0-\mathfrak rZ_0)+2\mathfrak d j^2W\}\\
&-K_*(Y+2j^2Z_0).
\end{aligned}}
\tag{24}
$$
A/B 此处是配对标量，区别于活动点；它们的定义不含活动点 A/C 或残余根 B/S。

令
$$
G_\alpha=(\alpha+2)Y+(1-\alpha)j^2Z_0,
$$
$$
E_S^+=j^2E_D-j^2D_B\Phi-(\alpha+1)(E_\alpha-\delta K).
$$
由 (18)–(22) 的直接乘法，
$$
E_S^+=j^2\mathfrak dS-j^2\mathfrak r-K_*(\alpha+1).
\tag{25}
$$
此式甚至不需要把 dfrak 先付成单位。

将 (25) 代入 (17)，只用
(α+1)(α+2)=Φ+2α+1、
(α+1)(1−α)=α+2−Φ，得到
$$
\boxed{
\begin{aligned}
\mathcal L:=\mathcal A\alpha+\mathcal B
={}&\frac{j^2\mathfrak d}{2}\mathcal T_\alpha
+G_\alpha E_S^+
-j^2\varepsilon\mathfrak d R_H\\
&-K_*\Phi(j^2Z_0-Y).
\end{aligned}}
\tag{26}
$$
这是完整普通返回。把 (12) 代入第一项即把 L 返到真实总 mean 与 E_W；其它各项由 (3)、(19)、(21)–(23) 返回。没有倒 $\mathfrak d$、B/S 新头或任意位置范数。

## 7. 一个只含原有序 R/Z 的明确必要式

定义
$$
\boxed{\mathcal N_{RZ}=\mathcal B^2-\mathcal A\mathcal B+\mathcal A^2.}
\tag{27}
$$
完整 ordinary 相位返回只有一行：
$$
\boxed{
\mathcal N_{RZ}
=(\mathcal B-\mathcal A-\mathcal A\alpha)\mathcal L
+\mathcal A^2\Phi.
}
\tag{28}
$$
故 (12)、(26)、(28) 是从真实总 mean、完整 N、原相位、HB 和真实位置定义到 N_RZ 的逐项原系数证书。相位整个二次代数保留；没有把范数当成单位，也没有根据一个相位根推整图结论。

在实际 raw R 帧，h、k、Z 及中心 t 由 a645 的真实零行余因子恢复。因此 (20)、(24)、(27) 只含同一个 ordered R/Z 与固定 K，不含 A/C、B/S、迹权重或物理尺度。若保全部独立定义，按 a645/24a42 的固定逐变量有限差商运输：
$$
F(x^*)-F(x)=\sum_i(x_i^*-x_i)F^{[i]}(x^*_{<i};x_i^*,x_i;x_{>i}).
\tag{29}
$$
逆只用于已付的余因子头、中心头、K 和实际物理尺度；其差用
u*^-1−u^-1=−(u*−u)/(u*u)。K 逆差用
Knew^-1−K^-1=−Knew^-1(Knew−K)K^-1。
这些差商回原 rZ、零行 cofactor、实际 R/Z 和中心定义，不删除任何 nil 层。

## 8. 新位置式非恒零：完整 mod 7 手表

这是定义环境中的非零性见证，不是临界点，不给任何未付量增加原单位。

取 a645 §8 的同一个原有序点
$$
R=\infty,\quad Z_{\rm raw}=-1,\quad K_{\rm raw}=K_0.
$$
原零行和 Hpos 为
$$
k_Z(T)=(T+1)^2(5T^2+26T+6),\qquad
H_{\rm pos}=T^2+\frac{18}{5}T+\frac{11}{10}.
$$
中心为 t0=−1/16。模 7，raw 坐标记 x，中心 T=x−3；准确得到
$$
h=4,\quad k=2,\quad Z=3,\quad j=3,\qquad
k_R(T)=3+6T.
\tag{30}
$$
K0 的逆在 raw 基 (1,x,…,x5) 下模 7 是
$$
J=
\begin{pmatrix}
4&3&0&2&3&0\\
3&4&0&5&4&6\\
0&0&0&0&3&1\\
2&5&0&0&0&0\\
3&4&3&0&4&6\\
0&6&1&0&6&2
\end{pmatrix}.
\tag{31}
$$
这也可直接用 a0ac §2(7) 的六行有理逆约化逐项核得；7 不除其常数分母。

用于本次配对的全部中心向量按 raw 升幂为
$$
\begin{array}{c|l}
T&(4,1)\\
T^2&(2,1,1)\\
T^3&(1,6,5,1)\\
T^4&(4,4,5,2,1)\\
T^5&(2,6,3,6,6,1)\\
H&(6,5,1)\\
TH&(3,5,2,1)\\
T^2H&(5,2,6,6,1)\\
T^3H&(6,6,5,2,3,1)
\end{array}
\tag{32}
$$
直接与 (31) 相乘的完整短表为
$$
\begin{array}{c|c@{\qquad}c|c}
\langle T^2,1\rangle&4&\langle T,T\rangle&1\\
\langle T^3,T\rangle&2&\langle T^2,T^2\rangle&4\\
\langle T^4,T^2\rangle&3&\langle T^3,T^3\rangle&3\\
\langle T^3,1\rangle&3&\langle T^2,T\rangle&5\\
\langle T^2H,H\rangle&2&\langle TH,TH\rangle&1\\
\langle T^3H,TH\rangle&3&\langle T^2H,T^2H\rangle&5\\
\langle T^3H,H\rangle&4&\langle T^2H,TH\rangle&0
\end{array}.
\tag{33}
$$
所以
$$
(q_0,q_1,q_2,s_0)=(3,5,0,5),\quad
\mathscr D(H)=1,\quad\mathscr D(TH)=5,
$$
$$
(X,Y,C_0,Z_0,W)=(3,1,2,2,6).
$$
由 (18)、(20)，
$$
\mathfrak d=2,\quad\mathfrak r=3,\quad K_*=6.
$$
最后直接代 (24)：
$$
\boxed{\mathcal A=2,\quad\mathcal B=4,\quad
\mathcal N_{RZ}=4^2-2\cdot4+2^2=5\ne0\pmod7.}
\tag{34}
$$
这里没有先选 H 的一个根，也没有选相位根。若除掉本例 j²=2，未正乘的线性系数为 1、2，其相位范数为 3；(34) 是全篇使用的正乘版本。

为明确从此表到 QQ 非零的完整来源，在 a645 §6 原图
R=[1:r]、M_r=[[1,0],[r,1]]、
Zoriginal=M_r[z:1] 中，原曲线 F(r,z)=kRZ 满足 F(0,z)=−(z+1)。
(24)、(27) 可以在
Z_(7)[r,z,Acoef^-1,Lcenter^-1]/(F)
中定义，K 的逆只添 7-adic 单位常数分母；本点 Acoef=5、Lcenter=16/5 均为 7 单位。

F 模 7 非零。在 UFD Z_(7)[r,z] 中，(F) 对 7 饱和，局部化上述两个实际定义头后仍然如此。如果 N_RZ 在 QQ 曲线为零，清其 7 次幂分母后将迫其模 7 的 (34) 为零，矛盾。因此 N_RZ 在该 QQ 原曲线函数域中确实非零。

## 9. 两图、全部无穷远与相位厚度

a645 §7 已按完整 ordinary 有序图证明原 R/Z 曲线几何整：它同构于
Y²=u6−8u4+18u²−10
删去已明确没有有序提升的四点。该六次不是任意代数闭特征零域上的有理函数平方，故曲线整。这里仅引用其固定 K 纯几何范围，不迁旧 HBx0 临界结论。

在两个真实中心帧的重叠上，写 T=λT′。先按 a645 的实际原仿射变换运输，再按同一个真实中心平移；这时两中心变量只有可逆斜率 λ。若核另有共同单位 θ，
$$
K'=\theta\,\operatorname{Sym}^5(\lambda)^{\mathsf T}
K\operatorname{Sym}^5(\lambda).
$$
逐定义得
$$
(q_0',q_1',q_2',s_0')
=\theta^{-1}(\lambda^{-2}q_0,\lambda^{-4}q_1,
\lambda^{-6}q_2,\lambda^{-3}s_0),
$$
$$
X'=\theta^{-1}\lambda^{-8}X,\quad
Y'=\theta^{-1}\lambda^{-7}Y,\quad
C_0',Z_0',W'=\theta^{-1}
(\lambda^{-6}C_0,\lambda^{-5}Z_0,\lambda^{-6}W),
$$
$$
\mathfrak d'=\theta\lambda^3\mathfrak d,\quad
\mathfrak r'=\theta\lambda^2\mathfrak r,\quad
K_*'=\theta K_*,\quad j'=\lambda^{-1}j.
$$
因此
$$
\boxed{\mathcal A'=\lambda^{-7}\mathcal A,\quad
\mathcal B'=\lambda^{-7}\mathcal B,\quad
\mathcal N_{RZ}'=\lambda^{-14}\mathcal N_{RZ}.}
\tag{35}
$$
共同核尺度 θ 完全消去。原 R=0、∞ 和其它活动点的原无穷位置由 a645 两个完整图覆盖；未把移动后的点仍配未移动 K0。若中心恢复还未取商，其平移差按 (29) 原样返回。

由 (34)、(35) 和曲线几何整性，(27) 在两个原图的共同函数域中均非零。把这一真实必要式加到每个有限型有序曲线图，所得商是零维有限型 QQ 代数，从而是 Artin、有限维 QQ 代数。这个论证保全部 nil 厚度；没有用 reduced 根数代替长度。

可将 (27) 用作当前实际位置输入的一个明确新行。仍须保实际 A²C、全部 P/N、相位与零行定义、其它真实 mean 和原支持；本文没有计算交理想、长度或排空，也没有把其自由环境当作所有物理解。若添其它已付原量的局部化，Artin 商只取相应完整局部分量，不产生新位置参数。

## 10. 准确结论

在同一 general-trace、exact-e2、HB、整 marked 三次零原图：

1. 原总 mean 由 (12) 普通返回为固定 K 的一个双变量收缩；
2. (16)、(19)、(21)–(26) 保全部 HB、原最高相位与零行误差，消去实际 B/S，不反新对称头；
3. (28) 在整个相位二次代数上给纯有序 R/Z 必要式，(30)–(34) 证明它在原整曲线上非零；
4. (35) 与原两图覆盖保全部无穷位置和实际尺度。

这是新增的真实 mean 位置来源。它没有重跑任何旧算尾，没有新增 FIRST，没有独立解某个复根，也没有把新位置式或范数预付为原单位。

完整复核范围：root 与 geometry 均已全文读完本篇 579 行；root 逐项重展 (16)、(25)–(28)，并手乘核对 K0 的六行模 7 逆、九个中心向量及全部十四配对；geometry 独核完整 HB/相位余项、总 mean 倍数、7 饱和提升和两图权。stable 另行纯手核 (10)–(12) 及 (31)–(33) 的显示配对表。所有数学程序、导入、AST 执行仍为 0；各旧来源只按列明范围引用。
