# R1263：原全 p 标记的二维 Kummer 系数及全部负一分母素数

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 取 $p>37$、$p\equiv3\bmod4$，$E/\mathbf Q$ 带原非分裂 Cartan 正规化子标记，其 $p$-局部属于 R1071/R1135 的 Gaussian good deformation（亦准同一原点的二次扭）。在由 $E[p]$ 的完整标记模共同负号决定的域中有显式二维 Kummer 子模。每个原 Gaussian 盘，包括中心，都有一条指定的非零子模；充分大 $p$ 时每个盘同时有 $\Omega(\log p/\log\log p)$ 条互不相交的真子模。若 $\ell\equiv-1\bmod p$ 且 $v_\ell(j(E))<0$，所有这些子模在 $\ell$ 局部同时为零。相对每个实际底域 Frobenius 类，允许的全部 Kummer 提升比例至多 $\exp(-\Omega((\log p)^2/\log\log p))$。这里没有二挠域的分裂或未分歧条件。得到的扩张和可能分母仍依赖 $E$。

## 1. 真实全层源及其二维角色

选原 $\mathbf F_{p^2}$-Cartan 标记 $P_v$，令 $D=\mathbf Q(E[p])$。在本局部分支，经典 good supersingular 惯性定理给完整 $\mathbf F_{p^2}^\times$（R1071 §17）；算术 Frobenius 以 $p$ 次幂共轭其非标量元，所以原全局像是完整正规化子 $N_{\rm ns}$。以下写 $K=D^{\langle-I\rangle}$，有 $\mu_p\subset K$，因 $\det(-I)=1$。若改二次扭，$K$、下述实际比类及其一切结论保持，因为 $v\mapsto-v$ 在原半点集上平凡；也可始终在一个 $p$-good 局部代表中读取。$[D:K]=2$，整个 $D/\mathbf Q$ 次数素于 $p$。

对任何 invariant differential $\omega$ 与相容的 Weierstrass 横坐标，取偶函数
$$
   H(P)=(2y+a_1x+a_3)^2 .
$$
在归一 $\omega=dx/(2y+a_1x+a_3)$ 下这是 $(dx/\omega)^2$，在短式上即 $\psi_2(P)^2=4y(P)^2$。不同 Weierstrass 同构只给这个函数一个与 $P$ 无关的尺度。它在任何非零 $p$ 点及其逆上良定非零。

令 $s$ 为奇整数，$5\le s<p$，后文只取满足显示界的 $s$。置 $n=p-s$（非零偶数）、$e=p^2-1$。对 $\lambda\in\mathbf F_{p^2}$，选整数权 $a_\lambda(v)$ 使
$$
 a_\lambda(v)=a_\lambda(-v),\qquad \sum_{v/\pm} a_\lambda(v)=0,\qquad
 a_\lambda(v)\equiv
  \operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}(\lambda v^{pn})
     \pmod p,
 \quad M_{s,\lambda}=\prod_{v/\pm}H(P_v)^{a_\lambda(v)}.       \tag{FP.1}
$$
因 $n, pn\not\equiv0\bmod e$，权总和模 $p$ 为零，可以调至整数零。$M_{s,\lambda}\in K^\times$。改变整数 lifts 只改 $K$ 内的 $p$ 次幂；共同微分尺度因 augmentation 准确相消。因而 $\lambda\mapsto[M_{s,\lambda}]$ 是 $\mathbf F_p$-线性映射。

Cartan 的 $b$ 在 $\lambda$ 上按 $b^{-pn}$ 作用，正规化子的 Frobenius 另交换 $n,pn$ 两个特征指数。$\{n,pn\}$ 不退化，因为 $0<n<p-1$、$p+1\nmid n$；所以此二元的 $\mathbf F_p$ 表示不可约。确切地，Cartan 各特征值不全在 $\mathbf F_p$，任一非零不变线将迫所有 $b^{pn}\in\mathbf F_p$，矛盾。$-I$ 在此平凡。若局部读数证 (FP.1) 非零，则真实全局 radical 恰是这二维模。对不同的所选 $s$，这些无序特征对互不相交，因 $0<n<p-1$ 而 $p\le pn<e$。它们的和在 $K^\times/K^{\times p}$ 中为直和。

## 2. 在高度分歧的全标记域中直接微分

工作在原 R1071 的足够大未分歧系数底，实际 full-level 上 $\varpi^e=p$、$\rho=\varpi^{p-1}$。取同一实际 $\beta_0$、$\tau=\lambda_{\rm src}t_*$，于是
$$
 T(P_v)=\varpi\beta_0(v+\rho\tau v^p)+O(p\varpi).             \tag{FP.2}
$$
若来自另一条 fine 线，沿 R1135 §10 运输微分、$p$ 标记与 $\tau$，没有将不同物理 $\beta_0$ 直接认同。写 $H(T)=c T^{-6}h(T)$，$h$ 为实际整正规因子、$h(0)=1$，在 reference 上记
$$
 T\,h'(T)/h(T)=\sum_{d\ge1}A_d T^d .
$$
$\sum a_\lambda=0$ 使 (FP.1) 为单位。为检测其 Kummer 类，直接把该单位约到 $W[\varpi]/(\varpi^e)=k[\bar\varpi]/(\bar\varpi^e)$，对扩展后的有限剩余域 $k$ 使用系数微分
$$
      [\bar\varpi^{N-1}]\,d\overline M/\overline M,\qquad
                     N=sp-1=e-pn<e .                         \tag{FP.3}
$$
记号略去 $d\bar\varpi$。任何两个提升差是 $\bar\varpi^e$ 倍，导数的不确定项从 $e-1$ 次才开始，故 (FP.3) 定义良好；任一单位 $p$ 次幂在此截断特征 $p$ 的 $d\log$ 为零。若此单位在特征零全域为 $p$ 次幂，其根同样为单位。因此非零是原 Kummer 类非零的充分判据。没有在 $e=p^2-1$ 的 highly ramified 域内使用 $p$-adic log 的低阶整性。实际 (FP.2) 的相对误差及用 $u=0$ reference 替 $p$-close 单位系数的误差都是 $1+O(\varpi^e)$，不影响 (FP.3)。

在余环中 $\partial_{\bar\varpi}(\bar\varpi(v+\bar\varpi^{p-1}\tau v^p))=v$。共同 $T$ 极的 $1/\bar\varpi$ 项由整数 augmentation 消失，其余极项的指数 $N$ 必为 $p-1$ 的倍数，但 $N\equiv s-1\not\equiv0\bmod p-1$，故在 (FP.3) 没有贡献。正规部 $d$ 项的第 $i$ 次展开，准确给
$$
 \beta_0^d\tau^i A_d\binom{d-1}{i}
  \bar\varpi^{d+(p-1)i-1}v^{d+(p-1)i}.
$$
权 (FP.1) 展开为 $\lambda v^{pn}+\lambda^p v^n$；当指数为 $N$ 时只有第一项的全根和非零，半向量和给 $e/2$。$d_i=N-(p-1)i=p(s-i)+i-1$。$i\ge2$ 时若该项存在即 $0\le i\le d_i-1$，这迫 $i<s$，或直接由 $N\le sp-1$ 和 $i\le d_i-1$ 得 $i<s<p$；$\binom{d_i-1}i$ 模 $p$ 的低 digit 为 $i-2<i$。$i=1$ 的系数是 $-1$。于是完整读取为
$$
 \boxed{\quad
 [\bar\varpi^{N-1}]d\log\overline M_{s,\lambda}
 =\frac e2\lambda
  \left(\beta_0^{sp-1}A_{sp-1}
        -\tau\beta_0^{p(s-1)}A_{p(s-1)}\right).\quad}          \tag{FP.4}
$$
全部系数在同一个物理 frame 内；尤其 $i=0$ 及二次扭的原来源均在。

## 3. 非中心的线性读取及包括中心的常数读取

Gaussian reference 上，$\psi_2(T)=\sigma(2T)/\sigma(T)^4$（共同常数在正规化中消去），$T$ 与同一 invariant log 的首差为 $T^{p^2}$。因此所读 $d<e$ 满足
$$
        A_d=2(4-2^d)G_d,\qquad
        A_{p(s-1)}=A_{s-1}^{\,p}.                              \tag{FP.5}
$$
第一式由两个对数导数相减，只在所需整系数上约化；第二式是实际整 $d\log h$ 的 Cartier 固定性。若 $s=5$，$sp-1=5p-1\equiv2\bmod4$，Gaussian $\mu_4$ 使 $A_{sp-1}=0$，而 $A_{4p}=(-24G_4)^p\ne0$。于是每个 $\tau\ne0$ 的实际点已有一个由 (FP.4) 检测的非零二维模。

另取 $s=4u+3$、$u\ge1$，则 $A_{p(s-1)}=0$，因 $s-1\equiv2\bmod4$。在以下 $s-1\le p-4$ 的范围，为直接求 (FP.5) 的常数层，按 R1116 (1116.26) 在原曲线使用
$$
 D^{p-3}x=(\Psi^2-x^p)/(2\delta),\qquad
 \Psi(T)=Z_{<p}(T)^p+\delta T+O(T^{p^2}).
$$
取 $T^{p(s-1)}$，左侧 $(sp-2)(sp-3)_{p-3}=1\bmod p$，对应 $G_{sp-1}$；右侧只有 $\nu=0$ 的 $p$ 倍指数参与。$O(T^{p^2})$ 乘 $\Psi$ 的最早误差为 $p^2-p>p(s-1)$，参数改换也在所读 $sp-1<p^2-1$ 以上。因此
$$
 G_{sp-1}=\frac{h_u^p}{2\delta},\qquad
  h_u=[T^{4u+2}](\zeta(T)^2-x(T)).                            \tag{FP.6}
$$
$u=1$ 时 $h_1=G_4^2-9G_8=-4a^2/315$，由 $G_4=-a/15$、$G_8=a^2/525$。$4-2^{7p-1}=4-2^6=-60\bmod p$。故 **$s=7$ 的 (FP.4) 对每个 Gaussian 参数都是单位乘 $\lambda$**，对所有 $p>37$ 包括实际中心 $\tau=0$。它与 $s=5$ 为不同 Cartan 模。

## 4. 每个 Gaussian 点上的增长族

现在先在 $a=-1$ 的特征零规范证明每个 $h_u$ 非零。该 Gaussian 曲线的 period lattice 在实正尺度下是正方格。对 $C_2(T)=\zeta(T)^2-\wp(T)$，各非零 period $\omega$ 的二阶极相消，留数为 $2\eta_\omega$，其中 $\eta_\omega=\zeta(T+\omega)-\zeta(T)$。Gaussian $i$ 作用给 $\eta_{i\omega}=-i\eta_\omega$，实性给 $\eta_\omega=c\bar\omega$ 及实常数 $c\ne0$（两个准周期同时为零会使仅有一个简单极、留数一的 $\zeta$ 成为椭圆函数）。在离格点距离有一致下界的半整数边框大正方形上，准周期性给 $C_2(T)=O(1+|T|^2)$。对 $m=4u+2\ge6$，围道积分 $C_2(T)/T^{m+1}$ 趋零，因而
$$
 h_u=-2c\sum_{0\ne\omega\in\Lambda}
                         \frac{\bar\omega}{\omega^{m+1}} .      \tag{FP.7}
$$
该和绝对收敛。实尺度归一为格 $\mathbf Z[i]$ 后，四条坐标半轴给 $4\zeta(m)\ge4$；其它点的绝对和至多 $4\cdot2^{-m/2}\zeta(m/2)^2<4$，用 $a^2+b^2\ge2ab$ 与 $\zeta(3)\le3/2$。因此 $h_u\ne0$。

设 $G_{4i}=g_i/(4i-1)$、$0<g_i\le1$ 如 R1260 (FS.6)；$(5i)!g_i$ 整。$\operatorname{den}(G_{4i})$ 整除 $(10i)!$：在 $5i+1,\ldots,10i$ 中至少有一个 $4i-1$ 的倍数。又
$$
 h_u=\sum_{i+j=u+1,\ i,j\ge1}G_{4i}G_{4j}
                  -(4u+5)G_{4u+4}.
$$
所以 $(10(u+1))!h_u$ 为非零整数，其绝对值至多 $5(u+1)(10(u+1))!<(10(u+1)+1)!$。一般 $a$ 只另乘 $(-a)^{u+1}$。取 $k$ 为 $u\ge1$ 中满足 $(10(u+1)+1)!<p$ 的最大数，空时取零。对 $1\le u\le k$，$s=4u+3$ 满足 §3 的窗口，$h_u$ 是单位，$0<2^{s-1}-4<p$。故 (FP.4) 给 $k$ 个在**每个** Gaussian 点均非零的异型二维模。$k=\Omega(\log p/\log\log p)$ 由 $t!\le t^t$ 得出。即使 $k=0$，$s=7$ 仍按 §3 对所有 $p>37$ 有效。

## 5. 每个负一分母位的所有局部类

令 $\ell\equiv-1\bmod p$，$v_\ell(j(E))<0$；此时 $\ell>3$。局部作至多二次扭使曲线为 split Tate 曲线。原 $\bar\rho$ 像在正规化子，阶素于 $p$，所以 Tate 惯性无非平凡 unipotent，$p\mid v_\ell(q)$（也由 R1115 原 cusp width 得出）。因 $p\nmid\ell-1$ 且 $p\ne\ell$，$\mathbf Z_\ell^\times$ 上取 $p$ 次幂为同构，故可选 $q_0=q^{1/p}\in\mathbf Q_\ell$。全部 split Tate $p$ 点为 $P_{a,b}=\zeta_p^a q_0^b,\ (a,b)\in\mathbf F_p^2$。Frobenius 在此基为 $\operatorname{diag}(-1,1)$；扭曲的至多二次惯性只按 $\pm I$ 作用，故 $K=D^{\langle-I\rangle}$ 在此位**未分歧**，其剩余度为二。这里没有将可能二次分歧的 $D$ 冒作未分歧。$H$ 的变换常数在原整数 augmentation 中消去，故可以直接在这个未分歧二次域及 Tate 模型计算；二次扭本身也不能改变该结果。

对固定 $b$，Cartan 坐标 $v$ 是 $a,b$ 的 $\mathbf F_p$ 线性函数，$v^p$ 亦然。而 $a_\lambda(v)\equiv\operatorname{Tr}(\lambda(v^p)^n)$，在 $a$ 上度至多 $n=p-s$。因此逐 $b$ 有
$$
 \sum_a a_\lambda(v)\equiv0,\qquad
 \sum_a a\,a_\lambda(v)\equiv0\bmod p.                         \tag{FP.8}
$$
因 $n+1<p-1$，$b=0$ 的原点可补模 $p$ 零权。为避免从半向量代表误用逐行等式，以下先将 (FP.1) 平方而在全部非零 $(a,b)$ 上估值，最后用 $2$ 是单位下降。

在标准 Tate 方程 $Y=2y+x=(t\,d/dt)x$。若 $1\le b\le p-1$，$b\ne p-b$，横坐标 Tate 级数的两个最近支中只有较短的 $m_b=\min(b,p-b)$ 给首项。故
$$
 H(P_{a,b})=Y(P_{a,b})^2
    =q_0^{2m_b}\zeta_p^{\,\pm2a}(1+\mathfrak m),\quad b\ne0, \tag{FP.9}
$$
号只依 $b$。任一固定 $b$ 的整数乘积中，$q_0$ 的指数由 (FP.8) 为 $p$ 倍，根单位相位由另一个同余消去，principal unit 在 $\ell\ne p$ 为 $p$ 次幂。若 $b=0,\ a\ne0$，约化的 $Y$ 为 $\zeta_p^a(1+\zeta_p^a)/(1-\zeta_p^a)^3$，是单位。其平方在 $\mathbf F_\ell^\times$，因为 Frobenius 使 $\zeta_p^a\mapsto\zeta_p^{-a}$、$Y\mapsto-Y$；$p\nmid\ell-1$ 使它为 $p$ 次幂。故在此位
$$
                         [M_{s,\lambda}]=0\quad\text{于 }K_v^\times/K_v^{\times p}
                      \quad\text{对所有 }\lambda,s.             \tag{FP.10}
$$
该证明无需任何额外二核的 Frobenius 型、任何相对类群或圆单位 regulator。

## 6. 整个 Frobenius 片的准确限定

对同一 $E$ 选择 $d$ 个上文已证非零的异型二维模，其和记 $\mathcal R$。取真实 Kummer 扩张 $\mathcal E=K(\mathcal R^{1/p})$，其在 $K$ 上的群 $A=\operatorname{Hom}(\mathcal R,\mu_p)$ 有 $2d$ 维，因 radical 稳定而在 $\mathbf Q$ 上正规。各分母位的完整局部 Kummer 类已由 (FP.10) 归零，故 $\mathcal E$ 在这些有理素位也未分歧；这直接来自局部计算，足供 Frobenius 条件。

在底域群固定来自 §5 的 $\sigma$，其阶为二，其在原二维标记中由 split 反射模 $\pm I$ 表示，且 $\omega(\sigma)=-1$。两个本征特征 $n,pn$ 由于该反射互换，反射的迹为零；其平方在 radical 上为一，故两本征符号各一维。在对偶上再乘 $\omega(\sigma)$ 也各为一维。对任意提升 $\widetilde\sigma$，其平方在 $A^\sigma$；(FP.10) 迫实际分母的 $\widetilde\sigma^2=1$。固定 $\sigma$ 的 $p^{2d}$ 个提升中，$(a\widetilde\sigma)^2=(1+\sigma)a+\widetilde\sigma^2$，$1+\sigma$ 满射到 $d$ 维不动子空间，故准确 $p^d$ 个提升满足此必要条件，比例为 $p^{-d}$。对整个共轭片按 Chebotarev 有相同的相对自然密度。

取 $d\ge\max(1,k)$ 即得包括中心、所有 Gaussian 参数、所有 $\ell\equiv-1$ 分母的陈述。非中心时 $s=5$ 还给独立一条。这个密度是满足必要 Frobenius 条件的素数集合在给定底片中的比例；不是固定 $E$ 的实际分母数量，不排除所有允许提升。选用的 $K,\mathcal E$ 随 $E$ 变化，本篇未由小密度推出高度界、导子无关的最小素数界或 Serre 一致性。

来源为 [R1071 §§2–5、11、17](R1071-original-p-local-cuspidal-label-polynomials.md)、[R1115](R1115-original-cuspidal-nonintegral-j-branches-and-denominator-Frobenius.md)、[R1116](R1116-original-Gaussian-forced-tangents-and-Kronecker-band.md)、[R1135 §10](R1135-original-Gaussian-low-row-fiber-constraint.md) 与 [R1260](R1260-original-oriented-Gaussian-affine-coordinate-and-minus-one-denominator-Frobenius.md)。本篇全为纸面证明，无数学程序执行。
