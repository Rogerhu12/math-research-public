

# 原惰性横向 Hilbert 配对：八项形式恒等式的独立核验源

本次只核验 R1067 原惰性局部 Hilbert 配对化简中的四个双线性系数行及外层 Frobenius；数学证明按同编号正文继续登记。核验输入为 p=11,17,23，保留 A、B 的每个自由 Cartier 原始系数以及其共轭为不同变量。旧零种子为 k=0,1,2,3,p+1,p+2,2p+1,p²+p+1，最后一项等价于已证的 A_{p,p+1}=0；不把本次待核输出加入旧零。

源文件 [check-original-transverse-hilbert-convolution.py](../scripts/check-original-transverse-hilbert-convolution.py) 为 5879B，SHA256 14c034e61dbf6866b8f18471f1cf3e960a038e941c2bc6dea0fb902969a5001c。它从完整截断 Lubin–Tate 加法律的二项式卷积直接建立双线性系数字典，与八项表达比较；再在真正非平凡的二次域坐标中核对外层 Frobenius。根会话已独立手核八项的 Lucas/Hasse 系数；本地仅作文本、AST 语法与源哈希检查，未运行任何数学。

公开工作流 .github/workflows/rank2-sha-original-transverse-hilbert-coefficients.yml 保留手动 dispatch，并以本工作流文件的 main 提交触发；采用原已固定 Sage 10.6 镜像，单作业，4CPU/16GB，容器数学进程硬限300秒，禁网络、只读根、临时盘256MB。派发前核账户全部运行作业≤19，加入本作业后≤20。初始提交时仅有源；各次真实运行及结果见下文。

收到真实 Actions 日志后，只登记 run/job、源提交、结论与返回 JSON 的 SHA256；不提交可重算数据、日志或矩阵。即便核验通过，也只证上述形式恒等式，不证实际原 M 的剩余系数非零、跨 p 非零或 usual full Sha 主目标。

## 派发接口的真实失败与原仓库触发方式

源已推 a2f75ef00f6a400a7795bb1b790e7cfedc83ff79。终端对 workflow_dispatch 的实际请求返回 HTTP 403，未创建运行；已读仓库 actions/runs 亦未见本核验。改用本仓库已有的 main/push 工作流机制，仅本工作流文件变化触发，数学源和固定哈希不变。推送前重新核查两个仓库的全部运行作业；此处仍未登记任何核验成功。

## 首次真实运行失败及入口修复

main/push 源提交3d707e42cfe4685829386be57611bce002a0bbe0创建 run46205904303 / job141168415452，2026-11-29 00:20:26 UTC启动；派发前实际两库共18个运行作业、0个排队。00:21:09 UTC失败/127。原源SHA256通过，固定镜像拉取通过，容器在执行数学之前报告 python3 不在PATH。完整原日志15489B，SHA256 2d7abc8b1b9484d1a988210a4ab611d8f0117262ea7f8cda7d52798b19aac5df；不保存可重算日志。没有任何形式结果。

已核本库v18/v20 launcher实际使用的/usr/bin/sage -python，改为这一入口；DOT_SAGE指向/tmp中的本任务目录，禁止字节码写入，命名容器并在EXIT强制清理以保持300秒硬预算。数学源、三个p、旧零与八项目标、源哈希均未改。再次推送前核账户配额，仅修根因后重启。

## 第二次真实运行的用户映射修复

源f82c2e4ad59ffe215d96899fdd2d972046d36e89，run46206369748/job141169882952，00:26:13 UTC创建；派发前18个运行作业、0排队。源hash再次通过。00:26:57 UTC容器报告/usr/bin/sage Permission denied，exit126；数学脚本仍未执行。原日志15486B/SHA256 99e0227793a502950ad3e9ee7e4f3b0d78f00c324c11593aee5198dccf999fce。对照原成功launcher，唯一额外用户覆盖是宿主UID/GID；现删除它，使用镜像原配置用户。仍保只读挂载/根、禁网、4CPU/16GB/256MB临时盘、300秒、退出清理和全部数学源哈希。修根因后再核配额推送，不原样重跑失败版。
