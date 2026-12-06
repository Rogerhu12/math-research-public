# $K=\mathbf Q(\sqrt{-3})$ 的同三次域图曲线与真实零秩 CM 商

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。取 $p>37$，$p\equiv5\bmod24$，原非 CM 有理曲线的模 $p$ 像为非裂正规化子，商域是 $K=\mathbf Q(\sqrt{-3})$。原 $J$ 非有理立方，$L_J=K(\sqrt[3]J)$。本篇要求 $L_J$ 等于原射影 $p$ 域在 $K$ 上的唯一循环三次子域。不作任意支撑上界。这是同一 $S_3$ 商的条件；两个扩张仅有相同二次域并不够。

## 真图

记 $\theta_3:\mathrm{GL}_2(\mathbf F_3)\to S_3$ 为 $\mathrm{PGL}_2(\mathbf F_3)=S_4$ 对三个二二分拆的作用，核 $Q_8$；椭圆曲线模三尖级三次预解式给 $L_J$。亦可用次数三覆盖 $t^3=j$，它的几何旋转群为 $A_3$、常量有向域为 $K$。$\theta_p:N_{\rm ns}(p)\to D_6\simeq S_3$ 把 $C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$ 降为 $C/C^3$。全射性由 Furio–Lombardo 的原模 $p$ 满正规化子结论及 $3\mid p+1$。原同域假设给两不可约 $S_3$ 表示同核，$S_3$ 自同构均为内自同构，改标记后
$$G=\{(u,v):\theta_3(u)=\theta_p(v)\}
       \subset\mathrm{GL}_2(\mathbf F_3)\times N_{\rm ns}(p)$$
含原联合像。其行列式满：指定 $p$ 端行列式与是否在旋转余类，可用非裂环面的满范数和反射实现；$3$ 端行列式正是 $S_3$ 符号。故得到规范 $\mathbf Q$ 曲线 $X_G$ 和同一原点 $x\in X_G(\mathbf Q)$。$\pm I$ 皆已包含。全家族的 $X_G$ 只依 $p$。

## 指定规范母与全共轭非零

取 $M=\mathbf Q(\sqrt{-3p})$、$D=3p$，则 $-D$ 为奇基本判别式，$D\equiv7\bmod8$。取一枚规范 Hecke 角色 $\psi$，无穷型 $(1,0)$、有限导子 $\mathfrak d_M=(\sqrt{-D})$。在主理想上其值是 $\alpha$ 乘在 $3,p$ 两枚分歧剩余域各取 Legendre 二号之积；两号在 $-1$ 之积为 $-1$，故不依生成元的选择。这个主理想角色延到分式理想群，全部扩张正由 $\mathrm{Cl}(M)$ 的角色 $\nu$ 单纯传递作用。对素于导子的理想 $\mathfrak a$，$\psi(\bar{\mathfrak a})=\bar\psi(\mathfrak a)$，因为范数理想上的二次号为一且 $|\psi(\mathfrak a)|^2=N\mathfrak a$。$g_\nu=\mathrm{AI}_M(\psi\nu)$ 是权二、平凡中心角色、水平 $D^2$ 的 CM 新形式。[Miller–Yang，§2、引理 6.1](https://sites.math.rutgers.edu/~sdmiller/milleryang/milleryang.pdf) 的式 (2.2) 给所有根号 $(2/D)=+1$，引理 6.1 特别说明从素判别式推广到合判别式，并以 Rohrlich 的共轭定理将全部 $h(-D)$ 个角色与固定 $M$ 的相关嵌入一一对应。这里的 $h(-3p)$ 允许为偶数。[Montgomery–Rohrlich](https://doi.org/10.1215/S0012-7094-82-04945-6) 的规范型定理给这些值非零。为使充分大 $p$ 的应用不依赖其论文的个别小判别式验证，另给本族直接证明。

令 $C_0=D/(2\pi)$。将权二 Hecke 完成式的 Mellin 积分在自对偶点断开，两半相同，平均得到
$$
 h(-D)^{-1}\sum_\nu L(1,\psi\nu)
   =2\sum_{\mathfrak a\ {\rm principal}}
       \frac{\psi(\mathfrak a)}{N\mathfrak a}e^{-N\mathfrak a/C_0}.
$$
正整数生成的主理想对完整平均给 $2L(1,\chi_{-D})+O_\epsilon(p^{-1/16+\epsilon})$。确切地，$\chi_{-D}(n)=(n/3)(n/p)$，按模 $3$ 分行用 [Burgess 的 $r=2$ 短和界](https://doi.org/10.1112/plms/s3-13.1.524)，对 $(1-e^{-t^2/C_0})/t$ 分部。其导数在 $t\le\sqrt p$ 为 $O(1/p)$，以后为 $O(1/t^2)$。其余主理想生成元为 $(u+v\sqrt{-D})/2$，$u\equiv v\bmod2$、$v\ne0$。合共轭取实部，按模 $6$ 固定 $u$ 的进程，有限角为固定单位或零乘 $(u/p)$。行权为常数乘 $u\exp(-c(u^2+Dv^2)/p)/(u^2+Dv^2)$。同一 Burgess 在 $u=\sqrt p\,t$ 尺度给行和 $\ll p^{-1/16+\epsilon}e^{-c'v^2}$；常数对全部 $v\ge1$ 统一，见[相同两段分部的明细](2026-12-07-the-gaussian-cm-anchor-and-a-true-rank-one-gross-quotient-at-original-rational-points.md)。Siegel 下界胜过误差，故一份值非零。上述复合判别式的全共轭轨与 Shimura 权二临界值等变性给每份 $L(1,g_\nu)\ne0$。这一备用证明的充分大阈值未有效化。上述已发表的非零定理及 Miller–Yang 推论 6.3(a) 对本篇每个 $p>37$ 给出秩零。

## 在同一原图上的实际重数

$p$ 处 $M_p$ 分歧，规范特征在 $M_p$ 的惯性单位上是 Legendre 号，取驯生成元 $\tau$，则归纳的 $\tau$ 本征值为 $i,-i$。这里只有全局 $M$ 与 $p$ 的惯性角色，不能将所有奇分歧处一律称为深零超尖：$p\equiv1\bmod4$ 的 Frobenius 保各本征线，所以局部为驯主系列，$\mathrm{GL}_2(\mathbf F_p)$ 有限型为 $\operatorname{Ind}_{B}^{\mathrm{GL}_2(\mathbf F_p)}(\alpha,\alpha^{-1})$，$\alpha$ 为有限四阶号。其维数 $p+1$，每个非标量的非裂环面元均无有理特征线，在该表示的特征标为零；中心平凡，故在 $C$ 的限制是 $\mathrm{Reg}_C$。

在 $3$ 则 Frobenius 将 $i,-i$ 互换，局部为深零超尖。有限型降到 $\mathrm{PGL}_2(\mathbf F_3)=S_4$，其维数二，正是经 $\theta_3$ 拉回的 $S_3$ 标准表示。在有向 $C_3$ 上分为真两角 $\kappa,\kappa^{-1}$。在联合旋转子群上，两个不变张量是 $v_{\kappa}\otimes w_{\kappa^{-1}}$ 和 $v_{\kappa^{-1}}\otimes w_\kappa$；反射交换这两条线而平方为一。其和的一条线确为 $G$ 不变。因此全局自守表示在 $G$ 水平有真不变向量，完整轨在 $\operatorname{Jac}(X_G)$ 给非零 $\mathbf Q$ 模商 $A_g$，重数一。此处使用 $g$ 在 $3,p$ 的全部主同余核不变子空间分别为上述有限型，其余处球形。由 [Kato，定理 14.2、14.3 及 §15](https://www.numdam.org/item/AST_2004__295__117_0/) 或 CM 解析秩零定理，$A_g(\mathbf Q)$ 秩零。

其有理挠的指数至多 $2$，对任意 $\ell\ne p$，惯性 $p$ 在 $T_\ell(A_g)$ 上有元素平方恰为 $-1$；$\ell=p$ 改看惯性 $3$。同一证明适用于 $K$ 局部惯性，因 $K$ 在 $p$ 未歧、在 $3$ 的分歧指数二，$3$ 处原驯生成元的平方仍属 $I_{K_3}$。并且 $MK/M$ 是未歧属扩张（互素基本判别式 $-3,p$），所以 $g\chi_K$ 仍为同一规范族成员，$A_g(K)$ 亦全被 $2$ 杀。图的有向 $C_3$ 甲板相对平移在 $K$ 上定义：几何整行列式一层两端三商取相同旋转，商 $C_3$ 的共轭作用为共同反射号 $\chi_K$。因而可在 $K$ 上分别使用这两条旋转线。

## 有效固定层与尚未解决的跨层条件

以全尖带宽之和 $D_\infty$、$m=\deg D_\infty$ 定义到实际整模商的映射 $\Phi(x)=\pi_g(m[x]-D_\infty)$。这一映射非常值，因为 $\pi_g$ 非零且一条曲线的任一点归一 Abel–Jacobi 像生成其 Jacobian。故每个原点属于显式零维纤维 $([2]\Phi)^{-1}(0)$，无须限制原 $J$ 的支撑、分母或高度。对每个给定 $p$，规范模曲线、Hecke 对应与权二特征空间可由模函数及模符号的有理线性代数确定；也可在 Jac 上取隔离该 Galois 轨的有理 Hecke 幂等清分母后的实际整同态来定义 $\Phi$。由零维代数方程求有理闭点给这一原子族的逐层有限算法。这一论断没有给出对全部 $p$ 同时有效的空性，亦没有计算任一新的原曲线。若原点在某个 $q\mid\operatorname{den}J$ 处趋向尖，则 $q\equiv\pm1\bmod p$ 且 $q$ 大于 $3$、异于 $p$。尖域在 $q$ 未歧，其归一像为挠（Manin–Drinfeld），与 $\Phi(x)$ 的差在未歧良约化形式群且为挠，故等于零。由此得到实际尖纤维条件，未证明每处首微分是单位。

特别不能用另一轨上的有理特殊点替代真正的 $j=0$ 纤维。当 $9\nmid p+1$ 时，若 $\ell\ge5$、$\ell\ne p$、$v_\ell(J)>0$ 且 $3\nmid v_\ell(J)$，真有限惯性含射影三阶；它确定 CM 特化曲线的唯一非裂 $p$ Cartan。在该 $p$ 项链上的六个相对 $S_3$ 识别中，几何 $\mu_3$ 同时按两个非平凡三循环作用，恰固定三个识别，其余三个是一轨。单元素标记轨的有理性不能用来推这三个固定识别也逐个有理；比较或形式沉浸必须在原特化到的同一识别上进行。