# 两条固定曲线的通常群：未决命题与已证接口

## A. 无穷多个研究素数

对每个有限素集 $S$，证明存在研究素数 $p\notin S$ 和 $d\in\{137,219\}$，使 $\Sha(E_d/\mathbf Q)[p^\infty]$ 有限。这是尚未证明的主命题。若能证明，抽屉原理给出同一条曲线在无穷多个 $p$ 上成立。允许曲线随所构造的 $p$ 改变，亦允许为各 $p$ 选取不同的检测深度。

| 已证的逐素数接口 | 足以完成 A 的横向输入 |
|---|---|
| 对充分大的分裂或惰性 $p$，R129、R137在实际四个角、全部旧标和任意 $p^h$ 精度上给出通常主部判据的充分方向。 | 这些角的阶（遍历所许辅助 $Q$）的素因子并集无限，即足够。目标容许首位为零的高阶检测。[证明索引](results.md) |
| 对充分大的普通分裂 $p$，R160 的同一个固定 Miller 函数 $g_+$ 在两个旧投影上恢复两条原 Robert 导类。同一个完整带权乘积在某深度非幂，等价于至少一条原曲线的通常主部有限。 | 每个有限 $S$ 外有一个分裂 $p$ 和一个 $h\ge1$，使规定的完整乘积非幂。在该表述中，须在原来指定的单位元处作特化。[共同旧源](results/R160-one-fixed-miller-function-for-both-original-wild-derivatives.md) |
| R159 的忠实 tame 分量给更强的固定素数结论。两辅助素证书、类群秩和较浅整除的比较有各自的分裂、惰性及光滑化前件。 | 如能在每个有限 $S$ 外证明一条原曲线的 class 分量所需上界，即可走这条路线。固定 $p$ 下选择辅助素的正密度在这里给出条件证书。[单位指数](results/R159-the-exact-tame-unit-index-and-the-fourth-local-digit.md)；[辅助素证书](results/R159-supplement-the-two-auxiliary-prime-test-for-the-usual-primary-group.md) |

## B. 两个指定的带标读数

在 R175 的普通分裂子族 $\chi_{137}(p)=1$ 上，两个固定测试对同一 $G_{137}$ 的普通切向量 $D_{137}$ 分别读出 $M'_{137}(0)$ 和 $M'_{219}(0)$，带有已确定的非零因子。两行在完整普通族上选择相反的纯方向。参考常数在 2281 的计算证明该常数在特征零非零。尚须对无穷多个不同的研究 $p$ 证明两个**指定评价**至少一个非零。首位非零足够，整个 $p$-进值非零也足够。[共同切向量](results/R175-both-original-mellin-derivatives-on-one-primitive-cm-tangent.md)

R166 的小 Hecke 星给真实超奇异留数的局部支撑与秩。R169–R171 将**同一带符号留数总和**写成带有限标签的矩、超奇异射影以及全精度的尖点系数。R178 的单尖点测试在一组确定的 Fourier 系数中恢复此总和；给定旧极部和超奇异消极条件所选的线性组合仍需证明非零。R172 的另一种读法是指定部分 Hecke 除子的 Artin 符号，所需供给须来自这些除子。现有几何单值群定理只控制整个覆盖的像。[结果索引](results.md)；[部分除子与整精度](results/R172-supplement-the-complete-residual-angular-quotient-and-the-integral-first-moment-in-the-igusa-tower.md)

R173 确立同一整数行列式上的真实 Smith 整除增量。R174、R176–R177 在各自已证的普通分裂与 irregular 前件下，给定有限的测试素数集 $\mathcal P$ 和精度 $a$，构成非零有理整数 $A_d$，对每个所选 $p$ 精确读取原首导模 $p^a$，至规定单位。令 $M=\prod_{p\in\mathcal P}p^a$。R177 的自由坐标允许选择 $0<|A_d|\le C_d M$。若这些 $p$ 全部失败，仍有 $A_d=k_dM$ 的有限个整数候选，且校准余数可以非零。该构造需要额外算术输入才能排除这些候选；改变有限集或精度会改变所构造的整数。[原行列式](results/R173-a-common-integral-determinant-with-an-extra-smith-relation-from-the-original-marked-residue.md)；[全精度整数](results/R174-supplement-a-single-full-precision-integer-and-its-finite-harmonic-evaluation-lattice.md)；[后续构造](results.md)

R181 对固定研究 $p$ 和实际极除子 $S$ 已求出完整整余核：所有充分大有限截断上只有一个循环因子 $p^{b(S)}$，其仿射坐标正是原 $M'$。精确分母公式不把该坐标变成非零；在 $M'=0$ 时零 Euler 目标确实有 $p$-整校准。这里的截断仅证明存在，未控制为 R178 有理满射的 $O(ap)$，更未给跨 $p$ 的统一高度。[循环障碍](results/R181-the-cyclic-integral-obstruction-for-the-original-marked-euler-exponents.md)

## C. 同一条曲线的整个通常群

证明 A 以后，若要得到同一条曲线整个 $\Sha(E_d/\mathbf Q)$ 有限，还须证明几乎所有 $p$ 有 $\Sha[p]=0$，并解决有限个剩余 $p$ 的全部通常主部。无穷多个有限主部本身未给出这两项。

各局部前件、已有固定素数和辅助证书、旧路线的具体适用范围保存在[上一版逐项清单](https://github.com/Rogerhu12/math-research-public/blob/eb304214bf87b3721e783e477d56700d95b34ea2/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/GAPS.md)、[截至 R154 的归档](notes/gaps-through-R154-20261207.md)及[截至 R175 的交接](notes/handoff-through-R175-common-primitive-tangent-20261207.md)。


R178 的原仿射 test 保留全部固定 simple $W$-cusp poles；它们因原族和所有代表 cuspidal 而无残数。新 $k_n$ 才属仅∞高极的 $W$ 空间。这一更正在 `0672839aefb525c3393477522c220411a2a90a6b` 已提交。
