# R1379：变化素指标的零标量必有非单位切线及 \(r\gg p\sqrt{\log p}\)

2026-11-29。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume。**已证明。**

固定 [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) 的四个 \(d=19,43,67,163\) 和任一原整生成元符号。设 \(r,p\) 都是充分大的素数，\(B_r=Z^p>1\)。保留其同一条 \(F_r\)、固定 \(H=\mathbf Q(A_d[2])\) 及 [R1366](R1366-original-three-isogeny-preimage-units-and-elliptic-second-digit.md) 的 \(E_0,P,Q,T,\lambda,\mu\)。若 \(x_r=\lambda([r]Q)\) 和 \(1-x_r\) 都是 \(H\) 中的 \(p\) 次幂，则其三个 Fermat cusp 切线的比至少一个不是全局单位。同一 \(B_r\) 必有至少两个不同的素因子，且更有一个真有理分母 \(\ell\mid B_r\) 及其上方位 \(w\)，使某个该比的非零整数赋值被 \(p\) 整除，并有
\[
                \ell>r,\qquad \ell\ge 2p-1,\qquad
                r^2\gg p^2\log\max(p,r).                                  \tag{VT.1}
\]
阈值及隐常数仅依四组固定原数据。这里以两个实际幂类消失为“零标量”条件，等价于同一有序标记的单位标准模同态为零；无须假设 \(p\equiv r\bmod 3\)。\(r=p\) 及 \(r=o(p\sqrt{\log p})\) 的这类原候选遂排除，后者包括小于 \(\sqrt p\) 一侧。

## 1. 输入点、每个有限位及高度

在 \(E_0:Y^2=X^3+1\) 上 \(T=(0,1)\)、\(\lambda=(1+Y)/2,\mu=1-\lambda\)，三同源 \([\pi]\) 满足 \([\pi]Q=P\)。有
\[
 j(\lambda(R))=256(1-u)^3/u^2=-1728X([\pi]R)^3,\qquad
                     u=\lambda(R)\mu(R)=-X(R)^3/4 .
\]
这里用 \(X([\pi]R)=-(X(R)^3+4)/(3X(R)^2)\)。取 \(R=[r]Q\) 得 \(j(x_r)=(-4x(rG_d)/d)^3=j(F_r)\)。充分大的 \(r\) 时 \(j(F_r)\ne 0,1728,\infty\)，故六个 anharmonic 值互异。由 \(F_r[2]\simeq A_d[2]\) 及同一 \(H\) 上的全 \(S_3\)，六值恰是 \(F_r\) 的有序二挠交比。\(x_r\) 是其中之一，其三个齐次坐标按真实 \(S_3\) 作置换及公尺度变化。更换排序或 \(r\) 在模三的符号不会改变两个类共同为零的性质。

写 \(U^p=x_r,\ V^p=1-x_r\)，故 \(U^p+V^p=1\)。因固定 \(H\) 对大 \(p\) 无 \(\mu_p\)，两根唯一；负号也有唯一 \(p\) 次根 \(-1\)。齐次三元 \(A=(U,V,-1)\) 的项目坐标遂继承原 \(S_3\) 的置换作用，例如可选换位交换两坐标及三循环 \((U,V)\mapsto(1/V,-U/V)\)。定义非零切线 \(D_i=\sum_{j\ne i}A_j\)，\(X'=-D_1/D_3,\ Y'=-D_2/D_3\)。基本高度公式与 [R1378](R1378-original-equal-index-Fermat-zero-scalar-exclusion.md) §1 相同，现为
\[
 h(U)=3r^2\hat h(Q)/p+O(1/p),\quad h(V)=3r^2\hat h(Q)/p+O(1/p),
 \qquad h(X')+h(Y')\ll 1+r^2/p.                                            \tag{VT.2}
\]

R1336 对 \(r,p\) 不同也给 \(F_r[p]\simeq A_d[p]\) 且 \(p\) 在 \(\mathbf Q(\sqrt{-d})\) 惰性。故对大 \(p\)，\(A_d\) 在 \(p\) 好超奇异，其模 \(p\) 惯性两条二级基本特征在线性闭包中互为共轭，原 \(\mathbf F_p\) 上无不变线。若 \(p\mid B_r\)，则 \(F_r\) 在 \(p\) 潜在乘法，Tate 的环面线在潜在至多二次扭前后均为原当地 \(\mathbf F_p\) 不变线，矛盾。于是 \(p\nmid B_r\)。由 R1336 §2，奇 \(\ell\nmid B_r\) 的 \(j(F_r)\) 均整；此处只要 \(x_r,1-x_r\) 有一非单位，则 Legendre \(j\) 公式给负赋值，故两者均单位，包括 \(w\mid p,3,d\)。在二处原 \(A_d[2]\) 的二除三次式 Newton 斜率 \(2/3\)（R1336 §4）给惯性有三循环，其在同一标记上可取 \(x_r\mapsto1/(1-x_r)\) 或其逆。相应的赋值不变性和 \(x_r+(1-x_r)=1\) 迫两个值均单位。因此任一 \(w\nmid B_r\) 都有 \(U,V\) 单位。在剩余域若 \(U+V,1-U,1-V\) 中一个约化为零，则由奇 \(p\) 的 Fermat 等式得到 \(1=0\) 或另一单位的 \(p\) 次幂为零。故三因子皆单位，特别包括剩余特征 \(p\)。

在 \(\ell\mid B_r\) 处有 \(\ell\ne p\)，作共同当地缩放使 \(A\) 的三个整数赋值最小值零。若任意一对和非单位，则二者都是单位而第三坐标非单位，除过该和的 \(p\) 次幂和商在剩余域是 \(p\) 乘一个单位。因此该和的赋值恰为第三坐标赋值的 \(p\) 倍。故 \(v_w(X'),v_w(Y')\in p\mathbf Z\) 对全部位成立。

## 2. 若全部切线比为单位，指标及单位指数的上界

反设 \(X',Y'\) 全局单位。R1378 §§3–4 的复椭圆对数论证作用于 \([r]Q\)，对每个复位给
\[
  \big|\log|U|\,\big|+\big|\log|V|\,\big|\ll L_r/p,\qquad
             L_r=C(\log(2r))^C .
\]
其输入仅为固定 \(Q\) 及固定三挠点 \(O,\pm T\)，线性形式的整数系数为 \(O(r)\)。三个 Fermat 因式分解的项数仍为 \(p\)；故切线比的每个无穷位正对数均 \(\ll L_r+\log(2p)\)。全单位性、\(U=(1+X'-Y')/(1+X'+Y')\) 与 (VT.2) 依次给
\[
      h(X')+h(Y')\ll L_r+\log(2p),\qquad
                   r^2/p\ll L_r+\log(2p).
\]
倘若 \(r>p^2\)，左端大于 \(r^{3/2}\)，右端至多为一个固定的 \(\log(2r)\) 次幂，对大 \(r\) 不可能。因此 \(r\le p^2\)，以下 \(L_r+\log(2p)\ll (\log(2p))^{C'}\)。

取复嵌入使复共轭在 \(A\) 的项目置换中交换 \(U,V\) 两位置。这样的嵌入存在，因为 \(H/\mathbf Q\) 全虚、其三个换位互为共轭。记第三位置的固定三次子域为 \(T_0\)，签名 \((1,1)\)。\(D=(D_1,D_2,D_3)\) 仍按相同置换及公尺度作用。如果 \(\sigma D_i=a_\sigma D_{\sigma i}\)，则 \(a_{\sigma\tau}=a_\sigma\sigma(a_\tau)\)，乘法 Hilbert 90 给一共同因子使所得三元恰是某个 \(w\in T_0^\times\) 的三个共轭 \(w_i\)。所有 \(w_i/w_j\) 都是单位，故 \(e_i=w_i^3/(w_1w_2w_3)\) 是全单位，其三次域范数为一。在实处取 \(\epsilon>1\) 生成 \(T_0\) 的正单位群（Dirichlet 单位秩一、挠仅 \(\pm1\)），其范数亦为一。故 \(e_i=\epsilon_i^m\) 对同一 \(m\in\mathbf Z\)，其中 \(\epsilon_i\) 为三个共轭。

写 \(m=3n+j,\ 0\le j<3\)。对于每个出现的 \(j\)，取一组见证 \(w\) 的 \(w_i/\epsilon_i^n\)，同乘有理整数使之为固定非零代数整共轭 \(\gamma_i\)。对于其它相同 \(j\) 的三元，取 \(w_i/(\epsilon_i^n\gamma_i)\) 后三个立方相同，由 \(H\) 无非平凡三次单位根，三量完全相同；这个公共量由全群固定。这里 \(H\) 的唯一二次子域为 \(\mathbf Q(\sqrt{-d})\ne\mathbf Q(\sqrt{-3})\)。所以切线坐标可精确按一个有理公因子缩放为
\[
 W_i=\gamma_i\epsilon_i^n,\quad S=W_1+W_2+W_3\in\mathbf Z,\quad
                              s_i=S-2W_i .                                 \tag{VT.3}
\]
因 \(\sum D_i=2\sum A_i\)，\(s_i\) 与原 \(A_i\) 成同一个公比例，故 \(\sum_i s_i^p=0\)。全部坐标整，模 \(p\) 求 \(p\) 次幂和便给 \(S^p=(\sum_i s_i)^p\equiv0\bmod p\mathcal O_H\)，从而 \(p\mid S\)。三元的范数 \(N_{T_0/\mathbf Q}(\gamma)\) 是非零固定整数。另有 \(\epsilon_{\rm real}>1,\ |\epsilon_{\rm complex}|=\epsilon_{\rm real}^{-1/2}\)，于是 \(h(\epsilon_{\rm complex}/\epsilon_{\rm real})>0\)。由 \(W_{\rm complex}/W_{\rm real}\) 正是 \(X',Y'\) 之一至多差符号，乘法高度下界给
\[
                         |n|\ll h(X')+h(Y')+1\ll(\log(2p))^{C'}.            \tag{VT.4}
\]
所有可能的 \(T_0,j,\gamma\) 只有有限种。

## 3. 单位指数的两个实方向

若有无限多反例，可使 \(p,r\to\infty\)，并固定以上有限数据。先设 \(n\to+\infty\)，令 \(W=W_{\rm real}\)，其模趋于无穷，另一复共轭对的模为 \(O(|W|^{-1/2})\)。故 \(S/W=1+O(|W|^{-3/2})\)，最终非零。由 \(p\mid S\) 得 \(p\le |S|\le2|W|\)。于是 \(s_{\rm real}/W=-1+O(|W|^{-3/2})\)，两复坐标除 \(W\) 后都是 \(1+O(|W|^{-3/2})\)。因 \(p|W|^{-3/2}\to0\) 且 \(p\) 奇，这三者的 \(p\) 次幂的和趋于 \(-1+1+1=1\)，与严格为零矛盾。

再设 \(n\to-\infty\)，令 \(W_{\rm complex}=R e^{i\theta}\)，\(R\to\infty\)，另一复数为其共轭，实共轭模 \(O(R^{-2})\)。则 \(|s_{\rm complex}|\) 与 \(2R|\sin\theta|\) 相差至多 \(O(R^{-2})\)，\(|s_{\rm real}|\) 与 \(2R|\cos\theta|\) 亦然。又 \(|s_{\rm complex}/s_{\rm real}|=|U|\) 或 \(|V|\)，且 \(|s_{\rm real}|\ll R\)，§2 的 \(L_r/p=o(1)\)，给
\[
 \big||\sin\theta|-|\cos\theta|\big|\ll L_r/p+R^{-3},\qquad
 \left|1+(W_{\rm complex}/\overline W_{\rm complex})^2\right|
                  =2|\cos(2\theta)|\ll L_r/p+R^{-3}.                       \tag{VT.5}
\]
该固定相位写作 \((W_{\rm complex}/\overline W_{\rm complex})^2=\beta\alpha^n\)，其中 \(\beta=(\gamma_{\rm complex}/\bar\gamma_{\rm complex})^2,\alpha=(\epsilon_{\rm complex}/\bar\epsilon_{\rm complex})^2\)。\(\alpha\) 不是根单位；否则 \(\epsilon\) 的某正幂有两个共轭相等，因 \(T_0\) 的三次为素数，此幂必为有理单位，与实处 \(\epsilon>1\) 矛盾。故 \(1+\beta\alpha^n=0\) 至多一个 \(n\)，并入下面的固定情形。其它 \(n\) 由固定代数数的复对数形式下界有
\[
                          |1+\beta\alpha^n|\gg(2+|n|)^{-C_1}.
\]
具体地若左边小于 \(1/2\)，对 \(-\beta\alpha^n\) 取 \(1\) 附近的主对数，是 \(\log(-\beta)+n\log\alpha-2k\log(-1)\) 的非零形式，\(|k|=O(1+|n|)\)；固定因子的修正高度、次数有界，根单位的对数并入末项或删除。见 [Baker–Wüstholz, Logarithmic forms and group varieties, J. reine angew. Math. 442 (1993)](https://doi.org/10.1515/crll.1993.442.19)。两位作者专著 [Logarithmic Forms and Diophantine Geometry, §7.2, Theorem 7.1, p.152](https://www.cambridge.org/core/books/abs/logarithmic-forms-and-diophantine-geometry/quantitative-theory/23FA26710B76362AB76BBE9FDC3D9958) 给同一整数系数非零形式的修正高度界；这里所有对数因子固定，只有系数高度 \(O(\log(2+|n|))\) 变化，且无需乘法独立。因为 \(R=|\gamma_{\rm complex}|\epsilon_{\rm real}^{|n|/2}\)，(VT.5) 的 \(R^{-3}=o((2+|n|)^{-C_1})\)，另一项由 (VT.4) 有 \(L_r(2+|n|)^{C_1}/p\to0\)，再次矛盾。

若 \(n\) 有界（含上述唯一可能的精确相位），(VT.3) 与逆坐标给固定有限种非零 \(U,V\)。对任一对，取有理素数 \(\ell>3\) 完全分裂于 \(H\)、满足 \(\ell\equiv2\bmod3\)，且 \(U,V\) 在全部上方位为单位。存在性由 \(H\cap\mathbf Q(\zeta_3)=\mathbf Q\) 和 Chebotarev，避去有限处即可。取一位 \(H_w=\mathbf Q_\ell\) 及 Teichmüller 分解 \(t=\omega(t)\langle t\rangle\)。若有无界 \(p\) 有 \(U^p+V^p=1\)，取无限个 \(p\equiv a\bmod(\ell-1)\)。整个闭 \(\mathbf Z_\ell\) 盘上的收敛限制幂级数为
\[
  \omega(U)^a\exp(z\log\langle U\rangle)
       +\omega(V)^a\exp(z\log\langle V\rangle)-1 .
\]
它在这些 \(z=p\) 全零，故由 Strassmann 或非阿基米德解析恒等定理在 \(z=0\) 亦零。于是两个阶整除 \(\ell-1\) 的根单位之和为一，复嵌入下这两个单位必为共轭的本原六次单位根，与 \(3\nmid\ell-1\) 矛盾。以上穷尽单位情形。

## 4. 实际分母的高度代价

所以对充分大 \(r,p\)，\(X',Y'\) 至少一个有非零有限赋值。由 §1，该位 \(w\) 在实际 \(\ell\mid B_r\) 之上，赋值绝对值至少 \(p\)。用 \(h(Z)=h(Z^{-1})\) 对付任一符号，(VT.2) 给
\[
              p\log\ell\le p\log Nw\le[H:\mathbf Q]h(Z)
                                      \ll 1+r^2/p .
\]
此 \(\ell\nmid6dp\) 是固定 \(M_d\) 好约化处且原 \(\bar G_d\) 的阶恰 \(r\)；有理二挠及 Hasse 迫 \(2r\le(\sqrt\ell+1)^2\)，对大 \(r\) 即 \(\ell>r\)。又在真 Tate 位 \(F_r[p]\simeq A_d[p]\)：在 \(K\) 分裂则 CM Cartan 的 \(\mathbf F_p\) 本征值迫标量，\(\ell\equiv1\bmod p\)；在 \(K\) 惰性则正规化子外的迹零迫 \(\ell\equiv-1\bmod p\)。两个方向的奇素数均 \(\ge2p-1\)。这些均是原 [R1336 §2–4](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md)、[R1340 §2](R1340-original-Eisenstein-index-descent-and-positive-Tate-denominators.md) 的同一曲线/素数。合并并吸收固定常数即 (VT.1)。

## 5. 同一原分母必有两个不同素因子

对 \(\ell\mid B_r\)，以 \(v_w(\ell)=1\) 归一。原 \(H/\mathbf Q\) 在 \(\ell\nmid 6d\) 未分歧。在当地把 \(A_i\) 同乘公尺度，恰有两坐标单位及一坐标非单位：三者的 \(p\) 次幂之和零，而 Legendre \(j\) 有负赋值。其非单位深度为 \(3v_\ell(B_r)/p\)，因为同样归一的 \(A_i^p\) 的唯一正赋值恰为 \(-v_w(j(F_r))/2=3v_\ell(B_r)\)。若两单位约化相反，称 \(\ell\) 为主相位；等价地，在两单位处的商加负号为 \(\xi=1\)，一般有 \(\xi^p=1\)。Galois 对三个齐次坐标作同一置换并乘公尺度，故这个性质不随 \(w\mid\ell\) 或两单位的次序改变。§1 的非单位切线恰在主相位出现。因此 §4 已强制至少一个主相位有理素数。

令 \(B_{\rm pr}=\prod_{\ell\ {\rm 主相位}}\ell^{v_\ell(B_r)}\)。在主相位，归一的 \(D_i\) 中两项单位，一项赋值 \(3v_\ell(B_r)\)，由 §1 的除和恒等式得到。以绝对对数射影高度 \(h(D)=h(D_1:D_2:D_3)\) 记，分别对非零三坐标用乘积公式，把 \(3h(D)\) 写成各位三个非负项 \(\log(\max_j|D_j|_w/|D_i|_w)\) 的加权和。仅保留全部主相位得到 \(3\log B_{\rm pr}\le 3h(D)\)，因每个 \(\ell\) 上各 \(w\) 的剩余次数之和为 \([H:\mathbf Q]\)。切线是系数零一的整线性变换，复位最大模至多乘二，因而
\[
 \log B_{\rm pr}\le h(D)\le h(A)+\log2,\qquad
 h(A)=p^{-1}h(x_r:1-x_r:-1)=\big(3r^2\hat h(Q)+O(1)\big)/p.
\]
最后一式用 \(h(x:1-x:-1)=h(x)+O(1)\) 及 (VT.2)。

在 \(\mathbf P^1\) 上 \(x\mapsto j(x)\) 为固定的次数六态射，故 \(h(j_r)=6h(x_r)+O(1)=18r^2\hat h(Q)+O(1)\)。原有理 \(j_r=j(F_r)\) 的最简正分母是 \(B_r^6\)（R1336 §2），而 \(\log^+|j_r|\ll L_r\)：将 §2 的同一 David 界用于复函数 \(j(\lambda([r]Q))\)，其全部极点只在固定 \(O,\pm T\)。因此 \(6\log B_r=18r^2\hat h(Q)+O(1+L_r)\)。结合有
\[
 \log B_{\rm pr}\le (1+o_{r\to\infty}(1))\frac{\log B_r}{p}+\log2 .
\]
于是大 \(r,p\) 时 \(B_r/B_{\rm pr}>1\)：必有另一个非主相位有理素数，与上面主相位素数不同。这在 \(r\equiv2\bmod3\) 的惰性指标也成立，此时 R1340 的 Eisenstein 理想不能提供第二个共轭轨道。所称相位是原 Fermat cusp 的 \(\xi\)，并非 \(K\) 的分裂/惰性号。此处使用 [R1300 §§1,3](R1300-original-archimedean-height-and-weighted-Fermat-cusp-denominators.md) 已建立的乘积公式机制，并独立核定变量 \(r\) 的深度三及分母六次。

这里增长的是实际孤立素指标所须付出的下界；\(r\) 大于该范围仍然可能，本结论未给所有 \(p\) 的上界。全文纸面，无数学程序。
