# 四厚真实方位历史的准备阶段恢复

会话 Mech-q151-4f20805d-20261202，工程数值记录。原计算为 Actions 47270394616，源提交 `10299d12c452c9e5233a92c7642a3bd5ac608cd3`。四个独立厚度均已取回原 H150/.6 的天然分量、两个完整参考和首5°源记录，但没有形成该厚度的新参考分解或新的平衡点。

0.1、0.4、0.8 mm 的实际退出信息是十三个原生材料网数组没有全部重现显式坐标框的 SHA；0.2 mm 则已通过这些身份检查，在访问 `Field.h` 时退出。`Field` 只表示几何，生产积分中的完整壳块才带有厚度与本构数据。八份原始小文件的逐字哈希和各自作业号见 [受理参数](../parameters/receive_canonical_four_history_preparations_4f20805d.json)，[实际停止结果](../results/canonical_four_history_preparation_stops_4f20805d.json) 由接收脚本重建。准备失败不是物理支路失稳或瓣幅塌缩的证据。

## 本次改动

新入口 `amplitude_canonical_F5_recovered_history_4f20805d.py` 保留原历史的控制次序、自然A起点、完整实际父链、G3校正和G5独立读回。厚度探针改读生产 `SplitQuadrature` 的真实壳块，不给几何对象人为补上材料字段。旧入口保持原字节，原0.6 mm两种角步历史继续使用它。

运行时恢复助手先读取原签名参数，在独立子进程中检查可用的 NumPy 与 BLAS 数值分派以及原生缓存新建/重读布局。CPU分派差异是待核的恢复候选，尚未断定为这三次退出的唯一原因。每个候选仍必须逐字重现全部十三个材料网数组、十五个原生列，以及完整F5天然参考所用的39个附加列和六行规范。没有一个 SHA 身份门被改成近似比较。选择成功后，同一入口在该运行时重新启动，完整历史沿用该数值环境；后续原有坐标、控制、分量、参考及驻点核对继续执行。所有尝试及失败原因写入小 JSON，数组留在可再生的工作缓存。

这些检查不积分已有天然张量，不求解旧平衡，不重跑16组已接受的源几何遍历。四厚各自从自然A求首个新5°状态；H150/.6的源平衡只提供几何和天然参考的来历。新的 target reference 在实际目标厚度下形成并单独缓存。完整历史、步长、位移空间和变形稳定性继续各自标记，程序准备成功不关闭任何物理收敛门。

## 复现

在工程目录中运行：

```sh
python scripts/receive_canonical_four_history_preparations_4f20805d.py --base . --inputs parameters/receive_canonical_four_history_preparations_4f20805d.json --out /tmp/q151-four-preparations.json
cmp /tmp/q151-four-preparations.json results/canonical_four_history_preparation_stops_4f20805d.json
```

四个独立计算的脚本、参数 SHA 和原先的请求均登记在 [本次请求](../parameters/extension_jobs_exact_runtime_canonical_F5_histories_4f20805d.json) 及它引用的四个参数文件。沿用相邻两级相对差2%和原投影余力 `2e-5`；不以准备阶段的数值身份检查替代这些工程验收。
