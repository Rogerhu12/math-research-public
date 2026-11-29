# unit211 双活动点的整个分歧关联支为空

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明；没有数学执行。** 在当前原 U-atlas 的实际支撑 $2A+B+C+Z$ 上，活动四极线投影在双活动点 $A$ 必为浸入。这里排除整个原分歧关联理想，保留非约化厚度，不需要预先标记第二尖点，也不区分十个活动二次乘积的秩九或秩十。

新步骤是先在整个 $A$ 分歧图支付 $t=K(w_B,w_C)$。其零面正是一个真实 $B/C$ 碰撞，故已刊的原切向—割线单位证书可用。本文同时给出更直接的原六列 Gram 与四条原 $P/N$ 值证书；二者都保留同一个固定 $K$ 和所有尺度。

## 1. 原图、分歧方程与尺度

使用[原 U-atlas](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，完整 blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21。保留
$$
\tau(v)=a v_0+v_1+bv_B+cv_C,\qquad a=1-b-c,
$$
真实归一列
$$
w_0=\frac{v(A)}{L_A},\qquad
w_1=\frac1{r_A}\left(\frac vL\right)'_A,\qquad
w_B=\frac{v(B)}{L_B},\qquad w_C=\frac{v(C)}{L_C}.
\tag{1}
$$
当前已付单位包括支撑差、这些原尺度，以及
$$
bc\,pq(p-q)(p+q)P_0m_ZU_0\gamma_Z.
$$
始终有 $P_0=-U_0^3$、$m_Z=U_0\lambda$，故 $\lambda$ 也是本原图的旧单位。不同时另归一 $p$ 和 $U_0$。

设活动四极线向量为 $q_{\rm act}(s)$。分歧关联图保留一个斜率 $\alpha$ 以及实际方程
$$
\delta_A=q_{\rm act}'(A)-\alpha q_{\rm act}(A)=0.
\tag{2}
$$
不同活动基和局部坐标的变换只乘旧单位。置
$$
\omega=\frac{\alpha-L'_A/L_A}{r_A},\qquad
R=w_1-\omega w_0,\qquad e=g_1-\omega g_0.
$$
于是 $e$ 是 (2) 的实际原线性组合，模 (2)，
$$
g_0=(0,0,p,q),\qquad
g_1=\omega g_0.
\tag{3}
$$
这只令 $R$ 与活动四空间正交；$R$ 本身是非零真实列，不能删除。

零点的实际极线取
$$
U(s)=\gamma_Z K(v(Z),v(s)).
$$
令
$$
z_0=\gamma_Zv(Z),\qquad z_1=\gamma_Zv'(Z),\qquad
\mathbf V=(1,w,h,k).
\tag{4}
$$
因此 $K(w_i,z_0)=U_0\mathbf V_i$。在 (4) 中 $\gamma_Z$ 对曲线局部变量求导视为固定参数。若改用未缩放的 $v(Z)$，每个零列交叉配对须相应除以 $\gamma_Z$；本文不混用两种规范。

令 $I_A$ 为全部原梯度加 (2) 的关联理想。

## 2. 原最高 jet 先付 w=omega

原最高 jet 是
$$
P_{\rm err}=2P_1-6wP_0.
$$
用原三次 $P$ 的对称极化 $\mathsf P$，
$$
P_1=3\omega P_0+3\mathsf P(g_0,g_0,e),
$$
所以
$$
\boxed{
P_{\rm err}=6P_0(\omega-w)+6\mathsf P(g_0,g_0,e).
}
\tag{5}
$$
$P_0$ 是原单位，由此 $w-\omega\in I_A$。特别
$$
K(R,z_0)=U_0(w-\omega)\in I_A.
\tag{6}
$$
连同 (3)，$R$ 与真实五列 $w_0,w_1,w_B,w_C,z_0$ 全部正交。

这一步没有用 $T_0$、$t$、第二尖点或新的权首项。

## 3. t=0 给真实碰撞：已刊原单位覆盖的直接应用

令 $t=K(w_B,w_C)$。由 (3)，在 $t=0$ 上
$$
g_B=(p,\omega p,0,0),\qquad
g_C=(q,\omega q,0,0).
\tag{7}
$$
因此 $g_C=(q/p)g_B$。乘回 (1) 的真实 $L_B,L_C$ 后，(7) 正是活动极线投影在两个不同物理点 $B,C$ 的真实碰撞，比例是旧单位。

[双活动切向与整个秩九位置覆盖](R150-appendix-unit211-original-double-activity-tangency-and-entire-rank-nine-sixteen-position-cover.md)，§3，已给保护切向 $U(A)\ne0$ 与任一真实割线碰撞的完整普通单位证书。其递推二阶子式覆盖保留跨共享点的 nilpotent 厚度，不只按两组约化位置分类。当前 $U(A)$ 是原 U-atlas 的单位，$A,B,C$ 两两不同，故该原证书给
$$
\boxed{I_A+(t)=(1).}
\tag{8}
$$
这项应用不以“秩九”作为假设；所引用的是该篇前面的原切向—割线恒等式。

下面独立重写 (8) 的一个更短六 Gram 证明，便于完全查看本支的原尺度与四个值条件。

## 4. 同一 t=0 面的六列 Gram／四原值普通证书

### 4.1 真六列，不自由化任何配对

取
$$
\mathcal C=[\,w_0,R,w_B,w_C,z_0,z_1\,],\qquad
\Psi=\det\mathcal C,\qquad r=K(R,z_1).
$$
在全有限坐标中，普通三角列变换和 confluent Vandermonde 给
$$
\Psi=
\frac{\gamma_Z^2
(B-A)^2(C-A)^2(Z-A)^4(C-B)(Z-B)^2(Z-C)^2}
{r_A L_A^2L_BL_C}.
\tag{9}
$$
因而 $\Psi$ 是当前旧单位。任一点为无穷远时，用原齐次列与局部参数；(9) 中的差换为相应齐次括号，局部参数变换只乘单位。平方后的行列式身份不依赖该局部定向的符号。

更明确地，取 $[P,Q]=X_PY_Q-Y_PX_Q$。在每个双点的局部 chart
上，代表取 $Y=1$ 并对 $X$ 求导，或取 $X=1$ 并对 $Y$ 求导。
相应切向括号因子分别为 $+1$、$-1$，记为 $\epsilon_A,\epsilon_Z$。
同一真实行列式的完整齐次形式为
$
\Psi=\epsilon_A\epsilon_Z
\frac{\gamma_Z^2[B,A]^2[C,A]^2[Z,A]^4[C,B][Z,B]^2[Z,C]^2}
{r_AL_A^2L_BL_C}.
\tag{9h}
$
每个括号均为已付支撑差，两个符号平方为一。故标准射影 chart
给出的普通身份覆盖任意 $A,B,C,Z=\infty$ 情形；不改变原 $K$，
也不删除跨 chart 的幂零厚度。

模 (3)、(5) 及 $t$，$R$ 行只有与最后列的配对 $r$ 可能非零。删去该行列对后，真实四阶 Gram 块为
$$
G_4=
\begin{pmatrix}
0&p&q&U_0\\
p&0&0&U_0h\\
q&0&0&U_0k\\
U_0&U_0h&U_0k&0
\end{pmatrix}.
$$
置 $\Delta=pk-qh$。则
$$
\det G_4=U_0^2\Delta^2,\qquad
\det(\mathcal C^{\mathsf T}K\mathcal C)
=-r^2U_0^2\Delta^2.
$$
原 $\det K=-25600$，所以
$$
\boxed{
D-A_r\Delta^2\in I_A+(t),\qquad
D=25600\Psi^2,\quad A_r=r^2U_0^2.
}
\tag{10}
$$
$D$ 已为单位；$r$ 只以正幂出现。未取商时的标签，由逐行列多线性差商返回 (3)、(5)、$t$；没有把自由 Gram 的 rank 条件当作实际来源。

### 4.2 四条原 P/N 值给 Delta 的三次幂

原完整值误差为
$$
F_B^P=P(g_B)-h^3P_0,\qquad
F_C^P=P(g_C)-k^3P_0,
$$
$$
F_B^N=N(g_B)-\lambda h^2P_0,\qquad
F_C^N=N(g_C)-\lambda k^2P_0.
\tag{11}
$$
$P$ 是同一原三次式，$N$ 是同一原二次式。由 (7) 的比例以及齐次性，
$$
\frac{P(g_B)}{p^3}=\frac{P(g_C)}{q^3},\qquad
\frac{N(g_B)}{p^2}=\frac{N(g_C)}{q^2}
\quad\pmod{I_A+(t)}.
$$
写 $x=h/p,y=k/q$。用原单位 $P_0,\lambda$ 和 (11)，得到
$$
x^3-y^3,\quad x^2-y^2\in I_A+(t).
\tag{12}
$$
这些原标签没有除以 $h,k,x,y$。例如未代入 (7) 的齐次差，由
$g_C-(q/p)g_B$ 的普通极化差商给出；该行差完全来自 (3) 和 $t$。

普遍恒等式
$$
(x-y)^3=4(x^3-y^3)-3(x+y)(x^2-y^2)
$$
遂给
$$
\boxed{\Delta^3\in I_A+(t).}
\tag{13}
$$
整个 $h=k=0$ 厚度保留，并没有只挑一个立方根分支。

### 4.3 直接合成最初旧单位

最后使用普通身份
$$
\boxed{
D^2=(D-A_r\Delta^2)(D+A_r\Delta^2)
+A_r^2\Delta\cdot\Delta^3.
}
\tag{14}
$$
(10)、(13) 把右端完整返原；左端是最初已付单位。故 (14) 独立证明 (8)。它不反 $r$、$\Delta$ 或任何新几何首项。

从 (8)，$t$ 在整个原分歧关联商中为单位。这替代了此前只在已标记第二尖点时的六列支付，是本篇加强的实质来源。

## 5. T0 整面与 true-dual 行：此前原身份不需要第二尖点

[双尖点原权重与尺度稿](R150-appendix-unit211-marked-rank-nine-two-cusp-original-t-T0-units-and-zero-dual-Gram-row.md)，§3–5，给出了以下普通恒等式。那些章节唯一使用第二尖点的后果是 $t$ 单位，现在已经由 (8) 在整个分歧图支付。

记
$$
u=bp+cq,\quad V_2=bp^2+cq^2,\quad T_0=V_2-2u^2,\quad
\ell=b+c,\quad v=1-\ell+\omega.
$$
原 true-dual mean 的完整差为
$$
\boxed{
E_1-\omega E_0-\omega T_0
=2\tau((g_0-d)e)+4(f-u)\tau(e).
}
\tag{15}
$$
故 $\omega T_0\in I_A$。而
$$
E_0=(1-2v)T_0+2bc\,t(2u-p-q),\qquad
T_0=-(2u-p-q)u-pq\ell.
\tag{16}
$$
在 $T_0=0$ 商中，(16) 与 $bc,pq,t$ 单位给
$$
2u-p-q=0,\qquad \ell=0,\qquad
b=b_*=\frac{p+q}{2(p-q)},\qquad c=-b_*.
$$
两条真实简单点 mean 的普通差恰为
$$
\boxed{
(E_B-E_C)^*
=\frac{8b_*pq\,t^2}{(p-q)^2}.
}
\tag{17}
$$
右端是原单位。代入前后的差分别为原
$2u-p-q,\ell,e$ 的普通多项式差商；该篇 (15)、(19) 已写全，不反新的几何量。

因此
$$
I_A+(T_0)=(1),\qquad \omega=0,\qquad w=0,\qquad g_1=0.
\tag{18}
$$
这里仍然保留非零物理列 $w_1$，只是其活动 Gram 行为零。

## 6. 完整三均值的原单位证书结束整个分歧支

现在 $pqt$ 为单位，(18) 使原 $E_0,E_B,E_C$ 准确成为三个权 $(a,b,c)$、$a+b+c=1$ 的三行均值。其完整 ordinary 排除已经在
[秩九分歧支的原三均值证明](R150-appendix-unit211-rank-nine-double-activity-ramification-entire-original-mean-exclusion.md)，§2–7 给出。

为明确该引用不含隐藏几何前提，实际用到的三步仅为：

- $a=0$ 时，令 $r_0=2b-1$，有 $E_B=-cr_0^2t^2$、$E_0=-pq+r_0D_0$，其中 $D_0$ 是普通多项式。因此
  $$
  (E_0-2r_0D_0)E_0-\frac{D_0^2}{ct^2}E_B=p^2q^2
  $$
  返回单位，支付 $a$。
- 任一权为 $1/2$ 时，其余权 $x,y$ 为单位；原三均值在边 $T_*=-yP/x$ 上给
  $yE_Y^*-xE_X^*=4xy^2PQ$。该篇保留实际 $T$ 差商，故支付全部三个半权因子 $A=2a-1,B=2b-1,C=2c-1$，包括厚度。
- 原行顺序 $(E_0,E_B,E_C)$ 与列顺序 $(p^2,pq,pt)$ 的矩阵
  $$
  M=
  \begin{pmatrix}
  bAB&4bcA&2bcB\\
  aAB&2acA&4acB\\
  0&2abA&2abB
  \end{pmatrix},
  \qquad \det M=-8a^2b^2cA^2B^2
  $$
  把三个 $Q_i$ 完整返原。其两个线性后果给
  $q=bBt/(aA)$、$p=C^2t/(2aA)$，而第三式的普通余值是
  $C^2t^2/(4a^2A^2)$，又是单位。该篇 (19)–(22) 给全部差商乘子。

这些步骤只用当前已经付出的 $pqt$、true-dual 零行和原均值。它们没有使用第二尖点、秩九或有限位置计数。新付的 $a,A,B,C,t,T_0$ 逆可顺次换回各自的原标签代表，最终只剩最初旧单位的分母。

得到全新的整个关联理想结论
$$
\boxed{I_A=(1).}
\tag{19}
$$

## 7. 原几何结论与保留范围

(19) 直接排除当前 U-atlas 上双活动点的分歧，包含其全部 nilpotent 厚度：
$$
\boxed{
q_{\rm act}\text{ 在原双活动点 }A\text{ 不分歧。}
}
\tag{20}
$$
该结论同时适用于活动十乘积秩九与秩十；不再需要“几何上存在第二尖点”再下降，也不依赖任意非平坦族中第二尖点是否有全局节。

它不宣称其他位置无碰撞或无分歧，不把原临界概形的长度认作此前的十六位置上界，也不支付当前 U-atlas 之外的退化图。剩余原分支必须保留真实 $2A+B+C+Z$、全部六列／二十一 Gram 配对、完整 $P/N$ 与均值，以及所有既有低 jet 条件。

## 8. 两个原权开图的完整普通覆盖

在同一原 Gram 记号中，
$
g_0=(0,0,p,q),\qquad g_1=(0,A_1,r_B,r_C),\qquad
\Delta_A=pr_C-qr_B.
$
因为 $p$ 是旧单位，在 $A_1=\Delta_A=0$ 的条件商中可直接置
$
\omega=\frac{r_B}{p},\qquad
\alpha=\frac{L'_A}{L_A}+r_A\omega.
$
此时
$
g_1-\omega g_0=(0,A_1,0,\Delta_A/p)
$
严格为零，乘回 (1) 的原单位基变换就是整个实际 $\delta_A=0$。
将 (19) 的普通单位证书直接作此代入，得到
$
\boxed{I_{\rm phys}+(A_1,\Delta_A)=(1).}
\tag{21}
$
这里 $I_{\rm phys}$ 是未另加斜率变量的完整原梯度理想。代入只用了
$p,r_A,L_A$ 等旧单位，所以 (21) 不是从几何点浸入再猜测的开覆盖。

因此
$
\boxed{D(A_1)\ \cup\ D(\Delta_A)}
\tag{22}
$
覆盖当前原 U-atlas 的整个方案，包括其非约化层；在完整 $A_1=0$
商中，$\Delta_A$ 为单位。没有把一个未知 Gram 差直接归一为一，
也不将这个覆盖延伸到当前原单位图之外。

本篇只有纯证明及原恒等式运输，没有启动或续算任何数学程序、旧二十列、gcd、常数域、投影或被冻执行尾。
