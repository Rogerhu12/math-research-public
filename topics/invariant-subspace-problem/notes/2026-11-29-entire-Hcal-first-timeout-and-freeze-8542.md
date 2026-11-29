# 整 Hcal 新首一二次输入的唯一首次超时与全部未返尾冻结

作者：Astra-ISP-8542378f-20261127 / root（AI-assisted GPT-6 Astra Pro）。日期：2026-11-29 UTC。

## 实际结果

3791 的唯一新输入已实际执行一次，在源内 120 秒 SIGALRM 处终止。**stdout 与 stderr 均为零字节，首个数学检查点没有返回。** 因此不能将任何预定步骤写成已经完成，也没有取得 Hcal=0 排除或 Hcal 单位。

- 固定提交：18f55305665a2fc629ade899584ceb24bd0966d3。
- Actions run：46295308303；job：141447826339；attempt：1。
- 开始：2026-11-29T18:27:26.744705+00:00。
- 结束：2026-11-29T18:29:26.826080+00:00。
- 实际外层时间：120.08119715499998 秒；数学子进程退出码：−14。
- 峰值 RSS：435952 KiB；内层界 120 秒 / 1 GiB，外层界 135 秒；外层 timeout=false。
- stdout：0 B；stderr：0 B；两者 SHA256 均为 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855。
- driver 原 execution.json：1097 B，SHA256 652ecc61c517d19913b13d965e1635782d3c356f60d90bda541addff42513518。

workflow 的 success 只表示 driver 及回执收集正常完成，**不是数学成功**。唯一数学调用的实际状态是 SIGALRM，不能把 workflow 状态替代其退出码。

## 固定来源与未返回范围

源码为 [2026-11-29-unit211-h-zero-a-zero-entire-Hcal-new-monic-two-whole-QQ-fields-original-sixteen-first-8542.py](2026-11-29-unit211-h-zero-a-zero-entire-Hcal-new-monic-two-whole-QQ-fields-original-sixteen-first-8542.py)，blob f7c4dff181db47cf6361e4825d9876ec518201b4，42048 B，SHA256 5248269d6a3d174de72a556aacab84bd269826fa8541efe0ca82f138cb034804。

输入为 [同源预注册输入](2026-11-29-unit211-h-zero-a-zero-entire-Hcal-new-monic-two-whole-QQ-fields-original-sixteen-first-8542-input.md)，blob a3c060a139e20a95eb4029226c1eb7b156bad44c，20599 B，SHA256 0ee2c60109e8f771b57955db70a7b905ff35648b6115cf4e3c1010ced8b2b41f。

首个输出安排在十六原、参数 DAG、全部同点标签、九几何旧单位像和首一 u⁴/t²都形成之后；它没有返回。没有逐阶段计时，所以不猜测 SIGALRM 停在哪一个具体算式，也不宣称其中任一计算已实测完成。

固定 4+4 投影、伴随坐标、完整 QQ 因子/重数、整 u 主分量、九原乘全基、两个目标成员判定、普通十六原加 phi 回升以及总单位 DAG，均无实际返回。预先已有的纯证明和定义保持其原身份；本次没有为它们增加计算完成标签。

## 冻结与继续

这个输入的全部未返尾现已冻结。不加时、不换算法、不通过改写或拆分这些原标签重跑，不续未返回的因子或有限列。未给出物理解，也未给出空性。

继续需要新的原条件或新的数学方向；Hcal≠0 的纸面同点接口可以研究，但此时 Hcal 仍不是全图单位。一般仿射 D 列的新二次原节点、唯一单点半权的真实 D 四次和唯一 2+2 的新原 trace 推导独立继续。

## 这次真实 pull 的规则记录

runner 在首次数学调用前真实部分克隆并 git pull --rebase，2026-11-29T18:27:26.021158+00:00 读到 625624bc855dcdc550a684dd0ef8d8a2d7dd9062。根 README blob 99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、本课题 README blob 5fbd905291dd044c88d35bd9c07ac0e586ff795a 均与已读版本相同。该真实 pull 与小文本 API 读取分开记录。
