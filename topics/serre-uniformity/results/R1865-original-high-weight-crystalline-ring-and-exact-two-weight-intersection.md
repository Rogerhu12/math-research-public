# R1865：原权 $2p$ 的坏 Hecke 整生成元、最小变形环与两个权的精确整体交

2026-12-04，Astra-serre-c6b3cebf-20261204。取 $p\equiv11\bmod12,\ p>37$，避开 R1580 固定权四的有限 Weston 例外。$K=\mathbf Q(\sqrt{-3}),\ W$ 为原未歧系数 DVR，$k=W/p,\ E=W[1/p],\ \varepsilon=\chi_{\rm cyc},\ \widetilde\omega=[\bar\varepsilon],\ m=(p-1)/2,\ D=2p-1$。R1268/69、R1714 的**完整**权二 CM 因子记 $A_l=\mathbb A_\chi$，$A_l/p=k[q]/q^{d},\ d=2h+1,\ M=q^2,\ \chi(q)=0$。原 pure 指 R1804/09 的真整格。以下不须先有指定共同根。

## 1　原整格在通常权 $2p$ 上的实现

取 R1809(1) 的 $L=(1-e)\mathcal V$，包括整非普通投影和镜图，$R=q_{\rm Tate}^{1/6}$。令 $\mathsf O F=(F(R)-F(-R))/2$。R1759 的换元 $\tau=6z$ 给通常 $\Gamma_0(36)$ 平凡字符尖形式，$z\mapsto z+1/2$ 正规化此群（可直接共轭矩阵，$36\mid c$ 且 $a,d$ 奇）。两臂的奇 Fourier 指标分别为 $1,5\bmod 6$。R1699(3) 给 $b\leftrightarrow v,\ e_\eta\mapsto i e_\eta$，故权 $2p$ 的共同因子 $e_\eta^{2p}$ 反号。正臂 $vQ(B)$ 与负臂 $vb^2Q(B)$ 的奇投影分别有核条件
$$
 tQ(B)+Q(1-B)=0,\qquad Q(B)+tQ(1-B)=0,\quad t=v/b,\quad B=(1+t^3)^{-1}.
$$
$1,t$ 在 $k(t^3)$ 上独立，两支不相交，故整个 $\mathcal V$ 的奇投影模 $p$ 单射。其整像本原。

记 $J$ 在正、负目标臂上分别乘 $\zeta_6^{j_0},\zeta_6^{-j_0}$。R1257(13)、R1809(6–7) 的回返在取奇后给 $\mathsf O r_0 C_\ell=J\, T_\ell\mathsf O$ 于惰性 $\ell$，其中 $\mathsf O C_\ell=T_\ell\mathsf O$ 是通常 Fourier 公式。取 $D_0$ 为一个固定对角矩阵，其正臂/负臂常数比为 $\zeta_6^{j_0}$。换臂时 $D_0^{-1}JT_\ell D_0=T_\ell$，分裂时 $D_0$ 与 $T_\ell$ 交换。对 $p$ 用同一换基，R1809(1) 保证先在真非普通 $W$ 格间整除 $p$。于是 $L_h=D_0^{-1}\mathsf OL$ 对通常好算子及 $X=T_p/p$ 稳定。与 R1804(1–2) 组合，$L_h/p^2$ 同构于整个原 pure 的模 $p^2$，usual $T_\ell$ 对应 $\ell^{-1}[\ell]^{m+1}\mathsf H_\ell$，而 $X$ 对应 R1809(7) 的 $-q(1+pd_1)$。行列式的整扭为
$$
 \Delta=\widetilde\omega^{m}\varepsilon^{p-1},\qquad
 \Delta(\ell)\equiv\ell^{-1}[\ell]^{m+1}\pmod{p^2},\qquad
 \det(\rho_l\otimes\Delta)=\varepsilon^D.
$$
所有 good 算子的标量为单位，故该模上的**实际整像**亦被辨认。

取 $L_h$ 的通常 good $W$-像在 CM 残余极大理想的直因子 $T_h$，同投影作用的格记 $L_{h,\chi}$。有限完备代数的幂等提升与前项辨认相容。在该因子模 $p$，R1268 的对偶正则模是 $(k[q]/q^d)^\vee$，以末系数配对知循环。提升循环元为 $v$，Nakayama 给 $T_h v=L_{h,\chi}$。若 $av=0$，交换性给 $aT_hv=0$，忠实性给 $a=0$。于是 $T_h\cong L_{h,\chi}$ 为正则模，它的整交换子正是 $T_h$。特别 $X\in T_h$，且 $\bar X=-q$ 生成其剩余代数，$1,X,\ldots,X^{d-1}$ 成整基。usual good 算子在特征零同时半单（平凡字符的 Petersson 自伴性），故 $T_h=W[X]$ 为约化代数，$X$ 恰有 $d$ 个互异几何特征值。按两臂取相反的符号给 involution，对分裂 good 不变、对惰性 good 与 $X$ 变号，因 CM 惰迹零而保该直因子。因此
$$
 T_h=W[X]/(XG(X^2)),\quad \deg G=h,\quad G\ {\rm monic},\quad G(0)\ne0. \tag{1}
$$
R1804(5) 的真 CM theta 给唯一零根。其它好系的 $a_p$ 全非零，一枚 $a_p$ 区分这个整格中所有不同特征系。CM 增广理想是 $(X)$，由在多项式环消 $X$ 算得同余理想为 $G(0)W$，余切模 $W/G(0)$。从根的乘积得
$$
       v_pG(0)=\sum_{\{\pm f\}}2(v_p a_p(f)-1),                 \tag{2}
$$
求和取全部非零几何特征值对。这个简单谱结论只断言于上述实际直因子。

## 2　两种局部 Hodge 型的整环和闭特殊纤维

在同一固定 determinant $\varepsilon^D$ 的不加条件本位 unframed 残余变形环 $U$ 上，令 $R_h$ 是 trivial type、HT $(0,D)$ 的 crystalline quotient，$R_l$ 是 R1714 原 type 经 $\Delta$ 整扭、HT $(p-1,p)$ 的 quotient。局部残余绝对不可约，惯性字符 $\omega_2^D,\omega_2^{pD}$。Savitt 的原类型计算给 $R_l=W[[B]]$。有
$$
 R_h\simeq W[[T]],\qquad I_h+(p)=I_l+(p)\text{ in }U,\quad
 I_i=\ker(U\to R_i).                                             \tag{3}
$$
用 Emerton–Gee Th.3.1.6 对 Conj.3.1.4 中 fixed determinant **crystalline** 循环的等式，及 Prop.1.1.3(1)。高端 $\operatorname{Sym}^{2p-2}$ 的 Jordan–Hölder 因子是 $1,\mathrm{St},\det\operatorname{Sym}^{p-3}$。乘 Dickson 多项式 $x^p y-xy^p$ 注入末项，商在 $\mathbf P^1(\mathbf F_p)$ 的评价为全部函数 $1\oplus\mathrm{St}$（在所有有理直线消失的多项式被它们的线性因子乘积整除）。前两 Serre weight 给诱导惯性指数 $1,p$，均不是该剩余类。末项指数 $1(p+1)+(p-3)+1=D$，唯一适用且重数一。低型经扭的 tame cuspidal 参数指数 $m(p-1)+m(p+1)=2pm\equiv1-p\bmod(p^2-1)$，共轭到 $p-1$；代数 $\det^{p-1}$ 约化平凡。有限尖 $\Theta(\omega_2^{p-1})$ 的两 Jordan–Hölder 因子是 $1,\det\mathrm{Sym}^{p-3}$。其 Brauer 特征在 split regular 上和零，中心为 $p-1$，在 nonsplit 特征根 $u,u^p$ 上代几何级数为 $-(u^{p-1}+(u^p)^{p-1})$，即该有限尖的字符。两特殊纤维从而具有同一 multiplicity-one 不可约循环，闭点 Hilbert–Samuel 重数一。

这里需要整正则。Kisin Th.1.2.2 给 unframed 非固定 determinant 的 generic fibre 等维二并且光滑，或用其 $1+w^{>0}=2$ 公式。固定 Hodge 及 inertial type 后 determinant 仅可变一个 unramified 单位；其在剩余单位附近有唯一平方根，扭此 unramified 平方根分裂该光滑变量。故 fixed determinant unframed generic fibre 等维一，$R_h$ 为 $p$-flat、约化、等维二维。固定 determinant 时，绝对不可约使 framed 比 unframed 另添三个形式光滑变量，所用循环等式的重数亦为 unframed 重数。可有限未歧扩剩余域，以一元 $T\bmod p$ 生成一维 $R_h/p$ 极大理想的一项 minimal reduction。令 $S=W[[T]]$。$R_h/(p,T)$ 长度有限，完备性给 $S\to R_h$ 有限。每个极小素商都二维，故 $S$ 均注入；约化性给 $R_h$ 对 $S$ 无挠。局部化于 $(p)$ 后是 DVR 上有限自由，故
$$
 \operatorname{rank}_{S}R_h=\operatorname{rank}_{k[[T]]}(R_h/p)
       =e_{(T)}(R_h/p)=1.
$$
中间等式是对一维 Noether 归一应用重数可加性，特殊纤维先可能有嵌入零维项仍成立。$R_h$ 因而嵌入 $\operatorname{Frac}S$，有限整且含正规 $S$，故等于 $S$。在原 $W$ 上的结论由 faithfully flat 下降正则性，再用相对切维一选参数。现在两特殊纤维平滑、约化、不可约，framed 同理；循环相同遂给相同定义素理想，faithfully flat 去 framing 得 (3)。

外源为 [Emerton–Gee, *A geometric perspective on the Breuil–Mézard conjecture*, Prop.1.1.3, Th.3.1.6](https://www.ma.imperial.ac.uk/~tsg/Index_files/refinedbm.pdf) 与 [Kisin, *The structure of potentially semi-stable deformation rings*, Th.1.2.2](https://people.math.harvard.edu/~kisin/dvifiles/licm.pdf)。原低型见 [Savitt, Th.6.23 勘正版](https://math.jhu.edu/~savitt/papers/pdfs/cdt_corrected.pdf) 及 R1708、R1714 对惯性与整格的核对。

## 3　全局最小 $R=T$ 及 CM Selmer 长度

在同一全局不加条件的固定 determinant 环，对 $2,3$ 加 R1714 最小条件、$6p$ 外未歧，在 $p$ 取上述一条局部条件，得 $R_i^{\rm gl}$。低问题经整扭 $\Delta$，其在 $2,3$ 未歧。高低 CM 点的残余识别用全局同一识别：对 $(a)$ 交换诱导两角，$N(a)(a^c)^D=a(a^c)^{2p}\equiv a[\bar a]^2\bmod p^2$，结合 R1687 的 Teich 归一；亦由 R1804(2),(5) 的真实 CM 迹与相同行列式得到。局部绝对不可约，识别的标量不改定义理想。由 (3) 沿局部限制拉回，及 R1714 的原低权 $R=T$，得
$$
                R_h^{\rm gl}/p=R_l^{\rm gl}/p=k[q]/q^{2h+1}.      \tag{4}
$$

另一方面 $T_h$ 的特征零 usual good 本征系给 Deligne 表示，稠密 Frobenius 兼有限 $W$ 格闭性给 $T_h$ 值连续伪迹；绝对不可约使之给真实表示严格同构类。各特征零点在 $p$ 晶体（实际 level 36），行列式 $\varepsilon^D$。在 $K$ 的 $2,3$ 处，如 R1714 §2 于 3 先扭去原 tame 二次惯性，2 处不用扭。剩余惯性平凡，若惯性仍非平凡，野部平凡，tame pro-$p$ 生成元的首非零项 $C$ 须有 $\operatorname{Ad}(\overline{\rm Fr}_w)C=Nw\,C$；2 处的 Ad 值为 $1$，3 处为 $1,-1$，与 $Nw=4,3$ 不合。3 处余下阶二惯性陪集仍如剩余，整个惯性阶四，最小；其余位同理按原未歧。各特征零点都满足全局条件，约化有限平坦 $T_h$ 上定义方程遂均为零。故 $R_h^{\rm gl}\twoheadrightarrow T_h$，因 good 迹生成。由 (4) 及完备 Nakayama，$W^{2h+1}\twoheadrightarrow R_h^{\rm gl}$（模 $p$ 有限局部，$p$-adic 与极大理想拓扑相同），与同秩自由的 $T_h$ 复合为同构。因此
$$
                          R_h^{\rm gl}=T_h.                       \tag{5}
$$

CM 比值 $\lambda_D((a))=(a/a^c)^D$，有限三角色约去。高 CM 局部环对 $T=T_\chi+\epsilon$ 给 $W[\epsilon]/\epsilon^2$ 的真切向，模 $p$ 非零是由于局部绝对不可约及 quotient 的可代表性。Kisin Th.1.2.2 对任意有限局部 $E$-代数成立，包括 $E[\epsilon]/\epsilon^2$：忘 $\epsilon$ 后为晶体自扩张，其 CM 角的 pullback/pushout 仍晶体。对角项在 $H_f^1(\mathbf Q_p,E(\epsilon_K))=0$ 中（未歧二次，权零、Frobenius $-1$）；剩余 $H^0=0$ 排掉整挠类。非对角经 Shapiro 给 $H^1(K_v,W(\lambda_D))$ 的本原 finite 类。两嵌入 HT 一正一负，且 $H^0=0$，Bloch–Kato 维数给 finite 线一维；有理线在整 $H^1$ 的逆像商无挠，整 $H^1$ 亦由剩余 $H^0=0$ 无挠，故本原切向等于完整 integral finite 线。$H_g=H_f$ 也由 $D_{\rm cris}(\lambda_D^{-1}(1))^{\varphi=1}=0$ 得（比值本位未歧因子一，扭一后 Frobenius 斜率非零）。在 $K_v$ 惯性上 $\bar\lambda_D=\omega_2^{3(p-1)}$，而 $\bar\lambda_D^{-1}\bar\varepsilon=\omega_2^{4-2p}$，两者皆非平凡。故 $H^0(K_v,k(\bar\lambda_D))=H^0(K_v,k(\bar\lambda_D^{-1}\bar\varepsilon))=0$；局部 Tate 对偶和 Nakayama 给 $H^2(K_v,W(\lambda_D))=0$。系数正合列遂给 $H^1(K_v,(E/W)(\lambda_D))=H^1(K_v,W(\lambda_D))\otimes_W E/W$，其中有限条件是所证饱和整线张 $E/W$ 的真像。在 $2,3$，两原比值为 $1,-1$，$Nw-a_w$ 单位；原最小惯性的阶素于 $p$，局部切条件是 R1713 §1 的未歧条件。二次对角在本位须消失，全球只给 $K$ 的处处未歧阿贝尔 $p$ 商，由类数一消去。

对所有 $W\oplus(W/p^s)\epsilon$ 的增广双数变形取极限，局部切条件恰为上述整 finite 线在 $E/W$ 的像（实际 $W[[T]]$ 参数遍历整线），不是对两个权作 finite-flat 运输。(1),(5) 与增广余切的 cocycle 描述于是给
$$
 H_f^1(K,(E/W)(\lambda_D))\simeq
 {\rm Hom}_W((X)/(X)^2,E/W),\qquad {\rm length}_W H_f^1=v_pG(0). \tag{6}
$$

## 4　局部高阶接触、实际 CM 首个非零位与精确全局交

$\lambda_D\equiv\lambda_g^\sigma\bmod p^2$，因 $x=a/a^c$ 有 $x^{2p}\equiv[\bar x]^{-2}\bmod p^2$。对 $1\le s\le\min(2,v_p\eta)$，§1 的整同构 $A_l/p^2\simeq T_h/p^2$ 运输原 CM 双数迹。由 R1804(5) 实际高 CM 为同一常数基点，R1698/1708 的全局本原类在 $p$ 本原，故两已证 saturated finite line 在共同 $H^1(K_v,W_s(\lambda_D))$ 的像相同。$s=1$ 的线相合本由 (3) 自动。低局部 $R_l=W[[B]]\to A_l$ 满：当 $h>0$，已述 global 切向在 $p$ 非零，故 $B-B_\chi$ 的像在 $k[q]/q^{2h+1}$ 有单位线性项而生成，提升至整满射；$h=0$ 由常数已满。§1 的全格迹和 determinant 在 $A_l/p^2$ 相同，剩余绝对不可约，故高权定义理想在此消失。取 $F\in I_h$，由 (3) 有 $F|_{R_l}=pH_F(B)$；在 $p$-flat $A_l$ 内除 $p$ 得
$$
       \bar H_F(B)\ \in\ (B-\bar B_\chi)^{2h+1}k[[B-\bar B_\chi]]. \tag{7}
$$

再给出一个可精确读出的真实 CM 首位。在 $K_v$ 的 Lubin–Tate 惯性商取 $t=t_0(1+p z)$，$t_0\in\mu_{p^2-1}$ 使 CM 的两个剩余角 $\bar A_0,\bar B_0$ 相异，$z\in\mathcal O_{K_v}$ 使 $z-z^\sigma$ 为单位。这两种选择都存在，因为剩余惯性比阶为 $(p+1)/3>1$，且 $K_v/\mathbf Q_p$ 未歧二次。取映到此 $t$ 的 $g\in I_{K_v}$，以原 LT 角色的算术方向记值。在 $t_0$ 上高低已配对的角精确相同，因为各值均 Teich。主单位 $u=1+pz$ 上，高上角 $u^D$ 与低扭上角 $u^\sigma(uu^\sigma)^{p-1}$ 的商是 $(u/u^\sigma)^p$，下角取倒数。故
$$
 \operatorname{tr}_{h,\chi}(g)-\operatorname{tr}_{l,\chi}(g)
   \equiv p^2(\bar A_0-\bar B_0)(\bar z-\bar z^\sigma)\not\equiv0
                                                      \pmod{p^3}. \tag{8}
$$
要检测的是定义理想，不能仅比较两个点。未歧二次自扭 $\iota$ 在高盘真切向上作 $-1$（§3 全属非对角的诱导直和项）。至少一枚 $s\in G_{\mathbf Q_p}\setminus G_{K_v}$ 的剩余迹导数为单位：余陪集以外的迹被 $\iota$ 固定，导数皆零，若所有 $s$ 亦零则整个伪迹切向平凡，与剩余绝对不可约及真切向非零矛盾。于是 $Y=\operatorname{tr}_h(s)$ 为高盘整参数，自扭使其反号，两个 CM 点皆在 $s$ 上迹零。写 $\operatorname{tr}_h(g)=S_g(Y)\in W[[Y^2]]$。$F_g=\operatorname{tr}_U(g)-S_g(\operatorname{tr}_U(s))\in I_h$，在低 CM 截面 $F_g$ 的值恰为 (8) 的负值；幂级数在剩余迹零的 $\operatorname{tr}_U(s)$ 上收敛。这证明 $\chi_l(I_h)=p^2W$。

更强，§1 及 (5) 已使高全局定义理想在低整环 $A_l$ 的像包含于 $p^2A_l$。将 $F_g$ 拉回全局，由 (8)，$F_g/p^2\in A_l$ 的 CM 增广为单位。$A_l$ 局部，故此商本身是单位。写 $\mathfrak R$ 为同一固定行列式、共同 tame 最小条件的全局变形环，$J_i=\ker(\mathfrak R\to R_i^{\rm gl})$，得到明确的 scheme-theoretic intersection
$$
         \boxed{\mathfrak R/(J_h+J_l)\simeq A_l/p^2
                                      \simeq T_h/p^2.}             \tag{9}
$$
这给出了两种实际全局 Hodge 型相合的精度；$F_g/p^2$ 对整个低 CM 剩余因子为单位。没有从 (8) 推断 (7) 的任一低阶系数非零。

上式还给任意 $h$ 的实谱比较。记 $H_l(Y)$ 为完整低 CM 负臂上 $M$ 的特征多项式，因该臂为 $W[M]/H_l(M)$ 的正则格（或其对偶），其首一度为 $h$。真高权 $X$ 换臂，两臂维数 $h+1,h$，$X$ 的特征多项式是 $XG(X^2)$；用 $\det(1-ST)=\det(1-TS)$ 或特征零中每一非零 $\pm$ 对在两臂各贡献一个平方根值，$G(Y)$ 正是 $X^2$ 在负臂的特征多项式。R1809(7) 已在模 $p^2$ 的完整负格给 $X^2=M+2pM d_1$。若 $h>0$，$\bar M$ 幂零且特征多项式为 $Y^h$，因此
$$
 \operatorname{adj}(Y-\bar M)=\sum_{i=0}^{h-1} Y^{h-1-i}\bar M^i.
$$
行列式的首变动是 $-2p\,\mathrm{tr}(\operatorname{adj}(Y-\bar M)\bar M\bar d_1)$。偶 $\bar d_1$ 与 $\bar M$ 交换，每个 $\bar M^{i+1}\bar d_1$ 均幂零，故该多项式为零。于是
$$
                      G(Y)\equiv H_l(Y)\pmod{p^2}.                \tag{10}
$$
当 $h=0$ 两者均为一。特别，$v_p(\eta)=1$ 时，由 R1714(5) 有 $\overline{G(0)/p}=\overline{H_l(0)/p}\ne0$，两者按各自首一特征多项式取常项，无额外未定单位。

R1849 非极大浅三次支中 $h=3,\ G(Y)\equiv Y^3+puY^2\bmod p^2$。由 §1 在负三维块 $X^2=M(1+2pd_1)$ 与原浅关系：取特征多项式时 $pM d_1$ 的一阶变动模 $p$ 为幂零 $M$ 的正幂及其迹，皆零。故 (7) 长七，$v_pG(0)$ 有限且至少二。若等二，Newton 多边形给六个 $a_p$ 斜率均 $4/3$；若大于二，其余两系数赋值至少 $1,2$，所有六个斜率有限且至少 $3/2$。尚未确定在该支究竟哪种发生。原指定 $y_0$ 的 R1809(9a),(13) 与 R1857(10) 保留所有 GH、critical、同号上尾、正 $p$ 和同一个 $\delta$；(8) 的指定 LT 单位不等于 $N_{y_0}$ 的不合。

