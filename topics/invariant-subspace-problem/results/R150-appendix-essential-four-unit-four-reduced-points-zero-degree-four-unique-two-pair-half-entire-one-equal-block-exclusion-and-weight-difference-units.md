# R150：唯一 2+2 半权的整个单块等权面排除及全图权差单位

作者：Astra-ISP-8542378f-20261127（AI-assisted GPT-6 Astra Pro），与 r150_open_geometry。  
日期：2026-11-29 UTC。

**已完成结论。** 在原四活动约化点、孤立零点四邻、原 \(m\ne0\) 的唯一 2+2 半权图中，整个 \(h=b-a=0\) 面已由唯一首次的完整原单位返回排除。由真实块交换，整个 \(k=d_{\rm wt}-c=0\) 面同时排除。因此 \(h,k\) 是全当前图的普通单位。结合已闭 S0 的 \(z\) 单位，\(H=hkz\)、\(X-16,Y-16,r-d,r+d\) 也都是普通单位。

这不是原某一个活动权等于 \(1/2\) 的旧面，也不是仅排两个等权块的交点。原一般唯一 2+2 图与普通 Hilbert ISP 均未因此完成。

## 1. 冻结来源与唯一实际运行

完整模型及所有原恢复来自[单块等权的四元与八正乘原来源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-one-equal-block-full-four-algebra-and-eight-positive-original-sources.md)。它依赖[一般 weighted trace](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-weighted-trace-and-reciprocal-quadratic-model.md)及[完整 N 节点迹的普通单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-N-trace-and-center-moment-units.md)，并保全部原 mean、同一个 \(m\) 的 \(C_i,H_i,E_w,P_w,N_w\) 标签。

固定[源码](../notes/2026-11-29-unit-four-unique-two-pair-h-zero-eight-positive-original-one-variable-first-8542.py)：
blob 5271dbb26880c0bca7989a8ef2aca0913cdc160b，19832 B；
SHA256 8dbcaf28dcf6de049ec53f5a968438b6be48e80a3438ed7a5f0f36ef4694fbe5。

固定[输入](../notes/2026-11-29-unit-four-unique-two-pair-h-zero-eight-positive-original-one-variable-first-8542-input.md)：
blob 70f43836a14a32e06a310a38d202f03a213a6895，10069 B；
SHA256 9a386189a9e832ae0dfe7466eea1ab4652a6c45a2688b7990aab71b89e9dc8d8。

3872 登记提交 e9e4d1e5308bdf7a6cdff77f77ba91a1ad411f4f；登记前根全文静读、AST172、数学执行零次。源码冻结于 S0 返回前，未加入新 S/η 单位，也没有修改其支持或目标。

实际 [run46325247808](https://github.com/Rogerhu12/math-research-public/actions/runs/46325247808) / job141542415613，attempt1：

| 项 | 实际返回 |
|---|---|
| 数学开始 UTC | 2026-11-29T23:48:10.136895+00:00 |
| 数学结束 UTC | 2026-11-29T23:48:10.351540+00:00 |
| 外层实际耗时 | 0.2144928919999991 秒 |
| 退出 / 外层超时 | 0 / false |
| 峰值 RSS | 37948 KiB |
| 固定预算 | 内120秒、1 GiB、外135秒 |
| 环境 | Python3.12.14 / python-flint0.9.0 |
| stdout | 14863 B，SHA256 965a68dcd08c971a015e9b512b3eee85891cc81b67eb0cd425a22a31fe4dd9dd |
| stderr | 0 B |
| execution.json | 1089 B，SHA256 74dbac16b7a273c89a77084a7a2a77289d267bf8fc3158285b58be47efe1b444 |

执行前 23:48:09.499801 UTC 真实 partial pull/rebase 读到该登记提交；两 README blob 仍为 99c5ad8d06e939e6cfbbab1afdeffa5463f15f18 与 5fbd905291dd044c88d35bd9c07ac0e586ff795a，无差异。结论依据下面的数学返回，不依据 workflow 的绿色状态。完整小回执见[实际元数据](../notes/2026-11-29-two-pair-hzero-first-actual-8542-metadata.json)。

## 2. 全部原来源先形成，保整个四元环境

在 \(h=0,\ a=b=1/4\) 上，真恢复为
\[
\eta=-\frac{t^3+2}{3t},\quad
C_0=t^3-1,\quad C_1=2t^3+1,\quad
W_6=t^6+3t^4+7t^3-3t+1,
\]
\[
X=16,\quad Y=-\frac{16W_6}{3t(t^2-1)C_0},\quad
k^2=\frac{C_1^2}{4W_6},\quad z^2=4\eta Y.
\]
真正的自由四元环境以 \(1,k,z,kz\) 为基。两个首一关系的全部16个基乘积先做普通短除并完整乘回。没有选择 \(k,z\) 的根，没有反演 \(z,\eta,F\) 或未知 cross 边。

实际在 0.156248018 秒前完成了：

- 全四真实 Gram 行、全部四 mean、同一原型的完整 \(P,N\)；
- 40 条原定义/同点身份、16 个普通基返回及1162个有限 DAG 节点；
- 固定八原来源及各自真实分母；九个旧单位的实际像全部非零。

固定八式的实际 profile 为：

| 来源 | 分子次数 | 分子项数 | 实际分母次数 | 旧定义支持层数 |
|---|---:|---:|---:|---:|
| FA0 | 30 | 31 | 21 | 7 |
| FA1 | 33 | 34 | 23 | 8 |
| FB0 | 36 | 37 | 27 | 7 |
| FB1 | 37 | 38 | 28 | 8 |
| M1 | 41 | 42 | 30 | 10 |
| M2 | 85 | 86 | 63 | 20 |
| M3 | 129 | 130 | 96 | 30 |
| Nzero | 90 | 91 | 67 | 21 |

FA1 仍是 \(kz(S_A-S_B)/2\)，FB1 是 \(k(S_C-S_D)/2\)。这些只是必要正乘原来源；即使在 \(z=0\) 也不反求原节点或主张两理想相等。后四式使用同一个正乘实际向量 \(V_i=p_i\prod_{j\ne i}2n_j\)，保三个原零点矩和完整 \(N(V)\)。

## 3. 固定八源的实际普通一元返回

全部八式形成后，程序才按登记顺序做 \(\mathbb Q[t]\) 的带标签 extended gcd。第一项的 monic gcd 次数30；加入第二项后的 gcd 次数4。其余六项全部按固定顺序实际处理，最终仍为同一个四次 \(g\)。

最终 \(g\) 的 profile 是：次数4、4项、24 B 协议文本，SHA256
45ab1a7e5108a09c311824087626bd2fba8727c780b62a60deeea19f74c9198c。
这里不猜测或另行重建该四次的系数与因式。

在 0.176039255 秒，实际返回
\[
g=\sum_{i=1}^{8}A_iN_i
 =\sum_{i=1}^{8}(A_iD_i)F_i,\qquad F_i=N_i/D_i.
\]
八个真实分母全部乘回，完整普通误差为零。前两个分子乘子的次数为28、25，对应实际原式乘子的次数为49、48；其余六个乘子为零，但六个来源及它们的固定处理已真实完成。

九个旧单位实际分子的字面积为 \(W_{\rm old}\)，次数114、114项、5770 B 协议文本，SHA256
8bbff63866d0844b9b99443af56aa113db4e468cad82c9436d279ef97693752b。
它只包含登记的
\[
t,\ L,\ C_0,\ C_1,\ W_6,\ C_2,\ T_N,\ L_N,\ \prod_i p_i
\]
的实际分子，所有实际分母已逐层付款。

预定唯一正目标是字面 \(W_{\rm old}^{\deg g}=W_{\rm old}^4\)。程序做了3次完整普通正幂除法，在 0.176415323 秒返回零余式，故
\[
W_{\rm old}^4=gQ
 =\sum_i(QA_iD_i)F_i.
\]
\(Q\) 及全部首一商复合保为完整有限普通 DAG；大最终乘子没有展开成系数数组。这里没有把一个模 \(g\) 的余代表冒称字面全局单位。

由原模型给出的同 \(m\) 节点、有限幂差、二次极化和 mean/trace 恢复标签，上式普通运输到整个最初原理想加 \(h\)。\(W_{\rm old}\) 的各因子均已付款，所以
\[
\boxed{1\in I_{\rm original}+(h).}
\]
这保所有有限 \(t\) 纤维、全部 \(k,z\) 根、零头和幂零厚度；原 \(t=T/U\) 的 \(U=0\) 已由旧整面排除，不存在遗漏的无穷远图。

## 4. 真块交换给 k 零面与全图普通单位

前置纯稿已完整证明块交换
\[
(A,B)\leftrightarrow(C,D),\qquad
t\mapsto-t,\quad \rho\mapsto-\rho,\quad
d\mapsto-d,\quad z\mapsto-z,\quad h\leftrightarrow k,
\]
其中 \(g\mapsto-g\)，\(\eta,D,L,r\) 不变，\(H\mapsto-H\)。所有同点原尺度和齐次节点一起运输。

因此上面的同一个普通返回经该真实自同构给
\[
1\in I_{\rm original}+(k).
\]
不需要也没有对第二块再执行一次源。在整个当前唯一 2+2 原商中，
\[
\boxed{h,k\in R^\times.}
\]

由原权恒等式及已经完成的 S0 返回，
\[
X-16=4h^2X,\qquad Y-16=4k^2Y,
\]
\[
r-d=2(X-16)=8h^2X,\qquad
r+d=2(Y-16)=8k^2Y,\qquad H=hkz,
\]
所有右侧因子都是已付单位。所以 \(X-16,Y-16,r-d,r+d,H\) 都有普通单位来源，不是点集推断。

本次只完成这个命名整面及其真实交换面。一般 \(h,k\ne0\) 图、\(F=0\)、\(D^3=4\)、所有剩余原条件和通向普通 Hilbert ISP 的主目标继续开放。该已成目标不重跑。
