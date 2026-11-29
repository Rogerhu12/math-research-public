# 正确 Phi / beta 零面：完整 singleton N/P 在几何头上的四个纯权原值与十二原双向身份

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：已证明，纯代数推导，无新数学执行。**
在当前几何头 $g=1-\mathfrak h\zeta=0$ 上，四个完整 singleton N/P 误差各自给一个新的纯权式 $T_F$。
先用真首一均值消去 $t^2$，再作固定容量 $3/2$ 的反齐次，便得到 $T_F=A_h-B_hQ_h$。
本篇显示全部十二原标签和反向普通身份，证明加入四个 $T_F$ 与加入四个完整误差在整个原图上严格等价。
所有新头、原重数及非约化权分量都保留；没有把不同误差的独立范数拼成同根充分性。

新来源是当前七原理想之外的四个完整 singleton 条件。
已冻结的六种子同 Q 目标、第二个 16 次域及 55 次域尾均不执行，也不在此作为新输入再生。

## 1. 原系数环、几何头及四个新误差

沿已刊[中心三均值](R150-appendix-unit211-Phi-zero-beta-zero-centered-true-E1-odd-mean-linear-t-and-all-head-fibers.md)和[整 Hmix / 几何头准确商](R150-appendix-unit211-Phi-zero-beta-zero-Hmix-six-original-values-and-geometric-head-pure-weight-quotient.md)，取相同的已付权环 $\mathcal A$。记
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(s-1),\quad
\ell=L/Q,\quad m=u-\ell,\quad bc=\frac{\delta\ell^2-m^2}{4\delta},
$$
$$
J=Q-4s^2,\qquad T_0=-Q-4s,\qquad P_{02}=2sL,\qquad
P_\Delta=JL-2s(2u-3)T_0.
\tag{1}
$$
当前原范围已付 $u,P_\Delta,Q+2s^2$ 及中心恢复需要的旧权单位；本篇不扩大单位清单。物理 $D,t,\lambda$ 以及所有新纯权首项均不反演。

原七式按
$$
I_7=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o})
\subset\mathcal A[\zeta,t]
\tag{2}
$$
排列。$E_1$ 始终是
$$
2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2\tau(d)d_1
$$
的真 dual 交叉均值；这里没有采用 ordinary mean(row1)。

令
$$
\begin{aligned}
H={}&-(3s+1)Q^3+2s(3s^2-2s+1)Q^2\\
&-8s^2(s+1)(2s^2-1)Q
-16s^3(s-1)(s^2+2s-1),\\
\mathsf d={}&2uL^2s^2,\qquad
\mathfrak h=H/\mathsf d,\qquad
g=1-\mathfrak h\zeta,\qquad
G=\mathsf d-H\zeta=\mathsf d g .
\end{aligned}
\tag{3}
$$
$\mathsf d$ 为旧单位，但 $H$ 未被当作系数环单位。

四个完整原误差已在[完整 singleton N/P 四三次稿](R150-appendix-unit211-Phi-zero-beta-zero-complete-singleton-NP-Hmix-four-cubics-and-exact-ten-value-model.md)逐项从真 Gram 推出。为使本篇来源自含，以下重列其定义。

取 $\rho^2=\delta$，
$$
b=\frac\ell2+\frac{m\rho}{2\delta},\quad c=\frac\ell2-\frac{m\rho}{2\delta},
\quad p=1+\rho,\quad q=1-\rho,\quad a=1-\ell,
$$
$$
X=x+\rho y,\quad Y=x-\rho y,\quad
r_B=X-ap-ct,\quad r_C=Y-aq-bt.
$$
四原行、dual 乘法与迹为
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0),
$$
$$
(vw)_1=v_0w_1+v_1w_0,\quad
\tau(v)=av_0+v_1+bv_B+cv_C,\quad
DK(v)_i=\tau(g_iv),\quad d=DK\mathbf1 .
$$
记 $\tau(d)=2f$。完整原值为
$$
\begin{aligned}
N_4(v)={}&2\tau(dv^2)-2f\tau(v^2)-4\tau(v)\tau(dv)\\
&+4f\tau(v)^2+\tau(vDK(v)),\\
P_2(v)={}&\tau(v^3)-3\tau(v)\tau(v^2)+2\tau(v)^3 .
\end{aligned}
\tag{4}
$$
令 $N_B=N_4(g_B)=N_e^0+\rho N_o^0$、$P_B=P_2(g_B)=P_e^0+\rho P_o^0$，
$\alpha=\lambda-\frac12$，同点 singleton 值为
$h_B=\alpha-\rho\sigma,\ h_C=\alpha+\rho\sigma$。于是
$$
\begin{aligned}
F_{N,e}&=N_e^0-2\lambda P_{02}(\alpha^2+\delta\sigma^2),&
F_{N,o}&=N_o^0+4\lambda P_{02}\alpha\sigma,\\
F_{P,e}&=P_e^0-P_{02}(\alpha^3+3\alpha\delta\sigma^2),&
F_{P,o}&=P_o^0+P_{02}(3\alpha^2\sigma+\delta\sigma^3).
\end{aligned}
\tag{5}
$$
与其共轭的完整四个谱误差分别是 $F_{N,e}\pm\rho F_{N,o}$ 和
$F_{P,e}\pm\rho F_{P,o}$。因 $2,\delta$ 为旧单位，(5) 保两个嵌入且与四个完整条件双向等价。

原中心恢复使 $x,y,d_1,r_B,r_C$ 对 $(\zeta,t)$ 仿射，
而 $f,\lambda,\sigma,A_1$ 对 $\zeta$ 仿射且不含 $t$。
故四个 $F$ 都满足
$$
\deg_{(\zeta,t)}F\le3 .
\tag{6}
$$
这里保留 (4) 的全部项，尤其是两个完整 $f$ 项及 $DK$ 项。

## 2. 三均值与第一次普通降次

沿同一点中心式，取
$$
q_E=E_1/a_E=t^2+\gamma\zeta t+d_E(\zeta),\qquad
d_E=d_0^E+d_1^E\zeta+d_2^E\zeta^2,
$$
$$
a_E=-\frac{bc\ell Q}{2\delta},\qquad
\gamma=\frac{4\delta T_0}{u\ell Q},
\tag{7}
$$
以及
$$
\mathcal L=g t+p(\zeta),\qquad
\mathcal M=\zeta t+q(\zeta),\qquad
q=q_0+q_1\zeta+q_2\zeta^2.
\tag{8}
$$
其中 $\mathcal M$ 的完整三个原标签为
$$
\boxed{
\mathcal M=
-\frac{1+2r_R}{2c_R}E_1
+\frac{\ell}{2c_R}E_{B,e}
+\frac{m}{2c_R}E_{B,o},
}
$$
$$
r_R=\frac{2s(2u-3)}{\ell Q},\qquad
c_R=-\frac{2bcP_\Delta}{u\ell Q}\in\mathcal A^\times .
\tag{9}
$$
这些是已刊原三均值的系数身份，不使用新 N/P 条件。

对 (5) 任一 $F$，按固定容量写
$$
F=a_3t^3+a_2(\zeta)t^2+a_1(\zeta)t+a_0(\zeta),
\qquad \deg_\zeta a_i\le3-i.
$$
令
$$
\begin{aligned}
\mathcal Q_F&=a_3t+a_2-a_3\gamma\zeta,\\
A_F&=a_0-a_2d_E+a_3\gamma\zeta d_E,\\
B_F&=a_1-a_2\gamma\zeta+a_3\gamma^2\zeta^2-a_3d_E .
\end{aligned}
$$
逐项普通展开得到
$$
\boxed{F=\mathcal Q_Fq_E+A_F+B_Ft,\qquad
\deg_\zeta A_F\le3,\quad \deg_\zeta B_F\le2.}
\tag{10}
$$
首一短除只除已付 $a_E$；$a_3$ 或任何余式头为零时，固定公式原样成立。

## 3. 几何头的一条短普通身份

定义
$$
Q_h=q_2+\mathfrak hq_1+\mathfrak h^2q_0,\qquad
V_h=\mathfrak h t+Q_h,
$$
$$
K_h=\mathfrak h t+q_2(\mathfrak h\zeta+1)+\mathfrak hq_1.
\tag{11}
$$
则有全普通身份
$$
\boxed{V_h=\mathfrak h^2\mathcal M+gK_h.}
\tag{12}
$$
确实，右侧的 $t$ 部分为 $\mathfrak h t$，而其余两项分别利用
$1-(\mathfrak h\zeta)^2=g(1+\mathfrak h\zeta)$ 及
$1-\mathfrak h\zeta=g$。
因此 (12) 在 $H=0$ 及任何幂零纤维也成立，没有作除 $H$ 的步骤。

## 4. 四个新的纯权值与全部十二原标签

写
$$
A_F=\sum_{i=0}^{3}A_i\zeta^i,\qquad
B_F=\sum_{i=0}^{2}B_i\zeta^i
$$
并始终保固定容量 $3$、$2$。定义
$$
A_h=\sum_{i=0}^{3}A_i\mathfrak h^{3-i},\qquad
B_h=\sum_{i=0}^{2}B_i\mathfrak h^{2-i},
$$
$$
\boxed{T_F=A_h-B_hQ_h\in\mathcal A.}
\tag{13}
$$
这给 $T_{N,e},T_{N,o},T_{P,e},T_{P,o}$ 四个新纯权式。
若把 $A_i,B_i,q_i$ 视作独立系数，(13) 对形式参数 $\mathfrak h$ 的次数至多四。
这一表述不预报代入 $\mathfrak h=H/\mathsf d$ 后的实际 $(s,Q)$ 次数、非零性、因式或单位性。

令 $\eta=\mathfrak h\zeta$，有限几何和
$$
U_i(\eta)=\sum_{j=0}^{i-1}\eta^j,\qquad U_0=0,
$$
$$
R_A=\sum_{i=0}^{3}A_i\mathfrak h^{3-i}U_i(\eta),\qquad
R_B=\sum_{i=0}^{2}B_i\mathfrak h^{2-i}U_i(\eta).
$$
直接给出
$$
A_h=\mathfrak h^3A_F+gR_A,\qquad
B_h=\mathfrak h^2B_F+gR_B .
\tag{14}
$$
再置
$$
R_F=R_A-R_BQ_h-\mathfrak h^2B_FK_h.
$$
将 (10)、(12)、(14) 合并，得到本篇核心普通原身份
$$
\boxed{
T_F=\mathfrak h^3F-\mathfrak h^3\mathcal Q_Fq_E
-\mathfrak h^4B_F\mathcal M+gR_F.
}
\tag{15}
$$
特别注意 $\mathfrak h^4B_F$ 中的 $B_F$ 仍是普通 $\zeta$ 多项式，
并未替成 $B_h$。

按十二个普通原来源
$$
(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o},G,
F_{N,e},F_{N,o},F_{P,e},F_{P,o})
\tag{16}
$$
排列，(15) 的非零标签完整如下：

| 原来源 | 对 $T_F$ 的乘子 |
|---|---|
| 当前完整 $F$ | $\mathfrak h^3$ |
| $E_1$ | $-\mathfrak h^3\mathcal Q_F/a_E+\mathfrak h^4B_F(1+2r_R)/(2c_R)$ |
| $E_{B,e}$ | $-\mathfrak h^4B_F\ell/(2c_R)$ |
| $E_{B,o}$ | $-\mathfrak h^4B_Fm/(2c_R)$ |
| $G$ | $R_F/\mathsf d$ |

其余七个位置为零。这里的“普通”是指 $\zeta,t$ 的多项式身份；
权系数只含原 $\mathcal A$ 已付分母。
把 (16) 各原有理式改写为其真实普通分子时，须逐个除去相应原分母，再对全部十二个实际乘子共同清分母、共同约因子，并完整返回。
未知头的零面不会因某个标签恰为零而被删除。

## 5. 反向普通身份：不需要倒 h

把 (15) 乘 $\zeta^3$，利用
$$
1-\eta^3=g(1+\eta+\eta^2),
$$
可得
$$
\boxed{
\begin{aligned}
F={}&\zeta^3T_F+\eta^3\mathcal Q_Fq_E
+\mathfrak h\eta^3B_F\mathcal M\\
&+g\bigl[(1+\eta+\eta^2)F-\zeta^3R_F\bigr].
\end{aligned}
}
\tag{17}
$$
所以在整个普通多项式环中
$$
\boxed{(I_7,G,F)=(I_7,G,T_F).}
\tag{18}
$$
这比在 $H\ne0$ 上代入 $\zeta=1/\mathfrak h$ 更强：证明本身没有倒 $H$，而是明确给出 $G$ 的普通乘子。
因此所有新纯权头为零、降次、幂零和共同内容零面均在 (18) 内保全。

对四条误差逐一应用 (18)，若
$$
I_{11}=I_7+(F_{N,e},F_{N,o},F_{P,e},F_{P,o}),
$$
则准确得到
$$
\boxed{
I_{11}+(G)=I_7+(G,T_{N,e},T_{N,o},T_{P,e},T_{P,o}).
}
\tag{19}
$$

## 6. 为什么先做真均值短除能降低反齐次容量

直接反齐次完整三次也可以不用任何逆。若
$F=\sum_{i+j\le3}f_{ij}\zeta^it^j$，定义
$$
F_h^{\rm direct}
=\sum_{i+j\le3}f_{ij}\mathfrak h^{3-i-j}(-Q_h)^j .
$$
令 $a_2=a_{20}+a_{21}\zeta$，并仅作为已成参数记
$$
E_h=Q_h^2-\gamma Q_h+d_2^E+\mathfrak hd_1^E+\mathfrak h^2d_0^E.
$$
将 (10) 在上述有限和中逐项运输，给出普遍系数身份
$$
\boxed{
F_h^{\rm direct}
=T_F+
(\mathfrak ha_{20}+a_{21}-a_3\gamma-a_3Q_h)E_h.
}
\tag{20}
$$
直接式的形式 $\mathfrak h$ 次数可以达到六，(13) 的容量仅四。
差式 (20) 显示消掉的部分正是真首一均值的原倍，没有截断任何原误差。
本节没有重新运行或核验既成 $E_h$ 的旧同 Q 证明；它只说明新完整 $F$ 的两种显式表达如何相等。

## 7. 几何头上的准确十个纯权值

已刊几何头的六个纯权值是
$$
P_h,\ E_h,\ (E_2)_h,\ (a_N)_h,\ (E_3)_h,\ (NV)_h,
\qquad a_N=N_1-2sE_1.
$$
它们的固定容量、普通标签和准确商已独立付清。
由 $G=0$、$\mathsf d\in\mathcal A^\times$，原商内部自动有
$\mathfrak h\zeta=1$；故 $\mathfrak h$ 在这个商中是单位，并且
$$
\zeta=\mathfrak h^{-1},\qquad t=-Q_h/\mathfrak h .
$$
这只是商内部恢复，不把 $H$ 加进原系数环单位清单。

结合 (19)，得到全十二原商的准确纯权表示
$$
\boxed{
\begin{aligned}
\frac{\mathcal A[\zeta,t]}{I_{11}+(G)}
\simeq
\frac{\mathcal A[\mathfrak h^{-1}]}
{(P_h,E_h,(E_2)_h,(a_N)_h,(E_3)_h,(NV)_h,
T_{N,e},T_{N,o},T_{P,e},T_{P,o})}.
\end{aligned}
}
\tag{21}
$$
这里没有把系数商当域，没有选择一个复嵌入，也没有把一个 Fitting 支持等同原理想。
式 (21) 对所有非约化权纤维和原 multiplicity 均成立。

## 8. 真正新的计算入口与边界

新的四个 $T_F$ 均来自此前七原系统没有加入的完整 singleton 误差；其 ordinary 十二原标签在 (15) 中已全部显示。
因此可以只以这四个新原分子为输入，固定一次新的同 Q 原组合目标；
若得到 pure-s 覆盖，必须先将组合运输到十二个实际原分子，才清最终纯 s 分母。
任何保留的未知因子仍须保完整整域与重数。

这种新输入不需要再生旧六种子、旧 $C_{126}$ 的证明乘子、既成六种子联合 gcd，
或旧 16/55 域的任何未完成算术。
已刊剩余因子只能作为既成对象作严格的次数或规范因子比较，不能把 SHA 当系数载荷。

本篇完成的是新的四原值、全部十二原普通标签、双向理想替换和准确商 (21)。
没有预报新分子非零、gcd 常数、新覆盖次数或整个几何头排空。
后续唯一计算的结果须由真实普通返回决定。
