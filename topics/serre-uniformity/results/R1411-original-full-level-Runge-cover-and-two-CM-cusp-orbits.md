# R1411　四条固定 Mordell 序列同指标的细水平 Runge 曲线、双 CM 惯性轨与尖点线性系

**已证明：原曲线、完整尖轨、Runge 门与几何分离。统一的小高度分离仍待。**

2026-11-29。令 $d=19,43,67,163$，$K=\mathbf Q(\sqrt{-d})$，$K_0=\mathbf Q(\sqrt{-3})$，$M=M_d:y^2=x^3+27d^3$，$G=G_d$ 为 R1337 的整生成元，$A=A_d$ 为判别式 $-d^3$ 的固定 CM 参考。对充分大素数 $p$，若 $B_p(G)=Z^p>1$，则有下述几何连通的 $\mathbf Q$ 曲线 $Y$ 及真有理点 $P_*$。其 $j$-极点至少有 $(p-1)/2+1$ 个有理 Galois 轨，而 $j(P_*)$ 的全部分母和无穷位总数为 $O_d(p/\log p)$。固定 $p$ 和真实 Weil 乘子类时，Runge 定理有效地给出使分母支集加无穷位少于尖轨数的**全部**有理点，容许支集随点改变。乘法源 $M$ 在 $p$ 的普通及超奇异两种情形均涵盖。本文给出随 $p$ 的几何次数、各惯性轨及一族在实际点可分离的完整线性系。固定曲线的有效有限性尚未给出排除全部充分大 $p$ 的高度界。

## 1　有理标记及真正连通的两重拉回

[R1336 §§1–4](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) 从该完幂给同一 $F/\mathbf Q$ 的实际辛模六同构以及某个模 $p$ 同构 $A[p]\simeq F[p]$，并给 $p$ 在 $K$ 惰性。用前者取 $X=X_A(6)$；该篇的 $f:X\to M$ 是十二同源的平移，$j=J\circ f$，$J(W)=(-4x(W)/d)^3$。$J$ 的唯一极为 $O_M$、阶六；$f$ 无歧，因此其十二个原像恰为 $X$ 的十二个几何尖。在适当选择的标记处 $f$ 值为 $\varepsilon pG$，$\varepsilon=\pm1$ 是 R1336 §1 为辛模六选定的号。

固定上述模 $p$ 同构的 Weil 乘子 $\delta\in\mathbf F_p^\times$，令 $C$ 为在该 $X$ 上同时标此乘子的模 $p$ 全水平曲线，记 $\pi:C\to X,\ g=f\pi$。改变模 $p$ 同构的标量把 $\delta$ 乘以平方，因而需要时取两个平方类的代表即可。每个 $C$ 是 $\mathbf Q$ 上规定乘子的扭式，在几何上是一个 $X(6p)$ 连通分量。$\pi$ 的几何群是 $\mathrm{SL}_2(\mathbf F_p)$：保六标记把共同的 $\{\pm1\}$ 已除尽，相对群中模 $p$ 的 $-I$ 仍非平凡。由中国剩余定理和全水平曲线的尖参数，$\pi$ 只在原十二尖处以指数 $p$ 分歧。取
$$
             Y=C\times_{\,g,M,[p]}M,\qquad
             P_*=(\text{上述真实标记},\,\varepsilon G).
$$
在 $\overline{\mathbf Q}$ 上，先把 $[p]$ 沿 $f$ 拉回到 $X$，其 $M[p]$-覆盖仍连通：两原扩张是 Galois、次数 $p^2,12$ 互素。再与 $\pi$ 合成，公共子扩张的群既是阿贝尔 $p$-群又是完美群 $\mathrm{SL}_2(\mathbf F_p)$ 的商，故平凡。由此 $Y$ 几何连通；$Y\to C$ 为次数 $p^2$ 的有限 étale 态射，$Y$ 光滑射影。设 $D=\deg g=12p(p^2-1)$，则
$$
\begin{gathered}
 \#\operatorname{Cusp}(C)=12(p^2-1),\quad
 g(C)=1+6(p^2-1)(p-1),\\
 \#\operatorname{Cusp}(Y)=12p^2(p^2-1),\quad
 g(Y)=1+6p^2(p^2-1)(p-1),\quad
 \deg(j|Y)=6p^2 D .
\end{gathered}                                                   \tag{RG.1}
$$
前两个属公式分别由 Riemann–Hurwitz 用 $g(X)=1$ 及上述无歧覆盖得到。所有 $Y$ 尖的 $j$ 极阶都是 $6p$。

## 2　两种 CM 分解下的完整尖轨

选取一个几何六尖及其原始六向量代表。在此尖上，$C$ 的标签是 $0\ne v\in\operatorname{Hom}(\mu_p,A[p])$：在 Tate 尖取恒等分量内 $\mu_p$ 的包含并经标记反运。给定非零包含，余下标记由尖的幺幂惯性等同；数目 $p^2-1$ 正好是相对次数除以 $p$。更换六向量的代表只共同改变向量号，不改变下文范数。第二个标签是实际 $w\in M[p]$，因为 $g$ 将尖送至 $O_M$。若 $\chi$ 为模 $p$ 圆分角色，Galois 在两个标签上作用为 $\chi^{-1}\rho_A,\rho_M$，在第一个标签还可有上述选择代表的号。

取 $A[p]\simeq\mathbf F_{p^2}$ 的 CM 坐标；对 $M[p]$ 取 $R_0=\mathcal O_{K_0}/p$ 的秩一坐标。范数 $N_A,N_0$ 分别为二次有限域范数和二次 étale 代数范数。非 CM 域自同构的行列式是 $-1$，而乘法的行列式正是范数。由两个 Weil 行列式都是 $\chi$，得
$$
 h(v,w)=N_A(v)N_0(w),\qquad
 h(\gamma(v,w))=\epsilon_K(\gamma)\epsilon_{K_0}(\gamma)h(v,w).       \tag{RG.2}
$$
其中 $\epsilon_J$ 是二次域 $J$ 的角色。单取向量的额外符号范数一。非零 $h$ 全部出现，因为两个单位群的范数均满。

以下所用惯性全逐点固定六尖：这十二个点的正规定义域固定，排去其有限分歧素数。两曲线在各大 $p$ 都好。在未歧底上，超奇异的惯性是满二级基本角色（另一嵌入给其 $p$ 次幂）。普通情形惯性半单部分为 $\chi,1$；CM 分裂 idempotent 使两线本身稳定，因而在此已为对角。具体地，好普通约化的 connected–étale 序列给一个惯性平凡的秩一 étale 商；两个 CM idempotent 将序列分裂为稳定直和，再以行列式为 $\chi$ 确定另一轴，故这里没有未付的幺幂项。参见 [Serre，*Propriétés galoisiennes des points d’ordre fini des courbes elliptiques*，Invent. Math. 15 (1972)，§§1.11–1.12，Propositions 11–12](https://www.college-de-france.fr/media/jean-pierre-serre/UPL5874918517843398173_Serre_proprie_te_s_galoisiennes_des_courbes_elliptiques.pdf#page=16)。CM 型判据给 $A$ 超奇异、$M$ 的型由 $p$ 在 $K_0$ 的分解给出。

* 若 $p$ 在 $K_0$ 惰性，一个 $p$ 位的惯性作用在两坐标上的乘法元为 $(a,a^{-1})$ 或 $(a,a^{-p})$，其中 $a$ 遍历 $\mathbf F_{p^2}^\times$。确实两套二级角色是同一惯性上的两个可能嵌入，而 $\chi^{-1}$ 将第一套改为另一嵌入的负一次幂。$K\ne K_0$，故存在一个全局元素只反转 $K$。以它共轭这组惯性，第一轴乘法元变成 $a^p$，第二轴不变。两图相除生成 $(\ker N_A,1)$，再乘原图便得全部
$$
     \mathcal T=\{(a,b)\in\mathbf F_{p^2}^\times\times R_0^\times:
                              N_A(a)N_0(b)=1\}.
$$
该群固定母尖，在每个 $h\ne0$ 纤维上自由传递，各有 $(p^2-1)(p+1)$ 个标签。$w=0$ 时另有一个轨。
* 若 $p$ 在 $K_0$ 分裂，$R_0=\mathbf F_p\oplus\mathbf F_p$，$N_0(b,c)=bc$。一个惯性图在三坐标为 $(a,N_A(a)^{-1},1)$，可互换后两轴。以仅反转 $K_0$ 的元素共轭，得到 $(a,1,N_A(a)^{-1})$。两图生成上述同一个 $\mathcal T$（任选 $a$ 后用两图之比调任一互逆标量）。非零 $h$ 纤维仍自由传递，各有 $(p^2-1)(p-1)$ 个标签。$w$ 非零而 $N_0(w)=0$ 的两条轴各为一个 $\mathcal T$ 轨：给定第一坐标及非零轴坐标的变换，另一轴的乘法元可任意补足范数条件。$w=0$ 单独一轨。原分母落在轴上的可能性被保留。

故完整的有理尖轨只可能进一步按母尖的置换、(RG.2) 的号及分裂两轴的交换拼合。总数 $r_{\mathbf Q}$ 至少为 $(p-1)/2+1$。每一对非零范数值 $\{h,-h\}$ 在全部十二母尖上合计至多 $24(p^2-1)(p+1)$ 点；全部 $h=0$ 标签也有同阶数上界。以上满惯性子群是由实际同一 $G_{\mathbf Q}$ 的惯性及其共轭生成，未假设两个 CM 挠域线性无交。

## 3　完整支集的有效 Runge 门及另一指标的区别

[R1396 §3](R1396-original-adjacent-primitive-divisors-and-two-global-roots.md) 的高度估计本身对一切大 $n$ 成立；此处仅需 $\log B_n\le n^2\widehat h(G)+O_d(1)$，直接由 $h(x(nG))=2n^2\widehat h(G)+O_d(1)$ 得到。因此 $\log Z\le p\widehat h(G)+O_d(p^{-1})$。记 $k=\omega(Z)$，则 $Z\ge k!$，且 $\log(k!)\ge (k/2)\log(k/2)$ 于 $k\ge4$，从而 $k\ll_d p/\log(2p)$。该估计使用每个分母赋值已经是 $p$ 的倍数。由 R1336 §2，在 $2,3,d$，$j(P_*)$ 整，在其余位分母恰是 $B_p$ 的全部素因子；取 $S=\{\infty\}\cup\{q:q\mid Z\}$。即使把固定有限个模型坏位加入，仍有 $|S|<r_{\mathbf Q}$ 于一切充分大的 $p$。

对于给定 $C,Y,j$，因而能有效确定
$$
   \bigcup_{S'\ni\infty,\ |S'|<r_{\mathbf Q}}
       \{P\in Y(\mathbf Q):j(P)\in\mathbf Z[S_{\rm fin}'^{-1}]\}.
                                                                    \tag{RG.3}
$$
这是 [Aaron Levin，*Variations on a theme of Runge*，JTNB 20 (2008)，Theorem 1.3 (Bombieri–Sprindžuk)，p.387](https://www.numdam.org/item/10.5802/jtnb.634.pdf#page=4) 于固定数域 $\mathbf Q$ 的特例，$r_{\mathbf Q}$ 是极点支集的有理不可约分量数。原标记点 $P_*$ 在该有限集中。各固定 $p$ 的曲线及有理函数由全挠方程、固定乘子分量与上述有限等化子决定，均为代数数据。

原各分母处确在尖的好纤维上：可从一开始去掉 $f,X,M$ 的固定坏位（R1336 §2）；全水平良模在 $6p$ 外，CM 扭的分歧支撑只再增加固定坏位。$q=p$ 也不是原分母：$M$ 有非零有理二挠，大奇 $p$ 处好约化且 $\#M(\mathbf F_p)$ 偶，Hasse 区间中唯一可为 $p$ 的倍数的是 $p$，故 $p\nmid\#M(\mathbf F_p)$；整 $G$ 的有穷约化不会被 $[p]$ 杀掉。于是 $q\mid Z$ 时图在 $q$ 处保持，$\bar w=\varepsilon\bar G$ 是非零 $p$ 挠，$[p]$ 有限 étale。这些位每个至多占一条有理尖轨：在所选几何 $q$ 位，规范化的标记约到某个尖，别的选择给其 Galois 共轭。在普通情形亦要保留 $\bar w$ 落非零轴的可能。

异指标 $r\ne p$ 有两个不同的比较。若以 $[r]$ 沿 $g$ 拉回，仍含真点，但对互异大素数 $r,p$，$I_p$ 满动 $v$ 而固定 $w\in M[r]$，$I_r$ 固定 $v$。$r$ 惰于 $K_0$ 时 $I_r$ 满动非零 $w$；分裂时其两种共轭惯性生成两个完整乘法轴。因此每个母尖的轨数至多二或四（含零向量）。若仍取 $[p]$，将基函数移为 $g-[a]G$ 以容纳该点，$a\equiv\varepsilon r\bmod p$，则所有第二尖标签在扭子 $[p]^{-1}(-aG)$。令 $L$ 为六尖正规域及 $\mathbf Q(A[p],M[p])$ 的复合域；次数素于大 $p$，因为两 CM 像在阶素于 $p$ 的 Cartan 正规化子内。$p\nmid a$，$G$ 为有理自由生成元，故 $-aG$ 在 $M(\mathbf Q)/p$ 非零，限制至 $L$ 后仍非零（限制再核心制为 $[L:\mathbf Q]$）。扭子在 $G_L$ 上的平移同态于是非零。其像受 $G_{\mathbf Q}$ 稳定；$M[p]$ 不可约，惰性时由满非分裂环，分裂时由两轴半 Cartan 和交换轴的自同构得到。故平移像为全 $M[p]$，在固定任一 $v$ 时已传递全部第二标签。这种平移不会保留 (RG.2) 的增长尖轨。

## 4　原有理点上的几何分离

在曲面 $\mathcal S=M\times C$ 写 $Y=([p]\operatorname{pr}_1-g\operatorname{pr}_2)^*(O_M)$，记号表示两个态射值之差。令 $m\ge1,\ n=2p^2$，取
$$
   \mathcal B=\operatorname{pr}_1^*\mathcal O_M(nO_M)\otimes
      \operatorname{pr}_2^*g^*\mathcal O_M(6mO_M).
$$
第二因子正是 $C$ 上 $m$ 倍 $j$ 极除子的线丛。$K_C$ 数值等价于 $(1-1/p)g^*O_M$，因两边次数由 (RG.1) 相同。因此 $\mathcal B(-Y)\otimes K_{\mathcal S}^{-1}$ 数值上是经有限态射 $(1,g)$ 从 $M^2$ 拉回的类；在以 $O_M$ 为主极化的两轴上，其有理对称矩阵为
$$
       \begin{pmatrix}
          n-p^2 & p\\[2pt]
          p &6m-2+1/p
       \end{pmatrix}.
$$
对角第一项 $p^2>0$，行列式 $p^2(6m-3+1/p)>0$。因此 ample：正定有理矩阵可有理合同对角化，清分母的正整倍是正次数两轴乘积极化在一条整矩阵同源下的拉回。交叉项可直接由 $([p]x-y)^*O_M$ 的极化矩阵 $((p^2,-p),(-p,1))$ 看见。特征零 Kodaira 消失给 $H^1(\mathcal S,\mathcal B(-Y))=0$，故
$$
  H^0(M,\mathcal O(nO_M))\otimes H^0(C,g^*\mathcal O(6mO_M))
      \longrightarrow H^0(Y,\mathcal B|_Y)
$$
满射。可先在 $\overline{\mathbf Q}$ 用消失，再由域基变换下降。

对任意 $k'\ll_d p/\log(2p)$ 条有理尖轨之并（可含零范数和实际各分母尖），在其上各施加 $\lceil(6+b)mp\rceil$ 阶消失，$b\ge0$ 固定，记得有理有效除子 $Z_0$。每轨的几何大小由 §2 至多 $O(p^3)$，故 $\deg Z_0\ll_{b,d}mp^5/\log(2p)$。两个有限投影给
$$
     \deg(\mathcal B|_Y)=(n+6mp^2)D.
$$
所以充分大 $p$ 时 $\deg(\mathcal B|_Y(-Z_0))>2g(Y)$，对所有 $m\ge1$ 一致。Riemann–Roch 或 Serre 对偶给在原非尖 $P_*$ 的求值满射。因此存在由上述**完整张积**限制的有理截面，同一截面满足全部这些几何 jets 并在原点非零。此处仅求代数存在，尚未有效控制避开求值超平面的最小系数高度。

## 5　混合尖与统一高度

复解析上记 $Y$ 对应的子群为 $\Gamma_Y\subset\overline{\Gamma(6p)}\subset\mathrm{PSL}_2(\mathbf Z)$。$Y\to C$ 为非平凡 étale 覆盖，宽仍全为 $6p$。包含 $\Gamma_Y$ 的任一同余群，其各宽都整除 $6p$，因而按 Wohlfahrt 定理包含 $\overline{\Gamma(6p)}$；后者正是同余闭包。也可在有限模 $l$ 上直接证：$\Gamma_Y$ 包含 $T^{6p}$ 的全部共轭，$T$ 为上三角基本平移。在 $\mathbf Z/l$ 中用中国剩余定理及整数幂可逐个素幂 $\ell^a\Vert l$ 得到参数在 $\ell^s\mathbf Z/\ell^a$ 的两种基本幺幂矩阵及其共轭，$s=\min(a,v_\ell(6p))$。$s=0$ 时基本消元生成全部 $\mathrm{SL}_2$；$0<s<a$ 时将主子群矩阵按两侧基本消元化为 $\operatorname{diag}(u,u^{-1})$，$u=1+x$, $\ell^s\mid x$。该对角等于
$$
 E_{12}(x)E_{21}(1)E_{12}(-x/u)E_{21}(-1)E_{21}(-x),
$$
仍在这些共轭的生成群中。$s=a$ 时主核平凡。因此任何这样的同余超群都包含所述主群的像。[Wohlfahrt，*An extension of F. Klein's level concept*，Illinois J. Math. 8 (1964)，529–535](https://doi.org/10.1215/ijm/1256059574)

若 $Y$ 上的一个仅在尖有极的模函数在任一尖的级数有统一代数整分母，先换尖并乘 $\Delta^m$ 清极，再用 Calegari–Dimitrov–Tang 定理就得到某同余群上的模形式。函数的稳定子包含该同余群及 $\Gamma_Y$，由上段该函数来自 $C$。这说明一种针对全展开的限制；有限阶 jets 和仅在特定非 $p$ 位的整性不受此推论直接排除。[Calegari–Dimitrov–Tang，*The unbounded denominators conjecture*，JAMS 38 (2025)，Theorem 1.0.1、Remark 6.3.1](https://www.math.uchicago.edu/~fcale/papers/UDC.pdf)

对朴素的分离乘积还有一个量化限制。固定非零 $h$，取全部十二母尖上 $N_A(v)N_0(w)=h$ 的标签。在该集合上两个边缘分别是全部 $C$ 尖与全部 $w\in R_0^\times$ 的均匀分布。对 $u\in\overline{\mathbf Q}(C)^\times$ 为 modular unit、$F\in\overline{\mathbf Q}(M)^\times$，$\operatorname{ord}(u)$ 的平均为零；第二投影 $Y\to M$ 在尖以指数 $p$ 分歧，所以
$$
  \operatorname{avg}_{h}\operatorname{ord}(uF)
   =\frac{p}{|R_0^\times|}\sum_{w\in R_0^\times}\operatorname{ord}_wF
   \ \le\ \frac{p\deg F}{|R_0^\times|}.
$$
若此整个范数纤维最少要 $R$ 阶，必有 $\deg F\ge R|R_0^\times|/p$。两种分解下 $|R_0^\times|$ 分别为 $p^2-1,(p-1)^2$。一般的系数高度估计不能据此独立给出相对于 $\log B_p\asymp_d p^2$ 的严格增益。§4 的混合线性系确能在几何上分离；从小高度核中选取在原点非零的截面仍需新的定量输入。单个短向量的存在没有这一保证，例如线性条件 $Hx_1+x_2=0$ 再加任意多个自由变量，若求值为 $x_1$，任何非零求值整解均有一坐标绝对值至少 $H$。全文纸面，未运行数学程序。
