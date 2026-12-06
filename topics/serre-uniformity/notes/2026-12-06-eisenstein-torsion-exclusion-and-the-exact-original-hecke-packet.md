# 原二同源三邻点在整 Hecke 代数中的逆向检验

沿用[原相邻点的中央零点结果](2026-12-06-actual-two-isogenous-neighbours-and-positive-sign-artin-central-zeros.md)的符号。原非 CM 异常素 \(p>37\)，\(H_2\) 的群为 \(S_3\)，\(k\ne K\)，\(\ell\ge5,\ n=\ell^j\mid p+1\)。固定真正本原 \(\chi\)，\(H_\chi/K\) 由其核定义，\(H=H_\chi H_2,\ F=K H_2,\ C={\rm Gal}(H/F)=\langle\sigma\rangle\)。令 \(A=J_0(p)\)，\(\mathbb T\) 表示其整 Hecke 代数。若取素于 \(p\) 的 Hecke 算子生成的子代数，下列论证原样成立；涉及 \(U_p\) 的陈述取其在素水平新部的作用，即负 Atkin–Lehner。在连通核分支和常规定标下这是带相应号的 \(p\)-Frobenius在超奇异除子上的作用。为避免归一约定，以下对素于 \(p\) 的 Hecke 代数 \(\mathbb T^{(p)}\) 陈述节点结论。扭点引理仍用完整 \(\mathbb T\)。

**全真原域的扭点消失。** \(A(H)[\ell]=0\)。由 Mazur II, Prop. 9.7，素水平 Eisenstein 理想指数为 \({\rm num}((p-1)/12)\)，与 \(\ell\) 互素。若有 \(\ell\)-挠，则有限非零 \(\mathbb T\)-模 \(A(H)[\ell]\) 中有某极大理想 \(\mathfrak m\mid\ell\) 消去的非零点。因 \(H/\mathbf Q\) 正规，\(A[\mathfrak m](H)\) 为 \(G_{\mathbf Q}\)-子模。Mazur II, Prop. 14.2 给 \(A[\mathfrak m]\) 是其剩余域上的不可约二维表示，行列式为 \(\bar\epsilon_\ell\)（在好素处 Hecke 特征多项式的常数项为该素）。所以全 \(A[\mathfrak m]\) 通过 \({\rm Gal}(H/\mathbf Q)\) 因子化。此群恰为 \(D_{2n}\times S_3\)，其交换化指数二；然而 \(\bar\epsilon_\ell\) 的像阶为 \(\ell-1>2\)，矛盾。这里无需对 \(A[\ell]\) 选一特定整同源模型或明算扭点，也不假设每个复新形式的残余像预先很大。

[Barry Mazur, *Modular curves and the Eisenstein ideal*, II, Propositions 9.7, 14.2；后者印刷页115](https://pmihes.centre-mersenne.org/item/10.1007/BF02684339.pdf#page=84)

**同一 \(\chi\) 的节点整理想。** 令 \(O\) 为足够大的 \(\ell\)-进数域整数环，包含全部素水平 Hecke 特征值和 \(\mu_n\)；固定代数系数到该域的嵌入。令 \(I_\chi^{\rm MW}\subset\mathbb T^{(p)}\otimes O\) 为在所有具有真 \(g,V_\chi\)-型非挠点的复 \(g\) 上取零的算子理想。设 \(S_i=\bar J_i\) 为原邻点在同一 \(p\) 位的真超奇异节点。以点的形式自由生成几何超奇异模 \(\mathscr B\)，Hecke 作用取循环同源目标及其重数（从固定点出发的除子作用）。对每两不同 \(S_i,S_t\)，有
\[
      I_\chi^{\rm MW}([S_i]-[S_t])
       \ \subset\ (1-\chi(\sigma))\,\mathscr B\otimes O. \tag{1}
\]
在中央值逆否已证明的分支，以 \(I_\chi^{\rm an}\) 替代 \(I_\chi^{\rm MW}\) 仍成立，前一理想要求在所有 \(L(g\otimes V_\chi,1)=0\) 的复系统上取零。

证明。真差类 \(\gamma_{it}\in H^1(C,A(H))\) 来自 \((\chi,(j-J_i)/(j-J_t))\)，其循环代表在范数零格中。前一引理使 \(H^1(C,A(H))_\ell\simeq H^1(C,A(H)/{\rm tors})_\ell\)：有限素于 \(\ell\) 的扭群在正阶 \(C\) 上同调全消。以 \(O\) 扩系数，取 \(S_3\) 标准幂等元后的整代表 \(x\)。设
\[
 P_\chi(Z)=\prod_{\substack{\theta\in\widehat C\\\theta\ne1,\chi}}
              (Z-\theta(\sigma))\in O[Z],\qquad
 P_\chi(1)=n/(1-\chi(\sigma)).
\]
\(P_\chi(\sigma)x\) 在特征零中落于指定复嵌入的 \(\chi\) 空间，无平凡分量；其 \(S_3\) 型仍是 \(B\)。故任何 \(T\in I_\chi^{\rm MW}\) 消去此点，扭点自由格嵌入有理格使整消失也成立。在 \(H^1(C,\cdot)\) 中 \(\sigma\) 等于一，得到 \(P_\chi(1)T\gamma_{it}=0\)。对同一 \(p\) 位的连通核分支，取值是满射的单位角色 \(\bar\chi_w:k_w^\times\to C_n\)，在节点差各系数上可分别插值到任意剩余单位。对任一素于 \(p\) 的循环 Hecke 对应，利用自伴和作用在函数上的范数，\(T\gamma_{it}\) 的取值正给 \(\bar\chi_w\) 作用于 \(T([S_i]-[S_t])\) 的带重数各项。此说明也可对多项式 \(T\) 按线性、乘法推得；所有测试点在 \(\mathbf F_{p^2}\subset k_w\)。因此每个系数 \(b\in O\) 满足 \(P_\chi(1)b\in nO\)，即 \(b\in (1-\chi(\sigma))O\)。这证明 (1)。同一原 \(p\) 及其复 \(\chi\) 始终固定；整扩域容许上面理想选用彼此不互为 Galois 共轭的复系统。

**可否定原点的检验及全体消零数。** 设 \(\kappa\) 是 \(O\) 的剩余域，\(w\in\mathscr B\otimes\kappa\) 是上述节点差。如果某个剩余极大理想的局部投影 \(e_{\mathfrak m}w\ne0\)，(1) 迫其至少一个特征零 Hecke 提升有真 \(g,V_\chi\)-型秩；在适用的解析分支，至少一个这样的提升在指定中央点消失。这里 \(e_{\mathfrak m}\) 是完整有限 \(\ell\)-进 Hecke 代数分解的整幂等元，通过在 \(\mathbb T^{(p)}\otimes O\) 中取对应分量作用。特定残余类如只有一个复提升，直接强制这个提升的中央零；有多个提升时，单个提升非零不够。只要一个被原节点看到的剩余类的所有提升中央值非零，就排除这些实际数据。更定量地，
\[
 \#\{g:L(g\otimes V_\chi,1)=0\}
 \ \ge \ \dim_\kappa ((\mathbb T^{(p)}\otimes\kappa)\,w)
\]
于已付解析范围内成立；因 \((\mathbb T^{(p)}\otimes O)/I_\chi^{\rm an}\) 是有限无挠 \(O\)-模，在分式域上秩至多左侧，(1) 给其剩余模到右侧循环模的满射。以上是按 \(p,\ell,S_i,S_t\) 可在有限 Brandt 模上直接计算的数，保留各系统间的整同余。

**导子及下降边界。** 令 \(\varepsilon=\chi_K,\delta=\chi_k\)，\(q(B)\) 为 Artin 导子。原 \(\ell\)-初旋转只在 \(K\) 的 \(p\) 位分歧：潜乘法素的射影惯性因非裂正规化子的阶素于 \(p\) 而平凡；潜好惯性因子来自好特殊纤维自同构，素因子只有 \(2,3\)。故对 \(v\ne p\) 有 \(D_\chi|_{I_v}\simeq{\bf1}\oplus\varepsilon|_{I_v}\)，即使在野二处亦成立。\(p\) 处 \(V_\chi\) tame 且无不变量。对所有这些 \(g,\chi\) 的有限算术导子精确为
\[
   q(g\otimes V_\chi)=q(V_\chi)^2
      =\big(p^{4-2a_p(B)}q(B)\,q(B\varepsilon)\big)^2 .
\]
这里 \(q(B)\) 正是原非正规三次域的判别式绝对值。若 \(B\) 在 \(p\) 未歧，把 \(\chi\) 改作平凡角色得到两个中央因子；各因子的根号均为 \(\delta(c)\delta(p)\)，因 \(p\) 处二次维未歧表示扭 Steinberg 的符号为其 Frobenius 行列式，而其他有限位根号乘积为其无限位行列式。两符号为负的原支，其低导子乘积已经恒零。无论此符号如何，(1) 自身没有证明在所有变化原域上存在可用的非零提升。