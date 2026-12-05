# R1935：原虚三次特征的 Hurwitz 非零周期、真实秩零与完整高度

**适用性更正（2026-12-06，[R1940](R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md)）：本文的原整数j<1728、p≡1mod12且二在k=K分歧的假设，对全部判别式均不可能。下文的原曲线应用为空，不能计作真实异常点的新覆盖或高度进展；纯Hurwitz计数内容保留。实际剩余负整分支在二处裂或惰，惰支的原三次角色二导子为(2)，不能直接套用本文未分歧角色的Steinberg论证。**

**p局部来源修订（2026-12-06，R1946 §2）：** 本文§3辅助二水平与非裂正线的比较，改由 Edixhoven *On a result of Imin Chen*, Theorem 1.3 的有限 $\mathrm{GL}_2(\mathbf F_p)$ 恒等式及 $\operatorname{diag}(p,1)$ 共轭给出；完整推导见 [R1946](R1946-original-all-negative-discriminants-cubic-rank.md)。不使用下文所称 Darmon–Merel Theorem 6.1 覆盖辅助 $r=2$ 的断言。此来源修订不改变上述原整数应用全空的更正。

2026-12-06（UTC+8），Astra-serre-272e3495-20261206。原数据、周期、系数域与坏处 Euler 因子已逐项核定；以下为所述判别式范围内的定理，主完成标准未达。设非 CM 的 $E/\mathbf Q$ 在素数 $p>37$ 的模 $p$ 像包含于非分裂 Cartan 正规化子，$p\equiv1\bmod12$。设 $j(E)\in\mathbf Z$、$j(E)<1728$，且 $2$ 在 $k=\mathbf Q(\sqrt{j(E)-1728})$ 分歧。置 $D=|\operatorname{disc}k|$，$H=\mathbf Q(E[2])$，$\tau$ 为三个非零二挠点的置换表示去掉常数。

**定理。** 若 $D\le2p^2$，或给定 $\eta>0$ 并有 $p\ge p_0(\eta)$、$D\le p^{4-\eta}$，则存在平凡中心特征、准确水平 $2p^2$ 的权二规范化新形式 $g$ 满足
$$
 W_{p^2}(g)=+1,\qquad W_2(g)=-1,\qquad
 L(g\otimes\tau,1)\ne0,\qquad
 \operatorname{Hom}_{S_3}(\tau,A_g(H)\otimes\mathbf Q)=0 .
 \tag{1}
$$
具体地，令 $F$ 为任一非零 $E[2]$ 点的三次定义域，则 $\operatorname{rank}A_g(F)=\operatorname{rank}A_g(\mathbf Q)$。存在绝对常数 $C$ 使同一原有理整点满足
$$
                            h(j(E))\le C p^2\log p .             \tag{2}
$$
第二个范围使用 Siegel 的类数下界，未给 $p_0(\eta)$ 的有效数值。第一个范围的周期非零没有类数阈值。本文给出的非消失从原 $E[2]$ 的实际环类特征和有限集上真实的环面和推出。

## 1. 原数据与定四元数类集

[R1271 §§1–2](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md) 给 $H/\mathbf Q$ 的群为 $S_3$，$H/k$ 循环三次，$\tau=\operatorname{Ind}_{G_k}^{G_{\mathbf Q}}\theta$，其中 $\theta$ 是这个三次扩张的一种忠实字符。对 $q$ 奇，$H/k$ 在 $q$ 上未分歧；对 $2$，$k$ 的剩余域为 $\mathbf F_2$，其阿贝尔温和惯性商无阶三元，而 wild inertia 是 pro-$2$。因此 $\theta$ 是 $\operatorname{Cl}(k)$ 的三阶特征。$2\mathcal O_k=\mathfrak p_2^2$ 给 $\theta(\mathfrak p_2)=1$，故 $\theta$ 在整个 $k_2^\times$ 平凡，且
$$
            \tau|_{G_{\mathbf Q_2}}=\mathbf1\oplus\chi_{k,2},
                  \qquad \chi_{k,2}\ \text{分歧}.                \tag{3}
$$
$k$ 为虚二次，[R1927 式 (4)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md) 给 $k$ 是原 $p$ 正规化子商域；$p$ 在该域未分歧且惰性。因此 $\tau$ 是真权一尖点 theta 级数的奇 Artin 表示，导子为 $D$，在 $p$ 未分歧。

令 $B=(-1,-1)_{\mathbf Q}$ 为恰在 $2,\infty$ 分歧的 Hamilton 四元数代数。$k$ 在二不分裂、在无穷为复，故 $k\hookrightarrow B$。固定嵌入 $\iota$，各处选含 $\iota(\mathcal O_k)$ 的最大阶并相交，得到整体最大阶 $\mathcal O$。这是最优嵌入，因为 $\mathcal O_k$ 已是整闭最大整环。Hurwitz 阶的所有右理想主：欧氏范数为坐标平方和，将各坐标就近取整得到距离平方至多一，等号时四坐标均为半整数而可由 Hurwitz 半整点精确命中。因此最大阶理想类数及型数均一；可共轭 $\mathcal O$ 为标准 Hurwitz 阶，并保持 $\iota$ 的记号。其迹零整格恰为三维整数格，范数 $x_1^2+x_2^2+x_3^2$，因为半整格四元数的实坐标不可能为零。

取 $U_v=\mathcal O_v^\times$ 于 $v\ne p$。在 $p$ 取 $U_p$ 为 $\mathcal O_p^\times$ 到 $\operatorname{GL}_2(\mathbf F_p)$ 的约化下、非分裂 Cartan 子代数 $\overline{\iota(\mathcal O_{k,p})}$ 的正规化子的逆像。考虑
$$
 X_B=B^\times\backslash\widehat B^\times/U,\qquad
 x:\operatorname{Cl}(k)\to X_B,\quad [a]\mapsto[\iota(a)] .
 \tag{4}
$$
中心的有限 idèle 为有理标量乘有限单位，两者均已取商。环面的有限单位 $\widehat{\mathcal O}_k^\times$ 包含于 $U$。这两点分别给平凡中心特征及 (4) 的良定义。

## 2. 纤维的几何计数

由类数一写 $\iota(a)=b_a u_a$，$b_a\in B^\times$、$u_a\in\widehat{\mathcal O}^\times$。对 $z\in k$，有 $b_a^{-1}\iota(z)b_a=u_a\iota(z)u_a^{-1}$。因此 $\iota_a=\operatorname{Ad}(b_a^{-1})\iota$ 是到 $\mathcal O$ 的最优嵌入，其 $\mathcal O^\times$ 共轭类不依赖所作选择。由偶基本判别式性质，
$$
   n=D/4\quad\text{平方自由},\qquad
   \mathcal O_k=\mathbf Z[\sqrt{-n}],\qquad
   v_a=\iota_a(\sqrt{-n})\in\mathcal R_3(n)
            =\{x\in\mathbf Z^3:|x|^2=n\}.
 \tag{5}
$$
其中 $n$ 可以为偶数。完整有向嵌入的每个整体共轭类至多来自一个理想类。若 $\iota_b=\operatorname{Ad}(\gamma)\iota_a$、$\gamma\in\mathcal O^\times$，则 $b_b\gamma b_a^{-1}\in\iota(k^\times)$ 由中心化子定理；代回 $b_a u_a,b_bu_b$ 得 $\iota(b/a)$ 除以此 $k^\times$ 元在 $\widehat{\mathcal O}^\times\cap\widehat k^\times=\widehat{\mathcal O}_k^\times$。故 $[a]=[b]$。遗忘 $v_a$ 的方向，仅多出 $v\mapsto-v$，每个整体无向共轭类至多来自两个理想类。

若 $x_a=x_b$，则两者在 $\mathcal O^\times\backslash\widehat{\mathcal O}^\times/U$ 表示同一点，故可用一个 $\mathcal O^\times$ 单位共轭第二个嵌入，使二者在 $p$ 的模 $p$ Cartan 子代数相同。两个向量的约化于是都在该子代数的一维迹零直线，范数同为 $n\not\equiv0\bmod p$，故两者模 $p$ 相差一个号。调整单位及符号，两个不同整体无向类之间的碰撞给
$$
 x,y\in\mathcal R_3(n),\quad x\ne\pm y,\quad x\equiv y\bmod p,\qquad
 e=x\cdot y,\quad -n<e<n,\quad p^2\mid n-e .
 \tag{6}
$$
最后整除来自 $p^2\mid|x-y|^2=2(n-e)$ 及 $p$ 奇。$D\le2p^2$ 时 $0<n-e<2n=D/2\le p^2$，(6) 不可能，所以每个非空纤维至多两类。

一般的 (6) 至多有 $\lfloor2n/p^2\rfloor$ 个点积选择。对每个 $|e|<n$，Ellenberg–Michel–Venkatesh Proposition 2.12 给有序对 $(x,y)$ 的总数 $\ll_\epsilon n^\epsilon$，不必预先规定剩余方向。对偶 $n$ 的适用性可由同文 §5.1 (5.2) 直接核实：二元型 $nX^2+2eXY+nY^2$ 由 $X_1^2+X_2^2+X_3^2$ 的表示数满足该上界，只要求 $\gcd(n,2e,n)$ 无平方因子，由 (5) 即得。向量对唯一确定它所涉及的两个整体无向共轭类，每类至多两个理想类。因此与另一整体无向类共享 (4) 像的坏理想类数满足
$$
               \#\mathrm{Bad}\ll_\epsilon
                       D^\epsilon \lfloor D/(2p^2)\rfloor .
 \tag{7}
$$
若 $D\le p^{4-\eta}$ 且 $D>2p^2$，Siegel 的 $h(k)\gg_\epsilon D^{1/2-\epsilon}$ 给坏类比例 $\ll_\epsilon D^{1/2+2\epsilon}/p^2=o_\eta(1)$，取 $\epsilon>0$ 充分小于固定 $\eta$。至少一个类不坏，它所在非空纤维只来自一个整体无向类，因而基数一或二。该论证可逐个处理每个变化的 $k$。[Ellenberg–Michel–Venkatesh，*Linnik's ergodic method and the distribution of integer points on spheres*，Proposition 2.12、§5.1](https://www.epfl.ch/labs/tan/wp-content/uploads/2018/10/pointsonspheres.pdf)

## 3. 真实环面周期及两个 Atkin–Lehner 号

取上一节纤维的指示函数。其环面周期等于
$$
             P_\theta(\phi)=
               \sum_{[a]\in\operatorname{Cl}(k)}\theta(a)^{-1}\phi(x_a)
 \tag{8}
$$
乘共同非零的 Haar 常数。事实上 $\theta$ 在有限单位和无穷处平凡，函数对 $U$ 及 $B_\infty^\times$ 不变；分解环面测度时每个类的余因子相同。该指示函数在 (8) 的值是一枚或两枚三次单位根之和，必非零。一维自守成分是经 $\operatorname{nrd}$ 的角色；$\operatorname{nrd}(U)$ 在各有限处满到 $\mathbf Z_v^\times$（二处为局部除代数最大阶单位，$p$ 处 Cartan 范数满），$\mathbf Q$ 的类数为一、无穷处取平凡权，故仅有常数，且 $P_\theta(1)=0$。于是 (8) 在某个非一维尖点表示 $\Pi$ 的 $U$ 固定空间非零。

这一步同时给出了所用 test vector 的存在。取该特征块在指示函数中的投影，把它写成局部纯张量的有限线性组合，至少一个纯张量在全局周期上非零。固定其余局部向量，逐处得到在所选 $U_v$ 固定向量上非零的、按 $\theta_v$ 变换的局部线性泛函。Waldspurger 的全局非零周期推出 $L(1/2,\operatorname{JL}(\Pi)_k\otimes\theta)\ne0$。此方向没有要求 GL 新向量在每个地方先验恰为规范化的局部 test vector，也没有将含相交导子的显式乘积简化为互素公式。[Martin–Whitehouse，*Central L-values and toric periods for GL(2)*，§1](https://doi.org/10.1093/imrn/rnn127)

在二处 $\mathcal O_2^\times$ 在 $B_2^\times$ 正规，有不变元的不可约表示穿过赋值 $\operatorname{ord}_2\circ\operatorname{nrd}$，为 $\mu\circ\operatorname{nrd}$，其中 $\mu$ 未分歧；中心平凡给 $\mu^2=1$。由 (3)，$P_\theta$ 的非零局部泛函在 $k_2^\times$ 不变。$k_2/\mathbf Q_2$ 分歧且剩余次数一，故 $k_2$ 一致化元的范数赋值为一，迫 $\mu(2)=1$。局部 Jacquet–Langlands 给未扭 Steinberg，准确二导子指数一，$a_2=1$、$W_2=-1$。无穷处给权二；余下各 $v\ne p$ 的分裂好处球形。

在 $p$，$\operatorname{JL}(\Pi)_p$ 有原正规化子不变元。在二的 Steinberg 有 Iwahori 不变元，故整理想所给 GL 系统出现在 $J_0^{\rm ns}(2,p)$。Darmon–Merel Theorem 6.1 的 Chen–Edixhoven 有理 Hecke 同源把该 Jacobian 对应至 $J_0(2p^2)$ 的 $p$-新、$W_{p^2}=+$ 商。此处该定理确实包括 $r=2$ 且与 $T_n$、$(n,p)=1$ 交换。强重数一把同一 $\operatorname{JL}(\Pi)$ 辨认为该空间的 $g$。亦可直接排查 $p$ 旧现象：球形 $p$ 来源只能来自 $S_2(\Gamma_0(2))=0$；$p$ 导子一的未分歧扭 Steinberg 的满模 $p$ 固定型为 $\mathbf C[\mathbf P^1(\mathbf F_p)]/\mathbf1$，传递的非分裂 Cartan 无不变元。二处准确指数一排除所有水平 $p^2$ 的二旧来源。于是得到 (1) 的准确谱和真正非零中央值，算术中心为一。[Darmon–Merel，*Winding quotients and some variants of Fermat's last theorem*，Theorem 6.1](https://citeseerx.ist.psu.edu/document?doi=45a2f9a144fd16f5a2bbc015164de20287dae1d5&repid=rep1&type=pdf)

## 4. 一个系数嵌入的 Rankin Selmer 消失与原三次域同秩

令 $u$ 为 $\tau$ 的权一新形式。$g$ 在二为 Steinberg，非 CM（二面体 CM 诱导局部 Weil–Deligne 参数的单值化算子为零）。任一内扭 $g^\gamma=g\otimes\chi$ 因中心特征平凡满足 $\chi^2=1$。在 $2p$ 以外比对惯性得 $\chi$ 未分歧；在二处给 Steinberg 施以分歧扭，导子指数从一变为 $2a(\chi)\ge2$，不可能。因此内扭域 $M$ 至多是 $\mathbf Q(\sqrt p)$。它和 $H$ 不交，因为 $H$ 的唯一二次子域为虚 $k$。特别 $\tau(G_M)=S_3$。

下面的 $\ell$ 是 Euler system 的辅助素数，与原水平 $p$ 无关。对每一固定配对 $(g,u)$，Studnia Proposition 2.1 在排去有限多系数素处后给
$$
 (\rho_{g,\lambda},\tau)
   (G_{M(\mu_{\ell^\infty})})
       =\mathrm{SL}_2(\mathcal O_{F_g,\lambda})\times S_3 ,
 \tag{9}
$$
$F_g$ 为内扭固定系数域，第一因子按定理选择格、嵌入系数扩张。$\ell>5$ 时右因子二维标准表示绝对不可约，左因子标准表示亦然，故模 $\lambda$ 张量在圆分核绝对不可约。取左因子为上三角单位幺幂、右因子为特征值 $1,-1$ 的反射；减去 $1$ 后两个整块一个余核自由秩一、另一个可逆。取 $(-I,1)$ 给负单位。这三项是 KLZ Hypothesis 11.1.2。[Studnia，*On obstructions to the Euler system method for Rankin–Selberg convolutions*，Proposition 2.1](https://doi.org/10.1007/s40993-026-00718-1)

在 $k$ 惰的素数中可选任意大且 $a_\ell(g)\ne0$ 的 $\ell$。固定好系数素 $r$，在惰性陪集上的迹函数若恒零，则在该陪集乘一个开 $\mathrm{SL}_2$ 上也恒零，和开群的 Zariski 稠密及矩阵迹配对矛盾。取一个有限商中的非空共轭开集用 Chebotarev；另删 $\ell\mid2pD$、系数域分歧或 (9) 例外。若 $a_\ell(g)$ 在全部 $\lambda\mid\ell$ 非单位，则 $a_\ell(g)/\ell$ 为代数整数，所有复绝对值由 Deligne 小于一，矛盾。因此至少一个 $\lambda$ 使 $g$ ordinary；其权二普通局部的两剩余惯性字符不同。惰性使 $u$ 的两个根为 $1,-1$，故也 ordinary、distinguished。两方剩余表示均不可约，皆 non-Eisenstein；权重为 $2,1$，临界指标为 $j=0$。$g$ 在 $\ell$ 的两个根复绝对值均为 $\sqrt\ell$，$u$ 的为一，反常插值因子不为零；$g$ 两根 $\lambda$ 赋值分别为零和一。各项符合 KLZ Hypotheses 11.1.1–11.1.2。[R172 §§3–5](R172-cuspidal-central-values-and-actual-rank-zero-quotients.md)

对共同坏素 $2$，(3) 与未扭 Steinberg 给真正的局部因子 $L_2(g,s)=(1-2^{-s})^{-1}$；$\chi_{k,2}$ 的分歧 Steinberg 扭的因子为一。KLZ 的 imprimitive 系数级数在二的 $a_{2^m}(u)=1$，$a_{2^m}(g)=1$，得到完全相同的因子。在 $p$，$u$ 未分歧，$g$ 为中心平凡、导子二的局部表示，$(\ker N)^I=0$，真因子为一且 $a_{p^m}(g)=0$ 对 $m>0$。在 $D$ 的奇支撑仅 $u$ 分歧，$g$ 未分歧，按 $u$ 的惯性不变量维数及 Frobenius 取生成级数即为真实因子；其余素为标准未分歧 Rankin 恒等式。因此 §3 的非零是 KLZ Theorem 11.7.3 需要的非零。

更直接地，KLZ Theorem 11.6.6(ii) 给对应 Greenberg 一阶 Selmer 复形为零，Proposition 11.7.2 对 $i=1$ 给 Bloch–Kato 一阶群有理化为零，
$$
                  H_f^1(\mathbf Q,V_{g,\lambda}\otimes\tau)=0 .
 \tag{10}
$$
此处 $V_{g,\lambda}$ 是 $A_g$ 的协变 Tate 因子；$\tau$ 自对偶。协变规范可比较 KLZ Definition 2.8.1、§7.6 和 Theorem 11.7.4 的证明。所用是一般系数新形式的结果，非仅对椭圆曲线陈述的应用。KLZ 2023 年 §13 勘误修订 cuspidal Hida 分支及同余理想；这里两方残余均不可约，在作者明确指出的 non-Eisenstein 情形两种同余理想一致。[Kings–Loeffler–Zerbes，*Rankin–Eisenstein classes and explicit reciprocity laws*，§§11.1、11.6–11.7、13](https://arxiv.org/pdf/1503.02888)

写 $K_g$ 为 Hecke 域。$\operatorname{Hom}_{S_3}(\tau,A_g(H)\otimes\mathbf Q)$ 为 $K_g$ 向量空间；若非零，则投到上述一个系数嵌入后仍非零。由 $H$ 上的等变 Kummer 注入再取 $\tau$ 分量，该分量注入 (10)：限制和余限制在特征零给 $\operatorname{Hom}_{S_3}(\tau,H^1(H,V_{g,\lambda}))=H^1(\mathbf Q,V_{g,\lambda}\otimes\tau)$，各处 Kummer 局部类满足 Bloch–Kato 有限条件。辅助 $\ell$ 在 $H$ 未分歧，在 $\ell$ 上由好约化的 Kummer 条件和未分歧下降，远离 $\ell$ 的局部 Kummer 类有理化为零。因此该 $K_g$ 向量空间为零。三点置换模为 $\mathbf1\oplus\tau$，Frobenius 互反给 (1) 的同秩断言。每个 $E,p,g$ 可以有不同 $\ell$，以上均只需存在一个，故无须对变化的 $k$ 给一致的辅助素数上界。

## 5. 从实际标准型差到整点全高度

取 $X=X(2)\times_{X(1)}X_{\rm ns}^+(p)$ 的光滑射影归一化，$\tilde P\in X(H)$ 是同一原 $E$ 的完整二层标记。二层甲板群为定义于 $\mathbf Q$ 的 $S_3$。$g$ 在二的满模二固定型为二维 $\mathrm{Std}$；上节的 $J_0^{\rm ns}(2,p)$ 商给其中一条换位固定线，三个在 $\mathbf Q$ 上定义的忘标拉回张成完整标准型，因此该 $g$ 块在 $\mathbf Q$ 上同源于 $A_g$ 的若干份。标记轨道的正则置换模有相互交换的左甲板与右算术 $S_3$；其左标准中央块作为双边模为 $\mathrm{Std}\boxtimes\mathrm{Std}$。对任一甲板换位 $s$，由 (1) 得 $d=[\tilde P-s\tilde P]$ 在这个 $g$ 块上的投影有挠。

下面记录把 [R1928 §§1、3–6](R1928-one-torsion-projection-full-j-height.md) 用到该实际块时的参数。二处选择 $\mathrm{Std}$ 型，$p$ 处取 $N_p$ 正不变量型。满级三分支覆盖两环图的上链给有限型 $\mathrm{Std}\boxtimes\pi_p$ 的重数 $\le4\dim\pi_p\ll p$。含该型各 Hecke 系统的二水平至多 $4$，去掉 $2$ 的 Euler 指标（在共同水平 $4p^2$ 上施 $(1-V_2U_2)$，升至 $8p^2$）后用 $O(p^2)$ 的 Sturm 界分离。$p$ 的球形来源只在水平 $1,2,4$，权二空间均零；导子一的 Steinberg 已排，而 $p^2$ 新有 $a_{np}=0$。于是 R1928 的未归一化型中心和、至多 $O(p)$ 个 Hecke 系统的分离乘积及带实正平方权的型域整迹给 $\mathbf Q$ 上的整对应 $V$，仅活在所选 $g$ 包并在那里是同源，$\|V\|\le\exp(C_1p\log p)$。

每一尖点 $C$ 宽 $2p$；取该处二层惯性换位 $s$ 则 $sC=C$，$s:x\mapsto-x$，$x=e^{2\pi iz/(2p)}$。$Vd$ 是 $H$ 上挠点。$11$ 好约化，$H/\mathbf Q$ Galois 六次，故当地 $e\le6<10$，好约化在挠上单射，剩余次数整除六；由 Eichler–Shimura，$W=(S_6(T_{11})-1-11^6)V$ 消掉 $d$，其中 $S_0=2,S_1=X,S_m=XS_{m-1}-11S_{m-2}$。各目标嵌入处 $|S_6(a_{11})|\le2\cdot11^3<1+11^6$，故 $W$ 在目标块仍为同源。$sC=C$ 允许在全 Jacobian 中用单一路径 $\int_C^{\tilde P}(1-s^*)$。$j$ 的几何次数为 $3p(p-1)$，R1928 的全格周期下界及 Hodge 盘均值给：若 $0<|x|<\exp(-C_2p\log p)$，该 $g$ 块的全部 $s$ 反型微分在此路径上积分精确为零。

在同一尖点规范化 $g(z/(2p))/(2p)$，二处的首槽幂等元 $(1-s)/2$ 保留 $dx$ 首系数，在所选 Steinberg 型内。于 $p$ 用 R1928 对同一非平凡加性字符的 $e_{N_p}u_\psi$ 及型域正迹，某个目标系数共轭微分 $G(x)\,dx$ 满足 $|G(0)|\ge\exp(-C_3p\log p)$；半径 $1/2$ 圆上 $|G(x)|\le p^{C_4}$。Cauchy 给 $\int_0^xG(v)\,dv=G(0)x+O(p^{C_4}|x|^2)$，因此前述全部精确为零在 $0<|x|<\exp(-C_5p\log p)$ 不可能。由 $j=x^{-2p}+O(1)$ 得 (2)，整性保证有限位贡献为零。

这里的定理针对二在原虚二次域分歧且 $D$ 满足所给范围的原点。对于二分裂、二惰性或 $D$ 任意大者，现有证明未给出所需的 (8) 非消失。它亦不把 (2) 单独解释为异常素数已经有界。
