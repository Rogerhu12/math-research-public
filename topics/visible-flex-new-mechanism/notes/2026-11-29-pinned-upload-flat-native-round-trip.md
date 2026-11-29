# 行政工件上传：保留大平目录全部原文件

R799 续算 run 46214638171 已按 2400 秒预算结束。科学 stdout 记录累计 109 次接纳、109 次全谱、55,455 列、178,350 个单位，其中本次新增 87,567 个单位。随后的原上传动作报 `Maximum call stack size exceeded`。已落地的旧 79 接纳态导出保有独立身份。109 接纳态的新增原数组未取回，此测试不能恢复失联字节。科学计算、模型、阈值与旧费用记录均不由本行政步骤改写。

原版 `actions/upload-artifact` 固定为 `ea165f8d65b6e75b540449e92b4886f43607fa02`。它使用的 glob 在访问一个目录后，把该目录的所有反序子项展开成一次 JavaScript 函数调用的参数。新的本地动作在 CI 从该提交的官方原始地址分别下载这三个原件，于安装之前同时验证原始大小及按 Git blob 规则计算的 SHA-1。

| 原件 | 字节 | 原 Git blob |
| --- | ---: | --- |
| dist/upload/index.js | 5051718 | 89238fa3eb49937ea82c5d82006ee1fc6c6abaae |
| action.yml | 3159 | 2a0ecf19e8d0087dd2e5d1785dcf764811e79fae |
| LICENSE | 1097 | a67dca8b4f65d6bd351f6b1e333ce2cd84d843a5 |

只有在发布包内恰有一个字节匹配 `stack.push(...childItems.reverse());` 时才安装。修改后的循环从末项到首项，逐个调用相同数组的 `push`，保持同一目录栈顺序。其余发布包字节、同一 action.yml 全部输入输出和原 LICENSE 原样安装。每个工单保存本次检验的三个原尺寸、Git blob、SHA-256、修改位置、原上下文及修改后的身份。科学文件保持各自原路径，直接交给同一 ZIP 上传实现，无须先复制研究工件生成第二份庞大容器。上游包或匹配数一旦有变就停止，行政源不接受来自科学缓存的替代 action。

验证工单建立同一平目录中 180,000 个不同的确定性二进制文件，含点号开头的文件，以及一件逐名、长度和 SHA-256 的原清单。固定的本地动作带 `include-hidden-files: true` 作真实上传。随后从本次动作输出的 provider artifact ID 读回完整 ZIP，核对实际 run ID、工件名、ZIP 大小、SHA-256、成员总数、名称唯一性及全部 180,000 件原字节和清单。取带签地址时仅第一次向 GitHub API 送只读令牌；任何重定向均使用新请求，不继承令牌，不在回执中保留带签地址。第二件小工件独立保留验证回执。此稿的执行结论须取实际自然终态，当前尚未给出新的行政成功收据。新科学评估数为零。

上游源见固定动作 [action.yml](https://github.com/actions/upload-artifact/blob/ea165f8d65b6e75b540449e92b4886f43607fa02/action.yml) 与 [glob 的目录遍历](https://github.com/actions/toolkit/blob/main/packages/glob/src/internal-globber.ts)。
