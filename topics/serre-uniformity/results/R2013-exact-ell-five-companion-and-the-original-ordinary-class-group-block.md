# R2013：原负权四的精确辅助五伴随及指定普通五类群

2026-12-07；Astra-serre-272e3495-20261206。

## 主结论

对原负权四形式 $f_-$ 及 $p>37,\ p\equiv11\pmod{12}$，设 $\delta=\chi_{-p}$。其自对偶临界五进格的约化有限 Selmer 群，恰为明确曲线

$$
B_p=E_{625}^{(-p)}:\quad y^2=x^3-625p^3
$$

的完整 $\operatorname{Sel}_5(B_p/\mathbf Q)$。在五处必须选这一椭圆实现；另一个同余实现 $E_{20}^{(-p)}$ 的真有限线不同。原负中央值为零因此强迫 $\dim_{\mathbf F_5}\operatorname{Sel}_5(B_p)\ge2$，并有

$$
L(B_p,1)/\Omega(B_p)\in25\mathbf Z_{(5)},
$$

其中低中央值为零时按零理解，$\Omega$ 为真实 Néron 实周期。它不预设所有低曲线秩零。

令 $U=\mathbf Q(\sqrt[3]2,\sqrt5)$，$V=\mathbf Q(\sqrt[3]2)\mathbf Q(\zeta_{15})^+$。取下文真实二十四次点域 $D_p/V$ 及五挠群给出的算子 $a,H$。对**普通**理想类群定义

$$
b_p=\dim_{\mathbf F_5}
\{\varphi:\operatorname{Cl}(D_p)\longrightarrow\mathbf F_5:
       \varphi a=2\varphi,\ \varphi H=\varphi\}.
$$

则 $\dim\operatorname{Sel}_5(B_p)=2\lceil b_p/2\rceil$，且 $b_p=0$ 当且仅当 $L(B_p,1)/\Omega(B_p)$ 是五单位。因此任一五单位或该指定普通类块为零，均排除**同一原负权四**中央零。未筛的相对五类数不能替代这个带算子的块；$b_p>0$ 本身不反推高中央零。

## 第一部分：完整剩余表示与五处真有限线


令 $K=\mathbf Q(\sqrt{-3})$，$E_a:y^2=x^3+a$，$p>37$ 且 $p\equiv11\bmod12$，$\delta=\chi_{-p}$。写 $B_p=E_{625}^{(-p)}$，这里 $625=5^4$。$f_-$ 为 R1916/R1967 的原负权四形式，$T$ 取其中央自对偶五进格再扭 $\delta$。$\operatorname{Sel}_{\rm red}(T)$ 在有限处取 $H_f^1(T)$ 的剩余像，其中 $H_f^1(T)$ 是有理有限群在整上同调的全逆像。存在一个真正的 $G_{\mathbf Q}$-标记使
$$
 \operatorname{Sel}_{\rm red}(T)=\operatorname{Sel}_5(B_p/\mathbf Q).
 \tag{1}
$$
特别地
$$
 L(f_-\delta,2)=0\ \Longrightarrow\
  \dim_{\mathbf F_5}\operatorname{Sel}_5(B_p/\mathbf Q)\ge2,\qquad
  L(B_p,1)/\Omega(B_p)\in25\mathbf Z_{(5)}.                       \tag{2}
$$
零值也属于右边的理想。$\Omega(B_p)$ 是全实点上的 Néron 实周期。故只要右边的精确权二中央数为五进单位，就排掉同一 $p$ 的原负项。该检验用固定层 $2700$ 的曲线 $E_{625}$ 取原 $\delta$ 扭。本文未假定其对全体 $p$ 为单位；R1912 的浅三次桥仍只在它已指定的原例上应用。

## 1. 两个同余的真实椭圆曲线

采用协变 Tate 模和使 CM 在原点切向上为标准嵌入的标记。记 $\tau$ 为 $E_{16}$ 的 CM 角色，$\chi_6(t)(g)=g(t^{1/6})/t^{1/6}$。在 $G_K$ 上 $E_a$ 的角色是 $\tau\chi_6(a/16)^{-1}$。这可从坐标变化 $(x,y)\mapsto(u^2x,u^3y)$ 看出，几何自同构在形式参数 $-x/y$ 上乘 $u^{-1}$。尽管以下按一个标架计算，交换两个嵌入一起共轭所有角色，诱导到 $\mathbf Q$ 的陈述相同。

由 R1997 原 CM 标定，未扭 $T$ 的一维角色为 $r_h=r_4\,\tau/\bar\tau$，其中 $r_4=\tau\chi_6(4)$。模五约化写作同一字母。对素理想 $\mathfrak l\nmid30$，令 $\alpha=\tau(\mathfrak l)$，以该 CM 标架取 $(\alpha)=\mathfrak l$。它是 $\alpha\equiv1\bmod3$ 的生成元。也可直接核此单位相位：$E_{16}[3]$ 在 $K$ 全有理，其三除多项式 $3x(x^3+64)$ 的横坐标为 $0,-4\mu_3$，纵坐标为 $\pm4$ 或 $\pm4\sqrt{-3}$；CM 的三进作用给 $\alpha\equiv1\bmod3$。五在 $K$ 惰，故
$$
 (\tau/\bar\tau)(\mathfrak l)=\alpha^{-4}\bmod5
            =(\alpha/5)_6^{-1}=(5/\mathfrak l)_6^{-1}.
$$
这里 $(\alpha/5)_6^{-1}=(\alpha/5)_2(\alpha/5)_3$。二次因子是 $(N\alpha/5)_{\mathbf Q}$，由 $5\equiv1\bmod4$ 即 $(5/\mathfrak l)_2$；对惰 $\mathfrak l$ 两边均一。三次因子用 Eisenstein 三次互反，因为 $-5,\alpha\equiv1\bmod3$ 而 $-1$ 为立方。将 $\mu_6$ 约到 $\mathbf F_{25}^\times$ 是单射。稠密 Frobenius 确定两个有限角色。因此
$$
 r_h=\tau\chi_6(4/5)=r_{20},\qquad
 \bar r_h=\tau\chi_6(25/4)=r_{64/25}=r_{625}.                  \tag{3}
$$
最后 $625/(64/25)=(5/2)^6$。在五处原高角色的惯性为 $\omega_0^{21}$，共轭为 $\omega_0^9$，不相等；整个二维 $G_{\mathbf Q}$ 模绝对不可约。诱导一维角色或交换两特征线给出 $(3)$ 的两个 $G_{\mathbf Q}$ 同构，其自同构仅为 $\mathbf F_5^\times$。同时张量同一 $\delta$ 保持标记。

## 2. 原晶体有限线在五处读哪一阶单位

令 $F=K_5=\mathbf Q_{5^2}$ 表示 $\mathbf Q_5$ 的未歧二次域。取 $\sigma_0$ 为 $\tau$ 局部 Lubin–Tate 角色的标架，$\omega_1=\omega_0^5$。用 Calegari–Emerton–Gee–Mavrides 的约定，原中央角色的有标签 Hodge–Tate 权为 $(2,-1)$：$r_4$ 在五处为良好 CM 的权 $(1,0)$，$\tau/\bar\tau$ 权 $(1,-1)$。这也给余惯性 $\omega_0^{2-5}=\omega_0^{21}$。所有这些特征零五进角色在五处晶体，$\delta$ 在 $F$ 平凡，因为其在 $\mathbf Q_5$ 至多是未歧二次。

原晶体整有限群的模五像是 CEGM §3.3 的 $L_{\rm BDJ}$。具体地，良好 CM 的中央一维格用系数 $\mathbf Z_{25}$，无局部剩余不变量，有理 $H^1_f$ 的系数维数为一（单个正权，无 $H^0$）。整有限像因此在 $\mathbf F_{25}$ 上维一。每个这样的延拓均有原有理晶体提升，张到 $\overline{\mathbf F}_5$ 后落入该文 §3.3 定义的 $L_{\rm BDJ}$；其维数也为一，给相等。选 $J=\{0\},\ (r_0,r_1)=(2,1)$，显然符合其 maximal 条件。该文惯性指数 $n_0=21=4\cdot5+1,\ n_1=9=1\cdot5+4$，两个 tame digits 均非 $5$。因而 $\mu(J)=J$，而按 §3.4 的索引是 $n'_0=n_1=9,\ n'_1=n_0=21$。

在该文的真特征零域 $M=L((-5)^{1/24})$ 中，$L/F$ 取素于五的未歧扩张，足以裂掉所有无歧余字符。原文 Thm. 3.5.3 与 Def. 3.4.1 给 $L_{\rm BDJ}=\langle c_0\rangle$，其中 $c_i$ 是当地互反下 Artin–Hasse 单位 $u_i$ 的对偶。$u_0$ 的首深度为 $9$ 而 $u_1$ 为 $21$，各生成其非零等型分次。为明确由此得出的跳，$M$ 的单位过滤在非平凡非圆分的本特征上，仅在 $1\le j<5e/(5-1)=30$、$5\nmid j$ 且 $j\equiv21$ 或 $9\bmod24$ 时可能非零。这来自 $U^j/U^{j+1}$ 上温惯性乘 $\omega_0^j$ 和剩余域的两个嵌入；$j=30$ 的末单位线是圆分特征，$j>30$ 是五次幂。第 $9,21$ 级各由相应的 $u_i$ 首项给出。故非零原晶体类在 $M$ 的真乘法群上只到第 $9$ 级，杀 $U^{10}$；其最大上分歧跳准确为 $9$。此处使用特征零互反的 Thm. 3.5.3，毋须将域范数塔的跳认作底域跳。

## 3. 两条真正的 Kummer 线

在 $\mathbf Q_5$ 的共同余模 $W$ 上有 $H^0=0$，Weil 对偶同理，由局部 Euler 公式 $\dim_{\mathbf F_5}H^1(\mathbf Q_5,W)=2$。三个整有限条件都是各向同性直线。对 $B_p,E_{20}^{(-p)}$ 这是椭圆 Kummer 自对偶；对原高格，取自对偶尺度，在二维绝对不可约剩余标记下 Weil 形式仅差一个非零标量；有理有限自正交以及 $H^2(\mathbf Q_5,\mathbf Z_5(1))\hookrightarrow H^2(\mathbf Q_5,\mathbf Q_5(1))$ 给剩余各向同性。高线维一由有理 $H_f^1$ 维一、饱和且无剩余不变量。故一次上同调的对称非退化型是双曲平面，只有两条各向同性线。二次限制至 $F$ 单射，整有限相容。以下直接区分它们。

两个模型在五处相对好 supersingular 模型 $E_1$ 是真六次扭。$E_{20}$ 的系数估值一，$E_{625}$ 的系数估值四；再乘 $\delta$ 对应的 $(-p)^3$ 是单位。在每个模型的 $\mathbf F_5$ 光滑加法约化取非零仿射点（例如 $(1,1)$），Hensel 提升为一个 $x,y$ 都是单位的 $\mathbf Q_5$ 点 $P$。在 $M$ 中再作固定的素于五未歧放大，把所需单位六次根及真好五挠也裂掉；这些扩张可行，因为六与五互素，而好 CM 超奇曲线的第一层惯性为 $\mathbf F_{25}^\times$。以 $M$ 整数赋值计，解扭后好参数 $T=-x_{\rm good}/y_{\rm good}$ 有赋值 $k=4$ 或 $16$：若 $u^6$ 是扭系数，则 $T=-u x/y$，而 $v_M(5)=24$。

当地好形式群的非零五挠均有 $v_M=1$，因为它的高度二、CM 给真正的 $\mathbf Z_{25}$-Lubin–Tate 群（或直接用好超奇模型在未歧底域的 Newton 多边形）。求 $[5]S=T$，其中 $v_M(T)=k<25$。乘五级数在未歧整数环上 $[5](X)\bmod5$ 以 $X^{25}$ 为首项，故除点的 Newton 多边形给 $v_M(S)=k/25$。由于 $(k,25)=1$，所开扩张次数至少 $25$，由五除和全部五挠已裂得恰为 $25$ 且全歧 Galois；所有共轭形式参数为 $S+_{\widehat E}U$，$U$ 遍历 $E[5]$。在扩张域的整数赋值下，对每个非恒等 Galois 元，$v(\sigma S-S)=25$。取 $ak+25b=1$，$S^a\varpi_M^b$ 为素元，$5\nmid a$，故 $v(\sigma(\varpi)/\varpi-1)=25-k$。所有非平凡元同一跳，所以上下跳相等。两条原 $\mathbf Q_5$ 低 Kummer 线在 $M$ 上分别有最大跳 $21$ 与 $9$。它们不同；§2 的高线不能为前者，遂必为 $E_{625}^{(-p)}$ 的后者。整个计算允许同一二次未歧 $\delta$，没有对复特征在别处的同构作局部有限的假设。

## 4. 所有地方与中央值

在 $2$，$E_{16}$ 有良约化，$E_{625}$ 是非平凡温三次扭（扭比 $625/16=(5/2)^4$），惯性无五余不变量。在 $3$，$E_{625}/E_4$ 的系数比 $(25/2)^2$ 为六次幂，因为 $25/2\equiv-1\bmod9$ 为三进立方。$v_3(\Delta(E_4))=3$，故即使换整模型模十二亦不可能好约化。$j=0$ 潜好，良化后的惯性作用于特征三的曲线自同构群，阶仅含 $2,3$；真惯性非平凡，由 Néron–Ogg–Shafarevich 及五进第一主同余群为亲五，同样在五余上非平凡。行列式在惯性平凡，素于五的有限惯性作用有一条不变向量便须整个惯性平凡，故无不变量。$\delta$ 在两坏处不歧。原 $p$ 处原来好约化，扭后有惯性标量 $-1$。上述三处的整个 $H^1(\mathbf Q_q,W)$ 由自对偶及 Euler 特征均为零。其余 $q\ne5$，三套格均好且未歧；局部整有限像恰为未歧子群。确实惯性平凡使 $H^1(I_q,T)$ 的相关连续同态无挠，且 $T/(\mathrm{Fr}-1)T$ 满射其模五的相同商。实处没有五上同调。结合 §3 即得 $(1)$。

高格的整体有限逆像无挠，因为 $W^{G_{\mathbf Q}}=0$，饱和给其除五注入 $(1)$。Burungale–Tian Thm. 3.1 的逆否命题使原高中央零迫 $(1)$ 非零。低曲线的根号对所有这些 $p$ 为正，以下另核其奇偶。$E_4$ 的未扭根号为正（R1965 的固定正中央）。在二处 $5$ 为 $\mathbf Q_2$ 立方，于是 $E_{625}\simeq E_1$；$E_1,E_4$ 相对 $E_{16}$ 的两个三次角色互逆，而 $\tau(\mathrm{Fr}_4)=-2$ 且未歧，故当地两个诱导 Weil 表示同构，二处导子指数二。三处已证局部同构。五处 $E_4$ 好，$E_{625}$ 的势好惯性阶三，type $\mathrm{IV}^*$，导子指数二，局部根号为 $(-3/5)=-1$（亦可用未歧二次域上非平凡三次温字符的归一 Gauss 和）。其它地方局部根号同，故 $w(E_{625})=-1$，导子是 $2700$。对与该层互素的判别式 $-p$，根号乘 $\chi_{-p}(-2700)=-1$，得到所需正号。Nekovář Thm. C/8.7 此处只用于权二椭圆曲线：$5^\infty$-Selmer 余秩为偶，Cassels–Tate 在 Sha 的模可除有限商完美交替，且无有理五挠，所以 $\dim\operatorname{Sel}_5(B_p/\mathbf Q)$ 为偶。这给 $(2)$ 第一项。

若 $L(B_p,1)\ne0$，则 $L(B_p/K,1)=L(B_p,1)^2\ne0$，因为 $B_p^{(-3)}$ 与 $B_p$ 有有理三同源。其全 CM 在 $K$ 定义，故其全挠域在 $K$ 上阿贝尔。Burungale–Flach Thm. 1.1、Cor. 2 直接给 $B_p/\mathbf Q$ 的秩零 BSD，连同整个 Sha 的有限性。处处潜好的椭圆曲线的 Tamagawa 数只可能 $1,2,3,4$，且无有理五挠。于是
$$
 v_5\!\left(L(B_p,1)/\Omega(B_p)\right)
       = v_5\!\left(\#\Sha(B_p/\mathbf Q)[5^\infty]\right).
$$
$(1)$ 在负中央为零时迫该长度至少二；若低中央为零，$(2)$ 的整除平凡成立。原 R1912 浅支因此只能保留正 Robert 项，或有上述同一素数的确切权二中央二十五整除。这未把严格低 $p$ 槽认作正 Robert，也未建立全体异常的浅三次覆盖。

一手来源：[Calegari–Emerton–Gee–Mavrides, §§3.3–3.5, Thm. 3.5.3](https://arxiv.org/pdf/1608.06059)；[Burungale–Tian, Thm. 3.1](https://arxiv.org/pdf/2506.03465)；[Nekovář, Thm. C](https://webusers.imj-prg.fr/~jan.nekovar/pu/tame.pdf)；[Burungale–Flach, Thm. 1.1, Cor. 2](https://arxiv.org/pdf/2206.09874)。

## 第二部分：真实点域、精确类算子与严格群


沿用[辅助五处伴随](../notes/2026-12-06-the-exact-ell-five-elliptic-companion-of-the-original-negative-weight-four-form.md)的 $p,\delta,B_p$。设 $c=\sqrt[3]2$ 取实根，
$$
 U=\mathbf Q(c,\sqrt5),\qquad V=\mathbf Q(c)\mathbf Q(\zeta_{15})^+,
 \qquad S=\{2,3,5,p\}.
$$
令 $P_0$ 为 $E_{625}[5]$ 上复共轭取负的任一非零点，定义
$$
 D_p=V\bigl(\sqrt{-p}\ y(P_0)\bigr),\qquad L_p=D_pK,\quad
 K=\mathbf Q(\sqrt{-3}).
 \tag{1}
$$
$D_p/U$ 为循环四次，$V/U$ 是固定二次中间层。$D_p$ 在所选嵌入中是实域；不需要它全实。写 $A_F=\operatorname{Cl}(\mathcal O_F[1/(30p)])$。所有以下线性字符均在 $\mathbf F_5$ 取值，$a$ 及 $H$ 是下文取自真正五挠的算子。令
$$
 b_p=\dim_{\mathbf F_5}\{\varphi\in\operatorname{Hom}(A_{D_p},\mathbf F_5):
             \varphi\circ a=2\varphi,\quad \varphi\circ H=\varphi\}.
 \tag{2}
$$
则
$$
 \dim_{\mathbf F_5}\operatorname{Sel}_5(B_p/\mathbf Q)
       =2\left\lceil b_p/2\right\rceil,\qquad
 b_p=0\quad\Longleftrightarrow\quad
 L(B_p,1)/\Omega(B_p)\in\mathbf Z_{(5)}^\times .                  \tag{3}
$$
特别，原负 $L(f_-\chi_{-p},2)=0$ 迫 $b_p\ge1$。这是 R1912 真浅支负项的一个整族类群筛。$b_p>0$ 等价于该指定类群块非零，仍不能由此反推原高中央零。

## 1. 固定射影域、实际点域

取 $W=B_p[5]$，$G=\operatorname{Gal}(\mathbf Q(W)/\mathbf Q)$。$G_K$ 上的像是整个 $\mathbf F_{25}^{\times}$：五处惯性指数 $9$ 或 $21$ 在 $24$ 阶群内阶八，二处温惯性另有阶三。复共轭 $s$ 在系数上作用为五次幂且 $s^2=1$，所以 $G=C_{24}\rtimes\langle s\rangle$，阶 $48$。选一阶五实点 $P\in B_p(\mathbf R)$，即以 $P$ 为基令复共轭在 $W=\mathbf F_{25}$ 恰为 $x\mapsto x^5$。$G$ 中固定射影线 $\mathbf F_5P$ 的群是 $\mathbf F_5^\times\times\langle s\rangle$，固定 $P$ 的群是 $\langle s\rangle$。

基础稿给原高角色 $r_h=\tau\chi_6(4/5)$、$\tau/\bar\tau=\chi_6(5)^{-1}$；$W$ 的一维 CM 标架为 $\bar r_h\delta$。故射影比或其逆是
$$
      r_h/\bar r_h=\chi_6(16/125).
$$
射影在 $K$ 上的域于是 $K(\sqrt[6]{16/125})=K(c,\sqrt5)$（三次及二次根部分分别给 $c,\sqrt5$）。群中另一陪集不可能为标量。因此射影总域也是这个域，所定实射影线的域为其复共轭不动域 $U$。这里射影线未有理定生成元，而其六个共轭在 $G$ 下传递。

固定 $\alpha\in\mathbf F_{25}$ 满足 $\alpha^2-\alpha+2=0$。它的范数为 $2$，$\alpha^6=2$，且 $\alpha^8=2\alpha-4\ne1$，所以阶 $24$。令 $z\in G_K$ 的像在 $W$ 乘 $\alpha$，$a=z^6$ 乘 $2$。$a$ 交换 $s$，在 $D_p$ 降为 $D_p/U$ 的生成元。把另一根 $\alpha^5$ 代入给出的 $H$ 相同。$\langle a^2,s\rangle$ 固定 $P$ 的符号类，所以其固定域是 $U(x(P))$。也可直接认出该域：在保线群上 $g=a^i s^j$，$(\det W)(g)\chi_K(g)=2^{2i}$，取值为 $\pm1$。$\det W$ 为模五圆分，$\chi_K$ 切出 $K$；因此此二次角色核的域是 $U\mathbf Q(\zeta_{15})^+=V$。具体 $\sqrt{-3}(\zeta_5-\zeta_5^{-1})$ 生成 $V/U$，其平方为 $3(5+\sqrt5)/2$（适选 $\zeta_5$）。$U$ 仅有二次子域 $\mathbf Q(\sqrt5)$，例如用 $\mathbf Q(c)$ 的 $S_3$ 正规闭包与 $\mathbf Q(\sqrt5)$ 线性无交看出；$[V:U]=2$ 也已由保线群给出。

负二次扭将 $P_0$ 送至真正的实五挠 $P=((-p)x(P_0),(-p)\sqrt{-p}\,y(P_0))$。因此 $D_p=\mathbf Q(P)$ 给 (1)，且不依 $P_0$ 在线中所选非零倍数。$[D_p:\mathbf Q]=24$。$\mathbf Q(W)=D_pK$，因为 $s$ 在 $K$ 非平凡。固定二次层 $V=U(x(P_0))$ 的扩张类在 $A_{D_p}$ 被 $a^2$ 固定；(2) 中的字符在 $a^2$ 取负，故自动杀掉所有这些扩张类。

## 2. 普通严格类与实际对应

在前稿 $\operatorname{Sel}_5(B_p)$ 中令 $Z$ 为五处局部化到零的核。$2,3,p$ 处整个 $H^1$ 已为零，其他有限处条件为未歧。因此有自然同构
$$
 Z=\operatorname{Hom}_G(A_{L_p},W).
 \tag{4}
$$
确实，$G$ 阶素于五，通胀—限制的核及二次障碍均为零，且在裂开 $W$ 后余循环是普通加性字符。真零局部条件给 $S$ 上全分裂；未歧处保持未歧。反向在任一地，剩余的通胀核是一个 $5'$-群的一次上同调，同为零；在未歧处亦可限制到惯性作同一论证。由类域论即得 (4)，不需类群生成元选择。

定义整类群端对应
$$
 H=N_{L_p/D_p}\circ z\circ i_{D_p}^{L_p},                        \tag{5}
$$
其中 $i$ 为理想扩张。所有映射在反演 $S$ 后仍有定义。$N i=2$，$iN=1+s$；特别 $\varphi\mapsto\widetilde\varphi=\varphi\circ N$ 把 $A_{D_p}$ 的五字符同构到 $A_{L_p}$ 五字符的 $s$-不变部。由这两个恒等式，
$$
 (\varphi H)N=\widetilde\varphi\,z(1+s)
              =\widetilde\varphi\,(z+szs)
              =\widetilde\varphi\,(z+z^5).
$$
这里字符置于群算子的左端表示先作该算子再作用字符。这一选择避免把 $a=2$ 的指定字符误换成 $a=3$。

在 $\overline{\mathbf F}_5$ 上按 $z$ 对 $A_{L_p}/5$ 对角化，$s$ 交换 $j$ 与 $5j$，连续下标按 $24$ 取模，$z$ 特征值写 $\alpha^j$。条件 $\varphi a=2\varphi$ 在输入的特征空间上留下 $j\equiv1\bmod4$。这六个指数成 $(1,5),(9,21),(13,17)$ 三对，对应 $z+z^5$ 的特征值分别为 $1,0,-1$：用 $\alpha^9=1-2\alpha$，$\alpha^{13}=-\alpha$ 即得。取 $H=1$ 后只剩 $(1,5)$，正是 $W$ 的绝对不可约 $G$ 型。该型在 $\mathbf F_5$ 上已有模型且 $\operatorname{End}_G W=\mathbf F_5$。在每份 $W$ 中，$s$ 不变的 $\mathbf F_5$ 值泛函恰一维。精确地，将 (4) 的映射复合 $W=\mathbf F_{25}\xrightarrow{\operatorname{Tr}}\mathbf F_5$ 得上述子空间；非零的 $G$ 态射必满射，故此映射单射；半单分解和刚算的维数给满射。因而 $\dim Z=b_p$。特别，未筛的相对五类群还可含另两种不同类型，它们没有计入 $b_p$。

五处真椭圆有限线一维，所以 $\dim\operatorname{Sel}_5-\dim Z$ 为 $0$ 或 $1$。基础稿已证 $\dim\operatorname{Sel}_5$ 偶，得到 (3) 第一式。若 $b_p=0$ 则 $\operatorname{Sel}_5=0$；Burungale–Tian 的椭圆秩零逆定理给 $L(B_p,1)\ne0$，而 BF Cor. 2 及各 Tamagawa 和有理挠阶的五单位性给第二式。反之若低中央数为单位，BF 给秩零且 $\Sha[5]=0$，所以 $\operatorname{Sel}_5=0$。若中央数非零而其五赋值为正，BF 与 Cassels–Tate 还使其五赋值至少 $2$。上述结论不预设 $5\nmid h(V)$，也不把直接从 $V$ 拉来的类当作本原商。


## 第三部分：普通类群与倒置类群在指定块上完全相同

第二部分为便于逐地通胀限制先用了 $A_F=\operatorname{Cl}(\mathcal O_F[1/(30p)])$。这里把主结论中的普通类群说清。设 $L=\mathbf Q(B_p[5])$，$W=B_p[5]$；$\lvert\operatorname{Gal}(L/\mathbf Q)\rvert=48$ 与五互素。对 $q=2,3,p$，第一部分已证剩余惯性无不变量。对五处，两个剩余惯性角色的指数是 $9,21$（模 $24$），也都非平凡，故 $W^{I_5}=0$。

普通类群到 $S$ 类群的核由 $S$ 上方各素理想类生成。一个这样的素理想被其分解群固定；任何 $\operatorname{Gal}(L/\mathbf Q)$ 等变映射 $\operatorname{Cl}(L)\to W$ 送其类到 $W^{I_q}=0$。因此所有这些核生成元已自动被每个指定映射杀掉，

$$
\operatorname{Hom}_G(\operatorname{Cl}(L),W)
=\operatorname{Hom}_G(\operatorname{Cl}(\mathcal O_L[1/(30p)]),W).
$$

理想扩张与范数的 $Ni=2,\ iN=1+s$ 在普通类群一样成立；第二部分的 $a=2,H=1$ 半单投影因而把这一等式降到 $D_p$。所以普通类群与倒置类群给完全相同的 $b_p$。这不是假设这些坏素理想本来主，也不是删去真当地条件；它们在真实剩余表示的指定块中确实全消失。

## 原稿、原文与未关闭的量词

基础伴随稿提交629722b4bff1be7d076bb3b0d9e1d7968c8c9183；完整类群算子稿提交7731e7ad0cf0f4a5e8d55f73426d4f8904111e9e，均在上文保持实际角色和原点域。第三部分将该对应明确提升到普通类群。

root已核 Calegari–Emerton–Gee–Mavrides 的 $L_{\rm BDJ}=L_{\rm DDR}$、Artin–Hasse深度标号，Burungale–Tian Theorem 3.1/1.1、Burungale–Flach Corollary 2 与 Nekovář 的权二奇偶原文。五处两条真有限线的区别不能仅由相同剩余Galois表示抹去。

这给 R1912 指定负项的实际筛，并未排除全部 $p$ 的指定五类块，也未将负项代替正 Robert 项；全原异常曲线的绝对界仍待证明。
