# W / b0 / f0 / μ0：完整 NV 的旧单位头与八原式到六权值的同点运输

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，无数学执行。** 本篇处理加入真实 $f=0$ 的 $\mu=0$ 原面。新增输入是同一点的真 $N_1$、完整 NV、P-jet 和三个真均值。它不是修复旧自由 $f$ 的 $F_R,F_W,N_5$ 投影，也不重启旧 $\mu$ 正阶失败源。

主要结论：先用原二、三谱矩恢复 $\sigma$，再用完整 NV 恢复 $t$；两个恢复头都只含本图已付旧权单位。所有剩余完整原条件因此成为同一点的纯权值，且有显示的普通原倍和双向理想等式。本篇没有计算这些新权值的联合 gcd、因式或空性。

## 1. 原范围和权环

工作于特征 $1009$ 的当前 W/b0 原单位图，加 $f=0,\mu=0$，其中
$$
\mu=2\lambda-3,\qquad T=\kappa\mu,\qquad
\kappa=\frac{uQ\ell}{A_*}.
$$
这里 $A_*$ 是旧单位，因而
$$
\lambda=\frac32,\qquad T=0,\qquad w=\lambda-1-T=\frac12.
\tag{1}
$$
必须区别谱量 $T=0$ 与权量 $T_0$：后者仍按下式定义，一般不为零，而且是本图的旧单位。

取原 W 权参数
$$
e=u-1,\quad Q=ek,\quad V_{\rm bar}=uk+2,\quad
N_w=(k+2)^2-2ek,\quad
\ell=\frac{uN_w}{kV_{\rm bar}},
$$
$$
\delta=1-Q,\quad m=u-\ell,\quad
M=\delta\ell^2-m^2,\quad bc=\frac{M}{4\delta},
$$
$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
P=P_{02}=(2-3u)V_2-Qu+2u^3,
$$
$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
\Phi=T_0+4u-4+Q.
\tag{2}
$$
沿既有完整原支排除，以下十八个纯权量已经是当前原图的单位：
$$
u,e,k,Q,V_{\rm bar},\delta,\ell,m,M,\Phi,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P.
\tag{3}
$$
原 $D,\sigma,K_3,\lambda,t$ 的已付单位范围仍按旧稿保留。
本文所有新恢复的分母仅含 (3) 以及 $2,5,7$；这些常数在特征1009中可逆。
记 $\mathcal A$ 为 (2) 的权环按 (3) 局部化后的环。
各计算身份也在相应特征零有理系数环成立；本文不以此预报任何新的特征零排空。

既有输入和恢复来源为
[固定 T 的完整 NV/N1 运输](R150-appendix-unit211-W-b0-f-zero-two-NV-unit-heads-fixed-T-N1-and-original-quartic-elimination.md)、
[整个 D 正阶排除](R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)
及其中明列的原权单位来源。

## 2. f0 的准确 Gram 恢复，保留 P-jet

设
$$
W_1=\frac{T_0}{2},\qquad
S=\frac{(1-u)T_0-\frac32P}{Q},\qquad
V=S+bct,\qquad
\theta=u-\ell Q.
$$
原 E0、N0 恢复为
$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M},\qquad
A_1=-2S.
\tag{4}
$$
这里只恢复原 E0/N0，尚未把 P-jet 或 NV 置零。

令 $\rho^2=\delta$，并置
$$
b=\frac\ell2+\frac{m\rho}{2\delta},\quad
c=\frac\ell2-\frac{m\rho}{2\delta},\quad
a=1-\ell,\quad p=1+\rho,\quad q=1-\rho,
$$
$$
X=x+\rho y,\quad Y=x-\rho y,\quad
r_B=X-ap-ct,\quad r_C=Y-aq-bt.
$$
使用同一点的完整原四行
$$
g_0=(0,0,p,q),\quad
g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad
g_C=(q,r_C,t,0).
\tag{5}
$$
dual 乘法的第1坐标是 $v_0z_1+v_1z_0$，其它坐标按原 germ 定义相乘；
$\tau(v)=av_0+v_1+bv_B+cv_C$、$DK(v)_i=\tau(g_iv)$、$d=DK\mathbf1$。
(4) 给 $\tau(d)=2f=0$，不使用普通 mean(row1)。

真 dual 条件保留为
$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2\tau(d)d_1.
\tag{6}
$$
完整极化条件是
$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-3P,
\tag{7}
$$
其中 $N_4$ 始终采用完整原定义；最后 $3P$ 是 $4\lambda wP$ 的准确值。

同一点的 P-jet 误差记为
$$
\mathcal P_{\rm err}
=P_{\rm jet}-\frac32P,\qquad
P_{\rm jet}=\left.\frac d{d\varepsilon}
P_2(g_0+\varepsilon g_1)\right|_{\varepsilon=0}.
$$
由
$$
\frac{P_{\rm jet}}3
=\tau(g_0^2g_1)-\tau(g_1)\tau(g_0^2)
-2u\tau(g_0g_1)+2u^2\tau(g_1)
$$
及 (4)，准确得到
$$
\boxed{
L_P=\frac{\mathcal P_{\rm err}}3
=P\ell+T_0S+bc\Phi t.
}
\tag{8}
$$
因此 $L_P$ 必须作为原条件保留；没有先使用它改写谱量 $T$。

真两个 singleton 均值的偶、奇部分记为 $E_{B,e},E_{B,o}$，仍从 (5) 的完整真均值求得。当前
$$
F\in\{N_1,L_P,E_1,E_{B,e},E_{B,o}\}
\tag{9}
$$
均只依赖权和 $t$，不含 $\sigma$。
其中 $L_P$ 至多一次，其余至多二次；
$N_1-2eE_1$ 的至多一次性也可直接引用上述固定 T 原稿。
本篇不以降次替换任何完整原值。

## 3. 谱矩恢复 σ：明确使用 H 的正号

当前谱向量的两个 singleton 值为
$$
h_B=1+\left(\frac m\ell-\rho\right)\sigma,\qquad
h_C=1+\left(\frac m\ell+\rho\right)\sigma.
\tag{10}
$$
原二、三中心矩误差分别为
$$
E_2=\frac{M\sigma^2}{\ell}-\frac52,\qquad
E_{3,c}=\frac{2mM\sigma^3}{\ell^2}-\frac72.
\tag{11}
$$
这是 (10) 与 $\lambda=3/2$ 的完整谱矩，不是最高项。

为避免沿用旧文中另一方向的 $H_0=K_3-2mD\sigma$，本文明确定义
$$
\boxed{
H_+=\ell^2E_{3,c}-2m\ell\sigma E_2
=5m\ell\sigma-\frac72\ell^2.
}
\tag{12}
$$
所以 $H_+=-H_0$；两个符号生成同一个原理想，但回代乘子的符号必须保持 (12)。

令
$$
\sigma_0=\frac{7\ell}{10m},\qquad
R_\mu=49M\ell-250m^2.
\tag{13}
$$
$5m\ell$ 为旧单位，故
$$
\sigma-\sigma_0=\frac{H_+}{5m\ell}.
\tag{14}
$$
并且有完整普通原身份
$$
\boxed{
R_\mu
=100m^2E_2
-\frac{20mM}{\ell^2}(\sigma+\sigma_0)H_+.
}
\tag{15}
$$
证明：$E_2(\sigma_0)=R_\mu/(100m^2)$，而
$\sigma^2-\sigma_0^2=(\sigma+\sigma_0)H_+/(5m\ell)$。
这一步不除 $R_\mu$，也不把它作为新单位。

因此
$$
(E_2,H_+)=(R_\mu,\sigma-\sigma_0)
\quad\text{于 }\mathcal A[\sigma,t].
\tag{16}
$$
(12) 同时给 $(E_2,H_+)=(E_2,E_{3,c})$，因为 $\ell^2$ 是旧单位。
$\sigma_0$ 本身非零且是旧单位；原 $\sigma$ 单位在这个谱矩商中没有新增异常权面。

## 4. 完整 NV 的低次式，不用独立范数拼点

定义纯权量
$$
U_2=u^2-\ell^2Q=M+2um,\qquad
Z_\mu=U_2S-m\ell T_0.
\tag{17}
$$
从完整三项 NV 身份，代入当前 $T=0,w=1/2,W_1=T_0/2$：
$$
\frac{NV}{2}
=\frac{M\sigma^2}{\ell^2}S
-\frac{U_2\sigma}{2\ell}
+\frac{2m\sigma}{\ell}
\left(\frac u2-\frac{T_0\sigma}{2}
+\frac{u\sigma}{\ell}(S+bct)\right).
$$
使用 $U_2=M+2um$，合并同次项即得
$$
\boxed{
NV=
\frac{2\sigma^2}{\ell^2}
\bigl(Z_\mu+2mu\,bc\,t\bigr)
-\frac{M\sigma}{\ell}.
}
\tag{18}
$$
(18) 在整个恢复环成立，不先使用 $E_2,H_+,L_P$ 或 NV 自身为零。

将 $\sigma$ 取同一个已恢复值 $\sigma_0$，记
$$
NV_0=NV|_{\sigma=\sigma_0}.
$$
直接代入 (18) 得
$$
\boxed{
NV_0=c_0t+d_0,\qquad
c_0=\frac{49bc\,u}{25m},\qquad
d_0=\frac7{50m^2}(7Z_\mu-5mM).
}
\tag{19}
$$
因此 $c_0$ 只由旧单位组成，不需要新增首项非零假设，也不需要调用整个 f0 上两 NV 因子单位的较晚结论。
唯一同点恢复为
$$
\boxed{
t_0=-\frac{d_0}{c_0}
=\frac{5mM-7Z_\mu}{14bc\,u\,m}.
}
\tag{20}
$$
注意 (20) 的下标只表示本面恢复值，不是权量 $T_0$。

保留完整 $\sigma$ 的普通差商是
$$
Q_v=
\frac{2(\sigma+\sigma_0)}{\ell^2}
\bigl(Z_\mu+2mu\,bc\,t\bigr)-\frac M\ell.
$$
于是
$$
\boxed{
NV-NV_0=(\sigma-\sigma_0)Q_v,\qquad
t-t_0=\frac{NV}{c_0}
-\frac{Q_v}{5m\ell\,c_0}H_+.
}
\tag{21}
$$
这两条都是普通恒等式；右边分母仅含已付旧权。
没有反演 $\sigma$、$t$ 或新的 $\lambda$、权范数来取得恢复。

## 5. 五个完整几何原值的显示八来源

对 (9) 中任一完整 $F$ 定义
$$
F_*=F(t_0)\in\mathcal A.
$$
若 $F=f_2t^2+f_1t+f_0$，取
$$
Q_F=f_2(t+t_0)+f_1;
$$
一次或零式按相同容量取 $f_2=0$。准确有
$$
F-F_*=(t-t_0)Q_F.
$$
结合 (21)，得到全原普通运输
$$
\boxed{
F_*=F-\frac{Q_F}{c_0}NV
+\frac{Q_FQ_v}{5m\ell\,c_0}H_+.
}
\tag{22}
$$
各 $Q_F$ 可含 $t$；本篇未把它当成常数域乘子。
同一个 $t_0,\sigma_0$ 同时用于全部五个条件。

采用八原顺序
$$
(E_2,H_+,NV,N_1,L_P,E_1,E_{B,e},E_{B,o}),
\tag{23}
$$
则每个 $F_*$ 的非零标签是当前 $F$ 的 $1$、NV 的 $-Q_F/c_0$、以及 $H_+$ 的 $Q_FQ_v/(5m\ell c_0)$；
其它五位置为零，仍全数保留。
$R_\mu$ 则有 (15) 的 E2、H+ 两个完整标签。

再用 (12)、(8) 展开，即返回完全原生的
$$
(E_2,E_{3,c},NV,N_1,\mathcal P_{\rm err},E_1,E_{B,e},E_{B,o})
\tag{24}
$$
八个来源。具体地，把任意 H+ 乘子 $B$ 换成
E3c 的 $\ell^2B$ 和 E2 的 $-2m\ell\sigma B$；把 LP 乘子换成原 P-jet 误差乘子的三分之一。
这使符号和常数的原返回明确，不把 H+ 或 LP 当作无来源的新方程。

把各来源写成真实有理分子分母后，(15)、(22) 仍须对全部实际乘子一并清旧权分母，再作普通乘回。
若将来用这些新权值作有限域计算，generic 常数域中某个分母为非零，只说明它是待保留的纯权异常面，不能据此自动称整图单位。

## 6. 双向理想等式和准确物理范围

在 $\mathcal A[\sigma,t]$ 中，令
$$
I_8=(E_2,H_+,NV,N_1,L_P,E_1,E_{B,e},E_{B,o}),
$$
并令六个纯权值组成
$$
J_6=(R_\mu,N_{1,*},L_{P,*},E_{1,*},E_{B,e,*},E_{B,o,*})
\subset\mathcal A.
$$
(15)、(21)、(22) 给一向包含；反向使用
$\sigma=\sigma_0$、$t=t_0$ 的两条首一差，以及 (16)、$NV_0=c_0(t-t_0)$，即得
$$
\boxed{
I_8=(\sigma-\sigma_0,t-t_0)+J_6,\qquad
\mathcal A[\sigma,t]/I_8\simeq\mathcal A/J_6.
}
\tag{25}
$$
这是真正双向原理想等式，保全部重数和非约化纤维，不是多项式根集的拼接。

若同时保留原物理 $t$ 单位，右边对应保留
$$
5mM-7Z_\mu
\tag{26}
$$
的局部化，因为 (20) 的分母已付。
(26) 是本原商中旧 $t$ 单位的像，未被当成未施原条件时整个裸权环的单位。
$\sigma,D,K_3,\lambda$ 在本面分别恢复为
$$
\frac{7\ell}{10m},\quad \frac52\ell,\quad
\frac72\ell^2,\quad \frac32,
$$
都已由旧权单位支付。

$I_8$ 是选定的必要原族。原物理系统如还含 $q_2$、其它 N/P 或独立谱条件，仍须把这些完整条件在同一点 $(\sigma_0,t_0)$ 的像保留。
因此 (25) 是八原子系统的精确呈示，不是把其每个解都断言为原物理解。
反之，若这个较大的必要系统已经有原单位证书，当然足以排相应物理面。

## 7. 后继新输入及冻结边界

(25) 允许以完整真 $N_1$、P-jet、真 E1 和两个 B 均值为新的同点权输入，再保 (15) 的谱矩关系。
这组输入确实使用 $f=0$ 和旧自由 f 的三标量目标中未采用的原条件。
旧 $\mu$ 正阶 $F_R,F_W,N_5$ 源、其错误 W 首项、更正后的旧投影方向均不在这里重新运行；
也不沿旧 u/y 坐标改配对或补算余因子。

截至本篇，六权值的次数、共同因子、覆盖及完整原排空均未计算。
任何后续源都须独立事前固定新原族、普通返回及一次资源边界，记录真正完成的范围。
本篇没有支付 $\mu$ 单位，也没有证明整个 f0、W 或普通 Hilbert ISP 已完成。
