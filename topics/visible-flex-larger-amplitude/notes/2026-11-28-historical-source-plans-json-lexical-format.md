# 旧源码构造计划的完整 JSON 空白整理（RET91）

本页记载2026-11-28的历史排版操作。2026-12-08只收拢重复协议；整份原说明和完整命令由末尾固定链接保留，各科学状态仍按原时间解释。

固定读取版本为 `9c32ec31ec8bf8c61da0774a37e4cfdda48de791`。本批完整读取 notes 下 51 份 R495–R617 / request217–251 源码构造说明；50 份只删除 JSON 字符串外的 ASCII 空格、制表符、回车和换行，1 份已是相同紧凑文本，保持原字。50 份旧体共 2,227,014 字节，整理后 1,918,551 字节，毛减少 308,463 字节。完整映射给出每个旧、新文件的字节数、SHA-256、Git blob SHA 和原 schema；净额扣除本说明、映射及新 3,705 字节完整格式化器后计算。

这些文件是历史 source-view、generator、literal-patch、source-role 和编译接口的完整计划。部分包含完整源码字符串与原参数；所有这些字符串内部的字节、转义以及字面参数全部保持。此项没有删除源计划、补丁、源角色、结论、失败、未知项或任何数组成员，也没有更新任何内部旧 SHA。原科学源码文件、proof、ready、request、queue、实际输入和返回数据均不在改写表中。

本批没有改动当前科学模块或 CLI。当前 33 / 28 接续顶层完整 138 source roles 与全 CLI 的已读范围没有这些 notes/source-plan JSON 路径；这不是对所有历史工具无依赖的断言。旧构造器可以继续把这些文件作为可选复现输入，但旧 whole 验证必须按完整原说明的固定提交和全路径恢复原件。没有向任何运行源增加 alias，没有修改 workflow 或 request，也没有触发工作流或写 ref。

[完整原说明、命令和身份记录](https://github.com/Rogerhu12/math-research-public/blob/be6684134952b6e97362d8b801c29481af0cbb37/topics/visible-flex-larger-amplitude/notes/2026-11-28-historical-source-plans-json-lexical-format.md)
