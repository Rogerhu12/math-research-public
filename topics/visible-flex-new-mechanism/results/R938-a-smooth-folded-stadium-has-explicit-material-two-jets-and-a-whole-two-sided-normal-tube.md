# 可直接生成全部材料二阶导的光滑回折球：全域法球与两准确同向极盘

**已证明。** 以下是一个完整、单张、$C^4$ 嵌入球及其显式材料图。它支付全物体的直径、两序法球和两个宏观材料标；它尚不支付整个球的共同旋转度量。原产品 U 的材料距离障碍仍须通过真正改变连接区来解除，不能只重标这个固定空间像。

取
$$
 b=1.006,\quad R=1.02,\quad \rho=.47,\quad
 \epsilon_1=\epsilon_2=.0005,\quad \omega=.001,\quad a=1.003.
$$
下文构造的球面满足
$$
 D<4.492,\qquad \operatorname{reach}S\ge .469,
$$
并准确包含两个空间外法都向上的半径大于 $a$ 的水平平盘。其单位标圆的统一材料四分之一周移相，在任意 $O(3)$ 和平移配准下给 $\delta_{\rm mat}\ge\sqrt2>.3D$。这里的移相结论是硬片结论；只有整个材料图实现同一旋转度量后，才可将它接成所需的等距族。

生成核为
[scripts/r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks.py](../scripts/r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks.py)，首次完整源码提交 $678f09436f2fd763049973b4171eaa0cd69e0b29$；正则性文字修正 $200aaf351bc7726f854ff504c7dc0cfabfc3ff37$，blob $fa4248da32322000385f180ac2f771de5f4a1fb9$。本篇不声称该核已经完成科学运行。

## 1. 一个平面凸球的显式平滑

令 $T_\epsilon$ 在 $[-\epsilon,\epsilon]$ 上具有从 Beta$(5,5)$ 线性变换所得的偶概率密度，定义
$$
 P_\epsilon(x)=\mathbb E(x-T_\epsilon)_+^2,\qquad
 \sigma_\epsilon^2=\mathbb E T_\epsilon^2=\epsilon^2/11.
$$
于是 $P_\epsilon\in C^6$，$P_\epsilon=0$ 于 $x\le-\epsilon$，于 $x\ge\epsilon$ 等于 $x^2+\sigma_\epsilon^2$，而
$$
 P_\epsilon'=2\mathbb E(x-T_\epsilon)_+,\qquad
 0\le P_\epsilon''=2\Pr(T_\epsilon<x)\le2.
$$
它是多项式与零、多项式与二次函数的准确分段粘合，不含数值微分。

置 $L=2b+\pi R+\omega$。平直坐标记为 $(s,y,w)$，并令
$$
 A(s,y)^2=y^2+P_{\epsilon_1}(-s)+P_{\epsilon_1}(s-L),\qquad
 f(s,y,w)=w^2+P_{\epsilon_2}(A(s,y)-b)-\rho^2.
$$
当 $A<b-\epsilon_2$ 时，后一项恒为零，因而 $A=0$ 的表面形式奇性完全消失。球面 $S_0=\{f=0\}$ 是一个凸平面 stadium 的光滑厚化。

以下给整个空间的 Hessian 上界及整个零面的梯度下界，因而不是有限网格证据。因为 $L>2\epsilon_1$，两个端部的正部函数至多一个非零。若 $\mu=\mathbb E(x-T)_+$，用独立副本证明
$$
 \operatorname{Var}(x-T)_+
 =\tfrac12\mathbb E\big[(x-T)_+-(x-T')_+\big]^2
 \le\operatorname{Var}T.
$$
因此
$$
 |\nabla A|^2\ge1-\sigma_{\epsilon_1}^2/A^2.
$$
同时 $A$ 凸且 $D^2(A^2)\le2I_{s,y}$。凸性也可直接用
$\mathbb E U^2\,\Pr(U>0)\ge(\mathbb E U)^2$ 代入 $D^2A$ 验证。由于
$P_{\epsilon_2}'(A-b)\le2A$，
$$
 0\le D^2 f\le
 2(\nabla A\otimes\nabla A+A D^2A)+2\,dw^2
 =D^2(A^2)+2\,dw^2\le2I.
$$
令 $\mu_2=\mathbb E(A-b-T_{\epsilon_2})_+$。在 $f=0$，
$$
 \frac{|\nabla f|^2}{4}
 =w^2+\mu_2^2|\nabla A|^2
 \ge\rho^2-\sigma_{\epsilon_1}^2-\sigma_{\epsilon_2}^2.
$$
这里用了 $\mu_2\le A$，其充分条件为 $b>\epsilon_2$。故置
$$
 r_0=\sqrt{\rho^2-(\epsilon_1^2+\epsilon_2^2)/11}>.4699.
$$
任意 $X,Y\in S_0$ 的全段 Taylor 公式给
$$
 -|Y-X|^2\le\nabla f(X)\cdot(Y-X)\le0.
$$
所以 $S_0$ 的两序半径 $r_0$ 开法球都不碰 $S_0$。$f$ 凸、零面紧且正则，原点取在 $(L/2,0,0)$ 时位于内部，故 $S_0$ 是凸 $C^6$ 嵌入球，并有 reach 至少 $r_0$。中段截面
$w^2+P_{\epsilon_2}(|y|-b)=\rho^2$ 同样具有此两序法球。

## 2. 平滑 U 弯及其整个法管

令
$$
 S_7(t)=35t^4-84t^5+70t^6-20t^7,\qquad
 J_7(t)=7t^5-14t^6+10t^7-\tfrac52t^8.
$$
弯曲从 $s=b$ 开始，总弧长为 $\pi R+\omega$。最初长度 $\omega$ 内规定
$\kappa(s)=R^{-1}S_7((s-b)/\omega)$，中段取 $\kappa=R^{-1}$，最后长度 $\omega$ 用反射递减。两端以零延拓。总转角恰为 $\pi$，$\kappa\in C^3$，且 $0\le\kappa\le1/R$。

写 $\theta'=\kappa$，并取
$$
 T=(\cos\theta,0,-\sin\theta),\qquad
 n=(\sin\theta,0,\cos\theta),\qquad \gamma'=T.
$$
用关于中点的反射固定曲线，使上、下直肢分别位于 $z=H,-H$，其平面横坐标分别为 $s,L-s$。这里 $H\ge R$，并且 $H-R\le\omega/2$。平面曲线 $\gamma$ 是一个无界凸区域的整个右侧 U 边界。

其 reach 至少 $R$ 可直接用全支撑线证明。若源、靶的转角为 $\theta_0\le\theta_1$，则
$$
 (\gamma_1-\gamma_0)\cdot n_1
 =\int_{s_0}^{s_1}\sin(\theta_1-\theta(s))\,ds
 \ge R[1-\cos(\theta_1-\theta_0)].
$$
反序同理；转角总范围为 $\pi$，故所用正弦均非负。于是源处内心
$\gamma_0-Rn_0$ 到每条支撑线的内距离均至少 $R$，整个内圆盘在凸区域内；外圆盘由凸性自动成立。因此在 $|w|<R$ 内
$$
 \Psi(s,y,w)=\gamma(s)+y e_y+w n(s)
$$
单射，其逆中的 $w$ 正是平面凸区域的有符号距离。这个有符号距离在整个平面都是 $1$-Lipschitz。

定义 $S=\Psi(S_0)$。因为 $|w|\le\rho<R$，$\Psi$ 在该带是 $C^4$ 微分同胚，故 $S$ 是完整 $C^4$ 嵌入球。现在证明下面的全局法球界：
$$
 0<r\le r_0,\qquad r<R-\rho,\qquad 2r+\epsilon_1<b
 \quad\Longrightarrow\quad \operatorname{reach}S\ge r. \tag{1}
$$
选定一个源点及两种法球的任一球心。把 $s\le\epsilon_1$ 或
$s\ge L-\epsilon_1$ 的部分称作端部。其余部分 $f$ 与 $s$ 无关，源的物理外法只含 $e_y,n(s)$ 分量。因此球心为
$$
 C=\gamma(s)+y_c e_y+w_c n(s),\qquad |w_c|\le\rho+r<R.
$$
对任意非端部靶点 $Q$，有符号距离的 $1$-Lipschitz 性给
$$
 |Q-C|^2\ge (y_Q-y_c)^2+(w_Q-w_c)^2\ge r^2,
$$
最后一步是上节中段截面的真实法球。此式同时处理内球、外球、小弦和跨上下直肢的靶点。

剩下端部靶点，其物理横坐标总是 $\le\epsilon_1$。若源在弯内，则由 $\kappa\le1/R$ 和反射构造，
$$
 \gamma_x(s)\ge b+R\sin\theta,\qquad
 C_x\ge b+(R-\rho-r)\sin\theta\ge b.
$$
所以距所有端部靶点大于 $r$。若源在直肢且横坐标至少
$r+\epsilon_1$，球心横坐标与源相同，同样处理端部。若源在直肢且横坐标小于 $r+\epsilon_1$，整个法球在
$x<2r+\epsilon_1<b$，碰不到弯部；同一肢上的空球就是未折弯凸球的空球。另一肢因垂直间隔至少 $2(H-\rho)>2r$ 也碰不到该球。

最后，若源本来就在端部，整个法球仍在 $x<2r+\epsilon_1<b$。同一肢由 $S_0$ 的法球处理；另一肢由
$H-\rho-2r>-H+\rho$ 处理。这就穷尽全部有序源靶及两个符号，证明 (1)。上述参数取 $r=.469$ 严格满足三个条件。

## 3. 直径与准确硬盘

由 Jensen 不等式 $P_\epsilon(x)\ge(x_+)^2$，本平滑体包含于相同弯曲 stadium 板的 $\rho$ 邻域。把 $\gamma$ 与半径 $R$ 的原圆弯按相同转角对应，额外弧长至多 $\omega/2$，整体中心高度修正也至多 $\omega/2$，故对应板点相距至多 $\omega$。

原裁圆 U 板的直径计算已完整给在
[同向极盘厚闭球](R938-two-coaxial-evenly-oriented-planar-poles-on-a-rounded-u-shaped-sheet-have-a-strict-thickness-and-material-amplitude-budget.md)，即
$$
 D(K)^2\le
 \max\left\{4(b^2+R^2),\
 3b^2+2R^2+2R\sqrt{b^2+R^2}
       +2b\sqrt{(b+R)^2+b^2}\right\}.
$$
用两根分别小于 $1.433,2.264$ 得 $D(K)+2\rho<4.489$，因此
$D(S)<4.489+2\omega<4.492$。

在 $s=0$ 上方与 $s=L$ 下方，若平面半径为 $a_*$，则
$$
 A^2\le a_*^2+\epsilon_1^2/11.
$$
只要 $\sqrt{a_*^2+\epsilon_1^2/11}<b-\epsilon_2$ 且 $a_*<b$，
这两个面就准确是 $w=+\rho$ 与 $w=-\rho$。折弯后其圆心为
$(0,0,H+\rho),(0,0,-H+\rho)$，二者外法均为 $+e_z$；实际角参数分别为
$(a_*\cos u,a_*\sin u)$ 与 $(-a_*\cos u,a_*\sin u)$。
前篇的四个对径标证明因而原样适用，包括全部 $O(3)$。

## 4. 一张准确材料图和实际二阶导

取 $0\le q\le1$，令 $s_*=\min(q,1-q)$。选正函数 $r(s_*)$，硬领内为
$a+c s_*$，随后单调增至常数并在 $1/2$ 附近恒定。取 $\Phi(s_*)$ 在硬领内恒为一，其余为
$$
 \Phi=1-6t^3+8t^4-3t^5,\qquad
 t=(s_*-q_0)/(1/2-q_0).
$$
令 $z(q)=\operatorname{sgn}(1/2-q)\,a\Phi/r$，以连续值处理中点。则 $z$ 为 $C^2$、严格递减，且 $z(0)=1,z(1)=-1$。它在中点一阶不为零，二阶两侧相同。关于凸球中心 $(L/2,0,0)$，射线方向定义为
$$
 V(q,u)=(-Lz/2+a\cos u,\ a\sin u,\ \rho z).
$$
这是标准圆柱方向图 $(a\cos u,a\sin u,z)$ 的可逆线性像，且
$\det(V,V_q,V_u)=-a^2\rho z_q>0$。所以它准确单覆盖两个硬盘之间的整球带。由于凸球关于中心严格星形，每条射线有唯一横截根 $t(q,u)>0$，得到平直位置 $Y=tV$。硬领内 $t=1/|z|$，故物理半径准确为 $r(s_*)$，并不是球面角近似。加回两个完整平盘，就得到闭材料球；两边开领的全部位置二阶导准确相合。

若 $G=\nabla f(Y),H_f=D^2f(Y)$，则
$$
 t_i=-t\,G\cdot V_i/(G\cdot V),\qquad Y_i=t_iV+tV_i,
$$
$$
 t_{ij}=-\frac{G\cdot(t_iV_j+t_jV_i+tV_{ij})+
                  Y_i^T H_fY_j}{G\cdot V},\qquad
 Y_{ij}=t_{ij}V+t_iV_j+t_jV_i+tV_{ij}.
$$
射线平直横坐标加 $L/2$ 后代入 $\Psi$。其非零二阶项只有
$$
 \Psi_s=(1+w\kappa)T,\quad \Psi_y=e_y,\quad \Psi_w=n,
$$
$$
 \Psi_{ss}=w\kappa'T-\kappa(1+w\kappa)n,\qquad
 \Psi_{sw}=\kappa T.
$$
于是链式法则给实际 $X,X_q,X_u,X_{qq},X_{qu},X_{uu}$。脚本直接实现这些公式；唯一积分是已知短转角多项式的正弦、余弦，可用固定 Gauss 节点收敛读取。科学输出必须另记录根残差、这项积分精化与实际全场。上述证明不把有限精度数组当作全域法球证明。

下一步的 Cartesian 控制在两端硬开领上消去全部二阶迹，允许整个自由桥真正变形，并联合构造一个固定旋转 $g$。本篇的固定产品母体尚无这样的 $g$，也不提供完成标准第 4、5 条。

## 5. 较宽过渡与较大中层间隔的第二个严格实例

同一通用构造还可直接取
$$
 b=1.035,\quad R=1.10,\quad \rho=.472,\quad
 \epsilon_1=.006,\quad\epsilon_2=.012,\quad\omega=.008,\quad a=1.003.
$$
硬开领仍取 $a_*=a+6\cdot10^{-4}=1.0036$，有
$\sqrt{a_*^2+\epsilon_1^2/11}<1.0037<1.023=b-\epsilon_2$。未弯半径
$r_0=\sqrt{.472^2-(.006^2+.012^2)/11}>.4719$，并且
$2(.471)+.006<1.035$、$.471<1.10-.472$。所以整弯后的两序法管至少 $.471$。

直径式的两个根分别小于 $1.5104$ 和 $2.3727$，从而方括号内平方小于
$$
 3(1.035)^2+2(1.10)^2+2.2(1.5104)+2.07(2.3727)
 =13.868044<3.724^2.
$$
因此 $D<3.724+.944+.016=4.684$。两个准确标圆的半径仍为 $a=1.003$，给全刚体材料下界 $\sqrt2\,a$。中心距为 $2H\ge2.20$，相对四个 $.471$ 半径留下至少 $.316$ 的中层高度间隔。该间隔并不构成共同度量或自由桥的存在性证明。

第二实例增加的是实际板宽、转弯半径和过渡宽度；并没有对第一实例改名重跑。根的后续正材料坐标及真实空间场将以此完整新实例作为空间输入。任意改变后的物体仍须另付其全域度量和法球，不能继承本段的初值界。

## 6. 更厚的不同母体：给真实变桥留下曲率余量

再取$b=1.024,R=1.09,\rho=.50,\epsilon_1=.006,\epsilon_2=.012,\omega=.008$，硬开领仍为$a=1.003$及物理径宽$.0006$。本节是不同完整空间输入，不重新使用§5母体的结论作变形后的保证。
$r_0^2=.25-(.006^2+.012^2)/11>.499^2$，且$.499<R-\rho$、$2(.499)+.006=1.004<b$，故同一全有序法球证明给整个闭球$\operatorname{reach}\ge.499$。
硬开盘包含半径$1.0036$，因为$\sqrt{1.0036^2+.006^2/11}<1.004<1.024-.012$。
用$\sqrt{b^2+R^2}<1.496$及$\sqrt{(b+R)^2+b^2}<2.350$，§2的直径根号内上界小于
$3b^2+2R^2+2R(1.496)+2b(2.350)=13.596008<3.688^2$；另一个支$4(b^2+R^2)$更小。因此
$$D<3.688+2(.50)+2(.008)=4.704.$$
两同向极盘的单位标圈仍给全正交配准后的$\delta_{\rm mat}\ge\sqrt2>.3(4.704)$。若用稍外圈$a=1.003$，下界为$\sqrt2a$。严格厚度余量$.499-.1(4.704)>.028$可用于实际后续改形或小标；并不自动转给任何有限求解候选。
只固定该产品U像仍受前后内距障碍，后续同时释放真实XYZ和真二维材料标签。已付旧三个正钟的系数可原样作用在这个新母体上：它们是与空间位置无关的正参数微分同胚，不再生成那些旧正密度源；新的空间6迹则首次另算。
