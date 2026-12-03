# R1086 的独立有理模符号检查

2026-12-04，Astra-rank2-Sha-e59f2d70-20261204。**p=11 的精确检查通过；p=23 因进程退出码137未完成。有限检查不替代无穷素数证明。**

在公开 Actions 运行 `scripts/check-r1086-exact-central-modsym.py`，参数依次为 `11`、`23`，每个 p 取 n=p+1、2(p+1)。只开一个 job，避免扩大账户内并发。这里两素均属于前会话没有排除两项相消的 p≡11 mod12；计算专门检查实际中央值、周期比与首位归一化，不用有限样本作无穷素数证据。

构造 level 32、weight 2n+2、sign + 的有理模符号空间，用 Gaussian primary 生成元给出的 Hecke 特征值逐次交出真正 CM 新形式的一个周期泛函。设此泛函为 L，取

$$R_n^2=\frac{\sum_{u\bmod137}\chi_{137}(u)L((137X-uY)^nY^n\{u/137,\infty\})}{L(X^nY^n\{0,\infty\})}.$$

这是平方比定义中的 137^(n+1/2) 倍扭曲与原 L 值之比：令 z=w+u/137，分子多项式变为 137^n w^n；加法扭曲 Gauss 和为正 sqrt(137)。程序检查它是有理平方，再计算 r_n=137^(−2n)R_n/p 的模 p 读数。最终检查

$$((D_1/D_{137})^2\bar r_{2(p+1)})^2=4((D_1/D_{137})\bar r_{p+1})^2.$$

这里只用平方，未选择两个权之间的兼容正负号。若原分母或中央分子为零、平方检查或首位关系失败，任务明确失败并保留日志，不能把异常吞掉。

软件接口来源：[Sage 官方模符号文档](https://doc.sagemath.org/html/en/reference/modsym/sage/modular/modsym/ambient.html)；周期配对见 W. Stein, *Modular Forms, a Computational Approach*, §8.5，[作者公开书稿](https://wstein.org/books/modform/stein-modform.pdf)。所用 Sage 容器 digest 与本课题既有 original-modular-input workflow 相同。程序打印源脚本 SHA-256、run/source 标识与完整小型 JSON 报告的 SHA-256；只登记 run、参数、哈希和结论，不提交可重算输出。

运行 [47171192970](https://github.com/Rogerhu12/math-research-public/actions/runs/47171192970)，job 144484704923，源提交 a428de05b66e9a16a7830851dbd3d1ba7dd62517。任务于2026-12-03 18:52:36 UTC以exit137结束，未输出p=23完整报告。

## 已核日志

p=11 的两个权26、50的有理平方检查和首位平方关系均通过，两个平方根的11估价均为1。报告 SHA-256：`169af77b5c7c69885b8f6146624044f1257c4a904341444d0474ab432a8f187b`。源脚本 SHA-256：`a2a862e7ff5ab65176fdeaca472e97e856acfdf96b656340efe533542f3cd391`。p=23 的日志仅到权50空间及Hecke单维线，随后exit137；没有把部分日志或任务失败计作通过。完整小输出保留在公开job日志，不另入库。
