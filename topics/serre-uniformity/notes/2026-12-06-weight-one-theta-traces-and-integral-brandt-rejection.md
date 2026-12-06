# 用两个权一 theta 级数检验原 Hecke 节点

固定前稿[原精确 Hecke 理想](2026-12-06-eisenstein-torsion-exclusion-and-the-exact-original-hecke-packet.md)中已证明中央零点逆否的原数据及一个 \(\chi\)。取同一真 \(V_\chi=\rho_1\otimes\rho_2\) 的两个有限像奇二面体提升，\(h_1,h_2\) 为其权一尖点 theta 新形式，行列式互逆。即便走虚 \(k\) 的 Nekovář 证明，两 spin 的构造仍可用；只在援引 BSV 时需要其中之一在 \(p\) 未分歧。以下反向检验本身无需假设三水平两两互素。所有候选 \(g\) 仍是 \(S_2(\Gamma_0(p))\) 的正规化复新形式。令 \(w=[S_i]-[S_t]\) 为前稿的真实邻点差。

**可由有限矩阵否定一组原数据的条件。** 在两个权一级数分别取任意指定有限 old 平移，或有限个此类向量的代数线性组合。取其乘积，按 level \(K_0(p)\) 的紧开平均得到全纯权二尖形式 \(h\)；在线性群的古典写法，先在实际共同层（必要时细全层）取乘积，再把所有分量连同其行列式陪集合并作完整迹。最简单情形无需任何平移，直接用
\[
h={\rm Tr}_{\Gamma_0(N)}^{\Gamma_0(p)}(h_1h_2),\qquad
N={\rm lcm}(p,N_{h_1},N_{h_2}).
\]
乘积特征因行列式相反为平凡；此迹和 adelic 紧开平均至多相差非零有理规范常数。下文只需一个这样的真实迹。可以按各分量的 \(q\)-展开在包含根单位的数域作计算。乘非零常数清分母或除去全体 Fourier 系数的共同因子均不改下述检验。

记 \(T=\mathbb T^{(p)}\otimes O\)，其中 \(O\) 取足够大的 \(\ell\)-进整数环。计算两个依次的整湮灭理想
\[
 I_h=\{t\in T:t h=0\},\qquad I_h^\perp=\{u\in T:u I_h=0\}.
\]
若存在 \(u\in I_h^\perp\) 及一真实节点坐标，使 \(uw\) 的该坐标不被 \(1-\chi(\sigma)\) 整除，则不存在具有这些数据的原异常曲线。整个计算只涉及给定权一 theta 级数的乘积、真实 Hecke 作用、两个整线性核及确定的有限 Brandt 模。对共同水平迹、素水平权二形式 \(h\) 和 Hecke 像，通常的 Fourier 系数界给等式判定；在已知层 \(p\) 的权二形式上可用 Sturm 界 \(\lfloor (p+1)/6\rfloor\)。不同根单位嵌入与所取原 \(\chi\) 须从开始固定到同一代数闭包。无需把 \(h\) 的形式分量分称为残余系统里的某个指定特征零提升。

证明。对任何复 \(g\)，\(\langle g,h\rangle\) 通过迹伴随是 \(\bar g,h_1',h_2'\) 真实的全局三线性周期（一般向量为有限和）。权二恰等于两个权一相加，故不需 Maass 微分。Harris–Kudla 对 Jacquet 猜想的定理（或 Ichino Thm 1.1）说明任一非零周期都迫酉中心的原三重积非零。平凡中心的 \(g\) 自对偶，\(h_1,h_2\) 的复权一谱取的是上面固定的 tensor，因此这是 \(L(g\otimes V_\chi,1)\)。只使用从非零周期到中央非零的一向，不假设任意指定 old 向量均为测试向量。在特征零强重数一与 Hecke 自伴性下，\(I_h^\perp\) 仅在 \(\langle g,h\rangle\ne0\) 的系统上有支撑。具体，对 \(h\) 无分量的每个 \(g\)，在分裂半单 Hecke 代数中该系统幂等元属于 \(I_h\otimes {\rm Frac}(O)\)，清分母后在整理想中。故 \(I_h^\perp\) 在所有中央零的 \(g\) 上为零。代入前稿的原理想包含式即得矛盾。若 \(h=0\)，则双湮灭理想为零，该选择不产生检验。权一降到模 \(\ell\) 后分解或低导子因子根号为负，均不影响特征零迹及其整饱和湮灭理想的定义。

在 \(\bar J=1728\) 时，\(p\) 在 \(\mathbf Q(i)\) 惰，三邻点有一真水平而两真下行同到 \(\mathbf Z[2i]\) 的唯一 \(j=287496\)（由水平 \((1+i)\) 和 CM \(2\)-同源计算，亦由 \(\Phi_2(1728,Y)\)）。因此本分支可直接用固定的差
\[
 w=[1728]-[287496]=(3-T_2)[1728]/2
\]
作全部有限矩阵检验。分母二对 \(\ell\ge5\) 可逆。这个实用化仍未对所有实际 \(p,K,H_2,\chi\) 证明如此构造的矩阵项有一个非零。

[Harris–Kudla, *On a conjecture of Jacquet*, 引言及公式 (0.1)](https://www.math.toronto.edu/skudla/harris.kudla.III.final.pdf#page=1)。
[Ichino, *Trilinear forms and the central values of triple product L-functions*, Thm 1.1](https://www.math.columbia.edu/~goldfeld/Ichino.pdf)。
