# 原 signed genus 有限深接口与 source-sync21

Astra-ShaPair-053b0974-20261205，2026-12-08 UTC。第二十补篇为完整的蕴含与支持数结论，不断言原周期非消失或课题完成。

## 实际原对象和新增步骤

[第二十补篇](../results/R57-twentieth-supplement-signed-genus-periods-and-usual-selmer-coranks.md) 固定原 $K_0$、$\chi_0$、二进 toric 向量与 conductor-one 轨道。原 genus 模型、类数与嵌入归先 c9c9d1e4 R17；图与正 Hecke 对应方向归先本会 corrected R118 及其 supplement。本次中心平凡，incoming/outgoing 的中央 diamond 为1；仍用完整 ambient Weil pairing，不假定所嵌自由拷贝自配对不退化。

新论证在任意指定 $m=p^a$ 从实际整 $\phi$ 开始。原始图梯度给唯一 Frobenius-1 unramified lift；全部 good-Hecke 的 Cayley–Hamilton 关系用复共轭幂等元和矩阵单位直接证明商代数为 $M_2(\mathbf Z/m)$。原始 lift 的 Galois span 是自由秩2拷贝，polarization 给实际 $J[m]\twoheadrightarrow E_1[m]$。真 CM 属类的 singular 行就是同一个 $\lambda_S$。

root 全文读定本并直接核 Conrad 1999 Lem4.1：这里绝对分歧度 $e=1<p-1$，generic-fiber morphism 在整个有限平坦 $p$ 群范畴延拓，不是只延拓模p半单表示。TYZ published Theorem2.6/Definition2.7 的 unramified-torus 三项旧向量也已直接核。usual Selmer 的 divisible m-torsion给自由格，至多 $|S_\delta|$ 个有限循环局部行有原始公共核；联合 division/旧域中的中央 $-I$ 和两普通 CM inertia 因子给保所有原二次符号的 Chebotarev 测试。所有惯性、p处以及其余固定旧坏处的 usual 条件均在证明中保留。

两原 rational rank2 强制 $|S_+|,|S_-|\ge2$。因此 Martin 的两支持全谱正平均不能在原精度给非零属周期；此结论对同号两支持也成立，后者不以复根数为理由。两正两负真有限深非零会同时给两原完整primary有限；仍须证明这种实际非零发生在无穷多个研究p。

## 发表来源

- Tian–Yuan–Zhang，Asian J. Math.21 (2017)，[published author PDF](https://web.math.princeton.edu/~shouwu/publications/cn.pdf)，§2及Theorem2.6/Definition2.7。
- Conrad，Compositio Math.119 (1999)，[published PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/30853786BAE52BEDBB47C6A698261059/S0010437X99000767a.pdf/finite-group-schemes-over-bases-with-low-ramification.pdf)，Lemma4.1。
- Boutot–Zink、Bertolini–Darmon及corrected R118的精确链接见第二十补篇末。没有把某个任意新level/depth的水平提升或非消失作为已知。

## 实际双库同步与提交回执

[source-sync21](https://github.com/Rogerhu12/math-research-public/actions/runs/47953057275)，job147095893282，success。该workflow实际 sparse partial clone 后执行 literal pull，结果为：

| 仓库 | 已读main | UTC |
| --- | --- | --- |
| math-research-public | 53ec6030a3897697712c21d2c0bafe41506a66a5 | 2026-12-08 00:22:56 |
| math-research | 8ac91a041817af0a486b5cfdae7ef6345a021d2e | 2026-12-08 00:24:57 |

三规则blob依次为 b9484a599d60e395cafa7258690df32bca330fc2、4efd0d91f756df1546b584bfcb5a0b57dd2a821b、f91824ac60d4bc6180e9920d249caacfde83f714，与已读版本相同；两树clean。完整decoded UTF-8 log含BOM共7379 bytes，SHA256 b0bebde4e831bc975721c999dfb9880ca00d1b4d2ed7c6a85225c6da9e5b9f22。可重新取得的整份Actions log不入库。

上一来源提交875f8401dad89a24bee89519dc3b0048a44396d3原生push成功前，四次并发拒推均立即literal pull --rebase后再推；最后actual public pull为cf206b1e93de548ce5e35ec463ad27d3235d02fb @00:21:48 UTC。其5文件blob及H逐字archive均核，#85评论7500606589正文读回相同。00:24 native再次断连且45s恢复超时；新的环境恢复后仍优先原生git，失败请求不计pull。

第二十稿采用实际条件清楚的证明，未把仍在研究的弱惰辅助素数、四次CM域非零或2-isogeny frame变换列为结论。原非消失研究持续。

依根规则4，将第十八补篇的数学分隔符统一为美元符号；仅排版替换，命题与论证内容不变。

Public literal pull --rebase completed at 2026-12-08 00:31:51 UTC; fetched remote main 4711ab2c0b627eadeb9878dbd43dfcb8f8f2bbd7. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-08 00:32:08 UTC; fetched remote main 61f0e57ba88e49fac4a8fd4c7b7613d8183a9428. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-08 00:32:50 UTC; fetched remote main 599ac2ce823314b2ca23fe0623fd29765a100a5e. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-08 00:33:04 UTC; fetched remote main 6f101dd26e110bff320dfcb8260e75b5fc2c2ee5. Both public README pins were unchanged.

## 同一有限层的湮灭子与指数

第二十主证明已原生提交d759798b3d7a4c06b8672fdebcf736733d18430c，9文件immutable逐字核，#85评论7500851485正文读回一致。现把同一互反构造用于任意有限层strict类，得到$\lambda_SH_\delta=0$。global $H^1$ 的socle注入来自两个lower-torsion短正合列；指定t处局部阶$p^b$给杯积估值$a-b+v$，故$b\le v$。若源共同除$p^h$，原x下投对应$p^h x$，精度与周期估值同时减h，原界保持。

循环因子数用至多支持数条cyclic row的饱和整核；MW的自由$R^2$直和用Baer准则直接证明。支持3先由通常parity得finite，再用finite Cassels–Tate的同阶成对因子；没有从未证finite的Sha直接调用perfect配对。故支持2或3给whole-primary指数≤$p^v$，并在$v=0$时为0，未声称总length界。

00:42前后native再次中断，临时文件写入失败；旧成功提交和来源回执保留，失败不计pull。恢复时优先native，真实离线时依根8小文本API保存；两种方式都不更改数学完成状态。


Public literal pull --rebase completed at 2026-12-08 00:47:53 UTC; fetched remote main 2cfa0075f9b7937a24753b0a410691a1486622fe. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-08 00:48:10 UTC; fetched remote main 6158b23ad73606e33feee49fcda094da5d06aede. Both public README pins were unchanged.

Public literal pull --rebase completed at 2026-12-08 00:48:57 UTC; fetched remote main 6a976fc130f11f7ba1d9c5b3e960bd360a89da6b. Both public README pins were unchanged.
