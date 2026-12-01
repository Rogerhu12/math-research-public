# R1715　首次权二同余处的真实分歧格、全部饱和测试及首位进位

取 R1713–14 同一 $p$、$W$、原 Hecke 因子、原完整点对数 $v=xe+qye$ 和 $\mathcal M$。本篇取
$$
             v_p(S_p)=v_p\eta=1.                                  \tag{1}
$$
判定该分支可用 R1713 的满同源判别式和。目的为计算 (1) 下原 CM 同余分量的**全部**饱和 whole 输入及原共同首根处的整 Hensel 测试，包含 R1672 等深 $t=l=1$ 的情形。未证明候选在该分量必活跃，亦未假共同根不存在。全文纸证。

## 1. 两个物理 order 和一处原 periods 的准确饱和

记 $e_{\rm loc}$ 为 R1269 §4 的完整 $\bar\chi$ 因子幂等元，它与 deck 分次交换，属于 $\mathbb A^{\rm ev}$。事实上零主 Fitting 幂等元是 $\bar q^2$ 的多项式，提升唯一且为分次对合所固定。$e$ 仍是 R1268 的正则生成元，$e'=e_{\rm loc}e$。R1714 §5 的 $q$ 整关系在本因子中更准确为
$$
 f(q)=qH(q^2),\qquad H(Z)=Z^h+pU(Z),\quad \deg U<h,\quad U(0)\in W^\times.
                                                                    \tag{2}
$$
证明：本原 CM 的零主链长度为 $2h+1$，(1) 迫 $h\ge1$。$1,q,\ldots,q^{2h}$ 为整基，分次对合 $q\mapsto -q$ 保持首一关系的理想，首一性使 $f(-X)=-f(X)$；约化关系恰为 $X^{2h+1}$。又 $H(0)W=f'(0)W=\eta W$，得 (2)。设 $\gamma=\eta/H(0)\in W^\times$。$\operatorname{Ann}(q)=W H(q^2)$，故在实际正则格内
$$
 g=\gamma H(q^2)e',\qquad
 e_{\rm loc}w=\gamma q\,\frac{H(q^2)-H(0)}{q^2}\,e',              \tag{3}
$$
其中右侧商是先在多项式环整除，$w$ 为 R1672 的 $qw=g-\eta e$ 真负前驱。由 $q$ 在负格单射，(3) 的第二式唯一。$w$ 的其它局部因子模 $p$ 为零，不能把这些因子在首 $p$ 位也删去。

正偶因子是 $W[Z]/(ZH)$，$Z=q^2$；模去 $Wa_{\rm CM}$ 得
$$
       R=e_{\rm loc}\mathcal R=W[z]/H(z),\qquad z=q^2\bmod Wa_{\rm CM}.
                                                                    \tag{4}
$$
$H$ 是 Eisenstein，故 $R$ 是一处全分歧扩张的整数环，$z$ 是统一元，$z^h=-pU(z)$、$U(z)$ 是单位。也可从首一 Eisenstein 和剩余域 $k$ 直接验证：整环有限平坦，唯一极大理想 $(p,z)=(z)$，一维正则局部环即 DVR。$h=1$ 时 $R=W$，仍保同一 $z$。这是整个原局部伴随因子，未将不同特征零分支先行独立归一。

置 $X_0=e_{\rm loc}(x\bmod Wa_{\rm CM}),\ Y_0=e_{\rm loc}y$，它们来自 R1224.(3) 的**同一**归一化原实际点对数。相应 period 理想 $I_\chi=(X_0,Y_0)\subset R$。若两者都零，则这一整个因子的所有 $\mu$、$\mu^{\rm sat}$、$\mathcal M$ 测试均为零，无下列“首项单位”。若活跃，取
$$
 j=\min(v_zX_0,v_zY_0),\quad X=X_0/z^j,\quad Y=Y_0/z^j,\qquad I_\chi=z^j R,
                                                                    \tag{5}
$$
零坐标的赋值取无穷。至少 $X,Y$ 之一为 $R$ 的单位。R1268.(20),(25–30) 的原整映射和实际格给
$$
 e_{\rm loc}M=R(Y_0,-X_0),\qquad
 e_{\rm loc}M^{\rm sat}=R(Y,-X),\qquad
 (e_{\rm loc}M^{\rm sat})/(e_{\rm loc}M)=R/z^jR .                \tag{6}
$$
第一式是同一 even-Hecke 轨；第二式按定义把 $R^2$ 与其分式域中的同一直线相交，因为有一单位坐标，恰有 (6)。幂等直分与上述 $W$ 饱和相容。$j=uh+v_0,\ 0\le v_0<h$ 时，$W$-Smith 指数有 $v_0$ 个 $u+1$，其余 $h-v_0$ 个 $u$。因为 $z^jR=p^u z^{v_0}R$、$pR\subset z^{v_0}R$，且 $R/z^{v_0}R$ 的 $k$ 维数正是 $v_0$。

在原整嵌入 $\Phi(r,s)=q^2re+qse$ 后，取 $X,Y$ 在 $R$ 中的标准次数 $<h$ 提升，式子分别与该提升无关，因为 $qH(q^2)=0$。以下给真实 whole 的一组 $W$-基
$$
 J_i=\Phi(z^iY,-z^iX)
     =(q^{2i+2}Y(q^2)-q^{2i+1}X(q^2))e',\qquad 0\le i<h,
 \qquad \Omega_i=-d_\zeta\,\iota J_i .                            \tag{7}
$$
$\Phi$ 在原 $\Lambda$ 有本原像，R1268.(32) 的真余切运输及 R1224 的整对数消去给 (7) 每一行都消去原 MW；没有将未饱和格的 $z$ 除法误当算术 Frobenius 除法。由于 R1269.(2),(4) 将 $(X_0,Y_0)\bmod z$ 的两坐标准确识别为 $b_0,b_1\bmod\eta$（任意允许的 $y$ 提升相差 $\eta$），在 (1) 的活跃支
$$
 j=0\ \Longleftrightarrow\ l=0,\qquad
 j\ge1\ \Longleftrightarrow\ l=1 .                                \tag{8}
$$
两种情形用同一 (5)，$j$ 由整个原 periods 给出，不能由 $l=1$ 猜其准确值。

## 2. 顶行及所有低格的真实 Abel 读数

记 $\bar X_0'=[z^0]\bar X,\ \bar Y_0'=[z^0]\bar Y$，系数指标准次数 $<h$ 展开；二者至少一单位。由 (2),(3),(7) 的末槽有
$$
 \overline{J}_{h-1}=\bar\gamma^{-1}
       (\bar Y_0'\bar g-\bar X_0'\bar w)\ne0,\qquad
 \bar q^2\bar J_i=\bar J_{i+1},\quad
 \bar q^2\bar J_{h-1}=0 .                                        \tag{9}
$$
特别在 $t=l=1$，(9) 仍给一个明确且本原的真饱和母/前驱组合，无须把 R1672.(2) 原有的 $H_v$ 项私自删除。对原归一 $\Omega_i$ 用 R1674 §3 的同一 $A_j(y)$。记 $R^0_+(r;y)$、$R^0_-(r;y)$ 分别是 $R_0(y;\Omega_{\Phi(r,0)})$、$R_0(y;\Omega_{\Phi(0,r)})$ 的两个原线性泛函（$\Phi$ 在本因子，$y$ 变量按原有标记运输）。在两者的母输入可直接用
$$
 [T^{n-i}]\,(f^5/h_0^2) S_{j}(b(X(T)))\,\binom{3/2}{3i}
$$
及原整外尺度、$1\le i\le n$，这里 $h_0$ 为 R1674 的周期，不是 (2) 的半链长。整个首层测试等价于一条有 $h$ 个**指定**系数的恒等式，见下一节。只取顶行时 (9) 中的正/负 scalar 仍来自原 $X_0,Y_0$，不可任意挑选。

进一步，在原 P3 成立且排除 R1672 固定有理证书的有限坏素数后，(9) 这条真实饱和末行的首层 Abel 多项式非恒零，包含 $t=l=1$。确实 (9) 给非零母/前驱组合，R1672.(4) 的线性 profile 恒等式适用于其两个实际端：按原单位规范，它读
$\sum_{i=1}^n\binom{3/2}{3i}y^i[T^{n-i}](f^5/h_0^2)(c_+A_1h_0+c_-D_*)$，
其中 $c_+,c_-$ 至少一项非零，$T=X(G/F)^3$ 为原切向一变换。若 $c_-=0$，常项即非零；否则多项式为零、上述二项系数皆单位，迫 $D(r)\equiv cG\bmod X^n$，R1672.(5–9) 的固定有理六次差分证书已对任意 $c$（含零）排除。这里不重做该证书，也不假 P3 由 whole 自动成立。故在这新增等深支非零共同首根至多 $n-1$ 个；仍未确定指定根是否消失。

## 3. 一次整转置及完整首位进位

设 $\ell_H(r)=[z^{h-1}]\operatorname{rem}_H r$；它使 $R$ 成整 Frobenius 代数。具体写 $H(z)=\sum_{i=0}^h H_i z^i$，$H_h=1$，则 $1,z,\ldots,z^{h-1}$ 的对偶基为
$$
 V_j(z)=\sum_{i=j+1}^{h}H_i z^{i-1-j},\quad 0\le j<h .
$$
由度数，$\ell_H(V_j)=\mathbf1_{j=0}$。又 $zV_j=V_{j-1}-H_j$，其中 $V_{-1}=H=0$ 于 $R$；在检验 $\ell_H(z^iV_j)$ 的 $i\le h-1$ 窗，遇到的常数补只乘至多 $z^{h-2}$，读数全零。故 $\ell_H(z^i V_j)=\delta_{ij}$，$h=1$ 也直接成立。对任意两个原物理行泛函 $L_\pm$ 置
$$
 \mathcal P_\pm(L)=\sum_{i=0}^{h-1}L_\pm(z^i)\,V_i(z).
$$
这在 $W,W/p^2,k$ 上都给 $L_\pm(r)=\ell_H(r\mathcal P_\pm(L))$。由于 $V_i\bmod p=z^{h-1-i}$，全部首层 $\Omega_i$ 在 $y_\star$ 消失恰等价于
$$
 \bar Y\mathcal P_+(R^0)-\bar X\mathcal P_-(R^0)=0
                     \quad \text{于 }k[z]/z^h.                     \tag{10}
$$

对**真共同首根**，在实际粗盘固定同一首位提升和同一 Hensel 标量，沿 R1651、R1673–74 的整规范，以 $C_{\star,\pm}$ 表原完整尖首项、$D_{\mathrm{SS},\pm}$ 表其全 SS 双/简单槽、$G_{\star,\pm}$ 表剩下全高/临界/GH项。它们取在 $\Omega_{\Phi(r,0)}$、$\Omega_{\Phi(0,r)}$ 上，$C_\star$ 保到模 $p^2$。记 $K'=\widehat K_\diamond$，定义下列整行至模 $p^2$
$$
 L_\pm^{\rm int}(r)
 =-K'\{ C_{\star,\pm}(r)+p\widehat D_{\mathrm{SS},\pm}(r)\}
                  +p\widehat G_{\star,\pm}(r).
                                                                    \tag{11}
$$
后两行只需其剩余；乘 $p$ 后即为 $W$-线性，不需要乘法 Teich 与加法相容。原规范在这些 $\Phi$ 输入上固定物理提升，故 (11) 线性。这里的线性有原式来源：R1651.(9–10) 的 $D_{\mathrm{SS}}$ 是同一个 $W/p^2$ 线性普通有理微分的全 SS 留数，外输入系数不作 Frobenius；R1651.(11–14) 的 $C_\star$ 是该微分的首位 Fourier 行。R1651.(18) 的 $G_\star$ 只对 $g_\Omega$ 作固定乘子及系数抽取，而 R1683.(2–4) 将 $g_\Omega$ 的整提升写成对 $\widetilde S$ 字面线性的 $\rho=-F^{p+1}z^2b^{-2}\widetilde S(b)\,dz$ 经固定变换。因此两剩余行确为 $k$ 线性，乘 $p$ 后取任意整系数提升才给所称 $W/p^2$ 线性。R1683.(9) 记录系数 Frobenius 与该行不交换的误差，不表示输入为半线性。改变 $K'$ 的首 $p$ 位在最终真 whole 的完整 $C_\star$ 上多出 $p^2$，不在单个 ambient 行假定这个整除。$\Theta_H$/SS/cusp 的诸项在 R1673.(16),(19) 或 R1678 的来源可合计代入，须留同一 $G_\star$；(11) 只在 (7) 的总和上除 $p$。

取次数 $<h$ 的标准 $X,Y,\mathcal P_\pm(L^{\rm int})$，在多项式环先作
$$
 F(z)=Y(z)\mathcal P_+(L^{\rm int})(z)
           -X(z)\mathcal P_-(L^{\rm int})(z)=F_<(z)+z^h F_>(z),
 \quad \deg F_{<}<h,\quad\deg F_{>}\le h-2.                          \tag{12}
$$
$h=1$ 时令 $F_>=0$。所有 (7) 为 whole，且在真共同根 $L_i^{\rm int}\in pW/p^2$ 对全部 $i$ 成立，故由上面的完美性 $F_<\equiv0\bmod p$。将 $z^h=-pU$ 代入一次，第二次约化只乘 $p^2$。于是全部下一位以一条明确的剩余多项式给出
$$
 \boxed{\quad N_\chi(z)=
     \overline{F_</p}-[\,\bar U\bar F_>\,]_{<h}
   \in k[z]/z^h,\qquad
 N_\star(\Omega_i)=[z^{h-1-i}]N_\chi(z).\quad}                   \tag{13}
$$
第二式以 $F$ 在 $R/p^2$ 取余、在**真可除的整合计**内除 $p$、再用 $\ell_H$ 证明。$\bar U(0)=\overline{\eta/(p\gamma)}$ 是有源单位；它只乘实际 $F_>$ 的相应槽，不能据此断言 $N_\chi$ 非零。删掉 (13) 的第二项通常是把 $R/p^2$ 错当 $W_2[z]/z^h$。即使 $j$ 很大已由 (5) 消去，也不可删这一个真正的 $\chi$ 因子首位进位。

设 $L_\pm^\partial$ 是在同一个有理粗盘参数处对 $R^0_\pm$ 的真 Hensel 导数，含 R1676/79 的变量变化常数，定义
$$
 D_\chi=\bar Y\mathcal P_+(L^\partial)-\bar X\mathcal P_-(L^\partial)
       \in k[z]/z^h .
$$
全 $\Omega_i$ 下一位约束准确是 $N_\chi+\delta D_\chi=0$，$\delta$ 必为原盘允许的同一个标量（真有理粗盘用其 $\mathbf F_p$ 结构）。若 $D_\chi=0$ 要求 $N_\chi=0$；若 $D_\chi\ne0$，各系数在同一个允许标量上必须相合。例如每个系数对的二阶行列式都须消失；在扩张剩余域还保比例属于允许的标量线。这里比对的是整条真实 ramified 因子的 $h$ 项，不能将 $\delta$ 放宽成 $k[z]/z^h$ 的乘子。特别 $h=1$ 且 $D_\chi\ne0$ 时，按 R1685 的原 $\mathbf F_p$ 下降，该活跃因子独自总可取 $\delta=-N_\chi/D_\chi\in\mathbf F_p$；它的导数商为零。此时必须比较其它实际因子共用同一个 $\delta$ 的失配，或另外得到某处 $D_\chi=0,\ N_\chi\ne0$，不能以 Eisenstein 常项单位排根。所有其它 Hecke 因子的 whole 条件及 (1) 以外的同深、深分支照原式保留。本文未算出指定根处 (13) 与 $D_\chi$ 的失配。


## 审核记录

冻结原稿 0d2dac8db5b358c81638e77dee13aba278f0e8a2；global 全文、O2 全文重点 §§1、3 独审，global 另核新增顶行非恒零段；root 全文与 R1268/R1269、R1651/R1683 原线性行、R1672 完整有限证书终核。实际整合计内除 p、Eisenstein 一次进位、同一允许 Hensel 标量及 h=1 边界均保留。数学不依有限探针；O0–O6 全 OPEN。
