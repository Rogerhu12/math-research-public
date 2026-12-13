# m=2 数值设计入口（进行中）

状态：**数值证据；尚无闭曲面候选**。本文件记录改变机制的实际有限 BVP，不能用于宣布本题完成。

## 记录导航

[原始逐项日志和全部命令](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md)保留每次有限边值计算的参数、脚本、失败记录与返回。下方直接保留多重打靶细分后的真实返回、32 模端口、非线性颈部边界方向和原计划。当前全课题的整球要求及未决事项见 [open.md](../open.md)。

早期试验只对各自给定的前缀和尾部输入有效。将同一物理网格的打靶分段从 4 增至 8 后，M24 在 $\lambda=.25$ 的条件数从约 $3.016\times 10^8$ 降到 $2.4533\times10^4$，残差降到 $2.36145\times10^{-10}$。随后 $\lambda=.375$ 收敛，直接到 $.5$ 的切向初猜仍未成功。复核这些试验时，须分别使用下表各节的边界数据。

节次 | 原始记录
---|---
1 | [已执行](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L5-L10)
2 | [首个分支入口](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L11-L23)
3 | [较短轮廓已求解](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L24-L29)
4 | [下一步](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L30-L35)
5 | [q=.15 的实际前缀几何](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L36-L46)
6 | [进一步真实延拓与尚未合格的图](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L47-L54)
7 | [谱升阶的实际改善](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L55-L58)
8 | [q=.24 与实际非线性尾的当前界限](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L59-L76)
9 | [m2 专用谷控：193 倍线性改善及首次真实验证](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L77-L90)
10 | [小 cut 的首个固定尾设计](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L91-L105)
11 | [优化旧 cut 的固定cache真实 audit](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L106-L115)
12 | [固定 H 的真实尾升阶结果](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L116-L133)
13 | [小 cut 的完整混合模态真实尾已得到](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L134-L174)
14 | [实际 D–N 的解析一阶导数适配](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L175-L190)
15 | [小 cut 固定目标的 M24 精修障碍](https://github.com/Rogerhu12/math-research-public/blob/00065684e58681fda8e26cf3780608e75b00c677/topics/visible-flex-larger-amplitude/notes/numerical-m2-status.md?plain=1#L191-L213)

## 数值匹配条件数已解决一档

M24低λ=.25在parts4/steps24时残差降至6.98e−8后未达2e−9容差；
Gblock条件数约3.016e8，minA稳定.66117。停止并保留未收敛state后，
使用 `numerical-tail-subdivide-warm.mjs` 真正插入中间匹配节点，
parts8/steps12保持原每个physical profile的96步RK网格。原289节点
逐值不变，新节点由同一非线性流计算，warm包明确不作成功声明。

随后真实M24求解达到残差2.36145e−10，条件数降至2.4533e4；
physical fullD7.26552e−15、actualMetric8.66025e−15、minA=.661184、
κmax7.994255。成功响应为
`numerical-m2-smallcut30-q02-tail24-parts8-solve-response_0001.json.gz`。
详细同网格论证、初猜兼容性与严格参数核对在
`numerical-tail-shooting-subdivision.md`。

随后M24在λ=.375真收敛，但直接增至.5的切向初猜相对改变量约.898，
残差676.65降至560.61后进展缓慢，条件数仍只有2.454e4。这次大步
已停止并保留失败迭代；不能再归咎于先前的局部传输条件数。

该M24成功分支随后沿完整混合H向量向指定λ=.5859375尝试，
从已验证.375用步长.03125接续，记录前缀为
`numerical-m2-smallcut30-q02-tail24-parts8-finepath-*`。原路径2次
请求加本路径8次，总预算为10次。λ=.40625/.4375分别达到
真实shooting残差1.66e−10/1.87e−10，随后λ=.46875/.5分别达到
3.49e−10/3.01e−10。后者经历阻尼但在9次迭代内成功，完整
H1=−1.33176305046e−4、H2=−1.46019898016e−5，cut slope1为
−.001572299831225；真包是finepath-response_0004。该中间点没有
全尾audit，不能提前当作原强目标的同H谱精修结果。
继而λ=.53125达到3.08e−10；.5625/.546875的切向初猜在首次动量
root评估失败，缩步后的λ=.5390625达到2.20e−10。请求预算用完后，
对最后真点作完整audit，成功包为finepath-response_0009.json.gz。
这次**没有达到原λ=.5859375目标**，没有在该原目标上得到M24同H
精修结论。

最后λ=.5390625的完整H首两项为−1.43580703878e−4和
−1.69726741810e−5。全尾physical fullD=2.65868838e−6，源normalized
defect=.000308049984311；还原原profile参数后为.00246439987449。
actualMetric=1.40945e−10，formal κmax=8.02216621，minA=.22258707，
minD=.99974176。二阶缺陷仍明显，不能用metric较小提前宣布谱精修
已达到容差。对这一**实际达到的同H**追加的M16真解及audit也已成功：
physical fullD=7.98793679e−6、原profile规范量=.00740420373765、
metric=8.93847e−10。因此M24的两种二阶缺陷均降到原来的.33284倍，
约改善3倍。严格输入检查与完整数值见
`numerical-m2-smallcut30-q02-lambda05390625-refinement.json`；不是拿
不同λ的M16/M24数据充作谱比较。最坏点/轴上诊断见同前缀
`-curvature24.json`，更详细解释已写入shooting-subdivision记录。

在这个λ=.5点，与既有M16真包严格核对相同完整H后，全部共同cut
slope的最大改变为5.88e−12、second为1.36e−10，meanSlopeCorrection
和meanSecondCorrection分别改变5.44e−16和1.28e−13。记录
`numerical-m2-smallcut30-q02-lambda05-cut-refinement.json` 只作端点
实际D-N/两jet比较，未把端点稳定性当作全尾二阶残差的证明。
跨parts比较时，源normalizedFullDefect
要乘shootingParts才恢复到同一原profile参数；physical fullD、metric
和κ无需该坐标修正。

## smallcut30 的32模冻结线性端口

为较大幅度neck前缀升阶，生成
`computations/numerical-m2-tail-smallcut-30-port32-r1024.json`，保持原
16模port的parameters、cut和全部16项DN逐值不变，追加真实传输得到
的频率34..64。固定source重算首16项与原值的最大差严格为0。

新增模式存在Dirichlet pole附近的大斜率，因此再作一次2048步/far48
同参数核对：最坏mode40从17396.5354404580变为17396.5353573036，
绝对差8.31544e−5，相对差4.77994e−9。完整比较在
`numerical-m2-tail-smallcut-30-linear32-comparison.json`。提供独立的
`numerical-m2-tail-smallcut-30-port32-r2048.json`：首16仍冻结原r1024
值，新增16项采用真实r2048结果。旧port未改；两者都只是有限线性
设计端口，实际非线性耦合仍须调用真尾。

`numerical-m2-make-port.py` 新增 `--preserve-port`，会严格核对同一
physical参数/cut及低模前缀，保留旧值并记录重算差。例如先用固定源
`950f-tail-linear-cusp.mjs` 对既有optimized-config运行32模、2048步、
far48，再运行：

```bash
python computations/numerical-m2-make-port.py \
  --linear notes/numerical-m2-tail-smallcut-30-linear32-r2048.json \
  --out notes/numerical-port32-regenerated.json \
  --source-topic "$FLEX_SOURCE_TOPIC" \
  --preserve-port computations/numerical-m2-tail-smallcut-30-port16-r1024.json
```

这一路径已实际重放并逐值核对published port的parameters、cut、modes、
linearSlope四个完整字段，结果在
`numerical-m2-tail-smallcut-30-port32-replay-check.json`。

## 下一项：真实neck边界方向

在上述有限预算结束后，改用已成功的原loop8
`alternative-neck-k7-v098-q070-m18.json.gz` 的完整18模终端数据。
`numerical-neck-tail-direction.py` 检查cut角图及其两jet恰为identity、
参考Z恰为零，并检查全部系数分块的SHA256。按实际桥的σ=−1和
`Z_prefix=σ Z_tail+constant`，尾请求首两项为
−2.24807581119e−5、−1.65152845668e−8，后者与首项的比值为
7.34640909e−4，明显不同于前述高H4混合路径。完整方向及来源保存在
`numerical-neck-q070-tail-direction.json`。

`numerical-m2-tail-probe.py` 现支持明确的 `--homotopy uniform` 和
`--height-multiplier`。原H已用M24、parts8、N512真实验证，并逐值核对
18项、补6个严格零高项。4次迭代后残差9.68e−10，全尾fullD为
1.72074e−15，原profile规范量9.37028e−14，metric6.00e−15，
minA=.89182943、κmax7.99425469。成功包为
`numerical-neck-q070-tail24-base-response_0001.json.gz`。

现以单一外部倍数放大所有模式，
目标首项绝对值1.2e−4对应倍数5.33789827739；此处只计划少量递增
步骤，名义取2、3.5、5.337898，共最多5次请求、失败缩步。精确命令
参数和初始真解hash在 `numerical-neck-q070-tail24-external-plan.json`。
外倍数大于1时，报告不会把成功标作原前缀目标已达到；它们是
尾部边界方向实验，**不代表已求出了更大幅的前缀**。此项尚待真尾
放大结果，原高H4路径的有限失败也不是该新方向的普遍容量上限。
