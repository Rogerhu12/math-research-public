# 首次输入：W / b0 / f0 / Bv0 的完整 NV 首一 mu 二次与三组固定原伴随

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。

## 1. 新目标、唯一源码与执行边界

本次只处理当前 1009 原剩余图的 $f=0,\ B_v=0$ 附加部分。
新来源是完整原 NV 给出的首一 $\mu^2$，以及同一个 mu 上的原 $q_2,E_2,H$。
事前固定三个新三阶首列伴随：
$$
(\mathcal N_2,Q_B,R_H),\qquad
(\mathcal N_2,Q_B,E_{\sigma,0}),\qquad
(\mathcal N_2,R_H,E_{\sigma,0}).
$$
每个目标都含完整 NV 的 $\mathcal N_2$，并合回四个完整普通原条件，
所有实际原分母一起返回后才登记必要纯权式。

唯一源文件：
2026-11-29-unit211-W-b0-f-positive-Bv-zero-full-NV-monic-mu-two-three-original-adjugates-mod1009-8542.py。

源码 15282 字节，git blob
155b60d201a690ad404914deb6335bf9ba683161，
SHA256
135f84593c40809d0b13abaeb8771df1b03d8ed16b51e81ef8a18212a48ef6d9。

自含、零数学文件依赖，固定 $\mathbf F_{1009}$。
仅用标准库和 python-flint 0.9.0。
绝对 120 秒、1 GiB address-space 在 flint 导入前设定；外层 135 秒。
整个源没有内层计时重置、换素数、目标换序或重试。

准备时只做源码文本构造、完整静读、字节/hash 和 AST 解析；
未导入或执行该数学源。AST 返回 173 个顶层语句仅是语法元数据。

本源不计算任何权投影、因式、同域 gcd 或有限域饱和，
不再生旧 $q_\lambda$，不运行 F104 的四列/伴随，也不生成旧 71bf、096ecf
或 A1 的任一冻结目标。三项完成即结束；不依据所得次数另选投影。
若以后需要新的投影，它不是本次隐含的可追加尾部。

## 2. 纯纸来源与新的原权图

本输入直接引用已成纯证
[整 Bv0 的 J 单位与 f0 的 NV 首一二次](../results/R150-appendix-unit211-W-b0-Bv-zero-J-unit-and-f-zero-full-NV-monic-mu-two.md)，
blob 0a81586056b6cc0fc987c7aca09377419edabdd4。
该文先仅用原 $q_2,E_2,H$ 和 W 权恒等式排整个 $B_v=J=0$，
再构造新 NV 二次。其常数矛盾是
$P(94/27)=-174014/2187\equiv248\pmod{1009}$。
本源不复算这个排除或那一常数；只使用其已证的条件图单位。

为减小新权定义，直接取全 W 的双向 $(u,\xi)$ 图：
$$
e=u-1,\quad s=2u-1,\quad
B_w=s-\xi,\quad C_w=u\xi-s,\quad
N_w=(2-\xi)B_w+C_w,
$$
$$
k=2B_w/C_w,\qquad Q=ek,\qquad V_b=uk+2,\qquad
\ell=uN_w/B_w,\qquad m=u-\ell,
$$
$$
\delta=1-Q,\qquad M=\delta\ell^2-m^2,\qquad bc=M/(4\delta).
                                                               \tag{1}
$$
这里 $\xi=\ell/\kappa-2$，不是先前 mu 极点图中附带额外方程的参数。
尤其不设 $\kappa=(4-\xi^2)/6$。

准确的原逆式为
$$
C_w=\frac{2e(2u-1)}{V_b},\qquad
B_w=\frac{kC_w}{2}=\frac{Q(2u-1)}{V_b},\qquad
\xi=\frac{(2u-1)(k+2)}{V_b}.
$$
所以 $B_w,C_w,\xi$ 都是旧单位。
令
$$
\begin{gathered}
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\\
\Phi=T_0+4u-4+Q,\quad
P_{02}=(2-3u)V_2-Qu+2u^3,\quad
\kappa=\ell/(\xi+2),\quad c_J=2-\xi .
\end{gathered}
$$
本次直接返回
$$
\ell=\frac{u((k+2)^2-2ek)}{kV_b},\quad
\kappa=\frac{uQ\ell}{A_*},\quad
m=\frac{u\xi(u-\xi)}{B_w},\quad c_J=\frac{J}{uQ}.
$$
因此 $N_w,u-\xi,\xi+2$ 也由现有旧单位支付。
仅 $c_J$ 的支付来自明示的整个 Bv0 原值图，不能迁回整个 W。

允许的实际清分母支撑为上述双向图单位以及
$$
u,e,k,V_b,Q,\delta,\ell,M,m,k+2,Q-2,\Phi,k+4,
T_0,A_*,J-Q,2u-1,P_{02},c_J .
$$
源码逐个将这些有理 atom 的分母返回基础支撑，再对每个实际行/标签分母检查。
不使用 $G_{36}$、未知二次头、$D,\sigma,\mu$ 的逆。

## 3. 同点 f0 / Bv0 恢复和完整四原值

在普通 $\mathcal A[\mu]$ 中取
$$
\lambda=(\mu+3)/2,\qquad T=\kappa\mu,\qquad
\sigma=\frac{\kappa\xi}{2m}\mu .
$$
由此原
$$
B_v=\frac{\ell(3-2\lambda)+2T+2m\sigma}{\ell}
$$
恒等为零。除 $2m$ 以外没有新的几何头逆。
f0 的已成 N0/Pjet/b0 恢复为
$$
S=\frac{(1-u)T_0-P_{02}\lambda}{Q},\quad
H_0=T_0-2\kappa Q,\quad
L_0=P_{02}\ell+\kappa[2(1-u)T_0-3P_{02}],
$$
$$
t=-\frac{H_0S+L_0}{bc\Phi},\quad V=S+bct,\quad W_1=T_0/2,
$$
$$
x=\frac{(u-\ell Q)V-mW_1}{M},\quad
y=\frac{\ell W_1-uV}{M},\quad A_1=-2S.                       \tag{2}
$$
完整 N0 常数是 $(1-u)T_0$。

在 $\rho^2=\delta$ 中定义
$$
b=\ell/2+m\rho/(2\delta),\quad
c=\ell/2-m\rho/(2\delta),\quad
p=1+\rho,\quad q=1-\rho,\quad X=x+\rho y,\quad Y=x-\rho y.
$$
令 $a=1-\ell$，真正四行是
$$
(0,0,p,q),\quad (0,A_1,X-ap-ct,Y-aq-bt),\quad
(p,X-ap-ct,0,t),\quad(q,Y-aq-bt,t,0).
$$
使用真 dual 乘法及迹
$\tau(v)=av_0+v_1+bv_B+cv_C$。
本源不构造旧三均值头矩阵或 $q_\lambda$。

取
$$
h_B=1+(T+m\sigma)/\ell-\rho\sigma,\qquad
h_C=1+(T+m\sigma)/\ell+\rho\sigma,\qquad
w=\lambda-1-T,\qquad v=(1,w,h_B,h_C).
$$
直接返回 $\tau(v)=\lambda$，再从原定义构造
$$
\begin{aligned}
E_2&=b(h_B-1)^2+c(h_C-1)^2-(2\lambda^2-2\lambda+1),\\
E_{3,c}&=b(h_B-1)^3+c(h_C-1)^3-(4\lambda^3-6\lambda^2+3\lambda-1).
\end{aligned}
$$
令
$$
A=2\lambda^2-2\lambda+1,\quad B=4\lambda^3-6\lambda^2+3\lambda-1,
\quad D=\ell A-T^2,\quad K=\ell^2B-3\ell TA+2T^3.
$$
本次完整返回
$$
E_2=(M\sigma^2-D)/\ell,\qquad
H=K-2mD\sigma=\ell(2m\sigma+3T)E_2-\ell^2E_{3,c}.            \tag{3}
$$

令 $d=DK(1,0,1,1)$、$F_2=\tau(d)$。完整 NV 为
$$
N_V=2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
       +2F_2\tau(v)^2+\tau(vDKv).                            \tag{4}
$$
两个 F2 项保留，然后按同点 $F_2=0$ 消去。
源从真实四行计算 (4)，而不把一条已知 norm 或三次余式当作原 NV。
在 Bv0 上再完整返回
$$
N_V=2(-R_vS+wG_v),\qquad
R_v=(T^2+2mT\sigma-M\sigma^2)/\ell^2,\quad
G_v=[-uT-(u^2-\ell^2Q)\sigma]/\ell .                        \tag{5}
$$

最后 $q_2$ 按原完整 $a_\Delta$ 定义构造：
$$
C_*=A_*m^2+J\delta\ell^2,\quad
a_\Delta=M\ell^2Q(3-4\lambda)+MA_*T^2+
2MuQ(3-2\lambda)\ell T+DC_*,\quad q_2=2a_\Delta/\ell.
$$
当前已施加 b0，故另返回
$$
q_2/(2uQ\ell)=4\delta D-(M/\kappa)A-(M/u)(2\mu+3).          \tag{6}
$$
原必要性及和 $E_\Delta,E_2$ 的单位对角运输引用既刊六四五原文；
没有计算 R6。

固定四原来源顺序为
$$
\mathbf F=(q_2,E_2,H,N_V).                                  \tag{7}
$$
它们是完整原系统的必要子系统，不是物理充分性条件。
所有 rho 共轭和普通 mu 等式都在取任何系数矩阵之前返回。

## 4. 四个新二次与完整四原标签

置
$$
a_\kappa=2\kappa-1,\quad C_r=u^2-\ell^2Q,\quad
\mathcal C=2mu+C_r\xi .
$$
新输入多项式为
$$
Q_B=c_J(a_\kappa\mu^2-4\mu-5)+(2\ell/u)(2\mu+3),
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
 (1+M\xi^2/(4m^2))-\frac12\right]\mu^2-2\mu-\frac52.
$$
本次在普通 mu 多项式层实际返回以下四源标签：
$$
Q_B=-q_2/(uQM)-8m^2E_2/M,\qquad
F_3=2H/(\ell\kappa),\qquad
N_3=2mS E_2-m\ell N_V,
$$
$$
R_H=(c_JF_3-\mu Q_B)/(\xi+2),\qquad
\mathcal N_2=2uc_JN_3-u(2mS-\kappa\mathcal C)Q_B,\qquad
E_{\sigma,0}=E_2 .                                         \tag{8}
$$
这些是完整原身份，不需要任意新头单位。

准确二次头
$$
d_V=[\mu^2]\mathcal N_2=4m\ell P_{02}/Q
$$
是旧单位。因此本源还返回
$$
q_V=\mathcal N_2/d_V=\mu^2+v_1\mu+v_0
$$
及其四个实际原乘子。
这是一条新的完整 NV 首一来源；源没有重做旧均值 qlambda 的构造或核。

四个新行固定为
$$
(\mathcal N_2,Q_B,R_H,E_{\sigma,0}),\qquad \deg_\mu\le2.
$$
所有降头保留。$q_V$ 的二元完整模型在纯稿中已经证明；
本次只取下面三个预定必要标量，不展开完整模理想或声称三个标量相容充分。

## 5. 行尺度、三个预定伴随及四原终端

对 (7) 的每个实际有理原式 $F_i$ 取完整分母 $d_i$，
并逐式返回 $N_i=d_iF_i$ 的普通多项式身份。
每条新二次 $P_j=\sum_i\Omega_{ji}F_i$ 同时清除
它三个系数及四个 $\Omega_{ji}/d_i$ 的分母，得到
$$
s_jP_j=\sum_iT_{ji}N_i .
$$
所有 $d_i,s_j$ 必须由第 2 节明列的已付支撑全部支付并乘回。
只看三系数整性、不检查实际标签分母，不能算通过本阶段。

对每组固定三个行，以 $(1,\mu,\mu^2)$ 三个系数为列向量，
组成 $3\times3$ 矩阵 $C$。固定计算 $\operatorname{adj}(C)e_0$，
返回全部三个坐标 $C\beta=(\det C)e_0$。
三组依序且仅为：

1. N2/QB/RH；
2. N2/QB/E_sigma；
3. N2/RH/E_sigma。

每组随即把实际行标签合并，返回
$$
P_{\rm raw}=\sum_{i=0}^3\Omega_iN_i
$$
的完整普通 mu 多项式身份。随后只取该目标与全部四个实际乘子的
全部系数的共同内容 g，逐系数精除并再次返回
$$
P_{\rm prim}=\sum_i\omega_iN_i
            =\sum_i(\omega_id_i)F_i .
$$
所以 g 零面也有新的完整原组合，不通过除原方程删面。

最后只剥已付的纯权支撑并返回
$P_{\rm prim}=U P_{\rm paid}$，其中 U 已由实际乘回证明为本图单位。
若 $P_{\rm paid}$ 非零常数，才可据这次完整四原返回排本命名图；
若非恒定，则只登记必要纯权式，其整个零集保留。
目标全零时不替换行、不更换 pair。

裸三坐标伴随记录先于普通四原终端；只有后者完成才登记完整原必要式。
若遇预算边界，只按最后完整 checkpoint 记实际范围，不补未输出结果。

## 6. 范围限制

本次是整个 Bv0 的四个同点值条件；完整 NV 及原二三矩保持同一 sigma，
并未把多个 norm 的根拼为同一根。
只有该附加图的 J 单位被使用；整个 W 的 J 或 mu 单位不因此支付。

本源只构造新三目标与所需原定义。
不读取或重算 F104 的大系数、旧已成 determinant、旧因式或任何旧域，
也不执行新的投影/因式尾。
无新结果在唯一实际运行之前预记；源码本身尚未执行。
