# W/b0 的 f=0、T+uσ=0 整支：完整 N4 极化、纯值首一四次与原 u 二次

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**本篇是纯原多项式推导，没有执行数学源。** 它给当前 W/b0 的 f=0、T+uσ=0 附加图一个新的低次接口：完整原 NV 在基准 N0 与原均值运输后，给出纯 (λ,ζ) 四次，其中 ζ=uσ；λ⁴ 系数是 −8。另由同一原二、三矩和 b0 得到 u 二次，并保留它的未知头。

本篇不宣称该附加图已经排除，不把它的关系移到 T+uσ 非零补图，也不重开任何已有均值、投影或整域目标。

## 1. 准确原环与原值

在当前特征 1009 的 W/b0 原剩余图工作。沿用

$$
\mu=2\lambda-3,\qquad
\kappa=\frac{uQ\ell}{A_*},\qquad T=\kappa\mu,\qquad
D=\ell A_\lambda-T^2,
$$

$$
A_\lambda=2\lambda^2-2\lambda+1,\qquad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1.
$$

u、Q、ell、A*、κ、σ 等沿用已刊原单位；本文不预先把整个 W 的 μ 作为单位。额外附加

$$
f=0,\qquad T+u\sigma=0,\qquad \zeta=u\sigma=-T.
\tag{1}
$$

原 b0 随即给

$$
\mu=-\zeta/\kappa.
\tag{2}
$$

因此 ζ、T、μ 只在本附加图自动为单位，(2) 没有使用新的首项或模秩支付。

令 ρ²=δ、p=1+ρ、q=1−ρ，并记

$$
u=bp+cq,\qquad V_2=bp^2+cq^2,\qquad
V_3=bp^3+cq^3=2V_2-Qu,
$$

$$
T_0=V_2-2u^2,\qquad
P_{02}=V_3-3uV_2+2u^3.
\tag{3}
$$

当前原值为

$$
h_B=1+(T+m\sigma)/\ell-\rho\sigma,\qquad
h_C=1+(T+m\sigma)/\ell+\rho\sigma,\qquad
w=\lambda-1-T.
$$

由 T=−uσ、m=u−ell 得

$$
h_B=1-p\sigma,\qquad h_C=1-q\sigma,\qquad
w=\lambda-1+\zeta.
\tag{4}
$$

整个推导保留同一个 σ；不存在把两个范数的根各自选择后拼接的问题。

## 2. 真 Gram 的完整极化表

使用原 dual 代数的乘法

$$
(vw)_0=v_0w_0,\qquad (vw)_1=v_0w_1+v_1w_0,
$$

以及两个 singleton 分量的逐点乘法。迹为

$$
\tau(v)=(1-\ell)v_0+v_1+bv_B+cv_C.
$$

设

$$
\mathbf1=(1,0,1,1),\qquad \varepsilon=(0,1,0,0),\qquad
g_0=(0,0,p,q),\qquad d=K\mathbf1,\qquad F_2=\tau(d)=2f.
$$

原 K 由完整对称 Gram 给出，因而

$$
\tau(vKw)=\tau(wKv),\qquad K\varepsilon=g_0.
\tag{5}
$$

再记 W1=τ(dg0)、W2=τ(dg0²)。原二次形式是

$$
N_4(v)=2\tau(dv^2)-F_2\tau(v^2)
-4\tau(v)\tau(dv)+2F_2\tau(v)^2+\tau(vKv).
\tag{6}
$$

对称极化取

$$
\mathcal B(v,z)=N_4(v+z)-N_4(v)-N_4(z).
$$

(6) 的直接双线性展开为

$$
\begin{aligned}
\mathcal B(v,z)={}&4\tau(dvz)-2F_2\tau(vz)\\
&-4[\tau(v)\tau(dz)+\tau(z)\tau(dv)]
+4F_2\tau(v)\tau(z)\\
&+\tau(vKz)+\tau(zKv).
\end{aligned}
\tag{7}
$$

由 (5)、τ(1)=τ(ε)=1、τ(g0)=u、τ(εd)=u，可逐项得到完整表：

$$
\begin{array}{c|c}
\text{项}&\text{完整值}\\ \hline
N_4(\mathbf1)&0\\
N_4(\varepsilon)&2F_2-4u\\
\mathcal B(\mathbf1,\varepsilon)&2u-2F_2\\
\mathcal B(\mathbf1,g_0)&2W_1-2uF_2\\
\mathcal B(\varepsilon,g_0)&2V_2-4W_1-4u^2+4uF_2
\end{array}
\tag{8}
$$

最后一项恰为 2E0，因为真实原均值

$$
E_0=V_2-2W_1-2u^2+2uF_2.
\tag{9}
$$

f=0 时 F2=0、E0=T0−2W1，所以 (8) 专门化为

$$
N_4(\varepsilon)=-4u,\qquad
\mathcal B(\mathbf1,\varepsilon)=2u,\qquad
\mathcal B(\mathbf1,g_0)=T_0-E_0,\qquad
\mathcal B(\varepsilon,g_0)=2E_0.
\tag{10}
$$

(8) 先保留了两个 F2 项，故这里的专门化不是借错误 compact 平方或漏项的迹。

## 3. 基准 N0 的完整原运输

不能仅把一个新记号定义为 N4(g0)−2λP02 就宣布它为零。本节给出它回到当前原恢复的准确身份。

原 rows 给

$$
W_2=bp^2X+cq^2Y=2W_1-QV,\qquad
\tau(g_0Kg_0)=2bcQt.
\tag{11}
$$

代入完整 (6)：

$$
\begin{aligned}
N_4(g_0)
&=2W_2-F_2V_2-4uW_1+2F_2u^2+2bcQt\\
&=4(1-u)W_1-2QV-F_2T_0+2bcQt.
\end{aligned}
$$

由 (9) 得 W1=T0/2+uF2−E0/2；再用 F2=2f 及

$$
4u(1-u)-T_0=J=2u(1-u)+\ell Q,
$$

遂有普通完整恒等式

$$
\boxed{
N_4(g_0)=
2[(1-u)T_0+Jf-QV+bcQt]-2(1-u)E_0.
}
\tag{12}
$$

定义原仿射 N0 残差

$$
N_{\rm aff}=(1-u)T_0+Jf-QV+bcQt-\lambda P_{02},
$$

则

$$
F_N:=N_4(g_0)-2\lambda P_{02}
=2N_{\rm aff}-2(1-u)E_0.
\tag{13}
$$

这个 Naff 正是此前 [f0 原恢复与首一二次环境](R150-appendix-unit211-W-b0-f-zero-original-mean-unit-quadratic-head-and-monic-two-environment.md) 所保留的原 N0 线性式。该来源的 f0 恢复写作

$$
S=V-bct,\qquad
QS=(1-u)T_0-\lambda P_{02}.
\tag{14}
$$

因此在该已证明的原 f0 坐标图中 Naff=0 是 (14) 的普通身份，而非新假设。若工作于尚未施加 (14) 的自由坐标环，后文始终保留 Naff 的完整原乘子。

## 4. 第一因子整零支上的完整 NV

由 (4)，

$$
v=(1,w,h_B,h_C)=\mathbf1-\sigma g_0+w\varepsilon.
$$

用 (10) 对这个同一向量作完整极化：

$$
\begin{aligned}
NV:=N_4(v)
&=\sigma^2N_4(g_0)-4uw^2
-\sigma(T_0-E_0)+2uw-2\sigma wE_0\\
&=\sigma^2F_N+\sigma(1-2w)E_0
+2\lambda P_{02}\sigma^2-T_0\sigma
+2uw(1-2w).
\end{aligned}
\tag{15}
$$

这是完整原值，不是 t 的最高项。全 t 项在本附加图上确实消失；(15) 没有 M、Φ 或新头的逆。

## 5. 纯 (λ,ζ) 四次及全部原乘子

(4) 使两个真实中心矩残差为

$$
E_2=V_2\sigma^2-A_\lambda,\qquad
E_{3,c}=-V_3\sigma^3-B_\lambda.
\tag{16}
$$

结合 (3) 及 ζ=uσ，普通等式为

$$
T_0\sigma^2=A_\lambda+E_2-2\zeta^2,
$$

$$
P_{02}\sigma^3=-B_\lambda-E_{3,c}
-3\zeta(A_\lambda+E_2)+2\zeta^3.
\tag{17}
$$

把 (17) 代入 σ 倍的 (15)，得到

$$
\begin{aligned}
F(\lambda,\zeta)
={}&\sigma NV-\sigma^3F_N-\sigma^2(1-2w)E_0\\
&+(6\lambda\zeta+1)E_2+2\lambda E_{3,c},
\end{aligned}
\tag{18}
$$

其中完整纯多项式为

$$
\begin{aligned}
F(\lambda,\zeta)={}&
4(\lambda-1)\zeta^3+4(3-2\lambda)\zeta^2\\
&+(-12\lambda^3+8\lambda^2+4\lambda-6)\zeta\\
&-8\lambda^4+12\lambda^3-8\lambda^2+4\lambda-1.
\end{aligned}
\tag{19}
$$

将 (13) 运输回原仿射 N0，则真正原来源是

$$
\boxed{
\begin{aligned}
F(\lambda,\zeta)={}&
\sigma NV-2\sigma^3N_{\rm aff}\\
&+\sigma^2[\,2(1-u)\sigma-1+2w\,]E_0\\
&+(6\lambda\zeta+1)E_2+2\lambda E_{3,c}.
\end{aligned}
}
\tag{20}
$$

在已付 f0 原恢复中，Naff=0；在完整原系统中 E0、E2、E3c、NV 均为零，所以 F=0。若保自由原坐标，则 (20) 本身就是带全部误差的普通原理想身份。不存在把 F_N 定义成零、或把未证明的 N1/N0 混用的步骤。

λ⁴ 的系数为 −8，是特征 1009 的真常数单位。因此

$$
q_\lambda=-F/8
\tag{21}
$$

是首一四次。普遍环境 Fp1009[ζ][λ]/(qλ) 真正以 1、λ、λ²、λ³ 为自由基；这个断言只是关于显示首一多项式。附加全部原权、b0、均值和原值仍须作商，原已付单位的局部化也须按各自范围保留，不能由这个普遍环境直接宣称原整图长度为 4 或已经有限、为空。

若使用 μ=2λ−3，−2F((μ+3)/2,ζ) 同样对 μ 首一四次。本文没有实际生成任何矩阵、投影、因式或 gcd。

## 6. 完整 u 二次：头零保持

由 (16) 可直接恢复

$$
\ell Q=2u-\frac{u^2(A_\lambda+E_2)}{\zeta^2},
$$

$$
Q=\frac{2u(A_\lambda+E_2)}{\zeta^2}
+\frac{u^2(B_\lambda+E_{3,c})}{\zeta^3}.
\tag{22}
$$

ζ 的逆只在本支按 (1) 的旧 u、σ 单位使用；若要完全清除它，只需乘 ζ 的正幂。

用原 b0 的普通残差

$$
L_b=A_*T-uQ\ell\mu.
$$

当前 b0 图上 Lb=0。A*=Q(4u−ell)+2u(u−1)，而 T=−ζ；将 (22) 全部代入，得到下面的普通身份：

$$
\boxed{
u\,G(u,\lambda,\zeta)=
\zeta^2L_b+u^2(9\zeta-\mu u)E_2+4u^3E_{3,c},
}
\tag{23}
$$

$$
\boxed{
G=u^2(\mu A_\lambda-4B_\lambda)
-u(9A_\lambda\zeta+2\zeta^3+2\mu\zeta^2)+4\zeta^3.
}
\tag{24}
$$

因此 G=0 是另一条完整同点原必要式，系数的原来源由 (23) 支付。其 u² 头 μAλ−4Bλ 未被支付为单位，不能把 (24) 擅自首一化或删除其零曲线。u 本身是当前原图旧单位，所以 (23) 运输 G 不需要新的未知逆。

(19) 与 (24) 联合保留 λ、ζ 和 u 的同一点关系；它们没有代替剩余全部均值或个别 N/P 原条件。

## 7. 与已成 Bv0 排除的准确连接

[整个 f0/Bv0 的十四 μ 域原排除](R150-appendix-unit211-W-b0-f-zero-entire-Bv-zero-complete-mu-fields-original-exclusion.md) 已在唯一实际执行中完成。因此当前 f=0 剩余支上 Bv 是 1009 单位。在本附加第一因子图，(1) 直接给

$$
B_v=-\ell\left(\mu+\frac{2\zeta}{u}\right),
\qquad
u\mu+2\zeta=-\frac{u}{\ell}B_v.
\tag{25}
$$

故 uμ+2ζ 在这两个来源共同适用的图上也是旧单位。这只帮助组织后继新原输入；(15)、(20)、(23) 的证明本身不依赖最近的整域执行，也不修改其源或回执。

至此得到的是首一四次和保头 u 二次的完整原接口。T+uσ=0 支是否排除，必须由新的同点完整原返回决定。本篇没有对此预记结论。
