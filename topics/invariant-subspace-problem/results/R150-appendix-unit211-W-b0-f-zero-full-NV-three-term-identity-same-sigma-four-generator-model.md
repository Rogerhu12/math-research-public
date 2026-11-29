# W / b0 / f=0：完整 NV 的三项原恒等式、同 sigma 自由四元环境与值头零面的三次输入

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。

## 1. 结论和新输入范围

在当前 W / b0 的整个 $f=0$ 剩余图中，完整原
$NV=N_4(1,w,h_B,h_C)$ 有以下紧凑恒等式：
$$
\boxed{\quad
\frac{NV}{2}=-\mathcal R\,S+w\,\mathcal G+
\mathcal B_v\,\mathcal A_v .
\quad}                                                       \tag{1}
$$
这里 $S=V-bct$，所有量在第 2 节同点定义。(1) 不要求 $E_2=E_3=0$，
没有 $D,\mu,\mathcal B_v$ 或未知头的逆。

既成原均值的首一 $\lambda^2$ 与原二矩的首一 $\sigma^2$
顺次给真正自由四元环境。将完整 NV 保持在同一个 $\sigma$ 上，
可以把三均值、原 $\Delta$、原二三矩和完整 NV 作为七个原必要条件，
在这个环境中得到精确的 $4\times28$ 原列呈示。
这七个条件不包括全部原 N/P，因此没有物理充分性声明。

此外，在附加的 $\mathcal B_v=0$ 图，旧 $\sigma$ 单位强迫 $\mu$ 为单位，
而完整 NV 在原二矩理想中降为一个明确的 $\mu$ 三次条件。
这个条件只属于该附加图；整个 $\mathcal B_v=0$ 与其互补均须保留。
没有因此支付整个 W 的 $\mu$ 单位。

本篇纯纸面，不执行源、不计算新 minor、投影、gcd 或因式。
旧 71bf 和 096ecf 的全部未返回尾继续冻结。
完整 NV 是 096ecf 的五原输入没有包含的新原条件；
本篇不是将其两个旧 norm 换坐标重跑。

## 2. 同点原符号与 sigma 的准确方向

沿
[原 f=0 首一二次环境](R150-appendix-unit211-W-b0-f-zero-original-mean-unit-quadratic-head-and-monic-two-environment.md)
和
[全原值纯 lambda,T 表示](R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)，
使用全部既有纯权单位及
$$
m=u-\ell,\quad\delta=1-Q,\quad M=\delta\ell^2-m^2=4bc\delta,
\quad \rho^2=\delta,
$$
$$
b=\ell/2+m\rho/(2\delta),\quad c=\ell/2-m\rho/(2\delta),
\quad p=1+\rho,\quad q=1-\rho.
$$
固定 sigma 的原方向为
$$
h_B=1+\frac{T+m\sigma}{\ell}-\rho\sigma,\qquad
h_C=1+\frac{T+m\sigma}{\ell}+\rho\sigma.                        \tag{2}
$$
于是 $bh_B+ch_C=\ell+T$。令
$$
w=\lambda-1-T,\quad v=(1,w,h_B,h_C),\quad
S=V-bct,\quad X=x+\rho y,\quad Y=x-\rho y .
$$
在当前 f=0 图，
$$
A_1=-2S,\quad W_1=bpX+cqY=T_0/2,\quad
V=bX+cY=\ell x+my .
$$
$b_0=0$ 的恢复仍是
$$
\mu=2\lambda-3,\qquad T=\kappa\mu,\qquad
\kappa=\frac{uQ\ell}{A_*},
$$
$$
S=\frac{(1-u)T_0-P_{02}\lambda}{Q},\qquad
t=-\frac{(T_0-2\kappa Q)S+
P_{02}\ell+\kappa\{2(1-u)T_0-3P_{02}\}}{bc\Phi},               \tag{3}
$$
以及 $V=S+bct$ 和既有 $x,y$ 恢复。
(2) 的 sigma 符号是完整 $Z_1$ 负号和 $H=K-2mD\sigma$ 的同一方向；
不能把共轭标签或相反 sigma 的短式混用。

定义
$$
\mathcal R=(1-h_B)(1-h_C),\quad
\mathcal B_v=h_B+h_C+1-2\lambda,
$$
$$
\mathcal G=bp(1-h_C)+cq(1-h_B),\qquad
\mathcal A_v=\tau(dv).
$$
直接展开给出不含 rho 的同点式
$$
\mathcal R=\frac{T^2+2mT\sigma-M\sigma^2}{\ell^2},\qquad
\mathcal B_v=\frac{\ell(3-2\lambda)+2T+2m\sigma}{\ell},
$$
$$
\mathcal G=\frac{-uT-(u^2-\ell^2Q)\sigma}{\ell},\qquad
\mathcal A_v=uw+\frac{TV-My\sigma}{\ell}.                     \tag{4}
$$
因此 (1) 只有旧纯权分母，保留 $\sigma$ 的全部二次结构。

## 3. 完整原 N4 的逐项推导

令 $a=1-\ell$。真正 dual Gram 的四行是
$$
g_0=(0,0,p,q),\quad
g_1=(0,A_1,X-ap-ct,Y-aq-bt),
$$
$$
g_B=(p,X-ap-ct,0,t),\quad
g_C=(q,Y-aq-bt,t,0).
$$
dual 乘法第二坐标是 $v_0w_1+v_1w_0$，
原迹为 $\tau(z)=az_0+z_1+bz_B+cz_C$。
于是
$$
d=DK(1,0,1,1)=(u,-V-au,X,Y),\qquad F_2=\tau(d)=0,
\qquad \tau(v)=\lambda .
$$
记
$$
V_h=bXh_B+cYh_C,\quad
V_{h^2}=bXh_B^2+cYh_C^2,\quad
W_h=bp h_B+cq h_C.
$$
由真乘法直接有
$$
\tau(dv)=uw-V+V_h,\qquad
\tau(dv^2)=2uw-V+V_{h^2},                                  \tag{5}
$$
$$
\tau(vDKv)=A_1+2wW_h+2V_h+2bct(h_Bh_C-h_B-h_C).             \tag{6}
$$
例如 (6) 中两条 singleton 的交叉项各贡献一次 $bcth_Bh_C$；
它们不能替换成单个均值或某个最高部分。

完整原定义在 $F_2=0$ 时为
$$
NV=2\tau(dv^2)-4\lambda\tau(dv)+\tau(vDKv).
$$
代入 (5)、(6) 和 $A_1=-2V+2bct$，得到
$$
\frac{NV}{2}
=2uw(1-\lambda)+(2\lambda-2)V
+V_{h^2}+(1-2\lambda)V_h+wW_h+bc\,t\,\mathcal R.             \tag{7}
$$
普通恒等式
$$
V_{h^2}=(h_B+h_C)V_h-h_Bh_CV
$$
以及
$$
\mathcal G=u(1-h_B-h_C)+W_h,\qquad
\mathcal A_v=uw-V+V_h
$$
使 (7) 精确化为 (1)。
整个推导未用 $E_2,E_3,NV$ 为零，也未作任何 sigma 范数或点集提升。

把 (4) 展开，(1) 还逐项给
$$
\ell^2 NV=Z_0+Mz_1\sigma+Mz_2\sigma^2,                       \tag{8}
$$
$$
Z_0=2\ell uw\{\ell(3-2\lambda)+T\}
 +2TV\{\ell(3-2\lambda)+T\}+2bc\,t\,T^2,
$$
$$
z_1=-2\{\ell(3-2\lambda)+2T\}y-2\ell w+mTt/\delta,\qquad
z_2=2(\ell x-my-bct).
$$
这是已刊完整三系数在实际 $f=0$ 的精确形式；
没有把全图的 f 常数项当作任意物理解 f=0。
本篇确实处于原 f=0 附加图，因而该代入合法。

在 $T=\kappa\mu$ 后，$3-2\lambda=-\mu$，所以
$$
Z_0=2\ell uw(\kappa-\ell)\mu
 +2V\kappa(\kappa-\ell)\mu^2+2bc\,t\,\kappa^2\mu^2,
$$
$$
z_1=2(\ell-2\kappa)\mu y-2\ell w+m\kappa\mu t/\delta.         \tag{9}
$$
(9) 不除 $\mu$，故 $\mu=0$ 原支完全保留。

## 4. 两个首一关系与精确自由四元

记 $A$ 为当前 1009 剩余纯权局部化环。
三个原均值的已成关系为
$$
q_\lambda=\lambda^2+q_1\lambda+q_0
\in(E_1,E_{B,e},E_{B,o}),\qquad q_i\in A.
$$
令
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,
$$
$$
D=\ell A_\lambda-T^2,\qquad
K=\ell^2B_\lambda-3\ell A_\lambda T+2T^3.
$$
根据 (2)，原中心二矩准确为
$$
E_2=b(h_B-1)^2+c(h_C-1)^2-A_\lambda
=\frac{M\sigma^2-D}{\ell}.
$$
故
$$
q_\sigma=\sigma^2-D/M=(\ell/M)E_2                              \tag{10}
$$
为第二个首一关系。

先取 $C=A[\lambda]/(q_\lambda)$，再取
$$
B=C[\sigma]/(q_\sigma).
$$
两个关系顺次首一，所以 $B$ 是真正的 $A$ 自由秩四代数，
固定基
$$
(1,\lambda,\sigma,\lambda\sigma).                           \tag{11}
$$
这是一个包络环境，不宣称原七式商自由。
也没有把 $(\lambda,\sigma)$ 两个单独范数的零点当作同根。
普通规约可先除 sigma 的首一二次，再除不含 sigma 的 $q_\lambda$；
全部余项及两个原来源必须同时保留。

为明确三矩的命名，若用中心三矩
$$
E_3^c=b(h_B-1)^3+c(h_C-1)^3-B_\lambda,
$$
则普通展开给
$$
H:=K-2mD\sigma
=\ell(2m\sigma+3T)E_2-\ell^2E_3^c.                          \tag{12}
$$
若采用既刊未中心化的代表 $E_3^+=E_3^c+3E_2$，同式就是
$$
H=\ell(2m\sigma+3\ell+3T)E_2-\ell^2E_3^+.
$$
两种代表在已保留 $E_2$ 的同一原理想中完全等价，
不能混淆它们各自的独立原定义。

原 $\Delta$ 给
$$
q_2=2a_\Delta/\ell=(2M\ell/\Phi)E_\Delta-2C_*E_2
$$
（当前已经 $b_0=0$）。
因此七个完整原条件可以明确取为
$$
\mathcal F=(E_1,E_{B,e},E_{B,o},q_2,q_\sigma,H,NV).           \tag{13}
$$
由 (10)、(12) 和已付 $M,\ell,\Phi$，(13) 的理想与
三均值加 $E_\Delta,E_2,E_3^c,NV$ 的理想相同。
这个正反等式不用 $D$ 逆。
其余原 $N_1,NS,PS$ 和个别条件仍须保留在完整物理问题中。

将 (13) 的全部七式在 (11) 中取唯一余式 $r_i$，
再取每条与全部四基的乘积，得到 $4\times28$ 真原列。
任意乘子在 $B$ 中唯一写成四基的 $A$ 线性组合，故
$$
A[\lambda,\sigma]/(\mathcal F)
\simeq \operatorname{coker}_A
[\,r_i,\lambda r_i,\sigma r_i,\lambda\sigma r_i:\ 0\le i\le6\,].
                                                                    \tag{14}
$$
每次规约产生的 $q_\lambda,q_\sigma$ 商均可按其明确原标签加回，
所以 (14) 是完整同点原理想呈示，不假设别的三元重写系统合流。
$D$ 为零的非约化模型也在这个包络中；物理 D 非零范围只是后续限制。

## 5. 值头零面的真正三次输入

仅在附加 $\mathcal B_v=0$ 上，由 (4) 得
$$
2m\sigma=(\ell-2\kappa)\mu.                                  \tag{15}
$$
当前原物理剩余图已有 $m,\sigma$ 单位，因此 (15) 迫
$\mu$ 和 $\ell-2\kappa$ 均为单位。
这项结论不能迁回整个 f=0 图。

也可直接从原 W 权定义写
$$
\xi_w=\ell/\kappa-2=\frac{(2u-1)(k+2)}{uk+2},\qquad
\ell-2\kappa=\kappa\xi_w .
$$
右边全为现有纯权单位，所以第二个单位本身已由旧支撑支付。
这里没有借先前 mu 极点图的
$\kappa=(4-\xi_w^2)/6$；该等式在当前整图不作假设。

由 $q_\sigma=0$，
$$
\mathcal R=\frac{\kappa\mu^2-A_\lambda}{\ell}.
$$
由 (15) 及 (4)，
$$
\mathcal G=-\frac{\kappa\mu}{\ell}
\left[u+\frac{(u^2-\ell^2Q)\xi_w}{2m}\right].
$$
故 (1) 在 $\mathcal B_v=0$ 与原二矩理想中成为完整新必要三次
$$
\boxed{
2m(\kappa\mu^2-A_\lambda)S
+\kappa\mu w\{2mu+(u^2-\ell^2Q)\xi_w\}=0.
}                                                          \tag{16}
$$
为给出完整原倍，记 $C_r=u^2-\ell^2Q$，将 (16) 左端记为 $N_3$。
在未设 $\mathcal B_v=0$ 以前就有普通身份
$
\boxed{
N_3=-m\ell\,NV+2mS E_2+
\mathcal B_v\{2m\ell\mathcal A_v-2mST-\ell w C_r\}.
}                                                          \tag{16a}
$
证明只需把 $2m\sigma=\kappa\xi_w\mu+\ell\mathcal B_v$
代入 (4)，再用 $M\sigma^2-D=\ell E_2$。
故在附加图内 (16) 是完整原 $NV,E_2$ 的组合，不是只在点上作代数相消。

其中
$
\lambda=(\mu+3)/2,\quad
w=\tfrac12+(\tfrac12-\kappa)\mu,\quad
S=\frac{(1-u)T_0-P_{02}(\mu+3)/2}{Q}
$$
皆对 mu 仿射，故 (16) 确至多三次。
这不把 N5 的某一最高项当作完整 NV；(16) 由完整 (1) 推出。

同样，原 $H=0$ 与 (15) 给
$$
\boxed{
(2\kappa-1)\mu^3+2\xi_w\mu^2+(7\xi_w+9)\mu
+7(\xi_w+2)=0.
}                                                          \tag{17}
$$
证明：先不除任何几何量，
$$
H=K-D(\ell-2\kappa)\mu
=\ell\{\ell(B_\lambda-\mu A_\lambda)
-\kappa\mu A_\lambda+\kappa^2\mu^3\}.
$$
使用
$B_\lambda-\mu A_\lambda=(2\mu^2+7\mu+7)/2$
及 $\ell=\kappa(\xi_w+2)$，除已付 $2,\ell,\kappa$ 即得 (17)。更准确地，将 (17) 左端记为 $F_3$，未设头零前已有
$
(\ell\kappa/2)F_3=H+\ell D\mathcal B_v.                    \tag{17a}
$
所以两个新三次都有完整原来源，且 D 仍只正乘。
(16)、(17) 的所有首项下降均保留，没有
$2\kappa-1$、$S$、$w$ 或 $\kappa\mu^2-A_\lambda$ 的逆。

## 6. 尚未执行的后继接口与限制

(14) 提供一种真正不同于旧两 norm 投影的后继来源：
将完整新 NV 与同一个 sigma 上的原二三矩同时保留。
例如可事前固定四列 $q_2,H,NV,\sigma NV$ 的普通四阶伴随，
把其所有七原乘子合并后才清分母和取消共同内容。
这只是一个合法新目标接口，不宣称该四阶标量非零，也不代表已经选定或执行它。

若未来实际返回纯权标量，其全部未知零纤维必须保留。
若处理 (15) 的附加图，仍须保持其互补 $\mathcal B_v\ne0$；
不能用该支上的 mu 单位替整个 W 补上尚未完成的 mu 零边界。

本篇已经证明的是完整 (1)、(4)、(8)、(12)、(14)、(16)、(17)。
它没有执行新数学，没有重算旧系数、旧投影或旧 gcd，
也没有给出整个 f=0 图的新单位、纯权因式、空性或点数结论。
第 5 节的 mu 单位仅限明示的附加值头零图。
