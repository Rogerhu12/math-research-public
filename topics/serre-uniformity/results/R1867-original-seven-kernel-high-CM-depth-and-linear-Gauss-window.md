# R1867：指定七核的高权 CM 深度、全扭挠迹与原 Gauss 线性窗口

2026-12-04，Astra-serre-c6b3cebf-20261204。假设及系数同 [R1865](R1865-original-high-weight-crystalline-ring-and-exact-two-weight-intersection.md)。$p\equiv11\bmod12,\ p>37$，除去已经规定的固定有限例外。用该文 $T_h=W[X]/(XG(X^2)),\ t_h=v_pG(0)$，$E_\circ:y^2=x^3+1,\ \omega=dx/(2y),\ K=\mathbf Q(\sqrt{-3}),\ v\mid p,\ K_v=\mathbf Q_{p^2}$。本文中的 $D=2p-1,\ j=2p-2,\ e=p^2-1,\ h_0=p^2-2p+3$；$h_0$ 不是 Hecke 负块的维数。保 R1701/08 真七核 $C=\ker[\alpha],\ \alpha=2+\sqrt{-3}$。设
$$
 {\cal R}P=(P^2-Q)/12,\quad {\cal R}Q=(PQ-R)/3,\quad
 {\cal R}R=(PR-Q^2)/2,\qquad
 c_n=[R^{(n+1)/3}]\,{\cal R}^nP\quad(3\mid n+1).
$$
这里 $\mathcal R$ 是有理多项式环的导子，权分别 $2,4,6$。结论为
$$
         t_h=v_p(c_{2p-2}),\qquad c_{2p-2}\ne0.                  \tag{1}
$$
本稿还给此整数化系数的实际首层检验。运算为一般 $p$ 的推导，不以有限枚素数的检验作证明。

## 1　指定七单位与全 p-扭挠迹

取 $\lambda=\lambda_D^{-1}=(\ell/\ell^\sigma)^{-D}$，$\ell$ 是 R1708 已固定的 Lubin–Tate 角色，$\vartheta=\varepsilon/\lambda=\ell^{2p}(\ell^\sigma)^{2-2p}$。其 tame 指数是 $4p-2\equiv p h_0\bmod e$，$\vartheta(2)=4$。平方根和算术 Frobenius 取原方向。R1689/1708 的真七单位 $u_n=\delta_\alpha V_C(P_n)$ 在整个射线塔取同样的 Kummer/transfer，只换成此整 $\vartheta$ 的逆扭。它确实因子化于 $p^n$ 射线：主理想比 $(a/a^c)^D$ 对单位不变，$3\mid D$，而 $a\equiv1\bmod p^n$ 时平凡。高低比 mod $p^2$ 相等（这里取未共轭的低 $\lambda_g$）；同一七单位首层本原，固定权四 Weston 的 $H^0=H^2=0$ 及 rank-one $H^1$ 证明 R1689、1708 已给，逐层提升故此七类 $b_C$ 为整全局基。局部有限商的 $b_C$ 坐标之赋值精确为 $t_h$：同 R1713 的系数正合列，在 $2,3$ 比值 $1,-1$，只须在 $v$ 测一条饱和有限线；高权最小环的整余切给 torsion Selmer 长度 $t_h<\infty$。

令 $V_C(z)=\prod_{Q_0\in C^\times/\pm}(x(z)-x(Q_0))^{-1}$，原 $E_\circ$ 上即 $1/(x^3-a_7)$。取
$$
                        f_C(z)=V_C([2]z)/V_C(z).                  \tag{2}
$$
此比在形式原点是单位。素于 $p$ 的七核在形式变形上唯一 étale 提升；用一改标度的短 Weierstrass 形式构造 $V_C$ 时相差一个基上单位，在 (2) 消去。其范数协变可在泛纤维查除子：在将该七核送到目标同一 étale 提升的形式 Frobenius 同源 $\phi$ 下，$\operatorname{Norm}_\phi V_C$ 和目标 $V_{C'}$ 的除子相同，差为基上非零常数。[2] 置换 $\ker\phi$，故 (2) 的比例常数相消。这里用 Tsuji §2 对原 $[-p]$ 的通用提升：其有限平坦核在椭圆曲线的形式邻域中，取商得到相应目标椭圆变形；素于 $p$ 的标记由特殊纤维的像唯一提升，七核回到目标同一标记。在 $Q_0\in E[p+1]$ 的情形，特殊纤维上 $[-p]Q_0=Q_0$，所以目标同样是相应的唯一 étale 标记。因而 (2) 是 Norm-one 通用 Coleman lift（Tsuji Prop.2.2 的唯一性）。在原塔，$[2]$ 的 Galois 作用在 $\vartheta$-投影取 4，故 (2) 的 Kummer 投影为原七类的 3 倍，常数 $\delta_\alpha$ 消去。满 LT 塔和 $\mu_6$ 射线商的重数由 R1708 的 tame $1/e$ 平均准确消掉。

取 Tsuji Th.4.1 的 $k=2p,\ j=2p-2,\ n=1,\ H=K_v,\ \pi=-p$。Tsuji 的一层 $T_{k,j}(1)$ 恰为 $\lambda$，此高权无剩余有限 twist。先将**未投影**的整 (2) 施其公式，再对 $L_1/K_v$ 取 $e^{-1}{\rm cor}$。这是原 tame 投影：在张量 LT 基中 $\gamma$ 的搬运给 $\vartheta(\gamma)^{-1}$，而在 de Rham 靶 $\omega^{\otimes(k+j)}$ 基域已有定义，故这里是全堂 $e^{-1}{\rm Tr}$。特别没有将各非代数 $[\gamma]$ 当作恒定基变形。写 $D_p$ 为其基方向 Gauss–Manin 算子，$\partial_\omega$ 为纤维不变导数。除公共 $(-1)^j/((k-1)!\pi^2)$ 与微分基外，得
$$
 D_{\rm norm}(b_C)=\frac1{3e}\sum_{P\in E[p]^\times}
             D_p^j\big((\partial_\omega^2\log f_C)(P)\big)
          = (D_p^j s_C)(E_\circ),\qquad
 s_C=\sum_{Q_0\in C^\times}x(Q_0).                               \tag{3}
$$
确切地，在素数零的相应局部基上，$p$-扭挠全有限 étale，迹与 Gauss–Manin 算子交换。[2] 置换全部 $P$ 且两次纤维导数给因子四，于是括号全和为 $3$ 倍 $V_C$ 的全和。乘 $p$ 的完整范数恒等
$\prod_{P\in E[p]}V_C(z+P)=\mathrm{const}\cdot V_C(pz)$
由推送除子即得。取两次导数，于原点以 $dz=\omega$ 的参数取常项，所余 $P\ne0$ 的和为 $(p^2-1)\mathrm{CT}_{z=0}\partial_z^2\log V_C(z)$。$\wp(z)=z^{-2}+O(z^2)$ 使该常项恰为 $s_C$。这证明 (3)，包括全部非零 $p$ 点。对任意 $Q_0\in E[p+1]^\times$，同样可令 $V_Q=(x-x(Q_0))^{-1}$， $f_Q=V_Q([2]z)/V_Q(z)$，以 (2) 相同的 $1/3$ 校准定义局部类 $b_Q$。这里 $[p]Q_0=-Q_0$，相应除子在范数下仍固定；通用 étale 提升保持此等式。这时
$$
                           D_{\rm norm}(b_Q)=D_p^j(2x(Q_0)).      \tag{4}
$$
$E[p+1]\subset E(K_v)$ 因 $\mathrm{Fr}_{p^2}=[-p]$ 在好约化上，prime-to-$p$ 挠点唯一提升；约化去 $\pm$ 后的不同横坐标共有 $(p^2+2p+3)/2$ 个。

## 2　局部有限商的精确整归一

先证至少一个上述 $b_Q$ 在高权有限商本原。用低 $\lambda_g^\sigma$ 的 R1708 §§3–4 原 $h_0$-tame 投影、参考 $f_0={\cal N}^\infty(1+Z^{h_0})$。在一层代入严格 Honda 坐标 $P=\phi(U), U^e=p$。原 j=0 的两次导数公式说明该商的首位只取 $[Z^{h_0-2}]\partial_\omega^2\log f_Q(\phi(Z))$ 的约化，分母对应首项 $h_0(h_0-1)$ 是单位，$\mu_e$ 投影删去更低不符权的项。对 $a=x(Q_0)$，此系数来自 $-\log(1-a/x)=\sum_{n>0}a^nx^{-n}/n$ 及不含 $a$ 的 $-\log x$。其二阶导数为整 Laurent 级数；关于 $\bar a$ 的次数不超 $h_0/2$，最高次数只用 $x^{-1}=Z^2+\cdots$、$\partial_\omega Z(0)=1$，给 $2(h_0-1)$，[2] 比还乘 $2^{h_0}-1\equiv3$。严谨地比较 [2] 项可在 $\mu_e$-投影后的上一层作 [2] 的 Galois 搬运（或在 residue/首最高 $a$ 项用 $[2]'(0)=2$）。这是非零多项式。$(p^2+2p+3)/2>h_0/2$，故有真实 $Q_0$ 的该低商首位非零。将这一低测试**只在外部 $W$ 系数上**共轭成 $\lambda_g$，点 $Q_0$、单位系统与算术 $p$-塔不换；tame 幂等由 $h_0$ 变为 $p h_0\equiv4p-2$。高权 $\lambda=\lambda_D^{-1}$ 与 $\lambda_g$ 同剩余，前文两 Kisin 盘具有相同闭特殊纤维，故有限线 mod $p$ 相同。此 $b_Q$ 即高权有限商的本原元。此处不要求 $t_h>0$。

再分别证明 (4) 对所有这些 $Q$ 为整，且至少一个为单位。取 R1486、R1835 的真实 Fermat 变形 $s^3=1-b^3,\ t=sG(s^3)/F(s^3)$，$F={}_2F_1(1/6,1/6;2/3;s^3)$、$G={}_2F_1(1/2,1/2;4/3;s^3)$（下文写 $F(s),G(s)$ 代表这些 $s^3$ 级数）。此图的 $s=0$ 短式若为 $y^2=x^3-1$，与上述 $+1$ 作固定 $i^6=-1$ 的单位换框，$i\in\mathcal O_{K_v}$；只乘固定权的单位，本段整性/非零不变。R1835 §2 的水平截面为 $[\omega_{\rm rel}/F]=[\omega_0]-t[\eta_0]/2$，故沿固定 CM 互补水平线投影，$\omega_{\rm rel}/F$ 的连接正为零，KS 对此框平方给同一单位倍 $dt$（cup $\langle\omega_0,\eta_0\rangle$ 本原，$2$ 单位）。因此 $D_p^j(2x(Q_0))$ 是固定单位倍
$$
      j![t^j]\, F(s(t))^2\,2x_Q(s(t)).
$$
$x_Q(s)$ 为素于 $p$ 的唯一 étale 扭点段，故整。用 $dt/t=(1+sG'/G-sF'/F)ds/s$ 变参，所得系数为
$$
   j![s^j]\,F^{2p}G^{-j}(1+sG'/G-sF'/F)\,2x_Q(s).               \tag{5}
$$
在 $s^{j+1}$ 前 $G$ 整、$F$ 的首非整系数在 $s^{p+1}$，其乘 $p$ 后为单位，所有系数在 $p^{-1}W$。直接由上列 Gauss 升阶乘：$2/3+n$ 第一次可被 $p$ 整除在 $n=(p-2)/3$，$1/6+n$ 的首 $p$ 因子尚未进入该窗；$4/3+n$ 的首 $p$ 因子也在所需窗外。因 $2(p+1)>j$，任一乘积至此窗最多有一个极；$F^{2p}$ 中它乘 $2p$，故整。$v_p(j!)=1$。所有 (5) 遂整，其模 $p$ 为
$$
                         [s^{p-3}]\Xi(s)\bar x_Q(s),\qquad
                               \Xi(0)\ne0,                         \tag{6}
$$
其中唯一产生非零的极是 $-sF'/F$，首项乘 $p$ 为 $-(p+1)p[s^{p+1}]F$。所有丢去项确在 (5) 带一个额外 $p$。

在 $k[s]/s^p$ 上 $E_s^{(p)}=E_0^{(p)}$，相对 Frobenius 将任一 étale 扭点段送常点 ${\rm Fr}(Q_0)$，而 $[p]Q(s)=-Q(s)$ 给 $\bar x_Q(s)=x(V_s({\rm Fr}Q_0))$，$V_s:E_0^{(p)}\to E_s$ 为 Verschiebung。将 $R_0$ 视为 $E_0^{(p)}$ 上的变量，(6) 因而为指定有理函数 $C(R_0)=[s^{p-3}]\Xi(s)x(V_s(R_0))$ 于 $R_0={\rm Fr}Q_0$ 的值。系数的极只可能在 $O$：特殊纤维 $V_0$ 纯不可分，仅 $O$ 映到 $O$，其余处有限阶变形仍正则。形式参数 $u_0$ 下 $V_0(u_0)=a u_0^p+\cdots,\ a\ne0$。$V_s(u_0)$ 的 $s u_0$ 系数 $b\ne0$，因为 $V_s^*\omega$ 的 Hasse 标量在同一原六图为固定单位乘 $b(s)sP(1-s^3)$，$P(1)\ne0$。所有高次 $s^i$ 项均被 $u_0$ 整除。由 $(V_s(u_0))^{-2}$ 展开，第 $i$ 层的唯一最高极来自取 $i$ 次 $s u_0$：阶 $2p+i(p-1)$，系数 $(-1)^i(i+1)a^{-2-i}b^i$，于 $i\le p-3$ 皆非零。横坐标低阶正则项及 $\Xi$ 正次项均达不到这一极阶。故 $C\ne0$，唯一极的阶恰 $2p+(p-3)(p-1)=h_0$。$(p+1)^2-1>h_0$，所列非零扭点的不同 Fr 像不可能全是零点。因此确有另一个（或同一个）$Q$ 使 (4) 为单位。上一段已有真实本原商基准，且所有 (4) 整，说明整 finite 商在 $D_{\rm norm}$ 下包含于 $W$；本段的单位又给反向包含。故其像**恰为 $W$**。这两个存在断言不必强求同一 $Q$。

## 3　真七核与单个有理数

(3) 与 §2 已给 $t_h=v_p(D_p^j s_C)$。在 CM 点，Tsuji 的 $D_p^j$ 与复 Maass–Shimura $D^j$ 同值：从两条水平周期写 Gauss–Manin，复反 Hodge 线对全纯微分方向是水平的，CM 点本身的两条线由同一 CM 作用的本征线给出。故计算任一阶的投影导数在此点相同。亦见 Tsuji §1, Prop.1.7 的比较原理。设 $\Lambda$ 为由 $\omega$ 固定的复格，$\Lambda_C\supset\Lambda$ 为七商格。令 $G_2^*(\Lambda)$ 为 $\lim_{s\downarrow0}\sum_{\lambda\ne0}\lambda^{-2}|\lambda|^{-s}$。按 $\Lambda_C/\Lambda$ 分陪集，平移后的差由 $O(|\lambda|^{-3})$ 支配，$\wp$ 的减项定义给
$$
 s_C=G_2^*(\Lambda_C)-7G_2^*(\Lambda).
$$
Tsuji (1.1) 的格导数分母是面积，分子 $\sum\bar\omega_i\partial_{\omega_i}$ 对常有理线性换基相容，故在固定核的变形中 $D_\Lambda^j H(\Lambda_C)=7^{-j}(D^j H)(\Lambda_C)$。实际水平七核有 $\Lambda_C=\alpha^{-1}\Lambda$，所以
$$
 D^j s_C=7((\alpha/\bar\alpha)^{j+1}-1)D^jG_2^*(\Lambda).
$$
括号模 $p$ 等 $(\alpha/\bar\alpha)^{-3}-1$，除固定有限素数为单位；该固定代数数非零。用 $P,Q,R=(2\pi i/\omega_1)^{2,4,6}(E_2^*,E_4,E_6)$。则 $P=-12 G_2^*,\ Q=12g_2,\ R=-216g_3$。在原 $E_\circ$ 有 $(P,Q,R)=(0,0,864)$：$\zeta_3$ 标量对权二/四强迫零，$g_3=-4$ 来自 $(\wp')^2=4\wp^3+4$。把 (1.1) 写为 $(2\pi i)^2(\Theta-k/(4\pi\,\operatorname{Im}\tau))$ 即得恰为前述 Ramanujan 导子。因此
$$
     (D_p^j s_C)(E_\circ)=-\frac7{12}
       ((\alpha/\bar\alpha)^{2p-1}-1)\,864^{(2p-1)/3}\,c_{2p-2}.
$$
(1) 随之成立。数值非零是由原高权环增广余切有限和本原七类给出，不是将一个非恒零函数直接在指定点取非零。

## 4　首层降低到 $p-3$ 次

令 $A,B$ 是 $E_{p-1},E_{p+1}$ 的 usual 模形式 $Q,R$ 多项式（按权作同一周期标度），在此段均 mod $p$。$A(q)=1,\ B(q)=E_2(q)$，由 Serre 导数和 q 展开有
$$
 L={\cal R}A=(B-AP)/12,\quad {\cal R}B=(PB-AQ)/12,\quad {\cal R}L=0.
$$
并且 $12{\cal R}^pP=B^2-A^2Q$。证之，$[\partial_P,{\cal R}]=H/12$，其中 $H$ 乘权；$[H,{\cal R}]=2{\cal R}$ 给 $[\partial_P,{\cal R}^p]=0$。所以 ${\cal R}^pP$ 的 $P$ 导数零。其权 $2p+2$，可能的 $P^p$ 项系数须为权二的 $Q,R$ 多项式，故亦为零。余下为纯模形式；其 q 展开 $\Theta^p E_2=\Theta E_2$ 给所称等式。在 CM 点 $A=0,\ L\ne0$（原 Hasse 简单零）。代 $B=AP+12L$，再作 $\mathcal R^{p-2}$，只有 $A^2(P^2-Q),24ALP$ 两项有贡献，得到精确首层
$$
 ({\cal R}^{2p-2}P)(E_\circ)
       =2 L(E_\circ)^2\,({\cal R}^{p-3}P)(E_\circ)\pmod p.       \tag{7}
$$
这只给模 $p$ 的值。浅三次支 $t_h\ge2$ 时，(1) 迫一个明确的有理数 $c_{2p-2}$ 在 $p^2$ 消；其 $p^2$ 首数字是否为单位仍待，且完整原 $N_{y_0}$ 的 GH、临界、上尾、正 $p$ 与同一 $\delta$ 仍须处理。

来源：[Tsuji, *Explicit reciprocity law for Lubin–Tate groups*, §1, Th.2.1, Prop.2.2 and Th.4.1](https://swc-math.github.io/dls/DLSTsuji1.pdf)，以及 R1486、R1698、R1701、R1708、R1713、R1835 与前述权 $2p$ 变形环。

## 5　原两解的线性窗口

同 R1486、R1835 的常判别式 Fermat 变形，在 $\omega_{\rm rel}/F$ 的水平框，判别式为常单位乘 $F(s^3)^{12}$。Ramanujan 的 ${\cal R}\Delta=P\Delta$，而所用基导数在水平标量上是固定 $p$-单位倍 $\mathcal C\,d/dt$（§2 的 KS 识别）。由此
$$
 ({\cal R}^nP)(E_\circ)=12\mathcal C^{\,n+1}(n+1)!\,
             [t^{n+1}]\log F(s(t)^3)
$$
在该短式框成立；换至 $E_\circ$ 权框只乘一个固定单位的相应幂。为免混淆，此节 $F(X),G(X)$ 均直接以原 Gauss 变量 $X=s^3$ 写。对 $n=p-3$ 作 Lagrange 换元；此时 $p-2$ 的阶乘是单位，$X^{(p-2)/3}$ 以下的 $F^p,G^p$ 在 mod $p$ 各等一。因此，结合 (1),(7) 及高低整 Hecke 的模 $p^2$ 特征多项式恒等，
$$
  p\mid\eta\quad\Longleftrightarrow\quad
       [X^{(p-5)/3}]\frac{F'(X)\,G(X)^2}{F(X)^3}=0\pmod p.        \tag{8}
$$
所用特征多项式恒等可独证：高负格的 $X^2$ 对应低 $M(1+2p d_1)\bmod p^2$。展开行列式的首变动，因 $\bar M$ 幂零，${\rm adj}(Y-\bar M)=\sum_iY^{h-1-i}\bar M^i$，且每个 $\mathrm{tr}(\bar M^{i+1}d_1)=0$，故整个高 $G(Y)$ 等于低 $H_l(Y)\bmod p^2$。R1714 给 $H_l(0)W=\eta W$。即使 $h=0$，两首一常多项式也满足同式。式 (8) 只需至 $(p-5)/3=2k_0-2$，$k_0=(p+1)/6$。

更一般对 $n=2p-2$ 在整数域作同一换元。写 $m_0=(2p-1)/3=4k_0-1$，在 $X^{m_0+1}$ 前令 $F=F_0+p^{-1}X^{2k_0}F_1$，$F_0$ 为前 $2k_0$ 个原系数，$F_1$ 乘 $p$ 后所得真高段。两者以及 $G$ 在本窗均整。置
$$
 A_0=[X^{m_0-1}]F_0'F_0^{D-1}G^{-D},\qquad
 A_1=[X^{m_0-1}](X^{2k_0}F_0^{D-1}F_1)'G^{-D}.
$$
两份高段的乘积次数越窗，所以 $F'F^{D-1}=(F^D)'/D$ 的展开恰只给这两个项。由 $v_p((2p-2)!)=1$、$D$ 和所有框系数为单位，得到
$$
                         t_h=v_p(p A_0+A_1).                      \tag{9}
$$
由 R1865 的完整特征多项式恒等及 (1)、(9)，还得到原深度的两阶充要判据
$$
 \min\{2,v_p\eta\}=\min\{2,v_p c_{2p-2}\}
                    =\min\{2,v_p(pA_0+A_1)\}.
$$
这里全部系数仅用原两条 Gauss 解的上述线性长度窗口。在浅三次支该数至少二且有限。高斜率全 $4/3$ 的实际判据是 $pA_0+A_1\in p^2 W\setminus p^3 W$，六者全至少 $3/2$ 的判据是 $pA_0+A_1\in p^3W$。这里已能从原 $4k_0-1$ 阶窗口读两种分支；尚未从全素理论判出某一支必然排除。

