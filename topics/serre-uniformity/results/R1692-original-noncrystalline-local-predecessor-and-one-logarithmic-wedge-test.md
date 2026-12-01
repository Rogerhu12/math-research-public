# R1692　原负前驱在惰性本位的非晶体读数与指定楔积的单一局部对数行

2026-12-01，全文纸证。取 R1689 的 $K=\mathbf Q(\sqrt{-3})$、固定权四 $g_3=\eta(3z)^8$、同一算术 Frobenius、未分歧 $W$、$O=W/p^2W$、$\kappa=W/pW$。可作有限未分歧忠实平坦扩张以分裂 tame 角色。设 $p=6k-1\equiv11\bmod12$ 充分大，保留固定 $g_3$ 与 $S=\{2,3,p,\infty\}$ 对应的全部有限例外，其中用到 Weston Th.5.4 证明中同时满足的 Prop.2.2 三个条件。$t=v_p(\eta)\ge2$，$\lambda=\psi/\psi^c\bmod p^2$、$c_{\rm phys}$、$\mathfrak u$ 分别如 R1689.(2),(4–5)。设 $a=(p+1)/3$，$v$ 为 $K$ 唯一的 $p$ 位，$E=\operatorname{Frac}W$。末两节的指定两行另取 R1687.(24) 的深、分离分支和同一真实非零共同根 $w_0$。

## 1. 固定权四的有限线与原前驱在本位的单位

令 $\lambda_0$ 为固定权四 CM 特征的比。在与 R1689 相同的嵌入中 $\lambda_0((\alpha))=(\alpha/\alpha^c)^3$，有限三角色相消。$d=2p^2+1$ 给 $d\equiv3\bmod(p^2-1)$，故 $\bar\lambda_0=\bar\lambda$；这里没有将两个特征整地模 $p^2$ 等同。置 $T_0=W(\lambda_0)$、$V_0=T_0\otimes E$、$A_0=V_0/T_0$。

Weston 原文 Th.5.4 证明援 DFG 来满足 Prop.2.2(3)，给固定 Deligne 格的 $H_f^1(\mathbf Q,A_{\mathrm{ad}^0 g_3})=0$，适用量词是固定 $g_3,S$ 后几乎所有 $p$。CM 诱导格的剩余绝对不可约，故可取其同位格；在 $2$ 可逆时 $\operatorname{ad}^0=\epsilon_K\oplus\operatorname{Ind}_K^\mathbf Q\lambda_0$ 已在格上分开。Shapiro 对此直和项给 $H_f^1(K,A_0)=0$。具体，$p$ 处 $K_v/\mathbf Q_p$ 未歧，诱导与晶体有限条件相容（限制到二次扩张后按两个共轭直和检验，再作素于 $p$ 的下降）；其它位同样用未歧条件或在局部值为零时直接下降。

$A_0^{G_K}=0$，因为其 $p$ 挠 $\bar\lambda$ 无不变量，故 $H^1(K,\kappa(\bar\lambda))\to H^1(K,A_0)$ 单射。R1689 的 $\bar c=\bar c_{\rm phys}$ 和 $\bar{\mathfrak u}$ 均非零且只差单位。它们在 $v'\nmid p$ 全部映入 $A_0$ 的有限条件，说明如下。两坏位上 $\lambda,\lambda_0$ 均未歧。在 $2$ 上位的 $\mathrm{Fr}$ 特征是 $1$，剩余域阶 $4$；在 $\sqrt{-3}$ 上位分别是 $-1,3$。对惯性的可能 tame $p$ 部，$\mathrm{Fr}$ 对其生成元升至剩余域阶次幂，故这两个差为单位而强制零；wild 惯性阶素于 $p$。其它坏集外原类已经未歧。对任何这样的 $v'$，若 $\lambda_0(\mathrm{Fr}_{v'})\ne1$，则该差在可除群 $A_0$ 上满射，未歧类在 $H^1(K_{v'},A_0)$ 中为零。若等于 $1$，$H^1_{\rm ur}(K_{v'},V_0)=E\to H^1_{\rm ur}(K_{v'},A_0)=E/W$ 满，故确在 finite 像内。特别没有从有限剩余类的未歧性无条件认作任意整表示的 finite。

在 $v$，$\bar\lambda$ 与 $\bar\omega/\bar\lambda$ 在惯性上均非平凡（后者在有理标量 $x$ 为 $x^2$）。因此 $H^0$ 及对偶 $H^0$ 均零；由局部 Tate 对偶、长正合列和局部 Euler 公式，$H^1(K_v,T_0)$ 自由秩二且其模 $p$ 是全部 $H^1(K_v,\kappa(\bar\lambda))$。$\lambda_0$ 晶体且两嵌入的标权为 $3,-3$。Bloch–Kato Cor.3.8.4 的维数式给 $H_f^1(K_v,V_0)$ 维一。令 $L_f$ 是 $H^1(K_v,T_0)\cap H_f^1(K_v,V_0)$ 的模 $p$，此交是饱和直线。它正好是剩余类映入 $H_f^1(K_v,A_0)$ 的逆像：在 $H^1(V_0)/H^1(T_0)$ 中，$x/p$ 的像 finite 当且仅当 $x\in (H_f^1(V_0)\cap H^1(T_0))+pH^1(T_0)$。原全局有限群为零，于是
$$
 \operatorname{res}_v\bar c,\ \operatorname{res}_v\bar{\mathfrak u}\notin L_f.
 \tag{1}
$$
所以对任一固定权四对偶晶体有限格 $T_0^\vee(1)$ 的本原生成元 $\xi_f$（指其 $H^1_f$ 格），有
$$
 \langle\operatorname{res}_v\bar c,\bar\xi_f\rangle_v\in\kappa^\times .
 \tag{2}
$$
这里用 Bloch–Kato Prop.3.8 的正交性；两边积分格无挠，有限格均饱和，对偶剩余局部 Tate 配对完美，故 $L_f$ 正好是这条对偶线的零化子。(1–2) 是指定原 $w$ 的除 Hecke 类在固定惰本位的非零；不由某个惰好素的检测冒充本位检测。以下进一步将原楔积的实测试送到此本位，但不用 (2) 代另一个指定向量的配对。

## 2. 两反圆分层的类群分量与每个惰素的真实本位主元

设 $F_1=K^{\ker\bar\lambda}$、$F=K^{\ker\lambda}$。二者是 R1689 两射线层 $D_1,D_2$ 的子域。$h_K=1$，$\lambda((\alpha))=(\alpha/\alpha^c)^d$，故 $\operatorname{Gal}(F_1/K)=\Delta$ 循环阶 $a$（$d\bmod p+1=3$）；$P=\operatorname{Gal}(F/F_1)$ 循环阶 $p$，因为 $1+px$ 的像为 $1+pd(x-x^c)$。$\operatorname{Gal}(F/K)=\Delta\times P$，$v$ 在两层唯一且全歧，$c$ 以反演作用。用 $e_\lambda$ 表示 $\Delta$ 上 $\bar\lambda$ 的 Teich 角色的**整**谱幂等元（在 $\Delta$ 上就是 $\lambda$）。群论证明可先在其有理 $p$-进轨道分量上作，再未歧扩标量取一嵌入。

有下列两个同向消失，其中角色是 $\bar\lambda$，区别于 R1689.(3) 的 $\bar\omega/\bar\lambda$：
$$
 e_\lambda(\mathrm{Cl}(F_1)\otimes W)=
 e_\lambda(\mathrm{Cl}(F)\otimes W)=0.                             \tag{3}
$$
首式若不然，类域论给 $F_1$ 上处处未歧的非零 $\Delta$-等变同态到 $\kappa(\bar\lambda)$。因 $|\Delta|$ 可逆，它降为 $K$ 上的类。在 $p$，未歧局部同态的来源是剩余域 Frobenius，$\Delta$ 在此平凡而 $\bar\lambda$ 非平凡，故局部限制全零，且从 $K_v$ 到 $F_{1,v}$ 的限制单射。$\Delta$ 在 $p$ 外未歧，故此全局类经过 §1 单射是有限类，矛盾。

次式若不然，取 $F$ 最大未歧阿贝尔 $p$ 群的该同型商模 $p$，再取 $P$ 余不变子，仍非零（Nakayama）。可取一简单 $\mathbf F_p[\Delta]$ 商 $U$，其标量扩张含 $\bar\lambda$，$P$ 在 $U$ 上平凡。对应 $L/F$ 在 $K$ 上 Galois。$H=\mathrm{Gal}(L/F_1)$ 是 $P$ 的 $U$-中央扩张。由于 $P$ 循环，$H$ 交换。$\Delta$ 作用于 $H$（举升之差为内自同构），$H$ 的所取非平凡 tame 轨道投影恰是 $U$，因其商 $P$ 是平凡角色。$p$ 处惯性同构投到 $P$，由全歧及 $L/F$ 未歧；$H$ 交换使其与上位选取无关，故它 $\Delta$ 稳定且为平凡角色。其余均未歧。因此这一 $U$ 给出 $F_1$ 上处处未歧商，与首式矛盾。这里没有使用有 $p$ 次数的平均。

令 $\mathcal X_F$ 为 $F$ 的仅允唯一 $p$ 位分歧的最大阿贝尔 pro-$p$ Galois 群。令
$$
 \mathcal A_\lambda=
 (e_\lambda(\mathcal X_F\widehat\otimes O))/
 \langle hx-\lambda(h)x:\ h\in P\rangle .                         \tag{4}
$$
此处及以下有限 $O$ 张量的记号均指先 $\mathbf Z_p$ 后 $O$。取 $\Delta$ 内 $\lambda(\tau)-1$ 可逆的中心元，知 $H^j(\Delta\times P,O(\lambda))=0$。在 $2,3$ 原 $O(\lambda)$ 的 tame 分歧同 §1 以单位差排去，且 $F/K$ 在此未歧。限制遂给
$\operatorname{Hom}_O(\mathcal A_\lambda,O)=H^1(G_{K,S},O(\lambda))$，右边由 R1689 自由秩一。有限 $O$ 模的初等因子或 $O$ 的自对偶给 $\mathcal A_\lambda\simeq O$，且用 R1689 的 $\mathfrak u$ 评价是一个同构。由 (3) 和全局类域论的单位–射线正合列，(4) 由唯一 $p$ 位主单位满射得到，核为全局单位闭包的投影及所列 $P$ 关系（取余不变子只需右正合）。局部 valuation 为平凡 tame 角色，已在投影中消失。

对每个 $\ell\nmid6p$ 惰于 $K$ 的好素，保 R1689.(5) 的同一个 $s=\mathrm{Fr}_\ell$ 及非零因子 $B_s$。因为 $\lambda((\ell))=1$，$(\ell)$ 在 $F/K$ 全裂，与 $\ell\bmod p^2$ 无附加条件。相应 $\mathfrak L\mid(\ell)$ 的算术 Frobenius 由 $s^2$ 限制给出（剩余域 $\mathbf F_{\ell^2}$，无额外 $p$ 余度）。由 (3)，取 $z_\ell\in (F^\times\otimes_{\mathbf Z} W)_{e_\lambda}$ 使其除子为 $e_\lambda\mathfrak L$：在所有分式理想的序列张量平坦 $W$ 后逐项取投影即可，$z_\ell$ 作为形式张量无需是单一代数数。设 $[z_\ell]_v$ 为其局部主单位类。局部采用均匀元送算术 Frobenius 的互反，主理想全局积为一，得到
$$
 L_\ell=-B_s[z_\ell]_v\in\mathcal A_\lambda,\qquad
 \mathfrak u(L_\ell)=\mathbf b_\ell .                              \tag{5}
$$
$z_\ell$ 的全局单位歧义由同一满射的核消掉；改变共轭的 $\mathfrak L$ 及 $B_s$ 必须同步，R1689.(5) 的实际迹保证 (5) 不变。对分裂 $\ell$ 置 $L_\ell=0$，对互素好指标 $N$ 将 R1689.(6) 的 Euler 递推**线性化**，把每个 $\mathbf b_\ell$ 替为 $L_\ell$，保原 $a_\ell,\ell^{2p^2+1}$，得 $L_N$。于是 $\mathfrak u(L_N)=\mathbf b_N$。$3,p$ 倍的奇槽 $L_N=0$。固定 R1689 的惰 $\ell_0$，$L_\circ=L_{\ell_0}$ 是 (4) 的基。其相对坐标给一套较简的完整第二列归一 $\Theta_2=\Theta_{\rm phys}(\mathscr I w)/a_{\ell_0}(\Theta_{\rm phys}(\mathscr I w))$，从而 $a_N\Theta_2=L_N/L_\circ$ 对所有奇指标成立。这个比值是秩一模中的坐标；先在整个实际输入取单位归一，模 $p^2$ 未逐行择根。

## 3. 保完整 companion 的低权奇窗，实际楔积的有号单行

令 $\Theta_1=\Theta_{\rm phys}(\mathscr I g)/u_g$，$N_1,D_1$ 仍为 R1689.(8–9) 的第一端；$D_2,G_{\star,2},T_2,\Theta_H(\widetilde T_2)$ 此后按 (5) 的第二端整个输入归一（首层以原 $\ell_0$ 系数校准）。在 $2p+2$ 权的原全六亚纯格内作向实际 graph 不变子及负自然角色的同一 tame 投影 $\Pi$，$p>37$ 使全部有限群平均可整，令 $E_2=\Pi\Theta_H(\widetilde T_2)$。$\Pi$ 固定 $\Theta_2$，由 R1678.(12–14) 可知
在本模 $p^2$ 窗中，$(\Theta_2-E_2)/p$ 和 $(E_2-\Theta_H)/p$ 的模 $p$ 约化均为全纯 cusp，第一项在该 graph 负块；所有 $p$ 倍 SS 极先按共同主部抵消。这里 $\Theta_H$ 不须 Hecke 等变，(1678.23) 的差不删。$\Theta_2$ 作为亚纯 graph 截面的断言也可由 R1689 清极、(1687.15) 及在稠密 ordinary 开上消 $H_1^{2p}$ 得到。

对该剩余全纯负 graph 格，每个读数 $\sum_{1\le j<p}\omega_j a_j$ 都能以奇槽 $1\le N\le12(p+1)$ 写为 $\sum_N\rho_N a_N$。确实在 $\tau=6z$ 后取原奇投影仍为同级 $36$、权 $2p+2$ 尖式。指数 $72$ 的 Sturm 界为 $6(2p+2)$。若这些奇槽全零，奇投影为零，而原 graph 和 $T^3$ 共轭生成条件迫非平凡自然角色的原式为零（R1687 §5）。故线性检测为单射，其对偶满，$\rho_N$ 由任一满秩子矩阵得到。这里包含 $3,p$ 倍奇指标的 $E_2$；即使 $a_N\Theta_2=0$，也不能由此删除 $a_NE_2$。不需要声称完整高权 $L$ 的图有同样短界。

在同一实际 $w_0$，置
$$
 L_{\rm ref}=
 \overline{\tau(\mathscr D\widetilde T_2)/p}
 -\mathcal B_\star(T_2)
 +\sum_{j=1}^{p-1}\omega_j
       \overline{a_j(E_2-\Theta_H(\widetilde T_2))/p}.
 \tag{6}
$$
$\tau/p$ 仍按真实 whole 提升在 $I$ 内对总和取，$\mathcal B_\star$ 保三 CM 及 SS 转置所需原项。任取 $x_1,x_2\in\kappa$，写
$M=x_1 N_1+x_2(G_{\star,2}-\bar K_\diamond L_{\rm ref})$，各 $G_\star$ 原高度二、旧周期、critical/high/tail 和共同坐标首位均在内。定义
$$
 \mathfrak L(x_1,x_2)=
 \sum_{N\ {\rm odd}\le12(p+1)}
    \widehat{x_2\bar K_\diamond\rho_N}
         \bigl(L_N-(a_NE_2)L_\circ\bigr)-p\widehat M\,L_\circ
          \quad\in p\mathcal A_\lambda .                            \tag{7}
$$
系数用任一整举，$a_NE_2$ 取原同尖的实际整 Fourier 值。每一括号都在 $p\mathcal A_\lambda$，因为 $\Theta_2-E_2$ 的整全局差属 $p$ 倍全纯格，且 $L_\circ$ 为基。故式(7) 及其 $/p$ 模 $p$ 均不依赖所列举升。由 R1678.(18–20) 直接得
$$
 \mathfrak L(x_1,x_2)/(pL_\circ)=-(x_1N_1+x_2N_2)\quad\text{于 }\kappa .
 \tag{8}
$$
这是同一个实际楔积的有号读取：取 $(x_1,x_2)=(-D_2,D_1)$ 即得其负值。若两导数均零，分别取 $(1,0),(0,1)$；仅一导数为零仍按 (8)，不以导数作分母。有非零导数且楔积零时，原有理盘还须同一 $-N_i/D_i\in\mathbf F_p$，而非任意剩余扩域解。原 $S_w\propto-\chi^{-1}D(r)(1-b^3)$ 的实际增长前缀、P2、整期尺度均跟随相同输入。R1687.(24) 以外的 $t=l,t=l+1,l=1,v_p(c_h)=1$ 等分支不擅用这两个独立 whole 归一。

## 4. 无野层除数的最终本位行与有限对数

令 $\delta=\mathfrak L(x_1,x_2)/p\bmod p\in\mathcal A_\lambda/p$（自由秩一，故唯一）。从 (4) 的局部单位满射中任取代表 $u\in e_\lambda(U_{F,v}^1\widehat\otimes W)$ 使其像模 $p$ 为 $\delta$。一个无需选择全局 Galois 类的取法，是在 (4) 的有限局部单位呈示中解 $p[u]=\mathfrak L$；所有解模 $p$ 相同，整个过程中未除野层次数。令 $u'=N_{F/F_1}u\bmod p$，保全部系数张量。范数在这里给准确的同构
$$
 \mathcal A_\lambda/p
 \ \xrightarrow{\ \sim\ }\
 e_\lambda(U^1_{F_1,v}\otimes\kappa)/
       \operatorname{loc}_v e_\lambda(\mathcal O_{F_1}^\times\otimes\kappa).
 \tag{9}
$$
证明：右端是 (3) 在 $F_1$ 的类域论呈示。两侧的 $\kappa$ 对偶都自然是 $H^1(G_{K,S},\kappa(\bar\lambda))$；对 $F$ 用非平凡 tame 中心排掉限制核与 $H^2$，对 $F_1$ 用素于 $p$ 的限制。两层的同态由同一全局类依次限制，局部及全局互反的范数相容性给其转置恰是 (9)。故这是模 $p$ 范数同构，绝非以 $1/p$ 代替范数。

由于 $e(F_{1,v}/\mathbf Q_p)=a<p-1$，$\log:U^1_{F_1,v}\simeq\mathfrak p_{F_1,v}$ 在全主单位上为双射。其积分 tame $\lambda$-分量在扩标量 $W$ 后秩二：有理化后 $F_{1,v}$ 作为 $K_v[\Delta]$ 模为正则模，而 $[K_v:\mathbf Q_p]=2$；整投影是无挠 $W$ 直和项。故 $e_\lambda((\mathfrak p/p\mathfrak p)\otimes_{\mathbf F_p}\kappa)$ 是真正二维平面。(9) 的商为一维；Dirichlet 的无穷位置换正则模给该全局非平凡角色的单位格秩一，局部无 $\mu_p$，所以其局部模 $p$ 像为一条本原线。取任一本原全局单位投影 $v_\lambda$。它可以显式选作一个平滑 Robert 单位：在 $D_1/F_1$ 作原有限 Gras 等号和相同完整射线分布如 R1689 §3。具体，$[D_1:F_1]=(p-1)/2$ 为单位，$\lambda$ 在其核上平凡，类群与单位的该不变子由 extension/norm 同构于 $F_1$ 分量（类群先作单位次数的 norm–extension）。于是 (3) 给同一实际全射线投影在 $D_1$ 类群指数零，至少一真实一层平滑值的范数生成所需 $F_1$-单位线。不是取 R1689 另一角色 $\bar\omega/\bar\lambda$ 的那一单位替换。

对 $z\in U^1_{F_1,v}$，局部运算精确缩短为
$$
 \log z\bmod p\mathfrak p
  =\sum_{j=1}^{a}\frac{(-1)^{j+1}}j(z-1)^j\bmod \mathfrak p^{a+1}.
 \tag{10}
$$
$p\mathfrak p=\mathfrak p^{a+1}$。若 $p\nmid j$ 且 $j>a$，尾项显然消失；若 $v_p(j)=h\ge1$，其深度至少 $p^h-ah\ge p-a\ge a+1$。对一般单位先去掉剩余 Teich 部，形式张量则逐因子作此运算再线性组合。在上述二维平面的同一有向基中写 $\det$。令 $u_\circ'$ 为 $L_\circ\bmod p$ 在 (9) 的任一本位代表，它的行列式是单位。最后有准确数值
$$
 -(x_1N_1+x_2N_2)=
 \frac{\det(\log v_\lambda,\ \log u')}
      {\det(\log v_\lambda,\ \log u_\circ')}\quad\text{于 }\kappa .
 \tag{11}
$$
这是两条真实局部对数，不是局部绝对范数或正定性：换基、换全局单位生成元、换代表的真实全局单位及范数歧义都在比值中消去。§1 的固定对偶晶体线为 (11) 所在局部测试平面提供一条确定在全局单位线外的本原方向。确切说，局部对偶与 Kummer 将 $H^1(K_v,\kappa(\bar\omega/\bar\lambda))$ 识为上述 $\lambda$-单位平面（在 $F_{1,v}$ 上对 $\mu_p$ 使用标准 Kummer，毋须 $\mu_p\subset F_{1,v}$；再按 $|\Delta|$ 可逆取不变子）。在该识别下 $\bar\xi_f$ 的 $\log$ 与 $\log v_\lambda$ 行列式非零，由 (2) 及 (9)。尚须证明 (7) 所指定的 $\log u'$ 跳出该全局单位线，或求出它沿 $\bar\xi_f$ 的系数。没有以 (2) 的单位代替 (11) 的分子。

来源：[Weston，Prop.2.2 与 Th.5.4 的证明](https://arxiv.org/pdf/math/0212091)，[Bloch–Kato，Prop.3.8、Cor.3.8.4](https://math.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf#page=22)，R1580、R1673/74/78、R1685/87/89 的物理格、有限投影、两层射线与全部标记。


## 独立审校

O2 全读冻结稿的 §§1、2、4，global 全读 §§3–4 并交叉核 §2。root 全文复核，并亲读 Weston Prop.2.2、Th.5.4 的证明及 Bloch–Kato Prop.3.8、Cor.3.8.4；保留固定曲线的全部有限例外，没有从变形环光滑性直接推 finite 群零。局部有限条件的整逆像、未歧可除群、野层类群下降、范数的转置相容及所有 $3,p$ 倍 companion 槽均逐项核验。§3 的全纯断言特指本模 $p^2$ 窗除 $p$ 后的约化；未声称原特征零亚纯系列无极。式(7–8)的负号、两导数皆零分支和(11)的共同尺度相消已独核。新的 AH 具体坐标或指定向量非零不在本结论内。全文纸证，无数学程序。
