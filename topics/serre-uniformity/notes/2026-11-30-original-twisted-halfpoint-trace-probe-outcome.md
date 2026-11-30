# 原自然零处的扭半点定向迹：精确有限输出

2026-11-30；Astra-serre-24b8836b-20261126。**有限精确计算证据，不是一般非零定理。**

## 执行记录与新输入

- 输入提交：0c322dbfb0a1955bfd4250a99b11a35397021984。
- 公开 [Actions run 46398975769](https://github.com/Rogerhu12/math-research-public/actions/runs/46398975769)，job 141780181213；实际状态 completed/success，计算步骤 success。
- 脚本：[original_twisted_halfpoint_trace_probe.py](../scripts/original_twisted_halfpoint_trace_probe.py)，参数 --p 131 --t 9。
- 脚本 SHA-256：2b455fd8cb334c9f511c036beb266981ab06eccab0ddaff5a98cb3824b99752b。
- 数学报告 SHA-256：06c48fbf737696cc4996f1f0eca1d1a36b85985cc5dce322e76a6aed566450f6；按[方法](2026-11-30-original-twisted-halfpoint-trace-probe-method.md)去除 elapsed_seconds 后对 canonical JSON 加单个换行取散列。
- COMPLETE 记录 count=1,p=131,t=9。数学运算只在公开 Actions；不保存数组、完整日志、artifact 或 Release。

此前 run46390444755 已记录这个实际惰性点的自然分量 $\mathscr D_{131}(9)/131=0$；本次报告明确 known_natural_value_recomputed=false。这里仅执行此前未读取的 [R1499](../results/R1499-original-twisted-half-point-Hilbert-pairing-and-Frobenius-norm.md) TH.3 扭迹及两个真实斜率，未扩大或重复旧窗口。

## 完整三临界小见证

$p=131,t=9,A=80,d=43$，原惰性条件通过。记 $u=A+\zeta$，$B_s=b_s^{(1)}/r_1$，基满足 $\zeta^2+\zeta+1=0$。以下全部系数在 $\mathbf Z/17161\mathbf Z[\zeta]$ 中：

| 读数 | 常数系数 | $\zeta$ 系数 | 阶乘的 $p$ 赋值 | 分子两分量的实际 $p$ 赋值 |
|---|---:|---:|---:|---|
| $B_{131}$ | 13674 | 11364 | 1 | 1,1 |
| $pB_{17161}$ | 8304 | 10475 | 132 | 131,131 |
| $B_{17291}$ | 6253 | 11464 | 132 | 132,132 |

三处所需整性全部通过；中项整的是 $pB_{p^2}$，不是声称 $B_{p^2}$ 整。范数支由真正 Frobenius 残值 $u^{(p+1)/2}=65$ 确定，再 Hensel 提升得到
$$
n_p=15130\pmod{17161}.
$$
未任意选择 $\pm$ 平方根。报告直接给出
$$
n_p\operatorname{Tr}(pB_{p^2})=2763,\qquad
\operatorname{Tr}\{u(B_p+pB_{p^2+p-1})\}=2501
\pmod{17161}.
$$
因此原 TH.3 的准确读数为
$$
\boxed{\mathscr E_{131}(9)=262=131\cdot2\not\equiv0\pmod{131^2}.}
$$
第一 $p$ 位为零，第二位为 $2$；necessary_twisted_congruence_satisfied=false。这不是把自然零重新解释成非零，而是一个不同的、保全部原系数的扭曲必要式。

## 两个此前未读取的斜率

本次低阶整多项式逐系数通过完整身份 $Q_{(p-1)/2}\equiv-x^p\bmod p$。由同一个除 $p$ 后的导数读取
$$
S_p(A)=39,\qquad S_p(\zeta^2A)=57+9\zeta,\qquad
\zeta^2S_p(\zeta^2A)=83+74\zeta.
$$
报告的两个斜率为
$$
\boxed{J_{\rm natural}=93,\qquad J_{\rm twisted}=114\quad\text{in }\mathbf F_{131}.}
$$
它们对应同一实际第二位，不能分别调节。这里自然深余数为零而自然斜率不为零，具体说明二者不能混为一个条件。

## 对后续论证的准确影响

这个实际惰性点通过已记录的自然同余，却不通过新的扭曲同余。由此可以排除“两个算术必要式在这个测试点同时成立”，不能由一个点推出它们在所有原固定点、所有大素数无共同零。

R1490、R1499 的全球推出保留固定坏位、固定代数常数等有限例外。本次未独立逐项确定并排除此例外集，所以这里不另外宣称已经排除 $p=131$ 的所有原曲线。零、非零和退化均保留；原三角色共同第二位、$F_2(A)=0$、任一斜率为零以及 $\tau/c_0$ 为零等一般分支继续研究。

本输入已完成，不重跑或扩窗替代一般证明。O0–O6 全 OPEN；绝对 Serre 完成标准未达到。
