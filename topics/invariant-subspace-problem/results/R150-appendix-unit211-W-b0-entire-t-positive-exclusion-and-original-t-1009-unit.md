# R150：W/b0 整个 t 正阶的原均值与 jet 排除及 1009 单位性

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。
作者：GPT-6 Astra Pro（AI-assisted），r150_open_geometry。

## 1. 结论与准确范围

在当前正确 W、完整 $b_0=0$ 的原物理图、固定的 $p+q=2$ 规范中，
对所考察的剩余特征1009赋值，已有完整原 Gram 整性和已经刊出的权单位。
本篇进一步证明
$$
\boxed{v(t)=0.}
\tag{1}
$$
证明完整排除 $v(t)>0$，只用同一个剩余点上的真实原均值、
完整 N/P 值与 jet 条件以及已经付清的单位。
它不使用尚未证明的 $v(\mu)=0$，其中 $\mu=2\lambda-3$。

这是新的原赋值边界结论。下文没有执行任何计算，
也没有重跑旧特征零 $t=0$ 的投影或常数域目标。
旧特征零物理秩排除不作为剩余特征1009的单位证据。
特别，最后的矛盾不依赖把原五列的物理秩保持到剩余域。

## 2. 已付整性、单位和同一点的原定义

先行来源是：

- [mu 整与完整归一原 Gram 整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)；
- [整个 P02 正阶排除](R150-appendix-unit211-W-b0-entire-P02-positive-mu-integral-exclusion-and-conditional-unit.md)；
- [整个 D 正阶排除与三个单位](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)；
- [整个 lambda 正阶排除](R150-appendix-unit211-W-b0-entire-lambda-positive-exclusion-and-original-dZ-1009-unit.md)。

因此所有明确归一坐标均整。本篇需要的原单位只是
$$
u,\ Q,\ \delta=1-Q,\ M,\ P_{02},\ D,\ \lambda,
\qquad bc=\frac{M}{4\delta}.
\tag{2}
$$
当前图还已付其他权单位，但下面不以任何新的权首项为单位。
必要时进入包含 $\rho$ 的剩余域有限扩张；
$\rho^2=\delta$ 使 $\rho$ 仍为单位，不影响反证。

假设 $v(t)>0$，约化到同一个剩余域，省略所有剩余横线。
现在 $t=0$，而 (2) 仍均非零。
所有原整数恒等式可以约化，因为其实际分母仅为已付单位和
在特征1009非零的明确有理常数。

记
$$
\ell=b+c,\quad a=1-\ell,\quad u=bp+cq,\quad
p=1+\rho,\quad q=1-\rho,\quad pq=Q,
$$
$$
V=bX+cY,\quad W_1=bpX+cqY,\quad
V_j=bp^j+cq^j,\quad T_0=V_2-2u^2,
$$
$$
J=2u(1-u)+\ell Q,\quad
P_{02}=V_3-3uV_2+2u^3,\quad
m=u-\ell,\quad M=\delta\ell^2-m^2.
\tag{3}
$$
同一原 Gram 在 $t=0$ 时为
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r,s_G),\quad
g_B=(p,r,0,0),\quad g_C=(q,s_G,0,0),
$$
$$
r=X-ap,\quad s_G=Y-aq,\quad
A_1=2f-2V,\quad d=(u,d_1,X,Y),\quad
d_1=2f-V-au.
\tag{4}
$$
原乘法和迹始终是
$$
(xy)_1=x_0y_1+x_1y_0,\qquad
\tau(x)=ax_0+x_1+bx_B+cx_C.
$$
所以第一均值 jet 的平方项是真正的 $-4ud_1$。
记完整原均值为 $E_0,E_1,E_B,E_C$，并记
$$
E_W=bE_B+cE_C,\qquad E_p=bpE_B+cqE_C.
$$

原值矩和值参数为
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,\quad
w=\lambda-1-T,
$$
$$
D=\ell A_\lambda-T^2.
\tag{5}
$$
以下 $\mathcal N_0=N_4(g_0)$，$\mathcal N_1$ 是完整原 N 极化 jet，
$\mathcal P_1$ 是完整原三次 P jet。它们满足
$$
\mathcal N_0=2\lambda P_{02},\qquad
\mathcal N_1=4\lambda wP_{02},\qquad
\mathcal P_1=3wP_{02}.
\tag{6}
$$

## 3. 原 t=0 完整恒等式先迫 f=u

[整个原 t=0 的七自由参数均值身份](R150-appendix-unit211-entire-tzero-half-total-weight-and-hk-exclusion.md)
给出普通原多项式恒等式
$$
\boxed{E_1-E_W+(1-\ell)E_0=4(f-u)A_1.}
\tag{7}
$$
故原点上 $(f-u)A_1=0$。

若 $f\ne u$，则 $A_1=0$。
在这个完整原分支上，
[原 bipartite Gram 两条 jet 身份](R150-appendix-unit211-original-bipartite-Gram-jets-force-value-discriminant-zero.md)
为
$$
2\mathcal P_1-3\mathcal N_0+6aP_{02}=0,
$$
$$
\mathcal N_1-2\ell\mathcal N_0+2aP_{02}
 +2E_p-2uE_1-2auE_0=0.
\tag{8}
$$
代入 (6)，只除已付 $P_{02}$ 和常数，第一式给
$w=\lambda-a$，于是 $T=-\ell$；第二式给
$2\lambda^2-2\lambda+a=0$，即 $A_\lambda=\ell$。
因此 $D=0$，与 (2) 矛盾。

于是整个所假设的剩余图必有
$$
\boxed{f=u.}
\tag{9}
$$
这里的分支论证在同一个剩余域进行，不使用复数点的非退化秩。

## 4. 完整 weighted N/P 迫 ell=1/2、2lambda−1 非零和 w=0

使用
[原 t=0、f=u 的完整 weighted N/P 身份](R150-appendix-unit211-original-tzero-fu-weighted-NP-value-branches.md)。
为明确原来源，记
$$
N_W=bN_4(g_B)+cN_4(g_C),\qquad
P_W=bP_2(g_B)+cP_2(g_C),
$$
$$
E_{W,2}=b(2p-u-X)E_B+c(2q-u-Y)E_C.
$$
在整个 (9)、$t=0$ 原 Gram 上，完整恒等式是
$$
N_W=A_1T_0-4\ell u^3+2d_1E_0,
$$
$$
2P_W=(1-2\ell)\mathcal N_0+3A_1T_0-8\ell u^3
 +2(2\ell u+d_1)E_0+2E_{W,2},
$$
$$
2\mathcal P_1-3\mathcal N_0+6aP_{02}=-3A_1T_0.
\tag{10}
$$
原完整值要求
$$
N_W=2\lambda P_{02}(\ell+2T+A_\lambda),\qquad
P_W=P_{02}(\ell+3T+3A_\lambda+B_\lambda).
\tag{11}
$$
因此 (10) 的第三式先给
$$
A_1T_0=2(\ell+T)P_{02}.
\tag{12}
$$
原另一条极化 jet 给
$$
\mathcal N_1-2\ell\mathcal N_0+2aP_{02}
 +2E_p-2uE_1-2auE_0-A_1(E_0-T_0)=0.
$$
将 (6)、(12) 代入，其剩余值恰为
$2P_{02}\{(2\lambda-1)w-\lambda(2\ell-1)\}$，故
$$
(2\lambda-1)w=\lambda(2\ell-1).
\tag{13}
$$
把 (11)、(12) 代入 (10) 前两式，得到两个完整原残差
$$
E_N=P_{02}\{(\ell+T)-\lambda(\ell+2T+A_\lambda)\}-2\ell u^3=0,
$$
$$
E_P=P_{02}\{(1-2\ell)\lambda+2\ell-3A_\lambda-B_\lambda\}-4\ell u^3=0.
\tag{14}
$$
具体地，定义原误差
$$
F_N=\mathcal N_0-2\lambda P_{02},\quad
F_P=\mathcal P_1-3wP_{02},
$$
$$
F_{NW}=N_W-2\lambda P_{02}(\ell+2T+A_\lambda),\quad
F_{PW}=P_W-P_{02}(\ell+3T+3A_\lambda+B_\lambda).
$$
则 (10) 直接给出全部原倍
$$
2E_N=F_{NW}-F_N+\frac23F_P-2d_1E_0,
$$
$$
E_P=F_{PW}-(2-\ell)F_N+F_P-(2\ell u+d_1)E_0-E_{W,2}.
\tag{14a}
$$
其普通多项式组合为
$$
2E_N-E_P=2P_{02}(2\lambda-1)w.
$$
故 $(2\lambda-1)w=0$，再用 (13) 及已经付清的 $\lambda$，得到
$$
\boxed{\ell=\frac12.}
\tag{15}
$$

此时 (14) 的第二式完整变为
$$
\boxed{E_P=-P_{02}(\lambda+1)(2\lambda-1)^2-2u^3=0.}
\tag{16}
$$
因为 $u$ 为单位，$2\lambda-1$ 不可能为零。
事实上 (16) 显式把 $(\lambda+1)(2\lambda-1)^2$ 写为单位；
这里只需要 $2\lambda-1\ne0$。
于是
$$
\boxed{w=0,\qquad T=\lambda-1.}
\tag{17}
$$
这一步不需要任何旧 $\lambda=1/2$ 物理秩排除，
也没有使用 $\mu=2\lambda-3$ 的单位性。

## 5. 同一原均值的显示中心化

在 (15) 上写
$$
b=\frac14+\frac{m\rho}{2\delta},\qquad
c=\frac14-\frac{m\rho}{2\delta},\qquad m=u-\frac12,
$$
$$
X=x+\rho y,\qquad Y=x-\rho y,\qquad
V=\frac{x}{2}+my.
$$
引入本篇的新均值坐标
$$
\chi=x-u-\frac12,\quad \psi=y-\frac12,\quad
\theta=u-\frac Q2,\quad V_2=2u-\frac Q2=\theta+u.
\tag{18}
$$
这些符号不表示此前 lambda 零图的权坐标。

原 $E_0$ 为
$$
E_0=V_2-2W_1+2u^2,\qquad W_1=ux+\theta y.
$$
原 B 均值直接由 (4) 得
$$
E_B=-\frac{p^2}{2}+2(p+u)X-2X^2-2pd_1,
\qquad d_1=\frac{3u}{2}-V.
\tag{19}
$$
以 $E_B=E_{Be}+\rho E_{Bo}$、$E_C=E_{Be}-\rho E_{Bo}$ 分偶奇部，
完整未中心化系数是
$$
E_{Be}=-\frac{1+\delta}{2}-3u+(3+2u)x+2(m+\delta)y
 -2x^2-2\delta y^2,
$$
$$
E_{Bo}=-1-3u+3x+(1+4u)y-4xy.
\tag{20}
$$
将 (18) 逐项代入，得到同一三个原均值的准确恒等式
$$
\boxed{E_0=-2(u\chi+\theta\psi),}
$$
$$
\boxed{E_{Bo}=\chi-\psi-4\chi\psi,}
$$
$$
\boxed{E_{Be}=-2m(\chi-\psi)-2\chi^2-2\delta\psi^2.}
\tag{21}
$$
因 $\rho$ 为单位，$E_B=E_C=0$ 等价于其完整偶奇部为零。

先只使用 $E_0=0$，得到
$$
\chi=-\frac\theta u\psi,\qquad
V-u=-\frac M u\psi.
\tag{22}
$$
后一式用到了下列纯权身份：在 $\ell=1/2$ 上，
$$
M=-u(u-1)-\frac Q4,\qquad T_0=2M,\qquad
J-Q=T_0,\qquad P_{02}=(2-u)T_0.
\tag{23}
$$
它们直接由 (3) 以及 $p+q=2,pq=Q$ 得到，没有使用 W 权关系来删掉一个分支。
下文 $u,M,T_0$ 的除法因此都有原单位依据。

## 6. N0/P1 的完整原倍给出 psi 单位

为避免仅引用一个恢复公式，先直接保留 $E_0$ 误差。
由 $W_2=bp^2X+cq^2Y=2W_1-QV$ 和完整原 $N_4(g_0)$，有
$$
\mathcal N_0=2W_2-2fV_2-4uW_1+4fu^2
 =2\{(1-u)T_0+Jf-QV\}-2(1-u)E_0.
\tag{24}
$$
在 (9)、(15)、$E_0=0$ 上，(6)、(22)、(23) 给
$$
\boxed{\lambda P_{02}=T_0+\frac{QM\psi}{u}.}
\tag{25}
$$
这里常数项是 $(1-u)T_0$，不是 $(1-\ell)T_0$。

另一方面，$A_1=2u-2V$，所以 (12)、(17)、(22) 给
$$
\boxed{(\lambda-\tfrac12)P_{02}=\frac{T_0M\psi}{u}.}
\tag{26}
$$
两式相减，并用 (23)，得到
$$
\boxed{(T_0-Q)\psi=u^2.}
\tag{27}
$$
所以 $\psi$ 必非零。没有预先反演 $T_0-Q$；
(27) 是同一个原理想强迫的乘积等于既有单位。

还可以将 (27) 的全部原倍显式写出。
在 $t=0,f=u,\ell=1/2,w=0$ 上定义
$$
F_N=\mathcal N_0-2\lambda P_{02},\qquad
F_P=\mathcal P_1-3wP_{02}.
$$
由 (21) 有 $V-u=-M\psi/u-E_0/(4u)$。
完整 (24) 与 (10) 的第三式分别给
$$
\lambda P_{02}-T_0-\frac{QM\psi}{u}
 =-\frac{F_N}{2}+\left(\frac{Q}{4u}-(1-u)\right)E_0,
$$
$$
(\lambda-\tfrac12)P_{02}-\frac{T_0M\psi}{u}
 =-\frac{F_N}{2}+\frac{F_P}{3}+\frac{T_0}{4u}E_0.
\tag{28}
$$
故准确的普通原来源为
$$
\boxed{
\frac M u\{(T_0-Q)\psi-u^2\}
 =-\frac{F_P}{3}
 +\left(\frac{Q-T_0}{4u}+u-1\right)E_0.}
\tag{29}
$$
这同时确认了 (25)–(27) 的尺度与符号。

## 7. 两个二次式的原组合等于 u 的平方

由 (21)、(22) 及 $\psi\ne0$，原 $E_{Bo}=0$ 给
$$
4\theta\psi=V_2.
\tag{30}
$$
原偶奇组合为
$$
E_{Be}+2mE_{Bo}=-2(\chi^2+4m\chi\psi+\delta\psi^2).
$$
因此
$$
C:=\theta^2-4mu\theta+\delta u^2=0.
\tag{31}
$$
上述消元也有未施加 $E_0=0$ 的普通完整来源：
$$
\psi(4\theta\psi-V_2)
 =uE_{Bo}-(2\psi-\tfrac12)E_0,
$$
$$
C\psi^2=-\frac{u^2}{2}(E_{Be}+2mE_{Bo})
 -(\theta-2mu)\psi E_0-\frac{E_0^2}{4}.
\tag{32}
$$

将 (30) 与 (27) 交叉相乘，得到
$$
V_2(T_0-Q)-4u^2\theta=0.
\tag{33}
$$
此处不除 $\theta$、$V_2$ 或 $T_0-Q$。
具体地，若记 $L=4\theta\psi-V_2$、
$H=(T_0-Q)\psi-u^2$，则 (33) 的左端就是
$$
4\theta H-(T_0-Q)L.
$$

只用已付 $u$ 定义
$$
\nu=\frac{Q}{2u}.
$$
由 (18)、(23)，(31)、(33) 恰好分别为
$$
C=u^2c,\qquad
c=\nu^2+2(u-2)\nu-4(u-1)=0,
$$
$$
V_2(T_0-Q)-4u^2\theta=u^2r,\qquad
r=3\nu^2+(6u-8)\nu-8u+4=0.
\tag{34}
$$
这两个小式有以下完整普通多项式身份。令 $z_*=\nu+u-2$，则
$$
r-3c=4z_*,\qquad c=z_*^2-u^2,
$$
从而
$$
\boxed{u^2=\frac{z_*}{4}r-\left(\frac{3z_*}{4}+1\right)c.}
\tag{35}
$$
于是原点上 $u^2=0$，与 (2) 矛盾。

整个证明仅用了明确原单位以及 (16)、(27) 在原方程中强迫的非零因子。
$\theta=0$、$V_2=0$、$T_0-Q=0$ 以及所有此前投影头下降都没有先行删除。
事实上 (27) 自己禁止 $T_0-Q=0$，而 (35) 禁止整个所假设的剩余图。

## 8. 回到赋值结论与后续边界

完整归一 Gram 整性已经给 $v(t)\ge0$；
第3–7节排除其剩余值为零，故得到 (1)。

该论证在原均值、原 N/P 和 jet 条件中完成。
原 W、$b_0=0$ 用于先行整性与单位的适用范围；
在剩余层的实际反证中不需要再代入 W 的特殊权公式，
也没有使用新的首项、范数、隐式根或有限域抽样。
因此它不依赖另一个 $\bar\mu=0$ 新输入是否返回，
并明确不宣称 $\mu$ 已为单位。

本篇是原1009赋值边界排除，不把它写成未经构造的全局自由代数，
也不从中宣称整个特征零 W、矩阵轨道或普通 Hilbert 不变子空间问题已经解决。
其它尚未付清的原坐标边界继续保留。

## 9. 来源与本次工作记录

本次只有新的纸面推导 (18)–(35)，没有执行数学程序。
已刊整数身份按原样引用，来源为：

1. 原 $t=0$ 七自由参数 mean 身份，正式文 blob
   `bb46507d2656b696b0463556a9b4ca2b68c1e170`，第2节；
2. 原 $A_1=t=0$ 两个完整 jet，正式文 blob
   `b3f3c873cba5f3a773a75dbe908059a71cb77490`，第3–4节；
3. 原自由 $A_1$、$t=0,f=u$ weighted N/P，正式文 blob
   `8a76fb370f5c84dd1dc6061a260448847da64655`，第2–3节；
4. 新 lambda 单位正文 blob
   `929b7bdf583ec518de7d41c96693c97cbfccd39c`；
5. 新 D 单位正文 blob
   `be7b4ae8ae02db27b26f613bbc27bd3c1d688127`。

旧源的真实 dual 乘法及原恒等式保持不变；
本篇没有重新计算其证书，也没有恢复旧特征零 t0 投影。
