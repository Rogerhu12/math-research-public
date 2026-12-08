# Run38：已结束观测的完整复现与固定历史入口

2026-12-08，Astra-larger-6b811939-20261207。原科学输出早已按根 README15 退出当前树；本次只收束旧行政说明并移除当前树的可恢复清单副本。原科学源码、完整参数、真实输入、数学正文、未知或活跃父状态均保持原位。完整旧说明和完整清单在提交 `649e4583acc420c1311e156d64de191ba7c34bb9` 的原路径逐字保留；本文件没有把清单当作科学求解输入。先安装本入口，再退出清单，实际成功以对应普通 main 提交为准。

## 原自然返回与失败结论

[原 run 46145189191](https://github.com/Rogerhu12/math-research-public/actions/runs/46145189191)，attempt 1，job 140979589435；固定科学源 `975d03650f7ad4c9641523e6018b7060427292a2`。PID 2553，2026-11-28T12:33:02Z 至 2026-11-28T12:40:13Z，exit 0、terminal true、16 个完整阶段。The completed 16-stage search did not establish exact isometry or a thick closed moving surface. The original fixed-Haar independent relative Gram peaks were 4.6303873878771675 and 9.607780255855785; the denser same-field checks were 4.734943041299708 and 9.64107391752367. Cached-versus-independent target disagreement remained material. All original full rows, targets and actual field identities are in the complete historical reports; the unchanged launch/terminal Markdown preserves the interpretation.

## 不变的完整生成链

Ten independent original designs, two selected starts with both complete alternating stages, then the same original cached Haar target with both full fixed refinements: 16 completed stages. Full field/physical iterations, all angular and radial samples, original compare grids, independent Haar resolution, seven whole phase clouds and original moment grids remain in the exact complete parameter file.

The complete original bent_disk_killing.py starts its declared ten analytical designs from fresh zeros, promotes only its own accepted fields in memory, constructs and compares its original same-field Haar targets, and performs the two full fixed-target refinements. Imported old Disk and arclength Native geometry constructors do not invoke their old CLI main routines. Historical parent NPZ reads inside arclength.main and the R740 --input CLI are guarded by __main__ and are not called by this Run38 entry.

真实独立输入全成员由完整原 request `topics/visible-flex-larger-amplitude/computations/run38-bent-disk-killing-request.json` 的 `scientific_inputs` 给定，完整参数为 `topics/visible-flex-larger-amplitude/computations/bent-disk-killing-design-v1.json`；从固定原科学提交逐件物化到新 detached 冻结目录并核原 bytes/Git/SHA。控制器和环境模板不是科学父件。Python 3.12.14、numpy==2.3.5、scipy==1.17.0；原 Python/hash 和 BLAS 单线程设置保持。无外部科学文件、必需过期 artifact 或未知未返状态。将来复算使用完整原预算、独立新输出目录及新的真实 run/PID/UTC，不能声称浮点末位或进程元数据与旧运行逐字相同。

原入口：

```sh
python -u topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_disk_killing.py --params topics/visible-flex-larger-amplitude/computations/bent-disk-killing-design-v1.json --jet-source topics/visible-flex-larger-amplitude/scripts/resume_20261126/r742_tilted_disk_two_jets.py --out "$RUNNER_TEMP/run38-field"
```

本次没有重跑科学任务。以下原结论全文继续保留：

- `topics/visible-flex-larger-amplitude/notes/2026-11-28-run38-free-radial-Killing-complete-launch.md`（8856 B，Git `40a036fb2990127f0188743ee6c3adba2079a547`）。
- `topics/visible-flex-larger-amplitude/computations/run38-complete-bent-disk-killing-source-and-launch-delivery.json`（14432 B，Git `d7101eeea80730291e01ab6ba4f0910d8d211b2f`）。

## 完整行政历史与原输出逐字恢复

固定行政历史提交 `649e4583acc420c1311e156d64de191ba7c34bb9`；旧说明与清单均为本文件同目录原 basename，读取器仍在 `topics/visible-flex-larger-amplitude/scripts/restore_run38_completed_output.py`。

|完整文件|bytes|Git blob|whole SHA256|
|---|---:|---|---|
|原完整说明|10654|2633c2b7b3a5853eec0f364fde00f7416108c3d5|4d8bb926090e1b76879fbb0be624667ff0281e6fdb80f4a39ca44fba1abdd436|
|完整清单|17711|7467335564d1dc0127eedec192605263db903612|d6eba67ed50fb053210d4c764fb5661120e98fa0b49920717a16585a16043d93|
|保留读取器|3347|9b1d23e40153855f467875836ecb47415b143c5b|0536cd21532ee88364782278d75dd14c4f6240489051f1c118eaa68a83c3e8c7|

清单读回是整件原文，没有切片或科学数据重编码。保留读取器先核清单 SHA256，再核所选历史原件的固定路径、bytes、Git blob、whole SHA256；只向不存在的新输出文件写入。可这样恢复：

```sh
git fetch --filter=blob:none --depth=1 origin 649e4583acc420c1311e156d64de191ba7c34bb9
git show 649e4583acc420c1311e156d64de191ba7c34bb9:topics/visible-flex-larger-amplitude/notes/2026-12-01-run38-completed-reproducible-output-manifest.json > /tmp/run38-complete-manifest.json
git fetch --filter=blob:none --depth=1 origin 1793f2389b7c70e628805c6d0a029f7014687ad5
git fetch --filter=blob:none --depth=1 origin 0d1e56320416c0655ca3989fc26f4a3c400a4fb5
python topics/visible-flex-larger-amplitude/scripts/restore_run38_completed_output.py --manifest /tmp/run38-complete-manifest.json --repo . --index 0 --variant current --output run38-current-complete.json
python topics/visible-flex-larger-amplitude/scripts/restore_run38_completed_output.py --manifest /tmp/run38-complete-manifest.json --repo . --index 0 --variant original --output run38-original-complete.json
```

原观测 `topics/visible-flex-larger-amplitude/notes/run38-bent-disk-killing-46145189191-1.json`：current 46871 B / Git `ab9d019ff918b5270a22b29249ff4c7148c27117` / SHA256 `450e2165334e43752bd01cfb58d5b8187f6d2b2844b414630747e708b11fba9b`；original 79140 B / Git `ab199e8b47714f681b0b3bfad5a965061f8e412b` / SHA256 `d2cb112cb9cbebb42296e21c01c93765e8af130354ed7a372038edac648dee9f`。完整历史对象解释原 Markdown 已声明的精确指针；没有以摘要替代完整父件。

旧有263件消费者审阅仍在 `.github/publication/visible-larger/run38-run40-run41-ended-output-consumer-review.json`（70434 B，Git `952f8f12e8186292f5851c143f95160c20391dcd`，SHA256 `864fc91b32b599953715136aa2fb221e52a13a5648a3652faaf65ef1b6207e59`），其明确范围、六个输出前缀命中及独立 I/O 分析完整留在固定旧说明；不扩称覆盖全仓库。Run39 是 Run39b 的真实父观测，保持原位；36/37/43/46/48/49/旧R48/RET63/75、prepared154/155、原157、活158/159/160及161/162输入和所有未知状态不动。此前已经退出的原观测容量不再计账；本次仅计旧说明 10654 B 与完整清单 17711 B 相对本入口的实际变化。
