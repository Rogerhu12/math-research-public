# 仅p199的Gaussian三次导数、原中间槽与粗余根：实际有限回执

实际公开运行：[run46677697647](https://github.com/Rogerhu12/math-research-public/actions/runs/46677697647)，job142750040461；15:26:46 runner启动，15:26:52源/完整结果输出，success。root已读完整日志。此新问题现DONE，不重跑。

## 原始输出

| 原量 | F_199 中的值 |
| --- | ---: |
| β | 197 |
| δG_(p−5) | 0 |
| δG_(p−9) | 74 |
| δ³G_(p−9) | 135 |
| S₄=(δ³G_(p−9)−25δG_(p−9)/3)/126 | 122 |
| 独立σ''''/σ递推读取的S₄ | 122 |
| 真粗余根T_*=−9S₄/(2β²δG_(p−9)) | 140 |

实际二次剩余检测为平方，对应原quartic支t^p=t。该值准确代回R1756的去常数第二粗盘多项式。

这严格否定无条件代数猜想“D₁=0便有S₄=0”：本例D₁=0而S₄=122≠0。它也表明删去原第二条的中间线性项会漏掉真实局部差多项式的非中心根。**本运行没有检验p|B_(p−3)或p|B_(p−5)，没有构造原有理点，也没有给出Serre一致性反例。** 两个CM常数及原global条件必须继续保留。

## 方法与范围

只取已登记第一导数为零的p199，不重跑旧150项det。由x″=6x²+2a逐权递推原G_w，保a,b齐次和b³，再作用完整δ三次后在b0取值；原σ的H_(r+1)=(z∂−r+zζ)H_r独立核S₄。已有D₁/D₂行只作归一校验。所有计算仅在本公开Actions执行。

## 精确来源

- 源提交：a67fe788c1de8e71c91ae8e0c2a31fdc26e8a970。
- 源码：scripts/j1728_p199_third_derivative.py；SHA256 414b8e038970443b531b4019a9ce71ce32f37c44f03efa66781eb64d711d8dcb。
- 参数：ci/j1728-p199-third-derivative-request.json；SHA256 a95f5086fc52544f150b3bf232b9945ffefee1f7bf8bf69b5113cc14dde671cb。
- 请求号：Astra-serre-24b8836b-20261126-j1728-p199-third-derivative-20261201。
- 单行JSON按sort_keys/紧凑分隔编码的结果SHA256：2799a710bf9134793170fb51c8238bcad1f43c78cf5f09c540630fb1dec76261。

完整机器输出保存于 [JSON](../ci/results/j1728-p199-third-derivative-20261201.json)。
