# 首次完整输入：B38 的全部有理常数域、八投影整 k 返回及十二原来源重数合成

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

## 1. 新目标、既成输入与真实执行计数

本输入属于三邻、原 $m\ne0$、完整活动 $K_4$ 的
$$
n=1-d=0,\qquad \lambda+\mu=0
$$
原支。前一程序已经真实形成全部十二原来源、全部八个 $\rho$ 投影和其普通原返回，得到**必要**纯 $b$ 覆盖 $B_{38}$，没有排空整个原支。

前次实际是 run 46316842494／job 141515561437，源提交 e0208953d99590c96aaee93c1241f3ac0920eddc，0.414665230 秒、退出码 0、RSS 42440 KiB。其真实数学阶段为：0.150508061 秒全部十二原来源；0.162096310 秒全部八投影；固定 $L_0,L_e$ 后 $\mathbb Q(b)[k]$ gcd 为 1；0.363883867 秒全部十二原分子及实际分母普通回填。前源 blob 808eaf2d97c4bae1a2a976a26649cc97c3706275，24677B，SHA-256 eb53984af9a796545bd87ed6eaf0f5011d4ee9023deb7fa2b801325a39700f28。

实际清分母多项式 $B_{46}$ 为 46 次、43 项，其单变参数 SHA 为
0c355a96facaef03a714638875eb74000ab325578fd788041a97450741b4186e。
剥除完整已付 8 次因子后，$B_{38}$ 为 38 次、39 项，其原三变 profile SHA 为
1921c0b438a0af88fddcb3baadcfde5c511593d74ecdf6a4c6bb2eb9d87c3693。
前次没有作任何 $B_{38}$ 的因式分解或常数域处理。

本次是**新的 $B_{38}$ 全部常数域目标 FIRST**，也是该 $\lambda=-\mu$ 计算路线的数学调用第 2 次。源尚未执行，新的分解／常数域执行数为 0。前缀仅用于构造这个真实必要输入并固定以上两个 SHA，不作为复跑旧结论的验收门。

最终源：
2026-11-29-three-neighbor-nzero-lambda-minus-mu-B38-all-constant-fields-whole-twelve-first-8542.py。

源 blob 61e6ef501843bf5d0dee94447cbb2bc0a691fc76，49369B，SHA-256
7d44785ec2fc622ef0ef13441553aaac406cf4832ee36befa64549ac01ea85df。

未执行草稿 6fcfa5c0299150732042192d87b85f51856d148a 仅是首派前静态设计记录，不是一次数学失败。最终版不跳过任何 $f\mid C_8$ 的整常数域：那样会连同 $D\ne0$ 部分也保留。现在全部因子一律处理，只把确切的原 $D$ 正幂必要目标交给独立 $D=0$ 原输入。

绝对预算为 **120 秒／RLIMIT_AS 1 GiB／外层 135 秒**。计时器与内存上限在 flint 导入之前设置，原定义、必要输入、全部因子、全部常数域、普通基础返回和最终有限 DAG 共用同一预算。无 import/AST 数学预运行、pilot、试点、改选域、旧冻结尾重跑或预算提升。

## 2. 完整原物理来源与固定十二标签

完整定义及其普通恢复来自已刊[lambda 等于负 mu 的原恢复](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-lambda-minus-mu-full-original-mean-and-node-recovery.md)，原 blob ca36c520f0a58741bf66842bf59639ccfb889500；以及无新分母投影稿 blob 1f8fe87a1de3cc2721edb20ee0db13229254bad8。此次完整源包含实际 K3、真 Gram、完整四点矩阵及原 $N/P/E$ 定义，不从只剩内部三点的公式造原来源。

仍用
$$
x=2v,\quad e=x^2-2x,\quad
x^3-(k+2)x^2+2kx-w=0,
$$
$$
xe=w+ke,\qquad e^2=w(x+k-2)+k(k-2)e,\qquad
\tau_\triangle1=\tau_\triangle e=0,\quad\tau_\triangle x=1.
$$
原参数为
$$
b=\mu/k,\quad \rho=w/k^2,\quad \sigma=\alpha k/w,\quad
w=k^2\rho,\quad\mu=bk,\quad\alpha=k\rho\sigma,
$$
$$
h=b-\frac12,\quad j=b+\frac12,\quad
p=\mu-w/k,\quad q=\alpha+p,\quad F=\mu/2.
$$
$b,k,\rho,h,j$ 都已有原普通付款。只先由原 $L_x$ 除旧单位 $4b$：
$$
\sigma=\frac{4b+2-k(2b^2+b+1)-6\rho}{4b}.
\tag{1}
$$
完整四点的 $\tau$ 为第二坐标加第四坐标，且
$$
d_{\rm vec}=(q,0,j,\mu).
$$
实际节点形式仍是
$$
N(X)=\frac12\tau((d_{\rm vec}-F1)X^2)
-(\tau X)\tau(d_{\rm vec}X)+F(\tau X)^2
+\frac14\tau(X\mathsf DX),
$$
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3,
\qquad
E=\varepsilon-2\mathsf Dd_{\rm vec}-2d_{\rm vec}^2+4Fd_{\rm vec}.
\tag{2}
$$
$\mathsf D$ 保留原 D 点的上下交叉块；完整真行由 $\mathsf AH^{-1}$ 返回，所有 mean 由同一物理行平方形成。

固定十二个实际来源 $J_i$ 顺序是：

| 位置 | 实际原来源 |
|---|---|
| 0、1、2、3 | $E_0,E_x,E_e,E_D$ |
| 4、5、6 | $N_D,P_D,N((x,0))$ |
| 7、8 | $N_0,\ N_x-2N_e$ |
| 9、10、11 | $P_0-wN_e,\ P_x-4N_e,\ P_e-(k+2)N_e$ |

最后五项原标签准确为
$$
H_0,\quad H_x-2H_e,\quad
C_0-wH_e,\quad C_x-4H_e,\quad C_e-(k+2)H_e.
\tag{3}
$$
因为原 $H=N+m^3x^2$、$C=P+m^3x^3$，全部标签共享**同一个** $m$。没有为三点另选根，也没有先取 $N^{-1}$。恢复后恒零的三个位置仍保留；源同时确认 $4N_D=2P_D$，不删其实际原位置。

## 3. 八个全部节点投影与未付头 D

固定八项规范来源为
$$
F_i=(L_0,L_e,L_D,N_0,N_x-2N_e,
P_0-wN_e,P_x-4N_e,P_e-(k+2)N_e).
\tag{4}
$$
它们对应十二原位置 $(0,2,5,7,8,9,10,11)$，原缩放是
$$
\left(\frac1{k^2\rho},\,\frac1k,\,\frac2{k^3\rho},\,1,1,1,1,1\right).
$$
完整原关系为
$$
E_x=k^2\rho L_x,\qquad E_e=kL_e,\qquad
E_0=k^2\rho L_0,\qquad 2P_D=k^3\rho L_D.
\tag{5}
$$
定义
$$
\begin{aligned}
A={}&-3(b+1)(6b^3+17b^2+9b+2)k^2
+4(36b^2+30b+7)k-32(3b+1),\\
D={}&(72b^3+132b^2+66b+13)k-4(18b^2+27b+7).
\end{aligned}
$$
原线性来源严格为
$$
\boxed{
C=A-3D\rho
=12b(1-6b)L_0-12(6b+1)L_e+4(1-6b)L_D
+18b(1-6b)L_x.}
\tag{6}
$$
这里 $D$ 不是物理矩阵 $\mathsf D$，而是准确原投影头；它在本输入中**从未付为单位**。

将每项 $F_i=n_i/d_i$ 视为 $\rho$ 多项式分子，令其次数为 $r_i$。全部八项都先形成，再按有限差幂式构造
$$
\Pi_i=(3D)^{r_i}n_i+C Q_i\in\mathbb Q[b,k].
\tag{7}
$$
每一个 (7) 都在完整三参数环逐项乘回；没有 $D^{-1}$，$A=D=0$ 整纤维保留。全部 $d_i$ 只含旧 $b,k$，原 $J_i$ 的实际分母只含旧 $b,k,\rho$。

## 4. B38 必要输入与 C8 的准确作用

前次真实普通返回保存为
$$
\boxed{\sum_{i=0}^{11}L_i\,\operatorname{num}(J_i)
=U_{\rm old}B_{38}(b),}
\tag{8}
$$
其中 $U_{\rm old}$ 是实际原清分母单位和已付 8 次因子的乘积。新源只重新形成 (8) 作为本次输入，确认上述两个 SHA，并返回同一实际分母标签；不把仅有必要覆盖说成已经闭合。

根线程的独立 $D=0$ 原恢复给
$$
q_8=18b^2+27b+7,\quad d_1=72b^3+132b^2+66b+13,\quad D=d_1k-4q_8,
$$
$$
(12b^2-1)q_8-(3b-1)d_1=6.
\tag{9}
$$
其八次必要多项式为
$$
\begin{aligned}
C_8={}&-3(b+1)(6b^3+17b^2+9b+2)q_8^2\\
&+(36b^2+30b+7)q_8d_1-2(3b+1)d_1^2.
\end{aligned}
\tag{10}
$$
它来自已刊[原 rho 头零整面八次覆盖](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-lambda-minus-mu-rho-leading-zero-entire-degree-eight-cover.md)，commit d8205ed9。写 $A=a_2k^2+a_1k+a_0$，准确还有
$$
d_1^2 A=16C_8+D(a_2D+8a_2q_8+a_1d_1).
\tag{11}
$$
源实际返回 (9)、(11)，仅把 $C_8$ 用于标注每个因子与原 $D=0$ 几何的关系。**任何常数域都不会因为其因子整除 $C_8$ 而被跳过。**

特别地，独立 C8 程序只处理真正的 $D=0$ 原支；它不能直接排除整个 $f(b)=0$ 中的 $D\ne0$ 部分。本次要在所有这些常数域上形成完整原投影返回。

## 5. 全部分解与整常数域，无嵌入选择

在同一绝对预算内调用完整有理分解
$$
B_{38}=c_*\prod_{\nu=1}^s f_\nu^{m_\nu},
\tag{12}
$$
其中 $f_\nu$ 首一、在 $\mathbb Q[b]$ 不可约，且保全部原重数 $m_\nu$。完整乘积必须精确回到实际 $B_{38}$。次序事前固定为先次数、后完整有理系数序列的字典序；不根据返回的便利程度选择域。

对**每个**因子均使用整个
$$
K_\nu=\mathbb Q[b]/(f_\nu),
$$
在 $K_\nu[k]$ 工作，不选择复根或某个实嵌入。常数域每次逆都先由 $\mathbb Q[b]$ 带标签 Euclid 给
$$
a(b)u(b)+f_\nu(b)v(b)=1
$$
并乘回，保整个域的全部嵌入。

每域开始先形成全部八个 $\Pi_i$、全部八个规范来源分母、全部十二个实际原分子与分母在该域的像。原分子含 $\rho$ 时逐个 $k,\rho$ 系数在同一个 $K_\nu$ 中约简，不能丢掉 $\rho$ 项。然后才以固定顺序 $0,1,\ldots,7$ 作整 $k$ 带八标签生成。得到常数 1 后可以结束这一域的继续 Euclid；全部来源此前已形成。

## 6. 两种预定普通目标与完整未付部分

固定已付投影支持为
$$
S=bk(2b-1)(2b+1).
\tag{13}
$$
若整 $k$ gcd 为 1，目标就是 1。若非恒数，先只尝试它是否完全由 (13) 支持；每次除法与幂返回精确乘回。

若尚有未付因子，则唯一另一个预定允许的**必要**目标是原 $D$ 的正幂。源重新从同一个完整 gcd 出发，检查它是否完全由 $S D$ 支持，构造
$$
S^e D^\ell,\qquad \ell=0\ \text{或}\ \ell=e.
\tag{14}
$$
这里构造的是正幂普通乘子，不反演 $D$，不宣布 $\ell>0$ 的目标为单位。这个分支严格保留原 $D=0$ 整面及其全部幂零厚度。

若 gcd 还含 $SD$ 之外的因子，或者全部投影同时为零，则返回同一次完整 gcd 的普通必要身份，整个 $f_\nu^{m_\nu}$ 保留在 $C_{\rm open}(b)$ 中。不能改源顺序、换目标、选域或提高预算。

对成功形成 (14) 的域，所有域系数都取次数小于 $\deg f_\nu$ 的标准多项式代表，实际清回原环：
$$
\boxed{\sum_{i=0}^7 A_i\Pi_i+B f_\nu=S^eD^\ell.}
\tag{15}
$$
$B$ 是准确整除所得多项式，(15) 必须完整展开并乘回，不是只在域中声称 gcd 为 1。

## 7. 每域基础身份先完整回十二原来源

设 (6) 在 $L_x=0$ 后的八项系数为
$$
c_i=(12b(1-6b),-12(6b+1),4(1-6b),0,0,0,0,0).
$$
令 $Q_A=\sum_iA_iQ_i$。由原 (7)，
$$
M_i=A_i(3D)^{r_i}d_i+Q_Ac_i
$$
给
$$
\sum_iM_iF_i=\sum_iA_i\Pi_i.
\tag{16}
$$
程序在完整 $\mathbb Q[b,k,\rho]$ 上展开返回 (16)，再以 (5) 的真实旧单位缩放回十二个实际 $J_i$，所有零标签保留。

取实际乘子分母 lcm $D_{\rm tag}$ 及全部实际来源分母 lcm $D_{\rm src}$，二者只由旧 $b,k,\rho$ 支持；令 $u_\nu=D_{\rm tag}D_{\rm src}$。得到真正的基础普通身份
$$
\boxed{
\sum_{i=0}^{11}a_{\nu i}\,\operatorname{num}(J_i)
+B_\nu f_\nu
=u_\nu S^{e_\nu}D^{\ell_\nu}=:T_\nu.}
\tag{17}
$$
全部十二个实际分母同步乘回：
$$
\boxed{
\sum_{i=0}^{11}
[a_{\nu i}\operatorname{den}(J_i)]J_i+B_\nu f_\nu=T_\nu.}
\tag{18}
$$
**(15)–(18) 的每域基础身份都真实展开并逐项验证。** 日志区分已付单位
$u_\nu S^{e_\nu}$ 与未付 $D^{\ell_\nu}$，绝不把后者藏进“clearing unit”。

原 $L_x$ 线性商的误差仍按 (1) 的有限差幂式回填，只有旧 $4b$ 分母；这一接口与已刊完整十二源稿完全相同。

## 8. 原重数与全域合成采用完整有限多项式 DAG

为避免把已形成的普通乘子无谓展开成大数组，只有重数提升及跨域合成使用明确的有限多项式表达式 DAG。它的叶子是 (17) 中已经实际展开并验证的多项式，内部节点只有加法、乘法和非负整数幂；没有有理函数节点或隐藏的参数逆。全部十二个乘子逐个保留，最后还逐个乘其实际原分母。

对一个原重数 $m=m_\nu$，令
$$
G_\nu=\sum_{j=0}^{m-1}T_\nu^{m-1-j}(B_\nu f_\nu)^j.
$$
完整普通恒等式是
$$
\boxed{
\sum_{i=0}^{11}(a_{\nu i}G_\nu)\operatorname{num}(J_i)
+B_\nu^m f_\nu^m
=T_\nu^m
=(u_\nu S^{e_\nu})^mD^{m\ell_\nu}.}
\tag{19}
$$
这是精确的有限差幂式。源码创建每个 $G_\nu$、每个十二标签、模数乘子及目标的全部 DAG 节点，记录其已经展开验证的基础身份；没有将简单根返回误当成原厚度返回。

跨两个已形成身份
$$
\sum A_i n_i+B F=T,\qquad
\sum C_i n_i+E G=U
$$
时，固定完整合成为
$$
\boxed{
\sum_i[UA_i+BFC_i]n_i+BEFG=TU.}
\tag{20}
$$
(20) 的每个十二标签、模数乘子及目标同样有完整有限 DAG，不展开巨大的合成系数。常数域的基础除法和 (17)、(18) 已展开乘回，(19)、(20) 只应用上述对任意交换环成立的两条确切恒等式。因而它是普通多项式证书，绝非根理想、点集推断或仅计数摘要。

源不会声称已计算展开后的重数／全局乘子；日志明确
expandedThickOrGlobalMultipliersComputed=false。
它保存 DAG 节点数、全部十二标签、每条规则及叶 profile 的 SHA，所有节点可由固定源码重建，不输出大系数文件。

## 9. 最终原必要目标与结论分界

设已完整合成的因子乘积为 $C_{\rm done}$，仍有额外未付部分的因子全重数乘积为 $C_{\rm open}$。完整分解确保
$$
B_{38}=c_*C_{\rm done}C_{\rm open}.
$$
由 (19)、(20)，形成
$$
\sum_i A_i n_i+B C_{\rm done}=U_{\rm new}D^E,
\qquad E=\sum_\nu m_\nu\ell_\nu,
\tag{21}
$$
其中 $U_{\rm new}$ 是所有已经逐个付款的真正单位的乘积 DAG。$E$ 不从单位预算中消失。

与 (8) 代入合成后，完整十二原分子目标为
$$
\boxed{
\sum_{i=0}^{11}
\left[U_{\rm old}C_{\rm open}A_i+\frac{B}{c_*}L_i\right]n_i
=U_{\rm old}C_{\rm open}U_{\rm new}D^E.}
\tag{22}
$$
十二个实际原式的乘子是方括号再乘 $\operatorname{den}(J_i)$。唯一新除数 $c_*$ 是明确非零有理常数。源保全部 DAG 节点和 (22) 的完整原标签，不把旧单位膨胀成额外的大支持幂。

准确输出边界是：

- $C_{\rm open}$ 为常数且 $E=0$：完整原单位返回，才可排当前整个 $\lambda=-\mu$ 支。
- $C_{\rm open}$ 为常数但 $E>0$：只得原 $D^E$ 必要关系，结论为“只剩真正原 $D=0$ 整面”；根线程的独立全 C8 原证明仍是完成该支所需的接口。
- $C_{\rm open}$ 非常数：保其全部原重数及同一个 $D^E$ 必要关系，不选择其中某根或删掉纤维。
- 只有域 gcd、只有基础身份、或资源停止而未完成对应重数／累计 DAG：仅按真实最后阶段记录，不能冒称整域或总图闭合。

本源不使用新 $\alpha$ 单位证明增强固定支持，不执行独立 C8 程序，也不复跑 $\kappa=0$ 的 C51/C41 冻结尾。它更不由普通 necessary target、外层绿色或源存在推断整个 $n=0$、一般三邻 K4 或普通 ISP 已完成。
