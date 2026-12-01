# R1638：原标记模的虚单位、严格类群及普通 Selmer 的指定本位

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume / root。**状态：已证明所列充要条件、维数式与原单位读数；未排除原分支。** 全文纸证。

沿 R1620、R1631 的同一全负分支。固定 $d=19,43,67,163$ 之一，$K=\mathbf Q(\sqrt{-d})$，充分大的惰素 $p\equiv11\bmod12$，$B_p(G_d)=Z^p>1$，$\ell\mid Z$ 均有 $\ell\equiv-1\bmod p$，$\beta_F=0$。用原实际 $P_F=pR$ 及标记
$$
 A_*=A_d^{D_F},\quad F_*=F^{D_F},\quad
 \phi_*:F_*[p]\longrightarrow V=A_*[p],\quad
 \eta=(\phi_*)_*\delta_{p,F_*}(R),\quad D=\mathbf Q(V),\quad
 \Delta=\operatorname{Gal}(D/\mathbf Q).
$$
$B$ 为同一 $Z$ 的非零分裂 Tate 惯性集。$s$ 为 R1620 的原本位深度。$\eta_p$ 在 $A_*$ 的普通有限 Kummer 线内，$s=3,4$ 时非零，$s\ge5$ 时为零。这里普通 Selmer 指每处都取椭圆曲线本身的有限 Kummer 条件，记作 $\mathscr S$，允许 $p$ 超奇。$p$ 处严格指局部类全零。R1572(B) 的曲线是 $F,F^{(-d)}$，与此处 $A_*$ 的变动扭不同。

## 1. 从真实单位到有赋值条件的全局元

$\Delta$ 阶素于 $p$，行列式是圆分特征，$V$ 绝对不可约。$D$ 在 $p$ 只有一个位：惯性为满非裂 Cartan，$K/\mathbf Q$ 在 $p$ 惰，分解群还含 Cartan 外的元。扭字符在惯性若分歧，niveau 二基本特征的指数由 $1$ 变为 $1+(p^2-1)/2$，仍与 $p^2-1$ 互素（R1631 §2）。非 $p$ 位上 $A_*/D$ 全部好约化：它处处潜在好，而其 $p$ 进 Tate 模在 $D$ 上的有限惯性位于无挠群 $1+pM_2(\mathbf Z_p)$。因此 $q\ne p$ 的 Kummer 局部条件在 $D_w$ 上正是未分歧，上式包括 $2,3,d$ 及所有二扭的新坏素数。限制到 $D_w$ 以后有限即在 $\mathbf Q_q$ 已有限，因为局部 Weil–Châtelet 群上的核限制复合是 $[D_w:\mathbf Q_q]$，在 $p$ 部分为单位。无穷位无奇数阶上同调。写 $\eta_D$ 为 $\eta$ 限制到 $D$ 得到的 $\Delta$ 等变连续同态，其惯性支撑位于 $p$ 与 $B$ 之上。

定义
$$
 \mathscr V_{p,J}(D)=\{u\in D^\times:\ v_wu\equiv0\bmod p\
        (w\nmid p,\ w\nmid J)\}/D^{\times p},\qquad J=\varnothing\text{ 或 } B .
$$
$w\nmid J$ 指 $w$ 不在 $J$ 的任何有理素数之上。记 $\mathscr V_p=\mathscr V_{p,\varnothing}$。它在真正 $p$ 单位模 $p$ 次幂之外还含 $\mathrm{Cl}(\mathcal O_D[1/p])[p]$：把 $(u)$ 在 $p$ 外写成 $\mathfrak a^p$，取 $[\mathfrak a]$ 得正合列
$$
 0\longrightarrow\mathcal O_D[1/p]^\times/(\cdot)^p
 \longrightarrow\mathscr V_p\longrightarrow\mathrm{Cl}(\mathcal O_D[1/p])[p]
 \longrightarrow0.
$$
末项满射来自类的 $p$ 次幂在局部化整环主化。

每 $\ell\in B$ 的 $D_w/\mathbf Q_\ell$ 为未分歧二次。用 $\ell$ 为均匀元，$\operatorname{ac}_w(u)=u\ell^{-v_wu}$。令 $r_w(u)\in\mu_p$ 为 $\overline{\operatorname{ac}_w(u)}^{(\ell^2-1)/p}$ 的单位根提升。沿原 Tate 子线 $i_w:\mu_p\to V$ 及同向 $a_\ell$，写 $m_\ell=v_\ell Z$。在两种虚单位群上都有同一等变式
$$
 \Lambda_B(u):=\sum_{\ell\in B}3m_\ell a_\ell\sum_{w\mid\ell}i_w(r_w(u))
   =\sum_{w\mid p}\eta_D(\operatorname{Art}_w u).                    \tag{1638.1}
$$
原算术 Artin 送均匀元至算术 Frobenius。$(x,y)=\operatorname{Art}(x)\sqrt[p]y/\sqrt[p]y$，于是 $(\ell,u_{\rm unit})=r_w(u)$，$(u_{\rm unit},\ell)=r_w(u)^{-1}$。当地 $Z/\ell^{m_\ell}$ 为来自 $\mathbf Q_\ell$ 的 $p$ 次幂单位，$(\ell,\ell)=1$ 因 $p$ 奇。这既保 R1631 §5 的号，也允许 $u$ 在 $B$ 处有任意正负赋值。其余非 $p$ 位 $\eta_D$ 未分歧，$v_wu$ 被 $p$ 除尽。对主 idèle 求 Artin 和即得 (1638.1)。改乘 $p$ 次幂各项不变。式两边的 $\Delta$ 作用均带各 $w$、$\mu_p$ 与 $V$ 的原运输。

## 2. 虚单位消失的充要条件及严格类群

令 $P=\prod_{w\mid p}D_w^\times/D_w^{\times p}$。规定 $p$ 位的映射 $f:P\to V$ 为 (1638.1) 右边。对 $J=\varnothing,B$，在 $J$ 上规定局部映射全零。取 idèle 商
$$
 W_J=\mathbb A_D^\times/
 \Big(D^\times(\mathbb A_D^\times)^p
   \prod_{w\mid\infty\ {\rm or}\ w\mid J}D_w^\times
   \prod_{w\nmid pJ\infty}\mathcal O_w^\times\Big).
$$
这是离散有限 $\mathbf F_p$ 空间。该商含局部 $p$ 次幂邻域为核，除 $p,J$ 外杀全体单位；它经某个模 $p$ 上固定足够深邻域的有限射线类群分解。映射 $P\to W_J$ 的核恰为 $\operatorname{loc}_p \mathscr V_{p,J}$：来自核的 idèle 写为全局主元、idèle 的 $p$ 次幂和上述局部群之积，即读出非 $pJ$ 处主元的赋值被 $p$ 整除。反之，在该处选局部均匀元的 $v_w(u)/p$ 次幂并吸收单位，有限多个非单位坐标组成真正 idèle；$J$ 上允许全部局部元。逆元不改变核的子空间。

$f$ 延拓到 $W_J$ 当且仅当它杀上述核，即 $\Lambda_B|_{\mathscr V_{p,J}}=0$。在这个条件下先作有限向量空间的线性延拓，再以 $|\Delta|^{-1}\sum_{g\in\Delta}g(\cdot)g^{-1}$ 平均，得到连续等变延拓，且在 $P$ 上仍等于 $f$。全局类域论及 $H^1(\Delta,V)=H^2(\Delta,V)=0$ 给唯一与这个选定延拓对应的有理类。非 $p$ 位由 §1 的好约化与反下降给有限条件，$J$ 位及 $p$ 位由当地限制单射给零及恰好 $\eta_p$。反向由任何这样的普通 Selmer 类的 idèle 同态即得。因此
$$
 \Lambda_B|_{\mathscr V_{p,J}}=0
 \iff \exists z\in\mathscr S,\ z_p=\eta_p,\quad z_\ell=0\ (\ell\in J).       \tag{1638.2}
$$
$idèle$ 扩张是单值的选择问题；有理类本身可差一个同时在 $p,J$ 严格的类。

写
$$
 c_J=\dim_{\mathbf F_p}\operatorname{Hom}_{\Delta}
 \big(\mathrm{Cl}(D)/(p\mathrm{Cl}(D)+\langle[w]:w\mid J\rangle),V\big),
 \qquad c=c_{\varnothing}.
$$
此 Hom 正好是 $\mathscr S_{p=0,J=0}$。严格类在 $D$ 上处处未分歧且在 $J$ 全裂。反向，一个 $\Delta$ 等变处处未分歧同态在 $p$ 的值必然为零：惯性对剩余域的绝对 Galois 群作用平凡，$V^{I_p}=0$。$J$ 位是商中被杀的素理想类，再由局部限制单射返回有理域。这里直接用普通理想类群，包括 $p$ 素理想，不需要另设严格射线类群。

$\dim H_f^1(\mathbf Q_p,V)=1$：$A_*(\mathbf Q_p)$ 具有一维紧 $p$ 进 Lie 群的开子群，并且无有理 $p$ 挠。令
$$
 t_J=\dim\operatorname{loc}_p\mathscr S_{J=0}\in\{0,1\},
 \qquad t=t_\varnothing,\qquad
 \dim\mathscr S=c+t,\quad
 \dim\operatorname{loc}_{B}\mathscr S=c-c_B+t-t_B.                       \tag{1638.3}
$$
第二式由同一 Selmer 群取 $B$ 的局部限制核得到。$s=3,4$ 时 (1638.2) 检测的恰是 $t_J=1$。由此在 $\mathscr V_p$ 与允许 $B$ 赋值的 $\mathscr V_{p,B}$ 上分别读数，可分辨“能实现 $\eta_p$”与“实现它时还可令每个 $B$ 坐标为零”。若 (1638.3) 右端为正，存在一条真正普通 Selmer 行在实际 $B$ 有非零有限坐标；与原 R1620.6 合看，同一行至少有两处非零（每项系数 $3m_\ell a_\ell$ 可逆，原共同 Weil 乘子非零）。没有断言这个维数差总为正。

## 3. 根数给同一原模的精确二择

令 $\mathcal D$ 为 $D_F,-dD_F$ 两个平方类中在 $d$ 的赋值为偶的一方对应的基本判别式（平凡方取 $1$）。$[\sqrt{-d}]$ 给 $A_d$ 与 $A_d^{(-d)}$ 之间的有理 $d$ 同源，故 $A^{\mathcal D}$ 和 $A_*$ 的 $L$ 函数相同。R1572 §1 原四条数据 $361.a2,1849.b2,4489.b2,26569.a2$ 有导子 $d^2$、认证解析秩一，故 $w(A_d)=-1$。互素扭公式对完整原始 Kronecker 特征给
$$
             w_*:=w(A_*)=w(A_d)\chi_{\mathcal D}(-d^2)
                          =-\operatorname{sgn}\mathcal D .
$$
这里先取基本判别式，再检验与 $d$ 互素；即使 $2\mid\mathcal D$ 也使用含完整 $2$ 导子的特征。参 [Delaunay–Roblot, *Regulators of rank one quadratic twists*, §1，原稿 p.4，式(1)后](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.643.pdf#page=4)。

[Dokchitser–Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf#page=2) 给有理椭圆曲线的 $p^\infty$-Selmer 余秩的奇偶性。由 $A_*[p](\mathbf Q)=0$ 及 Kummer 序列，有限层的维数与此余秩之差为 $\Sha[p^\infty]$ 除去最大可除子群后所得有限群的 $p$ 秩。这个有限群有非退化交替 Cassels–Tate 配对，故其 $p$ 秩为偶数；这里只用 Selmer 的有限余生成性与 [Poonen–Stoll，导言的椭圆曲线情形](https://math.mit.edu/~poonen/papers/sha.pdf)。这就给
$$
                      (-1)^{c+t}=w_* .                                \tag{1638.4}
$$

在 $s=3,4$ 时，若 $(-1)^c=-w_*$，则所有 $\mathscr V_p$ 上的加权和为零，而且存在实际 $z\in\mathscr S$ 满足 $z_p=\eta_p\ne0$；其选择恰为维数 $c$ 的仿射空间。若 $(-1)^c=w_*$，则所有普通 $z$ 在 $p$ 位皆零，至少一个 $\mathscr V_p$ 中的虚单位使 (1638.1) 非零，因而它在至少一个**实际** $\ell\in B$ 上有非 $p$ 次幂的角分量。这是虚单位，是否可用一个真单位有待额外输入。$s\ge5$ 时，对两种 $J$ 均有 $\Lambda_B=0$，类 $z=0$ 已实现指定值；(1638.4) 仍判定普通群能否实现本位有限线的其它非零值。此分支不能由 (1638.2) 的零右端判断 $t_J$。

## 4. $s=4$ 的满导子 Robert 单位与同一余数和

在本节 $s=4$。R1614、R1620 的 $v_p(D_F)=-3s$ 给偶赋值，故 $A_*$ 在 $p$ 良好超奇。$K$ 类数一，原变量曲线 $A_*/K$ 有全环 CM，其 Hecke 特征为 $\psi_*=\psi_A\,\chi_{D_F}|_{G_K}$。取其**实际**导子 $\mathfrak f_*=(f)$、对应 $p$ 极小微分的周期格 $\Omega_*\mathcal O_K$，以及 $\mathfrak p=p\mathcal O_K$。这里 $\mathfrak p\nmid6\mathfrak f_*$。以下各选择沿 [Rubin, *Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*, §§6.3,7.4–8.1,10](https://swc-math.github.io/notes/files/99RubinCM.pdf)。由 Lemma 10.2 取 $\mathfrak a$ 素于 $6\mathfrak p\mathfrak f_*$ 且 $N\mathfrak a-\psi_*(\mathfrak a)$ 为 $\mathfrak p$ 单位。取 Def.7.16、8.1 及 Prop.8.2 的
$$
 u_*=\eta_1^{(\mathfrak a)}(\mathcal O_K)
 =\Lambda_{\Omega_*\mathcal O_K,\mathfrak a}
       \big(\Omega_*/\psi_*(\mathfrak p)\big)\in\mathcal O_D^\times .
$$
$\Lambda$ 包括原始 $\mathfrak f_*$ 挠点平移的 Galois 乘积；$\mathfrak f_*$ 随 $D_F$ 变化。域 $K(A_*[\mathfrak p])=D$，唯一的 $\mathfrak p$ 上位就是 (1638.1) 的 $w$。固定该嵌入，记 $P_*$ 为 Rubin 公式中 $\Omega_*/\psi_*(\mathfrak p)$ 的实际 Weierstrass 像，亦即 $V$ 的 $\mathcal O_K/\mathfrak p$ 生成元。

选当地 $\eta_p=\delta_{p,A_*}(P_\eta)$。$\mathbf Q_p$ 到 $K_{\mathfrak p}$ 的二次扩张次数素于 $p$，故此处 $P_\eta$ 模 $p$ 仍非零。Rubin Lemma 6.6 于是给 $\lambda_{A_*}(P_\eta)/p\in\mathcal O_{K,\mathfrak p}^{\times}$，这里采用同一个 $p$ 极小微分、当地的 $p$ 进整数环写作 $\mathcal O_{K,\mathfrak p}$。令 $\pi=\psi_*(\mathfrak p)$。在 Def.6.7 取 $\pi$-Kummer 点 $[\pi/p]P_\eta$，它的 $\pi$ 除点就是 $P_\eta$ 的原 $p$ 除点，因子 $\lambda([\pi/p]P_\eta)/\pi=\lambda(P_\eta)/p$。Lemma 6.8、Prop.10.6 及 Remark 10.11 后的 Wiles 等式 $\delta=-\delta_1$ 因而给
$$
 \Lambda_B(u_*)=-\overline{\frac{\lambda_{A_*}(P_\eta)}p\,
       12 f\big(N\mathfrak a-\psi_*(\mathfrak a)\big)
           \frac{L(\bar\psi_*,1)}{\Omega_*}}\;P_* .                  \tag{1638.5}
$$
横线是模 $\mathfrak p$ 约化，非复共轭。算术 Artin 的变量为 $u_*$，取 $\operatorname{Art}(u_*)Q-Q$；这同 (1638.1) 相符。改变 $P_\eta$ 的模 $p$ 提升只改系数一个 $\mathfrak p$ 倍数。Prop.10.6 还给变量代数中心值的本位整性。

特别，在 $s=4$ 且 $(-1)^c=-w_*$ 的原支上，(1638.2)、(1638.5) **迫**
$$
                    L(\bar\psi_*,1)/\Omega_*\in\mathfrak p\mathcal O_{K,\mathfrak p}.
$$
反之，若此值为本位单位，则同一真单位必在某个实际 $w\mid\ell,\ell\in B$ 上约化为非 $p$ 次幂，且所有原有理普通 Selmer 类在 $p$ 为零。进一步，Rubin Th.10.8 的 $\chi_{A_*}$ 普通类群分量为零，故 $c=0$：若有非零 $\Delta$ 等变映射到 $V$，限制群到 $\operatorname{Gal}(D/K)$ 仍在同一自然 $\chi_{A_*}$ 分量非零。因此此时 $\mathscr S=0$，$w_*=+1$。没有用只对分裂 $p$ 成立的 Lemma 10.9 或 Th.10.10。若中心值为零或有正赋值，仅得这个 $u_*$ 的 (1638.5) 为零；不能反推 (1638.2) 左边所有虚单位全零。$s=3$ 时不在此曲线套用上述好约化单位公式，$s\ge5$ 时 $\eta_p=0$。

R1620.6 给每条普通类在 $B$ 的局部坐标的一条加权正交关系；R1628 处理整 Tate 系数的提升。R1631 §§4–5 给根式范数指数与真 $p$ 单位自然型的一份重数。这里的双向延拓检验允许非主 $p$ 理想类、单独规定 $B$ 处零值，又把本位像定为类群维数及实际根数的函数。旧 R1426 的伴随角色及 R1503 的固定 $j=0$ 扭不提供 (1638.5) 的变量 Hecke 特征。上述不把非零的单位值当作非零的普通 Selmer 行；两种情形对应 (1638.4) 的相反分支。原同一 $Z$ 是否有使 (1638.3) 必正的输入以及 O0–O6 仍开。


**root 独立复核与适用范围。** 已逐步检查 $P\to W_J$ 的核：允许 $B$ 处任意赋值、其余非 $p$ 赋值被 $p$ 整除，两方向都产生真 idèle。平均延拓保持指定本位值，限制/核限制使每个 $2,3,d$ 及变量扭坏位的有限条件准确下降；严格核用普通类群，$p$ 位因 $V^{I_p}=0$ 自动全裂。独立核 (1638.3) 的限制核维数，未假其差为正。

已回读 R1572 §1 的四条固定基线，区分该文 (B) 的 $F,F^{(-d)}$ 与本篇的 $A_*$；亲读 Delaunay–Roblot 原文根数公式、Dokchitser–Dokchitser Theorem 1.4 及 Poonen–Stoll 椭圆曲线的最大可除商配对，确认 (1638.4) 不需 $\Sha$ 有限的附加假设。另亲读 Rubin Lemmas 6.6–6.8、Definitions 7.16/8.1、Proposition 8.2、Proposition 10.6 的实物 $P$ 与系数、Theorem 10.8 及 Remark 10.11 后的 $\delta=-\delta_1$，核对完整变量导子乘积、$\pi$ 与 $p$ 的 Kummer 归一及 Artin 负号。未使用其需要分裂本位的 10.9–10.10，也未把一个单位的零读数推为全部虚单位的消失。全文未运行数学程序，O0–O6 全 OPEN。
