# 与原旋转三商相差的野三次角色及单一 Steinberg 型的多频率检验

令 $M=\mathbf Q(\sqrt{-3})$，$E/\mathbf Q$ 非 CM，$p>37$ 是原模 $p$ 非裂 Cartan 正规化子异常素数，二次商域为 $M$。沿 R2057 Part I 取原 $p$ 旋转三次角色和原 $T^3-J$ 分拆角在一组确定取向下的商 $\theta$，设 $\theta_3$ 非平而 $\theta_p=1$。记 $H/M$ 为 $\theta$ 切出的域，$H/\mathbf Q$ 为 $S_3$；$f$ 表示去 $3p$ 的环类导子。我们的结论是，对任意固定 $0<\epsilon<1/6$，若 $f\le p^{1/6-\epsilon}$ 则 $p$ 有仅依 $\epsilon$ 的有效上界。允许任意原分母，不要求另一真实六邻母的根号。只对上述真实相对角色作断言。下文写 $v_q(q)=1$；$\|\cdot\|$ 在复 Jacobian 上取典范主极化度量。

## 一、实际三进测试向量和几何环类点

用在 $p,\infty$ 分歧的定四元数代数 $B$。在 $p$ 取极大阶单位的不变量，在三处取模三主同余型 $W$，即 $\mathrm{GL}_2(\mathbf F_3)$ 平凡中心的二维尖点表示，通过 $\mathrm{PGL}_2(\mathbf F_3)=S_4\to S_3$ 为标准表示。其余取球形。在 $p$，JL 对应是 Steinberg 的未歧扭；在三处为由 $W$ 紧诱导的深零尖点型。$W$ 排除一维的自守表示，故此空间仅有权二尖点系统，真导子 $9p$。$M_p$ 未歧二次，$\theta_p=1$，在两种未歧扭的 quaternionic 一维表示上 $M_p^\times$ 均作用平凡，因为均匀子取有理 $p$ 且范数 $p^2$。

设 $\theta_3$ 的最小环类导子为 $3^c$。因 $1+9\mathcal O_{M,3}\subset (M_3^\times)^3$（对数在 $1+3\mathcal O_{M,3}$ 可逆），有 $c=1$ 或 $2$。令 $s^2=-3$，在 $M_3$ 取格 $\Lambda=\mathbf Z_3+3^{c-1}\mathcal O_{M,3}$。$M_3^\times$ 对其射影顶点的稳定子是 $\mathbf Q_3^\times\mathcal O_{3^{c-1},3}^\times$。以 $1,3^{c-1}s$ 为基，乘子单位的模三像为标量乘完整下单幺群，射影核为 $\mathcal O_{3^c,3}^\times$（在中心外），因此 $\theta_3$ 在此幺群上为非平角色。$W$ 在幺群上恰含两个非平三次角，各一次。取与 $\theta_3$ 配对的一条，系数可归一为 $\mathbf Z[\zeta_3]$ 中单位。在局部紧诱导中取支撑于该顶点的向量；非稳元（包括 $s$）将支撑移开，稳群内 Haar 配对非零。这一步同时支付真 $\theta_3$ 及其最后一层导子，并不提升原曲线的几何三标。

置 $a=f3^{c-1}$。在 $q\mid f$ 取乘子阶 $\mathcal O_{f,q}$ 的顶点。按 $\mathrm{Pic}(\mathcal O_a)$ 展开同一个 $\theta$ 环面积分，得 quaternionic 空间上的 Riesz 向量 $w$。其在每个带 $\mathcal O_a$-取向的 CM 类处有一个三标向量，即上述幺群本原特征向量经完整标架输运，再乘一个三次根。类代表改变引起的角由输运反向抵消。整体 Haar 以单项系数为一归一；有限稳定子的分母仅含 $2,3$，可用无除法轨和。$a=1,c=1,f=1$ 且 $\theta_p=1$ 实际不会发生，因为 $\mathrm{Pic}(\mathcal O_3)$ 平凡。故可取 $a>1$，此阶的单位只有 $\{\pm1\}$。有限双陪集的几何模型是特征 $p$ 的超奇椭圆曲线配素于 $p$ 的模三框，忘去框后为极大阶 Brandt 类。素于 $3p$ 的标准 $T_n$ 按全部阶 $n$ 子群求和；$p$ 处的双侧素理想为 Frobenius 的置换。以上也可用极大阶理想格实现；采用同一 Hecke 篇幅的 Bruhat–Tits/Satake 计数规范，即 $T_r$ 在好素 $r$ 计 $r+1$ 项，规范权二系统的特征值为 $a_r(g)$。

## 二、可独取的真实 Brandt 系数

设 $12a^2R^2<p$。取惰于 $M$ 且不除 $3ap$ 的素数 $r$ 满足 $R/2<r<3R/4$。对于每个 $r$，在一次真正的 $r$-下降同源末点选一三标整泛函 $\delta_r$。可归一使
$$
 \langle\delta_r,T_n w\rangle=0\quad(1\le n\le R,\ 3\nmid n,\ n\ne r),
 \qquad \langle\delta_r,T_r w\rangle\in\mathbf Z[\zeta_3,1/6]^\times . \tag{1}
$$
后一值可取为单位根乘 $2,3$ 的有界幂。下面验证所有可能的碰撞。

复环类主域 $\mathcal O_M$ 类数一，任一上述 $\mathcal O_a$ 类都可由同一 $j=0$ 曲线 $E_0$ 的循环 $a$ 同源取得。其对偶是素因子逐层取唯一上升方向所得的 $a$ 同源；等价地可用格 $\mathcal O_a\subset\mathcal O_M$ 和各理想类。选所有这些同源在 $p$ 的好约化和相容的素于 $p$ 标架。若从两种真实源分别作阶 $m,n\le R$ 子群的商后得到几何同构，合回 $E_0$ 得整端同态 $\beta$，范数为 $a^2mn$。$E_0$ 的 $\zeta_3$ 是范数一的真正自同构。若 $[\beta,\zeta_3]\ne0$，其范数为 $p$ 的正倍数，因为最大阶模唯一 $p$ 双侧素理想交换，同时不超过 $4a^2mn<p$。故 $\beta\in M$。这还给原几何同构的特征零提升：令来自 $E_0$ 的两个复同源为 $h_1,h_2$，以同一个 CM 整端 $\beta$ 作拟同源 $h_2\beta\widehat h_1/(\deg h_1\deg h_2)$。所有分母均素于 $p$；每个分母素的 Tate 格由好约化专化辨认，拟同源在这些格上恰为原特殊纤维同构，故整且度一。由于 $\beta$ 保持 $M$ 取向，提升的同构也保持该取向及原三标输运。相同论证用于额外自同构；目标 CM 阶的单位仅 $\pm1$。

选定末点的复乘子阶导子为 $ar$。若真 $T_n$ 的某项到达它，必须 $r\mid n$，否则 $r$ 处 Tate 格不变，乘子阶仍在 $r$ 极大。所取范围遂迫 $n=r$。由 $ar$ 返回 $a$ 的 $r$ 上升核唯一；因此不会有其他类的反取向或别的三标相位抵消。最后在目标三标 $W$ 的整函数坐标中读取该非零向量的一个单位坐标即得 (1)。在所有 $r$ 上，$T_rw$ 两两线性独立，因逐件可由 (1) 的不同 $\delta_r$ 区分。令 $k$ 为这些素数的数目。

由谱分解，$w$ 至少支撑 $k$ 个不同的真正系统。逐一以真实 $\theta$-Waldspurger 与 Nekovář 定理 A′ 得 $A_g(H)$ 两个非平 $\operatorname{Gal}(H/M)$ 角的秩皆零。三种补充条件分别是：测试取非零的是完整环面积分，不是单个局部向量；$p$ 的 Steinberg 单值不为零，故这些系统不可能有 CM；$\theta$ 切出的正是原相对 $S_3$ 域。[Cai–Shu–Tian, §2](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf#page=16)；[Nekovář, Theorem A′ and §0.12](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4)。

## 三、同一物理微分的整级数

取未经扭曲的原对角曲线 $X$。原点经 $H$ 辨认为 $x$，几何 deck $u$ 在 $M$ 定义且某个 $\sigma\in\operatorname{Gal}(H/M)$ 满足 $\sigma x=ux$。源的 $p$ 标为非裂 Cartan 中的非平三次角 $\kappa$；射影 Steinberg 表示是 $\mathbf P^1(\mathbf F_p)$ 上坐标和为零的子空间。非裂 Cartan 在该射影线上单传递，故 $\kappa,\kappa^{-1}$ 各有一真线。它们配 $W$ 在三处的两个逆角后，反射交换这两个张量并给一条有理不变线。在 $M$ 上用 $1-u$ 与 $1-u^2$ 的固定线性组合可取出任一纯角；这两个组合各自系数和为零。

在固定真尖，以 $t=q_{3p}$ 为参数，固定非平可见角 $\kappa$ 以及与所取 $r\equiv2\bmod3$ 对应的三标幺幂角。取 $\delta=\tau^2\in\mathbf F_p$ 非平方及本原 $\zeta\in\mu_p$。对于 $3\nmid n$, $p\nmid n$，在所选三频同余类的规范 $g$ 物理展开系数为
$$ c_n(g)=\varepsilon_n\,a_n(g)\,S_\kappa(n),
 \qquad S_\kappa(n)=\sum_{z\in\mathbf F_p}\kappa([z+\tau])\zeta^{nz}. \tag{2}
$$
这里 $\varepsilon_n$ 是与 $g$ 无关的非零因子；其绝对值和倒数为 $p^{O(1)}$，在每个 $q>p+1$ 为单位。另一三频及 $3\mid n$ 的系数为零。具体地，从 $g(z/(3p))$ 的标准满标首系数一出发。$p$ 处参考向量为固定下 Borel 的 Steinberg 向量，在 $0$ 取 $p$、其余取 $-1$；其每一非平加性频率的求和都是 $p+1$。物理向量的坐标是上述三次根。三处通过 $W$ 的换位固定线与两条三转线，给固定非零三次 Gauss 因子及选频投影。比较各真幺幂 Whittaker 泛函，素于 $3p$ 的 $n$ 只把加性频率乘 $n$，其他位置是同一规范的 $a_n(g)$。固定尖的上三角坐标平移至多附上 $n$ 次根单位，相反取向可将 $\kappa$ 换成其逆。每个 $S_\kappa(n)$ 都是非零代数整数：$\mathbf Q(\zeta)$ 与 $M$ 不交，$\Phi_p$ 不可能整除系数 $\kappa([z+\tau])$ 不恒定的次数至多 $p-1$ 多项式。固定 $d,\kappa$ 后全部 $n\in\mathbf F_p^\times$ 都是 $S_\kappa(1)$ 的共轭，$\kappa$ 取逆的另一组亦是它在 $\mathbf Q(\zeta_{3p})$ 中的共轭。

为使 (1) 真正给整微分，记 $d_g=\langle\delta_r,\operatorname{pr}_g w\rangle$，按整个相同本征系统取和。普通规范形式 $F=\sum_g d_g g$ 的标准尖展开对每个 $q>p+1$ 整：$3\mid n$ 时系数零，$n=p^e m,\ (m,3p)=1$ 时为 $\langle\delta_r,T_m U_p^e w\rangle$。这里 $U_p$ 取双侧素理想置换并依固定 JL 规范乘共同符号，使其特征值等于 Steinberg 的 $a_p(g)=\pm1$；所有系数为 $\mathbf Z[\zeta_3,1/6]$ 元。这个谱等式不要求单个 $d_g$ 整。

满标平移 $F(z/(3p))$ 的标准尖仍整。$q\nmid3p$，固定 Weil 配对的满层整模型在 $q$ 的几何特纤维不可约，故一步步除均匀子或用 $q$ 展开原则，即令其在每个满尖及整个好分量仍整。其他 Weil 配对分量可用标准新向量的行列式对角单位固定性辨认。有限群作用把参考张量送到所选物理张量可用同一个群代数元完成：Schur 正交的分母至多含 $|\mathrm{GL}_2(\mathbf F_3)\times\mathrm{GL}_2(\mathbf F_p)|$、参考向量的平方范数和固定 $3$ 型常数；Steinberg 参考向量平方范数为 $p(p+1)$，故皆为 $q$ 单位。取其作用后得到的真实纯角微分，对包括 $p,3$ 所有倍频的展开整于 $q$，同时对 $n<R<p$ 具有公式 (2) 且 $a_n(g)$ 的相应组合由 (1) 给定。这里从标量 Brandt 级数的标准尖整性推导了全部所需整性，不需假定 Jacquet–Langlands 在整格上是同构。

## 四、全部原分母及同一个圆分范数

在任一原分母素 $q$ 处，R2 的真 Tate 条件给 $q>p+1$ 且 $p\mid v_q(\operatorname{den}J)$。此处 $q>f$，原旋转在 $q$ 的惯性平凡，因此若 $3\nmid v_q(\operatorname{den}J)$，裸三次分拆在 $q$ 分歧，与真实相对角的 $q\nmid f$ 矛盾。故 $3p\mid v_q(\operatorname{den}J)$。经过不增加分歧指数的基变换，可以取得完整射影 Tate 标架及三次相对标记：Tate 均匀子的单位部分在未歧扩域中有 $3p$ 次根，共同的二次标量扭不改变射影标。于是
$$s_q=v_q(t)=v_q(\operatorname{den}J)/(3p)\ge1.$$

对每个好 $g$，$D=j^*(\infty)$、$d=\deg D$ 给 $Z=[d x-D]$，有 $(1-u^j)Z=(1-\sigma^j)Z$。所以在 $A_g$ 上与非平 deck 角配对的点差为挠；用 Manin–Drinfeld 去掉任一几何尖的常数项。对第三节的纯角微分及这些微分的任意线性组合，从该尖积分到 $x$ 的 $q$ 进对数皆为零。这是良约化 Jacobian 上的阿贝尔对数；在真 Tate 尖盘内其展开为从零常数项逐次积分。对每个 (1) 的 $r$ 取第三节的整组合。$1\le n\le R$ 只有 $r$ 次系数不为零，其值为 $q$ 单位乘 $S_\kappa(r)$。对 $n>R$，系数整且 $v_q(n)\le (n-R)s_q$（$q>p+1>R+1$，$q\mid n$ 时以 $n\ge q$ 即可）。因而
$$v_q(S_\kappa(r))\ge (R-r)s_q\ge R s_q/4 .\tag{3}$$
$R$ 取整；$r<q$ 使积分首项除以 $r$ 不损精度。

所有 (3) 可用于同一非零整数的范数。固定一个 $d_0$ 非平方及一组 Cartan 坐标。每个 $q$ 的 $d_q=d_0 l_q^2$；$z\mapsto l_q z$ 将其迭代加性频率重标乘同一非零元，上三角平移仅乘一个单位根，另一取向相当于 $\zeta_3\mapsto\zeta_3^{-1}$。这是每个 $q$ 在有限代数整数 $S=S_\kappa(1;d_0)$ 上的嵌入选择，不对 Tate 均匀子施加圆分自同构。对固定 $q$，不同 $r<R<p$ 给不同嵌入 $\zeta_p\mapsto\zeta_p^{a_qr}$、同一三次角。即使两个嵌入属于同一分解群，范数定义也按剩余次数如实重计。$q$ 在 $\mathbf Q(\zeta_{3p})$ 未歧，且所有其他共轭也是代数整数，故
$$\sum_{q\mid\operatorname{den}J}\sum_r (R-r)s_q\log q
 \le\log|\operatorname N_{\mathbf Q(\zeta_{3p})/\mathbf Q} S|
 \le 2(p-1)\log p .$$
于是
$$ \log\operatorname{den}J\ll p^2\log p/(Rk). \tag{4}$$

## 五、除去至多对数多个未检出的谱

下面暂设 $\log^+|J|\ge c_0p^2$，其中 $c_0>0$ 为绝对常数；最后一节会由 (4) 验证。取与同一原复嵌入相容的真几何尖，$|t|\le\exp(-c_1p)$。源 Jacobian 的最短周期至少 $p^{-C}$，且 $\|\int_c^x\|\ll |t|$，由 Belyi 高、矩阵引理及固定半径尖盘平均值不等式。取 $A$ 为任意真 $\mathbf Q$ 整 Hecke 对应 $T$ 所选出的好系统的等源因子。在 $F=H\mathbf Q(\zeta_{3p})$ 的三进位，绝对分歧指数至多六，其二部恰为二。原深零三型的惯性为驯四阶，故 $I_{F,3}$ 仍含作用为 $-1$ 的元素；素于三的挠部分被二杀。合绝对指数至多十二的好约化域，三初挠点的约化被该元素固定且被二杀，所以约化为零。形式坐标赋值至少 $1/12$；用 $[3]$ 在特征三通过相对 Frobenius 分解，两次乘三后赋值至少 $3/4>1/2$，进入对数单射区。故 $18T(1-u^j)[x-c]=0$ 对 $j=1,2$ 均成立。这里仅需 $A_g(H)$ 的两个相对角秩零；全域平凡角可有正秩。

真正的 $p$ 有限 Steinberg 型有有理字符。无除法中心字符和由满层拉推降回源，是范数 $p^{O(1)}$ 的 $\mathbf Q$ 整对应。其覆盖的是 $p$ 处 Steinberg 的未歧扭以及可能有该有限型的球形主系。后者只能是惯性平凡的主系：有限 Steinberg 亦可出现在真未歧主系的 $K(p)$ 不变量中。两类的本原导子在 $p$ 均至多一，因此全部真系统数 $m\ll p$（以固定其余导子 $9$ 或 $3^2$ 的 $\Gamma_0(9p)$ 维数控制）。球形系统若存在一律列作坏。全部好系统都是第一节的 $p$-JL 系统。

取好集合为 $w$ 谱支撑的整个有理系数轨。用 R2062 小整对应引理的 $F=\mathbf Q$ 情形：在指定的 $s$ 个好嵌入的 Galois 稳定子集中，只要 $s>C_0\log p$，便有非零整对应 $T$ 只支撑该集合，且 $\log(2+\|T\|)\ll(p/s)\log p<c_1p/2$。引理只用 Sturm 前 $p^{O(1)}$ 个好 Hecke 张满谱、所有共轭的实整特征值及有理迹。由 $18T(1-u^j)\int_c^x$ 是源 Jacobian 整周期且范数小于最短非零周期，得其等于零。在该 $T$ 的每个非零系统中，被选的纯角物理微分的积分均为零，因为其两个分量分别从 $(1-u^j)^*T^*$ 的像取得。删去这些完整系数轨，继续作同一步骤；结束时只剩至多 $C_0\log p$ 个好嵌入未获这个複积分等式。其余集合 $\mathcal G$ 对有理 Galois 全稳定。所有 $g\in\mathcal G$ 可在同一复尖使用同一 $\kappa$ 和同一可见三频。

## 六、真正首个大系数与原点排除

对 (2) 的固定三频同余类，令 $\mathcal I$ 为其中 $1\le n\le R$ 的整数；可见类选成包含所有惰素 $r\equiv2\bmod3$。考虑实 Hecke 行向量
$$ v_n=(a_n(g))_{g\in\mathcal G},\qquad n\in\mathcal I .$$
在原来的全部好嵌入上，这些行至少有秩 $k$，由 (1) 的不同 $\delta_r$ 独取相应谱权重即得。删除 $C_0\log p$ 列使行秩至多下降这么多。把行按 $n$ 递增加入，在至少 $k-C_0\log p$ 处得到独立于此前各行的新行。

所有 $S_\kappa(n)$ 皆非零，且对全体复嵌入模至多 $p$，故
$$\sum_{n\in\mathbf F_p^\times}\log^-|S_\kappa(n)|\le2(p-1)\log p.$$
这也允许固定尖的频率统一伸缩、固定 $\kappa$ 取逆。在所需 $R$ 范围内，满足 $\log^-|S_\kappa(n)|>p^{5/6}$ 的 $n$ 不超过 $2p^{1/6}\log p$。取
$$ R=\lfloor p^{1/3+\epsilon/2}\rfloor .$$
因 $a\le3p^{1/6-\epsilon}$，第二节的小度条件成立；固定同余类素数定理及删去 $r\mid f$ 给 $k\gg_\epsilon R/\log p$。所以存在一个 $n\le R$，它既是独立新行，又有 $|S_\kappa(n)|\ge\exp(-p^{5/6})$。

取此前各行的一个基，与 $v_n$ 一起作实 Gram 矩阵。其条目属于 $\mathbf Z$，因为 $\mathcal G$ 含完整有理共轭且 $a_n(g)$ 是实代数整数。行范数由 $m\ll p$、$n\le R$ 及 Deligne 界得 $p^{O(1)}$。新 Gram 行列式为正整数；旧 Gram 行列式由 Hadamard 不超过 $\exp(CR\log p)$。所以 $v_n$ 到此前行空间的欧氏距离至少 $\exp(-C R\log p)$。以其正交投影除范数作单位系数向量，线性组合原 $\mathcal G$ 的规范物理微分；在指定尖，前 $n-1$ 次系数全消（不可见频率本来为零）。第 $n$ 次系数的模至少
$$ \exp(-p^{5/6}-C R\log p).$$
三处固定范围及 $p+1$ 的标准归一、把函数变为微分的尖宽因子、以及积分所除的 $n$ 均可吸收在此界内。每个规范物理微分的 Petersson 范数为 $p^{O(1)}$，由满层 $g(z/(3p))$ 与同一有界次幂群代数转换即得；组合系数欧氏范数一、项数 $O(p)$，同样适用。在固定半径的真尖盘内由 Cauchy 估计，除以 $|t|^{n+1}$ 后积分尾项至多 $\exp(C'R)\,p^{O(1)}$。当 $|t|\le e^{-c_1p}$ 且 $p$ 充分大时，已选第 $n$ 项严格支配余项。其积分不等于零，与第五节所有组成的积分为零矛盾。

最后须验证实际深复盘。由 (4)，
$$\log\operatorname{den}J \ll_\epsilon p^{4/3-\epsilon}(\log p)^2=o(p^{4/3}).$$
同一原线性 $\mathbf F_{p^2}$ 比较在 $K=M$ 上给有界次域上的真 CM 同构。对它的两独立周期应用 Gaudron–Rémond 的三维混合周期估计，已得全部有理 $J$ 皆满足 $h(J)\gg p^{4/3}$，详见[两个原独立周期的有理高度下界](2026-12-07-two-independent-original-periods-and-a-height-lower-bound-for-arbitrary-denominators.md)。故 $h(J)=\log|\operatorname{num}J|$ 且 $\log^+|J|=h(J)-o(h(J))$。重取二维混合周期，给 $p\sqrt{1+\log^+|J|}\ll 1+h(J)+\log p$，遂得 $\log^+|J|\gg p^2$。这恰是第五节的已用假设，且没有把非整 $J$ 当成整点。有限与复两边同用一个原点和同一 $p$。[Gaudron–Rémond，Théorème 1.3](https://ems.press/content/serial-article-files/43351#page=4)。
