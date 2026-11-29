# W / b0 / f0：双 NV 头单位后的完整一次消 t、固定 T 的真 N1 与同点四次原关系

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

本篇为完整纯纸面推导，不执行数学源，不重算任何旧投影、范数、系数矩阵或冻结尾。

## 1. 范围与新结论

工作于当前特征 $1009$ 的 W/b0 原单位图，另加 $f=0$。沿原值方向

$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad
\kappa=\frac{uQ\ell}{A_*},\quad
\sigma=\frac{h_C-h_B}{2\rho},\quad \rho^2=\delta.
\tag{1}
$$

所有既有纯权单位、$D,\sigma,K_3,\lambda,t$ 均只按已刊本图使用。特别不假定整个图的 $\mu$ 为单位。

两次完整原排除现已分别支付

$$
A_v=T+u\sigma,\qquad
B_v=2T+2m\sigma-\ell\mu
\tag{2}
$$

在整个真 Fp1009 W/b0/f0 原商中为单位。来源分别为

- [第一 NV 因子的完整真 N1 排除](R150-appendix-unit211-W-b0-f-zero-entire-first-NV-factor-original-N1-norm-exclusion.md)；
- [完整 Bv 零支的新真 N1 范数排除](R150-appendix-unit211-W-b0-f-zero-entire-Bv-factor-true-N1-norm-original-exclusion.md)。

本文不把完整 NV 当作这两个头的乘积。它们只支付完整 NV 的**一次系数**。

在保留独立几何参数 $t$、固定 $T=\kappa\mu$ 的同点原图中，完整 NV 精确为

$$
NV=c_vt+d_v,\qquad
c_v=\frac{2bc}{\ell^2}A_vB_v.
\tag{3}
$$

因此 $c_v$ 在原商中为单位，而 $d_v$ 的完整常数部分仍须保留。
同一点的真极化条件满足

$$
N_1-2eE_1=\widehat A_N+\widehat B_Nt,\qquad
\delta\widehat B_N=mP_{02}\lambda+C_N.
\tag{4}
$$

式 (4) 的 $\lambda$ 头 $mP_{02}$ 是旧单位，不需要反演任何新的纯权头。

这两条原一次式给新的同点纯值四次关系

$$
\boxed{\mathcal R_N=c_v\widehat A_N-\widehat B_Nd_v
=c_v(N_1-2eE_1)-\widehat B_NNV.}
\tag{5}
$$

原 P-jet 方程保留为另一条纯值三次。所有其它原式通过统一普通恒等式运输；$\widehat B_N=0$、消 P-jet 后的未知纯权头零面及 $\mu=0$ 都不删除。

## 2. 原 E0/N0 恢复与仍须保留的 P-jet

记

$$
e=u-1,\quad a=1-\ell,\quad
m=u-\ell,\quad \delta=1-Q,\quad
M=\delta\ell^2-m^2=4bc\delta,
$$

$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
P=P_{02}=(2-3u)V_2-Qu+2u^3,
$$

$$
\theta=u-\ell Q,\qquad \Phi=T_0+4u-4+Q.
$$

在原 E0、N0 已恢复的 f0 图上令

$$
W=T_0/2,\qquad
S=\frac{(1-u)T_0-\lambda P}{Q},\qquad V=S+bct,
$$

$$
x=\frac{\theta V-mW}{M},\qquad
y=\frac{\ell W-uV}{M},\qquad
x_0=\frac{\theta S-mW}{M},\quad
y_0=\frac{\ell W-uS}{M}.
\tag{6}
$$

从而 $x=x_0+\theta t/(4\delta)$、$y=y_0-ut/(4\delta)$。这里只施加原 E0/N0 恢复，**尚未消去 P-jet**。$T$ 由 b0 固定为 (1)，不先改写成含 $t$ 的式子。

准确 P-jet 行为

$$
L_P=P(T+\ell)+T_0S+bc\Phi t=g_P+bc\Phi t,\qquad
g_P=P(T+\ell)+T_0S.
\tag{7}
$$

它有完整原来源。令 $g_0,g_1$ 为真 dual Gram 的前两行，
$P_2(z)=\tau(z^3)-3\tau(z)\tau(z^2)+2\tau(z)^3$，以及

$$
P_{\rm jet}=\left.\frac{d}{d\varepsilon}P_2(g_0+\varepsilon g_1)
\right|_{\varepsilon=0}.
$$

由于 $\tau(g_0)=u$、$\tau(g_1)=d_1=-V-au$，直接 dual 展开给

$$
\frac{P_{\rm jet}}3
=(1-u)T_0+(T_0-Q)V-aP+bc\,t(4u-4+2Q).
$$

代入 $V=S+bct$ 和原 N0 的 $(1-u)T_0-QS=\lambda P$，得到

$$
\frac{P_{\rm jet}}3=(\lambda-a)P+T_0S+bc\Phi t.
$$

$w=\lambda-1-T$，故在已恢复的 E0/N0 图中普通恒等式为

$$
\boxed{P_{\rm jet}-3wP=3L_P.}
\tag{8}
$$

所以 (7) 只是将原 P-jet 误差除旧单位 3，没有增加假设。
完整原图必须保留 $L_P=0$。只有在此商中才可写

$$
T_P=-\ell-\frac{T_0S}{P}-\frac{bc\Phi}{P}t.
\tag{9}
$$

## 3. 完整 NV 的真实一次系数与常数部分

沿[完整 NV 三项原恒等式](R150-appendix-unit211-W-b0-f-zero-full-NV-three-term-identity-same-sigma-four-generator-model.md)，取

$$
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\qquad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma,\qquad
w=\lambda-1-T.
$$

定义

$$
\mathcal R=\frac{T^2+2mT\sigma-M\sigma^2}{\ell^2},\qquad
\mathcal G=\frac{-uT-(u^2-\ell^2Q)\sigma}{\ell},
$$

$$
\mathcal A=\tau(dv)=uw+\frac{TV-My\sigma}{\ell},
\quad v=(1,w,h_B,h_C).
$$

完整原 N4，而非某一最高部分，满足

$$
\frac{NV}{2}=-\mathcal RS+w\mathcal G+\frac{B_v}{\ell}\mathcal A.
\tag{10}
$$

由 $My=\ell W-uV$，

$$
\mathcal A=uw-W\sigma+\frac{A_v}{\ell}(S+bct).
$$

于是 (10) 给精确普通分解

$$
\boxed{
d_v=2\left[-\mathcal RS+w\mathcal G+
\frac{B_v}{\ell}\left(uw-W\sigma+\frac{A_vS}{\ell}\right)\right],
\qquad
c_v=\frac{2bc}{\ell^2}A_vB_v.
}
\tag{11}
$$

这里 $A_v,B_v,S,w$ 对 $(\lambda,\sigma)$ 的总次数至多 1，
$\mathcal R$ 至多 2，$\mathcal G$ 至多 1。因此

$$
\deg_{\lambda,\sigma}c_v\le2,\qquad
\deg_{\lambda,\sigma}d_v\le3.
\tag{12}
$$

这一步未用 $E_2,H$ 或 NV 本身为零，两个 NV 头只是保持在完整系数 $c_v$ 中。
当前 $bc,\ell,A_v,B_v$ 均有原单位来源，所以消 NV 时可以使用 $c_v^{-1}$。
不因此支付任何关于它的权范数，也不把另一 $\sigma$ 根的某个值当作当前同点条件。

## 4. 固定 T 与消 P-jet 的 N1 必须用原倍连接

[已刊真 N1 一次接口](R150-appendix-unit211-W-b0-f-zero-true-N1-minus-two-e-E1-linear-t-and-original-transport.md)采用 (9) 后的 $w_P=\lambda-1-T_P$。
那一表达为

$$
N_{1,P}-2eE_1=A_N+B_Nt,
$$

$$
B_N=4bc[W-x_0-\delta y_0-2e^2-\lambda\Phi].
\tag{13}
$$

现在要使 (11) 是独立 $t$ 中的一次式，必须保留固定 $T=\kappa\mu$。由 (7)、(9)，

$$
w-w_P=-\frac{L_P}{P}.
$$

原极化 N1 的谱目标项是 $-4\lambda wP$；其它 trace 项不含 $T$。
因此完整普通运输为

$$
\boxed{N_{1,\mathrm{fixed}\ T}-N_{1,P}=4\lambda L_P.}
\tag{14}
$$

不是把两种坐标中的 N1 名称直接视作同一个自由环表达。由 (14)，

$$
\widehat A_N=A_N+4\lambda g_P,\qquad
\widehat B_N=B_N+4\lambda bc\Phi,
\tag{15}
$$

故

$$
N_1-2eE_1=\widehat A_N+\widehat B_Nt
$$

在固定 T 的整个普通恢复环中成立。特别

$$
\boxed{\widehat B_N=4bc[W-x_0-\delta y_0-2e^2].}
\tag{16}
$$

为自含给出常数项，记

$$
U_{20}=\frac{V_2S^2-2uWS+\ell W^2}{M},\qquad
S_{20}=\frac{uQS^2-2\ell QWS+(2\ell-u)W^2}{M},
$$

$$
c_E=\ell T_0+8uS-2U_{20}.
$$

则

$$
\boxed{
\widehat A_N=
4\left[S_{20}-uU_{20}+aQS-SW+aeT_0-\lambda wP\right]-2e c_E.
}
\tag{17}
$$

$\widehat A_N$ 对 $\lambda$ 至多二次，$\widehat B_N$ 至多一次。
$E_1$ 本身仍为正确 dual 系数

$$
E_1=a_Et^2+b_Et+c_E,\qquad
a_E=-\frac{bc\ell Q}{2\delta},\qquad b_E=4bc(y_0+e),
\tag{18}
$$

不是 ordinary mean(row1)。

## 5. 真一次系数的已付 lambda 头，以及未知斜率的准确零曲线

从 (6) 直接算

$$
x_0+\delta y_0=\frac{QmS+(\delta\ell-m)W}{M}.
$$

因此 (16) 给完整纯权仿射式

$$
\boxed{
\delta\widehat B_N=mP\lambda+C_N,\qquad
C_N=\frac{[ue+(1-\ell)\ell Q]T_0}{2}-2e^2M.
}
\tag{19}
$$

$mP$ 是旧单位；故

$$
z_N=\frac{\delta\widehat B_N}{mP}
=\lambda+\frac{C_N}{mP}
\tag{20}
$$

为真实双向纯权仿射换元。这里 $z_N$ 只是新谱坐标，不是一个被支付的单位。
$\widehat B_N=0$ 的整个原面准确等价于
$\lambda=-C_N/(mP)$，未被删除。

相反，(13) 的消 P-jet 系数满足

$$
\delta B_N=J_N\lambda+C_N,\qquad J_N=mP-M\Phi.
\tag{21}
$$

$J_N$ 没有被当作单位。为给此未知权面明确原定义，使用 W 权参数

$$
V_{\rm bar}=uk+2,\quad e=u-1,\quad
N_w=(k+2)^2-2ek,\quad \ell=\frac{uN_w}{kV_{\rm bar}}.
$$

由完整权恒等式

$$
P=\frac{2ue^2(N_w+k+4)}{V_{\rm bar}},\qquad
\Phi=-\frac{2e^2(k+4)}{V_{\rm bar}}
$$

得到

$$
\boxed{
J_N=\frac{2e^2\ell k}{V_{\rm bar}}
       [\,e(k+4)m-u(2u-1)\,]
=\frac{2ue^2\ell}{V_{\rm bar}^2}F_N(e,k),
}
\tag{22}
$$

$$
F_N=e^2k^3+(4e^2-5e-1)k^2+
       (8e^2-16e-2)k-16e.
\tag{23}
$$

例如把 $N_w$ 代入

$$
F_N=kV_{\rm bar}[e(k+2)-1]-eN_w(k+4)
$$

即逐项得到 (23)，再用 $\ell=uN_w/(kV_{\rm bar})$ 得 (22)。
前因子全为既有纯权单位。因此整 $J_N=0$ 正是这条明确的三次 $k$ 曲线，而不是一个可以省略的“泛型例外”。

本篇不计算该曲线的 gcd、因式或点，也不支付 $F_N,C_N$。
固定 T 的 (19) 绕开了对 $J_N$ 的反演；它没有排掉 $J_N=0$。

## 6. 两个新的同点纯值关系及其普通原乘子

由 (7)、(11)，

$$
\boxed{
\mathcal R_P=c_vg_P-bc\Phi d_v
=c_vL_P-bc\Phi NV,
}
\tag{24}
$$

总次数至多 3。由 (15)–(17)，

$$
\boxed{
\mathcal R_N=c_v\widehat A_N-\widehat B_Nd_v
=c_vN_1-2e c_vE_1-\widehat B_NNV,
}
\tag{25}
$$

总次数至多 4。
(24)、(25) 是同一个 $\lambda,\sigma$ 上的完整原组合；不是把多个独立范数的根拼成同一点。全部分母在现有原单位图有来源。

若希望使用旧的消 P-jet 系数 $A_N,B_N$，正确桥是

$$
\boxed{
\mathcal R_N-4\lambda\mathcal R_P=c_vA_N-B_Nd_v.
}
\tag{26}
$$

缺少 (24) 时，不能直接用右边替代 (25)。式 (26) 精确保留先消 P-jet 与先消 NV 的区别。

也不把 $\mathcal R_P,\mathcal R_N$ 两式单独称为完整原系统。原 $E_1,E_{B,e},E_{B,o},q_2,E_2,H$ 及所有尚保留的完整 N/P 条件必须一起运输。

## 7. 所有其它原式的普通运输与双向理想等式

令 $G(t)=\sum_{j=0}^dG_jt^j$ 为任一原条件，其系数在纯值环中。定义

$$
G^\#=\sum_{j=0}^dG_jc_v^{d-j}(-d_v)^j.
\tag{27}
$$

整式差有明确 ordinary 商

$$
\boxed{
c_v^dG-G^\#=NV\,
\sum_{j=1}^dG_jc_v^{d-j}
\sum_{r=0}^{j-1}(c_vt)^{j-1-r}(-d_v)^r.
}
\tag{28}
$$

这是 $(X^j-Y^j)/(X-Y)$ 的普通多项式恒等式，不反演几何头。

例如 $E_1$ 的真实二次给

$$
E_1^\#=a_Ed_v^2-b_Ec_vd_v+c_Ec_v^2,
\tag{29}
$$

总次数至多 6。原两个 singleton 均值的相同运输也各至多 6。
将真 $N_1$ 直接按二次运输时，利用 (4) 得

$$
N_1^\#=2eE_1^\#+c_v\mathcal R_N.
\tag{30}
$$

故可用完整的新四次 $\mathcal R_N$ 保留 N1，避免把它仅记录为一个六次必要式。
原 P-jet 的一次运输正是 (24)。

在 $c_v$ 的原单位局部化中，$NV=0$ 精确给 $t=-d_v/c_v$。
设其它原条件为一个固定族 $\mathscr F$，则

$$
\mathcal R[t]/(NV,\mathscr F)
\simeq
\mathcal R/(G^\#:G\in\mathscr F)
\tag{31}
$$

并可按 (24)、(30) 用 $\mathcal R_P,\mathcal R_N$ 替代相应两项。
这是真正双向原理想运输，不是假定余式空间自由或重写合流。

若沿当前物理剩余图继续保留旧 $t$ 单位，则右边也保留 $d_v$ 的对应局部化，因为

$$
d_v=-c_vt\quad\bmod NV.
\tag{32}
$$

这个单位只在原 NV 商中来自旧 $t$；没有把 $d_v$ 在未施 NV 的裸环中无条件支付。其余旧原单位也按各自同点像运输。

特别，选择必要原族
$(L_P,E_1,E_{B,e},E_{B,o},N_1,q_2,E_2,H)$ 时，(31) 精确运输这个族。
完整物理系统如果另含 NS、PS、个别 N/P 等，须继续加入它们各自的 (27)；不能以该必要子系统的呈示宣称物理充分性。

## 8. 新后继输入的可用边界

本篇已经证明：

1. 在固定 T 且保留原 P-jet 行的图中，完整 NV 真为一次式 (11)，其一次头由两个已排原零支支付；
2. 两种 N1 表达以完整 $4\lambda L_P$ 连接；
3. 固定 T 的 N1 一次系数拥有旧单位 $\lambda$ 头 $mP/\delta$，同时整 $\widehat B_N=0$ 与 $J_N=0$ 保留；
4. 新纯值三次、四次具有显示原乘子 (24)、(25)，其它原式有统一普通返回 (28)；
5. 由 $c_v$ 原单位得到同点双向消 t，而不是从 NV 的两头乘积推断 NV 本身。

可据此事前固定一个真正新的完整 N1 与完整 NV 原输入。若在有限环境中实现，依赖 $\lambda,\sigma$ 的旧支撑仍须以正目标或完整局部化原身份处理，不能把其范数默认为纯权单位。所有新投影、因子、秩、剩余域及空性在本篇均未计算或预告。

旧 71bf、096ecf、e207、4c9f 及其它已登记冻结尾保持原样。本文不重做旧范数或改旧投影次序，也没有提出任何数学验收运行。
