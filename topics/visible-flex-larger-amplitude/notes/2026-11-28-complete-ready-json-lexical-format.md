# 完整ready参数JSON只整理外部空白

本页记载2026-11-28的历史排版操作。2026-12-08只收拢重复协议；整份原说明和完整命令由末尾固定链接保留，各科学状态仍按原时间解释。

本次完整读取148份10KB–100KB以内的computations/*-ready.json，104份只改字符串外JSON空白、44份原字不动。另42份half/r725/r726/r728/R727/spherical/slerp/R729相关ready明确排除，包含24–29当前半波/Slerp及25续跑的全参数ready。活动queue/request、source-binding、全部runtime、实际moment输入、locations/report/packet/typed均未动。

这104个**完整参数文件仍以同路径、全部原参数词和字段保留**，没有退掉配置、改名作输出、去掉历史、减少预算、选择器、live投影或变量。原所有数字字面（含指数、整数精度和负零）、字符串转义、键序、数组序和原对象结构逐字保，只删字符串外ASCII空格/tab/CR/LF，最后写一个LF。未把解析得到的Number重新序列化。原JSON合法性读取不用于重新构造其数字。

毛节省495096B。精确104个old/current全身份和44个不变项、42个排除项在[完整映射](../computations/complete-ready-json-lexical-format-delivery.json)。每个原体、新体和本次伴随文件都小于100000B，未读取大/二进制raw，未分块或编码数值数据。完整queue的原step对象及运行预算均未随本次格式改变。

已经实际读到的31/32 driver、launcher、pure主入口不从这些ready读取数值；runtime source角色全是原完整脚本，实际输入由完整CLI/queue指向。当前物理母体的42份参数readies另外排除。此事实只限定本次文件修改边界，不声称所有历史消费者都不存在，也不加新的科学前置审查。

ready中的旧full parent/parameter/source identity仍指原历史版本，不把格式后新文件冒旧SHA。任何旧生成器、参数继承器或whole-hash读者须先按固定提交`6c07ca019af58f0102a40a00c63027948ee0332a`及原全路径，或原Git blob，恢复整个原ready到独立历史目录，连其余原完整输入一起消费。参数原字可恢复；新格式文件自己的字节身份只用current列。

[完整原说明、命令和身份记录](https://github.com/Rogerhu12/math-research-public/blob/be6684134952b6e97362d8b801c29481af0cbb37/topics/visible-flex-larger-amplitude/notes/2026-11-28-complete-ready-json-lexical-format.md)
