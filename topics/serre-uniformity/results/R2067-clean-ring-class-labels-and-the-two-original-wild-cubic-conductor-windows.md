# R2067：两种真实野三次型的净环类标签、全部分母三分之一次窗与整点近一次窗

日期：2026-12-07（台北）。会话：Astra-serre-272e3495-20261206。

令 $E/\mathbf Q$ 非 CM，$J=j(E)$，$p>37$ 为原非裂 Cartan 正规化子异常素数，原二次商域为 $M=\mathbf Q(\sqrt{-3})$。只考虑下列两种与**同一原曲线**相连的角色；$f$ 一律为该角色去 $3,p$ 的真环类导子。

- **A，真实相对角：** R2057 Part I 原对角曲线给出的非平三次角色 $\theta$，即已定向原旋转三商与原 $T^3-J$ 分拆角之差，满足 $\theta_3\ne1,\theta_p=1$。
- **B，裸分拆角：** $H=M(\sqrt[3]J)$ 的非平角色 $\theta_J$，满足 $\theta_{J,3}\ne1,\theta_{J,p}\ne1$。在此型保留原 $X_{\rm ns}(p)$ 的 $M$ 取向。

**主定理。** 每个固定 $\epsilon>0$ 都有仅依赖 $\epsilon$ 的素数上界，排除上述任一型的下列全部原输入：
\[
 \begin{array}{c|c}
 J\in\mathbf Q\text{ 任意，分母不受大小限制}& f\le p^{1/3-\epsilon}\\
 J\in\mathbf Z& f\le p^{1-\epsilon}.
 \end{array}                                                     \tag{T}
\]
非空范围分别可限 $0<\epsilon<1/3$、$0<\epsilon<1$；边界以稍小的固定 $\epsilon$ 包含。两种型的首层几何源不同，本文分别支付其真实环面积分、所有物理尖上的整性与复积分。B 型在 $p\equiv5\pmod {12}$ 的这些小窗已由 R2040 的旧高度界覆盖；新增覆盖包括 $p\equiv11\pmod {12}$、任意原分母及任意 $J-1728$ 的奇赋值支撑。本文不重计旧支。

合 [R2064](R2064-all-root-numbers-in-the-original-relative-and-bare-cubic-conductor-windows.md) 的裸三进立方窗可立即得：若 $3\nmid v_p(J)$，则对原 $K=M$、**不限制三处局部型**的全部有理 $J$，$f_J\le p^{1/3-\epsilon}$ 亦只允许有界 $p$。若 $\theta_{J,3}=1$，R2064 给更大的平方根窗；若非平，使用本定理 B。没有把三处平凡的整点窗一律扩大至 $p^{1-\epsilon}$。

核心新计数是在原 $j=0$ 超奇源上计出全部可能非交换比较，只丢去少数环类末点；它替代了源稿中 $12a^2R^2<p$ 的逐点无碰撞充分条件。后续分母范数与复尖论证只需要留下的独取坐标，不需要未选末点也干净。

## 1. 在 $aR^2\le p^{1-\delta}$ 内取得真实独取坐标

本节与两种型的共同几何模型有关，$a=3^{c-1}f$，$c=1,2$。设 $p\nmid a$、$a\le p^{O(1)}$，$R$ 为 $p$ 的固定正幂且 $R<p$。下面的所有计数常数对两种型一致。

### 一、候选与碰撞

设 $p\nmid a$；应用中 $a=3^{c-1}f$ 且 $c=1,2$。$R$ 为 $p$ 的定正幂，$R<p$，$a\le p^{O(1)}$。取素数
$$
 \mathcal P=\{R/2<r<3R/4:(r,3ap)=1,\ (-3/r)=-1\}.
$$
固定模三素数定理及 $\omega(a)=O(\log p)$ 给 $\#\mathcal P\gg R/\log R$。每个带固定复取向的 $\mathcal O_a$-CM 类可选择由 $E_0^{\rm CM}$ 出发的一条循环 $a$-同源；这是类数一的 $\mathcal O_M$ 顶点的下降，反向是逐层取唯一上升线。对每个这样的源及每个 $r\in\mathcal P$，列出其全部 $r$ 后继，按源单位的真实等价合并。各末点在特征零的乘子阶为 $\mathcal O_{ar}$，由惰 $r$ 的唯一上升线可认回源。固定 $r$ 的候选数 $h(\mathcal O_{ar})$ 介于 $h(\mathcal O_a)(r+1)/3$ 与 $h(\mathcal O_a)(r+1)$ 之间；单位指数三只可能发生在 $a=1$。故候选总数
$$
 T\asymp h(\mathcal O_a)R\,\#\mathcal P,
 \qquad h(\mathcal O_a)\gg_\nu a^{1-\nu}\quad(\nu>0)
$$
均由环类数公式得到。

一个候选由 $h_1:E_0^{\rm CM}\to F_1$ 表示，度为 $ar$。若它的特征 $p$ 约化与从任一 $\mathcal O_a$ 源出发、经阶 $n\le R$ 子群求商而得的 $F_2$ 几何同构，记后者合成同源为 $h_2$（度 $an$），并取该几何同构 $\varphi$。第二个核无须为循环群。则
$$
 \alpha=\widehat{\bar h_2}\,\varphi\,\bar h_1\in
 \mathcal O=\operatorname{End}_{\overline{\mathbf F}_p}(E_0),
 \qquad \operatorname{Nrd}\alpha=a^2rn.                         \tag{1}
$$
称候选为坏，如果有一次这种比较给 $\alpha\notin M$；也包括与自身的几何自同构作比较。如果 $\alpha\in M$，特征零拟同源 $h_2\alpha\widehat h_1/(\deg h_1\deg h_2)$ 在每一分母素的 Tate 格上由素于 $p$ 的好约化专化对应原同构，故是特征零同构。于是原 $r$ 导子强迫 $r\mid n$，由 $r>R/2$ 得 $n=r$，唯一上升线认回原 $\mathcal O_a$ 源。所有复同源同取一复乘法取向；附加三标及 $p$ 的剩余标签不会增加底曲线的比较。

### 二、非交换比较数

令 $\pi$ 为 $E_0/\mathbf F_p$ 的 Frobenius。$\pi^2=-p$ 且 $\pi u=\bar u\pi$ 对 $u\in\mathcal O_M$ 成立。在基 $1,\omega,\pi,\omega\pi$ 算迹，阶 $\mathcal O_M+\mathcal O_M\pi$ 的约化判别式为 $3p$。$\mathcal O$ 的约化判别式为 $p$，故前一阶的指数为三，特别是 $3\mathcal O\subset\mathcal O_M+\mathcal O_M\pi$。令 $\operatorname{cont}(\alpha)$ 为满足 $\alpha\in d\mathcal O$ 的最大正整数 $d$，并按 $t=\gcd(a,\operatorname{cont}(\alpha))$ 分类。若 $\alpha\notin M$，则存在 $x,y\in\mathcal O_M$ 使
$$
 3\alpha/t=x+y\pi,\qquad y\ne0,\qquad
       N(x)+pN(y)=9(a/t)^2rn.                                     \tag{2}
$$
非零 Eisenstein 整数满足 $N(y)\le Y$ 者至多 $CY$ 个，对所有 $Y>0$ 成立（小于最短非零范数时得零）。因此 $y$ 有至多 $C(a/t)^2R^2/p$ 种。对每个 $1\le L=rn\le R^2$，$N(x)$ 已定。正整数 $m$ 的此范数表示数至多 $6\tau(m)$，$m=0$ 仅给 $x=0$；由 $a,R\le p^{O(1)}$，一致有 $p^{o(1)}$ 种 $x$。固定 $t$ 的非交换 $\alpha$ 总数遂至多
$$
                   (a/t)^2R^4p^{-1+o(1)} .                        \tag{3}
$$

对 $\ell^e\parallel a$，以 $\mathcal O_\ell=M_2(\mathbf Z_\ell)$ 的 Smith 指数 $s\le u$ 数 $\ker\alpha$ 内的循环阶 $\ell^e$ 子群。这里 $T_\ell E_0$ 给上述最大阶的整实现。若 $s<e$，只有 $u\ge e$ 时才有线；在 Smith 基中第二坐标必为单位，而第一坐标被 $\ell^{e-s}$ 整除，故恰有 $\ell^s$ 条。$s\ge e$ 时恰有 $\ell^e+\ell^{e-1}$ 条。故全局的循环 $a$ 核总数至多
$$
                  t\prod_{\ell\mid a}(1+1/\ell)\le t p^{o(1)}.     \tag{4}
$$
先取 $r\nmid \operatorname{cont}(\alpha)$。由 (1)，$\alpha\bmod r$ 秩一，只有一个可能的 $r$ 核。它与选定的 $a$ 核按互素相并，唯一给候选 $h_1$ 的循环核；按源单位合并只会减少数目。对每个 $\alpha$，$r$ 是 $N(\alpha)/a^2\le R^2$ 在 $(R/2,3R/4)$ 内的素因子，大 $R$ 时至多两个。将 (3)、(4) 相乘并对 $t\mid a$ 求和，利用 $\sum_{t\mid a}1/t=p^{o(1)}$，得本类坏候选至多
$$
                     a^2 R^4p^{-1+o(1)} .                         \tag{5}
$$

若 $r\mid\operatorname{cont}(\alpha)$，因 $r\nmid a$，(1) 迫 $r\mid n$，故 $n=r$。那么 $\beta=\alpha/r\notin M$ 的范数恰为 $a^2$，其核仍含 $\bar h_1$ 的 $a$ 核（$r$ 在该核上可逆）。对 $\beta$ 作 (2) 中 $L=1$ 的计数，再用 (4) 只数 $a$ 核，得到可能的源核至多 $a^2p^{-1+o(1)}$ 个。每个这样的源给所有 $r$ 与所有后继至多 $O(R^2)$ 个。这部分仍被 (5) 包住，并无须 $a<\sqrt p$。

### 三、真实 Hecke 行与两个窗口

取 $aR^2\le p^{1-\delta}$，$\delta>0$ 固定。(5) 与 $T$ 相比，坏候选占比至多 $p^{-\delta+o(1)}$。固定各个 $r$ 的候选数都与 $h(\mathcal O_a)R$ 成正比，故至少 $(1-o(1))\#\mathcal P\gg R/\log R$ 个不同的 $r$ 各有一个非坏末点。在该末点取实际整权坐标 $\delta_r$，即得
$$
 \langle\delta_r,T_n w\rangle=0\quad(1\le n\le R,\ (n,3p)=1,\ n\ne r),
 \qquad \langle\delta_r,T_rw\rangle\in\mathcal O_q^\times
       \quad(q>p+1).                                                \tag{6}
$$
第一节对 $\alpha\in M$ 的提升说明该 $j$ 的等项正是同一复目标及其唯一上升边。两篇来源的三标整向量与 $p$ 端权线给一个非零单位坐标。在 $a=1$ 有额外源单位时按真全局环类角色合并，六个相位因主 idèle $\zeta_3$ 取值一而相容。这里逐 $r$ 选出的 $\delta_r$ 同时适于所有分母素，原圆分范数及复积分论证遂可原样用 (6)。

## 2. A 型：真实相对角与单 Steinberg 型

### 一、实际三进测试向量和几何环类点

用在 $p,\infty$ 分歧的定四元数代数 $B$。在 $p$ 取极大阶单位的不变量，在三处取模三主同余型 $W$，即 $\mathrm{GL}_2(\mathbf F_3)$ 平凡中心的二维尖点表示，通过 $\mathrm{PGL}_2(\mathbf F_3)=S_4\to S_3$ 为标准表示。其余取球形。在 $p$，JL 对应是 Steinberg 的未歧扭；在三处为由 $W$ 紧诱导的深零尖点型。$W$ 排除一维的自守表示，故此空间仅有权二尖点系统，真导子 $9p$。$M_p$ 未歧二次，$\theta_p=1$，在两种未歧扭的 quaternionic 一维表示上 $M_p^\times$ 均作用平凡，因为均匀子取有理 $p$ 且范数 $p^2$。

设 $\theta_3$ 的最小环类导子为 $3^c$。因 $1+9\mathcal O_{M,3}\subset (M_3^\times)^3$（对数在 $1+3\mathcal O_{M,3}$ 可逆），有 $c=1$ 或 $2$。令 $s^2=-3$，在 $M_3$ 取格 $\Lambda=\mathbf Z_3+3^{c-1}\mathcal O_{M,3}$。$M_3^\times$ 对其射影顶点的稳定子是 $\mathbf Q_3^\times\mathcal O_{3^{c-1},3}^\times$。以 $1,3^{c-1}s$ 为基，乘子单位的模三像为标量乘完整下单幺群，射影核为 $\mathcal O_{3^c,3}^\times$（在中心外），因此 $\theta_3$ 在此幺群上为非平角色。$W$ 在幺群上恰含两个非平三次角，各一次。取与 $\theta_3$ 配对的一条，系数可归一为 $\mathbf Z[\zeta_3]$ 中单位。在局部紧诱导中取支撑于该顶点的向量；非稳元（包括 $s$）将支撑移开，稳群内 Haar 配对非零。这一步同时支付真 $\theta_3$ 及其最后一层导子，并不提升原曲线的几何三标。

置 $a=f3^{c-1}$。在 $q\mid f$ 取乘子阶 $\mathcal O_{f,q}$ 的顶点。按 $\mathrm{Pic}(\mathcal O_a)$ 展开同一个 $\theta$ 环面积分，得 quaternionic 空间上的 Riesz 向量 $w$。其在每个带 $\mathcal O_a$-取向的 CM 类处有一个三标向量，即上述幺群本原特征向量经完整标架输运，再乘一个三次根。类代表改变引起的角由输运反向抵消。整体 Haar 以单项系数为一归一；有限稳定子的分母仅含 $2,3$，可用无除法轨和。$a=1,c=1,f=1$ 且 $\theta_p=1$ 实际不会发生，因为 $\mathrm{Pic}(\mathcal O_3)$ 平凡。故可取 $a>1$，此阶的单位只有 $\{\pm1\}$。有限双陪集的几何模型是特征 $p$ 的超奇椭圆曲线配素于 $p$ 的模三框，忘去框后为极大阶 Brandt 类。素于 $3p$ 的标准 $T_n$ 按全部阶 $n$ 子群求和；$p$ 处的双侧素理想为 Frobenius 的置换。以上也可用极大阶理想格实现；采用同一 Hecke 篇幅的 Bruhat–Tits/Satake 计数规范，即 $T_r$ 在好素 $r$ 计 $r+1$ 项，规范权二系统的特征值为 $a_r(g)$。

### 二、净环类标签给真实谱

在 §1 的条件 $aR^2\le p^{1-\delta}$ 下，取其中的 $k\gg R/\log R$ 个干净素数及整坐标 $\delta_r$。它们满足 §1 式 (6)，故 $T_rw$ 两两独立。有限稳定子的分母只含 $2,3$，并且此型 $a>1$，因而这里的非零坐标可取为单位根乘 $2,3$ 的有界幂。此后只用该独取式，不再要求所有环类末点无碰撞。

由谱分解，$w$ 至少支撑 $k$ 个不同的真正系统。逐一以真实 $\theta$-Waldspurger 与 Nekovář 定理 A′ 得 $A_g(H)$ 两个非平 $\operatorname{Gal}(H/M)$ 角的秩皆零。三种补充条件分别是：测试取非零的是完整环面积分，不是单个局部向量；$p$ 的 Steinberg 单值不为零，故这些系统不可能有 CM；$\theta$ 切出的正是原相对 $S_3$ 域。[Cai–Shu–Tian, §2](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf#page=16)；[Nekovář, Theorem A′ and §0.12](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4)。

### 三、同一物理微分的整级数

取未经扭曲的原对角曲线 $X$。原点经 $H$ 辨认为 $x$，几何 deck $u$ 在 $M$ 定义且某个 $\sigma\in\operatorname{Gal}(H/M)$ 满足 $\sigma x=ux$。源的 $p$ 标为非裂 Cartan 中的非平三次角 $\kappa$；射影 Steinberg 表示是 $\mathbf P^1(\mathbf F_p)$ 上坐标和为零的子空间。非裂 Cartan 在该射影线上单传递，故 $\kappa,\kappa^{-1}$ 各有一真线。它们配 $W$ 在三处的两个逆角后，反射交换这两个张量并给一条有理不变线。在 $M$ 上用 $1-u$ 与 $1-u^2$ 的固定线性组合可取出任一纯角；这两个组合各自系数和为零。

在固定真尖，以 $t=q_{3p}$ 为参数，固定非平可见角 $\kappa$ 以及与所取 $r\equiv2\bmod3$ 对应的三标幺幂角。取 $\delta=\tau^2\in\mathbf F_p$ 非平方及本原 $\zeta\in\mu_p$。对于 $3\nmid n$, $p\nmid n$，在所选三频同余类的规范 $g$ 物理展开系数为
$$ c_n(g)=\varepsilon_n\,a_n(g)\,S_\kappa(n),
 \qquad S_\kappa(n)=\sum_{z\in\mathbf F_p}\kappa([z+\tau])\zeta^{nz}. \tag{2}
$$
这里 $\varepsilon_n$ 是与 $g$ 无关的非零因子；其绝对值和倒数为 $p^{O(1)}$，在每个 $q>p+1$ 为单位。另一三频及 $3\mid n$ 的系数为零。具体地，从 $g(z/(3p))$ 的标准满标首系数一出发。$p$ 处参考向量为固定下 Borel 的 Steinberg 向量，在 $0$ 取 $p$、其余取 $-1$；其每一非平加性频率的求和都是 $p+1$。物理向量的坐标是上述三次根。三处通过 $W$ 的换位固定线与两条三转线，给固定非零三次 Gauss 因子及选频投影。比较各真幺幂 Whittaker 泛函，素于 $3p$ 的 $n$ 只把加性频率乘 $n$，其他位置是同一规范的 $a_n(g)$。固定尖的上三角坐标平移至多附上 $n$ 次根单位，相反取向可将 $\kappa$ 换成其逆。每个 $S_\kappa(n)$ 都是非零代数整数：$\mathbf Q(\zeta)$ 与 $M$ 不交，$\Phi_p$ 不可能整除系数 $\kappa([z+\tau])$ 不恒定的次数至多 $p-1$ 多项式。固定 $d,\kappa$ 后全部 $n\in\mathbf F_p^\times$ 都是 $S_\kappa(1)$ 的共轭，$\kappa$ 取逆的另一组亦是它在 $\mathbf Q(\zeta_{3p})$ 中的共轭。

为使 §1 式 (6) 真正给整微分，记 $d_g=\langle\delta_r,\operatorname{pr}_g w\rangle$，按整个相同本征系统取和。普通规范形式 $F=\sum_g d_g g$ 的标准尖展开对每个 $q>p+1$ 整：$3\mid n$ 时系数零，$n=p^e m,\ (m,3p)=1$ 时为 $\langle\delta_r,T_m U_p^e w\rangle$。这里 $U_p$ 取双侧素理想置换并依固定 JL 规范乘共同符号，使其特征值等于 Steinberg 的 $a_p(g)=\pm1$；所有系数为 $\mathbf Z[\zeta_3,1/6]$ 元。这个谱等式不要求单个 $d_g$ 整。

满标平移 $F(z/(3p))$ 的标准尖仍整。$q\nmid3p$，固定 Weil 配对的满层整模型在 $q$ 的几何特纤维不可约，故一步步除均匀子或用 $q$ 展开原则，即令其在每个满尖及整个好分量仍整。其他 Weil 配对分量可用标准新向量的行列式对角单位固定性辨认。有限群作用把参考张量送到所选物理张量可用同一个群代数元完成：Schur 正交的分母至多含 $|\mathrm{GL}_2(\mathbf F_3)\times\mathrm{GL}_2(\mathbf F_p)|$、参考向量的平方范数和固定 $3$ 型常数；Steinberg 参考向量平方范数为 $p(p+1)$，故皆为 $q$ 单位。取其作用后得到的真实纯角微分，对包括 $p,3$ 所有倍频的展开整于 $q$，同时对 $n<R<p$ 具有公式 (2) 且 $a_n(g)$ 的相应组合由 §1 式 (6) 给定。这里从标量 Brandt 级数的标准尖整性推导了全部所需整性，不需假定 Jacquet–Langlands 在整格上是同构。

### 四、全部原分母及同一个圆分范数

在任一原分母素 $q$ 处，R2 的真 Tate 条件给 $q>p+1$ 且 $p\mid v_q(\operatorname{den}J)$。此处 $q>f$，原旋转在 $q$ 的惯性平凡，因此若 $3\nmid v_q(\operatorname{den}J)$，裸三次分拆在 $q$ 分歧，与真实相对角的 $q\nmid f$ 矛盾。故 $3p\mid v_q(\operatorname{den}J)$。经过不增加分歧指数的基变换，可以取得完整射影 Tate 标架及三次相对标记：Tate 均匀子的单位部分在未歧扩域中有 $3p$ 次根，共同的二次标量扭不改变射影标。于是
$$s_q=v_q(t)=v_q(\operatorname{den}J)/(3p)\ge1.$$

对每个好 $g$，$D=j^*(\infty)$、$d=\deg D$ 给 $Z=[d x-D]$，有 $(1-u^j)Z=(1-\sigma^j)Z$。所以在 $A_g$ 上与非平 deck 角配对的点差为挠；用 Manin–Drinfeld 去掉任一几何尖的常数项。对第三节的纯角微分及这些微分的任意线性组合，从该尖积分到 $x$ 的 $q$ 进对数皆为零。这是良约化 Jacobian 上的阿贝尔对数；在真 Tate 尖盘内其展开为从零常数项逐次积分。对每个 §1 式 (6) 的 $r$ 取第三节的整组合。$1\le n\le R$ 只有 $r$ 次系数不为零，其值为 $q$ 单位乘 $S_\kappa(r)$。对 $n>R$，系数整且 $v_q(n)\le (n-R)s_q$（$q>p+1>R+1$，$q\mid n$ 时以 $n\ge q$ 即可）。因而
$$v_q(S_\kappa(r))\ge (R-r)s_q\ge R s_q/4 .\tag{3}$$
$R$ 取整；$r<q$ 使积分首项除以 $r$ 不损精度。

所有 (3) 可用于同一非零整数的范数。固定一个 $d_0$ 非平方及一组 Cartan 坐标。每个 $q$ 的 $d_q=d_0 l_q^2$；$z\mapsto l_q z$ 将其迭代加性频率重标乘同一非零元，上三角平移仅乘一个单位根，另一取向相当于 $\zeta_3\mapsto\zeta_3^{-1}$。这是每个 $q$ 在有限代数整数 $S=S_\kappa(1;d_0)$ 上的嵌入选择，不对 Tate 均匀子施加圆分自同构。对固定 $q$，不同 $r<R<p$ 给不同嵌入 $\zeta_p\mapsto\zeta_p^{a_qr}$、同一三次角。即使两个嵌入属于同一分解群，范数定义也按剩余次数如实重计。$q$ 在 $\mathbf Q(\zeta_{3p})$ 未歧，且所有其他共轭也是代数整数，故
$$\sum_{q\mid\operatorname{den}J}\sum_r (R-r)s_q\log q
 \le\log|\operatorname N_{\mathbf Q(\zeta_{3p})/\mathbf Q} S|
 \le 2(p-1)\log p .$$
于是
$$ \log\operatorname{den}J\ll p^2\log p/(Rk). \tag{4}$$

### 五、除去至多对数多个未检出的谱

下面暂设 $\log^+|J|\ge c_0p^2$，其中 $c_0>0$ 为绝对常数；最后一节会由 (4) 验证。取与同一原复嵌入相容的真几何尖，$|t|\le\exp(-c_1p)$。源 Jacobian 的最短周期至少 $p^{-C}$，且 $\|\int_c^x\|\ll |t|$，由 Belyi 高、矩阵引理及固定半径尖盘平均值不等式。取 $A$ 为任意真 $\mathbf Q$ 整 Hecke 对应 $T$ 所选出的好系统的等源因子。在 $F=H\mathbf Q(\zeta_{3p})$ 的三进位，绝对分歧指数至多六，其二部恰为二。原深零三型的惯性为驯四阶，故 $I_{F,3}$ 仍含作用为 $-1$ 的元素；素于三的挠部分被二杀。合绝对指数至多十二的好约化域，三初挠点的约化被该元素固定且被二杀，所以约化为零。形式坐标赋值至少 $1/12$；用 $[3]$ 在特征三通过相对 Frobenius 分解，两次乘三后赋值至少 $3/4>1/2$，进入对数单射区。故 $18T(1-u^j)[x-c]=0$ 对 $j=1,2$ 均成立。这里仅需 $A_g(H)$ 的两个相对角秩零；全域平凡角可有正秩。

真正的 $p$ 有限 Steinberg 型有有理字符。无除法中心字符和由满层拉推降回源，是范数 $p^{O(1)}$ 的 $\mathbf Q$ 整对应。其覆盖的是 $p$ 处 Steinberg 的未歧扭以及可能有该有限型的球形主系。后者只能是惯性平凡的主系：有限 Steinberg 亦可出现在真未歧主系的 $K(p)$ 不变量中。两类的本原导子在 $p$ 均至多一，因此全部真系统数 $m\ll p$（以固定其余导子 $9$ 或 $3^2$ 的 $\Gamma_0(9p)$ 维数控制）。球形系统若存在一律列作坏。全部好系统都是第一节的 $p$-JL 系统。

取好集合为 $w$ 谱支撑的整个有理系数轨。用 R2062 小整对应引理的 $F=\mathbf Q$ 情形：在指定的 $s$ 个好嵌入的 Galois 稳定子集中，只要 $s>C_0\log p$，便有非零整对应 $T$ 只支撑该集合，且 $\log(2+\|T\|)\ll(p/s)\log p<c_1p/2$。引理只用 Sturm 前 $p^{O(1)}$ 个好 Hecke 张满谱、所有共轭的实整特征值及有理迹。由 $18T(1-u^j)\int_c^x$ 是源 Jacobian 整周期且范数小于最短非零周期，得其等于零。在该 $T$ 的每个非零系统中，被选的纯角物理微分的积分均为零，因为其两个分量分别从 $(1-u^j)^*T^*$ 的像取得。删去这些完整系数轨，继续作同一步骤；结束时只剩至多 $C_0\log p$ 个好嵌入未获这个複积分等式。其余集合 $\mathcal G$ 对有理 Galois 全稳定。所有 $g\in\mathcal G$ 可在同一复尖使用同一 $\kappa$ 和同一可见三频。

### 六、真正首个大系数与原点排除

对 (2) 的固定三频同余类，令 $\mathcal I$ 为其中 $1\le n\le R$ 的整数；可见类选成包含所有惰素 $r\equiv2\bmod3$。考虑实 Hecke 行向量
$$ v_n=(a_n(g))_{g\in\mathcal G},\qquad n\in\mathcal I .$$
在原来的全部好嵌入上，这些行至少有秩 $k$，由 §1 式 (6) 的不同 $\delta_r$ 独取相应谱权重即得。删除 $C_0\log p$ 列使行秩至多下降这么多。把行按 $n$ 递增加入，在至少 $k-C_0\log p$ 处得到独立于此前各行的新行。

所有 $S_\kappa(n)$ 皆非零，且对全体复嵌入模至多 $p$，故
$$\sum_{n\in\mathbf F_p^\times}\log^-|S_\kappa(n)|\le2(p-1)\log p.$$
这也允许固定尖的频率统一伸缩、固定 $\kappa$ 取逆。在所需 $R$ 范围内，满足 $\log^-|S_\kappa(n)|>p^{5/6}$ 的 $n$ 不超过 $2p^{1/6}\log p$。取
$$ R=\lfloor p^{1/3+\epsilon/4}\rfloor .$$
因 $a\le3p^{1/3-\epsilon}$，有 $aR^2\le p^{1-\epsilon/3}$（充分大 $p$），故 §1 的干净标签条件成立；固定同余类素数定理及删去 $r\mid f$ 给 $k\gg_\epsilon R/\log p$。所以存在一个 $n\le R$，它既是独立新行，又有 $|S_\kappa(n)|\ge\exp(-p^{5/6})$。

取此前各行的一个基，与 $v_n$ 一起作实 Gram 矩阵。其条目属于 $\mathbf Z$，因为 $\mathcal G$ 含完整有理共轭且 $a_n(g)$ 是实代数整数。行范数由 $m\ll p$、$n\le R$ 及 Deligne 界得 $p^{O(1)}$。新 Gram 行列式为正整数；旧 Gram 行列式由 Hadamard 不超过 $\exp(CR\log p)$。所以 $v_n$ 到此前行空间的欧氏距离至少 $\exp(-C R\log p)$。以其正交投影除范数作单位系数向量，线性组合原 $\mathcal G$ 的规范物理微分；在指定尖，前 $n-1$ 次系数全消（不可见频率本来为零）。第 $n$ 次系数的模至少
$$ \exp(-p^{5/6}-C R\log p).$$
三处固定范围及 $p+1$ 的标准归一、把函数变为微分的尖宽因子、以及积分所除的 $n$ 均可吸收在此界内。每个规范物理微分的 Petersson 范数为 $p^{O(1)}$，由满层 $g(z/(3p))$ 与同一有界次幂群代数转换即得；组合系数欧氏范数一、项数 $O(p)$，同样适用。在固定半径的真尖盘内由 Cauchy 估计，除以 $|t|^{n+1}$ 后积分尾项至多 $\exp(C'R)\,p^{O(1)}$。当 $|t|\le e^{-c_1p}$ 且 $p$ 充分大时，已选第 $n$ 项严格支配余项。其积分不等于零，与第五节所有组成的积分为零矛盾。

最后须验证实际深复盘。由 (4)，
$$\log\operatorname{den}J \ll_\epsilon p^{4/3-\epsilon/2}(\log p)^2=o(p^{4/3}).$$
同一原线性 $\mathbf F_{p^2}$ 比较在 $K=M$ 上给有界次域上的真 CM 同构。对它的两独立周期应用 Gaudron–Rémond 的三维混合周期估计，已得全部有理 $J$ 皆满足 $h(J)\gg p^{4/3}$，详见[两个原独立周期的有理高度下界](../notes/2026-12-07-two-independent-original-periods-and-a-height-lower-bound-for-arbitrary-denominators.md)。故 $h(J)=\log|\operatorname{num}J|$ 且 $\log^+|J|=h(J)-o(h(J))$。重取二维混合周期，给 $p\sqrt{1+\log^+|J|}\ll 1+h(J)+\log p$，遂得 $\log^+|J|\gg p^2$。这恰是第五节的已用假设，且没有把非整 $J$ 当成整点。有限与复两边同用一个原点和同一 $p$。[Gaudron–Rémond，Théorème 1.3](https://ems.press/content/serial-article-files/43351#page=4)。

## 3. B 型：裸三次分拆的有向尖点型

### 一、同一真实有向点与四元数周期

取标准算术曲线 $Z=X_{\rm ns}(p)\times_j\{t^3=j\}$ 的光滑紧化。原 $E$ 的两种 Cartan 取向在 $M$ 上定义，各选一即给 $x=(x_E^{\rm or},\sqrt[3]J)\in Z(H)$。令 $u(t)=\zeta_3t$，在 $M$ 定义。可取 $\sigma\in\mathrm{Gal}(H/M)$ 使 $\sigma x=ux$。该关系在定向层成立。下文使用的 $p$ 处不变线在正规化子的反射下取负号，故要保留这层取向。

在 $B_{p,\infty}$ 的 $p$ 处取 $1+\mathfrak P_D$ 层并除中心。若 $\mathfrak P_D$ 为当地四元数除代数的极大理想，商 $\mathcal O_D^\times/\mathbf Z_p^\times(1+\mathfrak P_D)=C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$。取 $\beta=\theta_p|_C$。$M_p/\mathbf Q_p$ 未歧且有理均匀子 $p$ 的值一，从而 $\beta$ 精确三阶。当地 $D_p^\times$ 的两维型为 $\beta$ 从偶赋值子群诱导，另一条单位角为 $\beta^{-1}$；其余中心定为平凡。取与 $\theta_p$ 配对的真权线。JL 的 $\mathrm{GL}_2(\mathbf Z_p)$ 有限型是 $\mathrm{GL}_2(\mathbf F_p)$ 的尖点表示 $W_\beta$，本原导子指数二。可直接以正规椭圆单位的 JL 特征恒等式校准：在除代数侧的迹为 $\beta(t)+\beta^{-1}(t)$，在分裂群侧取其负。深零参数中可能的未歧规范改变不动单位；这里中心平凡，两个非平角在非分裂侧及 $p$ 型由同一 $\beta$ 标记。[Bushnell–Henniart，level-zero correspondence](https://doi.org/10.1016/j.jnt.2010.09.003)。

三处取 $\mathrm{GL}_2(\mathbf F_3)\to S_3$ 的标准两维型。$\theta_3$ 的环类导子为 $3^c,\ c=1,2$；后三幂范围来自 $1+9\mathcal O_{M,3}\subset(M_3^\times)^3$。在顶点 $\mathbf Z_3+3^{c-1}\mathcal O_{M,3}$ 上，稳定子 $\mathbf Q_3^\times\mathcal O_{3^{c-1},3}^\times$ 的最后一层商在三标上是全幺幂三群。标准型含所需非平角一次，非稳定元移开紧诱导支撑。这就是与 $\theta_3$ 同一环面积分的真实三测试；其余 $q\mid f$ 取乘子阶 $\mathcal O_{f,q}$ 的顶点。令 $a=3^{c-1}f$。

所得 Riesz 向量 $w$ 按 $\mathrm{Pic}(\mathcal O_a)$ 展成原有向 CM 点，各系数为三次根乘输运来的三型向量与 $p$ 端本原权线。$a=1$ 时 $\zeta_3$ 也是全局稳定子，此时 $\theta_3(\zeta_3)\theta_p(\zeta_3)=1$，由真全局角色在主 idèle 上平凡；两个标签的乘积相容，六个单位贡献同相。$a>1$ 时阶的单位只有 $\pm1$。在 $p$ 加的坐标是除代数剩余域的乘法单位标记：可在 $\mathbf Z[\zeta_3]$ 上直接用 $\sum_{z\in C}\beta(z)^{-1}[z]$ 而不除 $p+1$。故实际整坐标可选为单位根，或者在规范化选择下只再乘出自 $6p(p^2-1)$ 的因子。所有后用分母素均大于 $p+1$。

在 §1 的条件 $aR^2\le p^{1-\delta}$ 下，选其中 $k\gg R/\log R$ 个干净素数及实际整坐标 $\delta_r$，其独取式正是 §1 式 (6)。该式已经按全部底曲线几何同构及自身自同构计坏；增加本型的 $p$ 剩余权线不增加碰撞。原 $a=1$ 的单位相消按上段真实主 idèle 相容式处理。

$k=\#\{r\}\gg R/\log R$，故 $w$ 的真实谱中至少有 $k$ 个不同系统。Waldspurger 给每个支撑系统 $L(g_M,\theta,1)\ne0$。非 CM 的秩零接口为 Nekovář 定理 A′。若有 CM，因 $H/\mathbf Q$ 为 $S_3$，其唯一二次子域为 $M$；Nekovář A′ 的例外只需处理 CM 域等于 $M$。此时 $g_M$ 分为两个权二 Hecke 角色，和 $\theta$ 相乘的两个中央值皆非零，向 $\mathbf Q$ 作自守诱导给真 CM 权二新形式。Shimura 共轭及 Kato 秩零按照 R2057 Part II 即给 $A_g(H)$ 两个非平三角的秩零；亦可对 $H\supset M$ 的 Weil 限制按两共轭 Hecke 角色逐项分解。由此取 Galois 闭包得到实际有理好谱。[Nekovář，Theorem A′、§0.12](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4)；[Kato，Theorem 14.2](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=120)。

### 二、在每个物理尖一致的圆分整数

写 $G=\mathrm{PGL}_2(\mathbf F_p)$，$T_s$ 为分裂对角环面，$C$ 为非裂环面，$U$ 为上幺幂群。$W_\beta$ 的字符 $\chi$ 在恒等、非平幺幂、正则分裂、正则椭圆元上的值分别为 $p-1,-1,0,-\beta(t)-\beta(t)^{-1}$，全是整数。直接求和给
$$
 \dim W_\beta^{T_s}=\dim W_\beta^C=1,\qquad
 W_\beta|_U=\mathrm{Reg}_U-1.
$$
反射在 $W_\beta^C$ 上取负号：外陪集的半数是分裂二阶元，半数为非裂二阶元，后者的 $\beta(t)=1$。相应地真 $W_\beta|_C$ 不含 $\beta,\beta^{-1}$，此定向方法用的是裸三分拆而非对角的非平 $p$ 角。

记 $e_s,e_C$ 为两个平均投影，$e_b=p^{-1}\sum_t\zeta_p^{-bt}[u(t)]$，$b\ne0$。取使表示酉的内积，所有投影为正交投影。$\operatorname{tr}(e_Ce_b)$ 对全体 $b$ 为有理 Galois 共轭，且和为一；故无一为零。$\operatorname{tr}(e_se_b)=1/(p-1)$，因为 $T_s$ 单传递置换非零 $b$。选一个 $k_0\in G$ 使 $e_C[k_0]e_s\ne0$；不可约性保证存在，Schur 平均还允许它的算子范数不小于 $(p-1)^{-1/2}$。定义
$$
 A_b=(p-1)\operatorname{tr}\big(e_s e_b e_C[k_0]e_s\big),\qquad
 S_b=p(p^2-1)A_b . \tag{2}
$$
在秩一的 $e_b$ 空间，$e_bW_\beta^C$ 与 $e_bW_\beta^{T_s}$ 都非零，又 $e_C[k_0]e_s$ 映到第一条线，故 (2) 非零。循环迹可去掉一个 $e_s$。由整数特征表及三投影的分母，$S_b\in\mathbf Z[\zeta_p]$，全部 $S_b$ 是 $S_1$ 的共轭，且 $|S_b|\le p^{O(1)}$。特别
$$
 \log|\mathrm{N}_{\mathbf Q(\zeta_p)/\mathbf Q}S_1|\ll p\log p .
$$

这是规范新向量的真实微分系数。$g(z/(3p))$ 有满 $3p$ 层，$p$ 处为 $T_s$ 固定线：导子 $p^2$ 的新向量经对角共轭后固定 $K(p)$ 及分裂对角单位。把它作用以 $e_C[k_0]$ 并乘 (2) 的共同整数。对于每个非平 $b$，标准向量和所得向量的加性 $b$-分量均在同一条一维线上；相对乘数正是 $\operatorname{tr}(e_s e_b e_C[k_0]e_s)/\operatorname{tr}(e_s e_b)=A_b$。三处以 $1-u,1-u^2$ 的线性组合选择 $n\equiv2\bmod3$ 的频率。于是 $n<p,(n,3)=1$ 的真展开为该同余类上 $a_n(g)S_n$ 乘固定三标单位与尖宽规范，其余频率为零。

$G$ 的 Borel $B_0$ 在全部非裂环面上单传递到一个阶二稳定子：任取一个非实特征点 $s\in\mathbf F_{p^2}\setminus\mathbf F_p$，它的两共轭点集经 $s\mapsto b_0s+c_0$ 给所有这样的点对。故在每一实际尖可取 $h\in B_0$ 使该尖的环面为 $hCh^{-1}$。在这个尖用 $[h]e_C[k_0]$ 而不改变参考向量。对角部固定 $T_s$ 参考线，幺幂部在 $e_n$ 上只添单位根，因而所得频率为 $\zeta_p^{c n}S_{b n}$，$b\in\mathbf F_p^\times$ 在同一尖固定。此换标只作用在有限群系数；不对 Tate 参数用域自同构。每个 $g$ 的可见线仍在原 Galois 取向、原三 deck 中。三标折回几何源时，几何三群为 $Q_8$，其标准型中的两线由 $M$ 上的 deck 区分；所有 Weil 配对分量由相同有理有限群型输运。

### 三、整性、维数与两种窗口

固定第一节的 $r$ 以及 $d_g=\langle\delta_r,\mathrm{pr}_g w\rangle$。普通规范级数 $\sum_g d_g g$ 的标准傅里叶系数在每个 $q>p+1$ 整：当 $(n,3p)=1$ 时系数为 $\langle\delta_r,T_nw\rangle$，当 $3p$ 的任一素数整除 $n$ 时系数为零，因为本处在这两个素数都为导子指数二的深零尖点型。其标准满标平移在各尖保持整性，由素于 $q$ 的整模及固定 Weil 配对分量的 $q$ 展开原则。上节转换只以 $3,p,p-1,p+1$ 为可能分母。特别无需除某个在 $q$ 处可能非单位的 $S_b$，亦不需任何整 Jacquet–Langlands 映射。规范物理微分的 Petersson 范数至多 $p^{O(1)}$，因为上述对应只有多项式多个项且系数有此界。

凡原分母素 $q$ 都有 $q>p+1$ 且 $p\mid v_q(\operatorname{den}J)$（R2）。在所取窗口 $q\nmid f$；因 $\theta$ 正是 $J$ 的 Kummer 角，必 $3\mid v_q(\operatorname{den}J)$。故在相应 Tate 尖、经未歧扩张选全射影标记，$t=q_{3p}$ 满足 $s_q=v_q(t)=v_q(\operatorname{den}J)/(3p)\ge1$。在 $Z$ 取 $D=j^*(\infty)$、$d=\deg D$。$[dx-D]\in\mathrm{Jac}(Z)(H)$，且对 $i=1,2$ 有 $(1-u^i)[dx-D]=(1-\sigma^i)[dx-D]$。故在好系统的相对角上，从真尖到 $x$ 的阿贝尔 $q$ 进对数为零，常数尖项由 Manin–Drinfeld 去除。将上述整级数代入，由 §1 式 (6)、(2)，对每个 $r$ 有
$$
 v_q(S_{b r})\ge (R-r)s_q.
$$
这里根单位不影响赋值，在同一 $q$ 的所有 $r$ 上固定 $b$。对 $n>R$ 逐项积分所除的 $n$ 由 $v_q(n)\le(n-R)s_q$ 支付。不同 $r$ 给同一 $S_1$ 的不同嵌入，窗中 $R<p$；范数按剩余次数计。因 $S_1$ 整且所有共轭模至多 $p^{O(1)}$，
$$
 \log \operatorname{den}J\ll p^2\log p/(Rk). \tag{3}
$$

固定两地有限型的算术新系统嵌入数 $m\ll p$。下面给不依赖导子 $9p^2$ 全体维数的证明。在满标 $K(p)$ 处取标量子群不变后，Weil 配对分量至多留下两个 $p$ 部（二次剩余陪集）；固定三层也只给有界数。固定每个分量的 $\Gamma(3)$ 后，变化 $p$ 的几何群为 $\mathrm{SL}_2(\mathbf F_p)$，或中心商。$\Gamma(3)$ 的一个固定有限生成集对每个有限 $\Gamma(3)$ 模 $V$ 给 $\dim H^1(\Gamma(3),V)\le C\dim V$，因为一上闭链由各生成元的值决定。对该有限级覆盖在特征零用膨胀限制或 Shapiro，$H^1$ 内某几何有限型 $V$ 的重数即由此式控制，尖点上同调为其子商。取 $V=W_\beta$ 的限制（或其不可约分量），总维为 $p-1$；三标数量固定。全层复谱的每个算术系统在上述表示重数中至少出现一次，特征零比较在包括各 Weil 配对的分量上进行；完整标量在原有限型及原平凡中心系统上均平凡。故得 $m\ll p$。等价地，作为 $G$ 表示，全部有界个稳定分量的固定型重数由 $\mathrm{Hom}(W_\beta,H^1)$ 读出，有限型含有另一中心角的系统可一并计作坏。

$\chi$ 为整数值，按整个角色求和且不除群阶的对应从全算术满层拉推到 $Z$，给有理整型截取。以下使用 R2062 的短 Hecke 对应引理和上述单 Steinberg 稿 §§5–6，将指数写明。若 $\log^+|J|\ge c_0p^2$，真复尖参数满足 $|t|\le e^{-c_1p}$。三处 $F=H\mathbf Q(\zeta_{3p})$ 的绝对分歧指数至多六，二部恰二；三型的驯四惯性在 $I_F$ 仍含 $-1$。从真好化后指数至多十二的模型及 $[3]$ 特征三经相对 Frobenius 分解，得每个好谱等源商的 $F$ 有理挠指数整除 $18$：素于三部分被二杀，三初部分规约为零，两次乘三由深度至少 $1/12$ 达到至少 $3/4$，进入对数单射区。因此 $18T(1-u^i)[x-c]=0$ 对每个支撑在所测好谱的有理整 Hecke 对应 $T$ 成立。$T$ 无须和 $u$ 交换。

当好谱中还有 $s>C_0\log p$ 个未被检出的有理共轭嵌入时，作用于全固定型的整数 Hecke 格、Sturm 界及实代数整数范数分离，给只支撑在这些嵌入且非零的 $T$，其 $\log(2+\|T\|)\ll(p/s)\log p<c_1p/2$。最短原周期至少 $p^{-C}$；$T(1-u^i)$ 的积分是如此短的周期，故确切等于零。依次删除其整个支撑，最后至多 $C_0\log p$ 个好嵌入未检出。每个已检出的纯三频物理微分因此都有确切为零的复积分。

已检出系统上按大小排列所有 $1\le n\le R$、$n\equiv2\bmod3$ 的 Hecke 行 $(a_n(g))_g$，由 §1 式 (6) 得行秩 $\ge k-C_0\log p$。每一新增线性独立行到此前诸行的距离至少 $\exp(-C R\log p)$：各行的实 Gram 矩阵在 Galois 闭包后有整数条目，非零行列式至少为一，而旧行列式由 Hadamard 控制。由 (2)，任意 $0<\delta<1$，不足 $e^{-p^{1-\delta}}$ 的 $|S_n|$ 只出现 $O(p^\delta\log p)$ 次。若 $k\gg p^\delta\log p$，选一新增独立且 $|S_n|\ge e^{-p^{1-\delta}}$ 的行，以单位复系数组合微分清除前面各项。其第一非零系数模至少 $\exp(-p^{1-\delta}-C R\log p)$，积分除以 $n$ 和固定三标归一均无损于此式的常数。真公用尖盘的 Cauchy 界给余项除以 $|t|^{n+1}$ 后至多 $\exp(CR)p^{O(1)}$。当 $R\log p=o(p)$，主项在上述深盘严格支配，矛盾。

一般有理 $J$ 取 $R=\lfloor p^{1/3+\epsilon/4}\rfloor,\delta=1/6$，可先限 $0<\epsilon<1/3$。$a\le3p^{1/3-\epsilon}$ 使 $aR^2\le p^{1-\epsilon/3}$，(3) 给 $\log\operatorname{den}J=o(p^{4/3})$。同一 $K=M$ 的[三维混合周期](../notes/2026-12-07-two-independent-original-periods-and-a-height-lower-bound-for-arbitrary-denominators.md)给 $h(J)\gg p^{4/3}$，故 $h(J)\sim\log^+|J|$；继而二维混合周期的 $p\sqrt{1+\log^+|J|}\ll 1+h(J)+\log p$ 强迫 $\log^+|J|\gg p^2$。已整子支直接由二维下界得同一深盘。此时取 $R=\lfloor p^{\epsilon/4}\rfloor,\delta=\epsilon/8$（可先限 $0<\epsilon<1$），$f\le p^{1-\epsilon}$ 足以保证 $aR^2\le p^{1-\epsilon/3}$ 及所需干净独立行数。由上段的矛盾得两项结论。[Gaudron–Rémond，Théorème 1.3](https://ems.press/content/serial-article-files/43351#page=4)。

同一最后取值也适用于单 Steinberg 稿中已知 $J$ 整的相对野三支：其 $S_\kappa(n)$ 在至多 $2(p-1)$ 次的同一圆分域中，负对数和仍为 $O(p\log p)$，其余步骤与上段相同，故该已整相对支也可取 $f\le p^{1-\epsilon}$。



## 4. 已整输入的共同参数与量词边界

在 A 型中，§2 的最后首项比较也允许将损失门 $p^{5/6}$ 换成任意 $p^{1-\delta'}$。假设 $J$ 已整且 $f\le p^{1-\epsilon}$，取
\[
 R=\lfloor p^{\epsilon/4}\rfloor,\qquad \delta'=\epsilon/8.
\]
则 $aR^2\le p^{1-\epsilon/3}$，$k\gg R/\log p$；圆分范数使坏频率至多 $O(p^{\epsilon/8}\log p)$，而独立新行数至少 $k-O(\log p)$。同时 $R\log p=o(p)$。原二维混合周期下界直接给 $\log^+|J|\gg p^2$，所以同一 $18$ 倍挠等式及真实第一非零项给矛盾。B 型已在 §3 以相同参数完成。全分母时两型均取 $R=p^{1/3+\epsilon/4}$，使
\[
 \log\operatorname{den}J\ll_\epsilon
       p^{4/3-\epsilon/2}\log^2p=o(p^{4/3}).
\]
原三维周期下界 [R2063](R2063-two-independent-original-periods-and-arbitrary-rational-height.md) 先给无穷位占主导，再由 [R2061](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md) 的二维式给真深复尖盘。此顺序没有循环使用整性，也没有把一般有理原点换成无关整数点。

仍未排除 A 型 $\theta_p\ne1$ 的异三商、过大 $f$，或其它变化原 Cartan 域。真 $2$-new 整 Jacquet–Langlands 格未在本文建立；本证明从标量 Brandt 系数和好整模型的 $q$ 展开原则取得所需整性。所有有限位和复位等式来自同一原点；没有新增原素数扫描。

## 来源、冻结文本与核查

- [单 Steinberg 型全文](../notes/2026-12-07-multiple-frequencies-of-the-single-steinberg-type-in-the-wild-cubic-relative-window.md)，源提交 82a3512f1467a960ce3d349c0a53aff28d451a9f。
- [裸双分歧的有向尖点型全文](../notes/2026-12-07-the-oriented-cuspidal-type-when-the-bare-cubic-ramifies-at-three-and-p.md)，源提交 8eb98a9fc2dcf2870006b0ce57684781a7db296a。
- [非交换端同态计数全文](../notes/2026-12-07-counting-noncommuting-contacts-for-the-two-wild-cubic-conductor-windows.md)，源提交 24c4036c25417bacb3f0762a7fd7ad0026296455，blob 4d26ba38ae8836d8fe2328728eb5d561efe38a0a。

三份源稿均已由 root 全文核查，global/kummer 亦作独立检查。特别核过 $r\mid\operatorname{cont}(\alpha)$ 时先除 $r$ 再计坏源、$a$ 可超过 $\sqrt p$、两个真实有限型的环面积分、$q>p+1$ 全尖整性、野三域上的 $18$ 倍挠，以及按完整有理共轭取 Gram 行列式。已刊主接口为 [Cai–Shu–Tian §2](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf)、[Nekovář A′](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf)、[Kato §14](https://www.numdam.org/article/AST_2004__295__117_0.pdf) 与 [Gaudron–Rémond Th.1.3](https://ems.press/content/serial-article-files/43351)；深零 JL 规范可参 [Bushnell–Henniart](https://doi.org/10.1016/j.jnt.2010.09.003)。本定理仍不是全部原 Serre 问题的完成结论。
