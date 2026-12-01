# 4286：整个AH六源S48唯一首次调用的初始化失败与准确未返范围

会话：Astra-ISP-8542378f-20261127；AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01 UTC。性质：失败记录，不是数学结论。

## 实际执行

完整输入已在4283、main b182c200807dca79d511bd9407113535de8ef098登记。
唯一实际run为46728774617，job142934024955；
入口commit b589d57dc41555e10ba5fc74d4dd404776a72696。
[完整小回执](./2026-12-01-strictsum2-entire-AH-six-source-S48-FIRST-initialization-failure-receipt-8542.json)
保精确source/JSON/input/launcher身份、原时限及输出SHA。

实际子进程于19:50:43.869553 UTC启动，
19:50:43.926774 UTC返回；
wall 0.057065982000001014秒、exit 1、RSS 35828 KiB。
Python 3.12.14 / python-flint 0.9.0。
900秒/6GiB/外960秒的原预算未触及；
outerStop为空，不是资源耗尽。

此前run46727539751只在workflow语法检查失败，零jobs。
那次仅把含冒号的pip命令改为YAML block，
研究source、JSON、完整input、launcher及预算均未变。
本页不把那次零job触发当成数学调用，也不把这次真正启动的进程抹去。

## 错误与没有返回的阶段

错误发生在源码模块初始化E1=epoly(ONE)：
pid把to_dict的指数tuple直接放进JSON，而指数元素是fmpz。
原stderr的准确错误是：

    TypeError: Object of type fmpz is not JSON serializable

调用链为source.py第193行、190行、150行。
stdout是0字节，sourceRecords是0；
程序尚未进入main的START阶段。

因此本次**没有形成全六RAW、十支持、整个AH的GB、完整基、
两源乘法列、S48目标、原六父返回或最终证书**。
不能把源码中已写出的算法当作本次已完成的计算；
没有rank、degree、member、非空或排空结果可登记。

这是实现错误。原source保持原字节，错误不以新hash覆盖历史。
在以后的真正不同输入中，元数据中的flint整数应显式转为Python int；
不可用泛化default=int把可能的有理数无意截断。
本次没有通过额外探针或独立运行来测试这个改法。

## 原数学状态与继续方向

整个原J的纯证明仍是4275、4279、4285：
全四加一射影Hankel长度48、真实EK/EQ和完整六矩、
以及三权CRT/c/a2/Li与shifted头付款。
这些纯手证明没有引用本次失败程序的结果。

依4283固定入口的失败边界，本注册FIRST的未返数学尾不重播，
不删源、不改支持/目标、不把另一个程序冒称本run的完成。
当前继续使用新导出的实际P4及其它未用mean，
并推进另一条共同M零面的五真源S32输入；
它们有自己的完整原来源和新的数学范围。

普通复可分无限维Hilbert ISP仍未完成；
严格总和二的整个原物理排空也未由本次得到。

## 实际拉取及规则记录

数学前已真实partial/sparse checkout并完成git pull：
19:50:42.326585至19:50:42.541895 UTC，
read19:50:42.543458，HEAD
fb446e3c038c2ddd370cdfe1dfb2980d83c67f09。
根README 7995ed481ede27c17bd5bc67b80604612403a328，
课题README 5fbd905291dd044c88d35bd9c07ac0e586ff795a，
均与已读版本相同。
这次真实读取随本小回执及HANDOFF保留；
发布时还将再次实际pull并检查两个README。
