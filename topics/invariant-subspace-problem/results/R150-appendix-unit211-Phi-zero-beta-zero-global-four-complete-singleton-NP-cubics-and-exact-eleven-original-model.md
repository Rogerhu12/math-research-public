# 正确 Phi / beta 零面：四个完整 singleton N/P 的全图三次与十一原准确单变量呈示

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：已证明，纯普通多项式推导，无新执行。**
四个完整 singleton N/P 误差在整个正确 beta 零图上均可替为同一点 $\zeta$ 的至多三次式。
这一加强不需要附加 $H_{\rm mix}=0$ 或几何头 $g=0$，不反演它们，也不依赖四 N/P 新源的执行结果。
原十一式因而有准确的十值单变量呈示，包含全部权头零面、重数及非约化纤维。

本篇的新内容是四个完整 N/P 的全图三次及全部十一原标签。
所用全局一次恢复 $\mathcal L+\mathfrak h\mathcal M=t+p+\mathfrak h q$ 已是先前真三均值的后果，不在此重报为新计算或新单位。

## 1. 准确原范围与完整四条件

沿[中心真实三均值](R150-appendix-unit211-Phi-zero-beta-zero-centered-true-E1-odd-mean-linear-t-and-all-head-fibers.md)的同一已付权环 $\mathcal A$，
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(s-1),\quad
\ell=L/Q,\quad m=u-\ell,\quad
bc=\frac{\delta\ell^2-m^2}{4\delta},
$$
$$
J=Q-4s^2,\quad T_0=-Q-4s,\quad P_{02}=2sL,\quad
P_\Delta=JL-2s(2u-3)T_0 .
$$
本图已经付清 $u,P_\Delta,Q+2s^2$ 及各原恢复的旧权分母。
本篇不增加 $H,g,D,t,\lambda$ 或新三次首项的逆。

原七式和新增四式按
$$
I_7=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad
I_{11}=I_7+(F_{N,e},F_{N,o},F_{P,e},F_{P,o})
\tag{1}
$$
排列。$E_1$ 是真 dual 交叉式，
$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2\tau(d)d_1 .
$$
不是普通 mean(row1)。

为固定新增条件的完整来源，设 $\rho^2=\delta$，$N_B=N_4(g_B)=N_e^0+\rho N_o^0$，
$P_B=P_2(g_B)=P_e^0+\rho P_o^0$，其中
$$
\begin{aligned}
N_4(v)={}&2\tau(dv^2)-2f\tau(v^2)-4\tau(v)\tau(dv)\\
&+4f\tau(v)^2+\tau(vDK(v)),\\
P_2(v)={}&\tau(v^3)-3\tau(v)\tau(v^2)+2\tau(v)^3 .
\end{aligned}
$$
原 $DK$、dual 乘法、$g_B=(p,r_B,0,t)$ 及其共轭 $g_C$ 均取同一点的完整 Gram。
记 $\alpha=\lambda-\frac12$、$h_B=\alpha-\rho\sigma$、$h_C=\alpha+\rho\sigma$。
四个误差明确为
$$
\begin{aligned}
F_{N,e}&=N_e^0-2\lambda P_{02}(\alpha^2+\delta\sigma^2),\\
F_{N,o}&=N_o^0+4\lambda P_{02}\alpha\sigma,\\
F_{P,e}&=P_e^0-P_{02}(\alpha^3+3\alpha\delta\sigma^2),\\
F_{P,o}&=P_o^0+P_{02}(3\alpha^2\sigma+\delta\sigma^3).
\end{aligned}
\tag{2}
$$
它们与 $N_B-2\lambda P_{02}h_B^2$、其 C 共轭以及 $P_B-P_{02}h_B^3$、其 C 共轭双向等价。
完整迹推导和同点中心恢复见[四个完整 singleton 三次](R150-appendix-unit211-Phi-zero-beta-zero-complete-singleton-NP-Hmix-four-cubics-and-exact-ten-value-model.md)；
其中已证明
$$
\deg_{(\zeta,t)}F\le3
\tag{3}
$$
对四式同时成立。没有把任一最高部分替代完整原值。

## 2. 只使用已经付清的三个均值组合

沿原中心图，写
$$
q_E=E_1/a_E=t^2+\gamma\zeta t+d_E(\zeta),
\qquad \deg_\zeta d_E\le2,
$$
$$
\mathcal L=(1-\mathfrak h\zeta)t+p(\zeta),\qquad
\mathcal M=\zeta t+q(\zeta),\qquad
\deg_\zeta p,\deg_\zeta q\le2 .
\tag{4}
$$
这些组合的原标签为
$$
q_E=E_1/a_E,\qquad
\mathcal L=(E_{B,o}+r_*E_1)/o_*,
$$
$$
\mathcal M=
-\frac{1+2r_R}{2c_R}E_1+
\frac{\ell}{2c_R}E_{B,e}+\frac m{2c_R}E_{B,o},
\tag{5}
$$
其中
$$
a_E=-\frac{bc\ell Q}{2\delta},\quad
\gamma=\frac{4\delta T_0}{u\ell Q},\quad
o_*=\frac{\ell s^2}{\delta},\quad
r_*=-\frac{m(Q+2s^2)}{4\delta^2a_E},
$$
$$
r_R=\frac{2s(2u-3)}{\ell Q},\qquad
c_R=-\frac{2bcP_\Delta}{u\ell Q}.
$$
$a_E,o_*,c_R,\ell$ 都是旧单位。因此 (5) 给三个真均值与
$q_E,\mathcal L,\mathcal M$ 的完整双向线性替换。

令
$$
H=QH_{\rm mix},\qquad
\mathsf d=2uL^2s^2,\qquad
\mathfrak h=H/\mathsf d,\qquad g=1-\mathfrak h\zeta.
$$
这里只除旧 $\mathsf d$；不倒 $H$ 或 $g$。
定义
$$
r(\zeta)=p(\zeta)+\mathfrak hq(\zeta),\qquad
\mathcal T=\mathcal L+\mathfrak h\mathcal M .
$$
准确普通身份是
$$
\boxed{\mathcal T=t+r(\zeta),\qquad \deg_\zeta r\le2.}
\tag{6}
$$
因为 $g+\mathfrak h\zeta=1$，(6) 对所有权参数均成立。
它是在整个环中给首一 t，一次头恰为 1，不是某个开图上的分式恢复。

## 3. 四个新的全图三次

对 (2) 中任一完整 F，按固定容量写
$$
F=a_3t^3+a_2(\zeta)t^2+a_1(\zeta)t+a_0(\zeta),\qquad
\deg_\zeta a_i\le3-i .
$$
其普通 $q_E$ 短除为
$$
F=\mathcal Q_Fq_E+A_F+B_Ft,
\tag{7}
$$
$$
\begin{aligned}
\mathcal Q_F&=a_3t+a_2-a_3\gamma\zeta,\\
A_F&=a_0-a_2d_E+a_3\gamma\zeta d_E,\\
B_F&=a_1-a_2\gamma\zeta+a_3\gamma^2\zeta^2-a_3d_E.
\end{aligned}
$$
所以 $\deg_\zeta A_F\le3$、$\deg_\zeta B_F\le2$。
写
$$
B_F=b_0+b_1\zeta+b_2\zeta^2=b_0+\zeta\widehat B_F,\qquad
\widehat B_F=b_1+b_2\zeta .
$$

本篇新的全图原值定义为
$$
\boxed{
S_F^{\rm all}
=A_F-b_0r-\widehat B_Fq
=A_F-b_0p-(\widehat B_F+b_0\mathfrak h)q .
}
\tag{8}
$$
由固定上界直接得到
$$
\boxed{\deg_\zeta S_F^{\rm all}\le3.}
\tag{9}
$$
$r$ 的二次系数、新三次头或 $b_0$ 为零时仍使用相同公式。

这里不是先把 $t=-r$ 直接代入完整 F 后删除高项。
完整的 ordinary 原身份是
$$
\boxed{
S_F^{\rm all}
=F-\mathcal Q_Fq_E-b_0\mathcal T-\widehat B_F\mathcal M
=F-\mathcal Q_Fq_E-b_0\mathcal L
-(\widehat B_F+b_0\mathfrak h)\mathcal M .
}
\tag{10}
$$
证明把 (4)、(6)、(7) 代入即可：t 系数严格为
$B_F-b_0-\zeta\widehat B_F=0$。
等价地，使用 $\mathcal L$ 形式时，两个
$b_0\mathfrak h\zeta t$ 恰好消去。
式 (10) 在整个普通多项式环成立，既不含 H 乘子，也不含 G 乘子。

## 4. 全部十一原标签与严格反向

按
$$
(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o},
F_{N,e},F_{N,o},F_{P,e},F_{P,o})
\tag{11}
$$
排列，令 $B_F^*=\widehat B_F+b_0\mathfrak h$。
式 (10) 的全部非零标签如下：

| 原来源 | 对 $S_F^{\rm all}$ 的乘子 |
|---|---|
| 当前完整 F | $1$ |
| $E_1$ | $-\mathcal Q_F/a_E-b_0r_*/o_*+B_F^*(1+2r_R)/(2c_R)$ |
| $E_{B,e}$ | $-\ell B_F^*/(2c_R)$ |
| $E_{B,o}$ | $-b_0/o_*-mB_F^*/(2c_R)$ |

其余七个位置为零；对应原条件仍完整保留。
所有显示分母只有已付权支持，尤其 $H$ 只出现在 $\mathfrak h=H/\mathsf d$ 的分子中。

反向直接把 (10) 移项：
$$
F=S_F^{\rm all}+\mathcal Q_Fq_E+
b_0\mathcal L+B_F^*\mathcal M .
$$
因此
$$
\boxed{(I_7,F)=(I_7,S_F^{\rm all}),}
$$
以及
$$
\boxed{
I_{11}=I_7+
(S_{N,e}^{\rm all},S_{N,o}^{\rm all},
 S_{P,e}^{\rm all},S_{P,o}^{\rm all}).
}
\tag{12}
$$
这是真正双向的原理想等式，不是只有点集上的必要范数。
保持全 11 源普通分子时，应逐个带入各自真实旧分母，并对实际乘子共同清分母；不得把未知三次头删掉再声称原返回。

## 5. 整个原图的准确十值单变量商

定义两个原均值余式
$$
C_3^{\rm all}=q-\zeta r,\qquad
C_4^{\rm all}=r^2-\gamma\zeta r+d_E .
\tag{13}
$$
它们的次数上界分别为 3、4，包含其全部降头。
普通差式是
$$
\mathcal M=C_3^{\rm all}+\zeta\mathcal T,
$$
$$
q_E=C_4^{\rm all}+\mathcal T(t-r+\gamma\zeta).
\tag{14}
$$
所以三个真均值可准确替为
$$
(\mathcal T,C_3^{\rm all},C_4^{\rm all}).
$$

当前中心图的另外四个原值
$$
E_2,\qquad a_N=N_1-2sE_1,\qquad E_3,\qquad NV
$$
均与 t 无关，$\zeta$ 次数依次至多 $2,2,3,3$。
使用 (12)、(14) 并消去首一 $\mathcal T=t+r$，得到
$$
\boxed{
\begin{aligned}
\frac{\mathcal A[\zeta,t]}{I_{11}}
\simeq
\frac{\mathcal A[\zeta]}
{(&C_4^{\rm all},C_3^{\rm all},E_2,a_N,E_3,NV,\\
  &S_{N,e}^{\rm all},S_{N,o}^{\rm all},
   S_{P,e}^{\rm all},S_{P,o}^{\rm all})}.
\end{aligned}
}
\tag{15}
$$
恢复严格为 $t=-r(\zeta)$；$\lambda$ 与其它已用规范 Gram 坐标按同一个中心图恢复。
十式统一次数上界依次为
$$
4,\ 3,\ 2,\ 2,\ 3,\ 3,\ 3,\ 3,\ 3,\ 3 .
$$

这个准确商不假设余式空间自由或重写合流，也不把某个 Fitting 支持等同原理想。
仅由列表次数不能擅自把任一首项当单位或宣称全权有限。
如果另外调用已刊原首一关系作后续普通降次，仍须保它的完整原来源及全部剩余条件。

直接把 F 代入 $t=-r$ 的粗六次与本篇新三次之间还有完整差式
$$
\boxed{
F(\zeta,-r)
=S_F^{\rm all}
+(a_2-a_3\gamma\zeta-a_3r)C_4^{\rm all}
+\widehat B_FC_3^{\rm all}.
}
\tag{16}
$$
所以高次压缩完全由真实均值原倍支付，并非截断 F 或丢弃某个 geometric head。

## 6. 与已经独立登记的 H、g 两图准确衔接

### 6.1 整 Hmix

在 H=0 时 $\mathfrak h=0$、$r=p$。
式 (8) 恰退为已经刊出的
$$
S_F^H=A_F-b_0p-\widehat B_Fq.
$$
全图差式为
$$
\boxed{S_F^{\rm all}=S_F^H-b_0\mathfrak hq.}
\tag{17}
$$
因此这次加强包含原 H 上四三次，却没有要求 H 为零。
也不沿用任何 H 源尚未返回的执行尾作为证明。

### 6.2 整几何头

[新 g 图四纯权稿](R150-appendix-unit211-Phi-zero-beta-zero-geometric-head-four-complete-singleton-NP-weight-values-and-twelve-original-identities.md)定义
$$
T_F=A_h-B_hQ_h,\qquad
P_h=p_2+\mathfrak hp_1+\mathfrak h^2p_0.
$$
对至多三次多项式 $S_F^{\rm all}=\sum_{i=0}^{3}s_i\zeta^i$，
用有限和定义其固定反齐次
$$
(S_F^{\rm all})_h=\sum_{i=0}^{3}s_i\mathfrak h^{3-i}.
$$
逐项得到
$$
\boxed{T_F=(S_F^{\rm all})_h+b_0\mathfrak hP_h.}
\tag{18}
$$
这里也没有使用 $1/\mathfrak h$；式 (18) 是普通系数身份。
因 $P_h$ 已有自己的原来源，(18) 精确解释新 g 图四条件如何来自本篇的全图四三次。
本篇不据此改动已冻结的新 g0 源，不重新构造其原始分子或任何旧六种子 gcd。

## 7. 新增原限制与未付结论

四个 $S_F^{\rm all}$ 是完整 singleton N/P 的新的原约束，(10) 给其全部标签，(12)、(15) 给严格双向全图呈示。
它们适用于整个正确 beta 权图，包括 H=0、g=0、两者的所有首项退化与全部原厚度。

本篇没有执行新的矩阵、resultant、norm、factor 或 gcd，没有预报任何新三次非零、互素或原单位。
特别，完整十一原条件仍只作为原物理系统的必要条件；若原系统还含其它谱或值约束，它们须继续保留。
全图空性及普通不变子空间问题没有由本篇 alone 得到。

旧 C37、H48、W71、ab032d 同 Q、373436 整 Hmix 以及 0b9c58 六种子/16/55 域尾均保持冻结。
后续可以直接用四个新三次和准确原标签组织真正新输入；不需要把任何旧失败目标换名或换算法。
