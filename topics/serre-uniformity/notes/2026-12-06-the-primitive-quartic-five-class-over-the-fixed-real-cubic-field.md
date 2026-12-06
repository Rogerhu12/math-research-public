# 原负项在固定六次域上的精确五类群消费者

沿用[辅助五处伴随](2026-12-06-the-exact-ell-five-elliptic-companion-of-the-original-negative-weight-four-form.md)的 $p,\delta,B_p$。设 $c=\sqrt[3]2$ 取实根，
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
