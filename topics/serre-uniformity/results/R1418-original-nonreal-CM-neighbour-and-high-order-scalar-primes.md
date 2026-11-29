# R1418　全部原素指标的非实 CM 邻元、双分裂素位与高阶 Mordell 约化

2026-11-29。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume，root 全文纸核。**已证明以下条件命题；原 Serre 目标仍 OPEN。**

令 $d=19,43,67,163$，$K=\mathbf Q(\sqrt{-d})$，$K_0=\mathbf Q(\zeta)$，$\zeta^2+\zeta+1=0$，$\mathcal O_0=\mathbf Z[\zeta]$，$\pi=1+2\zeta=\sqrt{-3}$。$M=M_d:y^2=x^3+(3d)^3$、$G=G_d$、$J(W)=(-4x(W)/d)^3$、$A=A_d$、$j_0=j(A)=J(G)$ 均取 R1336–1337 的同一标记。若 $r,p$ 是充分大的素数且 $B_r(G)=Z^p>1$，R1336 (PM.1)–(PM.2) 给 $p$ 在 $K$ 惰性，以及同一真曲线 $F$ 的 $j(F)=J([r]G)$、$F[p]\simeq A[p]$。$r$ 与 $p$ 可相等或不同。下文不需要原三同源单位线的标量为一，也不要求 $p$ 在 $K_0$ 惰性。

取 $\delta\in\{\pm1\}$ 满足 $\delta\equiv r\bmod3$，写
$$
 \epsilon=\delta\zeta,\qquad
 \beta=(r-\epsilon)/\pi
     =-\frac{r-\delta}{3}\pi+\delta\zeta^2,\qquad
 N=N(r-\epsilon)=r^2+\delta r+1.                                    \tag{NT.1}
$$
对任意固定 $0<\eta<1$，在下述*同一批*好素数 $q$ 上有总质量 $\gg_d r^2$。它们同时在 $K,K_0$ 分裂，$\operatorname{Frob}_q(A[p])$ 是标量，且对原 $\bar G\in M(\mathbf F_q)$
$$
 \operatorname{ord}(\bar G)=n_q\mid N,\qquad
 n_q>r^{2-\eta},\qquad [r]\bar G=[\epsilon]\bar G                    \tag{NT.2}
$$
（最后一式按 §2 选取的 $K_0$ 位）。这里的质量是 §2 实际分母以外的邻元 $x([\beta]G)$ 的正赋值，亦给到同一 $j_0$ 的深度。特别 $q\ge dp^2/4$ 且 $(\sqrt q+1)^2\ge n_q$。这些是高阶约化与真正标量同时出现的必要条件，尚无相反的质量界。

证明实际上适用于任意 $3\nmid r$，只要同一 $j$、$p$ 惰于 $K$、$F[p]\simeq A[p]$、$r^2\gg_d p$ 等原输入另已成立。裸完幂给这些条件的直接入口是 R1336 对充分大素指标的定理；其 §5 将任意正指标（包括 $3$ 倍指标）的无界素指数族降到最大素因子指标。本文结论施加在所降得的 $r$，不把 (NT.1) 用在三的倍数。R1340 用分裂有理素指标的自身分母作 Eisenstein 理想下降；R1396/R1400/R1416 的正质量取自同指标标量一时的有理相邻项 $B_{(p+1)/3}$。本篇另取非实 $\epsilon$，用 $\ker[\pi]$ 的非零点强制两个二次域都分裂，因而得到一般原 $r$ 的正质量。

## 1　非零三挠纤维的全部高度

在所取模型 $[\zeta](x,y)=(\zeta x,y)$，$[\pi]$ 的几何核为 $O,T,-T$，其中 $T=(0,(3d)\sqrt{3d})$。$x$ 在两个非零点各有简单零，在 $O$ 有二阶极。$[\beta]G$ 非挠，令 $z=x([\beta]G)\in K_0^\times$。由 R1337 的固定模型高度比较（亦直接由 $x$ 的对称二阶极及 CM 同源度）有
$$
            h(z)=2N(\beta)\widehat h(G)+O_d(1)
                =\frac{2N}{3}\widehat h(G)+O_d(1).                  \tag{NT.3}
$$
仅这里的 $\widehat h$ 是椭圆典范高度，$h$ 为绝对对数 Weil 高度。

两个复嵌入的 $\log^+(1/|z|)$ 都是 $O_d((\log(2r))^{C_d})$。在复环面的两个固定小盘，$x$ 的绝对值分别和到 $\pm T$ 的椭圆对数距离相差固定倍数；盘外由紧性有正下界（$O$ 的极不影响逆的上界）。由 (NT.1)，该对数以固定点 $[-\pi]G,[\delta\zeta^2]G,\pm T$ 的对数及两周期表示，整数系数均 $O_d(r)$（选基本平行四边形），且因非挠不为零。对第二嵌入取共轭的同一有限组。应用 [Sinnou David，*Minorations de formes linéaires de logarithmes elliptiques*，Mém. SMF 62 (1995)，Théorème 2.1，印刷 p.10](https://smf.emath.fr/system/files/filepdf/MSMF_1995_2_62__1_0.pdf) 得所写固定数据的 polylog 界；这与 R1378/R1396 的已用形式相同。亦可将三挠对数写为三分之整数周期，乘三清去。

对任意固定有限素数集及其上任一固定处，$\log^+(1/|z|_w)=O_d(\log(2r))$（常数可依该集合）。在容纳 $\pm T$ 的固定局部扩张中作证明。若 $x$ 在该点有很高正赋值，紧性与其两个简单零说明 $[\beta]G$ 靠近其中一个非零核点；否则估计已有固定常数。在该盘平移后用形式参数，再作固定同源 $[\pi]$ 和固定整数倍 $[b_w]$；这两个映射在特征零的线性项非零，深盘上的估值只改固定常数。选 $b_w$ 使 $[b_w]G$ 在形式对数收敛且单射的足够深盘（可先过固定潜在好约化扩域）。原点附近得到
$$
 \log_M([b_w][\pi][\beta]G)=(r-\epsilon)\log_M([b_w]G),
$$
按所选微分嵌入理解右侧的 CM 标量。固定非挠点的该对数非零，$v_w(r-\epsilon)\log q\ll_d\log N$。这同时支付 $2,3,d$、固定导数或模型分母等位置，不假定这些坏处有单位线性项。

## 2　哪一个 $K_0$ 位产生有理素数

删去一个只依 $d$ 的有限集合，含 $6d$、$j_0(j_0-1728)$ 的素因子、固定模型坏位以及使 $[\pi]G$ 约化为 $O$ 的位。余处令
$$
            D_q=\max_{w\mid q}\max(0,v_w(z)),\qquad v_w(q)=1 .
$$
若某个 $w$ 给正深度，$[\beta]\bar G=\pm T$ 于其几何纤维，故 $[r]\bar G=[\epsilon]\bar G$。若 $q$ 在 $K_0$ 惰性，用有理 $G$ 的 Frobenius 得 $[r]\bar G=[\bar\epsilon]\bar G$，迫 $[\epsilon-\bar\epsilon]\bar G=O$，其中 $\epsilon-\bar\epsilon=\delta\pi$，已由固定例外排掉。于是 $q$ 分裂于 $K_0$。此时 $[\beta]$ 的约化在 $\mathbf F_q$ 定义，故 $[\beta]\bar G\in M(\mathbf F_q)$；其横坐标是零，其纵坐标平方是 $(3d)^3$。所以 $q$ 在 $\mathbf Q(\sqrt{3d})$ 也分裂，与前一分裂条件一起推出 $q$ 在 $K$ 分裂。这也直接排去 $q=p$，因为原 $p$ 在 $K$ 惰性。

在分裂 $q$ 的两处若都出现正赋值，分别用两种固定 $\mathcal O_0$ 嵌入识别到 $\mathbf F_q$，又会给 $[\epsilon-\bar\epsilon]\bar G=O$。故恰一处贡献 $D_q$；这是 (NT.2) 的原定向，另一处不计。由 $h(z)=h(1/z)$、(NT.3) 和 §1 的边界，
$$
  \frac12\sum_q D_q\log q
    =\frac{2N}{3}\widehat h(G)+O_d((\log(2r))^{C_d}).               \tag{NT.4}
$$
$1/2$ 正是 $K_0$ 中一个分裂位的绝对权。

在这个实际位，$x$ 在 $\pm T$ 是好局参，$[\pi]$ 由于 $q\ne3$ 是 étale，故 $[r-\epsilon]G$ 在 $O$ 的形式参数有深度 $D_q$。平移和整态射 $J$ 于有穷 $[\epsilon]G$ 附近给
$$
                  v_q(j(F)-j_0)\ge D_q ,
$$
因 $J([\epsilon]G)=J(G)$。可在固定坏集中再加该处的分母。与 R1416 §1 一样，实际 $F[p]$ 未分歧且 $j(F)$ 整给好约化；在 $q$ 分裂于 $K$ 且 $A[p]$ Frobenius 非标量时，$T'\operatorname{Frob}(T')^{-1}=\pm\operatorname{Frob}$ 使真实 Cartan 标记约到 $j_0$ 上的两个规范 CM 定向之一。$X_{\rm ns}(p)\to X(1)$ 的有限 étale 圆盘保持上述深度，两个 $K$ 位均计。

## 3　非标量部分的统一扣除

这里逐项使用 R1416 的权十二完整线性系、两个 CM 点及全部整 Taylor 界。那些证明只需 $p>3$、$p$ 在 $K$ 惰性及实际 $F[p]\simeq A[p]$；没有使用 $p\equiv-1\bmod12$，也没有使用 R1414–1415 的特定 Weil 表示或 $K_0$ 处惯性型。因此本节确实覆盖本篇陈述的全部 $p$。

取 $t=\lfloor\sqrt p\rfloor$。R1416 §§2–3 的原线丛 $L=\mathcal O((j)_\infty)$ 有次数 $\mu=p(p-1)$ 且 $2g-2\le\mu/6$，故 $\mu-2t-1>2g-2$。$j(F)\ne j_0$：在特征零，两横坐标立方相同迫 $[r]G$ 是 $G$ 的某个六次单位倍，与非挠且 $r>1$ 矛盾。因此该文在两个规范 CM 点同时消 $t$ 阶、且在原定向 $R$ 非零的真截面可直接使用。其求值高度界只以 $h(j(F))$ 读入原点，$h(j(F))=6r^2\widehat h(G)+O_d(1)$。令 $q$ 遍历 §2 正深度的好素数，应用 R1416 的整 jets、全短核基与两处乘积公式得
$$
 \sum_{\operatorname{Frob}_q(A[p])\,\text{非标量}}D_q\log q
 \ll_d r^2/t+t\log(pt)+(\log p)/t .
$$
这里 §2 的 CM 定向在 $K$ 的两个分裂位各可取不同的规范点，所用单一截面在两个点均消失。由 $p\log2\le\log B_r\le r^2\widehat h(G)+O_d(1)$，右端为 $o_d(r^2)$，统一于所述 $r$。所以 (NT.4) 的主质量都在标量素数上。

此处标量可为任意 $\alpha I$，$\alpha\in\mathbf F_p^\times$。因为 $q$ 在 $K$ 分裂，$A$ 在 $q$ 普通且最大 CM 整环作用约化，实际 Frobenius $\varpi_q\in\mathcal O_K$ 的范数为 $q$，由 R1416 §5 的 CM 整格判别，$\varpi_q\equiv a\bmod p\mathcal O_K$，$a\bmod p=\alpha$。故其理想在导子 $p$ 的环类群中主，$q$ 在该环类域完全分裂。$\varpi_q=a+p\omega$ 的虚部非零，否则 $q$ 为有理整数平方；故 $|\Im\varpi_q|\ge p\sqrt d/2$，给 $q\ge dp^2/4$。一般不能由这个标量条件改称全射线域分裂。

## 4　实际原点的约化阶

固定 §2 的正定向 $w\mid q$，其中 $[\epsilon]\bar G=[r]\bar G$。有
$$
  \mathcal O_0/(r-\epsilon)\simeq\mathbf Z/N,\qquad
             \zeta\longmapsto \delta r\bmod N.                       \tag{NT.5}
$$
所写满射满足 $\zeta^2+\zeta+1=0$，且两环阶相同。故 $\mathcal O_0\bar G$ 的加法群就是由 $\bar G$ 生成的循环群，其阶 $n_q$ 整除 $N$。对每个 $n\mid N$，唯一的理想 $I_n\supset(r-\epsilon)$ 满足 $[\mathcal O_0:I_n]=n$，即 (NT.5) 中 $n(\mathbf Z/N)$ 的逆像。因此当 $n_q=n$，真 annihilator 恰是 $I_n$。$\mathcal O_0$ 为主理想环，选择生成元 $\alpha_n$；其范数为 $n$，$c_n=(r-\epsilon)/\alpha_n\in\mathcal O_0$。$\bar G$ 在 $\mathbf F_q$ 有理，故该位 $M$ 的实际 $q$-Frobenius 亦在同一 CM 环内、且 $\varpi_{M,w}-1\in I_n$（$q$ 分裂，普通最大整环的论证同上）。

令 $t_M$ 为原好模型在 $O$ 的整形式参数。$[\alpha_n]G$ 已约化到 $O$。由于 $K_{0,w}=\mathbf Q_q$、$q\ge5$，形式对数在整个深度 $\ge1$ 盘等距，CM 导数按所选嵌入作用。于是
$$
       D_q=v_w(t_M([\alpha_n]G))+v_w(c_n).                            \tag{NT.6}
$$
对固定 $n$，所有 $n_q=n$ 的第一项总和（权 $\log q$）为 $O_d(n+1)$：在每一所取分裂位 $-v_w(x([\alpha_n]G))=2v_w(t_M([\alpha_n]G))$，用绝对高度时该 $2$ 和 $[K_0:\mathbf Q]=2$ 抵消，而 $h(x([\alpha_n]G))=2n\widehat h(G)+O_d(1)$。对所有 $q$ 共计的第二项至多 $\log N$，因为 $c_n\mid(r-\epsilon)$ 且每个 $q$ 只计一个实际 $w$。从而
$$
     \sum_{n_q\le r^{2-\eta}} D_q\log q
       \ll_d \tau(N)(r^{2-\eta}+1)+\log N=o_{d,\eta}(r^2).           \tag{NT.7}
$$
最后只用 $\tau(N)=N^{o(1)}$：给定 $e>0$，大素数 $\ell$ 有 $a+1\le\ell^{ea}$，有限余下的 $\ell$ 各取一个常数即对所有 $a$ 成立。扣除 (NT.7) 与 §3 的两个上界后，仍余 (NT.4) 的原主项。这证明 (NT.2) 所述共同质量；Hasse 界给 $n_q\le(\sqrt q+1)^2$。

以上全为纸面证明。$r^\eta$ 损失来自统一扣除所有小阶；本文没有给这批素数的反向质量上界。
