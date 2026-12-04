# 53 数组恢复器的路径接口修复及 0.1 mm 实际前缀

会话 Mech-q151-4f20805d-20261202。数值证据与执行错误分别记录；原 Koiter 模型、控制、两套源检查和相邻 2% 门槛不改。

## 已实际观察的启动失败

run 47328052763（#105），源码提交 5e1dec7b20fd96c5f0f1a7177c03d7be8a5b539a 的四项归档恢复均在运行原 load_signed 时发生 TypeError。该函数的诊断文本会把输入名称与字符串相加，旧恢复器传入了 pathlib.PosixPath。四项实际输出均只有网格捕获情况和失败记录，未产生新的材料源积分、天然矩阵或平衡态。独立的 H020 固定指距／自由下端 90° 材料方向任务不受此处影响，不重发。

| 原任务 | job | run.json SHA-256 | 工件 id／ZIP SHA-256 |
|---|---:|---|---|
| H020 实际方位前缀 | 145024328219 | 141b3997bad06b9e4529fa1b1960ad6a972e162d18476ff92333fe5007400888 | 15838640476／574ad41c0a0789a856c3462fd99509c42928dd15b1ea2a21d87f523b9cc9a45b |
| D150 实际方位前缀 | 145024328244 | 3b4e917d8e61f9538db0d1d705063a50af1bbf58beff43eb83f4da14a0b99dbf | 15837483549／d35ea344f0262dccfb81e42502eda5c660ffcdb79151478a5078a1b6a90c5958 |
| H080 从自然 A 启动 | 145024328281 | 6a89b07fda80cc73ac491b9ae525164af54073f5012bf6dd92172f5ded7b2957 | 15838161018／45859555ac2dd56f5958e14651c59f8ba66a6e509c2acb10d3395e1643655841 |
| H060 五个实际半幅场 | 145024328324 | b9723d618adc56fbe52f0fe8b39f6c28a71a6deab517c5c32c670c6055e7e770 | 15838635289／027e8eea2d57628a1a0e22fbbdaa50801d09a63777c986374f7cc9312c720c73 |

前三份120字节 incomplete.json 的SHA-256同为9445782e5cf7ae460b8fef8e747b33705dee795cb1017bd1f24bf3d3e4928b8f。半幅任务的178字节记录为c5da6899c371958aa605f751c1b32625d9bb54bbff299f2836c61908ecee3991，另注明了原参数哈希。路径位于 results/runs/47328052763/extension-1-<原任务全名>/，全名见该次 parameters/extension_jobs_4f20805d.json 及 run.json 的 case。

scripts/amplitude_archived_canonical_material_frame_4f20805d.py 仅将原清单名称构造成相同路径的字符串，源码SHA-256由3a7f7cb6765b3c4dac137cd0ab8059c74d95ba8a46a0a9582ad2e308f0fcf25d变为2f5e033d8a168600a5bcf99df1917d416b34fbd9468cfc68b3896f5c33871820。原53数组、源清单和每个已有物理状态的哈希均不改；参数仅重新签署这一依赖。重启仍使用#85的两个真实前缀、原H080自然A及#98五个实际半幅场，不从#105虚构平衡父场。

## H150、h=0.1 mm 的实际 5° 状态

新增续算依据 run 47280244657（#85）的 H010-exact-runtime-canonical-F5-actual-history-step5。该 case 的 run.json 为15927字节，SHA-256 fa43f6001a4ae87bb5295cc3299f2885894b6d22e4528fa9e52679223a84b990。工件15833809872为399248953字节，ZIP SHA-256 1cae6d4a4a3ae76d50637ed6be95932d9b81c04f9fea2596888a38cd47736a09。源提交 cf3d90ec3e9965621020002fb0f316d52f2ca229；原参数 parameters/amplitude_H010_exact_runtime_canonical_F5_history_step5_4f20805d.json 的SHA-256为1870bec8b8aa23a40dfbe3cda20b05f1d660ff781307a302e1fd038c1ff672a4，原执行脚本SHA-256为529356b3ed08a2215cd08c9008a66357548611e350cc3b8cd39b3ccbdbe304e4。

真实 A→5° 点在原3009系数材料空间双源驻定，G3/G5归一余力分别1.3236056250169452e-6和1.3236277358075344e-6；该源积分轴的逐量2%核对通过。G5瓣幅8.85450356265423 mm，总能7.940530214269373e-6 J，其中膜能6.980335683712524e-8 J、弯能7.870726857432247e-6 J，力矩0.0001788969244672998 N·m。最大中面应变3.282601786938975e-5，外／内表面绝对峰为0.00018924051658814482／0.0001772438722978376。未据此宣称位移空间或整个控制历史收敛。

该点实际x为f0b99a488f2f882e6db0ecde3c361662a6592302392ef1d1deef4f99e9574883，原 points/cycle_001/point_result.json 为8284字节，SHA-256 2219e0591f21801f6a0a600ceff9f2267e2f9a18f28e4fd149d5c9a187f3e600。10°仍在第22次迭代：x为ac604caefc91a6606a04a916b9ddaa8a018b09fbaaf1a36adc58bf518f950cc4，G3归一余力0.023419252631518044，尚未过2e-5门槛；原 progress.json 为7962字节，SHA-256 d48f4604246d69b53eb2d178fd47168030d9d83b954675fe1b248641a1f653e7。只续此实际迭代和未完成的源工作，不重求5°或原天然参考。

新增H010入口仍为 scripts/amplitude_archived_frame_cached_history_4f20805d.py（96b82e6ac1335cae666444b00cae7e4a0f9a841ea57b76542b872a659812698f）。实际参数及唯一请求见 parameters/H010_archived_material_history_actual_prefix_job_4f20805d.json。与其它厚度一样，执行记录明示当前坐标交付方式，不把存档交付说成当前CPU逐位再生。CLI仍不可用，修正后的首次真实运行以本次新Actions记录为准。

## 作业名称校验

路径修正和工程报告已于提交4c63f4074b243d5fc0f9fde9f28cb1c7a7e0f030进入主线。其run 47329353595（#106）的plan作业145028682106在计算矩阵建立之前停止：五半幅名称86字符，超过既有80字符目录限制，实际数值矩阵全部跳过。现只将该显示及目录名称缩短为H060-five-half-fields-archived-material-frame-path，全部脚本、数值参数、来源及其SHA不变；其余四项请求保持原样。原日志实际给出Invalid case directory name；这次亦没有新积分或新平衡可用于结论。
