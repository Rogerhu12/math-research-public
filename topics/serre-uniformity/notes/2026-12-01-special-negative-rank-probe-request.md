# R1780 原 special 负 Abel 三行与真实负周期：新有限请求

本次只取 $p=47,59,83$，不重跑旧正 CM Hankel、完整旧 whole 或 Gaussian 低行列式。程序为本提交的 `scripts/r1780_special_negative_rank_probe.py`；请求为 `ci/r1780-special-negative-rank-request.json`，公开工作流为 `.github/workflows/serre-r1780-special-negative-rank.yml`。仅公开 Actions 执行数学程序；根进程只读取源码与原始运行输出。

## 1 原输入与完整证书

以 R1774.(7) 的完整三次 Artin 迹定义负 special 基；三次纤维中的全部根/非约化长度都计入，另用 Newton 迹核对同一完整迹。不从分裂根数偷换迹。原坐标 $V(16/z)=Z$ 的方程为 $z^3+(60-108Z)z^2+768z-4096$。新基的核维数和额外目标行都由原模型检查。

取 R1233.(10) 的两块实际有标记 Cartier，先分别对原全部超奇异节点核对两个箭头，再以它们的乘积作用负臂。输入 $B^j=(1-X)^j$，负常周期与 Abel 系数同时用 R1768.(1–2) 的原 $F,G,W$，没有把系数 Frobenius 另乘到余场。

输出整个 special 基、$Q^2$、三层作用后的原 Abel 多项式行、全部非零三阶子式及完整 Bézout 合并链。先除各 Abel 行的共同 $y$，最后仅剥去原点因子；剩余 gcd 为一才排非零几何共根。也输出完整负臂与 special 上的 $L_-,L_-Q^2,L_-Q^4$ 三行，保留其实际秩。尚未运行，不先填任何秩或 gcd。

## 2 常周期输出可消费的范围

记 $\bar R=R/pR$，$\lambda=\bar q^2$。R1233 的原配对恒等式把真实负周期及其偶轨识别为
$$
 L_-(qse)=c\,\vartheta(y_Ps),\qquad
 L_-\!\circ(Q^2)^j(qse)=c\,\vartheta(y_P\lambda^js),
$$
其中 $c$ 为同一非零标量，$\vartheta$ 在原整 $R$ 上完美。因此有限三行的秩不超过 $\dim_{\mathbf F_p}\bar y_P\bar R$。

原 $d_+$ 为 $(y_PR+pI)/pI$ 的维数，映到 $\bar y_P\bar R$ 的自然映射是满射：$pI\subset pR$，代表 $y_Pr$ 的全部像正为 $\bar y_P\bar R$。所以
$$
 \operatorname{rank}(L_-,L_-Q^2,L_-Q^4)\le \dim\bar y_P\bar R\le d_+.
$$
这一步没有假定 $I/pI\to R/pR$ 单射，也不需要 $r_M=n$。若本次某行实际给秩三，则该素数全部 $d_+\le2$ 支均排除；程序字段沿原约定保留较弱的 full-rank 标签，实际数组与本段证明支持上述较强范围。special 版本用 R1780 的 $B_s/R_s$ 完美对偶，得到相应 $d_{+,s}$ 不等式。

与此不同，三行 Abel 最大子式 gcd 的应用保留 R1780 的原活跃商/满秩假设。不能把两个输出的适用条件混同，也不能从三个素数的结果宣称全素数排除。

## 3 回执要求

工作流只 clone/fetch/checkout 精确 `GITHUB_SHA`，不另作未消费的 pull。实际日志须给源提交、脚本、参数、两个依赖文件和结果的 SHA256，以及恰好三条完整结果。若任一断言失败，保存完整错误及已产生行，不记 completed。结果成功后原始数组与日志身份另行登记；本请求不计已完成有限输入。
