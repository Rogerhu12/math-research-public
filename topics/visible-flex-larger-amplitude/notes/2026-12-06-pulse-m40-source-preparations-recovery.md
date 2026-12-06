# 两件原源码准备输出

原件统一从 60321451c058c6a51da58c37ae5ec6f2d1145f74 取，当前比对点为 86772071d5a84aae70b57cd5b04b8e6c1ed30106。文件名均在本题 notes。

|原件|原/当前字节|当前 Git blob|原/当前 SHA256|
|---|---:|---|---|
|2026-11-12-strong-pulse-disk-control-response-source-r1.json|9034/8154|bdaa46200387dbecc43d79e02622981f1d446277|e3d61a34c44fb50e7d3085e5427117d42d8aaea1445b161ec611b2ad3cfa703b / 52a64791156b03ba1a3e736c50df325a69db95c8cfa56549492e878966c8374c|
|2026-11-13-strong-m40-initial-laws-sameg-source-prepare-r1.json|12304/12304|25adea04cbbb7937b12fa65b40038d5c307bfe5e|df2876cc5ef2229b2f19f7c84426b46413510c23654f13107042ef75fd91a847 / 相同|

两份保留的同名 `-resource.json` 均记录原始 wait4 成功及可重跑的完整 argv。第一条以 `strong_pulse_disk_control_response.py --prepare-source-record` 消费 6 份原源码，实际变换出 25,619B，SHA256 b887beebabcfb5a6c2c4bddce71fcb6f64153f4503319d22c6cc46975d135ce4。原绝对 checkout 为 `/workspace/scratch/c0de65fac774/math-research-recovered`。现行 8154B 版本只去除了 JSON 字符串外空白并保留末尾换行。第二条以 `strong_sameg_m40_initial_laws_fullflow_refinement.py --spectral-source-record` 消费原 11 个独立源码（含内层 M32 EXTRA 五件），变换 SHA256 7d0c453b21d2fbcd2c41d1e2c0d95062f4363be949d73015b0616033f9fa106f，原格式逐字保留。二者都只准备源码；没有运行数值响应、ODE 或 Newton。

本机严格复原历史路径运行原两条命令，exit 均为 0。Pulse 原 stdout 144B SHA256 a91178610017d9302f47177408ce036c4489b2f462fcc3271e97b8e6acae04b1，M40 原 stdout 128B SHA256 90e59a21841c3eaa1c7c045454b018900a139d7966808ab219d0a13b20498ca7。两件原 JSON 与上述当前版本均逐字复核。

Pulse 的 `2026-11-12-strong-initial-speed-pulse-provider-stable-files.json` 和 `2026-11-12-root-r74-r79-stable-batch-v2.json` 登记历史身份；M40 的 `2026-11-13-strong-m40-sameg-port-count-failure-manifest-r1.json` 有一行原字节和 SHA，随后另一次真实预检未过 32/40 端口。全部这些清单、过程资源、真实失败、后续 R2、各 .py/.mjs 源及独立输入仍保留。实际恢复入口 [.github/workflows/larger-199e704e-pulse-m40-source-replay.yml](../../../.github/workflows/larger-199e704e-pulse-m40-source-replay.yml)。

完整消费者核以a4747fb585d14ad9c18563e6f2534198cd7f49c7的17741个真实文字Git对象执行，零缺失。Pulse仅上述两库存、原resource和新回放workflow命中；M40仅失败manifest、原resource和同workflow命中。新workflow读取固定60321451/86772071历史正文，不消费退休之后HEAD的输出。其发布提交a235d4af7c3d9be5713e6224c1d1f62baf9ea13b；公开run尚未取到，未冒称CI成功。本机实际逐字重生已足证可复算，不增设独立CI冻结门。
退休前追加检查上述census到7d2adb63fc3605f1689a780390d9a2e750d2754f的5个变动路径，无新增消费者。只删除这两份已完成源码准备回执，共20458B；所有科学输入、源码、真实预检失败和后继状态保留。

补记实际公开执行：[run47591731085](https://github.com/Rogerhu12/math-research-public/actions/runs/47591731085)两job145899441042/145899440724均成功，真实输出逐字重生原/现报告、全部源hash及消费者清单。Pulse artifact15963081586（6229B），ZIP SHA15a10db8c85b4016e637e08aa3971edbf56426885ccd58d16c0d3b0a021a8000；M40 artifact15963046902（7981B），ZIP SHA4dcf4291ba479e9dddf67201348c1b4335abd835fa830272abf78465907b636a。
