# 管环面最短经圈的刚体恢复与任意等距像的横向角谱

**已证明。** 令 $\Gamma$ 是按弧长 $s$ 参数化的光滑简单闭中心，半径 $\rho>0$ 的完整圆形法管为嵌入环面，$\rho\max|\Gamma''|<1$。第一节比较两个真实圆管；第二节允许任意形状 $C^2$ 等距像。[邻题 R1273 的厚螺旋环](../../visible-flex-larger-amplitude/results/R1273-a-torsion-signed-thick-helix-torus-with-two-transverse-folds-and-full-negative-curvature-scattering.md)整族只有原度量两项已付；其真正 Gauss–Codazzi 开环变形容许离开圆管。

## 两个圆管的材料等距

在中心万有覆叠取平行法架 $E_1,E_2$，写 $e(\theta)=(\cos\theta,\sin\theta)$、$T'=\sum k_jE_j$、$E_j'=-k_jT$。位置 $Y=\Gamma+\rho\sum e_jE_j$ 的度量为 $h^2ds^2+\rho^2d\theta^2$，其中 $h=1-\rho k(s)\cdot e(\theta)>0$。中心完整一周可能给平行角一个常数偏移。任一绕截圆一次、中心净绕数为零的闭路，其提升有 $\int d\theta=\pm 2\pi$，故长度至少 $2\pi\rho$。取等若且唯若 $ds=0$ 几乎处处且角单调。每一条真实截圆都是该同伦类的最短闭测地，且已列尽所有长度最小者。

保此同伦子群的两个管间等距给 $\rho_1=\rho_2$，逐截圆对应 $s\mapsto\sigma(s)$、$\theta\mapsto\epsilon\theta+f(s)$，$\epsilon=\pm1$。连续嵌入族比较首末时确实保该子群，因为它由各嵌入边界所界有界实心管中的可缩曲线内禀地标记，嵌入同痕保留此核。平行角下混合分量迫 $f'=0$，首分量给
$$
 1-\rho k_1(s)\cdot e(\theta)
 =|\sigma'|\,[1-\rho k_2(\sigma(s))\cdot e(\epsilon\theta+f)] .
$$
全圈平均得 $|\sigma'|=1$，取一阶角系数即得两个中心的平行架曲率向量相同至同一个常正交矩阵与中心行进方向的选择。以一站的位置和架定刚体后，Bishop 方程唯一确定整个中心和法架，包括曲率为零的站。故原全部材料对应来自同一个空间刚体，允许反射。特别，同一圆管上的恒同分支不能给非环境刚动的内禀圆作用。

若已标管间映射的双 Lipschitz 常数为 $K\ge1$，则 $\rho_0/K\le\rho_1\le K\rho_0$。原一完整截圆以原角 $u$ 走一周，其新管坐标的提升取净角增 $2\pi$（反号可先统一改角）。将三角不等式用于 $(h|ds|,\rho_1d\theta)$ 的积分，得
$$
 \int |ds|\le{2\pi\rho_0\sqrt{K^2-K^{-2}}\over\inf h}.
$$
另有 $d\theta/du\le K\rho_0/\rho_1\le K^2$。以净增 $2\pi$ 对任意子弧和其余弧两次应用，得相对匀角的误差 $|\theta(u)-\theta(0)-u|\le2\pi(K^2-1)$。中心闭提升的值域中点 $s_*$ 满足 $\sup|s-s_*|\le\int|ds|/4$。依次沿新管的平行角与真实截圆行走，原每个物料点至这张匀角截圆对应位置不超过 $(\sup h)\int|ds|/4+2\pi\rho_1(K^2-1)$，未先假定走过的曲线处处在同一平面。

## 达到经圈半径的法管迫任意等距像回为圆管

令 $X$ 为该同一管度量的任意 $C^2$ 等距嵌入。原每截圆仍为长 $2\pi\rho$ 的真实闭测地。若 reach $\ge\rho$，其空间曲率均不超过 $1/\rho$。沿该圈写 $T=X_u/\rho$，则 $\int T=0$、$|T|=1$、$|T_u|\le1$。周期 Wirtinger 不等式两侧平均均为 $1$，故 $T=A\cos u+B\sin u$。常模给 $A,B$ 正交且均为单位；积分所得真像是平面圆，曲率半径 $\rho$。测地加速度只沿面法，因此面法等于正或负真圆径。

各圆中心 $\widetilde\Gamma(s)$、两架由 $X$ 的零与一次 Fourier 系数给出。由 $X_s$ 垂直于每一圆径，$\widetilde\Gamma'$ 垂直于该圆平面（各单位圆径本身求 $s$ 导总与圆径垂直）。若某站 $\widetilde\Gamma'=0$，该站 $X_s$ 的出平面分量是无常项的一次谐波，至少在一点为零，此处 $X_s$ 在平面内也只能沿 $X_u$，与浸入矛盾。所以新中心正则，候选是同半径沿此中心的圆管。无需先知中心简单；其中心弧长坐标的水平速度在平行角下为 $1-\rho\tilde k\cdot e$，此函数由全圈浸入不为零而均值为正。逐圈使用上节混项和首系数、平行架的初值唯一性，得到新中心和全世界本来就与原管刚体相同。这个达界结论施于任意原度量等距像。

若新像 reach 仅 $\ge r<\rho$，仍有真实横向角谱界。由闭测地 $|T_u|\le\rho/r$ 和 Parseval，
$$
 \sum_{|k|\ge2}(k^2-1)|T_k|^2\le(\rho/r)^2-1 .
$$
扣除位置均值和两个一次实角系数后，
$$
 \|X-X_0-X_1e^{iu}-X_{-1}e^{-iu}\|_\infty
 \le\rho\sqrt{\left(\tfrac72-\tfrac{\pi^2}{3}\right)
                \left((\rho/r)^2-1\right)} .
$$
这是 Cauchy–Schwarz 与 $\sum_{|k|\ge2}1/[k^2(k^2-1)]=7/2-\pi^2/3$ 的直接结果。R1273 的 $\rho=.345,D_0=3.19$，若在一张精确等距实像上保住 $.1D_0=.319$，该残项小于 $.066$。中心和一次角模仍可变化；未排其一般全形变，也没有从单次 $10^{-6}$ 的 $C^0$ Gram 误差导出二阶界。
