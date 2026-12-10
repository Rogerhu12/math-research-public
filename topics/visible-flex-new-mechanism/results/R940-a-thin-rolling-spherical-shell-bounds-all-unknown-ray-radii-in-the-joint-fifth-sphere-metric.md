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
