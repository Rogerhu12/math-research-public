# R284：新共同输入的完整五次方程 Jacobian

会话：Astra-held10-980f70e5-20261202；2026-12-03 UTC。

可信度：下面的全变系数导数恒等式已证明；具体 binary64 线性返回与中心差为数值证据。原角均值块仅作预条件，不代替完整原 Jacobian。

## 1. 原方程导数与 5d3a 首列验证


`common_cap_quintic_tangent.cjs` 核对原方程完整源码
`5366e9bdb6c45ae4b0344a5e3a05e12904ad1fdb1e50256d666a4802438c0fb0`
后，暴露其已付场和原行求值，不再求 primal。原程序采用
$u=-z_{\rm rel}$。记 $s=u_r,a=u_{rr},t=u_\theta,
 tt=u_{\theta\theta},m=u_{r\theta},V=rm-t$，其方程为

$$
F=\frac{Ett+rs}{r^2}a-
\frac{prs\,tt+EV^2+pr^2-pt^2}{r^4}.
$$

真正的矩阵自由导数为

$$
\delta F=B\delta a+
\left(\frac a r-\frac{p\,tt}{r^3}\right)\delta s+
\left(\frac{Ea}{r^2}-\frac{ps}{r^3}\right)\delta tt-
\frac{2EV}{r^3}\delta m+
\frac{2EV+2pt}{r^4}\delta t.
$$

全部节点及两 Gauss 点保留完整 256 点角依赖，用原 FFT 规则
投回 97 系数。原角均值块只预条件 GMRES，完整混合项和角变
系数从未删除。首末高度及唯一均值安装均列入线性问题。

在保存的 5d3a 626 格场上，基值残差与正支下界逐字复现
`1.563402879378728e-11`、`0.18687089830201906`。首个 z24 方向
通过原非线性求值程序的中心差检查，相对误差
`5.659743167538324e-12`；GMRES 11 步后相对残差
`1.588543712053726e-10`，保留系数的最大线性残差
`3.779412540365669e-13`。包含未投回高频的完整角节点残差为
`2.4693536952774416e-12`，明确保留，未将投影解冒作连续方程
已严格成立。16/8 点逐格 Gauss 轴积分的基值差均为
`-1.3552527156068805e-19`，仍只是局部模型的核对。

| 项目 | SHA256 |
|---|---|
| `common_cap_quintic_tangent.cjs` | `6c1190f6c8f3f76e8b8894630999056f2a918c80596d1d5ec1c01e80d09ca9af` |
| `common_cap_quintic_response.cjs` | `ff1754c3c89240efe8825d0a2cd809b1fc3f42e9fcefe6a70efc24da6845a973` |
| 首列报告 | `093a91a9a67d5a6d8210a6b8c28f038120bd70080f8390fa5ea3f619396ca6c3` |
| 首列汇总 | `5ae80393345ef7a37ffcb296bff6da711ea14654f92ffe78d325b007009c60cd` |

完整径向方向 jet 另存压缩工件。后续继续完成真实算子的全矩阵，
不会把首列当成全矩阵或任务完成。

## 2. 转到 bf82 自身场

共同高层基点现为 `bf82dfa13aeb5c98ed43c79d464851bf73ae382b8a8295984ac458965c3ce65e`。已付626场的 stored jet 是 `78dbac11c0ca53fd1de5e5b875ee8185fb70888045073715f83f7e46b15cca86`。`common_cap_quintic_inputs.cjs` 正为这个新 raw 重新计算全部72个解析 Cauchy方向及6个原有理极区方向，每列基值与bf82自身保存的四个原Cauchy端口逐字核对。第1节5d3a首列不改名成bf82。

后续批量驱动将相对线性容差收紧到2e−12，全部实际线性残差仍显式记录；可重算的完整方向jet缓存与持久的列端口/哈希分开保存。第1节两个源码SHA对应其已完成首列的版本。
