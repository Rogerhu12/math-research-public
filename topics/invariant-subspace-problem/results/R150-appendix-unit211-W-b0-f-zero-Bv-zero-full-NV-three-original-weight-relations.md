# W / b0 / f0 / Bv0：完整 NV 首一二次与三条同点原权关系

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。  
范围：当前 W / b0 的 1009 整剩余图，附加 $f=0$ 与 $B_v=0$。本篇记录已经完成的唯一首次计算。

## 1. 已得结论及其准确范围

在下述已付权系数环 $\mathcal A$ 中，四个完整同点原条件
$$
\mathbf F=(q_2,E_2,H,N_V)
$$
实际给出三个非零纯权必要多项式
$$
C_{14},\quad C_{17},\quad C_{20}\in\mathbf F_{1009}[u,\xi].
$$
它们在 $\mathcal A[\mu]$ 中分别有完整原组合
$$
C_d=\Omega_{d,0}q_2+\Omega_{d,1}E_2+
     \Omega_{d,2}H+\Omega_{d,3}N_V,\qquad d=14,17,20,          \tag{1}
$$
所有实际乘子的分母仅含本命名图已付的纯权单位。式 (1) 包含完整原 NV，二、三矩与 NV 始终在同一个 $\sigma$ 上。

同时，新的完整 NV 组合 $\mathcal N_2$ 的头为
$$
[\mu^2]\mathcal N_2=\frac{4m\ell P_{02}}{Q}\in\mathcal A^\times .
                                                               \tag{2}
$$
所以本次实际返回了首一二次 $q_V=\mathcal N_2/[\mu^2]\mathcal N_2$ 及其四原来源。

三个 $C_d$ 的准确资料如下。总次数的下标只是本次实际次数，不表示因子、平方自由部分或最小消元式。

| 固定三行 | 归一必要式 | $\deg_u,\deg_\xi$ | 总次数 | 非零项数 | 规范字节数 |
|---|---|---:|---:|---:|---:|
| $\mathcal N_2,Q_B,R_H$ | $C_{14}$ | $8,11$ | 14 | 88 | 1055 |
| $\mathcal N_2,Q_B,E_{\sigma,0}$ | $C_{17}$ | $11,13$ | 17 | 129 | 1575 |
| $\mathcal N_2,R_H,E_{\sigma,0}$ | $C_{20}$ | $12,15$ | 20 | 172 | 2121 |

因此当前原点的权像包含在三式的共同零集中。**本次没有计算投影、因式分解或三式的 gcd，也没有证明此共同零集有限或为空。** 三组实际记录均明确未排除整个命名图。所有未付权零面及几何头降次都保留。

$J$ 的单位性仅来自[整 Bv0 的原值证明](R150-appendix-unit211-W-b0-Bv-zero-J-unit-and-f-zero-full-NV-monic-mu-two.md)，不是整个 W 的新单位结论。本次不使用整个 W 的 $\mu$ 单位、$G_{36}$ 的模单位或任何未付头。

## 2. 双向权图及允许分母

取
$$
\begin{gathered}
e=u-1,\quad s=2u-1,\quad
B_w=s-\xi,\quad C_w=u\xi-s,\quad
N_w=(2-\xi)B_w+C_w,\\
k=\frac{2B_w}{C_w},\quad Q=ek,\quad V_b=uk+2,\quad
\ell=\frac{uN_w}{B_w},\quad m=u-\ell,\quad
\delta=1-Q,\quad M=\delta\ell^2-m^2,\quad bc=\frac M{4\delta}.
\end{gathered}                                                 \tag{3}
$$
这里的 $\xi=\ell/\kappa-2$ 是当前全 W 的双向权坐标。它不附带已闭 $\mu$ 极点图的额外方程。

源码完整返回了七条新输入身份，包含
$$
C_w=\frac{2e(2u-1)}{V_b},\qquad
B_w=\frac{kC_w}{2}=\frac{Q(2u-1)}{V_b},\qquad
\xi=\frac{(2u-1)(k+2)}{V_b},                                  \tag{4}
$$
以及
$$
\ell=\frac{u((k+2)^2-2ek)}{kV_b},\quad
\kappa=\frac{\ell}{\xi+2}=\frac{uQ\ell}{A_*},\quad
m=\frac{u\xi(u-\xi)}{B_w},\quad c_J=2-\xi=\frac{J}{uQ}.         \tag{5}
$$
沿用原定义
$$
\begin{gathered}
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\\
\Phi=T_0+4u-4+Q,\qquad
P_{02}=(2-3u)V_2-Qu+2u^3 .
\end{gathered}
$$

令 $\mathcal A$ 为 $\mathbf F_{1009}[u,\xi]$ 在实际出现的已付支撑处局部化所得环。支撑包括
$$
u,e,2u-1,B_w,C_w,\xi,\xi+2,u-\xi,N_w,c_J
$$
及旧权单位
$$
k,V_b,Q,\delta,\ell,M,m,k+2,Q-2,\Phi,k+4,T_0,A_*,J-Q,P_{02}.
$$
式 (4)–(5) 支付新坐标形式中的分母；$c_J$ 则仅在当前 Bv0 原图由前置定理支付。源码先返回这些有理 atom 的分母支撑，再检查每个实际原式、行系数与四原乘子所需的分母。

计算从未反演 $D,\sigma,\mu$，也未反演任何未付的二次头或某个三阶行列式。没有把裸 $J=0$ 权面无条件删除：它是在当前原值商中已有完整排除后才局部化。

## 3. 同一点恢复与真正四原值

在普通多项式环 $\mathcal A[\mu]$ 中设
$$
\lambda=\frac{\mu+3}{2},\qquad
T=\kappa\mu,\qquad
\sigma=\frac{\kappa\xi}{2m}\mu .
$$
于是
$$
B_v=\frac{\ell(3-2\lambda)+2T+2m\sigma}{\ell}=0.               \tag{6}
$$
在 $f=0$ 图，完整 N0 / Pjet / b0 恢复是
$$
\begin{gathered}
S=\frac{(1-u)T_0-P_{02}\lambda}{Q},\quad
H_0=T_0-2\kappa Q,\quad
L_0=P_{02}\ell+\kappa[2(1-u)T_0-3P_{02}],\\
t=-\frac{H_0S+L_0}{bc\Phi},\quad V=S+bct,\quad W_1=T_0/2,\\
x=\frac{(u-\ell Q)V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M},\qquad A_1=-2S.
\end{gathered}                                                 \tag{7}
$$
这里 N0 的常数严格是 $(1-u)T_0$。

在整个二次代数 $\rho^2=\delta$ 中取
$$
b=\frac\ell2+\frac{m\rho}{2\delta},\quad
c=\frac\ell2-\frac{m\rho}{2\delta},\quad
p=1+\rho,\quad q=1-\rho,\quad X=x+\rho y,\quad Y=x-\rho y.
$$
令 $a=1-\ell$，原四行是
$$
(0,0,p,q),\quad (0,A_1,X-ap-ct,Y-aq-bt),\quad
(p,X-ap-ct,0,t),\quad(q,Y-aq-bt,t,0).
$$
采用真正 dual 乘法
$$
(vw)_1=v_0w_1+v_1w_0,\qquad
\tau(v)=av_0+v_1+bv_B+cv_C .
$$
设 $DK$ 为这些四行给出的原算子，$d=DK(1,0,1,1)$，$F_2=\tau(d)$。本次从这些定义直接返回 $F_2=0$，未使用旧错误 compact 平方。

取
$$
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\quad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma,\quad
w=\lambda-1-T,\quad v=(1,w,h_B,h_C).
$$
原迹 $\tau(v)=\lambda$ 也已完整返回。记
$$
\begin{gathered}
A=2\lambda^2-2\lambda+1,\quad
B=4\lambda^3-6\lambda^2+3\lambda-1,\\
D=\ell A-T^2,\qquad K=\ell^2B-3\ell TA+2T^3,\\
E_2=b(h_B-1)^2+c(h_C-1)^2-A,\\
E_{3,c}=b(h_B-1)^3+c(h_C-1)^3-B .
\end{gathered}
$$
实际的普通 $\mu$ 身份为
$$
E_2=\frac{M\sigma^2-D}{\ell},\qquad
H=K-2mD\sigma=\ell(2m\sigma+3T)E_2-\ell^2E_{3,c}.             \tag{8}
$$
这里用于运输二、三矩的是旧单位对角系数；不要求含 $\sigma$ 的非对角系数为单位。

完整 NV 由真原式
$$
N_V=2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
       +2F_2\tau(v)^2+\tau(vDKv)                             \tag{9}
$$
构造，两个 $F_2$ 项均保留后才使用同点 $F_2=0$。在当前 Bv0 上实际返回
$$
N_V=2(-R_vS+wG_v),\quad
R_v=\frac{T^2+2mT\sigma-M\sigma^2}{\ell^2},\quad
G_v=\frac{-uT-(u^2-\ell^2Q)\sigma}{\ell}.                    \tag{10}
$$

最后按照[原六、四、五值接口](R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)的完整定义取
$$
\begin{gathered}
C_*=A_*m^2+J\delta\ell^2,\\
a_\Delta=M\ell^2Q(3-4\lambda)+MA_*T^2+
2MuQ(3-2\lambda)\ell T+DC_*,\qquad q_2=2a_\Delta/\ell .
\end{gathered}
$$
由于本图已经施加 b0，本次另外返回
$$
\frac{q_2}{2uQ\ell}=4\delta D-\frac M\kappa A-\frac Mu(2\mu+3).
                                                               \tag{11}
$$
这没有计算 R6，也没有把四原必要子系统当成完整物理充分条件。

## 4. 四个二次及完整原标签

令
$$
a_\kappa=2\kappa-1,\qquad C_r=u^2-\ell^2Q,\qquad
\mathcal C=2mu+C_r\xi .
$$
新的四行由下列显示式定义：
$$
Q_B=c_J(a_\kappa\mu^2-4\mu-5)+\frac{2\ell}{u}(2\mu+3),
$$
$$
F_3=a_\kappa\mu^3+2\xi\mu^2+(7\xi+9)\mu+7(\xi+2),
$$
$$
R_H=2(c_J-2\kappa/u)\mu^2+(7c_J-6\kappa/u)\mu+7c_J,
$$
$$
N_3=m(a_\kappa\mu^2-4\mu-5)S+\kappa\mu w\mathcal C,
$$
$$
\mathcal N_2=-4m\ell(2\mu+3)S+
\kappa\mathcal C[-uc_J(3\mu+5)+2\ell(2\mu+3)],
$$
$$
E_{\sigma,0}=
\left[\frac{\kappa^2}{\ell}
 \left(1+\frac{M\xi^2}{4m^2}\right)-\frac12\right]\mu^2
 -2\mu-\frac52 .                                             \tag{12}
$$
完整四原标签实际逐式返回为
$$
\begin{gathered}
Q_B=-\frac{q_2}{uQM}-\frac{8m^2}{M}E_2,\qquad
F_3=\frac{2H}{\ell\kappa},\qquad
N_3=2mS E_2-m\ell N_V,\\
R_H=\frac{c_JF_3-\mu Q_B}{\xi+2},\qquad
\mathcal N_2=2uc_JN_3-u(2mS-\kappa\mathcal C)Q_B,\qquad
E_{\sigma,0}=E_2 .
\end{gathered}                                                 \tag{13}
$$
所有四行均为 $\mu$ 二次，式 (2) 的头及 $q_V$ 的完整原标签也已返回。由此固定权纤维在先取 $q_V$ 后属于二维二次环境；进一步加原方程只取商。这不是全权有限性证明，也不把该环境称为原商自由秩二。

式 (13) 只给必要原组合。本次没有以 $R_H$ 无条件替代原三次 $F_3$ 来宣称整个裸权环上的等价；所用 $c_J$ 局部化范围始终是已有原证明的 Bv0 图。

## 5. 三个伴随为什么给完整原必要关系

对四个 $F_i$ 的实际有理系数取共同分母 $d_i$，构造
$$
N_i=d_iF_i\in\mathbf F_{1009}[u,\xi,\mu].
$$
每一新行 $P_j=\sum_i\omega_{ji}F_i$ 同时清三个系数以及全部
$\omega_{ji}/d_i$ 的分母，得到
$$
s_jP_j=\sum_iT_{ji}N_i .                                     \tag{14}
$$
$d_i,s_j$ 都已逐式乘回并证明只含第 2 节支撑。不能仅由行系数整性代替实际标签的分母返回。

以 $(1,\mu,\mu^2)$ 为系数顺序，将预定三行作为 $3\times3$ 矩阵的三个列。三组依次固定为
$$
(\mathcal N_2,Q_B,R_H),\quad
(\mathcal N_2,Q_B,E_{\sigma,0}),\quad
(\mathcal N_2,R_H,E_{\sigma,0}).
$$
每组都返回
$$
C\operatorname{adj}(C)e_0=(\det C)e_0
$$
的全部三个坐标；没有反演 $\det C$ 或任何一行的头。随后将 (14) 的实际标签合并，先返回普通多项式身份
$$
P_{\rm raw}=\sum_i\Omega_iN_i .
$$
只对这个目标及全部四个实际乘子的全部系数取共同内容 $g$。精除并再次完整返回
$$
P_{\rm prim}=\sum_i\omega_iN_i
            =\sum_i(\omega_id_i)F_i .                         \tag{15}
$$
因此 $g=0$ 没有被删掉：式 (15) 是已经返回的新的普通原身份，不是只在 $g\ne0$ 上读原身份。

最后完整返回 $P_{\rm prim}=U C_d$，其中 $U$ 仅由旧单位支撑构成。于是 (15) 在 $\mathcal A[\mu]$ 中给式 (1)。这一步只反演已经支付的 $U$，不会支付新的必要权式本身。

三个阶段的实际规模为：

| 目标 | 裸伴随目标 $(\deg_u,\deg_\xi;\mathrm{total};\mathrm{terms})$ | 全四乘子共同内容 | 普通四原目标 $P_{\rm prim}$ | 剥出的已付 $U$ |
|---|---|---|---|---|
| N2/QB/RH | $(36,40;58;941)$ | $(17,17;27;174)$ | $(19,23;31;335)$ | $(11,12;17;95)$ |
| N2/QB/E_sigma | $(30,33;47;675)$ | $(9,10;15;60)$ | $(21,23;32;364)$ | $(10,10;15;72)$ |
| N2/RH/E_sigma | $(32,37;52;834)$ | $(9,10;15;60)$ | $(23,27;37;486)$ | $(11,12;17;95)$ |

实际剥除按原顺序的 gcd 层记录为：

| 目标 | $u$ | $e$ | $B_w$ | $\xi+2$ | $u-\xi$ | $N_w$ | $M$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| N2/QB/RH | 3 | 1 | 1 | 2 | 1 | 2 | 1 |
| N2/QB/E_sigma | 3 | 1 | 1 | 2 | 1 | 1 | 1 |
| N2/RH/E_sigma | 3 | 1 | 1 | 2 | 1 | 2 | 1 |

这些是逐标签 gcd 的层数，不是对整 atom 的完整幂分解声明。每次除法都返回余零和乘回；最后还返回 $U C_d=P_{\rm prim}$。

第二组的 $H$ 最终乘子确实为零；另两组的四个最终乘子均非零。日志仍按全部四原返回，未因某个零乘子省略共同内容的正确范围。

## 6. 唯一实际执行、指纹与返回范围

[冻结输入](../notes/2026-11-29-unit211-W-b0-f-positive-Bv-zero-full-NV-monic-mu-two-three-original-adjugates-mod1009-8542-input.md)与[原样源码](../notes/2026-11-29-unit211-W-b0-f-positive-Bv-zero-full-NV-monic-mu-two-three-original-adjugates-mod1009-8542.py)在执行前固定。源码 blob 为
155b60d201a690ad404914deb6335bf9ba683161，
15282 字节，SHA256
135f84593c40809d0b13abaeb8771df1b03d8ed16b51e81ef8a18212a48ef6d9。

本次为本地 Linux terminal Python 唯一首次执行，**不是 Actions run**：

| 项 | 实际值 |
|---|---|
| 发布/执行读取提交 | 2f665847a5295c02bce13c042601ca177c21920a |
| UTC 开始 | 2026-11-29 01:52:49.106430 |
| UTC 完成 | 2026-11-29 01:52:50.006415 |
| 驱动用时 | 0.899957263001852 秒 |
| 最后数学记录 | 0.7683831309986999 秒 |
| 最大 child RSS | 27416 KiB |
| 源退出 | 0 |
| 源调用次数 | 1 |
| 预算 | 120 秒 / 1 GiB；外层 135 秒 |
| Python / python-flint | 3.12.14 / 0.9.0 |
| 数学记录 | 9 条；无未解析 stdout，stderr 为空 |

stdout 14424 字节，SHA256
3799b46aa4d37097aa268d6a7b9fec8bcd44890f989144b168945c5788fcd6dd。
完整驱动回执 23375 字节，SHA256
dfcb535e77b2c85cae050411d1af9ed2eb5c04eebab902851043df3e0bdf937e。
本篇写作时逐条读完全部九记录，并只读核对已有源码和 stdout 字节；没有执行数学源第二次。

三条归一必要式使用按双变量指数排序、Fp 系数为整数的规范 JSON 指纹：

| 必要式 | SHA256 |
|---|---|
| $C_{14}$ | 1d804daf709c32e5acbbede85ebd14758b42219811eb395e4abd934ac3cc9aa1 |
| $C_{17}$ | 61b45525a1f2536f36dbce918625d05b8e58943818de1b6edcfd84d0c8d2a6ce |
| $C_{20}$ | 63d137633076dfdd73b54f30d7dcbf48a95a8fd5f19d0ec611c79cae40ccb575 |

完整原终端分别在 0.6724634880010854、
0.709745178999583、
0.7571315579989459 秒返回。最后统计包括：
12720 次 Fp 双变量精除乘回、2602 次常数逆返回、
7 条新权输入身份、53 次普通 mu 多项式返回、2 次 rho 双坐标返回；
四新原行和四行分母全部完成，九个伴随坐标、
三次未约消四原返回、三次 primitive 四原返回、三次实际原分母返回全部完成。
这些计数是来源与终端检查统计，不是解的个数或理想长度。

[紧凑实际回执](../notes/2026-11-29-unit211-W-b0-f-positive-Bv-zero-full-NV-monic-mu-two-three-original-adjugates-mod1009-8542-execution-summary.json)
仅保存身份、时间、小 profiles 与精确范围，不保存三式的完整可重算系数。

## 7. 此后仍保留的范围

本次的三个目标全部成功完成，没有隐藏的未返投影尾部。它们只是新的必要纯权关系：每个 $C_d=0$ 的整个未付零集都留下，三者是否有共同曲线或剩余点尚未判定。

所有证明都在当前 $f=0,B_v=0$ 命名图及所列旧单位上成立。它们不支付整个 W 的 $J,\mu,f$ 或 $G_{36}$，不排 $B_v\ne0$ 图，不把三个不同 norm 的根拼成同一点，也不从有限域必要关系直接宣称特征零全 W 为空。任何后续真正新原输入应另行固定；本源没有可继续的因式、投影或常数域执行任务。
