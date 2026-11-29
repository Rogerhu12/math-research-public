# 正确 Phi / beta 零面：整 Hmix 曲线的六个同点原值与几何头零的纯权精确商

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

本篇继续[完整中心化与全部头零曲线](R150-appendix-unit211-Phi-zero-beta-zero-centered-true-E1-odd-mean-linear-t-and-all-head-fibers.md)的新接口。
只使用已经支付的原 $P_\Delta$，把第三条真正均值也纳入同一个中心。
全局三均值能够恢复 $t$ 是已有三均值头结果的后果，本篇不将它重报为新门。

本篇新增的精确结论有两个。
在整个 $H_{\rm mix}=0$ 上，全部七原条件等价于同一 $\zeta$ 的六个多项式，
次数上界为 $4,3,2,2,3,3$。
在另一整几何头 $g=1-\mathfrak h\zeta=0$ 上，
原商同构于明确的六个纯权条件之商，$\lambda,\zeta,t$ 全部唯一恢复。
所有双向变换均给普通多项式身份，保留全部重数和头退化；没有执行新数学源。

## 1. 同一个原商与允许的系数环

保留前篇全部记号：
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,\quad
M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
J=Q-4s^2,\quad T_0=-Q-4s,\quad P_{02}=2sL,\quad
K_q=Q+2u-4,\quad v=2u-3,\quad c=K_q/(2u).
$$
仍取
$$
A=\mathbb Q[u,Q,U^{-1}],\quad
U=Q(Q-1)s(Q+4s)L(QM)(uQ-L)(3Q-2L)J,
$$
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad I_7=(F).
                                                                    \tag{1}
$$
[整均值头四次曲线的原排除](R150-appendix-unit211-Phi-zero-beta-zero-entire-mean-head-quartic-exclusion-and-length-7821.md)
已付
$$
P_\Delta=JL-2s(2u-3)T_0
=Q^2-2s^2Q+8s^2(s^2+s-1)
$$
在原商中的单位性。
连同已刊整个 $u=0$ 与 $Q+2s^2=0$ 的排除，以下可用
$$
\mathcal A=A[u^{-1},(Q+2s^2)^{-1},P_\Delta^{-1}],
\qquad
\mathcal B=\mathcal A[\zeta,t]/I_7 .                       \tag{2}
$$
这是同一七原商的系数表示，不是对裸权环的新无来源局部化。
物理 $D$ 与所有几何变量均不被反演。

中心及其准确反向恢复是
$$
f=u-\frac12-c\zeta,\quad
x_0=u-\frac12-v\zeta,\quad y_0=\frac12+\zeta,
$$
$$
x=x_0+\frac{\theta}{4\delta}t,\quad
y=y_0-\frac{u}{4\delta}t,\quad \theta=u-\ell Q,
$$
$$
\boxed{\lambda=\lambda_*-\kappa_\lambda\zeta,\quad
\lambda_*=\frac{J}{4\ell Q},\quad
\kappa_\lambda=\frac{J}{4us}.}                            \tag{3}
$$
最后一式来自原 $f=u-u/(2\ell)+(2Qm/J)\lambda$；
在 $\zeta=0$ 时 $f=u-\tfrac12$，故其 $\lambda$ 中心恰为 $\lambda_*$。
所有因子均已付，且没有选择 $\lambda$ 的某个根。

沿前篇的完整系数表，记
$$
E_1=a_Et^2+c_E\zeta t+A(\zeta),\qquad
E_{B,o}=k_ot^2+(o_*+o_1\zeta)t+B(\zeta),
$$
$$
a_E=-\frac{bc\ell Q}{2\delta},\quad
c_E=-\frac{2bcT_0}{u},\quad
o_*=\frac{\ell s^2}{\delta},\quad
r_*=-k_o/a_E.
$$
$A,B$ 均至多二次，全部系数已在前篇普通显示。
本篇继续用
$$
q_E=E_1/a_E=t^2+\gamma\zeta t+d(\zeta),\quad
\gamma=\frac{4\delta T_0}{u\ell Q},\quad d=A/a_E,
$$
$$
\mathcal L=\frac{E_{B,o}+r_*E_1}{o_*}
=g\,t+p(\zeta),\quad
g=1-\mathfrak h\zeta,\quad p=p_0+p_1\zeta+p_2\zeta^2,
$$
$$
\mathfrak h=\frac{H_{\rm mix}}{2u\ell^2Qs^2}.
                                                                    \tag{4}
$$

## 2. 第三条真均值给有完整原标签的 ζt 关系

只用已更正的真正原组合
$$
2\mathcal R+E_1-\ell E_{B,e}-mE_{B,o}=0,
$$
$$
\mathcal R=
-\frac{bc\,s v}{\delta}t^2
 +4bc(f-x_0)t-4(f-u)E,\qquad E=f-V+bct.
                                                                    \tag{5}
$$
不使用任何旧错误 compact R。
由 (3)，
$$
f-x_0=-\frac J{2u}\zeta,\qquad
E=e_0+e_1\zeta,\quad
e_0=s(\tfrac12-\ell),\quad e_1=2s\ell-u-c .
$$
所以 (5) 的全部常数多项式是
$$
R_0(\zeta)=R_0^*+R_1^*\zeta+R_2^*\zeta^2,
$$
$$
R_0^*=2e_0,\quad R_1^*=2e_1+4ce_0,\quad R_2^*=4ce_1,
$$
而
$$
\mathcal R=r_2t^2+r_1\zeta t+R_0(\zeta),\quad
r_2=-bc\,sv/\delta,\quad r_1=-2bcJ/u.
$$
令
$$
r_R=\frac{r_2}{a_E}=\frac{2sv}{\ell Q},\qquad
c_R=r_1-r_Rc_E=-\frac{2bcP_\Delta}{u\ell Q}
 \in\mathcal A^\times.
                                                                    \tag{6}
$$
最后一个等号正是 $P_\Delta=JL-2svT_0$，并非新的单位假设。

定义
$$
\boxed{
\mathcal M=\frac{\mathcal R-r_RE_1}{c_R}
=\zeta t+q(\zeta),\qquad
q(\zeta)=\frac{R_0(\zeta)-r_RA(\zeta)}{c_R}.
}                                                                   \tag{7}
$$
故 $q=q_0+q_1\zeta+q_2\zeta^2$ 的全部系数是
$$
q_i=(R_i^*-r_RA_i)/c_R,\qquad 0\le i\le2.
$$
其原标签完整且只用三均值：
$$
\boxed{
\mathcal M=
-\frac{1+2r_R}{2c_R}E_1
+\frac{\ell}{2c_R}E_{B,e}
+\frac{m}{2c_R}E_{B,o}.
}                                                                   \tag{8}
$$
从 (4)、(8) 可逐次反解 E1、EBo、EBe，因此
$$
\boxed{(E_1,E_{B,e},E_{B,o})=(q_E,\mathcal L,\mathcal M)}
                                                                    \tag{9}
$$
在整个 $\mathcal A[\zeta,t]$ 中成立。
只使用 $a_E,o_*,c_R,\ell$ 的已有逆，没有除 $g$、$\mathfrak h$ 或 $q_2$。

确实
$$
\mathcal L+\mathfrak h\mathcal M
=t+p+\mathfrak h q
$$
给全局 $t$ 恢复；这只是已付三均值头的显示版本。
下面只针对新的两条头零支记录其完整后果，不重复旧全局模型或旧执行。

## 3. 整 Hmix 零曲线：六条同一变量的原条件

令
$$
R_H=\mathcal A/(H_{\rm mix}).
$$
这个环保持前篇完整 Q 三次及其 $3s+1=0$ 二次降头，
没有把它预先当成域或既约曲线。
在该环中 $\mathfrak h=0$，
$$
\mathcal L=t+p(\zeta),\qquad \mathcal M=\zeta t+q(\zeta).
$$
定义
$$
C_3=q-\zeta p,\qquad C_4=p^2-\gamma\zeta p+d.
$$
下面是普通双向身份：
$$
C_3=\mathcal M-\zeta\mathcal L,\qquad
C_4=q_E-(t-p+\gamma\zeta)\mathcal L,
$$
$$
\mathcal M=C_3+\zeta\mathcal L,\qquad
q_E=C_4+(t-p+\gamma\zeta)\mathcal L.
                                                                    \tag{10}
$$
因此原三均值在这整个曲线上等价于
$$
(t+p,C_3,C_4),\qquad
\deg_\zeta C_3\le3,\quad \deg_\zeta C_4\le4.                \tag{11}
$$
这把前篇 $E_{B,e}(\zeta,-p)$ 的粗四次代入，换成有真实三均值来源的至多三次 $C_3$；
没有预设其三次头非零。

在整个 beta 零面，原恒等式还给
$$
a_N(\zeta)=N_1-2sE_1,\qquad \deg_\zeta a_N\le2,
$$
且它不含 $t$。
这只是既有普通身份的引用，不执行旧 E2/$a_N$ 或 C37 门。
E2、E3、完整 NV 也不含 $t$，次数分别至多 $2,3,3$。
故由 (9)–(11) 得严格同构
$$
\boxed{
\mathcal B/(H_{\rm mix})
\simeq
\frac{R_H[\zeta]}{(C_4,C_3,E_2,a_N,E_3,NV)}.
}                                                                   \tag{12}
$$
六式的统一次数上界为 $4,3,2,2,3,3$。
每条都在同一个 $\zeta$ 上，$t=-p(\zeta)$、$\lambda$ 由 (3) 唯一恢复。
所有退化首项、零多项式与非约化权分量均保留。
(12) 不预报域 gcd、有限自由性或空性。

## 4. 几何头 g=0：ζ、t 与 lambda 全部唯一恢复

现在处理整个几何头
$$
g=1-\mathfrak h\zeta=0.
$$
关系 $\mathfrak h\zeta+g=1$ 本身给 $\mathfrak h$ 的逆；
所以这条支只在取原商之后自动落入 $\mathfrak h$ 开图，
无需在进入该支前删掉一个未付权因子。
它与 $H_{\rm mix}=0$ 不相交，这是 $g=1$ 的直接代数结论。

置
$$
P_h=p_2+\mathfrak h p_1+\mathfrak h^2p_0,\qquad
Q_h=q_2+\mathfrak h q_1+\mathfrak h^2q_0,
$$
$$
\mathcal V=\mathfrak h t+Q_h .
$$
前篇已经给 $(\mathcal L,g)=(P_h,g)$。
对于 (7)，也有完整普通双向身份
$$
\begin{aligned}
\mathcal V={}&\mathfrak h^2\mathcal M
 +g\{\mathfrak h t+q_2(\mathfrak h\zeta+1)+\mathfrak h q_1\},\\
\mathcal M={}&\zeta^2\mathcal V
 +g\{\zeta t+q_0(1+\mathfrak h\zeta)+q_1\zeta\}.
\end{aligned}                                                        \tag{13}
$$
故
$$
(\mathcal M,g)=(\mathcal V,g).
$$
在这条支上，所有几何恢复准确为
$$
\boxed{
\zeta=\mathfrak h^{-1},\quad
t=-Q_h/\mathfrak h,\quad
\lambda=\frac{\mathfrak h\lambda_*-\kappa_\lambda}{\mathfrak h}.
}                                                                   \tag{14}
$$
这里只倒由 $g=0$ 自身支付的 $\mathfrak h$。
没有倒 $Q_h$、$P_h$、$t$、$\lambda$ 或物理 $D$。

## 5. qE 的纯权目标与完整普通回代

写
$$
d(\zeta)=d_0+d_1\zeta+d_2\zeta^2,\quad
D_h=d_2+\mathfrak h d_1+\mathfrak h^2d_0.
$$
在 (14) 的同点值上，原首一二次给新的纯权条件
$$
E_h=Q_h^2-\gamma Q_h+D_h.
                                                                    \tag{15}
$$
这个条件不是通过数值根代入得来的。令
$$
K_d=d_2(\mathfrak h\zeta+1)+\mathfrak h d_1 .
$$
直接展开得到普通身份
$$
\boxed{
E_h=\mathfrak h^2q_E
-\mathcal V(\mathcal V+\gamma-2Q_h)
+g\{\gamma(\mathcal V-Q_h)+K_d\}.
}                                                                   \tag{16}
$$
反方向也不需要有理函数论证：
$$
\begin{aligned}
q_E={}&\zeta^2E_h
 +(\zeta\mathcal V+gt)(t-\zeta Q_h+\gamma\zeta)\\
 &+g\{d_0(1+\mathfrak h\zeta)+d_1\zeta\}.
\end{aligned}                                                        \tag{17}
$$
因此
$$
(q_E,g,\mathcal V)=(E_h,g,\mathcal V).
$$
与 (13) 和前篇 $P_h$ 的两普通身份结合，
三原均值在整 $g=0$ 上准确等价于
$$
(g,\mathcal V,P_h,E_h).                                  \tag{18}
$$
这保留 $q_E$ 的全部双根结构，不将独立 norm 的零点拼成同根。

## 6. 四条其余原值的固定容量反齐次与七原纯权精确商

对一条不含 $t$ 的原式
$$
F(\zeta)=\sum_{i=0}^{d}f_i\zeta^i
$$
使用固定容量 $d$，即使实际降次也不改容量，定义
$$
F_h=\sum_{i=0}^{d}f_i\mathfrak h^{d-i}.
                                                                    \tag{19}
$$
有两条普通身份：
$$
F_h=\mathfrak h^dF+
 g\sum_{i=0}^{d}f_i\mathfrak h^{d-i}
     \sum_{j=0}^{i-1}(\mathfrak h\zeta)^j,
$$
$$
F=\zeta^dF_h+
 g\sum_{i=0}^{d}f_i\zeta^i
     \sum_{j=0}^{d-i-1}(\mathfrak h\zeta)^j .
                                                                    \tag{20}
$$
空和均为零。因此 $(F,g)=(F_h,g)$，没有除 $F$ 的首项。
这些身份对所有系数环基变换成立，也包括任意幂零分量。

分别对 $E_2,a_N,E_3,NV$ 使用固定容量 $2,2,3,3$，
得到四个纯权式
$$
(E_2)_h,\quad(a_N)_h,\quad(E_3)_h,\quad(NV)_h.
$$
结合 (9)、(13)、(16)–(20)，全部七原条件在几何头零支上的准确商是
$$
\boxed{
\mathcal B/(g)
\simeq
\frac{\mathcal A[\mathfrak h^{-1}]}
 {(P_h,E_h,(E_2)_h,(a_N)_h,(E_3)_h,(NV)_h)}.
}                                                                   \tag{21}
$$
同构的正向恢复就是 (14)；逆向由 (13)、(17)、(20) 的普通身份逐条给出。
该表述不是只比较点集，也不是把 Fitting 支持当成原消去理想。

(21) 中六个目标都只含原权变量，且来自同一点的原值。
将来若用它们作新的单位目标，必须保留 $\mathfrak h$ 的准确来源及全部未付纯权零曲线；
不能仅凭两个多变量多项式互素就宣称单位理想。
本篇没有展开或因式分解这些新的纯权式，也不预报其中任一项非零。

## 7. 后继可用范围

整 $H_{\rm mix}=0$ 的后继原目标可以直接使用 (12) 的六条低次同变量式，
并完整保留前篇 Q 三次与二次降头。
整 $g=0$ 的后继则可使用 (21) 的六个纯权式，全部几何恢复已经由原关系支付。

两条分支均有普通双向回代，所有次数只是上界；
未执行新投影、域运算或单位目标。
旧 C37/H48/W71、冻结同 Q Euclid、已闭 $Q+2s^2$ 曲线以及已刊全局三均值头门均未重跑。
