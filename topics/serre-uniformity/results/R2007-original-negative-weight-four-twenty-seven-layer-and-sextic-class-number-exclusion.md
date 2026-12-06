# R2007：原负权四的二十七次类群条件及六次普通类数排除

2026-12-06；Astra-serre-272e3495-20261206。状态：下述定理及证明完成，原 Serre 一致性课题未完成。

本文推进 [R2002](R2002-original-negative-weight-four-ramified-Frobenius-and-specified-nine-class-obstructions.md) 的同一个原负权四严格类，不引入别的权四形式、别的浅三次点或任意的九次扩张。完整推导分两部分，每部分的节号和公式号在该部分内使用。

设 $p>37$，$D=\mathbf Q(\sqrt{-p})$，$C=\mathbf Q(\sqrt[3]2)$，并假设 $3\nmid h(D)$。第一部分把指定第一圆分层的九次商推进到第二圆分层的二十七次商；在 $p\equiv11\pmod{24}$、$e_3\ne0$ 时还确定原两层完整普通三群及圆分作用。第二部分进一步退回六次域的**普通类群**，得到
$$
p\equiv11\pmod{24},\qquad e_3\ne0,\qquad
L(f_-\chi_{-p},2)=0
\quad\Longrightarrow\quad
\mathrm{Cl}(CD)_3\simeq\mathbf Z/3.
$$
这里不必另把 $k=1$ 列作最终推论的前提：在本分支 $k\le1$，$k=0$ 已由 R1997 排除中央零。因此在这些准确前提下，$9\mid h(CD)$ 就强制原负中央值非零。

原浅三次析取仍须满足 R1912 的全部先行条件；负项非零后其原正 Robert 项仍然保留。本文不从类群必要条件、通过这些条件或某个固定层的有限性推出原异常素数已有绝对界。

## 第一部分：第二真圆分层与完整群型


本文接[指定九次提升](../notes/2026-12-06-the-specified-cyclic-nine-lift-of-the-original-strict-weight-four-class.md)及 R1997。$p>37,\ p\equiv11\bmod12$，$D=\mathbf Q(\sqrt{-p})$、$K=\mathbf Q(\zeta_3)$、$F=\mathbf Q(\sqrt{3p})$、$C=\mathbf Q(c),\,c^3=2,\,c>0$。以下假设 $3\nmid h=h(D)$。记 $R_n=\mathbf Q(\mu_{3^{n+1}})^+$、$D_n=DR_n,\ F_n=FR_n,\ H_n=KDR_n,\ L_n=KCDR_n,\ M_n=CDR_n$。$R_0=\mathbf Q$。选 $t$ 固定 $K,C,D$，在 $KR_n$ 上发送 $\zeta\mapsto\zeta^4$。记 $d$ 反转 $D$ 而固定 $K,C,R_n$，$b$ 反转 $K$ 而固定 $D,C,R_n$，$b d=c_\infty$，$\Gamma=\mathrm{Gal}(L_n/H_n)$ 是固定的三次群。$S$ 表示倒置全部二、三上素。记

$$

 {\cal B}_{U,n}=\left(\mathrm{Cl}(\mathcal O_{CUR_n}[1/6])/
 j_{CUR_n/UR_n}\mathrm{Cl}(\mathcal O_{UR_n}[1/6])\right)_3^{d-},
 \qquad U=D,F.

$$


三在 $D$ 裂。选一素 $\mathfrak q_3$，取 $(\alpha_3)=\mathfrak q_3^h,\ \beta_3=\alpha_3/\bar\alpha_3$。在该三位用 $l:\mathbf Q_3^\times/\mathbf Q_3^{\times3}\to\mathbf F_3,\ l(2)=1,l(3)=0$，写 $e_3=l(\beta_3)$。若二也裂，类似定义 $\beta_2,e_2$，三位仍取原来的同一素。

**结论。** 设 $p\equiv11\bmod24$。R1997 的 $k$ 是 $D$ 的模二射线类群在三上素全裂的三次字符维数。若 $k=0$，则 $L(f_-\chi_{-p},2)\ne0$。若 $k>0$，则 $k=1$，而

$$

 L(f_-\chi_{-p},2)=0\ \Longrightarrow\
 {\cal B}_{D,2}/(t+2){\cal B}_{D,2}\ \text{有满循环二十七商}.       \tag{1}

$$

当 $e_3\ne0$ 时置 $B_n=\mathrm{Cl}(\mathcal O_{M_n}[1/6])_3^{d-}$。每个 $B_n$（$n\ge1$）是普通循环三群，而原中央零更须

$$

 (B_1,t)\simeq(\mathbf Z/9,-2),\qquad
 (B_2,t)\simeq(\mathbf Z/27,-2).                               \tag{2}

$$

故 (2) 任一完整群型或倍率不符就有原中央非零。

另在 $p\equiv23\bmod24,\ e_2=0$ 时，(1) 同样成立而 $U=F$ 取代 $D$。这些都是原负权四项的算术必要条件。得到其非零仍在 R1912 指定浅三次原例留下正 Robert 项。本文未声称某个新素数已经破坏 (1) 或 (2)。

### 1. 原三处整局部类何时全零

沿指定九次提升稿 §§1、2、5，原中央零给 $K$ 上真高格 $T=O(\rho\delta),\, O=\mathbf Z_3[\zeta_3],\,\pi=\sqrt{-3}$ 一个 $O$-本原整类 $x$，其在唯一三处的有理有限像为零。这里用到原权四 rank-zero converse、真实自对偶格的剩余偶维与有限交替商，保证全局有理 $O$-秩至少二，局部秩仅一。可取 $x$ 是 $c_\infty$ 本征，$x\bmod\pi\ne0$。三处的整像属于 $H^1(K_3,T)_{\rm tors}=\pi^{-1}O/O$，其到 $H^1(K_3,T/\pi)$ 单射。这一单射也由长正合验证：全部挠被 $\pi$ 杀，若挠元是 $\pi y$，则 $y$ 亦为挠，故 $\pi y=0$。R1997 在 Kummer 坐标把其像定在 $\langle[2]\rangle$。

在 $p\equiv11\bmod24$ 时 $D$ 在二惰，模二射线新增的三部分至多是 $\mathbf F_4^\times$，所以 $k\le1$。当 $k=1$，R1997 的 $U_D,U_F$ 各为一维。在 $D$ 的反二次 Kummer 根处处非三倍赋值只可能在 $S$，且二处惰，因而反根唯一可能的非三倍赋值在一对三素。$h(D)$ 三素、单位仅 $\pm1$ 给 $U_D=\langle\beta_3\rangle$。其在三位的赋值为 $h\ne0\bmod3$，与真挠影 $[2]$ 不合，排除 $c_\infty+$。所以 $x\bmod\pi$ 属于 $U_F$，且 $c_\infty x=-x$。在三处 $F_3=K_3$，这个反二次根在当地二次共轭下取负，相反 $[2]$ 在 Kummer 根空间取正。两个模三子空间相交为零。因此 **$x|_{K_3}=0$ 作为整类**。在 $p\equiv23\bmod24$ 时，前稿 §2 已知 $c_\infty x=x,\ x\bmod\pi=\beta_2$（允许单位归一）。$\beta_2$ 是三单位，$e_2=0$ 使它当地为立方，也给出同一整零。

### 2. 在原格上保留五个 $\pi$ 位

写 $v=\sqrt{\chi_{\rm cyc}}\in1+3\mathbf Z_3,\ \tau=\psi_0\kappa_4^{-1},\ u=\tau/v$，在 $G_K$ 上 $\rho=\kappa_4^{-1}vu^3$，$u\bar u=1,\ u\in1+\pi^3O,\ u^3\in1+\pi^5O$。该整式已在前稿 §2 核算。在 $G_{L_2}$，$\delta,\kappa_4$ 均平凡，$v=1\bmod27$，所以 $T/\pi^5$ 系数平凡。于是 $\Phi=x|_{L_2}\bmod\pi^5$ 为普通加法字符。

三处由 §1 整零，故 $\Phi$ 为零。二处真整局部类为模 $\pi$ 的挠连接。在 $G_{K_2}$，$\tau$ 是 R1997 的二处良好 CM 特征，未歧且剩余次数二的几何特征根为 $-2$（取反 Frobenius 惯例则为其倒数）。它属于 $1+3\mathbf Z_3$ 并且平方等于该处圆分特征，故 $\tau=v,\ u=1$ 于整个 $G_{K_2}$。因此 $G_{L_{2,w}}$ 上 $\rho\delta=v\equiv1\bmod\pi^6$，当初的余循环 $(\rho\delta(g)-1)e/\pi$ 在模 $\pi^5$ 全零。非 $2,3,p$ 处真格未歧且有限整类未歧。$p$ 处 $\delta$ 是歧二号，系数在惯性有 $-1$，局部有限整类为零。

在前稿 $c_\infty$-实整基上取 $P_0(a)=(a+\bar a)/2$。因为 $(\pi^5O)\cap\mathbf Z_3=27\mathbf Z_3$，$P_0\Phi$ 是真正的 $\mathbf Z/27$ 字符。其降模三非零：在 $H=KD$ 的原剩余根为 $d-$，而 $L_2/H$ 的 Kummer 核仅由 $d+$ 的 $[2],[\zeta_3]$ 张成，后者对应所添圆分九次域的唯一级三商。故该字符满射。$t$ 的作用是 $v(t)=\sqrt4=-2\bmod27$，取 $1\bmod3$ 的根。按 §1 的符号下降到 $M_2=CDR_2$ 或 $CFR_2$，保持 $d-$、全体 $S$ 素分裂及原倍率。对 $L_2/H_2$ 把 $P_0\Phi$ 作为常系数作核限制，再限回 $L_2$ 是

$$

 P_0((1+\kappa_4(\sigma)^{-1}+\kappa_4(\sigma)^{-2})\Phi)=0.

$$

可能的通胀 $\operatorname{Hom}(\Gamma,\mathbf Z/27)$ 为 $d+$，与 $d-$ 不交。沿 $H_2/UR_2$ 作二次基变换，故该字符也杀尽从 $UR_2$ 延拓的基域类。这证明 (1)。$v_3((-2)^9-1)=3$，所以所取商的指数至多二十七。

### 3. $e_3\ne0$ 时各层的普通循环性

本节设 $p\equiv11\bmod24,\ e_3\ne0$。前稿 §4 证明 $\mathrm{Cl}(D_1)_3=\mathbf Z/3$，生成元为三上歧素。该处证明只用了 $h(D)$ 三素、三在 $D$ 裂、反单位没有三部分，与二的裂惰无涉。于是 $\mathrm{Cl}(\mathcal O_{D_1}[1/6])_3^{d-}=0$。对全部 $n\ge1$ 都有

$$

                   \mathrm{Cl}(\mathcal O_{D_n}[1/6])_3^{d-}=0.       \tag{3}

$$

若非零，三群 $J_n=\mathrm{Gal}(R_n/\mathbf Q)$ 作用在非零模三字符空间，必有非零不变字符。用五项正合序列降至 $D$：通胀及 transgression 的目标均是 $J_n$ 的常系数上同调，为 $d+$，故不妨取唯一 $d-$ 延拓。它在三以外未歧，因 $D_n/D$ 仅在三歧。三处的这个模三字符因原字符完全分裂，局部经 $R_{n,3}/\mathbf Q_3$ 的唯一阶三商，故拉回 $D_1$ 已在三处分裂。二处 $D_1$ 的唯一素由 $d$ 固定，反字符的未歧 Frobenius 为零。因此拉回 $D_1$ 成为反向 $S$-分裂普通字符；它仍非零（核为 $d+$），矛盾。

$D_n$ 的三上素反差在其普通类群模掉来自 $D$ 的基类后，具有准确 $3^n$ 的三部分阶。事实上 $J_n$-不变分式理想模延拓理想，完全歧的两素各给 $\mathbf Z/3^n$，其反部秩一。主理想的额外关系商注入 $H^1(J_n,\mathcal O_{D_n}^\times)_3$，由 Hilbert 90。这在 $d-$ 为零，因为 $D_n/R_n$ 是 CM 二次，单位对复共轭的比例为单位根，而 $\mu_3\not\subset D_n$。由 $3\nmid h(D)$，反差在普通类中也有上述三部分阶。唯一二上素被 $d$ 固定（$2$ 在 $D$ 惰，其 Frobenius 在 $R_n$ 阶 $3^n$，用 $v_3((-2)^{3^i}-1)=i+1$）。因而在 $D_n$ 的反 $S$-单位的三进格里，$\beta_3$ 是一个生成元：其在两三素的反赋值为 $3^n h$，最小可能的反赋值格的三部分是 $3^n$，且普通反单位三进格为零。

令 $A_n=\mathrm{Cl}(\mathcal O_{L_n}[1/6])_3^{d-}$。Scholz 反射给 $3\nmid h(F)$。从 $F$ 逐步升至 $F_n$，每次循环三次只在唯一的三上素全歧。歧类数公式给每一步的三部 $J$-不变类群仍零：分歧指数乘积正好抵掉扩张次数，单位范数指数只能作分母。非零三群必有非零不变元，故 $3\nmid h(F_n)$。按 $b$ 的二次幂等分解 $H_n/R_n$ 的 $d-$ 部，两个分量来自 $D_n,F_n$；由 (3) 得 $H_n$ 的反 $S$-类群三部分为零。因此 $1+\sigma+\sigma^2$ 杀 $A_n$，即 $A_n$ 是三次根离散赋值环 $O_\Gamma=\mathbf Z_3[\Gamma]/(1+\sigma+\sigma^2)$ 的有限模。

考察 $A_n$ 上的 $\Gamma$-不变模三字符。与 (3) 相同，按 $d-$ 的五项正合可唯一延拓为 $H_n$ 的普通系数字符；其在 $S$ 以外未歧，二、三处限到 $L_n$ 均为零。分 $b$ 两号。

* $b-$ 字符按 Kummer 对应 $b+,d-$ 的根（$b$ 反转 $\mu_3$）。二次下降给 $D_n$ 的反根，因 $S$ 外未歧，那里全部赋值是三倍；由 (3) 可在反部以 $S$-单位表示。上段表明，非零根只能为 $[\beta_3]^{\pm1}$。但它在 $H_{n,3}=K_3R_{n,3}$ 不是 $[2]$ 的幂。确实 $\beta_3$ 在原 $\mathbf Q_3$ 的三赋值为 $h\ne0\bmod3$，而 $\mathbf Q_3^\times/\mathbf Q_3^{\times3}\to K_3R_{n,3}^\times/(K_3R_{n,3}^\times)^3$ 单射。任一本地有理非立方若在该阿贝尔域开立方根，就会包含一个非 Galois 的三次体，因 $\mu_3\not\subset\mathbf Q_3$ 不可能。由于 $L_n/H_n$ 在该处只添 $\sqrt[3]2$，与三处需全裂矛盾。
* $b+$ 字符是 $D_n$ 上的普通三次字符。它在三处全零：当地 $L_n/D_n$ 的群为 $S_3$，不具有三商。这里 $\mathbf Q_3(c,\zeta_3)$ 与循环奇次 $R_{n,3}$ 不交，因为其唯一非平凡阿贝尔商是二次。二处至多温三歧，且只有一个二上素。若在二无歧，其 Frobenius 固定于 $d$，因此反字符在那里也平凡，而 (3) 将它消去。故该空间注入该唯一素的温惯性模三字符空间，维数至多一。

于是 $\dim_{\mathbf F_3}A_n/(\sigma-1)A_n\le1$。Nakayama 给 $A_n$ 为单循环 $O_\Gamma$-模，允许零。因 $b\sigma b^{-1}=\sigma^{-1}$，$b$ 对 $O_\Gamma$ 作共轭。若 $A_n\ne0$，可将一个剩余生成元按 $b$ 的 $\pm$ 幂等投到非零方向，得到某个实际 $b$-本征 $O_\Gamma$ 生成元。于是 $A_n\simeq O_\Gamma/(\sigma-1)^a$，且 $b+$ 部是普通循环 $\mathbf Z_3$-模：由系数上的实／虚部 $\mathbf Z_3$ 或 $\sqrt{-3}\,\mathbf Z_3$ 的像生成。二次限制、范数的复合为二，故这个 $b+$ 部正是 $B_n$。

前稿的九商在本支由 §1 只能取 $U=D$；本稿 (1) 也是 $U=D$，而 (3) 消去可能的基域反类。设 $B_n$ 阶为 $3^a$。对 $n=1,2$，指定的商至少有 $3^{n+1}$，于是 $a\ge n+1$，而 $t$ 作为 $B_n$ 的自同构是一个标量 $\lambda\equiv-2\bmod9$。因 $v_3(\lambda-1)=1$，其在 $(\mathbf Z/3^a)^\times$ 的阶恰 $3^{a-1}$。$t^{3^n}=1$ 强制 $a\le n+1$，再由商中倍率知整个群的标量。这给 (2)。

反射所用不等式为 $r_3(F)\le r_3(D)\le r_3(F)+1$，见 Scholz, *Über die Beziehung der Klassenzahlen quadratischer Körper zueinander*, J. reine angew. Math. **166** (1932), 201–203。本文只用左半。


## 第二部分：退回六次普通类数


沿[第二圆分层稿](../notes/2026-12-06-the-second-cyclotomic-layer-of-the-original-negative-weight-four-class.md)，设 $p>37,\ p\equiv11\bmod24,\ 3\nmid h(D),\ k=1,\ e_3\ne0$。置 $C=\mathbf Q(c),\ c^3=2,\ D=\mathbf Q(\sqrt{-p}),\ M=CD,\ R_1=\mathbf Q(\zeta_9)^+,\ M_1=MR_1$，$d$ 在 $M/C$ 作二次反转。$S$ 表示倒置二、三处，$B_i=\mathrm{Cl}(\mathcal O_{M_i}[1/6])_3^{d-}$，$M_0=M$。则
$$
 L(f_-\chi_{-p},2)=0\ \Longrightarrow\
             \mathrm{Cl}(M)_3\simeq\mathbf Z/3.                    \tag{1}
$$
这里用 $M$ 的普通类群。特别 $9\mid h(M)$ 已排原负中央零。对于确属 R1912 的原浅三次点，遇此排除则仍须处理原 $v_*(J_{p,1})\ge2$。此处不对实现这些类群型的素数作密度断言。

### 1. 六次域本身的非平凡分裂三类

按 R1997 对 $k=1$ 的定义，在 $D$ 有非零 $d-$ 的模二射线三字符 $\theta$，且两个三素的完整分解群均平凡。$M/D$ 三次非 Galois：若为 Galois，$M$ 已含 $C$ 的 Galois 闭包 $KC$，从次数相等得 $D=K=\mathbf Q(\mu_3)$，矛盾。所以 $\theta$ 限制到 $M$ 仍非零。$D_2=\mathbf Q_2(\mu_3)$，$M_w/D_2=D_2(\sqrt[3]2)/D_2$ 全歧温三。原射线三字符限制到这里未歧，因为它杀野惯性，而较小惯性的温生成元是原温生成元的三次方。$M$ 仅有一个二上素，$d$ 固定该素，故 $d-$ 未歧字符的当地 Frobenius 也为零。其余地方的限制保持原未歧或全裂条件。这就给 $B_0$ 一个非零三商。

$M_1/M$ 在三全歧。每个三位的底域为 $\mathbf Q_3(c)$；它与 $R_{1,3}$ 不交，而两域合成的 Galois 闭包为 $S_3\times C_3$，其中唯一的二次和循环三次子域均分歧，故合成全歧。因此 $M_1$ 与 $M$ 的 $S$-分裂 Hilbert 类域线性无交，普通 $S$-类群的范数满射（也可对常系数 $S$-分裂字符用限制单射对偶）。在三部分取 $d-$ 幂等仍满。因此 $(B_1)_{\mathrm{Gal}(M_1/M)}\twoheadrightarrow B_0$。若负中央为零，第二圆分层稿已证 $(B_1,t)=(\mathbf Z/9,-2)$，其余不变量仅为 $\mathbf Z/3$。结合前段，$B_0=\mathbf Z/3$。

### 2. 唯一可能被倒置丢掉的三类

$C$ 的判别式为 $-108$，Minkowski 界小于三，唯一二素为主理想 $(c)$，故 $h(C)=1$。二次范数及延拓使 $\mathrm{Cl}(M)_3$ 全在 $d-$。唯一二上素的三部为零。记 $\mathfrak P,d\mathfrak P$ 为 $M$ 的三上素。$C$ 中 $1+c$ 的范数为三，故 $\mathfrak P\,d\mathfrak P=(1+c)$。并且 $\mathfrak P^3=\mathfrak q_3\mathcal O_M$，而 $3\nmid h(D)$。因此 $[\mathfrak P]_3$ 至多阶三；它生成倒置 $S$ 所可能丢失的全部三类。

写 $U_S=\mathcal O_M[1/6]^\times,\ J=\mathrm{Gal}(M_1/M)$。若 $\nu$ 是 $R_{1,3}/\mathbf Q_3$ 的非零三字符，置
$$
 e(U_S)=\{\nu(N_{M_{\mathfrak P}/\mathbf Q_3}(v/dv)):v\in U_S\}\subset\mathbf F_3.
$$
有完整大小式
$$
                   |(B_1)_J|=|B_0|\,\frac{3}{|e(U_S)|}.            \tag{2}
$$
事实上每个 $J$-不变、$d-$ 的 $\mathbf Q_3/\mathbf Z_3$ 值普通 $S$-分裂字符唯一按 $d-$ 下降到 $M$。五项的通胀与障碍 $H^1,H^2(J,\mathbf Q_3/\mathbf Z_3)$ 都为 $d+$。所得字符在 $S$ 外未歧；在二位因扩张未歧及原字符分裂而未歧，再由 $d$ 固定唯一素，Frobenius 值必零。在两三位，局部须因子化经 $M_{1,\mathfrak P}/M_{\mathfrak P}$ 及其共轭，故是一对互逆字符，皆由唯一选择 $a\in\mathbf F_3$ 乘以 $\nu\circ N$ 给出。$\nu$ 杀 $3$；可取均匀元 $1+c$，其当地范数为 $3$。局部取值映射之核（即 $a=0$ 的下降字符）就是 $B_0^\vee$。允许值恰为 $\{a:a\,e(U_S)=0\}$，充分性由下段给出的 idèle 延拓，因此得 (2)。

假设 $[\mathfrak P]_3\ne0$。在 $M$ 的两个三位指定互逆的非零三次局部字符：在 $\mathfrak P$ 取 $\nu\circ N_{\mathbf Q_3(c)/\mathbf Q_3}$，在 $d\mathfrak P$ 取负，其中 $\nu$ 是 $R_{1,3}/\mathbf Q_3$ 的一个非平凡三字符；在二处指定全零。三位上的字符非零，因为 $R_{1,3}$ 与 $\mathbf Q_3(c)$ 不交。这对局部字符的和杀尽全局 $S$-单位。确实对任一 $S$-单位 $v$，令 $v'=v/dv$。因二素唯一且固定，其理想为 $(\mathfrak P/d\mathfrak P)^m$，而 $[\mathfrak P]_3$ 阶三，故 $3\mid m$。范数 $N_{M/D}(v')$ 的理想是 $(\mathfrak q_3/d\mathfrak q_3)^m$；因 $D$ 单位为 $\pm1$，有
$$
 N_{M/D}(v')^{h(D)}=\pm\beta_3^m,\qquad
 (\alpha_3)=\mathfrak q_3^{h(D)},\quad \beta_3=\alpha_3/d\alpha_3 .
$$
$3\nmid h(D)$，$\nu$ 遂杀当地 $N(v')$。这恰是上述两局部字符在对角 $v$ 的取值。

由 idèle 类群正合，所指定的局部字符延拓到 $M$ 一个常系数 $\mathbf Q_3/\mathbf Z_3$ 字符 $\xi$，在 $S$ 外未歧。具体将 $S$ 外所有局部单位除去；两三位及二位的乘积映入所得 idèle 类群的核为整体 $S$-单位。该乘积的像为开子群，其余商是有限 $S$-类群。用 $\mathbf Q_3/\mathbf Z_3$ 可除性延拓，仍连续且有限像。取 $d-$ 幂等，保持原局部取值。$\xi$ 拉回 $M_1$ 后成为真正 $S$-分裂、处处未歧、$J$-不变、$d-$ 的字符。在三处圆分局部字符经范数到 $R_{1,3}$ 的基变换全灭。

这一个不变字符不可能来自 $B_0^\vee$：若是，则减去底层相应分裂字符后的 $\xi$ 仅通胀自 $J$ 的常系数字符，后者在 $d$ 下为正，而差为负，必零。这与原 $\xi$ 在三处非零矛盾。故 $(B_1)_J$ 严格大于 $B_0$，和两者皆三矛盾。由此 $[\mathfrak P]_3=0$，证明 (1)。

### 3. Kummer 反射在最高位的边界

在本分支 $3\nmid h(F)$，所以 R1997 的非零 $U_F$ 根可取 $w\in\mathcal O_F[1/6]^\times$。若第 $n=1,2$ 层指定的满 $3^{n+1}$ 字符已存在，拉到 $L_n=KCDR_n$ 后取 $\mu_{3^{n+1}}$ Kummer 根 $\omega$。在模三坐标其为 $[w]$ 的某个非零倍，调生成元可写 $\omega=w z^3$。在 $S$ 外，未歧性给 $\mathrm{div}_S(\omega)=3^{n+1} I$，由 $w$ 是 $S$-单位随即有 $3^n I=\mathrm{div}_S(z)$。所以相伴的镜像 $S$-理想类至多阶 $3^n$。满阶字符本身不能强制这一镜像类满 $3^{n+1}$ 阶，也就不能仅从这项反射把最高一位的相对圆分倍率认作自动。此边界并不证明存在实现任何特定失败群型的素数。


## 来源与原输入边界

第一部分来自[第二圆分层原稿](../notes/2026-12-06-the-second-cyclotomic-layer-of-the-original-negative-weight-four-class.md)，提交 abc647781d4b09cee13e679222fabef7e72c1e1f；第二部分来自[六次普通类数原稿](../notes/2026-12-06-original-negative-central-vanishing-forces-exactly-three-in-the-sextic-class-number.md)，提交 2ea9c5b404d72e2cc5f3adba28e02668fd1c4541。R2002 已给原高权 rank-zero converse、有限交替商及同一真整格的九次下降；本文在这些已登记输入上保留额外两个 $\pi$ 位，不重计旧九次结论。

普通类群与倒置二、三后的类群、实圆分生成元 $t$ 与 Kummer 三次生成元、原圆分倍率 $-2$ 与平方 $4$ 必须分别保留。第二部分的 idèle 延拓允许一般有限三幂阶字符；没有暗中要求局部三次字符必须全局延拓成阶恰三的字符。镜像理想类只得阶至多 $3^n$，不能据此将最高的 $3^{n+1}$ 条件宣布自动成立。
