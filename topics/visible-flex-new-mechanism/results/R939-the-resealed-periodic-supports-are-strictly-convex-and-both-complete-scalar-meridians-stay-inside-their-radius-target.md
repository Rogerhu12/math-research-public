# R939：新共享角支撑的整圆凸性与两条标量子午线的完整半径界

**已证明：指定新共享节点的两份冻结角支撑具有整圆正曲率半径；两条保存的标量子午线在完整高度区间位于半径1.781的球内。** 这还不是整个新初态的直径、凸截面或reach证书。

run **47563582862/J145810192312** 对一份已保留的共同有理二阶节点输入作新的整段证书。两个角支撑各覆盖 **2048** 段，按真正 $2\pi$ 归一后的 $\rho=h+h_{\theta\theta}$ 有理下界的浮点显示分别为 **.3700140458429049**、**.8876752691560653**，均精确大于零。相应平面曲线半径有理上界显示为 **1.6217900819821702**、**1.061459263083776**。

两条标量子午线各完整覆盖 **268** 段，所有有理控制球比较均通过目标 **1.781**。更细的有理半径上界显示分别为 **1.7790093523358779**、**1.6862023774870256**；均无需二分，零未决、零目标外中点。子午线结论是在另外的端内真donor替换之前；没有将这两条曲线当成整个曲面。

科学 **1.107219388 s**，外层 **1.143249677 s**；1份保留定义，**0新几何点/材料逆/模型/拟合/图/PDE**。这不是重算旧315点极值，也不是从有限高度采样外推。

源 \`scripts/r939_certify_the_new_shared_angular_supports_and_both_complete_scalar_meridians_by_exact_bernstein_bounds.py\`，blob **2ef18bcac71ac7be93f4a14b25df1a442a472159**；配置 \`computations/20261205-shared-physical-support-convexity-and-complete-meridian-radius-certificates.json\`，blob **135d608cbc4d53c4e8810f99d663bc7621a3f63e**；触发 **c91d4ec4c927f1c132ccdda689bc65bff9bfee6b**。输入 \`rational-shared-hermite-spindle-input.json\` SHA-256 **5cdc2bc6851c22f09c3293934fd40f78e16e621be9c91be70a3e2b5783395313**。

报告 \`shared-support-certificates.json\` **6833 B**、SHA-256 **eba393587dd14f7eadb753b8d60aa64fa87798210e0994aa1541539c7b77c450**；工件 **15950287824/3406 B**、SHA-256 **6d145bfb70acdc4d16ab4242849ef7312032f377ea16039462690da7a5a2bac5**。报告保存完整有理上下界；上述小数仅作阅读，严格接受使用有理比较。

## 证书原理

以下证明对应新节点输入而非已发现接缝不一致的旧BPoly。它只涉及报告明确列出的两个冻结角向支撑和两条标量子午线；四个Released臂、原生肩、端内真donor替换以及全物像的半径不在本次结论范围。

设一个节点段长为 $\ell>0$，两端的共同二阶数据是 $(f,p,q)$ 与 $(F,P,Q)$。唯一五次Hermite多项式的Bernstein控制为
$$
\left(f,\ f+\ell p/5,\ f+2\ell p/5+\ell^2q/20,\
F-2\ell P/5+\ell^2Q/20,\ F-\ell P/5,\ F\right).
$$
全部节点、数据和这些控制均以精确分数计算，因此两侧导数的一致性是代数等式，不依赖浮点端点再求值。

## 真圆周而非浮点周期

若保存的周期是有理数 $P_0$，以精确物理角 $\theta\in\mathbb R/(2\pi\mathbb Z)$ 定义
$$
\widetilde h(\theta)=h(a+P_0\theta/(2\pi)),\qquad \sigma=P_0/(2\pi).
$$
于是 $\widetilde h_{\theta}=\sigma h'$、$\widetilde h+\widetilde h_{\theta\theta}=h+\sigma^2h''$。脚本用Machin恒等式
$$
\pi=16\arctan(1/5)-4\arctan(1/239)
$$
及交错级数余项给有理 $\pi_-<\pi<\pi_+$，从而得到有理 $\sigma_-\le\sigma\le\sigma_+$。没有把 $P_0$ 直接当作真正的 $2\pi$。

把 $h''$ 的三次Bernstein控制升为五次，记为 $d_i$，原控制为 $c_i$。则每个精确曲率半径控制不小于
$$
c_i+\begin{cases}\sigma_-^2d_i&d_i\ge0,\\
\sigma_+^2d_i&d_i<0.\end{cases}
$$
若所有段的这些有理下界严格为正，完整 $\rho=\widetilde h+\widetilde h_{\theta\theta}$ 在整圆严格正；共享周期二阶数据又使 $\widetilde h$ 真正 $C^2$。

此时 $X=\widetilde h n+\widetilde h_\theta t$ 满足 $X_\theta=\rho t$。对任一 $\theta_0$，$X(\theta)\cdot n(\theta_0)$ 在 $(\theta_0,\theta_0+\pi)$ 严格降、随后严格升至原值，所以其唯一最大点是 $\theta_0$。这给每个方向的唯一支撑点及曲线单射；弧长参数下切向量 $t(\theta(s))$ 为 $C^1$，故物理曲线是 $C^2$。若同时所有 $h$ 控制严格正，原点严格在凸体内部。

把四次 $h'$ 控制升为五次后记为 $e_i$。向量多项式 $(h,\sigma h')$ 的控制向量为 $(c_i,\sigma e_i)$；Bernstein系数非负且和为一，故
$$
\max_\theta|X(\theta)|^2
 =\max(h^2+\sigma^2h'^2)
 \le\max_i(c_i^2+\sigma_+^2e_i^2).
$$
这一整体半径上界同样无需物理点求值。

## 两条标量子午线的整高度包围

在高度段 $[a,b]$ 上，曲线 $(h(z),z)$ 的五次控制是
$$
\left(c_i,a+(b-a)i/5\right),\qquad i=0,\ldots,5 .
$$
其全段平方半径不超过这些控制向量平方模的最大值。若初控制不够紧，精确二分de Casteljau产生覆盖相同曲线的两个子段；递归只改变包围，不改变输入曲线。每个叶片的有理比较全部不超过目标平方即为完整区间证明。精确中点若超目标，报告将其列为这一标量曲线的反例；深度用完而仅控制超目标则记未决，不误称反例。

最后输出的平方根上界由整数开方产生：若 $n=\lfloor2^b\sqrt q\rfloor$，取 $n/2^b$（等号情况）或 $(n+1)/2^b$。浮点摘要不参与严格接受。

## 初态整体的剩余工作

标量子午线证书位于真donor端点替换之前，角向证书仅属于两份已保存的新冻结支撑。即使四项全过，也不能直接写成整个新初态半径不超过目标。后续必须处理其余真实冻结臂、实际正权或加性场、端点替换和原生肩的完整水平图，再用同高度支撑半空间及已证水平gauge/最后小空间场的传递定理闭合全初态直径。
