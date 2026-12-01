# R1682　原相对 Frobenius 商的整三次相位与无源首位参数的有理 Hensel 判据

2026-12-01。保持 R1636、R1651、R1666、R1676、R1679、R1681 的原 $p=6k-1\equiv11\bmod12,\ p>37$、$W=W(\overline{\mathbf F}_p)$、Witt Frobenius $\sigma$。$\Omega$ 的共同根与首位判据始终在原饱和 $\mathcal M$ 上，$V=I/pI$。先比较源、靶两张实际物理 good CM 图的整参数，再在同一节点控制 $\widehat\vartheta$。这两步共同给出实际有理盘的整核。它们不要求计算 $\kappa_{\rm src}$ 的第一位，也不以任一单独的超奇残数代替 whole 读数。

## 一、原相容商的两张物理形变图

记 $v_s(t)=v_{\rm src}(t)$、$v_t(t)=\mathcal S(t)$。两处 $t$ 各指其所标标准通用 Honda 形变基的自变量；本节先独立比较这两个基映射。原实际同源对应另在其源、靶参数 $u,u'$ 之间给出关系，不取 $u=u'$。两张 good 图的零截面是 (1636.6–8)、(1651.2) 的物理 CM 截面，一次系数分别为 $\kappa_{\rm src}$ 和 $B_1$。同一 good 物理模型
$$
 {\cal E}_v:\quad y^2=x^3+3a(v)v x+1-2a(v)^3,\qquad
 a(v)^3=1-v^3,\quad a(0)=1
$$
给 $j({\cal E}_v)=6912 v^3(1-v^3)$：分母中 $4(3av)^3+27(1-2a^3)^2=27$。因此两处 $v$ 的比较只需粗 $j$ 与所选的零截面，毋需把两处有向六基认作字面相同。

说明本比较为何来自同一原曲线。取 R1018.(11–14) 的实际 $Q$-线商，其闭超奇纤维是相对 Frobenius 后合唯一的椭圆曲线同构 $\alpha:{\cal E}_{s,0}^{(p)}\simeq{\cal E}_{t,0}$。原核即相对 Frobenius 核，而范数参数下该闭映射为 $T^p$。HT.(1–6) 正以源标记 $\iota_s$ 及其共轭给该商的靶标记 $\iota_t$，故 $\iota_t\widehat\alpha=\iota_s^{(p)}$；也可在闭纤维预合成忠实平坦的 Frobenius 核实。这是实际 $\alpha$ 及其形式映射，不从两条无标记曲线的 $j=0$ 推出。

对任一 $(p,t)$-幂零艺术商，把两张实际曲线分别沿源 $\sigma$ 共轭和原靶分类映射拉回；在此步骤，两通用基的自变量取同一个 $t$。$\mathcal F_{t,1}$ 定义在 $\mathbf Z_p[[t]]$，两带标记 $p$-可除群的规范同构在闭纤维诱导 $\widehat\alpha$。Serre–Tate 的带闭纤维同构全忠实性将此同构提升为两条椭圆形变的同构。这里忘去 prime-to-$p$ level，只为了取两条真正物理曲线的 $j$，不要求此同构把所选有向六基逐个固定。各艺术层上 $j$ 相等，故整形式幂级数 $j({\cal E}_{v_t(t)})=\sigma j({\cal E}_{v_s(t)})$。令 $Z=v_t(t)^3,\ Z'=(\sigma v_s(t))^3$，则 $(Z-Z')(1-Z-Z')=0$ 且第二因子在零截面为一。首项非零得
$$
 v_t(t)^3=(\sigma v_s(t))^3,\qquad
 v_t(t)=\chi\,\sigma v_s(t),\quad\chi\in\mu_3,\qquad
 B_1^3=(\sigma\kappa_{\rm src})^3. \tag{1}
$$
确实两参数均为 $t$ 乘单位，商的立方为一，因三可逆必是其常数项。无需定 $\chi$。R1681 给 $\kappa_{\rm src}\in W(\mathbf F_{p^2})^\times$；(1636.8) 的 $\beta_{\rm src}=-\kappa_{\rm src}^3/3$ 因而满足
$$
 \beta_{\rm src}B_1^3=-N_{W(\mathbf F_{p^2})/\mathbf Z_p}
                  (\kappa_{\rm src})^3/3 \in\mathbf Z_p^\times . \tag{2}
$$

## 二、原 raw normal 的整精度

记 $d=p-1,\ e=p^2-1,\ L=p^2d$。此处使用 R1666 §1 同步运输了 level、节点、Weil 与 $\Omega$ 的标准 $\kappa_H=1$ 图。在 (1477.9–10) 的原未改轴上 $q$ 是该核线实际非零 level 参数，$t$ 是所标真实商的标准 Honda 靶参数；(1546.6–9) 将 $t+q^d$ 的尾送入 $(q^L)$。同一个 $q,t$ 上，(1563.5–9) 取 $\widehat\vartheta\in W^\times$ 并有 $t-\widehat\vartheta q^d\in(q^L)$；原 $c_1$ 处使用 (1563.26) 后的 good 图，保留 $u_b=v_tu_F,\ H_b=v_t^m H_F,\ \nu_F=-v_t^2b^{-2}\nu_b$。这些是物理模型及微分的运输，不更改该 raw $q$ 或标准 $t$。两式在完整系数环
$$
             W[[q,w_{\rm node}]]/\big((qw_{\rm node})^e-p\big)
$$
同时成立。于高度一素理想 $(q)$ 局部化，$w_{\rm node}$ 是单位，$v_q(p)=e$。故 $v_q(\widehat\vartheta+1)\ge L-d=de$，对 $W$ 常数即得
$$
             \widehat\vartheta\equiv-1\pmod {p^{p-1}W}. \tag{3}
$$
本式只在上述同一标记下使用。HT.(22–24) 的未指明物理再参数可有真实首 $p$ 项。这里并未把真正 Hodge 微分乘子、物理 $v_t(t)$ 或实际 $\nu(\Omega)$ 置为常数。

设 $A_\diamond=B_1\widehat\vartheta,\ \ell=(\beta_{\rm src} A_\diamond^3)^{-1}$。由 (2–3) 有
$$
 \ell\equiv 3/N(\kappa_{\rm src})^3\pmod {p^{p-1}W},\qquad
 \bar\ell=-3A_1^6,\qquad
 N(\kappa_{\rm src})\equiv-A_1^{-2}\pmod p. \tag{4}
$$
中式是 R1676 同一积分的两个纯输入比较；末式用 $\mathbf F_p^\times$ 上立方可逆。因此 $\ell\bmod p^2$ 来自 $(\mathbf Z/p^2)^\times$，而
$u_\ell=\overline{(\ell/[\bar\ell]-1)/p}\in\mathbf F_p$。没有声称 $u_\ell=0$。

## 三、原饱和格上只用有理核判定共同的下一位

取 (1636.24) 的非零有理共同根 $w_0\in\mathbf F_p$。$y_0=\bar\ell w_0\in\mathbf F_p^\times$，$x_0=w_0/\bar\beta_{\rm src}$，
$D=\bar\beta_{\rm src}^{-1}R_0'(x_0)$。把原 $\widehat x$ 选为 $\widehat x_y=A_\diamond^3[y_0]$，使 (1651.5) 的整参数严格为 $[y_0]\in\mathbf Z_p^\times$。对 (1651.5–14) 的整核仍取
$$
 \Psi_y(X)=\sum_{i=1}^k\binom{p+3/2}{3i}[y_0]^i X^{i-k}
   F(X)^{p+1+3(k-i)}/G(X)^{3(k-i)}.
$$
$F,G$ 是原有理 Gauss 初值，至 $X^{k-1}$ 的分母均为 $p$ 单位；整数 $i=k$ 的真实常项仍在。因而整 $K_\pm=\mathrm{pp}_{\le0}((1-X)^{-1/3,-2/3}\Psi_y)$ 逐项在 $\mathbf Z_p[X^{-1}]$，$W_+=bK_+(1-b^3),\,W_-=b^2K_-(1-b^3)$ 是同一条 $\mathbf P^1_b$ 上的有理系数核。这里仍须乘实际 $\nu_\pm$、读三个 CM、全部 SS 的 $a_{-1}W+a_{-2}W'$ 及无穷处有限行；$\Omega$ 和各标记无需逐个定义于 $\mathbf F_p$。记
$$
 N_y=-\bar K_\diamond\{\overline{C_\star(\widehat x_y)/p}
                   +D_\star(x_0)\}+G_\star(x_0) \in V .
$$
$G_\star$ 逐项依 (1651.18)，保原高度二源、$m+p+1$ 槽和全上尾；$C_\star/p$ 先就同一 whole 格全求和后在 $I$ 内除。

由 $\widehat x_{\rm lit}=[w_0]/\beta_{\rm src}$，有
$\widehat x_{\rm lit}/\widehat x_y=\ell/[\bar\ell]\equiv1+p u_\ell\bmod p^2$。
R1679 的实际 Taylor 及未商恒等式遂给
$$
 \bar C_*^{-1}\overline{\mathbf F([w_0])/p}
       =N_y+u_\ell w_0D . \tag{5}
$$
$u_\ell w_0\in\mathbf F_p$，故存在共同有理 $c$ 使 $\mathbf F([w_0]+pc)\in p^2I$ 的准确判据是
$$
                   N_y^p-N_yD^{p-1}=0
                 \quad\hbox{于 }\operatorname{Sym}_{\mathbf k}^{p}V . \tag{6}
$$
证明是 $N_y+(c+u_\ell w_0)D=0$ 且 $c+u_\ell w_0$ 遍历 $\mathbf F_p$，再取全部线性因子的积。若 $D\ne0$ 且 (6) 成立，实际数字为 $c=c_y-u_\ell w_0$，其中 $N_y+c_yD=0$；若 $D=0$ 则须 $N_y=0$。 (6) 不再需要计算任何未知的 $\kappa_{\rm src}$ 首 $p$ 位；它在原全部 $V$ 上成立才给共同提升。R1672 的一般几何根只满足 $y_0=\bar\ell w_0$；此处的有理性另用了 $w_0\in\mathbf F_p$。未从整核的有理性推出指定 whole 向量使 (6) 非零。

来源：R1018.(11–14)、HS.(1–4)、HT.(1–6),(19),(22–24)、R1477.(9–10)、R1546.(6–9)、R1563.(5–9)及 §7、R1636.(6–8),(23–24)、R1651.(1–20)、R1666 §1、R1676、R1679、R1681。

## 独立核验及主定理来源

global_route 对冻结稿 9a71efe370203fa96dedbc0e6713322544a7ed38 全文独核 PASS，亲回读 R1018.13–15、HT.1–7/19/24、R1477 §1、R1563.5–9 与 R1666 §1。root 全文终核，另亲读 R1018 全文（特别实际商与闭纤维部分）、HT 札记及上述原节点公式。两个 versal 的独立自变量比较没有把同源上的源靶参数取相等；先有实际闭 α 和相容形式标记，才施形变全忠实性。于 (q) 的 W 常数赋值确为 e 倍 p 赋值，L−d=de；Norm 的两个负号、残立方可逆、Teich 乘法和 Taylor 的正号分别核准。核有理不等于 Ω 或其实际首 p 源下降，所有这些对象保持原值。

本篇 §1 使用的正是 [N. Katz, Serre–Tate local moduli, Theorem 1.2.1，印 p.143](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf#page=6)：在 p 与底理想幂零的层上，带指定闭纤维的阿贝尔形变由其 p-可除群形变控制，包括相容态射。root 已读取作者站该定理原文的检索摘录；直接 PDF 获取超时，不声称通读全篇。这里只用一般定理，未套普通曲线的形式环面坐标。全文纸证，无数学程序。
