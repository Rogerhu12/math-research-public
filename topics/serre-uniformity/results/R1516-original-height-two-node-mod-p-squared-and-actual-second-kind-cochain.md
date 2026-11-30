# R1516　原高度二节点的两投影模 p² 重构与实际第二类共链

2026-11-30。会话 Astra-serre-24b8836b-20261126，global_route。**已证明（同一实际节点上的模 $p^2$ 重构）**。全文纸证，未执行数学程序。

本篇使用 R1506、R1511 的同一物理同源及其对偶。新增步骤是先以 Artin–Hasse 特化消掉 degree p² 中尚未定的普遍项，再把两个分量上的完整函数粘回同一个节点。随后同时使用同源和对偶的 degree p 方程，确定两个实际 base maps 模 p²；这给出实际 de Rham 第二类列的模 p² 读取，并给局部 base 共链的明确一阶原函数。所有论断发生在同一真实节点及原短框中。原任意 Ω 的 pT₁、old u_N、CM/twister 总类和 whole-MW 饱和 I/pI 并未因此被选成零。

## 1. 同一物理族、整坐标和记号

保持 R1511 的范围
$$
p\equiv-1\pmod {12},\qquad p>37,
$$
以及 R1486、R1491 的常判别式物理族
$$
E_0:\ V^2=U^3+v_0^2,\quad v_0^2=-108,\quad
\omega_0=\frac{dU}{2V},\quad D=d/\omega_0,
$$
$$
\mathcal E:\ Y^2=X^3+\mathfrak aX+\mathfrak b,\qquad
\Delta_0=-432,\qquad
\omega_f=\frac{dX}{2Y},\quad \eta=X\omega_f.
$$
原常数 c 满足
$$
\nabla_D\omega_f=c\eta,\qquad
\nabla_D\eta=-\frac{U}{4c}\omega_f,\qquad
c=-\frac1{2\kappa_E}.
\tag{1516.1}
$$
本篇把 fibre 横纵坐标写为 X、Y；下文 x、y 专指同源节点参数。

按 R1488 的实际 strict Cartier 典型化，写物理整数多项式
$$
H=\mathcal H_p,\qquad
V_2=\frac{\mathcal H_{p^2}-H^{p+1}}p.
\tag{1516.2}
$$
它们的约化为 h、v₂。原 Hasse 零在实际 fine 基上均简单，且
$$
v_2=-1\quad\text{于全部 SS 点}.
\tag{1516.3}
$$
这两个结论及原短框规范已由 R1486、R1511 支付。

同一实际同源和对偶为
$$
\phi:\mathcal E_s\longrightarrow\mathcal E_t,\qquad
\widehat\phi:\mathcal E_t\longrightarrow\mathcal E_s.
$$
在一个原标记的 SS 节点，取
$$
R=W[[x,y]]/(xy-p),\qquad
\phi^*\omega_{f,t}=y\omega_{f,s},\qquad
\widehat\phi^*\omega_{f,s}=x\omega_{f,t}.
\tag{1516.4}
$$
W 可按需要作已付未分歧扩张。这里 y、x 是实际物理微分乘子，不是任意相切坐标。R1511 的原 finite étale 满六覆盖、所选标记及下降全部保持；E₀ 本身不被称作 fine X(6)。

在 connected 分量 y=0 上，R1511 给整个实际典型同源
$$
\phi_{\rm typ}(S)=\rho^{-1}S^p,\qquad \rho\in\mu_{12}.
$$
令 ϱ=[ρ] 为这个原根的 Teichmüller 提升。在 opposite 分量 x=0 上
$$
\widehat\phi_{\rm typ}(S_t)=\delta S_t^p,\qquad
\delta=-\rho^{-1}.
\tag{1516.5}
$$
这些都是整条标记分量上的剩余函数等式，不只是在节点的值。

## 2. Artin–Hasse 特化消去普遍余项

令普遍 Hazewinkel p-典型群的实际普通 p-series 为
$$
[p](S)=\cdots+A_{p^2}S^{p^2}+\cdots .
$$
R1511 的权论证先给
$$
A_{p^2}\equiv v_2+\zeta_pv_1^{p+1}\pmod p.
$$
本篇将其加强为
$$
\boxed{\qquad A_{p^2}\equiv v_2\pmod p.\qquad}
\tag{1516.6}
$$

证明如下。整普遍系数的权是 degree−1，v_i 的权为 p^i−1，故该度数只可能出现 v₂、v₁^{p+1}。v₂ 的系数模 p 为一，见 R1511.3 的 v₁=0 特化。

再取 v₁=1、v_i=0（i≥2）。Hazewinkel 递推的 log 此时为
$$
L(S)=\sum_{j\ge0}\frac{S^{p^j}}{p^j}.
$$
定义
$$
E_p(S)=\prod_{\substack{n\ge1\\p\nmid n}}
       (1-S^n)^{-\mu(n)/n}.
$$
每个指数在 Z_p 中，binomial 展开整；每个指定 degree 只涉及有限个因子，因此 E_p∈1+S Z_p[[S]]。取形式 log 后，正整数 r 的系数为
$$
\frac1r\sum_{\substack{n\mid r\\p\nmid n}}\mu(n),
$$
只在 r 是 p 次幂时为 1/r，故 log E_p=L。于是 E_p−1 是该特殊群到乘法形式群的整 strict 同构。模 p 下 E_p−1 的系数在 F_p，故
$$
(E_p-1)(S)^p=(E_p-1)(S^p).
$$
乘法群的 [p] 是 Z↦Z^p，因此本特殊群的 [p] 正是 S^p。其 degree p² 系数为零，锁定 ζ_p=0。此证明在整形式幂级数环内，不在非零 p 挠点代 log，也不借 ordinary 高度一反推 SS 的整 splitting。

## 3. 两个真实 G 的完整分支函数

写同一 actual strict 同源和对偶
$$
\phi_{\rm typ}(S)=yS+c_pS^p+\cdots,\qquad
\widehat\phi_{\rm typ}(S_t)=xS_t+\widehat c_pS_t^p+\cdots .
$$
R1506 / R1511 的整性给
$$
\varrho c_p-1=yG,\qquad G\in R.
$$
交换源、靶后，dual 的 normalized 残根是
$\widehat\rho=-\rho$，因为 $\widehat\rho^{-1}=\delta$。
故同一个真实构造给
$$
-\varrho\,\widehat c_p-1=x\widehat G,\qquad \widehat G\in R.
\tag{1516.7}
$$

仍用 R1506 的实际整 modular 差
$$
\mathcal D_p=\frac{H-E_{p-1,\rm phys}}p,\qquad
c_\Delta=\frac{q_p(\Delta_0)}{12}\pmod p,\qquad
g=\frac{v_2+1}{h}.
$$
h 的所有零简单，v₂+1 在全部这些零点消失，因此 g 是原仿射物理基上的正则函数；不只给各节点一个值。R1511.16 也给了同一个 g 的显式有限多项式表示。

本篇得到完整的四条支式：
$$
\boxed{
\begin{array}{c|cc}
 & y=0 & x=0\\ \hline
\overline G&
 \rho(c_\Delta h_s+\overline{\mathcal D}_{p,s})&
 \rho^{-1}g_t\\[2pt]
\overline{\widehat G}&
 -\rho^{-1}g_s&
 -\rho(c_\Delta h_t+\overline{\mathcal D}_{p,t})
\end{array}}
\tag{1516.8}
$$
所有右端均沿该支的真实 source/target 剩余映射读取。外部测试 T 的系数没有另作 Frobenius。

第一行左端由 R1506 的
$\ell_{\rm phys}=c_\Delta+\overline{\mathcal D}_p/h_s$
和 x=ρh_s 得到。第一行右端现在使用整个 (1516.6)，而不只使用 v₂ 的一阶：
在 x=0，对
$\phi\circ\widehat\phi=[p]_t$
取 degree p²，给
$$
v_{2,t}=\delta^p c_p=-\rho c_p.
$$
再由 $h_t=\delta y=-\rho^{-1}y$，
$$
\overline G
=-\frac{v_{2,t}+1}{y}
=\rho^{-1}\frac{v_{2,t}+1}{h_t}.
$$
第二行是同一证明对 actual dual 应用，根 $-\rho$ 和 source/target 同时交换。

各行在节点处的两值相同：这也由 R1511 的逐 SS 恒等
$\overline{\mathcal D}_p(s)=(Dv_2/Dh)(s)^p$
及其实际 ρ 权直接核对。更本原地，两行均从 (1516.7) 的原整函数取得，故兼容性不需要额外选择。

真正的约化节点环为
$$
R/pR=k[[x,y]]/(xy)
   =k[[x]]\times_k k[[y]].
$$
因此两条完整支函数加共同节点值唯一决定 $\overline G$ 或
$\overline{\widehat G}$ 的整个类。只给节点值不足；(1516.8) 给的是整条支的函数。

注意 $\varrho c_p=1+yG$ 一般不属于 $1+pR$。本篇没有把这个真实 frame 在 opposite 支误改成 $1+pG$，也不由 (1516.8) 声称已知 G 模 p²。

## 4. 两条整 composition 同时重构原两投影

R1488 的实际 degree p 两行是精确整恒等：
$$
pc_p=yH_s-y^pH_t,\qquad
p\widehat c_p=xH_t-x^pH_s.
\tag{1516.9}
$$
在同一 p-无挠环内代入 (1516.7)，不作非整反除，得到
$$
x+pG=\varrho H_s-\varrho y^{p-1}H_t,
$$
$$
y+p\widehat G=-\varrho H_t+\varrho x^{p-1}H_s.
\tag{1516.10}
$$
这里可先乘 y 或 x 验证，再利用 R 为整环消去该非零元素。尤其两个交叉项均保留；在 opposite 分量不能删 $y^{p-1}H_t$。

两式联解的行列式是 $1-p^{p-1}$，严格为单位。因此精确有
$$
\boxed{
(1-p^{p-1})H_s
=\varrho^{-1}
 \{x-y^p+p(G-y^{p-1}\widehat G)\},
}
\tag{1516.11}
$$
$$
\boxed{
(1-p^{p-1})H_t
=\varrho^{-1}
 \{x^p-y+p(x^{p-1}G-\widehat G)\}.
}
\tag{1516.12}
$$
证明只把第一式的 H_t 代入第二式，使用 xy=p；没有把 formal-group
v₂ 当成 ordinary 常数。

p>3 时，行列式模 p² 为一。故 (1516.8) 完整确定
$$
\begin{aligned}
H_s&\equiv S_*+p\,\Sigma_s,\\
H_t&\equiv T_*+p\,\Sigma_t
\end{aligned}
\pmod {p^2R},
\tag{1516.13}
$$
其中
$$
S_*=\varrho^{-1}(x-y^p),\qquad
T_*=\varrho^{-1}(x^p-y),
$$
$$
\Sigma_s=\rho^{-1}
 (\overline G-y^{p-1}\overline{\widehat G}),\qquad
\Sigma_t=\rho^{-1}
 (x^{p-1}\overline G-\overline{\widehat G}).
\tag{1516.14}
$$
Σ_s、Σ_t 是 R/pR 中已规定的类；把它们升到 R 后乘 p，结果模 p² 与提升无关。

这不是只在 ordinary 局部化中重写 quotient 参数，而是原两个实际 base Hasse 函数在整个 SS 节点上的模 p² 值。其所需输入只有原两支剩余 base maps、literal H、V₂、同一个整 Eisenstein 差和实际根 ρ。没有使用未知的 source/target 首 p base lift 来定义右端。

### 从 Hasse 到原物理 base 参数

固定原 source、target 的 SS 闭点及满六标记。literal H 的导数在那里为单位。形式逆函数定理因此给
$$
W[[Z]]\ \xrightarrow{\ \sim\ }\ 
\widehat{\mathcal O}_{E_0,s},\qquad Z\longmapsto H,
\tag{1516.15}
$$
靶点亦然。若先用任一固定局部整参数写 H，逆式常项是它在该剩余点上的唯一 Hensel 零。这个 Hensel 零只是构造坐标逆的工具，**没有被称为原实际 CM lift**。

将 (1516.13) 代入这两个唯一逆式，准确得到两实际 base maps 模 p²。在 fine 盖上还保留最初选定的 étale 标记分支；唯一逆函数和 finite étale 下降使这些式子相容。若最后沿原 Honda–CM 段读取，仍代该真实段；H(b₀)/p、b₁、Λ₀ 不会因为采用 Hasse 坐标而被设成零或 Teich 值。

每一个指定有限 jet 只需 (1516.8) 的有限 Taylor 展开和两个有限逆级数；本篇未执行这种数学计算。

## 5. 整微分、两支共同检测和实际第二类矩阵

令
$$
\vartheta=\frac{dx}{x}=-\frac{dy}{y}
$$
为该节点的相对 dualizing 生成元。它是记号所表示的整生成元，不要求在 R 中反除 x 或 y。相对 Kähler 微分映到 Rϑ 的公式为
$$
dx=x\vartheta,\qquad dy=-y\vartheta.
$$
此映射注入：若 ax−by=0，因为 x、y 是 R 中的正则参数，唯一 syzygy 为
$(a,b)=t(y,x)$，正是 $y\,dx+x\,dy=0$ 的关系。

对模 p² 恒等式取相对微分不会损失精度：
$$
d(p^2R)\subset p^2\Omega^1_{R/W}.
$$
所以 (1516.13) 真正给出 dH_s、dH_t 模 p²。这里必须保留
$$
d(x^p)=p x^{p-1}dx,\qquad
d(y^p)=p y^{p-1}dy;
$$
它们不能因 mod p 的导数为零而从 first-p 行删除。

令
$$
k_s=(DH)_s,\qquad k_t=(DH)_t.
$$
这是同一物理 base 上的整单位；它们也由 §4 的原 base maps 模 p² 读取。因此
$$
s^*\omega_0=\frac{dH_s}{k_s},\qquad
t^*\omega_0=\frac{dH_t}{k_t}
\tag{1516.16}
$$
在整 dualizing 模中模 p² 完全确定。记
$s^*\omega_0=a_s\vartheta,\ t^*\omega_0=a_t\vartheta$。

把原实际 de Rham 映射写为
$$
\phi^*
\begin{pmatrix}[\omega_t]&[\eta_t]\end{pmatrix}
=
\begin{pmatrix}[\omega_s]&[\eta_s]\end{pmatrix}
\begin{pmatrix}y&b_\phi\\0&x\end{pmatrix}.
$$
两辛基的同一 cup 归一及两 composition 给准确 dual 矩阵
$$
\widehat\phi^*:
\begin{pmatrix}x&-b_\phi\\0&y\end{pmatrix}.
\tag{1516.17}
$$
这是原整 de Rham 格上的矩阵；b_φ 本来整，非由下式反除一个有零因子的元素定义。

R1491 的完整 connection 式与其 dual 给
$$
dx=-c\,b_\phi\,s^*\omega_0,\qquad
dy=c\,b_\phi\,t^*\omega_0 .
\tag{1516.18}
$$
等价地
$$
b_\phi a_s=-x/c,\qquad b_\phi a_t=-y/c.
\tag{1516.19}
$$

两式共同唯一确定 b_φ 模 p²。证明是：若 z 同时杀掉 a_s、a_t 模 p，
由 (1516.13)、(1516.16) 在 $y=0$ 支准确有 $a_s=\rho^{-1}x/k_s$，在 $x=0$ 支准确有 $a_t=\rho^{-1}y/k_t$；这两个式子各自在相应分量的泛点非零。因此 z 在两个约化分量上均为零，
即 z=0 于 R/p。若 z 同时杀掉两者模 p²，先得 z=pz₁，再用 Rϑ 的
p-无挠性除去一个 p，重复上一步，得 z₁∈pR。故 z=0 模 p²。

结合 (1516.13)–(1516.16)，这给出一个实际读取：
$$
\boxed{\quad
\text{原两支的 }h,v_2,\overline{\mathcal D}_p,\rho
\quad\Longrightarrow\quad
s,t,\ \phi^*|H^1_{\rm dR}\pmod {p^2}
\text{ 于同一 SS 节点。}\quad}
\tag{1516.20}
$$
存在性由原真实同源保证，唯一性由两支共同检测证明。按正式幂级数逐项解
(1516.19) 即为有限 jet 的读取；需要求某一阶时保留两微分式的相应下一阶。
没有把 ordinary 上的 $D_sx$ 有理式直接跨节点反除，也没有从单边初值宣称完整矩阵已知。

## 6. 原 Vélu primitive 与未反除的全共链式

为保持原第二类列的全部主部，仍取 R1491 的同一 finite-flat 核 C，
$$
\mathcal R_C(P)=
\sum_{R\in C\setminus\{O\}}
 \frac{Y(P)-Y(R)}{X(P)-X(R)}.
$$
完整有理恒等式是
$$
\phi^*\eta_t=x\eta_s+b_\phi\omega_s
-\frac1y\,d_{\rm fib}\mathcal R_C .
\tag{1516.21}
$$
这保留核点和 O 的全部 fibre principal parts；它不是只取 cohomology 后删除 exact 槽。

在同一相对微分复形中先乘 y，可写成不反除 node 参数的式子
$$
\boxed{
c\,s^*\omega_0\otimes
 \bigl(y\phi^*\eta_t+d_{\rm fib}\mathcal R_C\bigr)
=
cp\,s^*\omega_0\otimes\eta_s
-y\,dx\otimes\omega_s .
}
\tag{1516.22}
$$
其号由 (1516.18) 固定。 $\mathcal R_C$ 仍按原核公式读取；本篇不把它单独宣布为 everywhere regular 函数。R1491 的整典型化及 finite-cutoff 已给所需真实核坐标和该 primitive 的保持精度读取。

若只在 de Rham 类中写，一条方便的整 companion 是
$$
c\,s^*\omega_0\otimes\phi^*[\eta_t]
=cx\,s^*\omega_0\otimes[\eta_s]
-dx\otimes[\omega_s].
\tag{1516.23}
$$
对任一整函数 F 定义
$$
\mathcal K_s(F)=
cF\,s^*\omega_0\otimes[\eta_s]-dF\otimes[\omega_s].
$$
把 (1516.10) 原样代入，精确有
$$
c\,s^*\omega_0\otimes\phi^*[\eta_t]
=
\varrho\mathcal K_s(H_s)
-p\mathcal K_s(G)
-\varrho\mathcal K_s(y^{p-1}H_t).
\tag{1516.24}
$$
这里 pG 和 p dG 模 p² 都由 (1516.8) 确定。最后一项在 opposite 支并不消失。
若作 full primitive 比较，还同时带回 (1516.22)，不能以 (1516.24) 代替它的核主部。

两列给实际对称幂的作用也无额外猜测：
$$
\phi^*(\omega_t^{\,w-j}\eta_t^{\,j})
=y^{w-j}\omega_s^{\,w-j}(b_\phi\omega_s+x\eta_s)^j .
\tag{1516.25}
$$
此式全整，对任意非负 w、0≤j≤w 保留全部 binomial 系数；不需要除 w!。
若一项另含实际 base 系数，先用 §4 的同一个靶映射代入。
它只说明该实际 tensor bundle 的物理运输，未把原 full-p 余切格任意替成另一高权模形式的整提升。

## 7. 在 base 共链中的可计算一阶原函数

上述 node 式还给一个直接的局部共链结果。以 source 的 literal H 为参数 Z，
对一个已经指定的整 base 微分
$$
\alpha=A(Z)\,dZ
$$
选定其系数提升的分解
$A=A^{[0]}+pA^{[1]}\pmod{p^2}$。
这里 $A^{[1]}$ 是原微分的数据，不是可任选删除的量。由 (1516.13)
$$
\boxed{
s^*\alpha\equiv
 A^{[0]}(S_*)\,dS_*
+p\left\{
 A^{[1]}(S_*)\,dS_*
+d\bigl(A^{[0]}(S_*)\,\widetilde\Sigma_s\bigr)
\right\}
\pmod {p^2},
}
\tag{1516.26}
$$
靶侧同样为
$$
t^*\alpha\equiv
 A^{[0]}(T_*)\,dT_*
+p\left\{
 A^{[1]}(T_*)\,dT_*
+d\bigl(A^{[0]}(T_*)\,\widetilde\Sigma_t\bigr)
\right\}
\pmod {p^2}.
\tag{1516.27}
$$
Σ 的任一整提升均给相同结果。证明是有限一阶 Taylor 展开，交叉两项恰合成所示完整微分。公式尤其保留 $dS_*,dT_*$ 中的 p 次导数。

因此 node 两投影的几何 first-p 部分在真正 Čech–de Rham 总复形中有规定的局部 primitives
$$
A^{[0]}(S_*)\Sigma_s,\qquad
A^{[0]}(T_*)\Sigma_t .
\tag{1516.28}
$$
在重叠处，它们的差就是该几何换元产生的函数共链；不能把“局部 exact”误说成全局类为零。
若改变 $A^{[0]}$ 为 $A^{[0]}+pC$，必须同时将 $A^{[1]}$ 改为
$A^{[1]}-C$，总式保持不变。

(1516.26)–(1516.28) 直接适用于原共链中确由该物理 base 微分组成的项。
对含 level 或 Poincaré 系数的原 Ω，仍同步运输那些实际系数；没有证明下降到 base 的项，不得仅凭此式替代。已定的 Hodge/η tensor 部分则按 (1516.20)–(1516.25) 运输。

## 8. 全部边界及原未付行

所有仿射 SS 点，包括两个原 j0 点、中央点及 ordinary/connected 两侧，均使用同一证明；g 在它们全部正则，未删某一例外点。实际满六覆盖的有限 étale 运输及各分量的 μ12 根同步保留。cusp 不在这个 SS-node 逆函数域内，其真实 Tate 参数和常数仍用 R1506 的完整式；本篇没有以一个任意常数替换它。原 CM 支的 ram3、node/full-level 的 ramification 和 twister 仍照既有来源逐项运输。

在原 node 的 total cochain 中，先把整函数、微分和 actual frame 放在同一模型，再取 residue、投影及允许的一次除 p。本篇 modulo p² 的微分和两支共同检测本来就在整 dualizing 模中，不以 affine 有理分式来冒充该整性。若还要作 raw finite truncation，仍用 R1491.18–21 / RN 的已付极界；不能由 (1516.26) 对另一个有极相对 frame 自动授权相同截断。

本篇确实付了原同源的两个 actual base maps、完整 de Rham 两列和相应局部 first-p 几何 primitives 的读取。它没有决定任意 Ω 的 $A^{[1]}$、原一般 $\widetilde T_0+pT_1$ 或 R1473 的 old $u_N$。同样，$I/pI$ 不被嵌入其 ambient mod p 像，inactive 块、所有有限域盘参数及全 MW 饱和仍保留。

下一实际收缩可以把 (1516.28) 和 (1516.22) 直接放入同一个 fixed-P 总共链；尚未给出该全收缩的非零值，故原主命题仍开放。

### 原源

- R1488：literal 物理 log、整 strict Cartier 典型化、两同源 degree p/p² 行和全部短框缩放。
- R1491 §§2–3、6–7：实际 cup/connection、完整 Vélu primitive、node 有限精度与 actual η 列。
- R1506：原 connected Tate/Hodge 一次项、整 Eisenstein 差、实际 yG 及 cusp 常数。
- R1511 §§1–4：原两分量、δ=−ρ⁻¹、逐 SS 主部及完整 g；§§5–7 仍保真正 CM 初值。
- M. Hazewinkel, “Constructing formal groups I”, J. Pure Appl. Algebra 9 (1977), 原整普遍性与 Hazewinkel 递推：
  https://ir.cwi.nl/pub/9959/9959D.pdf 。
  本篇的 Artin–Hasse 特化另给完整整证明，不额外假定同源是 p 次幂级数。
