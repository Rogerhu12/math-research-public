# R1932：原四阶同源的正号三维表示与完整有理高度

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。以下带明确中央非零前提的蕴含已证明。设 $E/\mathbf Q$ 无 CM，$p>37$、$p\equiv1\bmod12$，原模 $p$ 像包含于非分裂 Cartan 正规化子 $N_p$。只要求 $j(E)>1728$，允许非整有理 $j$。以下所有循环子群都取自这个 $E$。

[R1321 §1](R1321-original-projective-four-torsion-sextic-and-entangled-discriminant.md) 已给出 $\mathrm{GL}_2(\mathbf Z/4)/\{\pm I\}\simeq S_4\times C_2$ 及 $S_4$ 符号 $\delta_2$；[R1325 §5](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) 已给 $S_4$ 的三维标准型 $T$ 及其符号扭的二次诱导描述。在该记号下本文的 $\sigma_E=\chi_{-4}\delta_2 T$。这里将它识别为原六条四阶线在三条二阶线上成对取差的实际除子，并用全实三次域的二次扭和长尖点把一个中央值接到原点全高度。

**定理。** 记 $\Omega_n$ 为 $E$ 中的循环阶 $n$ 子群集合，$r:\Omega_4\to\Omega_2$ 为 $D\mapsto2D$。置
$$
 \sigma_E=\ker\{\mathbf Q[\Omega_4]\longrightarrow\mathbf Q[\Omega_2]\},
 \qquad [D]\longmapsto[2D].
 \tag{1}
$$
它是三维不可约正交 Artin 表示，$\det\sigma_E=\chi_{-4}$。存在绝对常数 $C$，对每个准确水平 $p^2$、平凡 nebentype、权二且 $W_{p^2}=+$ 的归一化新形式 $g$，有
$$
 w(g\otimes\sigma_E)=+1,\qquad
 L(g\otimes\sigma_E,1)\ne0\ \Longrightarrow\
                   h(j(E))\le Cp^2\log p.
 \tag{2}
$$
只需一个 $g$ 的一个中央值，没有 $L'(g,1)$ 条件。这里 $g$ 可依 $E,p$ 变化。本文没有给出对所有这些 $E,p$ 至少存在一个非零项的证明。

## 1. 六条同源与原三次域上的二次扭

先核对本节不依赖 $j$ 的整性。Lemos 的有理同源情形排除原有理二同源，故三个非零二挠点上的像传递。原 $p$ 处潜在超奇异，且 $p\equiv1\pmod{12}$ 排除特殊纤维 $j=0,1728$。其有限好惯性至多 $\{\pm1\}$，二挠不见标量扭。选择同一特殊 $j$ 的 $\mathbf F_p$ 曲线，有 $a_p=0$、$\#E(\mathbf F_p)=p+1\equiv2\pmod4$，所以二挠 Frobenius 是换位；等价地原 $j-1728$ 是 $p$ 进非平方单位。传递像含换位，恰为 $S_3$。这同时排除二挠符号 $\delta_2=1,\chi_{-4}$。参见 [R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md) 的同一局部论证。

令 $F=\mathbf Q(C)$，其中 $C\in\Omega_2$。原二挠符号域为 $k=\mathbf Q(\sqrt{j(E)-1728})$。因 $k$ 实，复共轭在 $S_3$ 既为偶置换又有阶至多二，故为恒等；$F$ 为全实非正规三次域。[R1327 §1](R1327-original-fixed-two-division-sign-and-cube-class-genus-two.md) 证明此时实际模四像满：Dokchitser–Dokchitser 的非满参数 $j=-4u^3(u+8)$ 只给 $j-1728=-4(u+6)^2((u-2)^2+8)<0$。于是 $G_F$ 对 $C$ 的两条四阶提升作真正的换位。选一条 $D$，$L=\mathbf Q(D)$，$L/F$ 二次，记其实际角色 $\psi$。三对差构成 (1) 的基；按稳定子作置换直接得
$$
                      \sigma_E=\operatorname{Ind}_{F}^{\mathbf Q}\psi .
 \tag{3}
$$

简记 $G_4=\mathrm{GL}_2(\mathbf Z/4)/\{\pm I\}$。它在六条本原线上忠实：固定 $e_1,e_2,e_1+e_2$ 三线的矩阵必为标量。其模二核阶八且逐对只可交换，因而实现三对的全部独立交换；三个差向量是这个核的互异特征线。外 $S_3$ 传递地置换它们，从而 $\sigma_E$ 绝对不可约；标准有限集内积给正交性。

$\det\sigma_E$ 是六点置换号除以三点置换号。对 $T=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$，六线上四个仿射点 $(x:1)$ 构成四循环，$(1:0),(1:2)$ 固定，三线上为换位，两号商为正。下初等幺幂与上幺幂共轭，而这两者生成 $\mathrm{SL}_2(\mathbf Z/4)$，故该商在全行列式一子群平凡。对 $\operatorname{diag}(-1,1)$，六线上只有 $(1:1),(-1:1)$ 互换，三线固定，故该商为负。Weil 行列式给 $\det\sigma_E=\chi_{-4}$。

在 $p$ 处 [R15 §§5–6](R15-ramification-splitting-and-cube-numerator.md) 给潜在超奇异、$v_p(j)=0$；因 $p\equiv1\bmod4$，特征 $p$ 的 $j=1728$ 普通，也不可能。好特殊纤维自同构仅 $\{\pm1\}$，它在循环四阶子群上平凡。因此 $\sigma_E$ 在 $p$ 未分歧。

## 2. 根数和一次真实中央值

在酉归一化下，$g$ 的根数 $w(g)=-W_{p^2}=-1$。于 $p$，不分歧 $\sigma_E$ 张量的根数是 $w_p(g)^3\det\sigma_E(\operatorname{Fr}_p)^2$。于 $\sigma_E$ 分歧的有限位，$g$ 未分歧且中心特征平凡，两个 Satake 参数的因子相消，所得根数为 $w_v(\sigma_E)^2=\det\sigma_{E,v}(-1)$。于实位，权二离散系列扭 $\operatorname{sgn}\det$ 同构于自身，故根数是 $w_\infty(g)^3$。全部相乘并用 $\det\sigma_E$ 在主 idèle $-1$ 上平凡，得
$$
            w(g\otimes\sigma_E)=w(g)^3\chi_{-4}(-p^2)=+1 .
$$
本处二次行列式是六点减三点的行列式，和二挠原判别式号不同。

由非正规三次基变及平方角色扭，$\Pi=\operatorname{BC}_{F/\mathbf Q}(g)\otimes\psi$ 为 $F$ 上平行权二 Hilbert 形式，中心角色平凡。有幺正/算术规范相应的完整等式
$$
               L(g\otimes\sigma_E,s)=L(\Pi,s).
 \tag{4}
$$
这是 (3) 的 Artin 形式性和局部参数的限制，包含每个坏 Euler 因子。这里 $g$ 无 CM：若有 CM，其虚二次自扭只能在 $p$ 分歧，但 $p\equiv1\bmod4$ 时唯一只在 $p$ 分歧的非平凡二次域为实二次。因此 $g$ 的 Tate 表示限制至 $G_F$ 仍由非 CM 开像而绝对不可约，基变是尖的。$\psi$ 的各实位符号允许不同；在每个实位权二离散系列对符号自扭，$\Pi$ 仍属平行权二。参见 [Mao–Rallis, *Cubic base change for GL(2)*, Theorem 1](https://doi.org/10.4153/CJM-2000-008-9)。

$[F:\mathbf Q]=3$ 为奇数，故 Zhang Theorem A 直接适用于 $\Pi$，无须规定某个有限素的水平指数为一。若 (4) 在 $1$ 非零，定理给与 $\Pi$ 相应的 $A_\Pi(F)$ 秩零。令 $K_g,K_\Pi$ 为 Hecke 系数域。二次扭取值在 $\{\pm1\}$，限制 Frobenius 迹给 $K_\Pi\subset K_g$。$A_g$ 在 $F$ 的实际二次扭 $A_g^\psi$ 的兼容系按 $K_g$ 每一嵌入给相应 $\Pi$ 表示，逐个 $K_\Pi$ 嵌入的重数为 $[K_g:K_\Pi]$。Faltings 同源定理给
$$
 A_g^\psi\sim_F A_\Pi^{[K_g:K_\Pi]},\qquad
                   (A_g(L)\otimes\mathbf Q)^{\psi}=0.           \tag{5}
$$
Zhang 的定理从单个系数嵌入的中心零阶控制相应整个阿贝尔簇的秩，不另假设所有 $g^\alpha$ 的非消失。这里没有对 $A_g(\mathbf Q)$ 或 $A_g(F)$ 施加秩条件。[S.-W. Zhang, *Heights of Heegner points on Shimura curves*, Theorem A, pp.28–29](https://annals.math.princeton.edu/2001/153-1/p02)

## 3. 原点双提升的有挠投影及整对应

取光滑射影归一化
$$
 Z=X_0(4)\times_{X(1)}X_{\rm ns}^+(p),\qquad
 Z_2=X_0(2)\times_{X(1)}X_{\rm ns}^+(p).
$$
$Z\to Z_2$ 为有理的二次覆盖，记其有理甲板对合 $s$。在 $E$ 的有理 $N_p$ 标记上，$D$ 及另一提升给 $P,sP\in Z(L)$，非平凡 $\operatorname{Gal}(L/F)$ 交换它们。故 $d=[P-sP]$ 在任何定义于 $\mathbf Q$ 的 $A_g$ 商的像满足 (5)，必有挠。共轭三条二线给出的全部双提升都满足同一结论；特别在看到复尖点以后仍可选择其中一对。

在二处 $g$ 未分歧，$\mathrm{GL}_2(\mathbf Z_2)$ 内满四主同余不变量是六点置换模 $\mathbf C[\mathbf P^1(\mathbf Z/4)]$。这可用未分歧主系列的紧实现（两诱导字符在单位群平凡）直接读取。模二层是三点子模，所余 $\sigma$ 的 $B_4$ 固定线一维，$B_4$ 为一条四阶线的稳定子，$s$ 对此线取负。在 $Z$ 的 $g$ 旧包内，三个未分歧退化方向中两个来自 $Z_2$，$s=-1$ 只剩一个 $A_g$。$p$ 处的 $N_p$ 固定线和分裂 Cartan 对应给准确 $p^2$ 新、$W_{p^2}=+$。可按 [R330 §3](R330-actual-discriminant-double-cover-and-persistent-central-zero.md) 的函子性 Chen 等式在交换的 $B_4$ 辅助层运算；亦可用满 $4p$ 标记到 $Z$ 与到分裂 Cartan 商 $X_0((4p)^2)$ 的拉推，按 [R1928 §3](R1928-one-torsion-projection-full-j-height.md) 在有限型 $\sigma\boxtimes\pi_p$ 的群轨道中取非零商。对 $g$，分裂 Cartan 在该二处有限型有不变量：四阶对角矩阵固定仿射线 $(0:1)$ 及同一二线的另一提升 $(2:1)$，故两线之差是固定向量。两端在所选 $s=-1$ 线的 Hecke 本征块均与标准 $A_g$ 有理同源。因此 (5) 可用于整个被选反型。

为定量使用挠性，在 $J_Z$ 上取 R1928 §3 的有理整对应 $V$，在所选 $g$ 反型包上为同源，在其余成分上为零。所需改动如下。满标记去标量的群为 $G_4\times\mathrm{PGL}_2(\mathbf F_p)$，$|G_4|=48$；一个固定有限型的上同调重数仍至多 $2\dim(\sigma\boxtimes\pi_p)\le6(p+1)$，因为两环图的满级提升的一次上链为两份正则模。不同 $g'$ 若有此型只需 $\ll p$ 个分离因子。在 $Z$ 上二水平至多 $4$；$p$ 球形来源在权二水平 $1,2,4$ 都为零，$p$ 的非分歧扭 Steinberg 在传递的 Cartan 上无固定元。余者的 $p$ 导子指数均二，$a_{np}=0$。把各规范化形式置入 $4p^2$ 后用 $(1-V_2U_2)$ 去掉偶数指标，水平至多 $8p^2$，Sturm 界 $\ll p^2$ 分开各远系数系统。整数网格的一项 $T=\sum t_nT_n$ 即可同时分离，$|t_n|,\|T\|\le p^{O(1)}$。取固定有限型的未归一化中心特征标和、其余同型系统的 Hecke 分离乘积 $Q_g(T)$，再以 $Q_g(\lambda_g)$ 倍作系数域整迹并乘 $1-s$。按 R1928 式 (4)，每个目标嵌入留下非零实平方的正倍数，各系数为代数整数的普通整迹。故
$$
       V\in\operatorname{End}_{\mathbf Q}(J_Z),\qquad
              \|V\|\le\exp(C_1p\log p),\qquad Vd\ \text{有挠}.
 \tag{6}
$$
注意 $s$ 与满群个别换标不必交换；满群中心和、远 Hecke 作用和得到的包投影均与 $s$ 交换，足以取负部。

## 4. 宽 $4p$ 的真实双点及首槽

$X_{\rm ns}^+(p)$ 尖宽均为 $p$。其每个几何尖点的六条 $Z$ 提升分支可从 $T^p$ 在六线的轨道读出：四条仿射线构成同一长轨，另两条固定。因此有一个宽 $4p$ 的长尖点 $C$，它上面的两对仿射点均由 $T^{2p}$ 在各对内交换。映到 $Z_2$ 时长尖宽 $2p$，所以 $sC=C$；基尖盘内选择那四条原分支中的一对，两个点参数为 $x$ 及 $-x$，其中 $x=e^{2\pi iz/(4p)}$。这些提升存在于同一复原点的六条 $D$ 之中，均可使用 (6)。

即使另需扣去尖点差 $d_C=[C-sC]$，它由 Manin–Drinfeld 有挠且定义于 $\mathbf Q(\zeta_{4p})$。在 $11$ 模曲线好约化（$p>37$），$V(d-d_C)$ 的定义域包含于 $L\mathbf Q(\zeta_{4p})$，在 $11$ 有 $e\le6<10$。其剩余次数整除
$$
       k_0=\operatorname{lcm}(1,2,3,4,5,6,\operatorname{ord}_{4p}11)
                \ll p .
$$
这里圆分扩张未分歧，与任意 $L_w/\mathbf Q_{11}$ 合成只将最大未分歧子扩张次数替成其与圆分剩余次数的最小公倍数。好约化在所有挠上单射。取 $S_0=2,S_1=X,S_n=XS_{n-1}-11S_{n-2}$，Eichler–Shimura 的 $T_{11}=F_{11}+11F_{11}^{-1}$ 遂给
$$
           W=(S_{k_0}(T_{11})-1-11^{k_0})V,\qquad W(d-d_C)=0.
 \tag{7}
$$
$\|W\|\le\exp(C_2p\log p)$，因目标各复嵌入有 $|S_{k_0}(a_{11}(g))|\le2\cdot 11^{k_0/2}<1+11^{k_0}$，$W^*$ 在整个目标反型双射。在本节长尖实际 $d_C=0$；较一般的消子不需估计尖点挠阶。

曲线 $Z$ 的几何 $j$ 次数为 $6p(p-1)/2=3p(p-1)$。取同一盘内沿单一路径的 $z_P(\omega)=\int_C^P(1-s^*)\omega$，其端点类为 $d-d_C$。Hodge 单位微分的盘均值估计给 $\|z_P\|\ll|x|$。R1928 §§4–5 对三分支覆盖的整周期下界为 $c/(3p(p-1))$。若 $|x|<\exp(-C_3p\log p)$，(7) 给共同整周期 $Wz_P=0$，于是所有目标反型微分沿 $C$ 到 $P$ 积分均为零。

验证长尖有非零首槽。将 $u$ 取为四循环的本原特征 $i$ 的投影（反向取 $-i$ 同值）。$\sigma$ 中该特征的秩一。在六点的正交置换基中，设 $\ell,\ell'$ 是四循环的两个对径点，即二线相同的两条四线。$B_4$ 固定反型单位向量为 $(e_\ell-e_{\ell'})/\sqrt2$，而 $u$ 的单位向量于该四循环的坐标为 $(1,\pm i,-1,\mp i)/2$。故若 $e$ 为 $B_4$ 固定反线的正交投影，
$$
                            ueu=\tfrac12 u .
 \tag{8}
$$
这里所取 $B_4$ 是长尖点所对应的线稳定子；若误用短尖点，(8) 不再适用。取满 $4p$ 标记在同一尖点归一化的 $h(z)=g(z/(4p))/(4p)$。CRT 把首槽幺幂字符分成上述本原四字符及非平凡 $p$ 字符；先投影它们，再分别取 $e$ 和 $N_p$ 正平均。由 (8) 及 R1928 §1 在固定 $\psi_p$ 下对型域所作的正迹，在该同一尖点的某个 $g^\alpha$ 目标微分 $G(x)\,dx$ 满足
$$
              |G(0)|\ge\exp(-C_4p\log p),\qquad
              \max_{|x|=1/2}|G(x)|\le p^{C_5}.
$$
第二式用 R1928 §6 的短矩阵代表、Deligne 界和定半径 Cauchy 圆；$4$ 为固定层，所有满级平均仍只需 $p^{O(1)}$ 项。因而 $\int_0^xG(v)\,dv=G(0)x+O(p^{C_5}|x|^2)$，不能在 $0<|x|<\exp(-C_6p\log p)$ 消失。与共同周期结论合用，宽 $4p$ 的 $j=x^{-4p}+O(1)$ 给
$$
                 \log^+|j(E)|\ll p^2\log p .
\tag{9}
$$

## 5. 同一原有理点的全部分母

写 $j(E)=a/b$ 既约，$b>0$。对每个 $q\mid b$，Zywina 的原分母定理给 $q\ne p$、$q\equiv\pm1\pmod p$ 和 $p\mid v_q(b)$，因此 $q\ge2p-1$。在所选 $q$ 进嵌入下，从原六条四阶线中选择趋向宽 $4p$ 长尖的那一对。§3 已对全部三对给同一个目标包的挠性，所以这一步没有换掉原曲线或目标因子。

局部点域是某个六次域 $L=\mathbf Q(D)$ 的完成，加入满级尖点域 $\mathbf Q(\zeta_{4p})$ 不增加 $q$ 分歧，故 $e\le6<q-1$。此长尖满足 $sC=C$，目标投影 $\mathrm{pr}_g(d)$ 既为挠又约化到零。好约化的形式核在 $e<q-1$ 下无挠，所以它为零。令 $x$ 为宽 $4p$ 参数，则
$$
 t_q=v_q(x(P))=\frac{v_q(b)}{4p}\ge\frac14 .
$$
群平均的分母所含素数均整除 $2p(p-1)(p+1)$，在 $q\ge2p-1$ 都是单位。按 R1928 §1 的同一点整微分，设 $\omega=\sum_{n\ge1}a_nx^{n-1}dx$。形式对数的零常数项等式为
$\sum_{n\ge1}a_nx(P)^n/n=0$。对每个 $n\ge2$ 有
$(n-2)t_q\ge v_q(n)$：若 $q\nmid n$ 显然，否则令 $v_q(n)=a\ge1$，用 $n\ge q^a$、$q>37$ 得 $(n-2)/4\ge a$。因此
$$
                         v_q(a_1)\ge t_q .
$$

固定同一尖点的非平凡 $p$ 加性槽 $\psi_p$，并只对其有限型特征域 $F_\pi$ 取迹。令
$$
 A_\psi=\sum_{\alpha:F_\pi\hookrightarrow\mathbf C}
       p|N_p|\operatorname{tr}_{\pi^\alpha}(u_\psi e_{N_p}),
 \qquad M_\pi=\bigl|N_{\mathbf Q(\zeta_p)/\mathbf Q}A_\psi\bigr|.
$$
R1928 §1 已给 $F_\pi\subset K_g$、$A_\psi\in\mathbf Z[\zeta_p]$，每个复共轭正，且 $\log M_\pi\ll p\log p$。四处的额外首槽因子由 (8) 恰为 $1/2$，在本 $q$ 为单位。目标包全部系数嵌入的形式对数等式遂给
$v_q(A_{\psi^u})\ge t_q$。取普通范数后，各局部尖点对应的 $u$ 不改变 $M_\pi$，从而
$$
                        b\mid M_\pi^{4p},
       \qquad \log b\ll p^2\log p .                           \tag{10}
$$
对本来整的 $j$ 此步为空。合 (9)、(10)，$h(j)=\log b+\log^+|j|$，完成 (2)。

## 6. 剩余问题

该结论在全部 $j>1728$ 有理分支对每个原点给出了正号的三维表示，且一个真实非零中央值足以推出原点全高度界。尚需证明对每个这样的原点至少一个 $p^2$ 新、$W_{p^2}=+$ 的 $g$ 满足 (2) 的非消失前提。实三次域、其二次扭及 Artin 导子均由该原点决定，不能作为固定扭处理。


## 来源与适用范围

- Dokchitser–Dokchitser，*Surjectivity of mod 2ⁿ representations of elliptic curves*，定理(2)与引理；[原文](https://arxiv.org/pdf/1104.5031)。在满模二且 $\Delta\notin\mathbf Q^{\times2}\cup(-\mathbf Q^{\times2})$ 时，非满模四只能来自正文的参数族；这里已逐项排掉。
- Mao–Rallis，*Cubic Base Change for GL(2)*，Canad. J. Math. 52 (2000), Theorem 1；[原文](https://doi.org/10.4153/CJM-2000-008-9)。基变取真实非正规三次域，未把它当作循环扩张。
- Zhang，*Heights of Heegner points on Shimura curves*，Ann. of Math. 153 (2001), Theorem A；[原文](https://arxiv.org/pdf/math/0101269)。本处是全实奇数次底域上的平行权二、平凡中心角色及中央非零情形。
- [R1928](R1928-one-torsion-projection-full-j-height.md) §§1–6 与 [R1931](R1931-original-three-torsion-cover-and-full-height.md)：有限型正迹、全 Jacobian 整对应和整周期；本证明另核了四阶长尖的 $1/2$ 首槽及六次点域的消挠范围。
