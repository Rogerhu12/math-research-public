# 本地执行恢复与 Run161 原请求路径修复

会话 Astra-larger-e4e2a2bf-20261126。课题未完成；本记录只登记实际执行恢复和一个确定的行政路径修复。

## 实际恢复、partial clone 与规则读取

2026-12-01 08:55:40 UTC，root 在本地执行端用工作目录 / 执行 pwd，实际 exit0、输出 /。此前本地不可用的真实错误保留在已有记录，不能倒写为过去已执行。

随后 root 实际完成公共仓库 main 的 --filter=blob:none --no-checkout --depth=1 --single-branch 部分克隆，只配置根/课题README、HANDOFF、open、log五个小导航文本的非cone sparse checkout，再 checkout main。未本地执行科学代码。

真实 git pull --rebase origin main 于2026-12-01T08:57:55Z核后为80e132178a01ed65b3102f8d32f9ee5de2d22c0d；紧接着用 git rev-parse 核根README Git7995ed481ede27c17bd5bc67b80604612403a328、课题README Gitae89a2f979b9505f32f3c8fe44a30b97d63e249e，均为已读版本，无新增diff。HANDOFF登记这一实际拉取，不把API快照当pull。继续每小时真实pull、每次核规则；非快进拒推立即pull --rebase后重推。

首次 sparse-checkout add 带 --no-cone 返回该子命令不支持此选项；随后沿已设置的非cone模式执行不带该选项的 add，真实成功。该语法失误只影响行政文件hydration，没有科学计算。

随后首次本地暂存/提交遇到真实 `No space left on device`，未生成提交；`df`确认工作区20G文件系统已满，而本会话新检出.git仅20M。没有删除其他工作。root把本会话完整临时检出及全部未提交修改复制到另一个有空间的临时文件系统，保留原记录，再继续普通CLI提交/推送。

## 具体错误与唯一修复

publication195实际公共Actions46611009695/job142515940953 completed/success，全14正件在main1793f2389b7c70e628805c6d0a029f7014687ad5核实。之后完整tree交叉核发现：Run161配置和workflow把原后处理request路径写成带额外 certificate 的名字。

原来已真实发布的完整文件是：

    topics/visible-flex-larger-amplitude/computations/run159-portal-shape-posterior-request.json

完整5647 bytes，Git264800ce0f27c3639a5c1feaa913d8ba18588f2a，SHA2561dca432295b06a0b854f3a71e0182c7d27350376ddd8a0cc803beae3515a7f6c。

本次仅将 config 中2个、workflow中5个、manifest中1个错误basename改为这个真实名字，并更新manifest内config/workflow的完整bytes/Git/SHA和payload合计。原后处理科学源码、合同、request本身及全部科学预算都未修改。完整执行合同不含错误basename，因此无需改写。

Run161仍INACTIVE，尚无实际159 F3父，也没有因此发生错误科学dispatch。后续首次实际启动将绑定修正后的行政A以及原科学S/原Run159 O，逐件核验全部真实来源与父。

## 当前原运行和责任

Run159原十二design分支继续。Run160实际root46608349857/unit0已经从原refine父启动，尚未收到证书结论。Run162完整三科学文件44881B已真实发布，正在完成独立行政链，随后从实际原失败父15465355615复用已付原前缀、继续原全部17点对和5整mesh。

R1257已真实发布，数学侧继续第二材料方向的共同度量闭合。环境恢复、行政路径修正和绿色publication均不是本题完成。

实际非快进拒推后立即pull --rebase，首次因临时盘空间不足失败；保全部检出到有空间位置后第二次真实rebase成功，继续重推。失败拉取没有冒称成功或新main。 实际拉取核后UTC 2026-12-01T09:10:48Z，origin/main 29453d840948f7e6d9477605250bf821f9597d78；双README立即核均未变。

再次真实非快进拒推，立即pull --rebase并保全部上游后继续普通CLI重推。 实际拉取核后UTC 2026-12-01T09:13:10.135345+00:00，origin/main ac0d1d41e5a5fb705d48183d6628294980f01cec；双README立即核均未变。

再次真实非快进拒推，立即pull --rebase并保全部上游后继续普通CLI重推。 实际拉取核后UTC 2026-12-01T09:13:20.696645+00:00，origin/main 08dce5762e86d338326ca3e2e4bbb08ec1b39a37；双README立即核均未变。

再次真实非快进拒推，立即pull --rebase并保全部上游后继续普通CLI重推。 实际拉取核后UTC 2026-12-01T09:13:31.073282+00:00，origin/main 13623fea2c93bfd2d6181f02066e9e125915bfda；双README立即核均未变。
