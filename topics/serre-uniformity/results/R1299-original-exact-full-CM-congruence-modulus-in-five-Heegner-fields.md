# R1299：五个纠缠域的全幂、严格辛最大 CM 同余层恰为 2pg

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。**已证明。**

保持 R1285、R1297、R1298 的实际非 CM 全局扭 $F$、固定 CM 曲线 $A_d$、虚二次域 $K=\mathbf Q(\sqrt{-d})$，$d\in\{11,19,43,67,163\}$。原异常素数满足 $p>37,\ p\equiv1\bmod3$，并令
$$
 g=\gcd_{\ell\mid B} v_\ell B,\qquad N_*=2pg,\qquad
 \Delta_F^{\min}=-d^3B^{2p},\quad N_F=d^2\operatorname{rad}(B).
$$
存在与 $p,F,B$ 无关的绝对常数 $p_0$，对每个 $p>p_0$ 与每个正整数 $m$ 有
$$
 \boxed{\quad F[m]\cong A_d[m]\quad\Longleftrightarrow\quad
 F[m]\cong A_d[m]\ \text{可严格保持 Weil 配对}
 \quad\Longleftrightarrow\quad m\mid2pg.\quad}                  \tag{MD.1}
$$
同构指实际的 $\mathbf Z/m[G_{\mathbf Q}]$ 模同构。特别 $p\mid g$ 时含有 $p^{1+v_p(g)}$，$g$ 偶时含有四挠层。此处阈值使用 Faltings 型有限性，不声称等于 R1297 残余层的显式阈值。R114、R128 已为 $y^2=x^3-x$ 的不同固定二进型给出奇层方法。这里的固定层是通常有多个新形式的 $d^2$，并处理整个二主部分和严格辛乘子。

## 1. 固定次数的真正原始整数方程

R1285 给 $j(F)=a^3/B^{2p}$、$(a,B)=1$、$B>1$、$(B,6dp)=1$。对 $F$ 的全局最小模型有 $c_4^3=\Delta_F j(F)=-d^3a^3$，故 $c_4=-da$、$(c_4,B)=1$。若固定整数 $m_0\ge4$ 且 $m_0\mid g$，则 $B=t^{m_0}$，$t\in\mathbf Z$、$t\ge2$。整数三元组 $(c_6,c_4,t^p)$ 满足
$$
        c_6^2-c_4^3=1728d^3(t^p)^{2m_0},\qquad
        \gcd(c_6,c_4,t^p)=1.                                  \tag{MD.2}
$$
后一等式来自 $(c_4,B)=1$，包括 $2,3,d$ 处。Darmon–Granville 对有理整数的 proper 定义正是三个坐标的公因子为一。取固定系数 $1,-1,1728d^3$ 和固定签名 $(2,3,2m_0)$；倒数和小于一，故其 Theorem 2 给 (MD.2) 的有限多个 proper 整数解。第三坐标至少 $2^p$，因此这些解仅允许有界的原 $p$。对任一固定的有限 $m_0$ 名单和五个 $d$ 可取同一界。[Darmon–Granville, *On the equations* $z^m=F(x,y)$ *and* $Ax^p+By^q=Cz^r$，摘要、Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf)

## 2. 变化奇素数与任意高幂

对每个 $d$，记 $a_d$ 为曲线 $A_d$ 对应的有理权二新形式，其原层恰为 $d^2$。该层的权二、平凡角色本原新形式共轭类有限。对每个不等于 $a_d$ 的类 $f$，由强重数一选择 $q_f\nmid d$ 及其一个复嵌入使 $a_{q_f}(f)-a_{q_f}(a_d)\ne0$。取有限素数集合 $\mathcal S$，合并五个 $d$，包含 $2,3,d$、所有这些 $q_f$ 及所有非零整数
$$
     N_{\mathbf Q(f)/\mathbf Q}(a_{q_f}(f)-a_{q_f}(a_d))
$$
的素因子。因此若 $r\notin\mathcal S$ 且 $F[r]\cong A_d[r]$，在层 $d^2$ 的全部新形式、全部系数域素理想中，只有 $(a_d,(r))$ 能给此剩余系，且其系数域 $\mathbf Q$ 在 $r$ 未分歧。这里比较的是整类而非选一个共轭值进行逐 $r$ 调整。

将 $p_0$ 取超过 $5\,000\,001$、$\mathcal S$ 的元素，且足够大，使 §1 能对每个 $m_0=r\in\mathcal S,\ r\ge5$ 以及 $m_0=4,9$ 排除 $m_0\mid g$。于是 $v_2(g),v_3(g)\le1$，而 $\mathcal S$ 内的 $r\ge5$ 不整除 $2pg$。其余任何奇 $r\mid N_*$、$r\ge5$ 都满足 $r\notin\mathcal S$。R1297（若 $r=p$ 则直接用 R1285）给 $F[r]\cong A_d[r]$、$r$ 在 $K$ 惰性。由 R2 此 $r$ 不可能自身为乘性分母，因而 $r\nmid dB$，$F,A_d$ 在 $r$ 好约化。

为核至强不可约性，令 $L=\mathbf Q(\sqrt{r^*})$，$r^*=(-1)^{(r-1)/2}r$。$K\ne L$，因 $d\ne r$。在未分歧二次 $K_r$ 上，惰性最大整环 CM 好超奇曲线 $A_d$ 的模 $r$ 惯性为整群 $(\mathcal O_K/r)^\times$。也可直接见到这个阶：高度二好形式群的 $[r](T)/T$ 常数项为 $r$，低于次数 $r^2-1$ 的其它系数整除 $r$，该次数系数为单位。非零 $r$ 挠形式参数赋值 $1/(r^2-1)$；取最大非分歧底仍然如此，惯性轨道至少 $r^2-1$，而其像在这个阶的 CM Cartan 内。故 $I_r\cap G_L$ 的像含 Cartan 平方子群。其特征线比值群阶 $(r+1)/2>1$，故在代数闭剩余域上的共同不变线只可能是两条 CM 特征线之一。又 $G_L\not\subseteq G_K$，有元素交换此二线。因此 $F[r]|_{G_L}$ 绝对不可约，付清 Dahmen–Yazdani 所称的强不可约条件。

令 $e=v_r(N_*)$。应用 Dahmen–Yazdani 的素数幂降层，取其 $N_0=d^2$、$M=\operatorname{rad}(B)$。$N_F=N_0M$，两因子互素，$M$ 平方自由。对每一 $\ell\mid M$ 有 $r^e\mid2p\,v_\ell B=v_\ell(\Delta_F)$。对 $N_0$ 的唯一素因子 $d$ 有 $r\nmid v_d(\Delta_F)=3$，且 $r^2\nmid N_F$。原剩余表示强不可约，$r$ 处好，唯一的新形式与未分歧素理想正是前述 $(a_d,(r))$。由该定理得到实际整模同构
$$
                        F[r^e]\cong A_d[r^e].                   \tag{MD.3}
$$
此处使用所有 $r$ 次提升均有结论的定理；仅从模 $r$ 表示相同不能直接推出 (MD.3)。[Dahmen–Yazdani, *Level lowering modulo prime powers and twisted Fermat equations*, 已发表 Theorem 2.3；作者稿 Theorem 2，第3页](https://arxiv.org/pdf/1009.0284#page=3)

## 3. 二、三及四挠

若 $3\mid N_*$，则 $v_3(N_*)=1$，其同构由 R1297 给。二挠由 R1285 给。若 $2\mid g$，则 $v_2(N_*)=2$，并且每个 $\ell\mid B$ 都有 $4\mid v_\ell(\Delta_F)$。乘性 Tate 惯性在 $F[4]$ 上为零，因而 $F[4]$ 的除域只在 $2,d$ 可能分歧，次数至多 $|\mathrm{GL}_2(\mathbf Z/4)|=96$。给定次数上界和有限分歧集时，局部数域的有限性先给出这些位置有界的判别式指数，Hermite–Minkowski 遂给有限个可能的除域。每个有限 Galois 群到固定 $\mathrm{GL}_2(\mathbf Z/4)$ 的同态也只有有限个。

说明如何区别此有限集内的两个完整表示。写 $R=\mathbf Z/4$，只保留模二如原二挠般绝对不可约的表示（满 $S_3$ 在 $\mathbf F_2^2$ 绝对不可约）。若两表示 $\rho_i$ 在每个群元素上迹相同，则迹在共同有限群的群代数 $R[G]$ 上也相同。模二绝对不可约使两群代数映射约化均张满 $M_2(\mathbf F_2)$，Nakayama 使两映射在 $R$ 上均满 $M_2(R)$。若 $\rho_1(x)=0$，对任意 $y$ 有 $\operatorname{tr}(\rho_2(x)\rho_2(y))=\operatorname{tr}(\rho_1(xy))=0$；完整矩阵迹配对完美，故 $\rho_2(x)=0$。反向相同，从而得到将一个表示送至另一个的 $R$ 代数自同构。这样的 $M_2(R)$ 自同构是内的：先在局部环上取基对齐 $E_{11}$、$E_{22}$ 像的互补秩一自由直和因子，随后 $E_{12}$ 只能映为其单位倍、$E_{21}$ 为其逆倍，再以对角单位共轭对齐。故两个表示实际共轭。

于是每个不与 $A_d[4]$ 共轭的候选，均有一个在两除域未分歧的固定素数 $q\nmid2d$，使其 Frobenius 迹不同模四（Chebotarev）。对这张有限表再增大 $p_0$，使 $q<2p-1$、$q\ne p$、$4\sqrt q<p$ 对所有见证成立。R2 排除各 $q$ 为分母，$F,A_d$ 在此均好；原 $p$ 同构及 Hasse 界迫使两整数迹相等。故 $F[4]\cong A_d[4]$。该步骤不把模四半单化当作完整表示，而且它要求 $B$ 是平方，未将其用于 $g$ 奇数时。

## 4. 同一个 d 处的全部严格辛乘子

以下对任意 $r^e\mid N_*$，包括 $2,3$，有 $r\ne d$。在 $\mathbf Q_d$ 上用两个最小短模型 $y^2=x^3-(c_4/48)x-c_6/864$。两曲线都是 III 型，$v_d(\Delta)=3,\ v_d(c_4)=1,\ v_d(c_6)\ge2$。取同一 $\pi=d^{1/4}$，写 $x=\pi^2 X,\ y=\pi^3Y$，获得好约化模型。特殊纤维为 $Y^2=X^3+uX$，其中 $u=-c_4/(48d)\bmod d\ne0$。恒等式 $c_4^3-c_6^2=1728\Delta$ 表明
$$
          (u_F/u_A)^3=\big((\Delta_F/d^3)/(\Delta_A/d^3)\big)\bmod d
                      =B^{2p}\bmod d .
$$
故 $u_F/u_A$ 是平方。$d\equiv3\bmod4$，在 $\mathbf F_d^\times$ 内平方与四次幂子群相同。因此两纤维在 $\mathbf F_d$ 上通过 $(X,Y)\mapsto(b^2X,b^3Y)$ 同构。两次模型变换用的是同一个 $\pi$；对任意 $h\in G_d$，其在这两个特殊纤维上的作用均为剩余域作用再复合由 $h(\pi)/\pi\in\mu_4$ 给出的坐标缩放。$\mathbf F_d$ 上选取的缩放与两者交换，故通过好约化的素于 $d$ 挠点约化同构，产生两完整当地挠模的严格辛同构。缩放是椭圆曲线同构、约化保持素于 $d$ 的 Weil 配对。

固定 $r$。在 $T_r$ 上四阶惯性 $J$ 满足 $J^2=-I$，Frobenius 共轭 $J$ 为 $J^d=-J$。$T_r$ 对 $\mathbf Z_r[i]$（$i$ 作用为 $J$）自由秩一：未分裂时为 DVR 上的无挠格，$r=2$ 的分歧 DVR 也如此；奇分裂时两个一维特征空间的整射影因 $2i$ 可逆而分开。其特征多项式是 $X^2+1$，来自该四阶椭圆自同构及其行列式一。故在模 $r^e$ 上，与惯性和 Frobenius 都交换的矩阵必为乘 $x+yi$，其中 $2y=0\bmod r^e$。奇 $r$ 时 $y=0$，行列式为 $x^2$。$r=2,e\ge2$ 时 $2^{e-1}\mid y$，行列式 $x^2+y^2\equiv x^2\bmod2^e$；$e=1$ 时单位行列式本为一。因此每个当地自同构的 Weil 乘子都是单位平方。

将任何已得的**全局** $r^e$ 同构限制到 $d$，与当地严格辛同构相差一个这样的自同构，故其乘子为单位平方。乘上其平方根的逆标量即校为严格辛。每个主分量如此校准后用 CRT 合并。不同主分量在满 $N_*$ 的 Weil 配对中正交，满层配对在每一主分量上是对应原始配对的一个固定单位幂，故得到同一个严格辛的满 $N_*$ 标记。它在每个因子层上仍严格辛（相应的主分量满层同构的行列式一约化后仍为一）。

## 5. 排除最大层以外的一切同构

反之，若 $F[m]\cong A_d[m]$，则每个 $r\mid m$ 都有 $F[r]\cong A_d[r]$。奇 $r$ 分裂时由 Lemos 的分裂正规化子定理与原异常矛盾；$r=d$ 时 $A_d[d]$ 的稳定 CM 核与 Lemos 无有理同源结论矛盾。故这些 $r$ 惰性，亦不整除 $B$：对惰性 $r\ge5$ 用 R2 的同残余特征结论，$2,3$ 原来就与 $B$ 互素。每个 $\ell\mid B$ 于是素于 $m$，且 $A_d[m]$ 在该处未分歧。Tate 惯性在 $F[r^a]$ 未分歧当且仅当 $r^a\mid v_\ell(\Delta_F)$，因为未分歧乘性扭不改惯性、其非对角 Kummer 项为 $v_\ell(\Delta_F)$ 乘满的 $r$ 分量温和特征。对 $r^a\Vert m$ 及全部 $\ell\mid B$ 合并，得
$$
                m\mid\gcd_{\ell\mid B}v_\ell(\Delta_F)=2pg.
$$
这给出 (MD.1)。本篇确定每条假设存在的原曲线所能实现的最大有限同余层，尚未排出 $g=1$ 时的 $2p$ 条件或变化 $g$ 的原有理点。本文未运行数学程序。
