# R819　从母面的真实诱导度量到目标度量的全材料设计同伦

在定向环带使用固定物质坐标 $(r,\phi)$，$\phi$ 周期 $2\pi$。$F_0$ 是已辨认物质标记的实际 $C^2$ 母浸入，$g_0=(dF_0)^TdF_0$，目标为 $g_*=m(r)^2dr^2+r^2d\phi^2$。两开硬帽有各自固定的材料标识。下文调用的混合角导来自每个实际位置的定义。R809 接 R799 第 2 阶段第 13 轮真正接纳的 934 个参数。R799 原 79 次接纳、27496 列、79 次完整谱与 90783 个单位独立保留。R809 后继应选其真正已付实体并保留费用。本文没有 R819 的数值终态。

## 1　两个真深帽在设计终端都实现同一目标

R773 的 fixed_rows 在两真切口之外采用原 w_actual 及实际半径比例。matter 只在中央的两个 MID 子区调整谷参数。因此 R810 针对原 R745 帽证明的局部全角端口适用；中央的新谱核、极限倾角或间隙须另证。在各硬帽的真法向框，给 R810 权球内的小稳定序列 $a_s$，所有 $|j|\ge2$ 的输入均保留，正负频共轭。三个低频按硬帽的零余迹和有号双积分确定。由真非线性解、水平发展和周期锚得到实现 $g_*$ 的局部实物 $H_{s,*}$。两侧可用非零二、三模开始；每个帽的非齐高谐波仍在。实际调用端口需绑定新幅、真实正分母、全角尾估计及全部新费用。没有由局部两帽取得中央相接。

在同一硬件框写母帽 $H_{s,0}$，以同一平开盘把两帽的位置和两阶材料迹对齐。每侧选两条不同正深度截圈，其间真实环带可同时读取两个实物。较深圈作中央计算边界，较浅圈以前结束渐变。两侧重叠带互不相交。这样不必把 R810 帽延伸到无证半径。若要使用较远切口，需另付真实 Cauchy 延拓。令
\[
 D_s=H_{s,*}-H_{s,0},\qquad H_{s,\lambda}=H_{s,0}+\lambda D_s,\quad 0\le\lambda\le1.
\]
固定径函数 $0\le\chi_s\le1$，在整个真帽及中央边界的开邻域等于一，在重叠带结束以前等于零。定义
\[
 g_\lambda=(1-\lambda)g_0+\lambda g_*-
       \lambda(1-\lambda)\sum_s\chi_s(dD_s)^TdD_s.                          \tag{1}
\]
在帽区展开平方即得 $g_\lambda=(dH_{s,\lambda})^TdH_{s,\lambda}$。过渡区将 $g_{\rm conv}=(1-\lambda)g_0+\lambda g_*$ 与 $g(H_{s,\lambda})$ 以 $1-\chi_s,\chi_s$ 作凸组合。确保全域正定的一项可验充分门是 $\|dD_s g_0^{-1/2}\|_{\rm op}\le q<1$。真正硬盘相同且两表面 $C^2$，故趋硬边时 $dD_s\to0$，足深的既有真环可满足。指定较大半径时须实际支付此界或直接证正定。每个 $\lambda$ 的允许刚姿 $Q_s(\lambda),c_s(\lambda)$ 与物质坐标无关，加到整帽不改 (1)。取起点为原安装，最终真握持与位姿另验。$\lambda=1$ 对所有帽幅和刚姿均给相同 $g_*$。$\lambda=0$ 是原 $g_0$。沿途是设计参数；只在终端真正实现目标后另求固定 $g_*$ 的物质相位族。

原帽若只有与 $g_*$ 相差约 $10^{-8}$ 的有向上界，单钉两截圈不能将其中整个实物变成准确等距。这里给出可独立精化的目标帽。R810 的小球存在与解析性本身也不是本次实数幅的数值六迹。后继务须同时求两侧稳定幅、真实端迹、中央全角差与帽姿。

## 2　固定物质角的三行与全变分

写 $g_\lambda=E\,dr^2+2H\,dr\,d\phi+G\,d\phi^2$，令 $\Lambda=\sqrt G,\ V=H/\Lambda,\ U=\sqrt{E-V^2}>0$。取同向正交框 $P,T,N=P\times T$。设 $X=UP+VT,\ Y=\Lambda T$，则其 Gram 是 (1)。对实际母面 $T_0=F_{0,\phi}/\Lambda_0,\ P_0=(F_{0,r}-V_0T_0)/U_0$。写 $A_i=P\cdot T_i,\ B_i=N\cdot T_i,\ C_i=N\cdot P_i$，$i=r,\phi$。向量 $\mathcal C=Y_r-X_\phi$ 在 $P,T,N$ 的三个分量恰为
\[
 \Lambda A_r-U_\phi-VA_\phi,\qquad
 \Lambda_r+UA_\phi-V_\phi,\qquad
 \Lambda B_r-UC_\phi-VB_\phi.                                               \tag{2}
\]
这使用 R687/R809 已有物质标架的可积性；此次实质是非等距母面在自己的诱导度量上确切零残差、两真帽一同变化以及同位差值发展。式 (2) 不除 $A_\phi,B_\phi,\Lambda_r-V_\phi$ 或曲率。设 $\delta R=[\xi]_\times R$，则每个真实方向都满足
\[
 \delta\mathcal C=\xi\times\mathcal C+\xi_r\times Y-\xi_\phi\times X+
     \partial_r(\delta\Lambda\,T)-\partial_\phi(\delta U\,P+\delta V\,T).    \tag{3}
\]
其中 $\delta\Lambda=\delta G/(2\Lambda)$，$\delta V=(\delta H-V\delta\Lambda)/\Lambda$，$\delta U=(\delta E-2V\delta V)/(2U)$。对设计 $\partial_\lambda g_\lambda=g_*-g_0-(1-2\lambda)\sum\chi_s(dD_s)^TdD_s$。对帽幅的变分另有 $-\lambda(1-\lambda)\sum\chi_s[(d\delta D_s)^TdD_s+(dD_s)^T d\delta D_s]$。刚体方向另保世界角速度、端圈位移。若两实边的 $Y$ 已等于其真实切向，$\int\!\int\mathcal C\,dr\,d\phi=0$ 由两端圈闭合及 $X$ 周期得到。此恒等式不删除其余完整物质行或任何实际自由列。

正截圈的框与其真实一径迹可以准确接合。于同一已知重叠区，令 $R_{\rm cap}(r,\phi,\mu)$ 为实际 $c_s(\mu)+Q_s(\mu)H_{s,\mu}$ 的定向切框，用真物质两切向正交化。在截圈邻域取 $\zeta_s=1$，于离开重叠区之前平滑变零。背景旋转取
\[
 R_{\rm cap}(r,\phi,\lambda\zeta_s(r))R_{\rm cap}(r,\phi,0)^T,
\]
重叠区之外用单位。计算 $R_{\rm cap}$ 时先在固定 $\mu$ 取位置切向，再代入 $\mu=\lambda\zeta_s$。真实 proper 姿态给连续路径，无须每圈任择对数。截圈处 $\zeta_s$ 恒一，让额外的自由旋转仅在圈上钉单位与一径导零，在开中央仍可变。从 (1) 在该圈的开邻域等于帽度量，得 $X,Y,X_r$ 的端值都与帽相合。若实际离散空间只钉旋转值而未钉径迹，三项真端差必须保留。

## 3　同位差值发展、位移与六迹

中央正截圈为 $a,b$，当前两帽的位置相对 $F_0$ 的实位移为 $A_i(\phi),A_o(\phi)$，置 $D=X-F_{0,r}$。在同一物质标定义
\[
 F_i=F_0+A_i+\int_a^rD\,ds,\qquad
 F_o=F_0+A_o-\int_r^bD\,ds,\qquad
 \Delta=F_i-F_o=A_i-A_o+\int_a^bD\,ds .                                    \tag{4}
\]
$\Delta$ 是整个物质角上的世界向量函数。取 $\zeta(a)=1,\zeta(b)=0$，各端邻域平直，定义实际受检实体 $F=F_o+\zeta\Delta$。它达到两帽的真实位置。$F_r=X+\zeta'\Delta,\ F_{rr}=X_r+\zeta''\Delta$，故端框和径迹匹配时有两端全部六迹。其余三项为
\[
 F_{r\phi}=X_\phi+\zeta'\Delta_\phi,\quad
 F_\phi=F_{0,\phi}+(A_o)_\phi-\int_r^bD_\phi\,ds+\zeta\Delta_\phi,\quad
 F_{\phi\phi}=F_{0,\phi\phi}+(A_o)_{\phi\phi}-\int_r^bD_{\phi\phi}\,ds+
                \zeta\Delta_{\phi\phi}.
\]
连续式所用的实际混合角导须可积。R810 帽在较小的正角宽上有此正则；中央的额外角导也须从定义它的同一位置取得。

令 $b_o=(F_0(b)+A_o)_\phi-Y(b), b_i=(F_0(a)+A_i)_\phi-Y(a)$，则
\[
 d_\phi=F_\phi-Y=(1-\zeta)\left[b_o+\int_r^b\mathcal C\,ds\right]
       +\zeta\left[b_i-\int_a^r\mathcal C\,ds\right],\qquad
 d_r=F_r-X=\zeta'\Delta .                                                     \tag{5}
\]
所以 (2)、$b_i=b_o=0$、$\Delta=0$ 给实现 $g_\lambda$ 的本实体。反之，若指定 coframe 本来就是满足两真姿态的 $dF$，它必须满足这些关系。令 $L=[(d_r-(V/\Lambda)d_\phi)/U,\ d_\phi/\Lambda]$。实际相对 Gram 的算子范数至多 $2\|L\|+\|L\|^2$，因目标两列作同样变换恰为 $[P,T]$。实际观测还应由同一 $F$ 读三 Gram，以三二阶导及真实单位法向读双曲率，检两个刚件与环带混对、两框正图、固定握持与宏观支撑。

在数值或带界实现可用
\[
 D=(Q-I)F_{0,r}+Q[(U-U_0)P_0+(V-V_0)T_0]
\]
计算，$Y-F_{0,\phi}$ 同理。$\lambda=0$、原帽姿和零自由旋转时，两源取同一个原件的同一位置。$D,\Delta,A_s$ 在积分以前准确为零，不作已分别积分的大数相减。这样无论选哪个径步与角阶都在原标逐项复原 $F_0$ 的六迹。

有限代表可在真物质角上取 $D,D_r$ 的周期三角插值，径以这两迹构造三次 Hermite 场 $\widehat D$。在 (4) 使用它的同一个样条原函数。所有五导来自实际 $\widehat F$。中央供应方在原标先取同一位置的两阶，再对新速度增量取有限插值。若 $e=\widehat D-D$，(5) 的两差须加
$e+\zeta'\int_a^b e$ 与 $-\int_r^b e_\phi+\zeta\int_a^b e_\phi$。二阶还产生真实 $e_r,e_{\phi\phi}$ 和端修量。各离散或有向界另计；不能把离散采样误差当连续恒零。若截圈有限插值未逐角复原真实径迹，可加两个真实端窗
\[
 w_s(r)\big[(r-s)B_s(\phi)+(r-s)^2 C_s(\phi)/2\big],\quad
 B_s=(H_{s,\lambda})_r-\widehat F_r(s),\quad C_s=(H_{s,\lambda})_{rr}-\widehat F_{rr}(s).
\]
这里用安装后的帽迹，端窗在本端近处恒一，在另一端消失。位置与一、二径迹因此准确相接，角导来自同一式；实际计算要有 $B_s,C_s$ 必需的角导。修前的两组差也应按原件保留，三 Gram、曲率与整壳须读补窗以后的同一实体。

准确起点只是设计的一个实际输入。终端的全深帽稳定序列、两正截口及全部中央模式仍须共同匹配；有限读数又需要随空间精化和连续证书。没有由 (1) 本身授予同一 $g_*$ 的宏观等距族。
