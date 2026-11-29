# R1293：固定任意有符号二挠域后，仅余五个类数一纠缠域

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。**已证明。**

令 $E/\mathbf Q$ 非 CM，$p>37$ 异常且 $p\equiv1\pmod3$。记 $H=\mathbf Q(E[2])$，$k_2=\mathbf Q(\sqrt{\Delta_E})$ 为有符号二挠判别式域，$D=|D_{k_2}|$，$k_N$ 为原非分裂正规化子除以 Cartan 的二次域。固定任意一个实际或待检的**实或虚**二次域 $k_2$。则对充分大 $p$，这样的曲线必须满足
$$
 k_N=k_2\in
 \{\mathbf Q(\sqrt{-11}),\mathbf Q(\sqrt{-19}),
   \mathbf Q(\sqrt{-43}),\mathbf Q(\sqrt{-67}),\mathbf Q(\sqrt{-163})\}.
                                                               \tag{SF.1}
$$
这对非整、整 $j$ 均成立。若 $k_N\ne k_2$，全体变化域满足有效界
$$
      p\le (C_0 D^{24})^{310},\qquad
      C_0=(16^2\,8^6)^2\,24^{12}.                             \tag{SF.2}
$$
因而此支有绝对的 $D\gg p^{1/7440}$。这里不要求 $D$ 奇，也不要求 $k_N$ 或 $k_2$ 预先有给定的类数。

## 1. 全部可能域与判别式

R1271 (TC.1)–(TC.4) 证明 $H/\mathbf Q$ 的群确为 $S_3$，其唯一二次子域为 $k_2$，$H/k_2$ 是反圆分循环三次扩张，实际 Artin 特征 $\theta$ 的有限导子 $\mathfrak f$ 为 $(1)$ 或 $(2)$。实 $k_2$ 的无穷处不分歧。特别固定 $k_2$ 时可能的 $H$ 属于固定的环类群的有限个三次商。在绝对判别式上，导子判别式公式对 $\theta,\theta^2$ 的贡献各一次，故
$$
             |D_H|=D^3 N_{k_2/\mathbf Q}(\mathfrak f)^2
                                                \le16D^3.        \tag{SF.3}
$$

原 $k_N$ 虚二次且在 $p$ 未分歧。若 $q\nmid 2pD$ 是奇素位，则 R1271 给 $H$ 在 $q$ 未分歧。潜在乘法约化处，R2 的模 $p$ 惯性至多标量。潜在好约化处，这里的有限惯性不能含三因子，因为原模 $p$ 表示在惯性上忠实且落在阶 $2(p+1)$ 的行列式一正规化子里；$q=3$ 也包括。对奇 $q$ 只余 $1,2,4$ 的循环群，阶四生成元的模二作用为换位，与 $H$ 未分歧矛盾。阶至多二的惯性均为标量。此为 R1277 §1 的**奇处证明**，没有用它随后控制二进惯性时的 $D$ 奇假设。因而 $k_N$ 的奇分歧素数都整除 $D$。写 $k_N=\mathbf Q(\sqrt m)$，其中 $m<0$ 平方自由，则 $|m|\le2D$、$|D_{k_N}|\le8D$。在固定 $k_2$ 下的全部候选 $k_N$ 亦有限。无需知道二处属于哪一个更细的惯性型。

## 2. 异域的三轮换与惰性素数见证

设 $k_N\ne k_2$。则 $H\cap k_N=\mathbf Q$。取在 $Hk_N$ 未分歧的 $q>3$，使其 Frobenius 在 $H$ 是三轮换、在 $k_N$ 为非恒等。假定 $q\ne p$。原 $E$ 在 $q$ 不可能潜在乘法：Tate 二次扭在二挠点上作用平凡，而其二挠中真实 $\mu_2$ 的唯一非零点固定，和三轮换矛盾。

故 $E$ 潜在好。此时有限惯性在 $T_2E$ 上忠实，模二平凡。由于 $q>3$，好特殊纤维的自同构群为阶 $2,4,6$ 的循环群或其子群。三阶元在 $\ker(\mathrm{GL}_2(\mathbf Z_2)\to\mathrm{GL}_2(\mathbf F_2))$ 的 pro-$2$ 群中不可能。若阶四元在该核，则其平方在 $1+4M_2(\mathbf Z_2)$，与该平方为 $-I$ 矛盾。故实际惯性至多 $\pm I$。非平凡时以局部二次特征去掉它：$q$ 为奇数使其惯性上的非平凡二次特征唯一，取 $\mathbf Q_q(\sqrt q)$ 的特征即延拓之。由 Néron–Ogg–Shafarevich 得到真正好约化的二次扭 $E'/\mathbf Q_q$，剩余域仍为 $\mathbf F_q$；原本好时取平凡扭。

$E'[2]=E[2]$，故 $a_q=q+1-|E'(\mathbf F_q)|$ 为奇数：三轮换在 $\mathrm{GL}_2(\mathbf F_2)$ 的迹为一。另一方面 $q$ 在 $k_N$ 惰性，任意 Frobenius 提升均在非分裂 Cartan 外，那里每个矩阵迹零；在 $E'[p]$ 上乘一个二次扭标量仍是零迹。因此 $p\mid a_q$，而真正的 Hasse 界给
$$
                       p\le |a_q|\le2\sqrt q .                 \tag{SF.4}
$$
$E'$ 仅用于这一处，不要求它是事先选定的全局扭。若 $q=p$，(SF.4) 的模 $p$ Frobenius 证明不适用；此时直接用 $p=q$。故无论如何，这种见证均有 $p\le q$。

## 3. 无条件有效见证的域和常数

置 $L=Hk_N$、$L'=L(\sqrt6)$；$[L:\mathbf Q]=12$。$\mathbf Q(\sqrt6)$ 的判别式为 $24$，使 $2,3$ 在 $L'$ 都分歧。$L'/\mathbf Q$ 正规，限制到 $L$ 为满射，故 $(\text{三轮换},-1)\in S_3\times C_2$ 的任一提升定义一个共轭类，其所有限制均有 §2 的性质。这不需要 $\mathbf Q(\sqrt6)$ 与 $L$ 不交。合成域的判别式界给
$$
 |D_L|\le |D_H|^2|D_{k_N}|^6\le16^2 8^6 D^{12},\qquad
 |D_{L'}|\le |D_L|^2\,24^{12}\le C_0D^{24}.                    \tag{SF.5}
$$
第一步可用线性不交的整基乘积所张的整序判别式。第二步若有交，则 $L'=L$，该不等式亦成立。Kadiri–Wong Theorem 1 对任何非平凡 Galois 数域扩张和任意共轭类，给一个未分歧的一次素理想、范数至多扩域绝对判别式的 $310$ 次幂。应用于 $L'/\mathbf Q$，所得是有理素数 $q\le |D_{L'}|^{310}$；它不是二或三，并给上述原 Frobenius，亦在两个原域中未分歧。代 §2 的 $p\le q$ 即为 (SF.2)。原定理涵盖可能的实异常零，这里未使用 GRH 或“足够大判别式”的附加前提。[Kadiri–Wong, *Primes in the Chebotarev density theorem for all number fields*, Theorem 1，作者修订稿第 1 页](https://arxiv.org/pdf/2105.14181#page=1)

## 4. 固定域的最终剩余集合

固定 $k_2$ 后，由 (SF.2) 排去所有充分大 $p$ 的异域分支。剩余 $k_2=k_N$ 必为虚二次域。如果 $h(k_2)>1$，R63 (63.4) 对这个固定域给只依赖 $D,h(k_2)$ 的 $p$ 上界。若 $h(k_2)=1$，R1271 §2 的三次环类商强制二在 $k_2$ 惰性，同时 $\mathbf Q(\sqrt{-3})$ 的全局单位已满射到 $(\mathcal O_{k_2}/2)^\times$，该域排除。由已知虚类数一域名单，恰余 (SF.1) 所列五个域。这里暂不从 (SF.1) 排除这些域中 R1285 的非整 $j$ 纠缠族；它们的复二挠域、辛 $2p$ 标记和 Kummer 约束仍如 R1285–R1291。这个全局固定域结果没有要求预先给一个 CM 对照曲线或从仅剩余模 $p$ 迹猜整数迹。

来源为 [R2](R2-exact-tate-local-criterion.md)、[R63](R63-all-prime-classes-and-quotient-discriminant-growth.md)、[R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md)、[R1277](R1277-original-odd-two-division-discriminant-and-dyadic-inducing-field.md) 与 R1285。本文未运行数学程序。
