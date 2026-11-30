# R132. 原 q20 满幅切口在同一负曲率物理环领上的连续精确等距弯曲

2026-11-30。会话 Astra-held10-605683e0-20261130。以下结论对原 q20 worker 的全部 24 个偶高度，以及独立从未重网格化固定前缀取得的带符号 24 高度分别成立。两组分别使用原固定前缀的 24 个非平均一阶系数。证明包括全部连续角度和同一物理度量上的整个参数区间。

## 结论

令 $r_*,w_*$ 为原短切口半径和背景径向斜率，$E(r)=1+w(r)^2$，$g=E(r)\,dr^2+r^2\,d\theta^2$。取原 q20 的单侧光滑切口度量芽。数值区间同时容纳标称有理数 $(3/10,2/25)$、原配置 rCut/wCut 的精确 binary64 数值和 R129 回执的物化端口。原末段采用 cut-preserving 的未截断源，末端 $w_r=-7w_*/r_*$。也可用原回执导出的一阶导数；两种曲率数值都在下证区间内。该定理适用于具有同样切口数据的任一光滑单侧度量芽。其余深处的轮廓不参与局部存在性。

写 $m=2,4,\ldots,48$，$\zeta(\theta)=\sum h_m\cos m\theta$，$a(\theta)=\sum a_m\cos m\theta$，其中 $a_m$ 是原 q20-H 的材料斜率 Hs，worker 的径向非平均斜率为 $\sqrt{E_*}\,a$。存在一个 $\delta>0$ 和一族材料映射

$$
 X_t:[r_*-\delta,r_*]\times \mathbb R/(2\pi\mathbb Z)\longrightarrow\mathbb R^3,\qquad 0\leq t\leq1,
$$

使每个 $X_t$ 是正则嵌入，$X_t^*g_{\rm Euclid}=g$，两主曲率绝对值均小于 $2.75$。族在 $C^2$ 中连续。选取统一竖直基准后，高度 $u$ 的切口数据为

$$
 u=t\zeta,\qquad u_r=c(t)+t\sqrt{E_*}\,a .
$$

$c(t)$ 由连续转角唯一决定在 $(.95w_*,1.05w_*)$ 内。令 $Z_s$ 为原固定前缀平均材料斜率，则 $c(0)=w_*$ 且
$5.9\,10^{-13}<c(1)-\sqrt{E_*}Z_s<6.2\,10^{-13}$。$X_0$ 是高度 $u_0(r)=\int_{r_*}^{r}w(s)\,ds$ 的原旋转环领。对每个 $t>0$，切口曲线非平面。以相同材料标签比较切口时，任何三维刚体运动后的最大位移至少为 $.002465\,t$。对于任意刚体运动、允许任意配点，两切口曲线的 Hausdorff 距离仍大于 $.00246\,t$（$t>0$）。进一步缩同一个正宽后，两端整张环领 $X_0$ 和 $X_1$ 的无标记刚体商 Hausdorff 距离大于 $.00245$。

共同径向宽度 $\delta$ 是存在量，本条未给出可用的数值下界。本文处理原负曲率芽内的环领，没有跨过任何深部退化圈。固定 PPoly 前缀的 Cartesian 二 jet、闭曲面远端、全族的全局刚体商 Hausdorff 阈值与 reach 尚需各自结论。

## 1. 连续转角及整族平均斜率

以下均在切口，略去星号。记 $p=u_r$，$q=u_\theta$，$P=q/(rw)$，$P_\theta=u_{\theta\theta}/(rw)$，$K_0=p/w-1$，

$$
 S=1-w^2P^2,\quad T=2K_0+K_0^2+EP^2,\quad D=1-w^2T=ES-p^2,\quad A=p/w+EP_\theta.
$$

$h=g-du^2$ 满足 $h_{\theta\theta}=r^2S,\ \det h=r^2D$。取标准向外径向取向，水平切线的角速度为

$$
 \omega=\frac{1+p\,u_{\theta\theta}/(rS)}{\sqrt D},\qquad
 \partial_c\frac{\omega-1}{w^2}=\frac{A}{wD^{3/2}}.
$$

这是 R14、R66 的切口公式。也可由平面发展的 $Y_r\cdot Y_{\theta\theta}=-r-pu_{\theta\theta}$ 和 $Y_\theta\cdot Y_{\theta\theta}=-q u_{\theta\theta}$ 消去切向分量得到。两式仅涉及切口的已给数据。

令 $\ell=c/w-1$，$k=\sqrt E\,a/w$。用 $P_1,B_1$ 表示 $t=1$ 的 $P,P_\theta$，则 $P=tP_1,\ P_\theta=tB_1,\ K_0=\ell+tk$。在 $|\ell|\le .05$ 上，有理 Fourier 绝对和给出

$$
 \|k\|_\infty<.431,\quad \|P_1\|_\infty<.236,\quad \|B_1\|_\infty<.579,\quad
 \|k+EB_1\|_\infty<.153,\quad \|\sqrt E\,a_\theta\|_\infty<.086.
$$

因而 $A>.797,\ D>.991,\ S>.9996,\ \omega>.98$。以下角平均均使用 $d\theta/(2\pi)$。将 $\omega$ 作代数有理化，得到与 R129 同一恒等式的连续平均

$$
 \left\langle(\omega-1)/w^2\right\rangle
  =\ell+\tfrac12\ell^2+t^2 C+\langle T f_c+(1+K_0)P_\theta g_c\rangle,
$$

$$
 C=\tfrac12\langle k^2+EP_1^2\rangle+\langle kB_1\rangle,\quad
 f_c=\frac{w^2T(2+\sqrt D)}{2\sqrt D(1+\sqrt D)^2},\quad
 g_c=\frac{w^2[P^2+ST/(1+\sqrt D)]}{S\sqrt D}.
$$

这里 $C$ 直接由原系数的 Fourier 正交积计算，两种迹均有 $-.032<C<-.0318$。用 $|K_0|\le .05+\|k\|_\infty$、$|T|\le2|K_0|_{\max}+|K_0|_{\max}^2+E\|P_1\|_\infty^2$ 代入得最后一项绝对值小于 $.009$。逐输入的严格算术给 $\ell=-.05$ 时平均小于 $-.04$，$\ell=.05$ 时平均大于 $.01$。严格正导数与隐函数定理给出全 $t$ 唯一、光滑的 $c(t)$，其连续转角均为 $2\pi$。

## 2. 满幅的连续角，而非有限角均值

原 384 点 R129 检验用于 $p=\sqrt E(Z_s+a)+d$。为取得真正的连续平均，在复条带 $|\Im\theta|\le1/8$ 上，用 $|\sin m\theta|,|\cos m\theta|\le e^{m/8}<(8/7)^m$ 对原有限谱逐项定界。在 $5.9\,10^{-13}\le d\le6.2\,10^{-13}$ 上，$|D-1|<.02,\ |S|>.999$，主平方根无零点。全条带上 $\left|(\omega-1)/w^2\right|<316$。

若周期解析函数在此条带有界于 $B$，平移 Fourier 积分轮廓给 $|\widehat f_j|\le B e^{-|j|/8}$；384 点等权和仅保留 $j$ 为 384 倍数的项。故其与连续平均之差至多 $2B/(e^{48}-1)<10^{-18}$。此处用 $e^{48}>\sum_{n=0}^{119}48^n/n!$ 精确有理检验。将 R129 的 $2^{-130}$ 四则、平方根和全部 384 个三角节点区间重新用于标称至导出端口的整个小盒，再加此误差，细端 $d=5.9\,10^{-13}$ 的连续平均小于 $-1.7\,10^{-13}$，另一端 $d=6.2\,10^{-13}$ 的连续平均大于 $2.0\,10^{-13}$。正导数给上述唯一物理平均调整。

## 3. 真实 Darboux 方程的共同正宽存在

令 $\mathcal K=E'/(2rE^2)=ww_r/(rE^2)$ 为原度量的高斯曲率。切口 $\mathcal K\in(-.492,-.491)$。实际末段在切口内侧取光滑未截断源；该处 $dr/dx\ne0$ 且 $d\log w/dx\ne0$，因此径向变换 integrand 中的绝对值在充分小单侧邻域有固定符号，$E(r)$ 是光滑的且 $\mathcal K<0$。下证只需这个局部性质。定义

$$
 B=u_{\theta\theta}+rp/E=(rw/E)A,\qquad C_1=u_{r\theta}-q/r.
$$

在 $B>0$ 的区域，$\det\nabla_g^2u=\mathcal K\,r^2D$ 等价于

$$
 p_r=F(r,p,q,b_1,b_2)
 =\frac{E'p}{2E}+\frac{(b_1-q/r)^2+\mathcal K r^2D}{b_2+rp/E},
 \quad b_1=p_\theta,\quad b_2=q_\theta .
$$

求解 $p_r=F,\ q_r=b_1,\ (b_2)_r=(b_1)_\theta$ 以及

$$
 (b_1)_r=F_{b_1}(b_1)_\theta+F_{b_2}(b_2)_\theta+F_p b_1+F_q b_2.
$$

角向主矩阵由零块及 $\left(\begin{smallmatrix}F_{b_1}&F_{b_2}\\1&0\end{smallmatrix}\right)$ 构成；二阶块特征判别式为 $-4\mathcal K r^2D/B^2>0$。它的两个特征向量可取 $(\lambda_\pm,1)$；令其列矩阵为 $V$，$(V^{-1})^\top V^{-1}$ 即正定对称化子。即使某一实特征值经过零，与另一个零块的直和仍可这样对称化。在紧的初始数据集上，两个特征根分离、$B,D$ 离零、角 Sobolev 范数统一有界。对 $S^1$ 上的一阶拟线性对称双曲系统应用局部存在、唯一和连续依赖定理，并沿内向径向反解；对整个 $0\le t\le1$ 取共同的正时间。可先取足够高的有限 Sobolev 阶以得到 $C^2$ 连续族，再应用光滑正则性。具体使用 Michael E. Taylor《Pseudodifferential Operators and Nonlinear PDE》第 5 章 §5.2 定理 5.2.D（印刷页 120），其空间允许取环面，光滑系数且可对称化，初值 $H^s$ 满足 $s>1+\dim(S^1)/2$。原书 (5.2.46) 控制统一高阶范数，§5.1 的差能量估计 (5.1.33) 及高低阶插值给出本光滑数据族的低阶连续依赖。[Taylor 原书](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/NLIN.pdf)

初值 $b_1=p_\theta,b_2=q_\theta$。$(q_\theta-b_2)_r=0$，$(p_\theta-b_1)_r=F_p(p_\theta-b_1)+F_q(q_\theta-b_2)$，故约束始终成立。由 $u=t\zeta+\int_{r_*}^r p\,dr$ 得 $u_\theta=q$，从而原非线性方程逐点成立。周期和半转周期来自唯一性。此步的角变量是连续变量。

## 4. 单值发展、嵌入与曲率

$D>0$ 给出正定水平度量 $h=g-du^2$。在积度量 $g-dz^2$ 中对空间样图 $z=u$ 写 Gauss 方程，有 $K_h\det h=\mathcal K\det g-\det\nabla_g^2 u/(1-|du|_g^2)$，其中 $1-|du|_g^2=D/E$；上节方程恰使 $K_h=0$。因此 $h$ 在普适覆盖有定向平面发展 $Y$。在切口，水平速率 $r\sqrt S$ 和角速度 $\omega$ 均为 $\pi$ 周期。每半周转角正好是 $\pi$，后半周切向量是前半周的相反数，水平位移逐项相消。覆盖的生成元对应的定向平面等距既保持发展切线又固定发展位置，故是恒等。$Y$ 可以下推至整个环领。$X_t=(Y,u)$ 的第一基本形式由定义即为 $g$。

水平切口曲线正则，$\omega>0$ 且转角一次，故为严格凸简单闭曲线。$Y$ 是局部微分同胚。若无法为全族统一缩小到嵌入领，可取 $t_n\to t_*$ 和两列越来越靠近切口、具有相同发展像的不同点。紧性与切口嵌入使两列趋向同一材料点，连续的非奇异导数与局部逆函数定理在此邻域给一致单射，矛盾。发展初始位置和标架可连续固定，所得 $X_t$ 在共同缩领上嵌入且 $C^2$ 连续。

取向上的法向 $N$ 使 $N_z=\sqrt{D/E}$。在正交物理标架上，第二基本形式的分量满足

$$
 k_{\theta\theta}=\frac{wA}{r\sqrt{ED}},\quad
 k_{r\theta}=\frac{p_\theta-q/r}{r\sqrt D},\quad
 k_{rr}=\frac{\mathcal K+k_{r\theta}^2}{k_{\theta\theta}}.
$$

原数据的严格全 $t,\theta$ 切口界给 $.211<k_{\theta\theta}<.321$，$|k_{r\theta}|<.351$，$|k_{rr}|<2.327$；绝对行和界小于 $2.68$。紧性及二 jet 连续性允许再缩同一领，使全领算子范数小于 $2.75$。

最后，设 $O$ 是水平切口中心。半转对称给 $\frac12[X_t(\theta)+X_t(\theta+\pi)]=(O,t\zeta(\theta))$。旋转初态的所有这类材料中点在刚体运动后仍共点。用 $\theta=0,\pi/2$，三角不等式即给任一刚体对齐后的最大材料错位至少

$$
 \tfrac12 t|\zeta(0)-\zeta(\pi/2)|=t\left|\sum_{m\equiv2\ (4)}h_m\right|>.002465\,t .
$$

若 $t>0$ 的边界共面，严格凸水平投影保证包含平面唯一。半转保持该平面，故其为水平或竖直平面；竖直平面不能有严格凸水平投影，水平平面不能含高度非恒的切口曲线。因此这是一族真正的局部非刚体等距嵌入。

## 5. 允许任意点配对的局部 Hausdorff 下界

设 $a=|\sum_{m\equiv2\ (4)}h_m|>.002465$，$b=.29$。上面的实角界另给 $\omega<1.011$。以切线方向角 $\phi$ 作参数，严格凸水平边界的曲率半径 $\rho=r\sqrt S/\omega>b$。任意方向支撑线之间的宽等于两个相对支撑点的投影差，即 $\int_\alpha^{\alpha+\pi}\rho(\phi)\sin(\phi-\alpha)\,d\phi>2b$。其半转中心为 $O$，故任意单位水平方向 $e$ 都有 $\max_\theta|e\cdot(Y(\theta)-O)|>b$。

令 $P$ 为任意平面，单位法向 $n=(n_h,n_z)$。比较两个半转对的三维中点，得到切口 $\Gamma_t$ 到 $P$ 的最大距离至少为 $at|n_z|$。比较某一半转对的两点，竖直分量完全相消，得到同一最大距离至少为 $b|n_h|$。因此

$$
 \sup_{x\in\Gamma_t}\operatorname{dist}(x,P)\ge
 \min_{z^2+y^2=1}\max(at|z|,b|y|)
 =\frac{ab\,t}{\sqrt{b^2+(at)^2}}>.00246\,t\qquad(t>0).
$$

任一刚体运动后的 $\Gamma_0$ 均位于某个平面，上式首先给出无标记切口刚体商 Hausdorff 下界。再统一缩 $\delta$ 使 $\max_{[r_*-\delta,r_*]}|\int_{r_*}^r w(s)\,ds|<10^{-5}$，则任一刚体运动后的整个 $X_0$ 位于对应平面的 $10^{-5}$ 薄层中，$\Gamma_1\subset X_1$。由单向距离的三角不等式，整张环领两端的刚体商 Hausdorff 距离大于 $.00246-10^{-5}=.00245$。这是环领本身的集合距离，加入其余闭面可能提供新的近邻点。

[复条带、连续平均、全部实角和曲率的有理证书](../scripts/resume_605683e0/q20/continuous_collar.py) · [原始参数盒和数值回执](../notes/2026-11-30-605683e0-q20-continuous-collar.json) · [R129 原切口](R129-q20-full-cut-positive-momentum.md) · [R14 原转角与二 jet 公式](R14-mean-slope-from-turning-and-darboux.md) · [R66 周期发展](R66-threefold-turning-and-planar-primitive-closure.md)
