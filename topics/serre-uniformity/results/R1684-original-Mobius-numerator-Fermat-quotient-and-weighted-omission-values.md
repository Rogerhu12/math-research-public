# R1684　原 Möbius 分子的费马商与同一留一族的加权和

2026-12-01。沿 R1614、R1620、R1670、R1675 的原四域全负分支，$d=19,43,67,163$，$p>37$ 并保持旧文固定例外。$\beta_F=0$ 意指 R1614 的实际二次扭曲线上的有理点 $P_F=pR$；$R$ 唯一，两个点都非挠。$N$ 为 $|Z|$ 的素因子集，$\ell\equiv-1\bmod p$，$m_\ell=v_\ell(Z)$，$1\le m_\ell<p$。以 R1675 的 $a_\ell\in\mathbf F_p/\{\pm1\}$ 记 $2R$ 的真实 Tate 角 $a_\ell/p$，$B=\{\ell:a_\ell\ne0\}$，$r_\ell^2=(3m_\ell a_\ell)^2$。非分裂处角为零。在 $p$ 的原深度 $s=v_p(c)\ge3$，这里 $c$ 为二根射影变换的本原局部矩阵元。所有 $p$ 进对数均为 Iwasawa 对数，$\log_p(p)=0$。

## 1. 可从原参数直接求的有理数

取实际 $F$ 的全局极小长 Weierstrass 式，配方并平移为 $y^2=x^3+A x+B_0$，不伸缩，因而保留判别式 $\Delta$。具体 $x=x_{\min}+b_2/12$，$A=-c_4/48,\ B_0=-c_6/864$。将 R1614.(M1) 的靶横坐标作同一平移，写为最简 $x_F=a/b,\ b>0$，令 $D_F=x_F^3+A x_F+B_0$。在 $K=\mathbf Q(\sqrt{D_F})$ 的原未扭曲线上，用 $U=(x_F,\sqrt{D_F})$、$V$ 表示 $P_F,R$ 的像；$U=pV$。非平凡共轭取 $U,V$ 的负点，故二者的横坐标在 $\mathbf Q$，选平方根的符号不影响下文。平方类平凡时直接在 $\mathbf Q$ 上工作。$v_p(b)=s,\ p\nmid a$。

记 $\Delta$ 的 $d$ 进赋值为 $D_d=3$ 或 $9$。置 $x_0=x_F-b_2/12$，$(v)_+=\max(v,0)$，并以 $(-v_q(0))_+=0$。定义三个整数
$$
 e_q=12\{(-v_q(x_0))_+-v_q(b)\}\quad(q=2,3),\qquad
 e_d=12\{(D_d/6-v_d(x_F))_+-v_d(b)\}-2D_d .
$$
原点有 $x_F\ne0$，因 $v_p(x_F)=-s$。置
$$
 C=|a|^{12}2^{e_2}3^{e_3}d^{e_d}\in\mathbf Q_{>0},
 \quad h_i=\overline{\log_p(i)/p}
          =-\overline{(i+1)/p}\quad(i\in N).
$$
$C$ 为 $p$ 单位。则 $\beta_F=0$ 强制
$$
 C^{p-1}\equiv1\pmod{p^2},\qquad
 \boxed{\ \overline{\frac{\log_p C-18p\log_p|Z|}{p^2}}
       =2\sum_{i\in B}\frac{r_i^2}{m_i}h_i\quad\text{于 }\mathbf F_p.\ }       \tag{1684.1}
$$
并有 $|e_2|\le24,\ |e_3|\le12,\ -18\le e_d\le0$。三个指数取上述点值，无需试选。即使 $C$ 有分母，按 $\mathbf Z_p^\times$ 中的有理数检验。第一式本身已不含 $R$ 或任何未知角。

## 2. 好超奇本位的形式函数与其收敛

以好短模型参数 $T=-x/y$，微分 $\omega=dx/(2y)$，$z=\int_0^T\omega$，故 $z=T+O(T^5)$ 且为奇级数。R1614.(M3) 给
$$
       v_p(T(U))=s/2,\qquad v_p(T(V))=s/2-1\ge1/2 .
$$
这是同一好曲线在次数至多二的当地域中的形式核：其约化有限群无 $p$ 挠，形式对数在此深度等距互逆。特别 $z(U)=p z(V)$。记逆级数 $T(z)$，令
$$
 z^2x(T(z))=1+\sum_{j\ge4}c_jz^j,\qquad
 \mathcal L(W)=\log_p z(W)-\sum_{j\ge4}\frac{c_j z(W)^j}{j(j-1)}.
$$
后一和只有偶次。这里采用短式在特征零的 Weierstrass $\sigma$ 的形式展开，固定二次项为零。下面直接给这两个实际点的收敛界。

不变导子 $D=\omega^{-1}d$ 保持 $\mathbf Z_p[[T]]$，故 $T(z)$ 的 $n$ 次系数为 $(D^nT)(0)/n!$。由 $v_p((j+1)!)\le j/(p-1)$，$T(z)/z$ 的 $j$ 次系数赋值至少 $-j/(p-1)$。此系数界在相乘和常项为一的求逆下保持；$T^2x(T)\in 1+T^4\mathbf Z_p[[T]]$ 及复合展开遂给 $v_p(c_j)\ge-j/(p-1)$。又 $j,j-1$ 仅一个可能被 $p$ 整除，$v_p(j(j-1))\le(j-1)/(p-1)$。在深度 $h$ 处，各次修正的赋值至少 $jh-(2j-1)/(p-1)$，趋于无穷。$h\ge1/2$ 时整和有赋值 $>1/(p-1)$，故可在该盘内指数化；$h\ge3/2$ 时所有修正有赋值 $>3$。同时 $\omega/dT\in1+T^4\mathbf Z_p[[T]]$ 的积分给 $[T^j](z/T)$ 的赋值至少 $-v_p(j+1)\ge-j/(p-1)$，故在 $U$ 上 $\log_p(z/T)\in p^3\mathcal O_{K_\wp}$。

$z$ 随二次扭的反号变号，故 $z(W)^2\in\mathbf Q_p^\times$，且 $\log_p z(W)=\frac12\log_p(z(W)^2)\in p\mathbf Z_p$。偶修正也在 $\mathbf Q_p$。因而
$$
 \mathcal L(V)\in p\mathbf Z_p,\qquad
 \mathcal L(U)\equiv\tfrac12\log_p(x_F^2/D_F)\pmod{p^3\mathbf Z_p}.       \tag{1684.2}
$$
若当地分裂，分别在两个嵌入作相同读数。以 $\Psi_{p,F}$ 记同短式的奇指标除法函数，$T=0$ 首项 $pT^{1-p^2}$。特征零中 $(\log\sigma)''=-x(z)$ 且 $\sigma(z)/z=1+O(z^4)$，上式的校正正是其逐次两重积分。$\sigma(pz)/\sigma(z)^{p^2}=\Psi_{p,F}(W)$ 由格子准周期、除子和此首项给出，归一的线性周期导数为一。先在复数取形式恒等，再按有理系数及以上收敛界在 $K_\wp$ 代入。因此
$$
                    \mathcal L(U)=p^2\mathcal L(V)+\log_p\Psi_{p,F}(V).
$$
$\Psi_{p,F}(V)\in\mathbf Q^\times$，因为奇指标的除法函数为 $x$ 的有理多项式，而 $pV\ne O$。这里无须普通约化的整 $\sigma$ 定理。复解析恒等的原归一见 Silverman, *p-adic properties of division polynomials and elliptic divisibility sequences*, §2 Lemma 7, pp.5–6，[原文](https://arxiv.org/pdf/math/0404412#page=5)。

## 3. 所有有限位的同一个乘法等式

对 $q\ne p$ 令 $L_q(W)=\lambda_q(W)/\log q$ 为 $(O)$ 的绝对局部 Néron 高度，$v_q(q)=1$。其在 $O$ 附近为 $v_q(T)+v_q(\Delta)/12+o(1)$；在好模型上为 $\frac12(-v_q(x_{\rm good}))_+$。规范基变不变，换二次共轭对高度无作用。取同一 $\Psi_{p,F}$。Néron 函数按对称除子拉回及主除子求差为常数；在 $O$ 用 $T(pW)\sim p T(W)$ 与 $\Psi_{p,F}(W)\sim pT(W)^{1-p^2}$ 定常数，得
$$
 L_q(U)=p^2 L_q(V)+v_q(\Psi_{p,F}(V))-(p^2-1)v_q(\Delta)/12 .
$$
这也可用规范局部高度的乘法拉回性质直接得到。见 Silverman, *Canonical Heights on Abelian Varieties*, §7 Theorems 7.1、7.6，[原文](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=37)，以及 R1615 的同绝对 Tate 归一。由有理数分解，$\sum_{q\ne p}v_q(u)\log_p q=\log_p u$ 对每个 $u\in\mathbf Q^\times$ 成立，包括 $p$ 的负赋值与负号。故有限和
$$
 \mathcal H(W)=-\mathcal L(W)-\tfrac1{12}\log_p\Delta+
                        \sum_{q\ne p}L_q(W)\log_p q
$$
满足 $\mathcal H(U)=p^2\mathcal H(V)$。此处是上述两个点的精确等式，未要求高度本身为零。为核尺度，Stein–Wuthrich 在 §4 印 p.14 定义同一短式下的 Bernardi 函数，其对数二阶导数为 $-x$，并给有理点的 $h_\eta=2n^{-2}\log_p(e(nW)/\sigma(nW))$，见[作者原文](https://wstein.org/papers/shark/shark.pdf#page=14)。本篇选 $-\log_p\sigma$，对应此高度的一半。在有理点的比较中，取共同倍数使其于非极小短式的 $2,3$、所有坏位均进足够深形式核，于 $p$ 也进收敛盘；此时坏位 $L_q=\frac12(-v_q x)_++v_q\Delta/12$，其它好位 $\Delta$ 为单位，全局分母 $\sqrt{\mathrm{den}(x)}$ 的对数正由上述和给出，显式 $-\log_p\Delta/12$ 刚好抵消。一般反不变二次点的式子由本节的同一除法函数逐位推出，未将有理点定理直接转用于它。

$q\notin N\cup\{p,d\}$ 时原 $F$ 有好约化，包括 $2,3$；故 $L_q(V)$ 分母至多含 $2$。在 $d$，$d>3$ 且 $j$ 整，取 $u$ 满足 $v_d(u)=D_d/12$，按 $x'=x/u^2,\ y'=y/u^3$ 得好短式：$3v_d(c_4)\ge D_d$，$c_6^2=c_4^3-1728\Delta$ 给 $2v_d(c_6)\ge D_d$，判别式变为单位。可取分歧指数四的扩张，再与二次域作合成；所有高度分母均素于 $p$。因而这些位对 $\mathcal H(V)\bmod p$ 全零。

在 $i\in N$，原 $F_*$ 与 $F$ 在未分歧扩张由单位扭变换识别，允许取 Tate 模型；坐标倒数仅改变角的号。$n_i=6pm_i$，$U$ 为中点，$\theta_i(V)$ 的代表为 $k_i/(2p)$，$k_i$ 为奇数，$k_i\equiv\pm a_i\bmod p$。两点角都非零于 $\mathbf Q/\mathbf Z$，所以 Tate 的 $1-u$ 及其余单位因子在 $L_i$ 中的赋值皆零。以 $B_2(x)=x^2-x+1/6$ 得
$$
 L_i(U)=-pm_i/4,\qquad L_i(V)=3pm_i B_2(k_i/(2p))
             \equiv \frac{3m_i k_i^2}{4p}\pmod{\mathbf Z_{(p)}} .
$$
不活跃的零角指 $2V$ 的角为零，此时 $V$ 仍为中点。所有 $i\in N$ 有 $\log_p i\in p\mathbf Z_p$，所以
$$
 \mathcal H(U)\in p^2\mathbf Z_p,\qquad
 \overline{\mathcal H(U)/p^2}
   =\frac34\sum_{i\in B}m_i a_i^2 h_i
   =\frac1{12}\sum_{i\in B}r_i^2h_i/m_i .                         \tag{1684.3}
$$
有理校正 $-\log_p\Delta/12$ 在 $\mathcal H(V)$ 中亦为 $p$ 的倍数。

## 4. 消去好位、分母和未知预像

设 $b^\circ$ 为 $b$ 中删去 $2,3,d,p$ 和 $N$ 中各素数的正部。$i\in N$ 的极小短式整且 $x_F$ 整，由 R1614.(M2) 的 $c$ 为单位；所以这些位本来就不除 $b$。其余好位 $L_q(U)=v_q(b)/2$。由 (1684.2) 与上述中点，得
$$
 24\mathcal H(U)\equiv
  12\log_p(D_F b^\circ/x_F^2)-2\log_p\Delta
     +24\sum_{q=2,3,d} L_q(U)\log_p q-6p\log_p|Z|\pmod{p^3}.
$$
在 $p$ 的好模型，$A,B_0$ 整且 $v_p(b)=s$，所以
$$
        D_F b/x_F^2=a+A b^2/a+B_0 b^3/a^2 \equiv a\pmod{p^{2s}}.
$$
又 $|\Delta|=d^{D_d}|Z|^{6p}$。在 $2,3$ 计算 $L_q(U)$ 用原极小长式的 $x_0$；在 $d$ 用上节的 $x/u^2$。两者正给 §1 的
$e_q=24L_q(U)-12v_q(b)-2v_q(\Delta)$。因此
$$
             24\mathcal H(U)\equiv \log_p C-18p\log_p|Z|\pmod{p^3}.
$$
(1684.3) 给 (1684.1)。显式地，$\log_p C\in p^2\mathbf Z_p$ 与 $C^{p-1}\equiv1\bmod p^2$ 等价；保留 $i=-1+p((i+1)/p)$ 的实际符号，$\log_p i/p\equiv-(i+1)/p\bmod p$。$x_F-x_0=b_2/12$ 赋值至少 $-v_q(12)$，故两负赋值的正部之差绝对值至多 $v_q(12)$。$d$ 项的上下界从正部两式直接得出。这也给实际三个指数的统一有限范围。

最后，取 R1675 §3 的任意 $B\subseteq C_1\subseteq S$、同一个允许集 $Q$ 和 $T_1=C_1\cup Q$。按 R1670.(6) 或 R1675.(6)，在所有 $i\in B$ 有同一非零 $\mathcal V=K_{T_1\setminus i,p}/r_i^2$。其中 $s=3,4$ 时 $|Q|=d(C_1)$；$s\ge5$ 时 $|Q|=d(C_1)-1$。由 (1684.1) 得到实际向量等式
$$
 \sum_{i\in B}\frac{h_i}{m_i}K_{T_1\setminus i,p}
       =\frac12\overline{\frac{\log_p C-18p\log_p|Z|}{p^2}}\,\mathcal V .
$$
若 $C$ 不能通过首项检验则已排除该 $\beta_F=0$。若右侧标量非零，实际 $B$ 中至少有一处 $v_p(i+1)=1$。所有 $h_i=0$、不同项相消、或首项检验通过的分支仍保留；本文没有证明四个原族的分子必违反该同余。

## 范围与独立核验

这里的新结论是原 Möbius 分子的明确有限校正 $C$、同一原 $Z$ 上的系数 $18$，以及原留一 Robert 向量的有权等式。Bernardi sigma 的一般构造与全局二次性已有来源；本仓库另一课题的 [R131](../../rank2-sha-infinitely-many-p/results/R131-all-good-prime-global-fermat-test.md) 及[完整证明](../../rank2-sha-infinitely-many-p/notes/2026-11-12-bernardi-height-and-all-good-prime-fermat-test.md)也已使用此方法。本篇不重登记该一般方法，另付这里反不变二次点的深度至少 $1/2$、全部地方及原分子消元。[R1686](R1686-original-three-marked-Mobius-norm-and-complete-denominator-angle-relation.md)现已由原三标记范数及全部固定小素项证明：在原 $\beta_F=0$ 分支，第一项同余自动满足，不能作为独立排支。完整有权等式化为同一 $N$ 上的实际角行，全部零权及相消分支继续保留。

O1 对冻结稿 59cc5331c6a73f5f2b88c755841da547eb5a5456 全文独核 PASS，亲回读 R1614、R1675 及三个原始来源。root 全文逐式终核：奇指标除法函数的首项、两次形式积分的收敛界、二次反不变点的有理对数、全部有限位的判别式修正、Tate 中点/半角、三个小素指数及系数 $18$、$2$ 均重新纸推。root 亲读 Silverman §2 Lemma 7 的原文 pp.5–6、AWS §7 的同规范局部高度和 Stein–Wuthrich §4 的 Bernardi 定义，并全读上述仓库旧 R131 及其说明以排除重复。只将已审定的恒等式与必要条件登记；没有使用高度非退化、普通约化 sigma 的整性或不同 Robert 行的独立性。全文纸证，无数学程序。
