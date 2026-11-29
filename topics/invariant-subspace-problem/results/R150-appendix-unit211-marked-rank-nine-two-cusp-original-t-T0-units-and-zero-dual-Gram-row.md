# unit211 秩九双尖点位置模型的真实尺度相容：t 与 T0 单位及零 dual Gram 行

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学执行。** 本篇在[双活动切向与整个秩九位置覆盖](R150-appendix-unit211-original-double-activity-tangency-and-entire-rank-nine-sixteen-position-cover.md)，所给的真实有标记两尖点关联图上，继续支付原权重和尺度相容性。

结论是：该原商中，活动简单点配对 $t$ 及实际 $T_0$ 均为单位，双点的归一活动 Gram 一次行为零，原 U-atlas 的一次值 $w$ 同时为零。这些支付来自本支新的真实六列 Gram、完整 true-dual mean 和原最高 jet；没有从 W、Phi 或某个抽象权图搬入 $t,T_0$ 单位。十六只是前篇的位置代数上界，不在本篇变成完整临界点数。

## 1. 当前实际关联图及全部旧单位

保留同一原物理曲线 $v$、固定 $K$、支撑 $2A+B+C+Z$，以及原 Frobenius 迹
$$
\tau(v)=a_{\rm tr}v_0+v_1+bv_B+cv_C,\qquad
a_{\rm tr}=1-b-c.
$$
活动归一向量仍为
$$
w_0=\frac{v(A)}{L_A},\quad
w_1=\frac1{r_A}\left(\frac vL\right)'_A,\quad
w_B=\frac{v(B)}{L_B},\quad w_C=\frac{v(C)}{L_C}.
\tag{1}
$$
原已付单位包括活动 $L$ 值、$r_A$、$bc$、原支撑差，以及当前 U-atlas 的
$$
pq(p-q)(p+q)P_0m_ZU_0\gamma_Z.
$$
这里 $p=K(w_0,w_B)$、$q=K(w_0,w_C)$；不另行同时令 $p=U_0=1$。

本篇的关联图额外保留前篇实际存在的第二尖点 $T$ 及两条分歧式
$$
\delta_A=q'(A)-\alpha q(A),\qquad
\delta_T=q'(T)-\beta q(T).
\tag{2}
$$
$T$ 与 $A,B,C,Z$ 全部不同，前篇已经给这些差在相应原关联图中的来源。所有公式同时保留它们的 ordinary 标签；不能将一个任意新点自由加入并宣布六列可逆。

由 (1) 定义归一斜率
$$
\omega=\frac{\alpha-L'_A/L_A}{r_A}.
$$
则原四行 Gram 的一次差
$$
e=g_1-\omega g_0
$$
正是 (2) 的第一组实际原配对，乘回比例仅为已付的 $r_AL_A$ 及活动基变换。故在关联商中
$$
g_0=(0,0,p,q),\qquad
g_1=\omega g_0.
\tag{3}
$$
这不把 $w_1-\omega w_0$ 这个非零物理向量删掉；它只说明该向量与活动四空间正交。

后文记 $I$ 为全部原梯度与 (2) 的实际关联理想。需要进入已标记的 $T$ 图，不把点集上第二尖点的存在自动提升为任意非平坦厚化中的全局节。

## 2. 真六列 Gram 给 t 的正幂单位来源

置
$$
R=w_1-\omega w_0,\qquad
c_T=v'(T)-\beta v(T),\qquad
r=K(R,v(T)),\quad d_T=K(c_T,c_T),
$$
以及真实六列
$$
\mathcal C=[\,w_0,R,w_B,w_C,v(T),c_T\,].
$$
普通三角列变换和原 confluent Vandermonde 给
$$
\Psi:=\det\mathcal C
=\frac{(B-A)^2(C-A)^2(T-A)^4(C-B)(T-B)^2(T-C)^2}
{r_AL_A^2L_BL_C}.
\tag{4}
$$
因此 $\Psi$ 是当前已明确的旧几何单位。这个六列式是同一个原 $K$ 的真实配对，不是自由 Gram 实现。

这里的完整无穷远覆盖也可直接写出。前篇已把 $A$ 限制为 $2,-6$，
并由固定四次的非零最高项排除 $T=\infty$，故取
$A=[A:1]$、$T=[T:1]$。对 $B,C$ 使用任意合法齐次代表，
记 $[P,Q]=X_PY_Q-Y_PX_Q$，并令
$v(P)=(Y_P^5,X_PY_P^4,\ldots,X_P^5)^{\mathsf T}$。
同一真实 confluent 行列式是
$
\Psi=
\frac{[B,A]^2[C,A]^2[T,A]^4[C,B][T,B]^2[T,C]^2}
{r_AL_A^2L_BL_C}.
\tag{4h}
$
它由 (4) 齐次化得到普通多项式身份；每个简单列的齐次度都是五。
所有括号都是已标记的不同支撑点之差，因此为当前图的单位。
所以 $B$ 或 $C$ 等于 $\infty$ 时，(4h) 仍准确支付同一个 $\Psi$；
不需移动固定 $K$ 或丢弃二次恢复式的降头分量。

令 $t=K(w_B,w_C)$。模 (2)，$R$ 与整个活动空间正交，$c_T$ 也与该空间正交。曲线自配对普遍给
$K(v(T),v(T))=K(v(T),c_T)=0$。于是 Gram 矩阵准确为
$$
\begin{pmatrix}
0&0&p&q&h_0&0\\
0&0&0&0&r&0\\
p&0&0&t&h_B&0\\
q&0&t&0&h_C&0\\
h_0&r&h_B&h_C&0&0\\
0&0&0&0&0&d_T
\end{pmatrix}.
\tag{5}
$$
展开第二行及第五列，得到
$$
\det(\mathcal C^{\mathsf T}K\mathcal C)
=-2pq\,r^2t\,d_T.
$$
另一面原 $\det K=-25600$，故有完整 ordinary 返回
$$
\boxed{
25600\Psi^2-2pq\,r^2t\,d_T\in(\delta_A,\delta_T).
}
\tag{6}
$$
未取商时，(6) 的标签由行列式的逐列多线性差商给出；每个被置零的配对都是 (2) 的实际线性组合。没有借一个未经来源的 rank 条件。

特别，模 $I$，
$$
\boxed{
t\cdot\frac{pq\,r^2d_T}{12800\Psi^2}=1.
}
\tag{7}
$$
这是 $t$ 的具体单位来源。分母只有 (4) 和固定常数；$r,d_T$ 只以正乘子出现，事前未将它们求逆。式 (6) 当然也支付该商内 $r,d_T$ 的单位性，但本篇不据此把这些新函数移到整个未标记物理图。

## 3. true-dual mean 给 omega T0 的完整标签

仍用原活动代数乘法，令
$$
d=D_G\mathbf1,\qquad f=\tau(d)/2,\qquad
u=bp+cq,\quad V_2=bp^2+cq^2,\quad T_0=V_2-2u^2.
$$
真正的两个活动均值是
$$
E_0=\tau(g_0^2)-2\tau(dg_0)-2u^2+4fu,
$$
$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4u\,\tau(g_1)+4f\,\tau(g_1).
\tag{8}
$$
第二式是原 dual 一次系数，绝非独立简单行的平方条件。

对 $e=g_1-\omega g_0$，逐项相减得到
$$
\boxed{
E_1-\omega E_0-\omega T_0
=2\tau((g_0-d)e)+4(f-u)\tau(e).
}
\tag{9}
$$
所以
$$
\omega T_0\in I.
\tag{10}
$$
这一步尚未给 $\omega=0$，也没有默认 $T_0$ 是整个 unit211 的原权单位。

为处理它的整零支，记
$$
\ell=b+c,\qquad v=a_{\rm tr}+\omega=1-\ell+\omega.
$$
在 (3) 中，原 $d$ 与 $f$ 的完整值为
$$
d_0=u,\quad d_1=\omega u,\quad
d_B=vp+ct,\quad d_C=vq+bt,\quad
f=vu+bc\,t.
\tag{11}
$$
直接代入 (8)，不删任何 $f$ 项，得
$$
\boxed{
E_0=(1-2v)T_0+2bc\,t(2u-p-q).
}
\tag{12}
$$
此外定义本身给普通权身份
$$
\boxed{
V_2=(p+q)u-pq\ell,\qquad
T_0=-(2u-p-q)u-pq\ell.
}
\tag{13}
$$

## 4. T0 整零支由两条真实简单点 mean 返回单位

在 $I+(T_0)$ 中，(7)、(12) 与 $bc$ 单位给
$$
2u-p-q=0.
$$
再由 (13) 与 $pq$ 单位给 $\ell=0$，因而
$$
a_{\rm tr}=1,\quad
b=b_*:=\frac{p+q}{2(p-q)},\quad
c=-b_*,\quad u=\frac{p+q}{2},\quad
v=1+\omega.
\tag{14}
$$
没有反 $u$、$\ell$ 或 $\omega$。这些代换各有完整普通来源。例如，写 $L=2u-p-q$，则
$$
b-b_*=\frac{L-2q\ell}{2(p-q)},\qquad
c+b_*=\frac{2p\ell-L}{2(p-q)}.
\tag{15}
$$
(12)–(15) 的实际分母只用 (7) 已付 $t$ 及旧 $bc,pq,p-q$。

两条原简单点 mean 仍定义为
$$
E_B=\tau(g_B^2)-2\tau(dg_B)-2d_B^2+4fd_B,\qquad
E_C=\tau(g_C^2)-2\tau(dg_C)-2d_C^2+4fd_C.
\tag{16}
$$
在 (14) 下令 $A_\omega=2\omega^2+2\omega+1$，完整展开为
$$
\begin{aligned}
E_B^*={}&pqA_\omega
+2b_*(1+\omega)p(1-2b_*)t
+b_*(4b_*^2-1)t^2,\\
E_C^*={}&pqA_\omega
-2b_*(1+\omega)q(1+2b_*)t
-b_*(4b_*^2-1)t^2.
\end{aligned}
\tag{17}
$$
因为
$$
p(1-2b_*)+q(1+2b_*)=0,\qquad
4b_*^2-1=\frac{4pq}{(p-q)^2},
$$
相减恰得
$$
\boxed{
E_B^*-E_C^*
=2b_*(4b_*^2-1)t^2
=\frac{8b_*pq\,t^2}{(p-q)^2}.
}
\tag{18}
$$
右端为实际单位：$b_*$ 在当前商中等于原单位 $b$，$t$ 已由 (6)–(7) 支付，其余都是原 U-atlas 的旧单位。

(17)–(18) 不是仅在一组自由参数上比较零集。若 $\Phi(b,c)$ 表示代入 (3)、(11) 后的 $E_B-E_C$，则普通逐坐标差商给
$$
\Phi(b,c)-\Phi(b_*,-b_*)
=(b-b_*)\mathcal D_b\Phi+(c+b_*)\mathcal D_c\Phi,
\tag{19}
$$
其中 $\mathcal D_b,\mathcal D_c$ 是有限普通多项式差商，不反两个差值。用 (15) 及 (12)–(13) 反传，再用未代入 (3) 时原 Gram 行差的普通差商，就得到 (18) 的完整原 $E_0,E_B,E_C,T_0,\delta_A,\delta_T$ 标签。清原分母后是普通多项式身份。

因此
$$
\boxed{I+(T_0)=(1).}
\tag{20}
$$
这个结论保留整个 $T_0=0$ 的非约化加厚；没有仅按两个复根或一个新 norm 的非零值排支。等价地，$T_0$ 在本篇的实际关联商中为单位。

合并 (9)、(20)，得到
$$
\boxed{\omega=0\quad\text{于 } \mathcal R/I.}
\tag{21}
$$

## 5. 同一个原最高 jet 付 U-atlas 一次值为零

保留 U-atlas 记号
$$
\mathbf V=(1,w,h_B,h_C),\qquad
P_0=P(g_0)=-U_0^3.
$$
$P_1$ 是 $P(g_0+\epsilon g_1)$ 的真正一次系数。用原对称极化 $\mathsf P$，
$$
P_1-3\omega P_0=3\mathsf P(g_0,g_0,e).
$$
原最高 jet 误差为
$$
P_{\rm err}=2P_1-6wP_0.
$$
故有完整普通返回
$$
\boxed{
P_{\rm err}
=6P_0(\omega-w)+6\mathsf P(g_0,g_0,e).
}
\tag{22}
$$
$P_0$ 是本来已付的原单位。由 (21)–(22)，
$$
\boxed{
w=0,\qquad g_1=0,\qquad
\frac{L'_A}{L_A}=\alpha.
}
\tag{23}
$$
最后一式来自 $\omega$ 的原定义，给同一个 $L$ 在双活动点的实际一阶尺度。没有把向量 $w_1$ 当零向量：它仍是六维基中的非零列，只是它与活动四空间及零点列都正交。

在原 Gram 名字中，(23) 精确意味着
$$
A_1=r_B=r_C=0.
$$
这里的 $r_B,r_C$ 是原 Gram 第二行对两个简单活动点的配对，不与第 2 节暂记的 $r=K(R,v(T))$ 混淆。该后者反而由 (6) 为单位。

若愿意回到原 Njet，也有
$N_1-2\omega N_0=2\mathsf N(g_0,e)$，再由原 $N_0=\lambda P_0$ 给相同 $w=\omega$；本篇无需额外使用这个反向版本来支付结论。

## 6. 实际剩余权重模型与准确范围

在已付的 $t,T_0$ 单位图中，新的必要模型是
$$
G=
\begin{pmatrix}
0&0&p&q\\
0&0&0&0\\
p&0&0&t\\
q&0&t&0
\end{pmatrix},
\qquad
\mathbf V=(1,0,h_B,h_C),
$$
$$
d=(u,0,a_{\rm tr}p+ct,a_{\rm tr}q+bt),\qquad
f=a_{\rm tr}u+bc\,t,
$$
$$
E_0=(2\ell-1)T_0+2bc\,t(2u-p-q)=0.
\tag{24}
$$
原 $E_B,E_C$、全部原二三矩和完整 $P/N$ 梯度仍须同点满足；不能因为 (24) 只写了三个非零 Gram 行，就把本来 rank$H=4$ 的真实 dual 块删除。Frobenius 迹的一次系数仍为一，完整最高、第二梯度仍看见 $w_1$ 的物理 polar。

本篇只在前篇明确标记的两尖点原关联图上支付 $t,T_0$、(23)。在那些真正几何临界点上，前篇已由整个秩九几何给出唯一第二尖点，故它们必须满足这些新增权/尺度约束。这里没有由该几何存在声明任意原参数厚化都自动携带一个第二尖点；不将 (20) 无条件移入未标记、可能非平坦的原参数族。

秩十的单尖点支与 $A$ 不分歧支不在本篇支付范围。所有其它原几何单位、真实六列和全部普通梯度继续保留。没有执行任何数学代码，也没有重新生成或继续任何已冻结二十列、gcd、常数域或投影尾。
