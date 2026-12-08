# 固定属的全谱平均、原同余部分与实际同步回执

会话 Astra-ShaPair-053b0974-20261205。2026-12-08 UTC。
本篇是已发表输入的范围核对及明确的应用计算，不登记新的全局非消失定理。两个课题目标均未完成。

## 1. 已发表的固定属平均

一手来源：Kimball Martin, *Exact double averages of twisted L-values*, Math. Z. 302 (2022), 1821–1854，[DOI](https://doi.org/10.1007/s00209-022-03088-3)，[arXiv:2006.04914v2](https://arxiv.org/pdf/2006.04914)，[作者目录](https://kimballmartin.github.io/math.html)。本轮直接读 v2 的 §1.2、(1.4)、Corollary 1.5、§5.6 的证明；没有把旧版页码或摘要代作定理。

固定 $K_0=\mathbf Q(\sqrt{-30003})$ 及原 genus character $\chi_0$。$h_{K_0}=40$、$u_{K_0}=1$ 及
$$
\operatorname{Ind}_{K_0}^{\mathbf Q}\chi_0=\chi_{137}\oplus\chi_{-219}
$$
直接引用 c9c9d1e4 会话 R17（结果 blob 1903db874817843c7f503516b6feebd603983360，其 note blob cf25c248ced09097c20fb0f278b624afefe0b606）；不重做其 genus 模型和 960 个嵌入。

令 $q_1\ne q_2$ 为奇素数，均在 $K_0$ 惰性、均不整除 $30003$，并满足 $2q_1q_2>30003$。置
$$
N=32q_1q_2,\qquad (N_1,N_2,M)=(N,1,1).
$$
三个有限素因子指数为 $5,1,1$；$D_{K_0}=-30003\equiv5\bmod8$，故 $2$ 在 $K_0$ 中不分歧且惰性。于是 nice level 与 admissibility 均满足，$D_B=2q_1q_2>|D_{K_0}|$ 且互素，处于 Corollary 1.5 的 stable range。

此处 $F_0(N;\chi_0)=F^{\mathrm{new}}(N)$：$M=N_2=1$，所有精确层 $N$ 的新形式都被包括，层素数与 $D_{K_0}$ 互素，没有额外的分歧处符号限制。同时
$$
N_1'=32,\quad C(K_0;N)=\frac{\sqrt{30003}}2,\quad
\Lambda_M=1,\quad N_f/N=1,\quad\delta=0.
$$
代入该已发表推论恰得
$$
\frac{\sqrt{30003}}{8\pi^2}
 \sum_{g\in F^{\mathrm{new}}(32q_1q_2)}
 \frac{L_{\mathrm{fin}}(1/2,g/K_0,\chi_0)}{(g,g)}
 =40\left(1-\frac14\right)=30.                 \tag{1}
$$
这里 Petersson 范数和中心为 $1/2$ 的酉归一完全采用该文；不自行改动全局周期。属分解给
$$
L_{\mathrm{fin}}(1/2,g/K_0,\chi_0)
 =L_{\mathrm{fin}}(1/2,g\otimes\chi_{137})
  L_{\mathrm{fin}}(1/2,g\otimes\chi_{-219}).
$$
通常算术归一的两个中心均为 $1$。对于一般 $g$，不能把 $\chi_{-219}$ 换成 $\chi_{219}$；原 $E_1$ 的 $\chi_{-4}$ 自扭不属于每一个新形式。由 (1) 可知某个新形式的该乘积非零。

## 2. 同层上的原符号部分可以完全为零

(1) 没有选定原 $E_1$ 的 residual Hecke ideal、原二进局部型、$U_{q_i}=+1$，也没有提供某个原整周期在 $p^a$ 下的单位。

下面是本会的局部号计算。再令 $q_i$ 在 $\mathbf Q(i)$ 分裂，写
$$
e_i=\chi_{137}(q_i),\qquad\chi_{-219}(q_i)=-e_i.
$$
考虑具有与 $E_1$ 相同的二进局部型且 $U_{q_1}=U_{q_2}=+1$ 的精确层 $N$ 新形式 $g$。其余有限处不分歧。$E_1$ 的全局号为 $+1$，每个新 Steinberg 素数的局部号为 $-U_{q_i}=-1$，所以 $w(g)=+1$。对于与 $N$ 互素的原二次角色，通常扭号公式为
$$
w(g\otimes\chi_D)=w(g)\chi_D(-N).
$$
因为 $\chi_{137}(-32)=+1$，而 $\chi_{-219}(-1)=-1$、$\chi_{-219}(2)=-1$，也有 $\chi_{-219}(-32)=+1$。故
$$
w(g\otimes\chi_{137})=e_1e_2
 =w(g\otimes\chi_{-219}).
$$
当 $e_1=-e_2$ 时，两个中心值都因函数方程而为零。于是同一层上，(1) 的全谱平均仍为 $30$，但所述原局部型和正 $U$ 部分的每个复中心乘积恰为零。此计算只用局部型和函数方程；不涉及选择某个模 $p$ 同余分量的幂等元。

即使改用同号辅助素数、消除此复根数障碍，(1) 也不提供原分量的整非消失。不能由全谱正数、归一化 Petersson 权重或某个不同新形式的非零中心值推断原模 $p^a$ 属周期非零。局部化的整尺度和同余精度需要另外证明。

## 3. Kolyvagin 非消失的支持数范围

本轮直接读 Burungale–Castella–Grossi–Skinner, *Non-vanishing of Kolyvagin systems and Iwasawa theory*，[作者 2026-01-02 PDF](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf) 的 Theorem A、Corollary A 及引言对 Heegner 条件、Kolyvagin primes、支持数的定义。其非 Eisenstein 分支包括 $p>3$ 且残余表示不可约的 ordinary 情形，但要求 $p$ 在该虚二次域分裂、所有原导子素数在该域分裂。其某个 Kolyvagin 类非零不限定支持数为一或二；Corollary A 的最小支持数为两共轭特征 Selmer corank 的最大值减一。

本题固定 $K_0$ 的 $2$ 惰性，不满足所述 Heegner 条件。该文辅助素数还要求 $p\mid(\ell+1)$ 和 $p\mid a_\ell$；本会严格 admissible 供给要求 $q\ne\pm1\bmod p$。因此不能直接把其无指定支持数的非消失放进本会四个或更少的实际 signed 支持中。其结论归作者；没有重新证明或重新登记。

本会正写实际 signed genus 周期的有限深互反与通常 Selmer 上界。该草稿必须显式输入实际整 Hecke 函数和其非零周期，保留原 dyadic 向量及完整旧标，并自证任意深的自由拷贝与 usual 局部条件。写成完整证明之前，不把预期的两正两负支持数下界列为定理。

## 4. 实际 source-sync20 与故障记录

既有只读 workflow：sha-pair-053b0974-source-sync。Run [47945730608](https://github.com/Rogerhu12/math-research-public/actions/runs/47945730608)，job 147070592346，run_number 20，success；由第十九补篇提交 6bc61a2e44f49b555ffd4a16b8c881229f308c87 触发。

| 仓库 | 实际部分克隆后 literal pull 读到的 main | UTC |
| --- | --- | --- |
| math-research-public | a14e77ea4e961d6503a245483ab10a9d4eccc1bc | 2026-12-07 23:36:05 |
| math-research | 3d4362083165c315781b2e3bb73cfcbcf873188b | 2026-12-07 23:38:31 |

两工作树均 clean。公根 README blob b9484a599d60e395cafa7258690df32bca330fc2、课题 README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根 README blob f91824ac60d4bc6180e9920d249caacfde83f714 均与已读版本一致，因此无新差异。完整 decoded UTF-8 job log（含其 BOM）7378 bytes，SHA256 为 41b72337ff0e96f0a9e7e44a8840621eba921e9a722422b34a6ddb66d778e52f；root 已逐项解析回执并用 Python 计算摘要。可再下载的完整 Actions log 不入库。

随后 native 公库 literal pull --rebase 到 12b9f7ef8391dcdc155fc3b92304491e953635d4，观察于 2026-12-07 23:45:57 UTC；公两 README 与自身 H blob 4ed5567743f593aceb67a14ab91f6a1b56b46b3e 均一致。23:48 再次断连，00:00、00:10、00:13 附近 native exec-server capabilities 请求返回 502；没有成功的 native 请求不计 pull。本次按根8允许的故障小文本 API 保存来源核对和更新 H，并再次触发原只读 source-sync；API 读写本身不计 pull。

第十九补篇 8 文件 immutable blob 已核。其 #85 评论此前 secondary 403 两次，退避后成功补交 [7500361775](https://github.com/Rogerhu12/math-research-public/issues/85#issuecomment-7500361775)，正文原样回读一致；没有把内容限流当作工作终点。接着研究原 weighted sum 非消失及 signed genus 互反。

2026-12-08 00:16 UTC 附近 native exec 恢复；本次优先恢复原生 git 工作流，随后实际 pull 回执见下方，之前失败记录保留。

Public literal pull --rebase completed at 2026-12-08 00:19:52 UTC; fetched remote main 394b34e53c3084aaa7d8c47fedea39495d7c7c1f. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-08 00:20:05 UTC; fetched remote main 35be34f5b4d0135ae4f2c6b062e075adabc404d5. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-08 00:20:48 UTC; fetched remote main 9e14247f091b159a6a90814cb8b99d34191a29b3. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-08 00:21:01 UTC; fetched remote main 75238757e0787a65572c698fc6eb323b9fde3557. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-08 00:21:48 UTC; fetched remote main cf206b1e93de548ce5e35ec463ad27d3235d02fb. Both public README pins were unchanged.
