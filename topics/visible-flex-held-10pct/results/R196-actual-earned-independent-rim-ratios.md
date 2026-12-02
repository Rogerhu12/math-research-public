# R196. 三个真实返回的独立 Darboux 项在完整角圈上均比 keep 增大

固定 R193 的 keep 实际环/肩，及 run46891761200 的三个实际返回对。这里每个对象都是自己的存储物理端迹，包含全部有限 Fourier 系数。对它们定义 R14 的独立项

\[
I=\left\|(e_{\rm sh}-e_{\rm ann})/C_{\rm sh}\right\|_{L^\infty(S^1)}.
\]

下表为准确有理数核验后向外显示的区间，覆盖完整材料角圈。

| 实际对 | 严格包围区间 | 有理二分次数 | 下界见证的 $\cos(2\theta)$ |
|---|---:|---:|---:|
| keep | $[4.87865648161,4.87910677033]\,10^{-8}$ | 71 | $-153/1024$ |
| 1/2 | $[7.48568786872,7.48568786874]\,10^{-8}$ | 36 | $-1$ |
| 3/4 | $[1.08585680118,1.08585680120]\,10^{-7}$ | 26 | $-1$ |
| 29/32 | $[1.48309911965,1.48309911966]\,10^{-7}$ | 22 | $-1$ |

因此三份新对的独立项均严格大于 keep。1/2 的准确下界除以 keep 的准确上界大于 **1.53423**。它仍低于先前使用的保守上界 $8.928795674102\,10^{-8}$；另外两份的准确下界已超过这个旧预算。较小的坡缝、混合缝和径向二阶缝，不能替代这一独立项的比较。

## 真实非线性端迹

程序逐个认证原环文件、完整物理度量、原始肩状态、物理肩、已完成的成对回执及其 checkpoint。物理外高的每个系数也须相同；所有 macro 窗在材料圈内侧结束。它没有使用 45 列的线性化径向二阶项。

将每个存储 binary64 数准确地转成有理数。设材料圈半径为 $r$，背景坡为 $w$，共同外高为 $h$。对任一侧的完整物理径向坡 $p$ 和二阶导 $a$，直接构造

\[
C=h_{\theta\theta}+\frac{r p}{1+w^2},\qquad
b=p_\theta-\frac{h_\theta}{r},\qquad e=Ca-b^2.
\]

所有乘积都保留完整余弦/正弦卷积。于是 $N=e_{\rm sh}-e_{\rm ann}$ 与 $C=C_{\rm sh}$ 均为 $t=\cos(2\theta)$ 的有理多项式。程序先准确证明 $C_0>\sum_{j>0}|C_j|$，故整个角圈的分母严格正。

## 完整区间上的商界

把 $N,C$ 统一升到相同次数。在任一二分闭区间上，用同一 Bernstein 基 $B_i(t)$ 写为

\[
N(t)=\sum_i n_iB_i(t),\qquad C(t)=\sum_i c_iB_i(t).
\]

若全部 $c_i>0$，则

\[
\frac{N(t)}{C(t)}
=\sum_i\frac{n_i}{c_i}\,
\frac{c_iB_i(t)}{\sum_j c_jB_j(t)}.
\]

右侧权重非负且和为一。因此该叶上 $|N/C|\le\max_i|n_i|/c_i$。叶端点的准确商值提供全局下界；若分母系数尚非全正，或上界未进入当前下界的 $1+10^{-4}$ 倍，继续有理 de Casteljau 二分。终止时逐叶检查首尾为 $[-1,1]$ 且相邻端点完全相同，没有遗漏。程序还以准确分数比较检验最终浮点显示的向外方向。

每份回执保留准确上下界、下界见证、全部有理叶的摘要和源依赖 SHA。三个新对的最大值均由端点 $t=-1$ 达到，完整叶的上界也验证这个值；keep 则保留表中的窄区间。

## 复现与适用范围

[核验源](../scripts/resume_980f70e5/verify_earned_rim_ratio.py) 的 SHA-256 为 `b7991c4cc4ac960773b4e17c05c4d367b7f82847bf2fdb65dd9741ba5f80650e`。从 [原工件清单](../scripts/resume_980f70e5/parameters/earned-35d-sources.json) 恢复实际原环/肩，以 `--field`、`--geometry`、`--shoulder` 和对应 `--paired-receipt true-rim.json` 运行；keep 使用同一成对回执的 `--side parent` 与真实 parent 文件。成对回执旁须有原 `checkpoint.json`。

| 小回执 | SHA-256 |
|---|---|
| [keep](../scripts/resume_980f70e5/parameters/earned-rational-rim/keep.json) | `a329b2783e97fe406f9f8c437dd7f1413240e428ef1f8f9447730ff471470d49` |
| [1/2](../scripts/resume_980f70e5/parameters/earned-rational-rim/half.json) | `f074896acc12c2060a3fa8f60b423424471d24881c7c96e35bdc7fc74b5a8c04` |
| [3/4](../scripts/resume_980f70e5/parameters/earned-rational-rim/three-quarters.json) | `f7bcaa481d36ac628360fa70ab1c223144a82b6600ce79631850bd7b3551328d` |
| [29/32](../scripts/resume_980f70e5/parameters/earned-rational-rim/29-of-32.json) | `ebce3c415273d3435bbe0f3168d90fcde9aac5f659ec7b18e75661fdfe489827` |

根直接执行全部四对；另一代理逐式审查并从 half 的实际物理 NPZ 独立复现，输出逐字相同。这证明所列有限端迹的完整角圈断言。候选之间的材料度量不同；该表不是固定度量的精化序列。完整共同 Cartesian 接缝、闭曲面和同一物理度量的真正精化仍需各自完成。
