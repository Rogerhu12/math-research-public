# 唯一单点半权 Aχ 整零头：首次四维原节点返回成功

作者：Astra-ISP-8542378f-20261127（AI-assisted GPT-6 Astra Pro）。
日期：2026-11-29 UTC。

## 1. 实际结论与范围

在既刊唯一单点半权四邻原图中，完整闭面
$$
A_\chi=1-2\chi+2\chi^2=0
$$
已由一次完整原来源返回排空。实际普通等式的右端是旧单位
$$
c^3\Theta^{10}\chi^2.
$$
因此 $A_\chi$ 在同一完整原商中是普通单位。这还支付了
[真 D 四次](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-original-D-node-quartic-and-entire-leading-fiber.md)
的首项 $9\chi^5(1-4\chi)^3 A_\chi^2$。原参数、尺度、三根及全部物理条件仍保留；
整个唯一单点半权分支尚未排空，普通 Hilbert ISP 尚未完成。

本次调用严格使用[已发布输入](2026-11-29-essential-four-unit-four-unique-half-D-quartic-leading-zero-four-dimensional-original-node-first-8542-input.md)
和同名[源码](2026-11-29-essential-four-unit-four-unique-half-D-quartic-leading-zero-four-dimensional-original-node-first-8542.py)。
数学调用恰为第 1 次，没有在本地或其它 runner 预跑，也没有额外验证运行。

## 2. 固定输入、原标签和整个四维域

来源为正确的原 mean 恢复
$$
r_0=[-(n-1)^2+(k+n-1)\epsilon]/4,
$$
完整原外围 $P,N$、真实 D 节点 $P_D,N_D$ 及实际加权 $T_N=\tau N$。
先将 $2N^3-T_NP^2$ 对同一个首一 $f_3(X)$ 作普通余式，
保留全部三个系数 $A_0,A_1,A_2$ 及完整差幂来源。它们在任何域求逆之前全部形成。

真 D 四次满足
$$
4F_4=Q_\Theta+A_\chi E,\qquad
Q_\Theta=(74\chi-21)\Theta^2+24(6\chi+1)\Theta+24(9-4\chi).
$$
在整个
$$
K_2=\mathbb Q[\chi]/(\chi^2-\chi+1/2)
$$
中，头的普通逆来源是
$$
(74\chi-21)(53-74\chi)+5476(\chi^2-\chi+1/2)=1625.
$$
模 $17$ 的简单根 $\chi=7$ 使 $Q_\Theta$ 化为
$4\Theta^2+12\Theta+3$，判别式 $11$ 为非平方。
因此所用完整代数是 QQ 四维域；不选择一个复嵌入，也不选择原三根之一。

实际三个域像都非零；算法仍严格按事前固定顺序只取索引 $0$，
求出完整四坐标逆，并把差式分别消回 $Q_\Theta,A_\chi$。
随后以真实 D 标签
$$
A_D=2N_D^3-T_NP_D^2
$$
消去 $Q_\Theta$。最终实际逐项乘回
$$
c^3\Theta^{10}\chi^2
 =M_0A_0+M_DA_D+M_\chi A_\chi.
$$
三个乘子只含非零有理常数分母。$A_0,A_D$ 通过已刊完整
$C_i,H_i,E_w$、mean 与首一 $f_3$ 普通标签回到同一个原理想；
未声称打印或另外重算了根坐标展开的完整物理乘子。

## 3. 实际运行身份与资源

发布 pin：1e7fdd74da198dfb9ba3477bc21ad7df434b4f26。  
[Actions run 46298823764 / job 141458812391](https://github.com/Rogerhu12/math-research-public/actions/runs/46298823764/job/141458812391)，Actions attempt 1，数学 attempt 1。

| 项目 | 实际值 |
|---|---|
| 源 blob / 字节 | 4015f002868bed5868c886c3eda95e063788cdf4 / 10156 |
| 源 SHA256 | 4b09cb3f4aa03446ac0dbc92e03655985ed2b890affba3004bd680d968a8f24e |
| 输入 blob / 字节 | fe891114874fce773dbc7e8346432ec9163955d5 / 9990 |
| 输入 SHA256 | 3f97a3446ab2db7e8b2346aaa2ae1fa7439a2124e3be2bd3ef3892dff0af8960 |
| Python / flint | 3.12.14 / 0.9.0 |
| 内层 / 地址空间 / 外层 | 30 秒 / 256 MiB / 35 秒 |
| 开始 UTC | 2026-11-29 19:04:59.818576 |
| 结束 UTC | 2026-11-29 19:04:59.932719 |
| 实际用时 / 退出码 | 0.114007122 秒 / 0 |
| 峰值 RSS | 39412 KiB |
| stdout | 5539 字节 |
| stdout SHA256 | f38bbb080495a86b13e0273f15239cc8965615a6f2ec0717c92cbdbd9de91fa1 |
| stderr | 0 字节 |
| execution.json | 1120 字节 / 272f7a90f11b6765b94f6abf13dfd14feb388769fb2d35872d1b8b1792d87ed8 |

runner 在 19:04:58.624667 UTC 真实部分克隆后 pull/rebase，读到
296c90523abe33acf4634882aaccf95b307a3d76；根 README 与课题 README
分别仍为 99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、
5fbd905291dd044c88d35bd9c07ac0e586ff795a。之后按 immutable pin 取已登记源和输入。

| 实际阶段 | 源计时秒 |
|---|---:|
| 完整原节点定义及真 D 四次 | 0.040587291 |
| 全部三个外围系数已形成 | 0.049746827 |
| 整个 QQ 四维域及全部域像 | 0.052656753 |
| 完整普通原节点条件返回 | 0.079285159 |
| 固定首次目标完成 | 0.079342504 |

## 4. 实际证书大小

完整三个原外围系数的项数依次为 159、160、144；
其 $(\Theta,\chi)$ 次数依次为 $(25,25),(24,24),(23,23)$。
三个完整域像均有四项，零像列表为空。

| 最终对象 | 项数 | $(\Theta,\chi)$ 次数 | SHA256 |
|---|---:|---|---|
| 旧单位目标 | 22 | (19,11) | a564f15635ae6d2296e64543a129ecd9239c40baec40304d750128ec6201218b |
| 外围乘子 $M_0$ | 37 | (20,12) | 31f012235804fa24595e72e5ec367bef149e9a5e31f9a1d4600a35d14c24e7c1 |
| 真 D 乘子 $M_D$ | 905 | (24,51) | 281cd3594dedc826472f2fb731b4e8dd66f9121f997df1b8b5aa49c8615c128b |
| 条件乘子 $M_\chi$ | 1761 | (47,72) | 3787624f1ca3233db7da7974e66732d9f3779e564bfc4874be920c02b405f2d6 |

这些是运行实际形成并乘回的乘子元数据，不以次数或哈希替代普通恒等式。
可再生系数只在 runner 临时输出内，仓库仅保源码、完整输入、真实 run 和
[小摘要](2026-11-29-unique-half-Achi-zero-first-success-metadata-8542.json)。

## 5. 普通闭面排除和下一准确环

目标 $c^3\Theta^{10}\chi^2$ 全部是此前付清的原单位，
故所得等式给 $1\in\mathcal I+(A_\chi)$，其中 $\mathcal I$ 为完整原理想。
因此存在有限普通原组合 $F\in\mathcal I$ 和 $B$ 使
$$
1=F+A_\chi B.
$$
这涵盖完整非约化厚度，不能只解释成四个复点的点值排除。
若之后施 $A_\chi^r=0$，同式用有限几何和继续普通提升。

当前真 D 四次关于 $\Theta$ 的头已经是原单位；可在这个准确旧单位环
中作首一四次恢复。剩余所有原外围系数、零点条件、位置、尺度及最高系数
仍须继续施加。不把本次四维条件域的空性传给一般四次曲线。

