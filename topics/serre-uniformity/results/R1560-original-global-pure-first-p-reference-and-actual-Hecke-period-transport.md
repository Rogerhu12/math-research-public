# R1560：原纯格的全局首 p 参考、实际 odd-Hecke 重构与同一 period 理想运输

日期：2026-11-30。Astra-serre-24b8836b；global_route。

**已证明以下同一原纯格中的全局构造和有限读取。** R1555 的完整 principal parts 在正 deck 没有 polynomial 余核。结合原 ordinary 迹在 \(P/p^2P\) 上的单射，这给一个真正属于全局 P 的正则生成元参考；不是分别选取各 SS 的 meromorphic lift。原 actual good-Hecke 随后从该一个参考读出整个 \(P/p^2P\) 的 ordinary 像，包含此前负 deck 的一维 regular 商。

对 whole-MW，这只是同一实际正则模的整换基。原理想 I、行格饱和与 \(I/pI\) 都保持；尤其原每个 \(z_j\bmod pI\) 完全不变。本文不从这个重构式推出末列非包含，不把奇 Hecke 声称为保 whole-MW 的算子，也不把原点的 period 坐标换成任意首剩余。

## 1. 同一实际格与字面 ordinary 迹

保持 R1542、R1546、R1555 的所有源与规范：
$$
p=12g-1=6n+5>37,\quad k=n+1,\quad m=(p-1)/2,
$$
$$
B=b^3,\quad r=1-B,\quad H=r^k\mathcal A,\quad\bar{\mathcal A}=A=bQ(B),
$$
$$
R_2=W[b,1/(rH)]/p^2,\qquad
\overline R=\mathbf k[b,1/(rA)].
$$
字面 H 和物理有界根未另缩放。原纯 W-格 P 的首中心同构是
$$
S:P/pP\xrightarrow{\sim}V=V_+\oplus V_-,
\quad V_+=b\mathbf k[B]_{\le n},\quad
V_-=\ker\mathfrak c\subset\mathbf k[B]_{\le n},
$$
$$
\mathfrak c(F)=[B^{2n+1}](1-B)^{2n+2}Q(B)F(B).
\tag{1560.1}
$$
固定参考格仍为
$$
\widetilde V=bW[B]_{\le n}\oplus
\mathscr D(b^2W[B]_{\le n-1}),\qquad
\mathscr D=r\partial_b^2-4b^2\partial_b-\tfrac94b.
$$

R1542 的**实际**映射
$$
\nu:P/p^2P\hookrightarrow R_2,\qquad
\bar\nu=S
\tag{1560.2}
$$
是 W/p² 线性单射。其第一 p 类为
$$
\mathfrak c_{\rm ord}(T)=
\left[(\nu(\Omega)-\widetilde T)/p\right]\in\overline R/V,
\qquad S(\bar\Omega)=T.
\tag{1560.3}
$$
R1555 已构造由原物理有限 jet 决定的 proper rational function
\(\mathcal R_{\rm PP}(T)\)，分母可取 \(rA^2\)，包含所有 SS 与三个 CM 点；
无穷界给
$$
T_1-\mathcal R_{\rm PP}(T)\in
W_{\rm poly}=b\mathbf k[B]_{\le n}\oplus\mathbf k[B]_{\le n}.
\tag{1560.4}
$$
所以在正块，
$$
\boxed{\quad
\mathfrak c_{\rm ord}(T_+)=[\mathcal R_{\rm PP}(T_+)].
\quad}
\tag{1560.5}
$$
负块的多项式商恰为原 \(\mathfrak c\) 的一维商。

## 2. actual Hecke 正则模如何整地运输到 P

R1268 的对象为同一 W-Lie 格 \(\Lambda\)、完美型 \(\mathscr B\)、actual
good-Hecke order \(\mathbb A\)，以及同质正则生成元 e：
$$
\mathbb A\xrightarrow{a\mapsto ae}\Lambda
\quad\text{是 W-同构}.
\tag{1560.6}
$$
记原 odd 元素为 \(q_{\rm H}=Q\)，区别于节点参数。按 R1268 的自然
cohomology 标签，\(X,Y\) 的秩为 \(n+1,n\)，且
$$
X=\mathbb A^{\rm ev}e,\qquad
Y=\mathbb A^{\rm odd}e,\qquad
\mathbb A^{\rm odd}=q_{\rm H}\mathbb A^{\rm ev}.
\tag{1560.7}
$$
这些等式在真实整格中成立；并非先由剩余域半单化推出。

用 R1273.6 的 canonical 余切 h 和 R1219 的单位比较，定义
$$
\iota=\mathcal D h:\Lambda\xrightarrow{\sim}P,\qquad
h(z)(t)=\mathscr B(z,t).
\tag{1560.8}
$$
真实 good Hecke 自伴，所以
\[
h(\mathsf T_Nz)(t)=\mathscr B(z,\mathsf T_Nt).
\]
同一 \(f^*\) 又与原对应相容。因此
$$
\boxed{\quad \iota\mathsf T_N=\mathsf H_N\iota.\quad}
\tag{1560.9}
$$
其角色按 R1220 的 covariant/contravariant 规则同时运输：
\(\iota(X)=P_+,\ \iota(Y)=P_-\)，正侧原 \(\Omega_A\) 没有被除去。

令
\[
\Omega_e=\iota(e),\qquad T_e=S(\bar\Omega_e)\in V_+.
\]
e 是原 a1 泛函的 \(\mathscr B\)-对偶。只要保持同一个 residual a1 及其
\(\epsilon_\infty\)，不同同质 W-lift 只将 e 乘 \(1+p\mathbb A^{\rm ev}\)
中的单位，故 \(T_e\) 本来不变。
R1268.11、17 精确给
$$
P_-=\sum_{\substack{1\le N\le12p,\ (N,6p)=1\\
                    \chi_{-3}(N)=-1}}
W\,\mathsf H_N\Omega_e,
\qquad
P=\sum_{\substack{1\le N\le12p\\(N,6p)=1}}
W\,\mathsf H_N\Omega_e.
\tag{1560.10}
$$
inert 对应仍使用原本地 good 及 full-six 返回。此处没有要求 odd Hecke
为原 cubic twist 的全局有理对应，也没有让它保存 whole-MW 子格。

## 3. 唯一实际全局参考，而非任意局部拼接

先规定一个完全明确的普通函数。取 \(T_e\) 在正参考格中的系数
Teichmüller 提升 \(\widetilde T_e\)。将
\(\mathcal R_{\rm PP}(T_e)\) 写为
\[
N_e(b)/(rA^2),\qquad \deg N_e<p,
\]
并以其系数的 Teichmüller 提升及**字面**分母 \(r\mathcal A^2\) 定
\(\widetilde{\mathcal R}_e\in R_2\)。
该分母的整最高系数保留；只用其约化首一，不将 literal H 重新首一化。
原 deck 使此提升仍在正角色。定义
$$
F_*=\widetilde T_e+p\widetilde{\mathcal R}_e\in R_2.
\tag{1560.11}
$$

**存在与唯一性。** 取任意实际 \(\Omega_e\in P_+\) 提升 \(\bar\Omega_e\)。
由 (1560.5)，
\[
(\nu(\Omega_e)-F_*)/p\bmod p\in V_+.
\]
用 (1560.1) 的真实正块同构选 \(\Omega_1\in P_+\) 给这个首中心；
则 \(\Omega_e-p\Omega_1\) 的 \(\nu\) 恰为 \(F_*\bmod p^2\)。
唯一性由 (1560.2) 而来。故
$$
\boxed{\quad
\exists!\ \Omega_*\in P_+/p^2P_+,\qquad \nu(\Omega_*)=F_*.
\quad}
\tag{1560.12}
$$
这个校正先在真正全局 P 内进行，包含原 CM、SS、cusp、node 和惯性；
不通过局部 Mittag–Leffler 存在性冒称已有全局 holomorphic section。
原 \(\Omega_e\) 的选择不影响 (1560.12)。

选 (1560.12) 的任一同质 W-lift 并置 \(e_*=\iota^{-1}\Omega_*\)。
由 (1560.6–7)，存在唯一
$$
e_*=u e,\qquad u\in1+p\mathbb A^{\rm ev}.
\tag{1560.13}
$$
有限 W-order 完备，故 u 整可逆；这不是从有理可逆推出单位。
于是 \(e_*\) 仍为 actual regular generator。
不同 W-lift 的差只改变 \(u\bmod p^2\) 之外的项。

(1560.12) 是对 P 的**基的规范**，不对某条给定 whole-MW 微分施加
\(pP\) 修正。下一节和 §6 将始终把 whole-MW 向量同步写到该同一个基中。

## 4. 有限物理 Hecke 核给整个 P/p²P 的准确普通像

对 good 素数 \(\ell\)，保持 R1542 的全部真源：
$$
\mathscr K_\ell(F)=
\operatorname{Tr}_{\ell/s}
\left(
\frac{\lambda_h^4R_h^2}{\ell\chi_\ell}
\frac{r_t\mathcal A_s}{r_s\mathcal A_t}\,F_t
\right),\qquad
R_h=\lambda_h^{p-1}\frac{H_t}{H_s},
\quad\chi_\ell=[\ell]^{m+1}.
\tag{1560.14}
$$
这里 \(h\) 为原 prime-to-p 物理同源，\(\lambda_h\) 为其真 Hodge 乘子，
H 为字面 Hasse，六层反射随 h 同时运输。原方程
\(pc_{p,h}=\lambda_hH_s-\lambda_h^pH_t\) 保留所有首 p 项。

R1542 已证明
\[
\nu(\mathsf H_\ell\Omega)=\mathscr K_\ell\nu(\Omega)\pmod {p^2}.
\]
同文的中心因子
\(\chi_\ell^{-2}\ell^{2p+1}\equiv\ell\bmod p^2\)
支付原 good Hecke 的 prime-power 递推。
对 (1560.10) 的每个 N，用这些原递推、互素乘法，或同一个实际对应，
定义 \(\mathscr K_N\)。因此
$$
\nu(\mathsf H_N\Omega_*)=\mathscr K_NF_*\pmod {p^2}.
\tag{1560.15}
$$
只需 \(N\le12p,(N,6p)=1\) 的有限个真对应。

给 \(a\in\mathbb A\)，用 R1268.11 的实际有限表达
\(a=\sum_N a_N\mathsf T_N\)，置
$$
\Psi_*(a)=\sum_Na_N\mathscr K_NF_*\in R_2 .
$$
即使两种表达在全部任意有理函数上的作用不同，它们在本函数 \(F_*\)
上的作用必相同：由 (1560.9、12、15)，两边均为实际
\(\nu(\iota(ae_*))\)。因此
$$
\boxed{\quad
\Psi_*:\mathbb A/p^2\mathbb A\xrightarrow{\sim}\nu(P/p^2P),
\qquad
\Psi_*(a)=\nu(\iota(ae_*)).
\quad}
\tag{1560.16}
$$
这是模的同构；右边的乘法是同一个 actual Hecke 作用，不宣称是 ordinary
函数的逐点乘法。其单射同时使用 (1560.2) 与 e* 的 regular 性。
有限 Hecke 表达、SS 主部和真正物理模 p² 同源核决定这个像，没有再留
一个任意的 \(\Omega\) regular 函数。

对任意指定的 actual \(a\bmod p^2\mathbb A\)，令
\(T_a=S(\overline{\iota(ae_*)})\)，则原首 p 分子完整为
$$
\boxed{\quad
T_{1,a}=
\overline{\frac{\Psi_*(a)-\widetilde T_a}{p}},
\qquad \widetilde T_a\in\widetilde V.
\quad}
\tag{1560.17}
$$
这里在已固定参考格的 W-基 \(bB^i\) 与 \(\mathscr D(b^2B^i)\) 上取同一系数 Teichmüller 提升，以确定 \(\widetilde T_a\)。如果沿用另一个已记录的参考提升，则在 (1560.17) 中同时使用它；改动 \(p\widetilde V\) 会准确改变 \(T_{1,a}\) 一个 V 元素。因此裸分子是相对于该固定参考的值，商类才与参考提升无关。

若 a 改为 \(a+pb\)，右侧准确改变
\(S(\overline{\iota(be_*)})\in V\)。
所以该式计算的是有实际整 Hecke 输入的首 p 位；不把 a 的首剩余当成
它的全部整数据。

## 5. 负侧一维 regular 商的具体 finite reader

对 \(T\in V\) 定
$$
\mathfrak d_N(T)=
\left[\frac{\mathscr K_N\widetilde T-
\widetilde{\bar{\mathsf H}_NT}}p\right]\in\overline R/V.
\tag{1560.18}
$$
分子模 p 为零；两个允许参考之差只改一个 V 元素。
当 N 为素数时，该式正是 R1542.28 的
\(\Delta_N(T)-2[\mathcal S_N(T)]\)，没有删去 forcing。
于是
$$
\mathfrak c_{\rm ord}(\bar{\mathsf H}_NT)
=\bar K_N\mathfrak c_{\rm ord}(T)+\mathfrak d_N(T).
\tag{1560.19}
$$
由 (1560.10)，每个 \(T_-\in V_-\) 都可写为有限和
\(T_-=\sum_{\chi_{-3}(N)=-1}t_N\bar{\mathsf H}_NT_e\)。代 (1560.5) 得
$$
\boxed{\quad
\mathfrak c_{\rm ord}(T_-)=
\sum_Nt_N\left\{
\bar K_N[\mathcal R_{\rm PP}(T_e)]+\mathfrak d_N(T_e)
\right\}.
\quad}
\tag{1560.20}
$$
选择 (1560.18) 的有理函数代表 \(D_N(T_e)\)，再取原负 deck 投影，
其唯一 polynomial 商为
$$
\boxed{\quad
\kappa_{\rm pol}(T_-)=
\mathfrak c\left(
\sum_Nt_N\{\bar K_N\mathcal R_{\rm PP}(T_e)+D_N(T_e)\}
-\mathcal R_{\rm PP}(T_-)
\right).
\quad}
\tag{1560.21}
$$
括号由原实际 (1560.19) 与 R1555 的完整极界，是次数至多 n 的 B 多项式，
至多差一个 \(V_-\)。故此处 \(\mathfrak c\) 的定义域与提升不变性均已付清。

这些式子适用于非半单的 order，保持全部 nilpotent 和 inactive 部分。
它们给有限来源，不断言所得标量为单位。无需任选一个剩余场特征值，
也没有以不同局部因子的不同系数替代同一全局 t_N。

## 6. whole-MW 只是同一整换基：I 和各 z_j mod pI 不变

仍取原完整实际点对数和局部 Abel 向量：
$$
v=xe+q_{\rm H}ye,\qquad
c_j=X_je+q_{\rm H}Y_je,
$$
$$
\mathcal R=\mathbb A^{\rm ev}/\operatorname{Ann}(q_{\rm H}),\quad
x_0=x\bmod\operatorname{Ann}(q_{\rm H}),\quad
I=(x_0,y),\quad z_j=yX_{j,0}-x_0Y_j.
\tag{1560.22}
$$
所有 x、y、c_j 都是 R1268/R1273 的原完整对象，未替成新几何点。
令 \(u_{\mathcal R}\) 是 u 在 \(\mathcal R\) 中的像，
\(u_{\mathcal R}\in1+p\mathcal R\)。同一个 v、c_j 在 e* 中的坐标严格为
$$
x_*=u^{-1}x,\quad y_*=u_{\mathcal R}^{-1}y,\quad
X_{j,*}=u^{-1}X_j,\quad Y_{j,*}=u_{\mathcal R}^{-1}Y_j .
\tag{1560.23}
$$
因此
$$
I_*=(x_{0,*},y_*)=I,\qquad
z_{j,*}=u_{\mathcal R}^{-2}z_j .
$$
尤其是同一个 I 内的准确同余
$$
\boxed{\quad z_{j,*}-z_j\in pI.\quad}
\tag{1560.24}
$$
此证明只用 \(z_j\in I\) 和 \(u_{\mathcal R}\equiv1\bmod p\)。
**不使用** \(I/pI\to\mathcal R/p\mathcal R\) 单射；
即使 I 在 \(\mathcal R\) 中不饱和，(1560.24) 仍逐项成立。

原完美关联型和两块嵌入也必须同步：
$$
\vartheta_*(a)=\vartheta(u_{\mathcal R}^2a),\qquad
\Phi_*(r,s)=q_{\rm H}^2re_*+q_{\rm H}se_*
=\Phi(u_{\mathcal R}r,u_{\mathcal R}s).
\tag{1560.25}
$$
新行参数
\[
\mu_*(r)=(ry_*,-rx_{0,*})=u_{\mathcal R}^{-1}\mu(r)
\]
满足 **逐 r** 的真向量恒等式
$$
\boxed{\quad \Phi_*\mu_*(r)=\Phi\mu(r).\quad}
\tag{1560.26}
$$
所以未饱和 whole-MW 行没有被换掉。
M 及 \(M^{\rm sat}\) 都是原 \(\mathcal R\)-子模；乘 \(u_{\mathcal R}\)
和其逆均保持它们，故其饱和行空间也相同。
\(\vartheta_*(rz_{j,*})=\vartheta(rz_j)\) 同时给每一条实际 Abel 评价不变。

对 \((r,s)\in M^{\rm sat}\)，记
\[
a_{r,s}=-d_\zeta(q_{\rm H}^2r+q_{\rm H}s)\in\mathbb A .
\]
这里两个乘积通过 R1268.18–20 的实际整嵌入解释，与在
\(\mathbb A^{\rm ev}\) 中选择 r、s 的提升无关。
同一个饱和 whole-MW 微分便满足
$$
\boxed{\quad
\nu\!\left(\mathcal D h(-d_\zeta\Phi_*(r,s))\right)
=\Psi_*(a_{r,s})\pmod {p^2}.
\quad}
\tag{1560.27}
$$
允许的 r、s 必来自原 \(M^{\rm sat}\)，不能先在 \(\mathcal R/p\mathcal R\)
解一个较大残核再代入。所有 inactive 部分照原 \(\mathcal R\) 保留。

## 7. 与原末门的精确关系

(1560.12、16) 是一个此前逐 SS 任取 reference 不具备的全局输入：
参考本来是 actual P 的类，所需 node／CM／cusp 已同时符合原 holomorphic
格。每个实际 Hecke 输入 a 的 \(T_{1,a}\) 由 (1560.17) 读取；
各 local old/top 系数不再作为独立可选的局部函数。

但 (1560.27) 仍含原 complete period 数据所规定的 \(M^{\rm sat}\)。
对固定首中心的两条 whole-MW 提升，允许差仍是
\(p\mathcal M\)，首 p 分子之差仍仅 \(V_{\mathcal M}\)。
本文没有把 \(\overline R/V\) 的确定误称为
\(\overline R/V_{\mathcal M}\) 中任一指定 lift 已任意清零。

新参考保持每个原 \(z_j\bmod pI\)，所以 R1273 的准确目标仍是
$$
z_1\notin\sum_{j=2}^{n}Wz_j+pI.
\tag{1560.28}
$$
也可照原同一三角变换写为末 CM 导数行非包含。
本篇给 (1560.27) 的真实整读取与一个可用的全局基，不单独证明
(1560.28)。原 fixed-\(P=(p-1)D_0\) 的总 Picard/Čech 配对和实际 period
仍按原来源保留，不能以一个 Hecke forcing 的非零替代它们。

## 来源和核验

- R1555：同一 actual \(T_1\) 的全部 CM/SS 主部、真正靶 cusp 界、
  正侧无 polynomial 余核及负侧 \(\mathfrak c\)。
- R1542 §§1–2、5–8：\(\nu\) 模 p² 单射、原两块首中心、字面
  \(\mathscr K_\ell\)、全部 Teichmüller/KS/六层返回与 Hecke 递推。
- R1268.11、15–22：实际 W-Hecke 正则模、完整有限生成、两块原格、
  \(q_{\rm H}\) 的整像与关联型。
- R1219、R1220、R1273.2、6：同一个 \(\mathcal D h\) 及真实 Hecke/角色运输。
- R1273.3–5、13–26：原 complete 点、I/pI、饱和行、所有 z_j 的原定义。
- O2 已窄核 (1560.12–13) 的**实际全局**存在性量词和 regular-module 单位，
  (1560.23–26) 的 \(\Phi,\vartheta,I,M^{\rm sat}\) 同时运输及 \(pI\) 内同余；
  不把这份核验外推成原末列已非零。

全文纸证；未运行数学程序，未新增有限素数探针。

**根复核。** root 回读 R1268 的整 a1 检测、全部有限 Hecke 生成、真实自伴正则模与 Φ、ϑ，以及 R1273 的原 Abel 列和 I/pI 定义；独核 (1560.12) 必先在实际全局 P 内校正、同一单位的模 p² 运输、负多项式商的定义域、逐 r whole 行恒等与 z_j 在 pI 内的同余。裸首 p 分子保留固定参考提升，未将 regular 生成元的构造当作末行非包含。
