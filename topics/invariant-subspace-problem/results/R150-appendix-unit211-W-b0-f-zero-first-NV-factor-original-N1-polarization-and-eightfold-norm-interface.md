# W/b0 的 f=0、第一 NV 因子整支：新完整 N1 极化与八阶原乘法范数接口

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**本文是新的纯原代数推导，没有执行数学源。** 它把尚未用于此前四均值八乘八环境的完整原 N1 写成一个紧凑同点公式，并给出一个预先固定的八阶乘法范数目标。本文不预报该范数非零、不可约、互素或排空。此前首个 120 秒输入中未返回的 63 次域尾保持冻结。

## 1. 准确范围与已定义的八元环境

工作于特征 1009 的当前 W/b0 原剩余图，另加

$$
f=0,\qquad T+u\sigma=0,\qquad
\zeta=u\sigma=-T,\qquad v=1/u.
\tag{1}
$$

只沿用已刊原单位；特别不使用已撤回的 Bv 单位，不反演 $\mu+2\zeta v$。整个 W 的 $\mu=2\lambda-3$ 也不被预付为单位；它只在 (1) 中由 $T=\kappa\mu$、$\kappa=uQ\ell/A_*$ 与旧单位 $\zeta$ 得到单位性。

令

$$
A=2\lambda^2-2\lambda+1,\qquad
B=4\lambda^3-6\lambda^2+3\lambda-1,\qquad
\mu=2\lambda-3.
$$

前两篇原接口给出

$$
q_\lambda=-F(\lambda,\zeta)/8,
$$

$$
\begin{aligned}
F={}&4(\lambda-1)\zeta^3+4(3-2\lambda)\zeta^2\\
&+(-12\lambda^3+8\lambda^2+4\lambda-6)\zeta
-8\lambda^4+12\lambda^3-8\lambda^2+4\lambda-1,
\end{aligned}
\tag{2}
$$

以及

$$
q_v=v^2-\frac{9A+2\zeta^2+2\mu\zeta}{4\zeta^2}v
+\frac{\mu A-4B}{4\zeta^3}.
\tag{3}
$$

它们在完整原恢复中具有普通身份

$$
q_\lambda=-\frac{\sigma}{8}NV,\qquad
q_v=\frac{L_b}{4\zeta u^3},\qquad
L_b=A_*T-uQ\ell\mu.
\tag{4}
$$

这里 $NV=N_4(1,w,h_B,h_C)$ 是完整原值，$w=\lambda-1+\zeta$，而非仅最高项。式 (4) 已把基准 N0、原 E0 和二、三矩通过准确原恢复消去；不能在未作该恢复的自由环中擅自删去它们的误差项。

因此

$$
\mathcal B=
\mathbb F_{1009}[\zeta,\zeta^{-1}][\lambda,v]/(q_\lambda,q_v)
\tag{5}
$$

是真正自由秩八的代数，其固定基为

$$
1,\lambda,\lambda^2,\lambda^3,\ v,\lambda v,\lambda^2v,\lambda^3v.
\tag{6}
$$

此处自由性只用于显示的首一三角环境。原 W、均值、N/P 条件和旧单位局部化仍须另外施加；没有把必要环境当作完整原图。

原来源见：

- [完整 N4 极化、首一四次与原 u 二次](R150-appendix-unit211-W-b0-f-zero-first-NV-factor-entire-polarization-monic-four-and-original-u-quadratic.md)；
- [逆 u 首一二次与八生成原模型](R150-appendix-unit211-W-b0-f-zero-first-NV-factor-inverse-u-monic-two-eight-generator-original-model.md)。

上述两篇有关 Bv 单位的旧末段以已发表纠正为准；式 (2)–(6) 不依赖该被撤回支付。

## 2. f=0 的完整原 Gram 与记号

令

$$
a=1-\ell,\quad \rho^2=\delta,\quad
p=1+\rho,\quad q=1-\rho,\quad
b+c=\ell,\quad bp+cq=u,\quad pq=Q.
$$

原 dual 乘法为

$$
(xy)_0=x_0y_0,\qquad
(xy)_1=x_0y_1+x_1y_0,
$$

两个 singleton 分量按点乘。原迹为

$$
\tau(x)=a x_0+x_1+b x_B+c x_C.
$$

写

$$
X=x+\rho y,\qquad Y=x-\rho y,\qquad
V=bX+cY,\qquad W_1=bpX+cqY,
$$

$$
S=V-bct,\qquad A_1=-2S,\qquad
r_B=X-ap-ct,\qquad r_C=Y-aq-bt.
$$

四行完整原 Gram 为

$$
g_0=(0,0,p,q),\qquad
g_1=(0,A_1,r_B,r_C),
$$

$$
g_B=(p,r_B,0,t),\qquad
g_C=(q,r_C,t,0).
\tag{7}
$$

定义 $Kz=(\tau(g_i z))_i$、$\mathbf1=(1,0,1,1)$、$d=K\mathbf1$。由 (7) 得

$$
d=(u,d_1,X,Y),\qquad d_1=-V-au,\qquad
F_2=\tau(d)=0.
\tag{8}
$$

原 E0 恢复是 $W_1=T_0/2$。另外

$$
V_2=bp^2+cq^2,\quad V_3=bp^3+cq^3,\quad
T_0=V_2-2u^2,\quad
P_{02}=V_3-3uV_2+2u^3,
$$

$$
W_2=bp^2X+cq^2Y=2W_1-QV.
\tag{9}
$$

为压缩公式，记

$$
U_2=bX^2+cY^2=\ell(x^2+\delta y^2)+2mxy,
$$

$$
S_2=bpX^2+cqY^2=u(x^2+\delta y^2)+2\theta xy,
\qquad \theta=u-\ell Q.
\tag{10}
$$

它们是完整二次迹，没有施加均值为零。

## 3. 新完整 N1 极化公式

采用原二次形式

$$
N_4(z)=2\tau(dz^2)-F_2\tau(z^2)
-4\tau(z)\tau(dz)+2F_2\tau(z)^2+\tau(zKz).
\tag{11}
$$

对称极化为

$$
\mathcal P=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1).
$$

因原 K 对迹自伴、$F_2=0$、$\tau(g_0)=u$、$\tau(g_1)=d_1$，完整展开给

$$
\frac{\mathcal P}{4}
=\tau(dg_0g_1)-u\tau(dg_1)-d_1W_1
+\frac12\tau(g_0Kg_1).
\tag{12}
$$

三项不可省略的原迹分别是

$$
\tau(dg_0g_1)=S_2-aW_2-bct(pX+qY),
\tag{13}
$$

$$
\tau(dg_1)=-2uS+U_2-aW_1-2bctx,
\tag{14}
$$

$$
\tau(g_0Kg_1)
=-2SV_2+bct(2x-2\delta y-2aQ-ut).
\tag{15}
$$

例如 (15) 直接来自
$\tau(g_Bg_1)=pA_1+ct\,r_C$、
$\tau(g_Cg_1)=qA_1+bt\,r_B$，继而
$p r_C+q r_B=2x-2\delta y-2aQ-ut$。
这保留了原 dual 行的全部交叉项，并未使用错误的 singleton 平方代替 dual 系数。

将 (8)–(10)、$pX+qY=2x+2\delta y$ 代入 (12)，先得到

$$
\frac{\mathcal P}{4}
=S_2-uU_2-S T_0+aQV+
[V+2a(u-1)]W_1
+bct[(2u-1)x-3\delta y-aQ-ut/2].
\tag{16}
$$

再代 $S=V-bct$、$W_1=T_0/2$，遂有紧凑的普通完整身份

$$
\boxed{
\begin{aligned}
\frac{\mathcal P}{4}={}&
S_2-uU_2+aQV-\frac12VT_0+a(u-1)T_0\\
&+bct\left[T_0+(2u-1)x-3\delta y-aQ-\frac{ut}{2}\right].
\end{aligned}}
\tag{17}
$$

真正原 N1 残差为

$$
\boxed{
N_1=\mathcal P-4\lambda wP_{02}.
}
\tag{18}
$$

所以新输入可以用 (17) 构造紧凑多项式，但必须与 (11) 的完整原极化逐系数返回到 (18)。它不能仅把新紧凑式命名 N1 就宣布原必要性。

(17) 的证明只用 f=0 和 E0 的准确原恢复；没有使用此前四个均值的商、旧 C102/C63、Bv 单位或任何矩阵秩。式 (1) 仅用于把它运输到 (5)。

## 4. 固定单个新 N1 的八阶乘法目标

在 (1) 的完整原恢复中写

$$
N_1=N/d_N,\qquad NV=N_V/d_V,\qquad L_b=N_b/d_b,
\tag{19}
$$

其中分子是普通 $\mathbb F_{1009}[\zeta,\lambda,v]$ 多项式，每个实际分母由当前旧原单位支付。这里不反演任何旧支持的范数，也不把支持的某个 $\zeta$ 因子自动宣布为单位。

取 (6) 的八个基倍 $b_jN$，先除首一 $q_v$，再除首一 $q_\lambda$，得到

$$
b_jN=\sum_{i=0}^7 M_{ij}b_i+
L_jq_\lambda+V_jq_v.
\tag{20}
$$

每一列都保留两个普通商，完整返回全部多项式系数；矩阵 $M_N=(M_{ij})$ 是新原 N1 的真实乘法矩阵。它与此前由 W、E1、EBe、EBo 构成的 32 列输入不同；本文不再生那些列或旧覆盖参数。

预定新目标为

$$
\Delta_N=\det M_N,\qquad
c=\operatorname{adj}(M_N)e_0.
\tag{21}
$$

若 $\Delta_N=0$，这一目标只给零范数，完整零支保留；不能临时改用另一 N/P 行或继续旧域尾。若非零，必须完整返回

$$
M_Nc=\Delta_Ne_0.
$$

令 $C=\sum_jc_jb_j$。由 (20) 或一次保商的普通短除得到

$$
NC-\Delta_N=Q_\lambda q_\lambda+Q_vq_v.
\tag{22}
$$

式 (4)、(19) 把它返到三个真正原式：

$$
\boxed{
\Delta_N
=d_N C\,N_1
+\frac{\sigma Q_\lambda}{8}NV
-\frac{Q_v}{4\zeta u^3}L_b.
}
\tag{23}
$$

这里两个正负号由 (22) 直接确定。特别，(23) 的 NV 乘子为正，而 Lb 乘子为负。

只有把所有最终原乘子和目标同时清分母，才得到普通原恒等式。所有共同内容只可连目标与三个实际原乘子一起精确除去，并在除后重新普通回乘。除此之外，只按已付 $\zeta$ 支持作正幂剥除；未知纯 $\zeta$ 因子全部保留。

因此若实际完成，所得到的纯 $\zeta$ 多项式是一个新的原必要支持；其普通来源由 (23) 给出，不依赖仅在三角商中相等的未运输余式。

## 5. 与已证 C63 的条件性合成方式

此前真正已完成范围为：

- 泛域四均值输入返回原必要 C102；
- 前五个完整不可约域都已返回原单位或旧支持正幂；
- 因而只剩一个单重不可约 C63，且 C63 本身属于当前原局部化理想；
- 该 63 次域没有完成 32 列、秩或目标检查，其尾永久冻结。

准确来源是
[第一 NV 因子的 C63 原覆盖及 504 参数长度](R150-appendix-unit211-W-b0-f-zero-first-NV-factor-C63-original-cover-and-504-parameter-length.md)。

新目标若得到非零纯 $\zeta$ 支持 $G_N$，可只对这个新 $G_N$ 作首次完整因式分解，并逐因子与已刊 C63 的次数和规范系数序列 SHA 比较，不再生 C63 系数，不重做旧域。

完整因式若没有 63 次因子，则 $G_N$ 与不可约 C63 互素；若有 63 次因子但其同一规范序列 SHA 不同，也严格说明两多项式不同。此处仅使用“相同多项式必有相同规范字节和 SHA”的正向事实，不从哈希相等推出系数相等。出现同 SHA 时保留该可能共同因子，不预报互素。

只有实际完整因式足以排除共同因子时，才可由 $\mathbb F_{1009}[\zeta]$ 的 Bézout 定理，合 C63 的已付原来源和 (23)，推出当前第一因子命名图原理想为 1。该逻辑结论不要求重跑已冻结域；也不得冒称实际程序已经打印全原 1 的乘子，除非它确实返回了那些乘子。

若新范数为零、预算边界先到、或者仍可能含 C63，就保持原 C63 整域与原重数。本文只确定这一新来源、固定目标和准确合成规则，没有任何新实际范数或排除结论。
