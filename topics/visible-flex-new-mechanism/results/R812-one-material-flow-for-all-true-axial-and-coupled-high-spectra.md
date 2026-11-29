# R812　一条保两真核的径重标材料流同时移动所有高角实体谱

在 R797 的实际正坡材料 $W_*$ 附近工作，$a=.075,b=.22$，保两真实 $j=2,3$ 匹配，$\beta\ne0$ 可由已证选材保留。设 $\omega=[(r-a)(b-r)]^{12}$，它固定于原物质标，绝不随材料变化。初始可先经 R788 使余下整数均无精确零核。以下是一条共同实参数曲线，取一个参数值即给一张固定 $g=(1+W^2)dr^2+r^2 d\varphi^2$。R795 的全域紧预解、真无穷帽选择、取定深端锥及有限能窗计数继续使用。所新增的是**一个**有界材料方向给归一轴谱 $\dot E\ge c j^2$，据此任意正幂的高频逆界与平均对数坏集，而非每 $j$ 另取大小 $j^{-600}$ 的方向。

## 1　径能的真正材料共轭

先在某张 $W$ 上取真径向无穷小重标 $s=r+tX(r)$，$X(a)=X(b)=0$，$\dot W=XW'-X'W+hW$。这正是有限式 $W_t(r)=W(s)e^{t h(r)}/s'$ 在零的导。用 $f_t(r)=f(s)$ 作同一物理本征态的物理二次形式比较（实际 $L^2_\omega$ 范数的变化另计）。从实 Dirichlet 能
$$
 Q_j(f)=\int W|f'|^2+j^2W'f^2/r,\qquad \|f\|_\omega^2=\int\omega f^2
$$
看，纯 $X$ 的整个径项精确互消，因为 $dr=ds/s'$。角位势的导在搬到 $s$ 后准确为
$$
 [XW'-X'W]'/r-(XW'/r)'=-(r W L)'/r^2,\qquad L=X'-X/r .
$$
权的导为 $-(X\omega)'$。余下 $hW$ 材料方向按 R795 用 $hf$ 检验原真方程。对 $\|f\|_\omega=1$ 的实近零本征值，
$$
 \dot E=\int\left\{\tfrac12(Wh')'+ j^2\Psi+
                E[\omega h+(X\omega)']\right\}f^2,\qquad
 \Psi={Wh'\over r}-{(rWL)'\over r^2}.                                    \tag{1}
$$
$X,h$ 两端不需同一个 $h$ 常数；所有边项由真正稳定帽态消失。重标只是比较形式的变数替换，$j^2/r$ 和 $\omega$ 的两项变化均留在 (1)。新物质的 $r^2d\varphi^2$ 仍按它本来的 $r$ 计。

在内真帽设 $rW_*L=-\int_a^r y^2\omega(y)\,dy,\ X=r\int_a^rL(y)/y\,dy$。外真帽设 $rW_*L=\int_r^b y^2\omega(y)\,dy,\ X=r\int_b^rL(y)/y\,dy$。取 $h'=0$ 于这两个足深的开端。由此在两帽 $\Psi=\omega$ 精确，零阶补项 $(Wh')'/2=0$。$rWL=O(d^{13})$，且绝对值可比 $d^{13}$，$d$ 为近端距。R734 真坡和连续肩给
$$
 cd^5\le W_*\le C d^3,\quad
 |(\log W_*)^{(k)}|\le C_k(1+|\log d|)^k d^{-2k},\quad k=1,2 .
$$
第三导在各真原生肩片内部同样以 $k=3$ 控制，二阶在拼点连续；因此二阶跨片可用局部 Lipschitz 界。此式来自宽度 $\asymp d^2$ 的真实 quintic 平滑及 $\log W_*=(5-2H)\log d+$ 有界原标常数项（包括有界倍 $H$）。若初始 R788/R797 另加过有限光滑胞窗，越过这些固定窗后仍是原坡；R788 的向深光滑扰动平至全阶，同样保持上述界。得到
$$
 |L|\le C d^8,\quad |L|\ge c d^{10},\quad |X|\le C d^9,\quad
 |X'|\le C d^8,\quad |X''|\le C(1+|\log d|)d^6,\quad
 |X'''|\le C(1+|\log d|)^2d^4 .                                           \tag{2}
$$
特别 $|W_*X'|\le C d^{12}$，由 $X'=X/r+L$，第一项上界 $Cd^9 W_*$，第二项 $W_*L=O(d^{13})$。$\omega^{-1}(X\omega)'$ 有界。

在中央把两个 $X$ 光滑接起。先取非负 $h_0'$ 紧支于两帽端之外，使 $\Psi\ge2c\omega$ 全域。具体保留两侧真公式直到某个固定紧重叠区，在其精确值 $\Psi=\omega$ 内起升 $h_0'$，然后任何不定号的接带都用 $W_*/r$ 的严格正下界压过 $|(rW_* L)'|/r^2$；在离开接带后再在仍有 $\Psi=\omega$ 的区间下降。因此无需让某个紧支函数的单调原函数在两帽值相同。定 $h_0(a)=0$，外帽为一个常数。

## 2　低核补偿和一条真实有限参数流

基件处对 $m=2,3$ 与真两端匹配线 $f_m$，(1) 在 $E=0$ 给有限的两个有号导数。现另加 $h_1'$，其形式为 $h_1'=\psi_1/W_*$，其中 $\psi_1\ge0$ 光滑且只在四个已固定的真低台小窗支撑。它对两导的额外贡献为
$$
 \left(\int\psi_1[m^2f_m^2/r-f_m f_m']\right)_{m=2,3}.
$$
原真低台存在两行的四个正锥方向：外侧也可用 R795 的同一横零行列式与 $|\lambda_3/\lambda_2|^{2n}$ 向深分离。故可选非负系数在基点恰抵消两有号量。此一步对高势增加 $W_* h_1'/r\ge0$，不损任一点的 $\Psi$。取 $h=h_0+h_1$，内帽常0，外帽常 $h_b$。

再取两个固定紧支 $G_1,G_2$ 使两核导可逆，采用真正的有限流
$$
 S_t(r)=r+tX(r),\qquad
 W_t(r)={W_*(S_t(r))\over S_t'(r)}
        \exp\{t h(r)+s_1(t)G_1(r)+s_2(t)G_2(r)\}.                         \tag{3}
$$
$|t|$ 小时 $S_t$ 是保原两端的正向全区间微分同胚，$S_t(d)/d=1+O(t d^8)$ 以到相应帽的距离理解。由 (2) 和实际坡的逐导界，$W_t/W_*$ 正且 $C^2$ 小扰动（外帽允许常倍 $e^{th_b}$）。真实匹配线对 $t,s_i$ 可微：去除端常数后的参数变分在真深帽 $O(d^7(1+|\log d|))$，一、二导分别 $O(d^5(1+|\log d|)^2),O(d^3(1+|\log d|)^3)$；原折点的 $W_*''$ 连续，固定有限段真流/端线可由物理一阶式逐步求导。固定 $m$ 的真锥尾参数导可和。隐函数定理给 (3) 在某一非零实区间上精确保 $m=2,3$ 两端相合，$s_i(0)=s_i'(0)=0$。若某个 $C^2$ 拼点没有第三导数，并不需要 (3) 作为 $C^2$ 径空间中的 $C^1$ 曲线：匹配与 (1) 仅用物理 $W,W'$ 的参数导和上述真锥尾支配。材料自身仍 $C^2$，相对真坡的 $C^2$ 范数可连续逼近零。可收小区间保持 $\beta\ne0$ 与原其它物理严格余量。

要在每个邻点而非只在 $t=0$ 保 (1)，记
$$
 X_t=X/(1+tX'),\quad g_t=t h+s_1G_1+s_2G_2,\quad
 h_t=\partial_t g_t-X_t g_t'.
$$
则 (3) 的真导是 $\partial_t W_t=X_t W_t'-X_t' W_t+h_t W_t$。在紧接带上 $X_t\to X,\ h_t'\to h'$ 一致，$s_i'\to0$，且 $\min\omega>0$，故在所有固定补偿窗口及接带真正逐点 $\Psi_t\ge c\omega$。这依赖已设计的基点严格余量；仅有两个低角积分恒零不足以推出该逐点门。

真两帽上 $h_t$ 仍为常，记 $L_t=X_t'-X_t/r=L/(1+tX')-tXX''/(1+tX')^2$。由 (2)，$L_t/L=1+O(|t|d^5(1+|\log d|))$，其径导 $O(|t|d^3(1+|\log d|)^2)$（用 $L'/L=O(d^{-2}(1+|\log d|))$）。去掉相应端正倍后 $W_t/W_*=1+O(|t|d^7(1+|\log d|))$，径导 $O(|t|d^5(1+|\log d|)^2)$，由实际重标 $S_t-r=O(t d^9)$ 与对数坡逐导即得。因为 $rW_*L\asymp\pm d^{13}$ 且其导准确为 $-r^2\omega$，两相对比值的误差及其导乘原量只损 $o(1)\omega$，故两帽全部真胞上亦有 $\Psi_t\ge c\omega$。中间的有限剩余区间由连续性处理。$(W_t h_t')'$ 紧支有界，$|(X_t\omega)'/\omega|+|h_t|\le C$。因而在全实参数区间、任意 $j\ge M$ 足大及 $|E|\le1$，(1) 点对点的角势和真实质量归一给
$$
 \partial_tE\ge c j^2 .
$$
没有按角模或能值重置这条材料曲线，也没有为任何 $j$ 截去真实深帽。

## 3　同一参数上的全轴谱与真对数损失

对固定 $j$ 的真稳定线自伴算子 $A_j=\omega^{-1}[-(W f')'+j^2 W'f/r]$，沿全曲线谱窗 $|E|\le1$ 的有向穿越数至多 $Cj$。给出实际尺度以免以紧子段代替整帽。第 $N=N_0+\lceil60\log_2(2+j)\rceil$ 胞的两端真稳定线有 $F$ 非零、符号可固定，其物理初角有共同半圆提升。沿两侧直到同一中央纬，取状态 $(f,\ell W f'/(jW))$，$\ell\asymp\sqrt{d/(1+|\log d|)}$，它就是 $(f,\ell f'/j)$；在任一肩其角速度受 $Cj(\ell^{-1}+\ell|W'/W|)+C[1+d^{-1}+|W'/W|]$ 控制，能量项 $|E|\ell\omega/(jW)$ 有界。R734 真实每胞 $\int|W'/W|\le C(1+n)$，(3) 的端常数及 $C^1$ 比值保持此界。前一密度全径可积，后一密度在截至 $N$ 各胞总计 $O(N^2)$。$\ell'/\ell$ 包在 $C/d$，无需在每个肩跳变尺度。因此两个相位和真实中央比较的有向整数绝对值 $\le C(j+N^2)\le C'j$。参量穿越与能量穿越的号由 (1) 和真 $\int\omega f^2$ 一致，各可能整数至多一次。R795 同样的真实端线连续性、紧预解和单根微分适用。

在同一小实区间给 $t$ 归一 Lebesgue 测度，记 $d_j(t)=\operatorname{dist}(0,\operatorname{spec}A_j(t))$。对 $0<z\le1$，真实密度变化及上项计数给
$$
 {\mathbb P}\{d_j(t)<z\}\le C z/j,\qquad
 {\mathbb E}\log^+(1/d_j)\le C/j .                                         \tag{4}
$$
后式对 $z=e^{-y}$ 积分得到。故几乎每个同一材料参数，对**每个** $\epsilon>0$ 均有 $d_j(t)\ge c(t,\epsilon)j^{-\epsilon}$，且 $\sum_j j^{-\epsilon}\log^+(1/d_j(t))<\infty$。先对可数个 $\epsilon=1/l$ 用 (4) 的可和界、Tonelli 与可数交，再取其余正数；有限真根的零参数为零测，有限低频可缩原球保原 R788 的排零。由自伴谱距得全径 $L^2_\omega$ 逆 $O_{t,\epsilon}(j^\epsilon)$。没有说其连续二径导的全部旧物理权也只损 $\epsilon$ 个角导，R795 的径导估计仍需为胞内尺度付相应有限幂。各模共用一个 $t$，推论不靠独立性。真实 $\sum j^{-1}\log^+(1/d_j)<\infty$ 尤其比每模单给一个大幂更强。

## 4　真正非轴试面的同一流与高角块

取 R804 的真倾内帽、水平外帽和小的共反射试场 $v_*$；连同足够角导，$v_*,v_{*,r},v_{*,rr}=O(\delta d^{10},\delta d^9,\delta d^6)$。若要依赖参量的经典微分可先取分段更光滑的真试场；下述输运后的表达只用这些实物导。现在随同一 (3) 正确选择有限试件
$$
 v_t(r,\varphi)=e^{g_t(r)}v_*(S_t(r),\varphi),\quad
 u_t=[1+(\cos\theta-1)\zeta]Z_{W_t}
        -\zeta r\sin\theta\cos\varphi+v_t-Z_{W_t}(b),
 \quad Z_{W_t}(r)=\int_{r_c}^rW_t .
$$
这里是具体一条选材/试件路径，未假定任意 Newton 生成的未知试件会作这个输运。每个参数有实际两硬帽；物理局部应保持正投影。用 R804 的三系数 $A,B,C$。同一变量替换 $s$ 给有效径、混、角导为 $\mathcal D A+X_t'A,\ \mathcal D B,\ \mathcal D C-X_t'C$，其中 $\mathcal D=\partial_t-X_t\partial_r$。$h_t f$ 是合法的同一角带测试。减去各自 $h_t A,h_t B,h_t C$ 后，零阶附项为 $[(A h_t')_r+(B h_t')_\varphi]/2+E[\omega h_t+(X_t\omega)']$。真正零阶大项仅在固定紧段。下文 $X=X_t,h=h_t,W=W_t,v=v_t$。

内外真帽定义 $k=\sin\theta\cos\varphi,\ c=\cos\theta$（外端 $k=0,c=1$），$s_\theta=c+kW$。轴刚转部分准确为 $(W,0,W'/r)s_\theta^{-2}$。$\mathcal D W=(h-X')W,\ \mathcal D W'=hW'+(h'-X'')W$。内真帽 $h=0$，由 (2) 及邻点的 $L_t$ 公式有 $|X'W|\le C\omega$，故 $|\mathcal D(s_\theta^{-2})|\le C|\theta|\omega$；外真帽这个导为零。所以刚转角系数的主变分是 $s_\theta^{-2}\Psi_t$，余量 $O(|\theta|\omega|W'|)$；径系数余量 $O(|\theta|\omega W)$。这一步不能把倾角引起的世界法向投影当常数。

对 $v$ 附项，在帽上 $\mathcal D v=h v,\ \mathcal D v_r=(h+X')v_r,\ \mathcal D v_{rr}=(h+2X')v_{rr}+X''v_r$；$\mathcal D(1/r)=X/r^2$。按 R804 的真公式
$$
 (A,B,C)=\Sigma^{-3/2}
  \left(Ws_\theta+v_r+(1+W^2)v_{\varphi\varphi}/r,\
   -(1+W^2)(v_{r\varphi}-v_\varphi/r)/r,\
   [W's_\theta+(1+W^2)v_{rr}-WW'v_r]/r\right).
$$
外帽 $\Sigma=1+O(\delta Wd^9+\delta^2d^{18})$，其输运导也 $O(\delta d^{12})$；内帽 $\Sigma-s_\theta^2=O(\delta d^9)$，其扣去刚转的输运导 $O(\delta d^{17})$，因为 $h=0$。在外帽真实常倍 $e^{g_t}$ 同乘 $v$，所以 $\mathcal D v_r-hv_r=X'v_r$；若只改材料而固定该外帽余高，此处反会留下 $O(\delta d^9)$ 的无号径项。逐项核径余量时 $|X'|d^9\le Cd^{17}\le C\omega W$，$W^2d^{10}\le C\omega W$。混项的 $W^2d^9,\ |X'|d^9$ 均 $\le C\omega\sqrt W$。角项中 $W^2 d^6\le C\omega,\ |X'|d^6+|X''|d^9\le C\omega,\ |WW'|d^9\le C\omega$；在内帽用 $O(\delta d^9)$ 乘角势 $\Psi_t=O(\omega)$。因此有效变化扣 $h$ 后，在深帽满足
$$
 |{\cal R}_A|\le C(\delta+|\theta|)\omega W,\quad
 |{\cal R}_B|\le C(\delta+|\theta|)\omega\sqrt W,\quad
 |{\cal R}_C-s_\theta^{-2}\Psi_t|\le C(\delta+|\theta|)\omega .
$$
在固定紧段把 $s_\theta^{-2}$ 换 $1$，所得同类界由实际两径导公式及中央锚 $r_c$ 的紧段材料积分连续得到。新增零阶紧项$\le C\omega$。物质 $\omega f$ 亦仍属同角带；由原谱形式、$A\asymp W,\ B^2/W,|C|\le C,\ W(\omega'/\omega)^2\le C$，真实闭端分部积分与 Cauchy 不等式给
$$
 \int \omega W |f_r|^2\le C\int\omega(|D_\varphi f|^2+|f|^2),\qquad |E|\le1.
$$
包含 $\omega' B D_\varphi f\cdot f$ 的实交叉项因 $|B|\le C d^9$ 同样受控。取 $\delta+|\theta|$ 足小，选固定 $M$ 大以吸收零阶项，对任意 $M\le m\le |j|\le J$ 的反射角空间及其整个真近零本征空间有
$$
 \dot E\ge c\int\omega |D_\varphi f|^2\ge c m^2\int\omega|f|^2 .
$$

一条谱窗的总穿越数 $\le C J[J+(1+\log J)^2]\le C'J^2$。具体把 R804 的真 Lagrange 帧径通量 $y=A f_r+B D_\varphi f$ 用共同正实尺度 $\ell y/(JW)$ 来读；其空间仍是 Lagrange，因为缩排均为标量。$A$ 为乘子在该角空间的真正压缩逆，$\|A^{-1}\|\le C/W$，$\|B\|/W\le C$，$\|C\|/W\le C(1+|W'/W|)$。两 Hamilton 式给单位角态生成元积分至多 $C[J+(1+\log J)^2]$，逐项如第三节，$\ell J B^2/W^2$ 也可积。物理真锥初截读入仍有所述全角非奇异 $f$ 投影；选 $N_0+60\log_2 J$ 后起算即可。酉帧相位的导乘角维 $\le J$。参数、能量穿越的同号重数及无穷实端紧预解完全如 R804，故对同一条实际曲线有
$$
 {\mathbb P}\{\operatorname{dist}(0,\operatorname{spec}L_{m,J})<z\}
       \le C z J^2/m^2,\qquad0<z\le1.
$$
对 $J=2^n,\ m=J/2$ 用可和 $z_n=c(1+n)^{-2}$，得到一张材料同时让所有这些真实非轴全径高角壳的 $L^2_\omega$ 逆至多 $C(1+\log J)^2$。对固定 $m=M$ 同时用 $z_n=c J^{-2}(1+n)^{-2}$ 得全高前缀逆 $\le CJ^2(1+\log J)^2$。可与第三节的几乎处处轴结论交。有限个较小的角块可在同一小区间避开其横截的零点；若需同一固定常数，可用所有充分大块的可数并集估计。各 $L_{m,J}$ 仍是角上的压缩、径上的完整两真帽算子。没有由这些壳界推出无限非轴方程的完整逆，也没有把 (3) 选材曲线当一条固定 $g$ 的柔性运动。
