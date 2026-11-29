# W / b0 / f0 / μ0：真 N1、P-jet、三个均值与谱矩的六同点权值，唯一完整原输入

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。

**状态更新：唯一首次执行已完整完成。** 真八原在十八纯权单位环中排空，C40六个完整域均已返回；见[实际证明](../results/R150-appendix-unit211-W-b0-f-zero-entire-mu-zero-true-eight-original-exclusion.md)。以下保留原首次前输入及源身份，不再执行本目标。
本源采用完整真 $N_1$、原 P-jet 误差、真 dual E1、两个 singleton 均值及一个原二三矩组合。
先在同一个 $f=0,\mu=0$ 图恢复 $\sigma_0,t_*$，然后只对这六个新的同点权值作一次固定的 $\mathbb F_{1009}(e)[k]$ 原组合。
所有实际八原乘子合并后才清纯 e 分母；若得到新覆盖，依次处理其全部不可约 e 域与原重数。

它不是修复或重播旧自由 f 的 μ0 / $F_R,F_W,N_5$ 目标，不进入旧 u/y 投影或任何已冻结尾。
本次新增的是完整真 N1、P-jet、三个真均值及完整 NV 所付的同点恢复。
没有借错误的 ordinary mean(row1)，也没有预先支付 μ 单位。

## 1. 唯一源与资源边界

源文件：
[2026-11-29-unit211-W-b0-f-zero-mu-zero-eight-original-six-weight-complete-fibers-8542.py](2026-11-29-unit211-W-b0-f-zero-mu-zero-eight-original-six-weight-complete-fibers-8542.py)。

- Git blob：d27458c58d0818dabab1097d9ec920783d5a8e44。
- 字节数：29,203 B；722 行。
- SHA256：5c5f0d484ad131a412d2df63f783b279f595b108d0ecba88418ba8663637c51a。
- 零依赖；只重建以下必要原定义，不读取旧数学输出、cover、factor 或失败回执的系数。
- 固定特征 $p=1009$，python-flint 0.9.0。
- 从源开始计一次绝对 120 秒，导入 flint 前设 1 GiB 地址空间硬限，外层 135 秒。
- 仅做过 Python AST 语法解析，没有导入或执行源，没有数学试点或预跑。
- 原完整源码 create/fetch 后逐字一致；首次数学执行由根端在实际发布后唯一办理。

若任何阶段触及资源、断言或其它边界，只记录最后完整 checkpoint；全部未返回尾冻结。
不换种子顺序、系数域、算法、参数或预算继续本目标。

纯证明依据为
[完整 NV 旧单位头与八原到六权值](../results/R150-appendix-unit211-W-b0-f-zero-mu-zero-entire-original-eight-to-six-weight-model.md)，
Git blob 058412a2e0d3f7997f9f4e18aa3f8aa0dfb5abb4。
该纯稿没有计算下述新权值的 gcd 或空性。

## 2. 准确原图与十八个旧纯权单位

在当前特征1009的 W/b0 原单位图上加入 $f=0,\mu=0$。
记 $\mu=2\lambda-3$、$T=\kappa\mu$、$\kappa=uQ\ell/A_*$，于是
$$
\lambda=\frac32,\qquad T=0,\qquad w=\frac12.
\tag{1}
$$
谱量 T 与权量 $T_0$ 始终分开。

原权参数与全部必要定义为
$$
e=u-1,\quad Q=ek,\quad V_{\rm bar}=uk+2,\quad
N_w=(k+2)^2-2ek,\quad
\ell=\frac{uN_w}{kV_{\rm bar}},
$$
$$
\delta=1-Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,\quad
bc=M/(4\delta),\quad V_2=2u-\ell Q,
$$
$$
T_0=V_2-2u^2,\qquad J=2u(1-u)+\ell Q,\qquad A_*=4uQ-J,
$$
$$
P=P_{02}=(2-3u)V_2-Qu+2u^3,\qquad
\Phi=T_0+4u-4+Q.
\tag{2}
$$
本输入仅使用以下十八个既有纯权单位：
$$
u,e,k,Q,V_{\rm bar},\delta,\ell,m,M,\Phi,
k+2,k+4,Q-2,T_0,A_*,J-Q,2u-1,P.
\tag{3}
$$
原物理 $t$ 单位在后面按其同点像保留。
$D,\sigma,K_3,\lambda$ 在当前谱矩商中分别恢复为
$5\ell/2,\,7\ell/(10m),\,7\ell^2/2,\,3/2$，无需添加新分母或正目标。

本源没有倒 $D,\sigma,t,\mu$、任意 k 多项式、未知新权头、未付 norm 或未知均值系数。
所有新显示恢复分母只含 (3) 和可逆常数 $2,3,5,7$。

## 3. 真 Gram、真 dual E1 与最终八原顺序

先仅恢复原 E0/N0：
$$
S=\frac{(1-u)T_0-\frac32P}{Q},\qquad W_1=T_0/2,\qquad
V=S+bct,\qquad \theta=u-\ell Q,
$$
$$
x=\frac{\theta V-mW_1}{M},\quad
y=\frac{\ell W_1-uV}{M},\quad A_1=-2S.
\tag{4}
$$
保持独立 $\sigma,t$。令 $\rho^2=\delta$，
$$
b=\frac\ell2+\frac{m\rho}{2\delta},\quad
c=\frac\ell2-\frac{m\rho}{2\delta},\quad a=1-\ell,\quad
p=1+\rho,\quad q=1-\rho,
$$
$$
X=x+\rho y,\quad Y=x-\rho y,\quad
r_B=X-ap-ct,\quad r_C=Y-aq-bt.
$$
使用完整四原行
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0),
$$
及真 dual 乘法
$(vz)_1=v_0z_1+v_1z_0$、
$\tau(v)=av_0+v_1+bv_B+cv_C$、$DK(v)_i=\tau(g_iv)$、$d=DK\mathbf1$。

源保留完整原定义
$$
N_4(v)=2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
       +2F_2\tau(v)^2+\tau(vDK(v)),\qquad F_2=\tau(d).
\tag{5}
$$
它实际核 $F_2=0$，但不把完整公式的两个 $F_2$ 项改写成错误系数。
真 E1 明确为
$$
E_1=2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1.
\tag{6}
$$
两个 singleton 均值从完整原式取偶奇，并同时返回 C 共轭；不使用 mean(row1)。

完整 N1 为
$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-3P.
$$
P-jet 的真实误差为
$$
\mathcal P_{\rm err}=P_{\rm jet}-\frac32P,\qquad
\frac{P_{\rm jet}}3=
\tau(g_0^2g_1)-\tau(g_1)\tau(g_0^2)
-2u\tau(g_0g_1)+2u^2\tau(g_1).
$$
源逐项返回
$$
\mathcal P_{\rm err}=3L_P,\qquad
L_P=P\ell+T_0S+bc\Phi t.
\tag{7}
$$
所以没有先用 P-jet 消掉 t 或改变谱 T。

谱向量是
$$
v=(1,\tfrac12,h_B,h_C),\quad
h_B=1+(m/\ell-\rho)\sigma,\quad h_C=1+(m/\ell+\rho)\sigma.
$$
原中心谱矩为
$$
E_2=b(h_B-1)^2+c(h_C-1)^2-\frac52,\qquad
E_{3,c}=b(h_B-1)^3+c(h_C-1)^3-\frac72.
$$
完整 NV 直接由 (5) 作用于这个 v 求得。

最终普通原来源固定按
$$
\boxed{
(E_2,E_{3,c},NV,N_1,\mathcal P_{\rm err},E_1,E_{B,e},E_{B,o})
}
\tag{8}
$$
排列。中间的 H+ 与 LP 会在形成种子普通乘子之前完全换回 (8)，不会留下无来源的新方程标签。

## 4. 同一个 σ0、t* 与普通八原运输

本源使用正号
$$
H_+=\ell^2E_{3,c}-2m\ell\sigma E_2
=5m\ell(\sigma-\sigma_0),\qquad
\sigma_0=\frac{7\ell}{10m}.
\tag{9}
$$
它是旧 $K_3-2mD\sigma$ 的负；原乘子按 (9) 保留。

令
$$
R_\mu=49M\ell-250m^2,\quad
U_2=u^2-\ell^2Q=M+2um,\quad
Z_\mu=U_2S-m\ell T_0.
$$
完整普通身份为
$$
R_\mu=100m^2E_2-\frac{20mM}{\ell^2}(\sigma+\sigma_0)H_+,
\tag{10}
$$
$$
NV=\frac{2\sigma^2}{\ell^2}(Z_\mu+2mu\,bc\,t)-\frac{M\sigma}{\ell}.
\tag{11}
$$
因此
$$
NV|_{\sigma_0}=c_0(t-t_*),\qquad
c_0=\frac{49bc\,u}{25m},\qquad
t_*=\frac{5mM-7Z_\mu}{14bc\,u\,m},
$$
$$
Q_v=\frac{2(\sigma+\sigma_0)}{\ell^2}(Z_\mu+2mu\,bc\,t)-\frac M\ell,
$$
$$
t-t_*=\frac{NV}{c_0}-\frac{Q_vH_+}{5m\ell\,c_0}.
\tag{12}
$$
(11) 与原完整 N4 的相等、$\sigma$ 普通差商、(10)、(12) 均实际返回。

五个几何原式 $F=N_1,L_P,E_1,E_{B,e},E_{B,o}$ 不含 $\sigma$，t 次数至多二。
按固定容量写 $F=f_2t^2+f_1t+f_0$，令
$$
F_*=F(t_*),\qquad Q_F=f_2(t+t_*)+f_1.
$$
则源分别返回
$$
\boxed{
F_*=F-\frac{Q_F}{c_0}NV+
       \frac{Q_FQ_v}{5m\ell\,c_0}H_+ .
}
\tag{13}
$$
H+ 乘子 B 随即换成 E3c 的 $\ell^2B$ 与 E2 的 $-2m\ell\sigma B$；
LP 乘子换成 $\mathcal P_{\rm err}$ 乘子的三分之一。
从而 (10)、(13) 全部具有 (8) 的真实八原标签。

**固定六种子顺序**为
$$
\boxed{N_{1,*},\quad L_{P,*},\quad E_{1,*},\quad
E_{B,e,*},\quad E_{B,o,*},\quad R_\mu.}
\tag{14}
$$
全部六式与八原标签先完成，随后才进入任何联合步骤；顺序不随实际次数或速度改变。

若原第 j 式为 $f_j=n_j/d_j$，第 i 种子的有理式为 $V_i=N_i/c_i$、标签为 $\tau_{ij}$，
转普通分子时先取
$$
c_i\tau_{ij}/d_j
$$
的全部八个真实系数，再以它们的旧权分母 LCM $D_i$ 清分母。
源完整返回
$$
D_iN_i=\sum_{j=0}^{7}A_{ij}n_j
\quad\text{于 }\mathbb F_{1009}[e,k,\sigma,t].
\tag{15}
$$
每个 $D_i$ 只含 (3) 的支持，不能省略。
令 $D_*=\operatorname{lcm}_iD_i$，并把 (15) 全部改写为共同左尺度 $D_*N_i$。

## 5. 旧 t 单位的同点像

写实际约消后的 $t_*=n_*/d_*$。源只用旧权支持检查 $d_*$，并返回
$$
n_*-d_*t=
-\frac{d_*}{c_0}NV+
\frac{d_*Q_v}{5m\ell c_0}H_+.
\tag{16}
$$
因此在这个原理想商内，$n_*=d_*t$ 是旧物理 t 单位的像。
本源仅把 $n_*$ 加入**正目标的旧支持**；从不以 $n_*^{-1}$ 建立原公式，也不把它作为裸权环中的无条件单位。

正支持 S 由 (3) 各实际分子及 $n_*$ 相乘而成；仅去掉常数和按相同多项式规范已相同的重复因子。
各 (3) 分子的单位来源包括它自身旧分母的来源。
S 的 k 因子只用作正乘和完整主分量处理，任何 norm 或 k 多项式都不作系数域逆。

## 6. 唯一 generic 同 k 原目标及实际纯 e 清分母

固定在 $\mathbb F_{1009}(e)[k]$ 中输入 (15) 的六个 $N_i$。
每个真实零首项先 trim，标准多项式 Euclid 按 (14) 顺序运输全部六乘子。
每个完整返回阶段均核
$$
g(k)=\sum_{i=0}^{5}\beta_i(k)N_i(k).
\tag{17}
$$
若 gcd 已为首一常数 1，按事前规则停止后续联合步骤；未使用条件的最终乘子可以为零，但它们的完整原值已经构造。
若六式均为零，保整个图并停止。
若最终 gcd 非常数，反复只除 $\gcd(g,S)$ 的完整主分量；全部重数保留。

仅在所有 gcd 因子均由旧 S 支付时，取预定 $r=\deg_k g$，并实际精除验证
$$
g\mid S^r .
$$
若仍有非付费 k 余因子，整个必要余纤维及全部异常 e 支保留；停止本目标，不改目标或顺序。
g=1 的固定目标对应 r=0、$S^r=1$。

将完整六乘子与 (15) 合并，得到
$$
D_*S^r=\sum_{j=0}^{7}\Omega_j n_j
\quad\text{于 }\mathbb F_{1009}(e)[k,\sigma,t].
\tag{18}
$$
**只有在八个 $\Omega_j$ 已最终合并、约消后**，才取其实际纯 e 分母的 LCM。
清分母、普通八原乘回后，目标与全部八乘子共同约去完整多项式内容，再次普通返回。
这一步可以取消未付共同内容，因为取消后是一个重新成立的普通恒等式；不是将该内容当单位。

最后只从目标剥旧 S 支持，留下新的纯 e 多项式 C，并保
$$
U_{\rm old}\,C(e)=\sum_{j=0}^{7}\widehat\Omega_j n_j,
\qquad U_{\rm old}\text{ 在当前原商中为单位}.
\tag{19}
$$
源同时乘回各 $d_j$ 返回 (8) 的真实有理原式，不只留下中间 H+ 或 LP。
所有 generic 主元、k 首项及其它中间纯 e 极点由 (18)、(19) 的最终普通身份统一覆盖。
不以 generic gcd=1 自动宣布整图空。

## 7. 全部新 e 常数域、同 k 原返回与厚度

若 (19) 的 C 为非零常数，整个命名的特征1009原面已经由新普通八原式关闭。
否则只对这个新 C 作一次完整 Fp 因式分解：
$$
C=c\prod_\nu\phi_\nu(e)^{a_\nu}.
$$
完整因式及重数正乘回 C，随后按固定的“次数、升序系数”次序处理每个整个
$$
K_\nu=\mathbb F_{1009}[e]/(\phi_\nu).
$$
不选择单根或单个嵌入，不取得任何旧投影、旧因子或历史载荷。

若某个旧 S 原子在该整个域中恒为零，则源实际在普通环中返回
$$
U=\phi_\nu\Theta.
$$
U 的原单位来源仍保留；八个原乘子均为零。
否则在 $K_\nu[k]$ 中输入同一六个完整普通 $N_i$，按原顺序求完整 gcd，
再按同一预定 1 / $S^{\deg g}$ 规则处理全部已付主分量。
只反演 $K_\nu$ 的非零元素；每个逆均由完整扩域 Bézout 返回。
不反演 k 多项式或原几何量。

若这个域中的目标未返回或还有非付费 k 分量，保整个该域及所有 k 值；
不按单根补做、不换投影或目标。其余域只沿预先固定列表继续，全部仍受同一次 120 秒截止。

若正目标已返回，将所有 $K_\nu$ 系数取完整代表，连同 (15) 的全部八标签运输后，
在普通环实际精除差式，得到
$$
\boxed{
D_*S^r
=\sum_{j=0}^{7}\Omega_{\nu,j}n_j+\phi_\nu\Theta_\nu
\quad\text{于 }\mathbb F_{1009}[e,k,\sigma,t].
}
\tag{20}
$$
这里左边保持原单位的完整正乘，未把它替成不相容的独立 norm。
源还逐个乘回原分母，返回真实八原式及 $\phi_\nu$。

原重数 $a_\nu$ 不丢弃。由 (19)，相应原商的 CRT 主分量内 $\phi_\nu^{a_\nu}=0$；
(20) 除左边的原单位后给 $1=\phi_\nu A$。
于是 $1=(\phi_\nu A)^{a_\nu}=0$，整个非约化主分量关闭。
这是建立在实际普通原返回上的幂零单位提升，不是从 reduced 点为空直接跳到原厚度。

只在所有新域均有上述实际返回时，源才输出整个命名
$\mathbb F_{1009}$ W/b0/f0/μ0 面已关闭。
本源不声称特征零权曲线自动为空，不声称整个 W/f0 或普通 Hilbert ISP 完成。

## 8. 完成记录与失败冻结

预定 checkpoint 为：原真迹与恢复、六个同点权式各自的八原普通返回、固定 generic 输入与各完整六源联合步、
最后八乘子及 pure-e C、完整新因式、每个整域的同 k 原返回与 ordinary8+φ。

只报告真正完成的记录。未输出终端时，不以内部 rank、一个非零样点、已构造矩阵或尚未完成的 gcd 推断单位或新覆盖。
输入次数、C 的非零性、因式数、各域结果均在本稿未知。
唯一实际完成后依据原 stdout 与回执登记；任何未返回尾保持冻结，绝不借本输入恢复旧目标。
