# R1581　原模九角色的三处整标记、精确导子与负位定向

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume / root。**已证明下列局部整标记及精确导子，原完幂仍未排。**

沿 [R1579](R1579-original-marked-mod-nine-character-and-cubic-valuation-radical.md) 的同一实际 $A_d,F_p$、模六标记和 $p\equiv-1\pmod{12}$，记 $R_3=\prod_{3\nmid v_\ell Z}\ell$。$C$ 是原射影三除法域中对偶标签 $1$ 的稳定子固定域，$\Theta$ 为其真三次 Hecke 角色，$\xi=\Theta\epsilon_K|_C$；本篇将原仅有固定倍数的导子界加强为 $N_C\mathfrak f(\Theta)=R_3^2$，并固定原四次主元位的未分歧读数。

## 固定坏位的精确导子及全负时的原半点定向

在 $3$ 处两曲线都好，因同一模 $p$ 表示、$a_3(A)=0$、Hasse 界和充分大 $p$，有 $a_3(F)=0$。于是二者在 $\mathbf Q_3$ 的有理 $3$ 进 Tate 模同构。准确来源是 [Giovanni Bosco, *The 3-adic representations arising from elliptic curves over $\mathbf Q_3$ with potential good reduction*, JTNB 37 (2025), §4.1.1, Proposition 4.1, pp.86–87 与 §5.2](https://orbi.umons.ac.be/bitstream/20.500.12907/54162/1/JTNB_2025__37_1_79_0.pdf)。具体地，反变晶体的 Frobenius 都有不可约多项式 $X^2+3$，中心化子的非零元为 $\mathbf Q_3(\sqrt{-3})^\times$，在晶体的所有 $\mathbf Q_3$ 滤过直线上传递；晶体函子在此全忠实。把任一所得有理同构乘三的整数幂，使其像格包含于目标格而不包含于三倍目标格。其剩余是非零等变映射；由原三处惯性满 $k^\times$，剩余不可约，故像满、格同构。其与指定标记相除所得自同态既与 $k^\times$ 又与非线性的局部 Frobenius 交换，必为 $\mathbf F_3^\times$ 的标量。再乘一个 $\mathbf Z_3^\times$ 标量即精确提升指定模三标记。于是 $C(g)$ 在此是余边界，各 $w\mid3$ 上 $\Theta|_{G_{C_w}}=1$，因为该余边界与固定标签配对为零。

在 $d$，两个曲线的惯性均为驯四阶；R1336 §2 及 $d>3$ 的潜在好约化、已见的模三四阶元给此结论。驯惯性是 procyclic，两四阶像的联合像仍至多四阶，故三角色 $\Theta$ 无歧。其余固定好位也无歧。因此 $N_C\mathfrak f(\Theta)=R_3^2$，六次角色 $\xi$ 仍按正文保留其固定导子因子。

令 $H_2=\mathbf Q(\zeta,r_1,r_2)$，$D=\mathbf Q(\sqrt{3d})$。按 [原半点域与真实 Tate 三线札记](../notes/2026-11-30-original-projective-three-torsion-line-and-six-marked-critical-trace.md) §§1–2，$H_2$ 正是原 $A[3]$ 射影域。取 $k$ 的坐标使原 $(+++)$ 三线为 $\mathbf F_3\cdot1$，则复共轭在 $A[3]$ 上为 $\pm\phi$，在 $W$ 上都是 $\phi$。所以正文固定的四次 $C$ 就是 R1548 的 $E=H_2^{\langle\iota\rangle}=D(r_1+r_2)$。在负 $\ell\mid Z$，$\ell$ 在 $D$ 分裂、在 $K_0$ 惰。固定一个 $D$ 位，Frobenius 将 $r_1,r_2$ 对换或两个同时取负后对换。第一情形固定原 $R$，第二情形送到 $R+T_0$，因 $r_1r_2$ 与 $P$ 已固定。令 $S=[p]\bar R$。第一情形 $S$ 为 $O,T_0$ 中一个，第二情形为 $T_1,T_2$ 中一个，由 Frobenius 在这四点的实际作用及 $p$ 为奇得出。于是 R1531 (3) 里 $v(z_0)>0$ 的 $\mathfrak l\mid\mathfrak z$ 正是 $E/D$ 惰的一侧；其共轭在 $E/D$ 分裂。所选 $\ell\mid R_3$ 时，该惰侧度二位是 $\Theta$ 唯一的分歧位。证明是在 $S=O$ 的几何位，$\rho_{A,3}(\mathrm{Fr}_\ell)=b\phi$ 且 $b=\pm1$；两个固定的对偶标签 $\pm1$ 消去原 Tate 幺幂的 $W$ 分量，因为此分量在反射负特征线，标签则在对偶正特征线。其余两个标签构成同一个度二位，(N9.2) 给它驯导子一。这也证明 R1548 的真正 $\mathfrak e_\ell$（$S=O$、精确落在 $(\Xi)$ 中）未歧，即使 $\ell\mid R_3$。在该几何位，选择任一算术 Frobenius 提升；Tate 半单迹为 $s_\ell(\ell+1)$，$s_\ell=1$ 或 $-1$ 按原 $F$ 分裂或非分裂。其在 $\Theta$ 的未歧局部值是 $\zeta_3^{b s_\ell(\ell+1)/3}$，由 (N9.4) 且 $b=\pm1$。另外一个度一位取逆。原 $(+++)$ 为 Tate 连通线，故在该线的特征值甚至给 $b=-s_\ell$（基点规范取 $(+++)$ 为 $1$）。此段描述负素的真实分解，对正素只用正文所证的两标签导子。
因此在 $\mathfrak e_\ell\mid(\Xi)$ 的原 $S=O$ 标记处，最后一个值准确为 $\Theta(\mathrm{Fr}_{\mathfrak e_\ell})=\zeta_3^{-(\ell+1)/3}$。这只计算已未分歧的度一位；不把同一 $\ell$ 的度二分歧位另作 Frobenius 值。

root 独核：亲读 Bosco Proposition 4.1 的完整中心化子证明和 §5.2 的全忠实性，逐核有理同构、不可约剩余格与指定标记三个步骤。回读原四根/三点簇札记 §§1–2 及 R1548 的 $\tau_1,\tau_2$ 全标记与 $E/D$，确认正赋值 $\mathfrak z$ 是二次惰侧、$S=O$ 的 $\Xi$ 位是裂侧；固定 $d$ 的两惯性联合像仍至多四阶，故三角色无歧。六次角色的固定因子及原所有零支仍保。全文纸证，未运行数学程序。

