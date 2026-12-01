# R150：严格总和二剩余均值支的整个一次头付款、真实三条纯权来源与二十八元 Gram 比值核

AI-assisted research note — 2026-12-01 UTC.

性质：完整纯推导；数学程序、导入、AST、pilot、FIRST 均为零。

## 1. 只继续同一个完整原闭面

原理想仍是严格总和二 Ui=2m 补面、p=0、
十个真实 RNC 线性头共同零的 J，再加准确 J0=0：
$$
I_0=J+(J_0),\qquad J_0=C_N(\mathbf1,U).
\tag{1}
$$
全部原 P/H、四 mean、实际 K/Gamma/查询/幅度、自项、
28 条真实余式及 FbarZ 保持同点。
另一 J0 开图不迁入本篇单位。

直接父稿为 4263 的完整数学正文
blob 70b1a6712dddef87b01d4474dfe2e022d95f6750，
20411 B /787 换行，SHA256
39caf7d6ffa9f7cd54364cb0bddb40a48e0bac671fe7c6dfa74389defcd384ae。
它给 C0 的完整 ordinary 逆、实际 A 首一二次、
三个真实一次余式的完整六列，以及纯权十六次。

本篇不延改该稿。
新增的是：支付第一真实一次余式的整个最高头，
把 A 线性恢复，再把所有选定 mean 和节点 SN
精确压为同一个 QQ[omega] 上的三个完整多项式。
其中新剩余 mean 给头显式非零的十四次。

这里没有对三个一元多项式运行 gcd 或测试成员。
不给它们的理想预报为单位，也不把有限核当作原图为空。

## 2. 父稿的两个完整整数二次

沿父稿
$$
\lambda=1+\omega,\quad v=1-2\omega,\quad
B=\frac{3v^2}{8\lambda^3},
$$
$$
\Psi=16\omega^2-8\omega+3,\quad
\Theta=16\omega^2-16\omega+3,\quad C_0=\Psi/(4\lambda).
\tag{2}
$$
omega、lambda、v、1+2omega、B、Theta、Psi 都已有本准确图的
实际 ordinary 逆；C0 的逆是父稿 (18)，不反未知 norm。

仍用原实际 rfrak=Bk、A=lambda pfrak-omega。
父稿的原恢复差是
$$
\mathfrak r_*=1+(C_0/\omega)A,\qquad
\mathfrak r-\mathfrak r_*=-b/(\omega\mathfrak r),
$$
$$
f_*= \omega+\frac{\omega-C_0A}{B\lambda},\qquad
f-f_*=\frac b{B\lambda\mathfrak r}.
\tag{3}
$$
每式保独立定义费，rfrak、A 是实际旧单位。

以下用 Q、Ustar 表示父稿的整数多项式；
它们不是原四向量 U 的新定义：
$$
Q=q_2A^2+q_1A+q_0,\qquad
U_\star=u_2A^2+u_1A+u_0,
\tag{4}
$$
$$
\begin{aligned}
q_2&=\Psi\Theta,\\
q_1&=8\omega(\Psi v-4\omega\lambda),\\
q_0&=8\omega^2(2\lambda^2+\Psi),
\end{aligned}
$$
$$
\begin{aligned}
u_2&=-512\omega^3+320\omega^2-224\omega+24,\\
u_1&=64\omega^4+64\omega^3-4\omega^2-4\omega+27,\\
u_0&=368\omega^4-32\omega^3+44\omega^2+12\omega.
\end{aligned}
\tag{5}
$$
q2 是已付单位，但 u2 不作单位。

原来源不能只写“取商后相等”。
令
$$
q(\mathfrak r,A)=
\lambda\mathfrak r^2-2(A+3\omega)\mathfrak r+4B\lambda^2+8\omega,
$$
以及父稿的原 weighted mean
$$
\Phi=H\lambda\mathfrak r-2vK
-A(M_3A/\omega+L_0-24\lambda\mathfrak r)
=-2B\lambda^4\tau(U\,Emean)/\omega.
$$
其中 H、K、M3、L0 均按父稿固定多项式。
完整正乘桥为
$$
\begin{aligned}
Q={}&16\omega^2\lambda\,q(\mathfrak r,A)
+\frac{16\omega\lambda}{\mathfrak r}b
[\lambda(\mathfrak r+\mathfrak r_*)-2(A+3\omega)],\\
U_\star={}&4\omega\Phi+\frac{4\lambda(H+24A)}{\mathfrak r}b.
\end{aligned}
\tag{6}
$$
q(rfrak,A)=2(a-rfrak A) 是完整定义身份。
(6) 连父稿全部 Ev/self/尺度费用给 Q、Ustar 的原标签。

## 3. 不是泛型的一次头

定义完整整数多项式
$$
\ell_1=q_2u_1-u_2q_1,\qquad
\ell_0=q_2u_0-u_2q_0.
\tag{7}
$$
它们的 omega 次数恰为八，最高系数分别是
16384、94208。
字面有
$$
\boxed{L=\ell_1A+\ell_0=q_2U_\star-u_2Q.}
\tag{8}
$$
本篇开始时不倒 ell1，也不假定它不在某个物理纤维上消失。

固定十六阶矩阵 T16，列顺序为
$$
\ell_1,\omega\ell_1,\ldots,\omega^7\ell_1,\quad
\ell_0,\omega\ell_0,\ldots,\omega^7\ell_0
$$
在 1,omega,...,omega15 上的升幂系数。
以下纯手算证明 detT16 是一个非零整数。

## 4. 完整模 11 短除与普通系数见证

这一步仅用于证明固定 QQ 常数 detT16 非零；
不选一个物理点，也不程序采样。

由 (5) 的完整系数，模 11 有
$$
\begin{array}{ll}
q_2=3x^4+x^3+4x^2+5x+9,&
q_1=8x^4+4x^3+10x^2+2x,\\
q_0=x^4+x^3+7x^2,&
u_2=5x^3+x^2+7x+2,\\
u_1=9x^4+9x^3+7x^2+7x+5,&
u_0=5x^4+x^3+x .
\end{array}
\tag{9}
$$
这里 x 是 omega 的模 11 记号。

逐项乘开 (7)，得
$$
\begin{aligned}
\ell_1={}&5x^8+7x^7+5x^6+10x^5+2x^4+3x^3+7x^2+7x+1,\\
\ell_0={}&4x^8+3x^7+4x^6+2x^4+6x^3+2x^2+9x .
\end{aligned}
\tag{10}
$$
两个原八次最高项 5、4 均保持，固定矩阵没有 degree-drop 缺口。

置 P=9ell1、Q0=3ell0，则
$$
P=x^8+8x^7+x^6+2x^5+7x^4+5x^3+8x^2+8x+9,
$$
$$
Q_0=x^8+9x^7+x^6+6x^4+7x^3+6x^2+5x.
\tag{11}
$$
只在本节 Q0 是这个模 11 多项式。

固定中间多项式为
$$
\begin{aligned}
R_7&=x^7+9x^5+10x^4+2x^3+9x^2+8x+2,\\
S_6&=x^6+10x^5+8x^4+8x^3+9x^2+10x+5,\\
T_5&=x^5+8x^4+9x^3+6x^2+2x+4,\\
V_4&=x^4+10x^3+10x^2+7x+6,\\
W_3&=x^3+x^2+4x+2,\\
X_2&=x^2+3x+4,\qquad Y_1=x+9.
\end{aligned}
\tag{12}
$$
完整八条短除都是固定多项式乘法：
$$
\begin{aligned}
Q_0&=P+R_7,\\
P&=(x+8)R_7+3S_6,\\
R_7&=(x+1)S_6+2T_5,\\
S_6&=(x+2)T_5+5V_4,\\
T_5&=(x+9)V_4+8W_3,\\
V_4&=(x+9)W_3+8X_2,\\
W_3&=(x+9)X_2+6Y_1,\\
X_2&=(x+5)Y_1+3.
\end{aligned}
\tag{13}
$$
所以两个完整八次模 11 互素，T16 模 11 可逆。

令
$$
D_\ell=\det T16\in\mathbf Z\setminus\{0\}.
$$
伴随第一列给实际 QQ[omega] 多项式 Rell、Sell，次数至多七，
满足
$$
D_\ell=R_\ell\ell_1+S_\ell\ell_0.
\tag{14}
$$
因此在原未取商环
$$
\boxed{
\ell_1\frac{R_\ell-S_\ell A}{D_\ell}
=1-\frac{S_\ell}{D_\ell}L.
}
\tag{15}
$$
(8) 把右端误差返回真实原源。
这支付整个 ell1=0 面及其所有 nil。
唯一新除数 Dell 是固定非零 QQ 常数，不是参数 norm。

## 5. 真正唯一的 A 恢复与原支持

由 (15)，定义
$$
A_*=-\ell_0/\ell_1,\qquad A-A_*=L/\ell_1.
\tag{16}
$$
保全部原定义费后，这是同一个实际 A 的线性恢复。
不选首一二次的一根，也不以其判别式反演。

实际 A 原本已有 4258 的普通逆，
所以 ell0 也有实际单位见证：
ell0=L-ell1 A，连原 A 和 ell1 的逆有限展开即可。
不把这个付款迁到裸 QQ[omega] 全部点上。

同理定义纯多项式
$$
\rho_\ell=4\omega\lambda\ell_1-\Psi\ell_0.
$$
由 (3)(8) 有完整身份
$$
\boxed{
\rho_\ell=4\omega\lambda\ell_1\mathfrak r
-\Psi L+\frac{4\lambda\ell_1}{\mathfrak r}b.
}
\tag{17}
$$
故 rhoell 在原图上也是已付单位。
这些单位均使用同点真实支持，不是删除它们的零纤维之后猜测。

## 6. 第一完整纯权行：原十六次的正反

父稿 S4 的列是 Q,AQ,Ustar,A Ustar，
行基为 (1,A,A²,A³)。
其行列式 R16 已给真首一十六次，最高系数
2^25·3²·5·7。

为写反向，令
$$
\ell_2=q_1u_0-q_0u_1.
$$
直接展开这个固定四阶行列式，字面
$$
\boxed{\mathcal R_{16}=\ell_0^2-\ell_1\ell_2.}
\tag{18}
$$
同时 q2ell2=q1ell0-q0ell1。
于是
$$
\boxed{
\ell_1^2 Q=
q_2\mathcal R_{16}
+L(q_2\ell_1A-q_2\ell_0+q_1\ell_1).
}
\tag{19}
$$
使用已经付过的 q2 和 ell1，
(8)(19) 给精确普通等价
$$
(Q,U_\star)=(L,\mathcal R_{16})
\tag{20}
$$
于同一个已付支持环中。
实际 inverse-error 仍保，不只用某个函数域中的相等。

## 7. 从实际十个 trace 条目重建剩余 mean

本节只使用父稿已经完整给出的真正矩阵有限式
$$
M_{\!E,*}=\tau_a((U^2-2U)Emean)
$$
经 (3) 恢复后的表达。
父稿 (33)/(36) 是其定义。下面同时列出原比较矩阵及全部十项，
使新展开可由实际矩阵直接复核。

记
$$
c=C_0/\omega,\quad
\mathfrak r_*=1+cA,\quad
f_*=\omega+\frac{\omega-C_0A}{B\lambda},\quad
\mathfrak p_*=(A+\omega)/\lambda,
$$
$$
\mathfrak q_*=(2A+\omega\mathfrak r_*)/\lambda.
\tag{21}
$$
由下述完整 trace 展开，正确的恢复式为
$$
\begin{aligned}
M_{\!E,*}={}&
B[8f_*^2+32f_*A+8\omega f_*+64\lambda A^2-32\omega A+18\omega]\\
&+\frac{8f_*}{\lambda}(C_0A-\omega)
+\frac4{\lambda^2}\mathcal Q_E(A),
\end{aligned}
\tag{22}
$$
其中
$$
\begin{aligned}
\mathcal Q_E(A)={}&
[1+12\omega+8\omega^2-6\lambda C_0+\lambda^2C_0^2/\omega]A^2\\
&+[5\lambda C_0-14\omega-8\omega^2]A+\omega(4-\omega^2).
\end{aligned}
\tag{23}
$$

### 7.1 两个实际比较矩阵与全部十项

本小节临时把 $\mathfrak p,\mathfrak q,\mathfrak r$ 简写为
$p_s,q_s,r_s$，它们不是命名面中的原 $p$。
令 $h_s=r_s-q_s$，始终保
$A=\lambda p_s-\omega$。

父稿的完整矩阵为
$$
D_{\rm cal}=
\begin{pmatrix}
2f&4f+4p_s&4p_s-2q_s&4\omega(1-p_s)\\
0&-2f-4p_s&2q_s-2p_s&\omega(4p_s-3)\\
p_s/B&q_s/B&4A&\omega h_s/B\\
1&4p_s-2&2h_s&4\omega(1-p_s)
\end{pmatrix},
$$
$$
M_E=
\begin{pmatrix}
0&-2B&4B&2\omega B\\
0&2B&-2B&-2\omega B\\
1&0&2B\lambda&0\\
0&-2B&0&2\omega B
\end{pmatrix}.
\tag{24a}
$$
以 0、1、2、3 标记矩阵下标。恰有十个非零 trace 条目：
$$
\begin{aligned}
\operatorname{Tr}(M_E D_{\rm cal}^2)={}&
-2B(D^2)_{10}+4B(D^2)_{20}+2\omega B(D^2)_{30}\\
&+2B(D^2)_{11}-2B(D^2)_{21}-2\omega B(D^2)_{31}\\
&+(D^2)_{02}+2B\lambda(D^2)_{22}
-2B(D^2)_{13}+2\omega B(D^2)_{33}.
\end{aligned}
\tag{24b}
$$
这里右端 $D$ 均指 (24a) 的 $D_{\rm cal}$。
各项从矩阵乘法逐项为
$$
\begin{aligned}
(D^2)_{10}&=2p_s(q_s-p_s)/B+\omega(4p_s-3),\\
(D^2)_{20}&=(2fp_s+4Ap_s+\omega h_s)/B,\\
(D^2)_{30}&=2f+2p_sh_s/B+4\omega(1-p_s),\\
(D^2)_{11}&=(2f+4p_s)^2+2q_s(q_s-p_s)/B
+\omega(4p_s-3)(4p_s-2),\\
(D^2)_{21}&=[4fp_s+4p_s^2-2fq_s-4p_sq_s+4Aq_s
+\omega h_s(4p_s-2)]/B,\\
(D^2)_{31}&=8f(1-p_s)+12p_s-16p_s^2+2q_sh_s/B
+4\omega(1-p_s)(4p_s-2),\\
(D^2)_{02}&=4fq_s+8p_sq_s-8p_s^2+16Ap_s-8Aq_s
+8\omega(1-p_s)h_s,\\
(D^2)_{22}&=16A^2+
[4p_s^2-4p_sq_s+2q_s^2+2\omega h_s^2]/B,\\
(D^2)_{13}&=\omega(4p_s-3)[-2f-4p_s+4\omega(1-p_s)]
+2\omega h_s(q_s-p_s)/B,\\
(D^2)_{33}&=4\omega(1-p_s)+\omega(4p_s-2)(4p_s-3)
+2\omega h_s^2/B+16\omega^2(1-p_s)^2.
\end{aligned}
\tag{24c}
$$
特别，trace 的全部 $f$ 项是
$$
8Bf^2+f(32BA+8\omega B+8q_s).
\tag{24d}
$$
它的带 $B$ 的常项收为
$B(64\lambda A^2-32\omega A+18\omega+4\omega^2)$。

完整 mean 还必须减去原三配对给出的校正
$16fp_s+24\lambda p_s^2-16\omega p_s+4\omega h_s+4B\omega^2$。
故正确的未恢复式为
$$
\begin{aligned}
M_{\!E}={}&
B[8f^2+32fA+8\omega f+64\lambda A^2-32\omega A+18\omega]\\
&+4f(2\mathfrak q-4\mathfrak p)+4\mathcal C,
\end{aligned}
\tag{24}
$$
$$
\begin{aligned}
\mathcal C={}&
(1+4\omega)\mathfrak p^2-(4+6\omega)\mathfrak p\mathfrak q
+(\omega+2)\mathfrak q^2+4\omega(\mathfrak q-\mathfrak p)\\
&+\omega(3-2\mathfrak p-2\mathfrak q)(\mathfrak r-\mathfrak q)
+\omega(1+2\omega)(\mathfrak r-\mathfrak q)^2.
\end{aligned}
\tag{25}
$$
使用 $A=\lambda\mathfrak p-\omega$，没有用首一二次短除。

代 (21) 后，
$2\mathfrak q_*-4\mathfrak p_*=2(C_0A-\omega)/\lambda$，
并且
$$
\mathcal C=\mathcal Q_E(A)/\lambda^2.
\tag{26}
$$
其 $A^2,A,1$ 三个分子逐项分别为
$1+12\omega+8\omega^2-6\lambda C_0+\lambda^2C_0^2/\omega$、
$5\lambda C_0-14\omega-8\omega^2$、
$\omega(4-\omega^2)$。
这给 (22) 的完整字面展开，未借 $Q=0$。

### 7.2 完整整数二次及其全部系数

置
$$
D_*=B\lambda,\qquad y=\omega(D_*+1)-C_0A,\qquad f_*=y/D_*.
$$
正乘实际旧单位，定义
$$
E_\star=48\omega v^2\lambda^3 M_{\!E,*}.
\tag{27}
$$
把正确的 (22) 通分，得到
$$
\begin{aligned}
E_\star=128\omega\lambda^4\{&
8y^2+8y[(4D_*+C_0)A+(D_*-1)\omega]\\
&+64D_*^2\lambda A^2-32D_*^2\omega A+18D_*^2\omega
+4B\mathcal Q_E(A)\}.
\end{aligned}
\tag{28}
$$
因 $D_*=3v^2/(8\lambda^2)$、$C_0=\Psi/(4\lambda)$，
(28) 的全部分母被外面倍数正清。故
$$
E_\star=e_2^\#A^2+e_1^\#A+e_0^\#\in\mathbf Z[\omega,A].
\tag{29}
$$

为显示全部整数系数，令
$$
F_*=\omega(3v^2+8\lambda^2)-2\lambda\Psi A,
$$
$$
J_E=\Psi^2+16\omega(1+12\omega+8\omega^2)-24\omega\Psi,
\qquad K_E=5\Psi-56\omega-32\omega^2.
$$
由 $y=F_*/(8\lambda^2)$，(28) 的前两项准确合为
$96\omega v^2F_*(\omega+2A)$。
于是完整七项表达是
$$
\begin{aligned}
E_\star={}&96\omega v^2F_*(\omega+2A)
+1152\omega\lambda v^4A^2-576\omega^2v^4A+324\omega^2v^4\\
&+12\lambda v^2J_EA^2+48\omega\lambda v^2K_EA
+192\omega^2\lambda v^2(4-\omega^2).
\end{aligned}
\tag{29a}
$$
进一步，字面
$$
E_\star=12v^2\widehat E,\qquad
\widehat E=\widehat e_0+\widehat e_1A+\widehat e_2A^2,
$$
$$
\begin{aligned}
\widehat e_0&=144\omega^5+124\omega^4+44\omega^3+91\omega^2,\\
\widehat e_1&=-256\omega^5+192\omega^4+144\omega^3-244\omega^2+60\omega,\\
\widehat e_2&=256\omega^5-384\omega^4-224\omega^3
+312\omega^2-95\omega+9.
\end{aligned}
\tag{29b}
$$
这十五个非零整数系数可直接由 (29a) 逐项核。
例如 $J_E=256\omega^4-512\omega^3+544\omega^2-104\omega+9$；
除以显示的字面因子 $12v^2$ 只是表达整式，
不是反未知头。其原来源仍是 (27)。

## 8. 正确十四次纯权行与原 mean 反向

固定三阶矩阵 S3 的列依次为 Q、Ustar、Estar，
行基严格为
$$
(1,A,A^2).
$$
定义
$$
\mathcal D_{14}(\omega)=\det
\begin{pmatrix}
q_0&u_0&e_0^\#\\
q_1&u_1&e_1^\#\\
q_2&u_2&e_2^\#
\end{pmatrix}.
\tag{30}
$$
伴随第一列给 D14 是三个真实行的普通组合；
不反 det，也不把必要消失条件叫作排空。

### 8.1 最高层抵消与真正下一层

(29b) 给 $E_{\star,7}=48Q_4$，因此十五次头字面为零。
必须继续计算，而不能继续引用旧十五次头。

定义二次整式 $V_E=\widehat E-\omega Q$。由 (5)(29b)，
其全部三个系数为
$$
\begin{aligned}
[V_E]_{A^0}&=156\omega^4+4\omega^3+91\omega^2,\\
[V_E]_{A^1}&=-32\omega^4+288\omega^3-268\omega^2+60\omega,\\
[V_E]_{A^2}&=-448\omega^3+384\omega^2-104\omega+9.
\end{aligned}
\tag{31}
$$
固定列初等变换和字面因子给
$$
\mathcal D_{14}=12v^2\det(Q,U_\star,V_E).
$$
右端次数至多十四。$Q,U_\star,V_E$ 的四次系数向量，
按 $1,A,A^2$ 升幂，分别为
$(144,-256,256)$、$(368,64,0)$、$(156,-32,0)$。
所以
$$
\begin{aligned}
[\omega^{14}]\mathcal D_{14}
&=48\det\begin{pmatrix}
144&368&156\\-256&64&-32\\256&0&0
\end{pmatrix}\\
&=48\cdot256[368(-32)-156\cdot64]\\
&=\boxed{-2^{20}\,3\,5\,17\ne0}.
\end{aligned}
\tag{32}
$$
故确为十四次。此符号对应始终使用的升幂行基。

### 8.2 完整 ordinary 等价

令
$$
m_1=q_2e_1^\#-e_2^\#q_1.
$$
按 (30) 的同一符号，直接有
$$
\boxed{
\ell_1q_2E_\star
=-q_2\mathcal D_{14}+\ell_1e_2^\#Q+m_1L.
}
\tag{33}
$$
所有项都是未取商多项式乘积。

q2、ell1 和 (27) 的倍数都是实际已付单位。
所以 (20)(33) 给精确普通等价
$$
(Q,U_\star,E_\star)=(L,\mathcal R_{16},\mathcal D_{14}).
\tag{34}
$$
这是真正使用的完整剩余 mean；
未把一行的系数对当成两条未经来源的原条件。

## 9. 原节点 SN 的完整纯权三十四次

父稿真正节点给
$$
S_N=2N_{\widetilde G}(g)-P(g),
$$
$$
\begin{aligned}
S_N={}&16(f+1)^2+8\omega(f+1)+2\omega(4\omega+1)\\
&-\mathfrak r(2f+3+2\omega)(4f+9+4\omega)\\
&+\frac{\mathfrak r^2}{B}(8A+4\omega-5-2\lambda\mathfrak r).
\end{aligned}
\tag{35}
$$
原节点 P 本身继续保，不只保这个差。

为给完整整数输入，定义
$$
F_*=\omega(3v^2+8\lambda^2)-2\lambda\Psi A,\qquad
Z_*=F_*+3v^2,
$$
$$
R_*=4\omega\lambda+\Psi A,\qquad
H_*=(16\omega-\Psi)A+4\omega^2-14\omega.
\tag{36}
$$
沿 (3) 恰有
$$
f_*=\frac{F_*}{3v^2},\quad
\mathfrak r_*=\frac{R_*}{4\omega\lambda},\quad
8A+4\omega-5-2\lambda\mathfrak r_*=\frac{H_*}{2\omega}.
$$
所以实际旧单位正乘
$$
S_\star=36\omega^3\lambda v^4\,S_N(f_*,\mathfrak r_*,A)
\tag{37}
$$
给出明确整数多项式
$$
\begin{aligned}
S_\star={}&
64\omega^3\lambda Z_*^2
+96\omega^4\lambda v^2Z_*
+72\omega^4\lambda v^4(4\omega+1)\\
&-\omega^2R_*[2F_*+3v^2(3+2\omega)]
[4F_*+3v^2(9+4\omega)]\\
&+3\lambda^2v^2R_*^2H_*.
\end{aligned}
\tag{38}
$$
(3) 的有限三次差先返回 b；实际原尺度和查询误差继续父稿。
不能把 (37) 当成没有恢复费用的原字面替换。

写
$$
S_\star=s_0+s_1A+s_2A^2+s_3A^3.
$$
(38) 固定全部四个系数。
每项的 omega 次数至多十，故 deg sj≤10。

定义完整纯权多项式
$$
\boxed{
\mathcal N_{34}
=s_0\ell_1^3-s_1\ell_0\ell_1^2+s_2\ell_0^2\ell_1-s_3\ell_0^3.
}
\tag{39}
$$
它的原 ordinary 乘子可完整写成
$$
\ell_1^3S_\star-\mathcal N_{34}=L\,V_S,
$$
$$
\begin{aligned}
V_S={}&s_1\ell_1^2
+s_2(\ell_1^2A-\ell_1\ell_0)\\
&+s_3(\ell_1^2A^2-\ell_1\ell_0A+\ell_0^2).
\end{aligned}
\tag{40}
$$
因此在已付 ell1 上，SN 与 N34 正反完全等价。
没有除 s3 或其任何因子。

### 9.1 三十四次头不是猜测

(38) 的 omega10 层逐项为
$$
\begin{aligned}
S_{\star,10}(A)={}&
1024(5-8A)^2+1536(5-8A)+4608\\
&-32768(1+4A)(1-A)^2
+768(1+4A)^2(1-4A)\\
={}&256(23-612A+1104A^2-704A^3).
\end{aligned}
\tag{41}
$$
ell1、ell0 的八次头是 2^14、94208；
其负比为 -23/4。
所以 (39) 的最高层恰为
$$
(2^{14})^3 S_{\star,10}(-23/4).
$$
括号内
23+3519+36501+133837=173880，
故
$$
\boxed{[\omega^{34}]\mathcal N_{34}
=2^{53}\,3^3\,5\,7\,23\ne0.}
\tag{42}
$$
这里仅是整个整数多项式的最高系数运算，
不是选择一个实际 A 根，不能据它声称原图为空。

## 10. 同一个 QQ[omega] 三源与全部原反向

由 (20)(34)(37)(40)，在本篇全部已付支持上，
选定的完整源精确为
$$
\boxed{
(Q,U_\star,E_\star,S_\star)
=(L,\mathcal R_{16},\mathcal D_{14},\mathcal N_{34}).
}
\tag{43}
$$
这首先是在原独立定义差的比较环内陈述；
第 12 节把每个差正乘回原源。
原 A 的线性定义 L=0 同时保留。

因此 A 不是新自由变量；
它通过 (16) 唯一恢复。
真正保留的纯权三源是
$$
\mathcal R_{16}(\omega),\quad
\mathcal D_{14}(\omega),\quad
\mathcal N_{34}(\omega)
\in\mathbf Z[\omega].
\tag{44}
$$
度数准确为 16、14、34。
本篇没有计算它们在 QQ[omega] 中的 gcd，
也没有把三个多项式“各自非零”冒称共同无零。

父稿的四 mean 反向保持：
i mean 已由旧 Bk 恢复，
tau(Emean) 由 b=0 与旧 a 返回，
tau(U Emean) 由 Ustar 返回，
tau((U²−2U)Emean) 由 Estar 返回，
而 W=(ei-alpha U)/s 给
tau(W Emean)=omega[Ei-tau(U Emean)]。
原 V/四权伴随随后返全部四 mean。

节点 P/H 仍以同一 g、同一归一矩阵形成：
$$
F_{P,i}=P(g)+8\widetilde\chi,\qquad
F_{H,i}=N_{\widetilde G}(g)+4\widetilde\chi.
$$
保 FP,i 时，SN=2FH,i-FP,i 返回 FH,i。
全部其它 P/H/mean/K/RNC 及 28 条真实余式、FbarZ
仍同点保留，不只留下这三个纯权必要式。

## 11. 明列 normalized 核的二十八与八十四界

(32) 是非零 QQ 最高系数。
因此 D14 除以该常数即为真正首一十四次原来源。

先取 QQ[omega]/(D14)，完整长度为十四。
再施全部真实纯权支持和 (14)(15) 的 ell1 支持；
有限 Artin 局部化为 Fitting 直和因子，
保持所有 nil，长度不会增加。
R16、N34 与其它原条件再取商，也不增加长度。

A 已由 (16) 线性恢复，不再乘原 A 二次的度数。
rfrak/f/k/六 normalized Gram 边也都是同点已付有理函数。
保完整有序二次
$$
\Delta_U^2=9t^2+4t+4,\qquad t=v/(2\lambda),
$$
并同时保原 DeltaU/四权支持，得到
$$
\boxed{\text{明列 normalized 权/Gram 比值核长度}\le28.}
\tag{45}
$$
不选 c/d 的一根，不误称后续商仍自由二十八元。

若另外只列实际相对幅度 zeta=eta/delta，
原 chi=eta³ 和 FP,i 给整个首一三次
zeta³+P(g)/8=0。
保原 zeta 单位及所有定义差后，
$$
\boxed{\text{上述核连同实际 }\eta/\delta\text{ 的长度}\le84.}
\tag{46}
$$
不重复计 j2 或任意已经实际恢复的坐标。

(45)(46) 不计 delta 本身、真实 w/四活动位置、
Gamma、tau0、原 K 列匹配与未列矩阵轨道。
给定 Artin 系数底环的同一明列核，界乘该底环长度。
所有实际高 P/H/均值与 28 源仍要共同满足；
有限界不是原普通排空。

## 12. 全部 ordinary 费用与实际尺度

### 12.1 不把比较矩阵当原字面矩阵

父稿 Dact=V^-1(Gtilde diag(a))V、
MEact=V^-1 diag(U²−2U)V 都由真实 V 构成。
其逆只用旧 rest 三差、四权和 s。

(24) 是父稿真实比较矩阵的有限展开。
Dact-Dcal 的每个条目仍保原 H0/J0/Li/Ji、
i mean、G/K/Gamma/查询定义和全部 self 费；
特别 TrD、Tr(M_U D) 的自项来源未被丢弃。

原 Ev/r²=e、Ui-2、四矩与 rest 三次递推继续保全部 e²/e³。
MEact-ME 包括 U²−2U 的完整平方差，
不只使用约化零点上的乘法表。

### 12.2 全部新 trace 与恢复差

令 Dact=Dcal+epsilonD、MEact=ME+epsilonE。
完整新 trace 差是
$$
\begin{aligned}
&\operatorname{Tr}(MEact Dact^2)-\operatorname{Tr}(ME Dcal^2)\\
={}&\operatorname{Tr}(ME[Dcal\,epsilonD+epsilonD\,Dcal+epsilonD^2])
+\operatorname{Tr}(epsilonE[Dcal+epsilonD]^2).
\end{aligned}
\tag{47}
$$
d、F、权同时随实际 G 改变。
原 mean 的差继续保
DeltaD Deltad、(Deltad)²、DeltaF Deltad 以及
Delta(U²−2U)=2(U-1)DeltaU+(DeltaU)²。

先按 (3) 恢复 rfrak/f，再恢复 pfrak/qfrak，
最后使用 (16)。
每步对有限多项式按
X^n-Y^n=(X-Y)sum X^(n-1-j)Y^j
形成确切差商；平方/立方所有混合项保留。
这给 (22)(27)(37)(43) 的全部未取商标签。

### 12.3 新头、分母和整数伴随

T16 的全部列与顺序固定，证明只用 (9)–(13) 的完整有限乘法。
其非零 det 作为 QQ 常数出现，逆的确切原误差是 (15)。
没有在 QQ(omega) 中倒一次头后忘记它的零面。

(19)(33)(40) 是固定有限多项式正乘桥；
q2、ell1、B、omega/lambda/v 的每个逆都用原 ordinary 见证。
S4、S3 的 det 只正乘，不付其参数因子。
全部新纯权三源都携带实际 NUM/DEN 的完整正乘定义，
没有一个规范零代表冒称原单位。

### 12.4 真正的 Gamma、delta 与全部剩余源

原归一仍是 G=delta Gtilde、F=delta f、
chi=delta³ chitilde、chi=eta³。
实际 i 节点有 Gamma_i³ P 和 Gamma_i² H 两个原倍率。
所有 Ui²/Ui³、Gamma/K/查询的定义差按父稿有限展开。

N 的查询差保 CN(V,epsilon)+N(epsilon)，
矩阵变化再加 N_DeltaG(V+epsilon)；
P 的完整三次差保三项 polar 与 P(epsilon)。
故 (35)(37)(40) 真正返回原两节点，而非一个自由 cubic。

两 primitive 图继续原 Sym5/K/Gamma/公共尺度同态，
全部无穷端与 nil 保留。
所有已发表稿和失败冻结尾保持原范围；
本篇未运行任何数学程序，也不把新三条纯权源的共因子作未经计算的结论。

## 13. 未执行稿的明确更正记录

未发表的 763 行稿 01e8ea176d09e26b2af69d8208601ef0ba58f71e
在 (22)/(24) 的 $f^2,f$ trace 系数上有错误；
其旧整数 E、十五次头和 30/90 界均停用。
同样停用尚未登记或执行的旧 source
1b10f64fb06b0747cf310e749da75f86adf676a2。
该源数学执行次数为零。

本篇以 (24a)–(24d) 的完整十条实际乘法重新给出
正确 (22)/(24)/(28)，再由全部系数 (29b) 得真正十四次。
原已审 4263 的矩阵定义及有限 e_j 定义不依赖该错误短展开，
并未被改动；R16、ell1/ell0 付款和 N34 全部原来源也不变。

本篇仍不计算三源 gcd 或成员。
若后续固定唯一目标仍为 $S^{15}$，
其合理性应来自真正十四维首一商及 $15\ge14$，
不得再引用旧错误十五次行。
