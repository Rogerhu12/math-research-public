# 第五球的空间径向变化与固定诱导度量

## 球内的实际初形与末形

设 $X$ 为当前真曲面，$\xi=|X|^2$，$n=X/|X|$。在同一真实初面和随后各相上用两组环境位置场
$$Y=\bigl[1+w(z^2)\sum_{j=1}^2\alpha_{tj}(n)(1-\xi/L_j^2)_+^3\bigr] X.$$
$w$ 是从 $h_0^2$ 至 $h_1^2$ 的五次非降窗，中央硬腰与柱的一个开邻域逐点固定。每组 $\alpha$ 用17个球面正分割权及七个线性时间结点。较大球半径为 $1.82$，其初时所有系数精确为零。南帽由北帽镜像，原点附近为恒等图。径向导数关于每个 $\alpha$ 的系数，在 $x=|X|^2/L_j^2<1$ 时是
$$w(1-x)^2(1-7x)+2z^2w'(z^2)(1-x)^3.$$
它在 $-32/49$ 与 $1+15h_1^2/[4(h_1^2-h_0^2)]$ 之间。用这两端检查两个场的最坏负部之和严格小于一，就给全空间正径微分同胚。这个负部上界关于系数凸，故时间结点的严格界传到整时。

若原初面全部位置半径上界为 $S$，令 $2L_1\le D_\mathrm{cap}$ 且 $S+L_1\le D_\mathrm{cap}$。初时移动的点仍严格留在小支撑球内，未动的两点维持原初径，因此新初径不超过 $D_\mathrm{cap}$。程序以原629曲面的中心半径、归一尺度及114的三组真位移给出 $S$ 的有理上界。在初材凸组合的每一正基函数行，同时包入精确组合系数和储存的实际行和、三维矩；另包共同样条及真实水平纤维的位置。之后实际垂直剖面给 $|z'|\le |z|$，初纤维的正组合仍在该中心球。该保护只约束初物，较大的末帽仍能改变。宏观腰标和去标直径见证沿用既有[同一条真实腰](R940-the-signed-changing-waist-of-the-fifth-sphere-has-a-free-registration-path-and-rolling-width-test.md)。

## 径长与固定度量的有限误差

给定一个空间方向图 $n$ 及其角度量 $B=n^*g_{S^2}$，正径长 $\rho$ 的完整第一形为 $G=\rho^2B+d\rho\otimes d\rho$。只要 $G>0$ 就有 $B\ne0$ 且 $\lambda_{\max}(G^{-1}B)=1/\rho^2$；后式把 $G$ 白化后，由秩一差直接得出。因此对已实现的初诱导度量 $g$，设 $\ell=1/\lambda_{\max}(g^{-1}B)$。若 $(1-\epsilon)g\preceq G\preceq(1+\epsilon)g$，则
$$(1-\epsilon)\ell\le\rho^2\le(1+\epsilon)\ell.$$
对任正则材路径 $\gamma:p\to q$ 还必须有
$$
\sqrt{(1-\epsilon)\ell(q)}-\sqrt{(1+\epsilon)\ell(p)}
\le\int \sqrt{[(1+\epsilon)g-(1-\epsilon)\ell B](\dot\gamma,\dot\gamma)}\,ds .
$$
点态上界来自 $d\rho\otimes d\rho=G-\rho^2B$。反向同样成立。在小特征线上，右端就是 $\sqrt{2\epsilon}L_g(\gamma)$。白化实际 $g$ 后取 $B$ 最大特征值也适用于方向图秩一的地方。

每条正则闭材圈 $\gamma$ 上有 $\rho\circ\gamma$ 的极大点，此处 $d\rho(\dot\gamma)=0$。因此圈上至少一处满足
$$(1-\epsilon)g(v,v)B-(1+\epsilon)B(v,v)g\preceq0,\qquad v=\dot\gamma.$$
逐角证明该矩阵始终有正特征值，就能排除全部正径选择。程序以初面和三个非零时刻的真实两喷选择短弧，直接重建同一注册下的端点与九个积分内部节点，并给出纬圈最弱角点。有限站与九点求积只选候选，必须另包全弧或全角才构成严格反证。相同的 $\ell$ 还给出真物理建议，把 $\sqrt{\ell}/|X_t|-1$ 拟合到上述两球的角系数，直接回算真实端和所有中时的两签与三Gram。随后内层初系数也释放，所比度量是这个新初面的真实诱导度量。

## 三时共用一个初径 Hessian

在方向图微分秩二处，若各相正径补全严格等距而初径 $\rho_0=e^f$ 也待选，记 $p=df$、$A=B_0+p\otimes p$。令 $\ell_t=\lambda_{\min}(B_t^{-1}A)$，则 $\rho_t=e^f\sqrt{\ell_t}$。若两个特征值分开，取 $B_t$ 单位小特征向 $e_t$，取 $k_t\otimes k_t=A/\ell_t-B_t$。有 $d\log\rho_t=\pm k_t$。对一般化小特征值求导，任一共同无挠背景联络都给
$$p(e_t)\nabla p(\cdot,e_t)=\ell_t(\pm k_t-p)-\tfrac12(\nabla B_0-\ell_t\nabla B_t)(\cdot,e_t,e_t).$$
两个线性独立 $e_t$ 的方程给 $\nabla p$ 的两列，对称性及第三个时刻再约束同一矩阵。若 $p(e_t)=0$ 则对应右端必须为零。新的程序在当前真实初径的梯度上遍历三时的八种符号，再以共同对称矩阵拟合，额外核对原初径的真实 Hessian。全部方向两喷先在同一材料坐标系拉回。该微分相容量没有被用作有限 $C^0$ 谱误差的下界。

## 壳厚、角各向异性和整个法管

闭嵌入物的有界体若含原点，边界在 $a\le|X|\le R$ 且双侧 reach 至少 $r$，则外法向 $N$ 给
$$|X-rN|\le R-r,\qquad |X+rN|\ge a+r.$$
内切球在有界体里，外切球与 $B_a$ 内部不交；端半径可由严格小球取极限。故 $4r X\cdot N\ge(a+R)(2r-R+a)$。当 $R-a<2r$，设 $C=(a+R)(2r-R+a)/(4rR)>0$。径向投影成局部微分同胚，紧致和球单连通给出全域单张。在材料角度量 $B$ 下有 $|d\log\rho|_B^2\le C^{-2}-1$，故 $\rho^2B\preceq G\preceq\rho^2B/C^2$。对共用 $1\pm\epsilon$ 窗的两时，
$$C_sC_t\sqrt{\kappa(B_s^{-1}B_t)}\le(1+\epsilon)/(1-\epsilon).$$
如果各相下界相同，令 $r_*$ 为所有 $\widehat B_t=B_t/\sqrt{\det B_t}$ 在距离 $\tfrac12\log\kappa$ 下的最小包圆半径，则 $C\le\exp(\operatorname{artanh}\epsilon-r_*)$。这个有限精度窗仅用一导。壳厚与 reach 必须由同一个物理补全实现。

每相还在镜面对称平面上可动的一个星心 $O$ 处检查[整管正支撑条件](R940-a-monotone-vertical-change-of-a-complete-cap-has-exact-affine-Gram-and-convex-finite-focal-constraints.md)。若整个曲面上 $(X-O)\cdot N\ge r$ 且两签焦均通过，则各 $|s|<r$ 的正则偏置层仍对 $O$ 有正支撑，沿每条射线 $\partial_s\rho=1/(N\cdot u)>0$，故整法管无远足自交。实际计算包括帽内点、腰与极点；有限点的最小支撑仅供下一步选位置。若用变化后的星心作角度量壳宽比较，须从该新方向图重算 $B_t$。

## 腰侧焦峰与外层初度量

从已取得的水平改形实物取 $0<y\le .19$ 的十三个时间截面与完整各纬圈的真实二喷，在小正高度处选择两主率绝对值较大的位置，另立较窄的竖向过渡窗。其宽度 $\delta$ 一次选定在 $[.0075,.14]$，权重乘 $\min(1,(\delta/.21)^2)$，保留同一初物与各相的全部二喷。球面权使用 $(x,y,|z|)/|X|$；在 $z=0$ 的一个开邻域环境图是恒等。沿每条射线，球面权固定，所以正射线导数的有理检查也适用于这一层。

将初时所有半径 $1.82$ 的外层系数从零放宽为非正。初腰的两个对径材料点有相反的水平坐标，这是原六喷腰迹仅含奇角频的直接结论。把这两点及其关于水平中面的镜像取平均即得原点。因此原点在实际初面凸包内，后加的各层在这条腰上保持原位置。初相中半径不小于 $L_1$ 的点沿原射线移入 $[0,X]$，任意两点仍落在原初面凸包内。小球的边界沿每条射线向内或不动，径向严格单调使整小球映入自身。两点都在小球时以 $2L_1$ 为径上界，一内一外时以 $L_1+S$ 为上界。选用原初径预算 $D_\mathrm{cap}$ 同时控制这两个量，便能改变初相外围的真实诱导张量，而整初物的直径仍不超过 $D_\mathrm{cap}$。其他相的同一层可取双号系数，仍逐新物核其焦点、法球及完整三Gram。


程序还区分由真初面命名的纤维端点与实际保存的数值坐标。若第 $i$ 个浮点端点到该真端点的外包误差为 $\eta_i$，其镜像的误差相同，相应整条竖线段在原凸包的 $\eta_i$ 邻域。设初时该纤维的正权上界为 $w_i$。整个实际初面的凸包误差至多 $\eta=\sum_i w_i\eta_i$。用初面原有向位置和分段正平方斜率的真积分只核这些端点，把字面初径预算取作 $D_\mathrm{cap}+2\eta$，并在新预算下重价焦、两足和双宏。若初时没有采用纤维位移，此修正严格为零。


### 平方尺度的有限度量窗

正射线场也可由 $Y=\sqrt u\,X$ 定义，$u>0$ 是有限物理控制的仿射函数，允许依赖完整世界位置。对任材料切向 $v$，置 $T=dX(v)$ 和 $\ell=du(v)$。真实三Gram的方向值是
$$G_u(v,v)=u|T|^2+(X\cdot T)\ell+\frac{|X|^2}{4}\frac{\ell^2}{u}.$$
该函数在 $(u,\ell)$ 上凸。取父态 $q=\ell_*/u_*$，把 $\ell^2/u$ 换为 $2q\ell-q^2u$ 得到全可行域上的仿射下支撑；舍掉的量恰为 $(\ell-qu)^2/u$。两端都放开时，$(1+\epsilon)G_0^{\rm lin}-G_t\succeq0$ 与 $G_t^{\rm lin}-(1-\epsilon)G_0\succeq0$ 是有限步的真实充分窗。每个方向只剩一个旋转二阶锥。若初度量已固定，其上窗本身就是精确凸窗。

对上述 $\alpha(n)w(z^2)(1-|X|^2/L^2)_+^3$ 基，正径导数由 $u+(|X|/2)\partial_{|X|}u>0$ 给出。控制的系数为 $w(1-x)^2(1-4x)+z^2w'(1-x)^3$，$x=|X|^2/L^2<1$。它介于 $-1/4$ 和 $1+15h_1^2/[8(h_1^2-h_0^2)]$，因此同一组有理系数可同时查整射线和有限三Gram，焦与远足仍在具体世界上核算。

具体取材料框并以旧初 Gram 白化，令 $\ell=du$、$c_i=X\cdot X_i$、$\mathcal L=uG_X+(c\ell^\top+\ell c^\top)/2$。上窗的整个 $2\times2$ Loewner 不等式可用一个仿射 $3\times3$ 块
$$\begin{pmatrix}(1+\epsilon)G_0^{\rm lin}-\mathcal L_t & |X_t|\ell_t/2\\ |X_t|\ell_t^\top/2& u_t\end{pmatrix}\succeq0.$$
下窗的左上块是 $G_t^{\rm lin}-(1-\epsilon)\mathcal L_0$，边列是 $\sqrt{1-\epsilon}|X_0|\ell_0/2$。真实正径下其 Schur 补与两个有限步充足窗相等，只需每足分离两个三阶矩阵的最小特征向。程序把原先已实际受理的径向世界写成 $u_*=(1+A)^2$，再加七个真实时间结点的仿射平方尺度，零控制严格复现同一实体。

定义 $N=X_1\times X_2$，$H=X\cdot N$，则新叉积 $N_u=uN+\tfrac12[u_1X\times X_2+u_2X_1\times X]$ 对 $u,du$ 仿射。沿任意材料方向，令 $\ell_v=du(v)$，可直接算得
$$\frac{N_u\cdot Y_{vv}}{\sqrt u}=N_u\cdot X_{vv}+\frac H2u_{vv}-\frac{3H}{4u}\ell_v^2.$$
对父法向选一个 $\beta>0$，仿射条件 $\widehat N_*\cdot N_u\ge\beta(u+u_*)/(2\sqrt{u_*})$ 确保 $|N_u|\ge\beta\sqrt u$。随后两号曲率内窗中 $\ell_v^2/u$ 的系数为 $(\beta|X|^2\mp3rH)/4$。正系数用父态切支，负系数原样保留为一个 Schur 块。每站由两个度量块、两个焦块和一个法向量下界同时求物理时间系数；零步则直接对完整父物的一二形复核四块。最终仍用新世界的实际两喷、所有保留远足和全部独立采样验收。

固定这个时间截面的候选星心 $O$，则新法向支撑分子正好是 $u^{3/2}H-O\cdot N_u$。当 $H\ge0$，取 $u^{3/2}$ 的父态切线 $T$；当 $H<0$，取它在整个控制箱正范围内的割线 $T$。要求 $r|N_u|+O\cdot N_u\le H T(u)$ 又是一个有限步二阶锥。径向尺度的方向依赖不妨碍这条恒等式。若在完整闭面上验证同一相的全部支撑及双号焦窗，即由偏置层的正星图给出同相整管。计算时把这一项当作带明示松弛的形状方向，另价帽内、腰、极与远足。

对实际有序远足，还可直接比较两个半径。令初足世界位置为 $X$，另一足为 $Z$，$k=\sqrt{u_q/u_p}$。在上面的正面积窗 $|N_u(p)|\ge\beta\sqrt{u_p}$ 内，两号真 Federer 足均由下面两个多项式的非负性保证：
$$P_\sigma(k)=\beta u_p|kZ-X|^2-2\sigma r[kN_u(p)\cdot Z-u_pH_p],\qquad \sigma=\pm1.$$
$k^2$ 是同一组时间系数的两个仿射正量之比，控制箱上的极值出现在顶点。逐相只用相邻两个时间系数，至多四顶点即可锁定 $l\le k\le h$。要求 $P_\sigma$ 在这整个区间非负，对物理系数是凸约束；实际分离时把该一元二次式的极小点截到 $[l,h]$，失败即得一条仿射切面。保留足来自两签法球中心和真正反射半帽，求解前逐签用原物的直接有序弦比复核多项式。有限足之外仍作独立搜索。


## 从立体角密度控制整个闭面的半径比

取两相各自的星心作为原点，在同一材料坐标写 $X_i=\rho_i n_i$、$b_i=dn_i^\top dn_i$，假设 $\rho_i>0$ 且两张球图均为微分同胚。令 $J=dA_{b_t}/dA_{b_0}$。如果 $\kappa^{-1}G_0\preceq G_t\preceq\kappa G_0$，则整闭面上的 $q=\rho_t/\rho_0$ 满足
$$\frac1{\kappa\max(1,\sup J)}\le q^2\le\frac{\kappa}{\min(1,\inf J)}.$$
因为在最大、最小点 $d\rho_t=q\,d\rho_0$，故 $G_t=q^2[G_0+\rho_0^2(b_t-b_0)]$。$b_t$ 相对 $b_0$ 的两个特征值一上一下夹住 $J$。在最大点取上侧特征方向，在最小点取下侧特征方向即可。若 $J\equiv1$ 且两相精确同度量，得到 $q\equiv1$，再从同一恒等半径场的第一形得到 $b_t=b_0$。于是 $n_t\circ n_0^{-1}$ 为圆球整体等距，原物只差欧氏刚动。

等立体角还可以放宽为 $J$ 是 $q$ 的非减函数。两个球图都是一层，因而 $\int J\,dA_{b_0}=4\pi$；在半径比的最大处有 $J\ge1$，最小处有 $J\le1$。同一极值论证得到 $\kappa^{-1}\le q^2\le\kappa$，精确同度量时仍逐层刚性。

实际物理改形可以改变 $J$。当前程序在相同材料点复价 $J$ 与 $q$；若需保留某真实大半径比 $q_*^2>\kappa$，整个闭面至少一处须有 $J\le\kappa/q_*^2$。低比 $q_*^2<1/\kappa$ 同样要求某处 $J\ge1/(\kappa q_*^2)$。有限网所得的范围只用于找实体方向和必须复核的区域。

### 近立体角守恒给出所有材料点的刚姿位移上界

在初角图上用正则球面平均 $\langle\cdot\rangle$。记 $l=[\kappa\max(1,\sup J)]^{-1}$、$u=\kappa/\min(1,\inf J)$，设初径函数的上下界为 $m,M$，置 $d=M\max(1-\sqrt l,\sqrt u-1)$、$\eta=\langle|J-1|\rangle$ 及 $E_0=\langle2\rho_0^2+|\nabla\rho_0|^2\rangle$。对球映射 $f=n_t\circ n_0^{-1}$ 有
$$e=\langle|df|^2-2J\rangle\le
\frac{(\kappa-1)E_0+2(1-l)\langle\rho_0^2\rangle+uM^2\eta+2d\langle|\Delta\rho_0|\rangle}{l m^2}.$$
确实 $|df|^2-2J\ge0$，把它乘 $\rho_t^2$ 后代入两第一形的全迹。径向梯度项 $\langle|\nabla\rho_0|^2-|\nabla\rho_t|^2\rangle\le2d\langle|\Delta\rho_0|\rangle$ 由闭球分部积分得到，且 $\langle(1-J)_+\rangle=\eta/2$。全式只用一张初面二喷与角面积之比。

将 $f$ 的三坐标分解为 $c+Ax+w$，其中 $w$ 与球常数及一次谐函数正交。换元中 $J$ 为真实球 Jacobian，故 $|c|\le\eta$、$\|\langle ff^\top\rangle-I/3\|_F\le\eta$。由二次谐特征值 $6$ 及 $\langle J\rangle=1$ 得 $W=\langle|w|^2\rangle\le(e+2\eta^2)/4$、$\langle|\nabla w|^2\rangle\le3(e+2\eta^2)/2$。选 $A$ 的一个正交极因子 $Q$。二阶矩给 $\|A-Q\|_F\le\|AA^\top-I\|_F\le3(\eta+\eta^2+W)$；另有 $\|A\|_F^2\le3$，所以 $\|A-Q\|_F^2\le3$。设所得平方上界为 $D$。于是 $v=f-Qx$ 满足
$$L_2=\langle|v|^2\rangle\le\eta^2+W+D/3,\qquad E_2=\langle|\nabla v|^2\rangle\le3(e+2\eta^2)/2+2D/3.$$

令 $L=\sqrt\kappa\,\sup\sqrt{\rho_0^2+|\nabla\rho_0|^2}/(m\sqrt l)$，这是 $f$ 的 Lipschitz 常数上界。关于任一点，在 $[\pi/3,2\pi/3]$ 中可选一纬使 $v$ 的圆均值范不超过 $\sqrt{2L_2}$，因为该环区面积为半球。积分圆均值的径导并用 Cauchy–Schwarz 后，每个 $0<s<\pi/3$ 给出
$$\|v\|_\infty\le (L+1)s+\sqrt{2L_2}+\sqrt{2E_2\log(\sqrt3/\tan(s/2))}.$$
因而同一个刚姿对整相材料的误差不超过 $d+M\|v\|_\infty$。此界可直接比较所需材料宏量。若恰 $J=1$，固定初面并令相对谱误差 $\epsilon\downarrow0$，取 $s=\sqrt\epsilon$ 得 $O(\sqrt{\epsilon\log(1/\epsilon)})$。计算的两半帽与整柱角积分是数值估计；要排给定母物，仍须有向外包 $m,M,J,E_0,\langle|\Delta\rho_0|\rangle$ 与初径。
