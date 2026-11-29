# R1291：固定高 K 群、同角色的实际 Artin 单位线及 Gaussian 三盘界

日期：2026-11-29。**已证明，范围与有限例外如下。** 会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

沿 R1285 固定 $K=\mathbf Q(\sqrt{-d})$、$d\in\{11,19,43,67,163\}$、$A=A_d$、$H=\mathbf Q(A[2])$。考察 R1285 的实际曲线 $F$，包括 R1287 所有标量 $c$。对固定正整数 $n$，除固定有限群 $K_{2n}(\mathcal O_H)$ 的阶的素因子外，R1252 的变化圆分层在 $\omega^{-n}$ 上的相对类群障碍完全消失。取 $n=2$ 得同一 $\chi=\omega^{-2}$ 下所有实际二商标准包的全局来源至多一条同态线。在 $p\equiv7\bmod12$、$p\nmid B_{p-3}$ 时，Gaussian 局部完整二商在真实 fine 参数中有**偶常数单位和奇三次单位**。因此对同一个 $d,p$，至多三个原 Gaussian 粗剩余盘能容纳这些曲线；不假定固定 CM 对照行自身非零，也不要求 R1288 的 (GD.3) 失败。

## 1. 原固定域上的准确类群角色

记 $J=H(\zeta_p)$，$\Delta=\operatorname{Gal}(J/H)$。因 $H$ 在 $p$ 未分歧而 $\mathbf Q(\zeta_p)/\mathbf Q$ 在 $p$ 全分歧，$\operatorname{Gal}(J/\mathbf Q)=S_3\times\Delta$、$\Delta=\mathbf F_p^\times$，用实际圆分特征 $\omega$ 记其剩余角色。固定 $1\le n<p-1$、$\chi=\omega^{-n}$。Jordan–Klagsbrun–Poonen–Skinner–Zaytman 的 Theorems 2.1、2.5 在该文 §1.3–2 对**任意数域**成立。其从 Kummer 序列和扭曲得到的注入为
$$
 (\mathrm{Cl}(\mathcal O_J[1/p])/p)_\chi
     \lhook\joinrel\longrightarrow K_{2n}(\mathcal O_H)/p.       \tag{KA.1}
$$
具体地，在 $J$ 上的 $H^2(\mu_p)$ 含有 $\mathrm{Pic}/p$，张量 $\mu_p^{\otimes n}$ 后，下传到 $H$ 要取 $\Delta$ 不变量，因而留下负指数 $-n$。随后用该文 Theorem 2.1 的 $H^2(\mathcal O_H[1/p],\mu_p^{\otimes(n+1)})\simeq K_{2n}(\mathcal O_H)/p$。所有 $p$ 上素理想逐个受 $\Delta$ 固定，其类所生成的子群为平凡角色。非平凡 $\chi$ 的 $p$ 整 Teichmüller 幂等元因此使普通类群与反演 $p$ 后的类群在本分量完全相同。若
$$
                        p\nmid\#K_{2n}(\mathcal O_H),              \tag{KA.2}
$$
则普通类群的本 $p$ 整分量模 $p$ 为零；有限阿贝尔 $p$ 群的 Nakayama 论证给该整分量为零，特别 $\mathrm{Cl}(\mathcal O_J)[p]_\chi=0$。原文引言的有限生成及 Borel 秩给 $K_{2n}(\mathcal O_H)$ 有限。对固定 $n$ 及这五个 $H$，(KA.2) 只去掉一个与 $F,p$ 无关的有限素数集。没有假定 $p$ 不除其余类群角色，也没有假定这些有限群阶均小于 $37$。来源为 B. W. Jordan、Z. Klagsbrun、B. Poonen、C. Skinner、Y. Zaytman，*Statistics of K-groups modulo p for the ring of integers of a varying quadratic number field*，Tunisian J. Math. 2 (2020), 287–307；见[原作者 2025 年修订版（修正 Lemma 2.3），§§1.3–2](https://math.mit.edu/~poonen/papers/Kheuristic.pdf#page=3)。

令 $D(J)=\{[u]\in J^\times/J^{\times p}: v(u)\equiv0\bmod p\text{ 于所有有限位}\}$，$V$ 为标号在三个 $Q\in E[2]\setminus O$ 上的和零标准表示。由理想与单位的正合列和 (KA.2)，$D(J)_\chi=(\mathcal O_J^\times/(\mathcal O_J^\times)^p)_\chi$。对本篇所用 $\chi=\omega^{-2}$、$p>37$，$p$ 次单位根的角色 $\omega$ 不在此分量。在特征零，Dirichlet unit theorem 给单位模挠在 $S_3\times\Delta$ 上的表示为三个复位继续升至 $J$ 后的全部无穷位的置换表示减一，即 $\operatorname{Ind}_{\langle(s,-1)\rangle}^{S_3\times\Delta}\mathbf1-\mathbf1$。$s$ 是复共轭换位。对偶角色同为偶；一个换位在二维标准表示上有一正一负两个本征值，故 $V\otimes\chi$ 的重数恰一。此计数在原 $p$ 整单位格上成立：$6(p-1)$ 是 $p$ 单位，$\chi$ 有整 Teichmüller 幂等元，标准格的 $S_3$ 不变量/同态格由平均投影分出、与约化相容。因此
$$
                 \dim_{\mathbf F_p}\operatorname{Hom}_{S_3}
                       (V,D(J)_\chi)=1 .                         \tag{KA.3}
$$
若只在 $H\mathbf Q(\zeta_p)^+$ 写 R1252 的类，再扩至 $J$，二次范数使之单射；对偶角色在这里指 Dirichlet 计数中的表示对偶，不改变 (KA.1) 的角色方向。

## 2. 实际曲线和同角色的半局部行

由 R1252 (AS.1)–(AS.5)，对实际 $F$ 的每个二挠核 $Q_j$，归一二同源 $q_j:F\to F_j$ 给一个标准包
$$
      V\longrightarrow D(J)_\chi,\qquad
       \mathbf e_j-\mathbf e_k\longmapsto [U_{jk,\chi}(F)].       \tag{KA.4}
$$
$[U_{jk}]=-2([M_j]-[M_k])/\kappa_\chi$；三目标 Weil 根皆为源根的平方。R1250 对 $R=p-3$ 的三个核、全 tame 相位、整数 divisor 已支付；R1252 同时付 $p\nmid q$ 的任意分歧度及 $p$ 位 $H$ 未分歧时的估值。固定 $A$ 的同类映射也定义在同一个 $J$、同一个 $V$，由 R1285 的同一实际二挠标记对齐。

选 R1287 的 $p$ 位及其有序三根，令其换位固定 $Q_0$、交换 $Q_e,Q_{-e}$。在 $J$ 该位的 residue $k=\mathbf F_{p^2}$ 上按 R1071/R1250 的实际 raw coefficient 读取。对每个标准包，在 $2\mathbf e_0-\mathbf e_e-\mathbf e_{-e}$、$\mathbf e_e-\mathbf e_{-e}$ 上读两值，记为 $(E,O)$；可以同乘 $-\kappa_\chi/2$ 而直接读取 $M_j$。同一圆分 uniformizer 和标记下，Frobenius 使 $E$ 固定、$O$ 反号；以任一共同的非零反号单位的剩余 $r$ 除 $O$，就得到 $(E,O/r)\in\mathbf F_p^2$。准确地可先一律用 $\pi=\zeta_p-1$、$R=p-3$ 的 $\pi^R$ 系数坐标；从 $\varpi^N$ 的 raw 读数转回时除同一 $\Gamma^R$，$N=(p+1)R$、$\Gamma=\overline{\pi/\varpi^{p+1}}$。每个目标的 $T_j=T\circ q_j^{-1}$ 保持 $q_j^*\omega_j=\omega$ 与 $T_j(q_jP_v)=T(P_v)$，$\beta_0$ 和 $\lambda_{\rm src}t_*$ 由源运输。若目标另按自己的真实 $\zeta_p^2$ 读取，则 $\Gamma_j=2\Gamma$，$b'_\chi=2^R b_\chi$；三个目标全用同一个这样的改标，亦不改变秩。两个非 Gaussian 目标的 Fay 规范是 $e^{-jTU}K_{E_j}$，$j=\pm e$；$j=0$ 商为 $\delta_0=2\delta$。没有通过除以任一各自选择的 Weil 或微分常数来人为产生一条线。

(KA.3) 是全局的，因此这些有序的实际行均属于一条**固定的维数至多一**的剩余域子空间。对 $A,F$ 以及任意另外一个符合相同标号的全局标准包，任取两行的 $2\times2$ 行列式都为零。若 $A$ 的行非零便由它确定直线；若它为零则该单个行列式不提供限制，但 (KA.3) 仍将全部 $F$ 的读数限制在一个共同的至多一维空间。若局部像为零，任意包含它的直线仍可用于下面的界。这里比较的是**同一个** $\chi$ 在不同全局来源的两行，未使用 $\chi$ 与局部 Hilbert 对偶权的杯积。

## 3. Gaussian 源的偶常数和奇三次

设 $p\equiv7\bmod12$，取原 Gaussian 分量。R1288 已由实际 $H$ 的 $p$-Frobenius 选出 $a$ 为平方的唯一局部分支，写 $F_a:y^2=x^3+a x$、$r^2=-a$、$r^p=-r$。与固定交换核的标号相配，可用原记号 $e=r,-e=-r$，源归一参数为 R1135/R1246 的 $\eta$。R1246 (QV.2)–(QV.5)、R1250 (UR.9) 证明以**未经减去参考常数**的 $M_j$ 作 raw 读数时，准确有
$$
 E(\eta)=E_0+E_2\eta^2,\qquad
 O(\eta)/r=O_1\eta+O_3\eta^3,\qquad O_3\ne0 .                 \tag{KA.5}
$$
确切地，$R=p-3$ 的 Lucas 截断为三；$i=0,2$ 时两个 $\pm e$ 商系数相同，$i=1,3$ 时相反。$0$ 商只含偶次。$O_3$ 经 R1250 (UR.9) 为已证非零的 $\kappa_\chi G_{p-5}(F_e)^p$ 乘同一组非零相位；去掉 $r$ 是把真实 Frobenius 反线写为 $\mathbf F_p$ 坐标。变换到同一标准有理 Gaussian 模型时，保留 R1135 §10、R1246 §2 的 homothety、Weil 根及 norm 缩放；剩余 $a$ 属于所选同一四次扭类。把相互交换的两个核反向重标，于 (KA.5) 等价于 $\eta\mapsto-\eta$，故不增加所计的粗盘数。

现在支付 $E_0$。记 $M_{\mathrm{CM}}$ 为同一 Gaussian $j=1728$ 中心的原 $M_\chi$ 类。核 $Q_0$ 的实际商经中心同构对应 $[1+i]$（或共轭，范数同为二）。在 (1071.4) 的全 $p$ 点标号上，这使 $v$ 乘一个范数二的 Cartan 元；重标后 $[M_0]=2^R[M_{\mathrm{CM}}]$。原 raw 三商 trace 为 $(2+4^R)[M_{\mathrm{CM}}]$，由 R1245 §1；此处没有先除目标的 Weil 尺度 $2^R$。从而
$$
 E_0=-(2^R-1)(2^R-2)\operatorname{phys}[M_{\mathrm{CM}}]
    =-\frac{21}{16}\operatorname{phys}[M_{\mathrm{CM}}].        \tag{KA.6}
$$
乘 $-\kappa_\chi/2$ 之前的 $U$ 行另差同一已知单位。要证最后的 raw 常数为单位，R1071 (1071.4) 的指数为 $-(Nv)^2/m$，且只取 $v/\{\pm1\}$、$m=(p-1)/2$。R1179 (GN.3) 的 $\theta_c$ 与 $\psi_c^{-1}$ 的除子相同，差一个常数，在权和中消失。因此中心的类等于 R1179 (GN.16) 左侧**未除平滑因子的全点和**乘 $1/(2m)$。取该式输入角色模 $p$ 为 $\omega^2$，(GN.18) 模 $p$ 给 $L(0,\omega^2\epsilon)=-1/2$，平滑因子正是 $\kappa_\chi=c^2-c^{-4}$。于是中心是 $-\kappa_\chi/(4m)$ 乘未平均的 $\sum_{b\ne0} b^2[1-\zeta^b]$，若改原 Gaussian full Cartan framing/Weil primitive root，两端按相同范数及 Tate 相位同搬。这一未平均圆单位的 $R$ 权首项在 $p\nmid B_R$ 时非零：选 $a_0\in\mathbf F_p^\times$ 使 $a_0^R\ne1$（例如取生成元），对 $\zeta^{a_0}$ 的 primitive lift，投影 $(1-\zeta^{a_0})/(1-\zeta)$ 给 R1071 的实际 $\beta_\chi$（附加的 $\zeta$ 相位在此偶权中消失），与上述全和的比为 $(a_0^R-1)/(p-1)$，是单位。R1071 (1071.24) 付 $\beta_\chi$ 的非零首项。这证明 $E_0\ne0$，包括所有原中心常数；没有将另一个点 $A_d$ 认作这个 Gaussian 中心。

任取 §2 共同直线的非零方程 $uE+vO/r=0$。如果 $u\ne0$，代 (KA.5) 的常数 $uE_0$ 非零；如果 $u=0$，三次项 $vO_3$ 非零。因此约束在整个原局部 Gaussian 参数族上**一定不是恒等式**。其次数至多三；在所选模型的有理 $t_*\in\mathbf F_p$ 直线上，$\eta=\delta\lambda_{\rm src}\beta_0^{1-p}t_*$ 属于一条固定非零尺度的线，因此至多三个 fine 参数；R1066 (1066.22)–(1066.23) 及 R1135 的方形商给至多三个实际原粗剩余盘。如果 $v=0$，偶式至多给一个粗值；如果 $u=0$，奇式至多给两个粗值。未给 $E_2,O_1$ 强赋非零，也未由三盘有界推出盘内没有有理点。

## 4. 零标量的真正 Fermat 点给同一线上第三个全局来源

若 R1287 的 $c=0$，取 R1290 的实际 Fermat 齐次坐标 $(A_0,B_0,C_0)=(U,V,-1)$，使 $A_0^p+B_0^p+C_0^p=0$。固定 $J$ 中的原 Weil 根 $\zeta$。对任意两坐标 $A',B'$ 取
$$
             f^{A'B'}=(A'+\zeta B')/(A'+B'),\qquad
             w^{A'B'}=e_\chi[f^{A'B'}].                         \tag{KA.7}
$$
第三坐标非零保证两线性因子非零。说明它是虚拟单位：在任一非 $p$ 位，齐次归一最小赋值为零，至少两个坐标为单位。若 $A'+\zeta^i B'$ 有正赋值，$A',B'$ 均单位；所有 $j\ne i\bmod p$ 的因子均为单位，因为此处约化的 $\zeta$ 仍有阶 $p$。由 $\prod_{i=0}^{p-1}(A'+\zeta^i B')=-C'^p$ 得正赋值是 $p$ 倍。这同时适用于 $i=0$ 的分母。在 $p$ 处，三坐标和它们两两的和均为单位，见 R1290 §1。$S_3$ 仅置换三个坐标并同乘一个标量；交换 $A',B'$ 在 (KA.7) 上给 $\zeta f^{A'B'}(\zeta^{-1})$。$\chi=\omega^{-2}$ 为偶、不同于 $\omega$，故其投影没有方向选择。三个无序边按遗漏的坐标标号，任意两边之差组成与 (KA.4) 相同的 $V\to D(J)_\chi$。标号由三 cusp 的自然置换运输；两个三元集合都是换位固一个点的同一 $S_3$ 轨道，据此作等变识别。

其 $p$ 位读取只用真实 Fermat 剩余坐标。令 $\pi=\zeta-1$、$R=p-3$，在 $k[\pi]/(\pi^{R+1})$ 取 $X=\log(1+\pi)$ 的截断。这里是整局部环模 $\pi^{R+1}$ 的特征 $p$ 商，$R+1\le p-1$；$\log,\exp$ 的所有所用分母都是单位。乘法主单位的此截断对数可加，$p$ 次幂在此没有正次项；它不是在未投影的深度一单位上直接取无穷 $p$ 进对数。圆分作用准确为 $X\mapsto bX$。真幂等元投影只留 $X^R$ 项，$X^R=\pi^R$ 在顶次层。写 $r'=\overline{B'/(A'+B')}$、$t=-r'/(1-r')$；$r'\ne0,1$ 且 $t\ne1$。所读系数为
$$
 \begin{aligned}
 k_R(r')&=[X^R]\log(1+r'(\exp X-1))\\
        &=-\frac{1}{R!(1-t^p)}
                    \sum_{j=1}^{p-1} j^{-3}t^j .                \tag{KA.8}
 \end{aligned}
$$
确证为对数求导得 $-t\exp X/(1-t\exp X)$，按 $t^p\exp(pX)=t^p$ 将等比和写为 $-\sum_{j=1}^{p}t^j\exp(jX)/(1-t^p)$。比较次数 $R-1>0$，$j=p$ 不贡献；$j^{R-1}=j^{-3}$。只取次数 $\le R-1$，微分截断无端点误差。在 (KA.4) 的物理 $\varpi^N$ 层，$N=(p+1)R$，上述读数还要同乘 $\Gamma^R$、$\Gamma=\overline{\pi/\varpi^{p+1}}$。在 $U$ 和 $M$ 间另有 (UR.3) 的 $-\kappa_\chi/2$。由 $A',B',C'$ 的剩余依次取 $a=z^p,z,-1$，(KA.8) 逐边给实际同角色的第三行；与 §2 的两个标准对比作行列式即为零。未假定此有限三重对数行非零。

## 5. 原负、正分母均受固定的标准单位域限制

令 $\mathcal R_\chi\subset D(J)_\chi$ 为其唯一 $S_3$ 标准等型子空间，(KA.3) 给维数二。取 $M=H\,\mathbf Q(A[p])$ 及
$$
 L_\chi=M(\mathcal R_\chi^{1/p}),\qquad
 L_0=M(x_A^{1/p},(1-x_A)^{1/p}).
$$
$M$ 含 $J$，$[M:J]$ 素于 $p$，故范数使两个原 radical 独立性在 $M$ 中保持。它们都是标准型；前者的 $\Delta$ 角色是 $\chi$，后者平凡。准确地说先在 $J$ 用 $S_3\times\Delta$，再经 $p'$ 次的 $M/J$ 保持整组四个类的独立性。故两个真 Kummer 扩张在 $M$ 上线性不交，均正规于 $\mathbf Q$，均只依赖固定 $d,p$。在每个原分母 $\ell\nmid2dp$，$M$ 未分歧且两个 radical 可取单位代表，故整体未分歧。

若实际 (KA.4) 非零，它由 $V$ 的不可约性张满 $\mathcal R_\chi$。Gaussian 好权情形中，所有 $E_0+E_2 Z\ne0$ 的 $Z=\eta^2$ 都满足；因为 $E_0\ne0$，全部 $Z$ 中至多一个例外，且即便该 $Z$ 也可能由奇行检出。特别当 $c=0$ 时，由 R1288 (GD.2)，原真实 $t_*=\eta=0$，所以**必张满**。这一判据只需 R1290 的真实首层，无需 $c_1$ 或更高 Wieferich 的非零。以下各百分比都仅在上述非零包条件下叙述。

在任一真分母，按实际 Tate 标记的两个并拢核记 $Q_+,Q_-$；任何非零 $p$ 点的 $r_{+,-}(P_v)$ 剩余为一，R1260 (FS.7) 的赋值证明对 $\ell\equiv\pm1$ 相同。故 $[U_{+,-,\chi}]$ 当地为零；所用全标记扩张次数素于 $p$，可由范数回到所述底。三个 cusp 对应三个不同的标准差线 $\mathbf F_p(\mathbf e_j-\mathbf e_h)$。

* 若 $\ell\equiv-1\bmod p$，实际 $M$-Frobenius $\phi$ 阶二，在 $H$ 的作用为换位 $s$，且 $\chi(\phi)=1$。其在 $\operatorname{Hom}(\mathcal R_\chi,\mu_p)$ 上为 $-s$，不动线与所交换两核之差非退化配对。故任何提升 $g$ 的平方必须为一；因 $(wg)^2=(1+\phi)w+g^2$，每个固定 $\phi$ 的提升恰保留 $1/p$。若 $c\ne0$，R1288 在 $L_0$ 上另给独立的同类必要条件，两者合计准确为 $1/p^2$。若 $c=0$，第一项仍成立，这是这一支的全部负分母的固定域约束。
* 若 $\ell\equiv1\bmod p$，$\phi$ 在 $H$ 为恒等、在 $A[p]$ 为 $\pm I$。它在两个 Kummer 核上均平凡；真实剩余度 $f=1$ 或 $2$ 使 $w\mapsto fw$ 为双射。故 $g^f$ 在 $L_\chi/M$ 落在三个不同核线之并，该并恰有 $3p-2$ 个元素，比例 $(3p-2)/p^2$。若 $c\ne0$，$L_0$ 上的原三条线必须使用**同一个真实 cusp**，参见 R1288 §3。两套标号各在这三个 cusp 上一一对应三条不同的线；每个 cusp 的两个独立 Kummer 条件在四维核内给 $p^2$ 个元素，任意两者相交仅在零。因此这个同步并的准确比例为 $(3p^2-2)/p^4$。
* 若 $c=0$，还可在 $\ell\equiv1$ 同时使用 R1290 §4 的 $C=M(\zeta_{p^2},p^{1/p},(1-\zeta^i)^{1/p}:1\le i<p)$。$C/M$ 的 radical 由 $\operatorname{Gal}(M/\mathbf Q(A[p]))=C_3$ 逐个固定，而 $\mathcal R_\chi$ 与 $L_0$ 的 radical 都无 $C_3$ 不变量。由两标准型的直和和上述独立性，$C,L_0,L_\chi$ 在 $M$ 上联合线性不交。$c_1\ne0$ 时给定 $C$-Frobenius 及给定 cusp，(FD.2) 至多容许 $p$ 个 $L_0$ 向量，同时该 cusp 至多容许 $p$ 个 $L_\chi$ 向量。故三个 cusp 的必要条件合计至多占 $3/p^2$。$c_1=0$ 时 (FD.8) 的准确并比例是 $2/p-1/p^2$，与上述 $L_\chi$ 的三线并独立；两项必要条件之交比例为 $(2/p-1/p^2)(3p-2)/p^2$。

计数可按每个固定 $M$-Frobenius 作，再取共轭得相应 Chebotarev 片。所述比例为满足具体必要条件的素数比例，没有给原 $B$ 的一个必有素因子与之矛盾。R1288 在 (GD.3) 外的一个粗盘界继续有效；这里的三盘界只在其原可能例外中增加限制。$p\mid B_{p-3}$ 时宣称 raw 三次最高项非零的范围如 (UR.9)，本篇没有从中单独推出同样三盘界。固定 $A_d$ 的 $j(A_d)-1728$ 是非零定整数，故充分大 $p$ 时，$A_d$ 与待检 Gaussian 原点属于不同 SS 特殊曲线；其全局标准包可以按 (KA.3) 比较，它的局部行须在自身的实际源、微分及 Weil 标记上读取。各原粗盘内的有理点和变化底域上的 Serre 结论仍开放。

来源为 [R1071](R1071-original-p-local-cuspidal-label-polynomials.md)、[R1135](R1135-original-Gaussian-low-row-fiber-constraint.md)、[R1179](R1179-original-Gaussian-CM-norm-and-middle-Tate-moments.md)、[R1245](R1245-original-Gaussian-complete-two-isogeny-trace-and-split-node.md)、[R1246](R1246-original-two-isogeny-fine-sign-variance-and-opposite-twists.md)、[R1250](R1250-original-unsmoothed-two-torsion-cross-ratio-and-standard-cusp-module.md)、[R1252](R1252-original-global-Artin-specialization-and-relative-cubic-Kummer-constraint.md)、R1260、R1285、R1287、R1288 与 R1290。本文未运行数学程序。
