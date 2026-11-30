# R150：原邻值四次导数单位与全正向 Cramer 两列范数的普通来源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**范围。** 本篇只在三邻、原 $m\ne0$、完整活动 $K_4$ 的 $n=0,\kappa=0,\mu=1$ 真恢复商中工作。沿用[原非仿射 Cramer 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-original-nonaffine-cramer-unit-and-parameter-source.md)以及[原邻值首一二次与零常数面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-original-neighbor-monic-quadratic-and-zero-constant-face-exclusion.md)。

本篇给出两个准确来源：原第三矩四次式的导数在实际邻值参数上为普通单位；全 $F_P/F_N$ 两列给出一个参数层的 Cramer 范数恒等式，且完整回到全部正向原来源。没有执行数学程序，没有重建 C51 或其冻结常数域尾，也没有排空剩余整个 kappa 支。

## 1. 原代数、全部已付范围及矩误差

保持同一真实三点代数
$$
K=\mathbb Q(r,t)[x]/(x^3-ax^2-bx-\omega),\qquad e=x^2-ax-b,
$$
$$
x^2=b+ax+e,\qquad xe=\omega,\qquad
e^2=-a\omega+\omega x-be.
\tag{1}
$$
参数为
$$
a=2-3c,\qquad \delta=1-c,\qquad b=3c\delta,\qquad R=bc/\omega.
$$
$\delta$ 不是原 D 点权重；本支 D 点权重为 $1$。$c,\delta,\omega,3-R$ 是已付原单位。

原三点迹 $\tau_\triangle$ 取 $(1,x,e)$ 基的 $x$ 系数。原邻值为 $v=U/(2m)$，原三点 $x_i$ 与原邻值 $v_i$ 的所有差都已普通付款。取相同次序
$$
\Delta_x=\prod_{i<j}(x_j-x_i),\qquad
\Delta_v=\prod_{i<j}(v_j-v_i);
$$
两者都是实际原单位，不由一般代数三次的判别式猜测得到。

原邻值和原矩误差记为
$$
v=v_0+v_1x+\zeta e,\qquad \epsilon_j=\tau_\triangle v^j-\frac12.
$$
完整线性恢复是
$$
\epsilon_1=v_1-\frac12,\qquad
v_0-\frac{3c}{4}+\omega\zeta^2
=\epsilon_2-[2v_0+a(v_1+\tfrac12)]\epsilon_1.
\tag{2}
$$
所以在这两个原矩的整个商中
$$
v=A+\frac12x+\zeta e,\qquad A=\frac{3c}{4}-\omega\zeta^2.
\tag{3}
$$
任何后继多项式替换的误差由 (2) 和有限差幂式回填，不取根理想。

前置完整原式给
$$
\boxed{
T(\zeta)=16\omega^2\zeta^4+32c\delta\omega\zeta^3
+8a\omega\zeta^2-8\omega\zeta+c^2
=-\frac{32}{3}\epsilon_3.}
\tag{4}
$$

## 2. 第三矩直接支付 zeta 的普通逆

无需新增分母，精确有
$$
\boxed{
c^2=T(\zeta)+\zeta
\left(8\omega-8a\omega\zeta-32c\delta\omega\zeta^2-16\omega^2\zeta^3\right).}
\tag{5}
$$
由于 $c$ 已付，(5) 直接支付实际原商中的 $\zeta$。其逆可取括号内的多项式除以 $c^2$，误差就是原第三矩。

因此，在本 kappa 恢复里，首一二次稿用于排除 $\ell=0$ 的 $\zeta$ 单位也可直接从原三矩取得。这个短来源不撤销前篇的 Cramer 身份；它明确了本支不必为了支付 $\zeta$ 再作任何原逆计算。

## 3. 四次导数的真实评价身份及完整误差

先不把 $\epsilon_1$ 设零。因 $x_1+x_2+x_3=a$，对互异 $i,j,k$，
$$
v_j-v_i=(x_j-x_i)\bigl(v_1-\zeta x_k\bigr).
$$
所以严格有
$$
\frac{\Delta_v}{\Delta_x}
=\prod_{k=1}^3(v_1-\zeta x_k)
=v_1^3-av_1^2\zeta-bv_1\zeta^2-\omega\zeta^3.
\tag{6}
$$
这是同一真实三个点的评价恒等式；不选择新的三次根。

记
$$
D_\zeta=\frac18-\frac a4\zeta-\frac b2\zeta^2-\omega\zeta^3,
$$
$$
J_\zeta=v_1^2+\frac{v_1}{2}+\frac14
-a\zeta(v_1+\tfrac12)-b\zeta^2.
$$
由有限差幂式，(6) 给
$$
\frac{\Delta_v}{\Delta_x}=D_\zeta+\epsilon_1J_\zeta.
\tag{7}
$$
而由 $b=3c\delta$ 对 (4) 逐项求形式导数，
$$
T'(\zeta)=64\omega^2\zeta^3+96c\delta\omega\zeta^2+16a\omega\zeta-8\omega
=-64\omega D_\zeta.
$$
因此完整普通身份是
$$
\boxed{
\Delta_xT'(\zeta)+64\omega\Delta_v
=64\omega\Delta_x\,\epsilon_1J_\zeta.}
\tag{8}
$$
右边只有原第一矩误差；原第二矩恢复对差不产生常数项影响。

由 $\Delta_x,\Delta_v,\omega$ 的原单位，(8) 支付
$$
\boxed{T'(\zeta)\ \text{在实际原邻值商中为普通单位}.}
\tag{9}
$$
一个明确逆为 $-\Delta_x/(64\omega\Delta_v)$，其乘积误差是
$-\Delta_x\epsilon_1J_\zeta/\Delta_v$。所有分母都是已付原评价单位。

这里的量词只关于实际 $\zeta$。不能从 (9) 宣布参数四次 $T$ 的整个判别式为单位；其它代数根及其碰撞没有被本式逐一付款。本篇也没有反演二次恢复的判别式或 $\theta=1-2\delta\ell$。

## 4. 全 F_P/F_N 的 Cramer 线性来源

完整四点原节点写为
$$
\mathcal N=N(\mathsf R_x)=n_0+n_1x+n_2e,\qquad
\mathcal P=P(\mathsf R_x)=p_0+p_1x+p_2e.
$$
本篇的 $\mathfrak D$ 专指 $\det M_{\mathcal N}$，不指 D 点或其权。

原乘法矩阵及第三伴随行分别为
$$
M_{\mathcal N}=
\begin{pmatrix}
n_0&bn_1+\omega n_2&\omega(n_1-an_2)\\
n_1&n_0+an_1&\omega n_2\\
n_2&n_1&n_0-bn_2
\end{pmatrix},
$$
$$
\begin{aligned}
L_0&=n_1^2-n_0n_2-an_1n_2,\\
L_1&=-n_0n_1+bn_1n_2+\omega n_2^2,\\
L_2&=n_0^2+an_0n_1-bn_1^2-\omega n_1n_2.
\end{aligned}
$$
令
$$
G=L_0p_0+L_1p_1+L_2p_2,\qquad \mathfrak D=\det M_{\mathcal N}.
$$
前篇的准确矩阵身份为 $LM_{\mathcal N}=(0,0,\mathfrak D)$，$G=G_\gamma$ 是已经支付的原 Cramer 单位。

保持同一个原 $\mathfrak m=m^3$。按原第二矩，
$$
\widehat M=-n_1/2,\qquad
\widehat M-\mathfrak m=-\tau_\triangle H/2+2\mathfrak m\epsilon_2.
$$
完整正向来源
$$
F_N=\mathcal N-2n_1v^2=H+4(\widehat M-\mathfrak m)v^2,\qquad
F_P=\mathcal P-4n_1v^3=C+8(\widehat M-\mathfrak m)v^3
\tag{10}
$$
的所有三个系数均为原来源，不只取一个必要首项。

严格代数相消给
$$
F_P-2vF_N=\mathcal P-2v\mathcal N.
$$
因此
$$
\boxed{\mathcal H_\gamma:=G-2\mathfrak D\zeta
=\sum_{i=0}^2L_i(F_P-2vF_N)_i.}
\tag{11}
$$
这条式子不求 $\mathcal N^{-1}$，也不除 $\mathfrak D$。

为把全部系数标签写明，(3) 的实际乘法矩阵为
$$
M_v=
\begin{pmatrix}
A&b/2+\omega\zeta&\omega(1/2-a\zeta)\\
1/2&A+a/2&\omega\zeta\\
\zeta&1/2&A-b\zeta
\end{pmatrix}.
$$
所以 (11) 等价于完整六系数普通组合
$$
\boxed{
\mathcal H_\gamma
=\sum_iL_i(F_P)_i
-2\sum_{i,j}L_i(M_v)_{ij}(F_N)_j.}
\tag{12}
$$
原第一、第二矩替换误差仍按 (2)、(10) 回填。没有以零标签为理由丢掉原系数来源。

另有一个便于识别的同源加权迹：
$$
\boxed{(F_P)_x+4n_1\epsilon_3=p_1-2n_1.}
\tag{13}
$$
它直接来自 $\tau_\triangle v^3=\epsilon_3+1/2$，是原 $\tau(P-2N)$ 的完整来源。在新的固定来源列表中，它已经包含于 $(F_P)_x$ 与原第三矩，不需要另选两源目标。

## 5. 两列范数及其逐项 ordinary 回填

前置首一二次恢复是
$$
Q_\zeta=\zeta-2\delta\zeta^2-\ell,
$$
$$
\boxed{
Q_\zeta=-\frac{(F_N)_0}{n_1\omega(3-R)}
+\frac{c\delta(F_N)_e}{n_1\omega(3-R)}
-\frac{T}{8\omega(3-R)}.}
\tag{14}
$$
$n_1,\delta,\omega,3-R,\ell$ 均已有普通付款；$T=-32\epsilon_3/3$，所以 (14) 全部回原标签。

因为 $-2\delta$ 是已付首项，准确有
$$
\zeta\mathcal H_\gamma-\frac{\mathfrak D}{\delta}Q_\zeta
=\frac{\mathfrak D\ell}{\delta}
+\left(G-\frac{\mathfrak D}{\delta}\right)\zeta.
\tag{15}
$$
这保留了二次除法误差的符号及原来源。两个完整余式的列为
$$
\binom{G}{-2\mathfrak D},\qquad
\binom{\mathfrak D\ell/\delta}{G-\mathfrak D/\delta}.
$$
其行列式乘旧单位 $\delta$ 为
$$
\boxed{\mathcal R_\gamma=\delta G^2-\mathfrak DG+2\mathfrak D^2\ell.}
\tag{16}
$$

不仅有行列式描述，还有不经任何消元的完整 ordinary 身份：
$$
\boxed{
\mathcal R_\gamma
=(\delta G-\mathfrak D+2\delta\mathfrak D\zeta)\mathcal H_\gamma
-2\mathfrak D^2Q_\zeta.}
\tag{17}
$$
把 (12)、(14) 原封代入，(17) 的每个乘子都是已付原参数环上的有限多项式；它回到全部正向 $F_N/F_P$、原第三矩及前两矩恢复误差。没有仅凭“范数为零”作点集推论。

在二次代数中，完整理想由七项
$$
\Psi,\ (F_N)_e,\ (F_P)_0,\ (F_P)_x,\ (F_P)_e,\ T,\ N_w
$$
及其各自的 $\zeta$ 倍数生成：$(F_N)_0$ 由 (14) 返回，其余已恢复恒零项保原零标签。任意更高 $\zeta$ 幂以 $Q_\zeta$ 短除，首项只除旧 $-2\delta$，误差回 (14)。所以 (11)、(15) 的两列均属于这完整十四列的原模块。

具体地，若其两列分别是全列阵 $C$ 的组合 $C\mathbf a,C\mathbf b$，则
$$
\det(C\mathbf a,C\mathbf b)
=\sum_{i<j}(a_i b_j-a_j b_i)\det(C_i,C_j).
\tag{18}
$$
所有 $\mathbf a,\mathbf b$ 的分母只来自已经付款的二次短除和原列实际清分母。故清除这些真实单位后，(16) 是固定完整两行列阵的两列 minor 理想中的普通来源。此论证没有把任何完整余式 $A+B\zeta$ 的两个系数分别设零。

## 6. 支持与零面范围

(17) 还给非常短的原支持说明：
$$
\boxed{
\delta G^2=\mathcal R_\gamma+\mathfrak D(G-2\mathfrak D\ell).}
\tag{19}
$$
因为 $\delta,G$ 已付，$\mathfrak D=0$ 的整个面在这个完整正向模块中普通返回单位。明确的商中逆为
$$
\mathfrak D^{-1}=\frac{G-2\mathfrak D\ell}{\delta G^2}
\quad\pmod{I_{\rm forward}}.
\tag{20}
$$
这使用实际两列来源 (17)，而不是额外倒置一个消元头。

因此，已经固定的新完整来源若仅把旧支持、$r$ 以及
$\operatorname{num}(n_1),\operatorname{num}(G),\operatorname{num}(\ell)$
收入参数支持，而没有另外乘 $\operatorname{num}(\mathfrak D)$，仍保留了 (19) 的整个 $\mathfrak D$ 零面返回。这里不需要改源码、求原 $N$ 逆或追加执行目标。原 $\mathfrak D$ 单位本来已经有物理来源；本节说明它在这次完整无逆模块中的实际回填位置，不把它重复登记为一般范围的新排除。

本篇未付款 $\theta=1-2\delta\ell$、$1-4\delta\ell$、$\omega+2c\delta^2$ 或任意新 $t$ 首项。式 (9) 只在真实 $\zeta$ 上付款，式 (19) 只在同一个全正向原模块中付款。二次重根、其它四次根及原参数零纤维均按既有范围保留。

这些身份加强了原来源与固定支持的可检查性；必要 C41、剩余整个 kappa 支以及普通 ISP 的闭合均未由本篇自动取得。数学执行次数为零。
