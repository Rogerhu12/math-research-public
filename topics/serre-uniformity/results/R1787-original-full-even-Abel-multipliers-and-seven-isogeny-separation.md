# R1787　完整负、正 Abel 乘子在原 even 商上的泛可逆性与七同源对固定最高幂带的分离

2026-12-01。Astra-serre-24b8836b-20261126。\(p=12g-1=6k-1,\ n=k-1,\ m=3k-1,\ w=p-1,\ K=2p^2+2\)。保持 R1268 的原 \(\mathcal R\)、\(I=(x_0,y_P)\)、\(-d_\zeta\iota\Phi\)、R1630 的 \(\upsilon\) 与 R1699 的三 CM 总读数。对所有充分大的原素数，两真实初层 Abel 乘子在 \(\mathcal R_\kappa\otimes_\kappa\kappa(y)\) 上均为单位。R1780 在二处 special 商用坏二递推排除特定最高项；这里在整个原格用同一个好素数七排掉任一有限长度 Hecke 轨落在固定宽度最高幂带的可能。原 Hensel 条件因而可放在完整活跃商的指定乘法矩阵上，不丢 spherical 因子、二者之间的整粘合或 inactive 原边界。泛可逆不决定指定点的秩。

## 1　真实 Bol 像与七算子的固定解析极

在原固定满六尖写 \(R=q^{1/6},\ e_\eta=\eta^2,\ B=b^3,\ X=1-B=s^3\)。R1622.(4,7)、R1780 §2 给 \(S=\mathscr D T\) 的完整真实中心为 \(\operatorname{Cent}_F(S)=12s^2S\)，搬到 Tate 框是权 \(p+3\) 的 \(e_\eta^{p+3}s^2S\) 乘一个共同单位。在物理权 \(w\) 图上它是 \(\operatorname{Bol}_2\mathcal F_T/4\) 的约化；在同一尖各 Fourier 槽所乘为共同单位乘 \(j^2\)。故对七处良算子，两权相差的因子固定可逆：由 \(T_{\ell,v}\) 的系数 \(a_{\ell j}+\ell^{v-1}a_{j/\ell}\) 得 \(T_{\ell,w+4}\operatorname{Bol}_2=\ell^2\operatorname{Bol}_2 T_{\ell,w}\) 模 \(p\)。原 R1257.(10) 对 \(\ell=7\equiv1\bmod6\) 另有 \(7^{m+1}\)；无 odd-return，不改变轨的维数。全图的两自然角分别保持。原 \(\mathscr D\) 在 \(\mathscr T\) 上单射，见 R1233.(2)。

固定非负整数 \(d,r\)，每次固定 \(\epsilon=0\) 或 \(1\)。取同一最高幂带 \(S_j=b^\epsilon X^{n-j},\ 0\le j\le d\)，先在 R1622.(6) 的全尖式格作。负侧只对其中真属 \(\ker\mathfrak c\) 的组合才回 pure。它们的上述 Tate 形在去同一单位后精确为
\[
 f_{p,j}=e_\eta^{p+3} b^\epsilon s^{m-3j}
       =(e_\eta\sqrt{s})^p H_j,\qquad
 H_j=e_\eta^3b^\epsilon s^{-1/2-3j}.                                  \tag{1}
\]
两个平方根选同一 germ，因 \(p\) 奇，左边不依其号。由 R1699.(8)，\(s\sim-r_\infty/R\)，\(e_\eta=R^{1/2}\prod_{\nu\ge1}(1-R^{6\nu})^2\)；故 \(e_\eta\sqrt{s}\) 在该尖为固定的单位幂级数，系数在含原标记与该平方根的固定数域中，除固定有限素数外整。确 \(X\) 由 \(6912X(1-X)=j(R^6)\) 的已选 Laurent 根给出，\(s^3=X,b^3=1-X\) 及平方根于常项提单位根，逐项仅除固定的 \(2,3\) 和原首单位；\(j\) 有整 Fourier 系数。特征 \(p\) 下，(1) 在任何预先固定的窗口与 \(H_j\) 差同一个外单位 \((e_\eta\sqrt{s})(0)^p\)。每个 \(H_j\) 的首指数为 \(2+3j-\epsilon\)，故在 \(R\) 有整数幂展开。此处平方根只为比较尖 germ，没有替原整输入选择新的全局标记。

在特征零的这些 germ 上定义
\[
 {\mathbb T}H(\tau)=\frac17\sum_{u=0}^6 H((\tau+6u)/7)+7^3 H(7\tau).
                                                                        \tag{2}
\]
它的 \(R^j\) 系数为 \(a_{7j}+7^3a_{j/7}\)。这是由 \(7^{p+2}\equiv7^3\bmod p\) 固定的有效算子。(2) 直接定义在尖 germ 上；证明不要求把它说成权三的经典归一 Hecke 算子。满六曲线上这些参数给全部八个真七商，因 \(7\equiv1\bmod6\)，所列矩阵在六标记上保持指定相位。可在上半平面以矩阵作用逐分支解析延拓。

对上述固定的 \(r,d,\epsilon\)，以下整个族在特征零线性独立：
\[
          {\mathbb T}^{\,a}H_j,\qquad 0\le a\le r,\quad 0\le j\le d.     \tag{3}
\]
设有关系，取在关系中出现的最大 \(a=a_0\)。当 \(a_0\ge1\)，在 \(K_{\rm CM}=\mathbf Q(\sqrt{-3})\) 取复格 \(\mathcal O_{7^{a_0}}=\mathbf Z+7^{a_0}\mathcal O_K\)。其椭圆曲线有一条长度 \(a_0\) 的七同源链到最大阶，由逐步上升的包含给出。每一步若当前导子为 \(7^b,\ b\ge1\)，任一指数七相邻格的端环在七处的导子指数至多改变一；这是两格满足 \(7L'\subset L\subset L'\) 的直接结果，给 \(7\operatorname{End}L\subset\operatorname{End}L'\) 及反向包含。在所选格 \(L=\mathcal O_{7^b}\)，若某相邻上格的端环至少含 \(\mathcal O_{7^{b-1}}\)，它包含该阶乘 \(1\in L\)，故只能是唯一的指数七上格 \(\mathcal O_{7^{b-1}}\)。归纳表明任何长度不超过 \(a_0\) 抵达最大阶的路径恰为所列一条，即使允许回退也是如此。其它步不能跳过中间导子。最大阶类数一，终点 \(j=0\)；源六基可取其真同源反运的基，使终点为原 \(s=0\)、\(b^3=1\) 的一个标记。余路径终点的 \(j\ne0\)，亦不在尖。

沿一条从原尖通向该源附近的公共路径延拓所有有限分支，避开遇到分歧的离散点。每条七商在满六内点局部不分歧；\(s\) 在上述 Fermat 点是简单局参（原满六到 Fermat 的非恒定有限图在特征零为属一到属一，Hurwitz 给 étale，亦见 R1678 §3–4），\(e_\eta\) 在上半平面不零，\(b\ne0\)。在唯一上升链的拉回，\(H_j\) 有真半整数极阶 \(3j+1/2\)，系数非零；沿其它各链、及 \(a<a_0\) 的所有项都正则。平方根的解析延拓只会给单位相位。取最大 \(a_0\) 下系数非零的最大 \(j\)，其主项不可能消去。\(a_0=0\) 直接在所选 \(s=0\) 看同一组不同极阶。得 (3)。

取一个非零固定 Fourier 子式见证 (3)，存在性因系数抽取分离有限维 germ 空间。它的系数是固定数域元素，排掉分子范数及有限分母的素因子。在同一窗口计算 \(a\le r\) 次七算子只需原输入至多到 \(7^r\) 倍窗口；取 \(p\) 大于这一固定数后，(1) 给原 \(f_{p,j}\) 及其真 \(T_{7,p+3}^a\) 的相同满列秩。由此任一维数 \(\le r\) 的 even-Hecke 不变 pure 子空间，其非零首中心不能属于上述固定宽度带；因为其中任何非零组合的前 \(r+1\) 个迭代独立。在实际负或正 Abel 系数式 R1762.(2) 中，若轮廓次数 \(\le d\)，则所有 \(i>d\) 的二项单位和切向一换元给 \(S=O(X^{n-d})\)，并恰属对应带。因此该结论同样排掉小维不变空间中的固定次数轮廓，特别排掉恒零的剩余本征线。这里只取一个七算子，无需同时选择变动良素。

## 2　全部原整格的奇槽转置

令 \(O=W/p^2,\ \mathcal R_\kappa=\mathcal R/p\mathcal R\)。R1268.(18–22) 的 \(\Phi(r,s)=q^2re+qse\) 是本原嵌入；\(\vartheta(rs)=\mathscr B(qre,qse)\) 在整个 \(\mathcal R\) 完美。\(q\) 是那里的整算子，不是第一节的 Fourier 变量。R1699.(4,7–13) 对每个实际 pure 输入 \(\Omega\) 已给两个整左逆。它们在 \(H_1^{2p}\Theta_{\rm phys}(\Omega)=F_++F_-\) 中按 \(j=1,2\bmod3\) 取原两臂的奇槽，返回 \(C_+,C_-\)，再施同一字面 Hasse 与三 CM 的整常数项。记这两个转置的权为 \(\rho_N^\pm(\widehat y)\)，保到模 \(p^2\)。上界 \(9m+4,9m-4\) 包括复合奇指标。\(3\mid N\) 未进两角，\(p\mid N\) 的实际槽由 R1666.(3) 在整个 pure 格为零。其余每个 \(N\) 由 R1678.(21) 严格等于 \(\alpha_N\mathfrak l(\mathsf T_N\iota^{-1}\Omega)\)，其中 \(\alpha_N=\chi_N\zeta_6^{-j_0\epsilon_N}\) 是原 Weil/图回返因子，\(\mathfrak l=\mathscr B(e_{\rm phys},\cdot)\)、\(e_{\rm phys}=\upsilon e\) 用 R1630 §6.1 的同一实际单位。

于是无需对 \(\mathcal R\) 作局部投影即可置
\[
 \Gamma_+=\sum_{\substack{N\le9m+4\\N\ {\rm odd},\ (N,6p)=1\\N\equiv1(3)}}
 \rho_N^+\alpha_N\,(\mathsf T_N)_{\mathcal R},\qquad
 \Gamma_-=\sum_{\substack{N\le9m-4\\N\ {\rm odd},\ (N,6p)=1\\N\equiv2(3)}}
 \rho_N^-\alpha_N\,(\mathsf T_N/q)_{\mathcal R} .                     \tag{4}
\]
除 \(q\) 指 R1268.(18–19) 整同构的逆，不是除某个 \(p\) 倍系数。对真整 whole \(\Omega=-d_\zeta\iota\Phi(r y_P,-r x_0)\)，其中 \(r\) 取 R1268 的实际分式格，其两分量皆整。even 槽在正臂、odd 槽在负臂的转置恰给 \(-d_\zeta\vartheta(r\upsilon_{\mathcal R}y_P\Gamma_+)\)、\(+d_\zeta\vartheta(r\upsilon_{\mathcal R}x_0\Gamma_-)\)。所以
\[
       \mathcal J_{\widehat y}|_{\mathcal M}
       =-d_\zeta\upsilon_{\mathcal R}(y_P\Gamma_+-x_0\Gamma_-)
                   \quad\text{于 } I/p^2I.                           \tag{5}
\]
这是 R1693 的 \(C_\star+pD_{\rm SS}\) 同一总行。R1777 的 special 短窗在其原商上更短；(4) 用 R1699 的奇槽保存整个环，不把原 \(\mathcal M\) 各 deck 分别认作 whole，也不依赖其周期理想平坦。

初层记为 \(\gamma_\pm(y)\)。R1683.(4) 首行与 R1762.(2) 给它们在 \(q^2ve,qve\) 两个本原臂分别对应原 \(\mathfrak A(T_{\pm,v};y)\)，共同 Tate/配对单位保持。由完美性这是次数 \(\le n\)、常项零的向量多项式（逐 pure 输入的系数式，不从有限点插值）。其全部系数在 \(\mathcal R_\kappa\otimes\bar\kappa\) 生成单位理想。若皆落同一极大理想 \(\mathfrak m\)，完美关联型将商的一维对偶识别为本环中的一条非零本征线 \(\mathfrak m^\perp=\operatorname{Ann}(\mathfrak m)\)。该线的每个 \(v\) 与每一系数乘 \(\upsilon_{\mathcal R}\) 后配对为零，于是实际本原臂 \(T_{\pm,v}\) 的整个 Abel 轮廓为零。七处 even Hecke 在本征线上标量作用，由 §1 的 \(d=0,r=1\) 已排。故
\[
 \gamma_+(y),\,\gamma_-(y)\in
        (\mathcal R_\kappa\otimes_\kappa\kappa(y))^\times .           \tag{6}
\]
只断言系数生成单位理想，未由此断言其作为向量空间一定张满。几何最大理想的数目有限，逐个剩余多项式非零即足以给 (6)，不要求剩余代数半单。更一般可只保 \(i>d\) 的系数生成同一单位理想：否则本征线的轮廓次数 \(\le d\)，由 §1 排除。

## 3　指定根上的完整活跃商

令 \(\mathcal R_I=\mathcal R/\operatorname{Ann}_{\mathcal R}I\)，它是实际泛活跃因子上的整投影像，秩 \(r_M\)；不可把这个像按泛因子任意整分裂。将 (6) 沿商保留。若 \(y_0\ne0\) 为整个原 \(\mathcal M\) 的首根，(5) 首层在 \(I/pI\) 给 \(\gamma_-x_0=\gamma_+y_P\)。因 \(I=(x_0,y_P)\)，由乘 \(x_0\) 得
\[
  \mathcal R_{I,\kappa}/(\gamma_-(y_0))
       \twoheadrightarrow I/(pI+y_P\mathcal R),\qquad
  \operatorname{rank}m_{\gamma_-(y_0)}\le d_+                         \tag{7}
\]
于秩 \(r_M\) 的同一完整矩阵。交换两臂得 \(\operatorname{rank}m_{\gamma_+(y_0)}\le d_-\)。例如 \(r_M=n,d_+=2\) 要求全部三阶子式同时在该点零，且剩余秩亏至少 \(n-2\)。此处从头在 \(I/pI\) 取等式，未使用它到 \(\mathcal R_\kappa\) 的单射。对非恒零多项式 \(\det m_{\gamma_-(y)/y}\) 取 \(y_0\) 处离散赋值，零阶至少 \(r_M-d_+\)。

整个下一位也可保持在同一整商。R1699.(11) 对每个脉冲列有整逆像 \(C_{\pm,N}\)。如 R1780 §4 按 R1693.(4) 以 \(12\bar d_T^KXP^2\)（正臂加 \(B\)、取商后乘 \(b\)）作剩余多项式除法，负侧再沿同一 \(\mathfrak c(S_0)=1\) 作 \(S\mapsto S-\mathfrak c(S)S_0\)。给每个所得 \(S_{\pm,N}\) 施真实 \(G_\star\) 或 \(D\)，用这些权替换 (4) 的 \(\rho_N^\pm\) 得 \(G_\pm,D_\pm\)。在真实 pure 槽的总和中多项式余数为零、负投影恒等，故它们确是原泛函在完整两臂的转置。\(G_\star\) 由 R1683.(3–7) 先合两个有 \(1/p\) 的整括号，含 \(i=k\) 临界及 R1786.(8) 的整个上尾；测试按素域基线性扩展，节点 Frobenius 仍属原标记。

用同一个原盘整提升 \(\widehat y\) 和一个 \(\delta\in\mathbf F_p\)，对余系数取任意整举，定义
\[
 U_\pm(\delta)=\Gamma_\pm(\widehat y)
     -p\widetilde K_\diamond^{-1}(\widetilde G_\pm+
                          [\delta]\widetilde D_\pm)\ \bmod p^2 .
\]
由 (5) 及 R1673、R1699.(14) 的号，指定根通过**整个**原一阶 Hensel 检测恰当存在规定的 \(\delta\) 使 \(y_P U_+(\delta)-x_0 U_-(\delta)=0\) 于 \(I/p^2I\)。因此以乘 \(x_0\) 如 (7) 得 \(\mathcal R_I/(p^2,U_-(\delta))\twoheadrightarrow I/(p^2 I+y_P\mathcal R)\)。若 \(a_i(\delta)\) 是前者乘子任一举升的 Smith 赋值，\(b_i\) 是 \(y_P:\mathcal R_I\to I\) 的 Smith 赋值（泛核用无穷），则 \(\#\{a_i(\delta)\ge s\}\ge\#\{b_i\ge s\}\) 对 \(s=1,2\) 成立。两臂须用同一数字。所有除 \(p\) 者均由实际 whole 在其原 \(I\) 中消掉初层后再作，未以泛单位或局部点的半整数极判定某一给定 \(y_0\) 的余子式。