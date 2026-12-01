# R1782　原反 Cartan 类的三倍精度与 primitive 伴随 Selmer 群对同一 $g_D$ 的平方整除

保留 R1769 的两个有理 CM 参考 $A=A_D$、CM 域 $K$、整数 $g_D>0$ 及实际微分。取好惰素 $p>37$（故 $p\nmid D$）。设 $F/\mathbf Q$ 非 CM，有指定的全局标记 $F[p]\simeq A[p]$。记 $M$ 为其可相容延拓的最高整层，令
$$
 s=\min_{q:v_qj(F)<0}v_p(-v_qj(F)),\qquad t=\min(2M,s-M).
$$
若 $j(F)\in\mathbf Z$ 则 $s=\infty,\ t=2M$。有
$$                             p^t\mid g_D.                          \tag{1782.1}$$

特别，整 $j$ 时原 $F[p^n]\simeq A[p^n]$ 总迫 $p^{2n}\mid g_D$。这消去 R1781 的全部 $\prod_{q\mid R}(q-\epsilon_K(q))$，在 $p\parallel g_D$ 时排除所有整 $j$ 非 CM 见证。在非整 $j$ 情形，写 $v=v_p(g_D)$，则 $M\le\lfloor v/2\rfloor$ 或 $s-v\le M\le s$。$v=1$ 时只能是 $M=s$ 或 $M=s-1$，仍要求 $M\ge1$。下面同时构造真正的 $p$ 严格类并计算整个 primitive 群的长度。

## 1　把原矩阵的 Cartan 误差消到所需阶

在 $p$ 处 R1765 §5 的地方证明只用原标记及 $A$ 好超奇异，给 $F$ 好超奇异和一个延拓指定模 $p^M$ 标记的局部整 Tate 模同构。故 $p$ 不属于定义 $s$ 的集合。若 $q\ne p$ 是负位，在至多二次扩域的 Tate 基中惯性为标量二次角色乘单幺阵，非对角驯参数是 $(-v_qj(F))t_p$（二次扩域不损 $p$ 阶）。而 $A$ 潜在好，异 $p$ 处惯性像阶只含 $2,3$，故 $M\le s$。$M$ 有限，否则有限标记树的紧性给 $T_pF\simeq T_pA$，由 Faltings 同源定理使 $F$ 有 CM。原 $A[p]$ 绝对不可约，故任一模 $p^k$ 自同构都是可提升的标量（逐次减标量再除 $p$），最高可比层与任一先给标记相容。

固定 $\mathbf Z_p$ 基，使 $\rho_F\equiv\rho_A\bmod p^M$。置 $\mathcal E=\operatorname{End}(T_pA)=C\oplus W$，$C=\mathcal O_{K_p}$ 为乘法，$W$ 为反线性整算子。$G_{\mathbf Q}$ 的作用是 $\rho_A$ 的共轭，$CC,WW\subset C$，$CW,WC\subset W$。写
$$
 E_g=\rho_F(g)\rho_A(g)^{-1}-1=C_g+W_g,\qquad
 E_{gh}=E_g+{}^g E_h+E_g\,{}^g E_h.                               \tag{2}
$$
对每个 $M<l\le\min(2M,s)$，可保留原模 $p^M$ 标记而做到
$$                  C_g\in p^l C\quad(g\in G_{\mathbf Q}).         \tag{3}$$
证明：$p^{-M}C_g\bmod p^{l-M}$ 是一余循环，在 $G_K$ 上是同态。每个异 $p$ 潜在好位，两曲线模 $p^l$ 的联合惯性有限且阶素于 $p$。Tate 位因 $l\le s$，单幺参数也为零模 $p^l$，其至多二次的惯性与原 $A$ 的惯性合并仍是 $p'$ 群。在 $K_p$ 上，已给整同构使该余循环为边界，而 $G_{K_p}$ 固定 $C$，故逐点零。$K$ 全虚且类数一，于是原 $G_K$ 上同态为零。剩在 $\operatorname{Gal}(K/\mathbf Q)$ 的 $H^1(-,C/p^{l-M})=0$，因其阶为二。将边界提升为 $C$ 中的整元，用 $1+p^M X$ 在原全局比较中改基即得 (3)。

## 2　阶恰为 $p^t$ 的反线性严格类

$t=0$ 时 (1) 为空约束。以下 $t>0$，取 §1 中 $l=\min(2M,s)\ge M+1$，有 $l\ge t$。定义
$$                    z(g)=p^{-M}W_g\bmod p^t
                       \quad\in W/p^tW.                              \tag{4}$$
在 (2) 里 $W\,{}^g W$ 全落 $C$，两个混合乘积均属于 $p^{M+t}W$，故 (4) 是原 $\rho_A$ 作用的真正加法余循环。整 $j$ 时读取原矩阵模 $p^{3M}$，得到系数模 $p^{2M}$。若 $z\bmod p$ 为边界，再以 $1+p^MY,\ Y\in W$ 改基即可把完整标记提到 $M+1$，与最高层矛盾。$H^0(\mathbf Q,W\otimes\mathbf Q_p/\mathbf Z_p)=0$：完整好惰惯性的 Cartan 在 $W/p$ 上的两个比值特征均非平凡。故 $H^1(\mathbf Q,W/p^j W)$ 对各 $j$ 单射入离散 $p^\infty$ 上同调，(4) 的像乘 $p^{t-1}$ 正是上述非零剩余类的像。其阶恰 $p^t$。

在 $q\ne p$，(4) 只依赖原两矩阵模 $p^{M+t}$。因 $M+t\le s$，其联合惯性在全部负位及潜在好位均为有限 $p'$ 群，故类未歧。$W$ 来自 $A$，惯性在它上本就有限 $p'$。因而 $(W\otimes\mathbf Q_p)^{I_q}\to (W\otimes\mathbf Q_p/\mathbf Z_p)^{I_q}$ 满射；取 Frobenius 余不变量亦满射，说明这个离散未歧类确落有理未歧类的像，满足 Bloch–Kato 有限条件。

在 $p$ 处写 $\rho_F=U\rho_AU^{-1}$。指定局部标记整延拓使 $U\equiv1\bmod p^M$，已包括 §1 改基。对 $g\in G_{K_p}$，它固定所有 Cartan 分量；把 $E_g=(U-{}^gU){}^gU^{-1}$ 分解，得整等式
$$\operatorname{pr}_W E_g=(U_W-{}^gU_W)\operatorname{pr}_C(U^{-1}).$$
右端除 $p^M$ 后是边界。二次域限制后再核限制乘 $2$，故 (4) 在 $\mathbf Q_p$ 上亦为零。$W$ 是 $\operatorname{ad}^0(T_pA)$ 的整直和项，余下的迹零 Cartan 线为 $\mathbf Z_p(\epsilon_K)$。因此同一个真正的类给
$$
 \mathbf Z/p^t\ \lhook\joinrel\longrightarrow\
 H^1_f(\mathbf Q,\operatorname{ad}^0(T_pA)\otimes\mathbf Q_p/\mathbf Z_p),
                                                                    \tag{5}
$$
且其像在 $p$ 严格。

## 3　primitive 伴随定理的量词、原整格与全部 Tamagawa 因子

Diamond–Flach–Guo 已发表的 Theorem 0.1 (=2.15) 是对完整 $L$ 值、$A_f=\operatorname{ad}^0 H_f$ 及 $A_f(1)$ 的 Bloch–Kato 定理。其例外集是 $\ell\mid Nk!$ 或剩余表示限制到 $\mathbf Q(\sqrt{(-1)^{(\ell-1)/2}\ell})$ 后不绝对不可约。这里 $k=2,\ell=p>37,p\nmid N$。原超奇异好惯性在模 $p$ 上给完整非分裂 Cartan $\mathbf F_{p^2}^\times$（两个二级基本角色），全局有交换两轴元。限制到指定二次域等于限制到行列式为平方的子群。该群仍含 Cartan 的指数至多二子群，两上特征仍不同；又因 Cartan 范数满 $\mathbf F_p^\times$，可给一个交换轴元乘 Cartan 元使行列式为平方。因此限制后仍绝对不可约。定理不排 CM 新型。这里调用其 primitive Th.2.15，各坏位取原 Bloch–Kato 有限条件；§3 关于 $\Sigma$ 变形的条件并非此处额外假设，特别不删去 $q\equiv\pm1\bmod p$ 的位。[Diamond–Flach–Guo，Ann. Sci. ÉNS 37 (2004)，印 pp. 665–666 的例外集及 Th.0.1、pp. 708–709 的 (55)–(58) 与 Th.2.15](https://www.numdam.org/article/ASENS_2004_4_37_5_663_0.pdf)。

取 $H=H^1(A)$、$\mathcal B=\operatorname{Sym}^2 H(2)\simeq\operatorname{ad}^0H(1)$；其 Tate 对偶是 $\operatorname{ad}^0H$。这里 $\bigwedge^2H=\mathbf Q(-1)$，迹配对与对称平方在奇素处是整的完美识别；$H^1_{\rm et}(A,\mathbf Z_p)$ 与 $T_p A$ 的伴随以对偶负转置识别，保原整迹零格。权二新型的有理实现由模参数化给 $H_f=H^1(A)$。DFG (58) 可用对应的 Galois 稳定格、Betti 格及选定切向行列式格（同文 pp. 665–666、707–708）。亦可比较他们在 $H_f$ 中取的格：由于剩余绝对不可约，两秩二稳定格必互为标量倍数，End 格相同，短 Fontaine–Laffaille 完全忠实对应也给同一个整 End 格。取迹零及对称平方投影在奇 $p$ 保整。

DFG Th.2.7 给 (55) 的有理消失，故 (56) 的有限 Tate–Shafarevich 群就是离散系数有限 Selmer 群。对 $\mathcal B$ 和其 Tate 对偶，两个离散 $H^0$ 都零：$\operatorname{ad}^0$ 的剩余不变量由绝对不可约仅可能为迹零标量，故为零；带 $(1)$ 者取 $a^2\ne1$ 的标量 Cartan 元，其作用为 $a^2$。逐层给离散消失。

$q\ne p$ 时，(57) 前的局部公式取 $H^1(I_q,T)_{\rm tor}^{G_q}$，$T=\mathcal B_{\mathbf Z_p}$。在有限 $p'$ 惯性作用的核上是 $\operatorname{Hom}_{\rm cont}(-,T)$、无 $\mathbf Z_p$ 挠，商群一阶上同调零，故 Tamagawa 理想是单位；这包括 $q=2,3$ 的 wild 惯性。无穷位因 $p$ 奇亦为单位。在 $p$ 上用好模型的晶体 $D_H=H^1_{\rm cris}(A_{\mathbf F_p}/\mathbf Z_p)$、其好提升的整 Hodge 滤过，并在 $t_{\mathcal B}$ 取对应整商的行列式格。DFG Prop.2.16，特别是 (66)–(67) 后的计算，给这个格下的 $\operatorname{Tam}^{0}_{p}=\mathbf Z_p$。其 Hom 格论证将 $D_1=D_H,D_2=D_H[1]$ 置于短 Fontaine–Laffaille 窗，$p>k+1=3$，无需普通性；取整迹零直和即该命题的 $B_f$ 情形。故按相应 $\mathbf Z_p$ 基计算时，(58) 的分子无因子，分母仅为所求有限 Selmer 群的阶。再用 $L(\mathcal B,0)b(\mathcal B)=c^+(\mathcal B)$，得
$$
 \operatorname{length}_{\mathbf Z_p}H^1_f(\mathbf Q,
 \operatorname{ad}^0(T_pA)\otimes\mathbf Q_p/\mathbf Z_p)
       =v_p\big(L(\mathcal B,0)/c^+(\mathcal B)\big).
                                                                    \tag{6}
$$
右端依刚选 Betti 与 de Rham 格的行列式基取标量。(58) 的 $\Sha$ 本身已用 $\mathcal B$ 的 Tate 对偶，未将它和另一份对偶再乘一次。

## 4　原 CM 微分的 $c^+$ 及 primitive 平方角色

取 $\omega=dx/(2y),\ \eta=x\omega$。好 $p>37$ 时两者给整 de Rham 基：在原点的整参数 $-x/y$，$\omega$ 正则首系一，而 $\eta$ 有二阶极、无留数，减一个整系数的一阶极函数的微分给正则代表；杯积由原点留数得 $\pm1$。因此这对整类给完美格，$\omega$ 生成 Hodge 线。扭 $(2)$ 后 $t_{\mathcal B}$ 为 $\operatorname{Sym}^2D_H$ 除掉 $\omega^2$，以 $\omega\eta,\eta^2$ 为基，取同一有理 Tate de Rham 生成元。

取复曲线同调的共轭正负本原周期 $\gamma_+,\gamma_-$，其生成子格指数 $e=1$ 或 $2$（包含两倍全格，且每一条本征线本原）。令 $u_\pm$ 为对偶 Betti 上同调基，$\Omega_\pm=\int_{\gamma_\pm}\omega,\ H_\pm=\int_{\gamma_\pm}\eta$。则 $\Omega_+$ 实、$\Omega_-$ 纯虚，且
$$D_0=\Omega_+H_- -\Omega_-H_+=\pm e\,2\pi i,\qquad
             |\Omega_+\Omega_-|=e\,\operatorname{area}(\Lambda_D).$$
首式为杯积的周期关系。DFG §2.3 的 $c^+$ 采用 Betti 到 de Rham 再投影的方向，正 Betti 两基为 $u_+^2,u_-^2$ 同乘 Tate 标度 $(2\pi i)^2$。由
$$u_+=(H_-\omega-\Omega_-\eta)/D_0,\qquad
  u_-=(-H_+\omega+\Omega_+\eta)/D_0$$
平方并去掉 $\omega^2$，两列行列式得
$$ c^+(\mathcal B)=(2\pi i)^4\,{-2\Omega_+\Omega_-\over D_0^3}.
                                                                    \tag{7}$$
不同定向只给符号；(7) 与 $\pi\operatorname{area}(\Lambda_D)$ 差有理 $p$ 单位。因此 (6) 中没有未指明的模形式周期或可能带 $p$ 的极化次数。

在此 Tate 归一 $L(\mathcal B,0)=L(\operatorname{Sym}^2 A,2)$。原 CM 诱导与中间一维角色给全 $L$ 值 $L(1,\epsilon_K)L((\bar\psi_D^2)_{\rm prim},2)$。这里须重新插入 R1769 全 $\mathfrak f_D$ 删去而平方角色实际未歧的 Euler 因子。对 $q>3,\ q\mid D$，R1769.(2) 的 $\psi_D$ 驯惯性阶在四次族为四、在六次族为六或三，平方后仍非平凡。因此这些位均没有需要插入的因子。其余只有 $q=2,3$：若 $\mathfrak q\mid\mathfrak f_D$ 而平方角色未歧，记其本原算术值为 $\xi$，理想 $(\xi)=\bar{\mathfrak q}^{\,2}$（完全平方角型，取与平方导子互素的生成元）。令 $Q=N\mathfrak q\le9$。两 CM 域中 $2$、$3$ 均为惰或分歧，故 $\xi=Q\eta_0$，$\eta_0\in\mu_K$。插入因子为 $(1-\eta_0/Q)^{-1}$。$Q-\eta_0\ne0$ 且其绝对范数至多 $100<p^2$，惰 $p$ 整除非零 $K$ 整数将使 $p^2$ 整除其范数，故这些因子都是 $p$ 单位。原 $\psi_D$ 与其平方的本原导子在此允许不同。

用类数公式 $L(1,\epsilon_K)=2\pi/(|\mu_K|\sqrt{|\Delta_K|})$、$\operatorname{area}(\Lambda_D)=\sqrt{|\Delta_K|}|\Omega_D|^2/2$ 及 R1769.(5) 的
$L_{\mathfrak f_D}(\bar\psi_D^2,2)=\Omega_D^2 B_D/f_D^2$，(7) 给 $v_p(L(\mathcal B,0)/c^+)=v_p(B_D)$：$\Omega_D/\bar\Omega_D\in\mu_K$，$|\Delta_K|,|\mu_K|$ 是单位，$p\nmid f_D$。又 $p\nmid RC'$ 且惰，R1769 的整数内容给 $v_p(B_D)=v_p(g_D)$。由 (5)、(6) 证 (1)。

同一个 $D$、所有好惰 $p>37$ 上允许各自变化的整 $j$ 非 CM 曲线与各自深度 $n_p$ 时，遂有 $\prod p^{2n_p}\mid g_D$，联合乘积 $\prod p^{n_p}$ 分别至多为 $\ll R^{3/4}\sqrt{\log(2R)}$ 或 $\ll D_1^{2/3}D_2^{5/6}\sqrt{\log(2R)}$。若额外满足 $t=\min(2M,s-M)=v_p(g_D)>0$（整 $j$ 时即 $2M=v_p(g_D)>0$），(5) 和实际长度还迫整个 primitive Selmer 群为由 (4) 生成的循环群，并在 $p$ 处全体严格；这里只断言这个长度等号分支的循环性，不由 $v_p(g_D)>0$ 单独推出。$p\mid D$ 不在这里使用 DFG 的范围，$s=M$ 时本次严格类也没有正长度。
