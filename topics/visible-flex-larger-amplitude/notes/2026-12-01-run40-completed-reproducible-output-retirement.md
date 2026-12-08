# Run40：已结束观测的完整复现与固定历史入口

2026-12-08，Astra-larger-6b811939-20261207。原科学输出早已按根 README15 退出当前树；本次只收束旧行政说明并移除当前树的可恢复清单副本。原科学源码、完整参数、真实输入、数学正文、未知或活跃父状态均保持原位。完整旧说明和完整清单在提交 `649e4583acc420c1311e156d64de191ba7c34bb9` 的原路径逐字保留；本文件没有把清单当作科学求解输入。先安装本入口，再退出清单，实际成功以对应普通 main 提交为准。

## 原自然返回与失败结论

[原 run 46148644102](https://github.com/Rogerhu12/math-research-public/actions/runs/46148644102)，attempt 1，job 140990119811；固定科学源 `8561fc2b7a68f1cbede10f9421acbee8bd40b6bf`。PID 2569，2026-11-28T13:15:06Z 至 2026-11-28T18:03:43Z，exit 0、terminal true、8 个完整阶段。The completed eight-stage search did not establish exact same-g motion, continuous embedding or reach. The three independent fixed-refinement Gram peaks were 8.040081916241995, 6.968190732291204 and 8.070534438767147; the final curvature peak was 275522.64527050033. The full old result and unchanged launch/terminal Markdown keep all design scores, phase samples, original field/point/time identities and explicit failure scope.

## 不变的完整生成链

All five original coarse designs with two positive time knots, followed by the three original 4/8/16-knot fixed-target refinements, every original nfev/inner budget, complete nested spatial dictionaries, independent whole-space and 65-time final checks, seven complete image/moment phases: eight completed stages. Every parameter remains unchanged.

The complete direct finite-phase main builds its fixed analytical initial metric, starts five independent original designs with zeros, and promotes its own accepted fields to the original 4/8/16-knot refinements. It never reads Run39 or Run39b numerical reports or coefficient archives.

真实独立输入全成员由完整原 request `topics/visible-flex-larger-amplitude/computations/run40-bent-end-phase-request.json` 的 `scientific_inputs` 给定，完整参数为 `topics/visible-flex-larger-amplitude/computations/bent-end-phase-design-v1.json`；从固定原科学提交逐件物化到新 detached 冻结目录并核原 bytes/Git/SHA。控制器和环境模板不是科学父件。Python 3.12.14、numpy==2.3.5、scipy==1.17.0；原 Python/hash 和 BLAS 单线程设置保持。无外部科学文件、必需过期 artifact 或未知未返状态。将来复算使用完整原预算、独立新输出目录及新的真实 run/PID/UTC，不能声称浮点末位或进程元数据与旧运行逐字相同。

原入口：

```sh
python -u topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_end_phase.py --params topics/visible-flex-larger-amplitude/computations/bent-end-phase-design-v1.json --geometry-source topics/visible-flex-larger-amplitude/scripts/resume_20261126/r748_developable_axial_caps.py --out "$RUNNER_TEMP/run40-field"
```

本次没有重跑科学任务。以下原结论全文继续保留：

- `topics/visible-flex-larger-amplitude/notes/2026-11-28-run40-direct-full-phase-complete-launch.md`（32553 B，Git `672a67f56cc6b7f512dd5b11b70bc768005be612`）。
- `topics/visible-flex-larger-amplitude/computations/run40-complete-bent-end-phase-source-and-launch-delivery.json`（11125 B，Git `7f0881957ea7e73c19da63022242e6f1742d5fa9`）。

## 完整行政历史与原输出逐字恢复

固定行政历史提交 `649e4583acc420c1311e156d64de191ba7c34bb9`；旧说明与清单均为本文件同目录原 basename，读取器仍在 `topics/visible-flex-larger-amplitude/scripts/restore_run40_completed_output.py`。

|完整文件|bytes|Git blob|whole SHA256|
|---|---:|---|---|
|原完整说明|10287|132837a023347861704c788ca175389322731021|bd56c63c685d992d45e03270c8031c791b3773b7360c379f9e9f657c5de1f9d4|
|完整清单|18544|89ed697e4312a92f8e49cc84573a9fc6ab5dad0c|68b93e44ab1e76ea23bee4c7fda98d030a742b67dc575b549368e3254e515c9f|
|保留读取器|3344|c73a81412ffdcc338aab1b746d35f4fe73885ee6|4def1095faf938c0762e142c2627f5201f6e28a3a9a9302518819fc111318b5a|

清单读回是整件原文，没有切片或科学数据重编码。保留读取器先核清单 SHA256，再核所选历史原件的固定路径、bytes、Git blob、whole SHA256；只向不存在的新输出文件写入。可这样恢复：

```sh
git fetch --filter=blob:none --depth=1 origin 649e4583acc420c1311e156d64de191ba7c34bb9
git show 649e4583acc420c1311e156d64de191ba7c34bb9:topics/visible-flex-larger-amplitude/notes/2026-12-01-run40-completed-reproducible-output-manifest.json > /tmp/run40-complete-manifest.json
git fetch --filter=blob:none --depth=1 origin 1793f2389b7c70e628805c6d0a029f7014687ad5
git fetch --filter=blob:none --depth=1 origin a7fcb8b9a37f7a8798b071d0e16fc403fe405276
python topics/visible-flex-larger-amplitude/scripts/restore_run40_completed_output.py --manifest /tmp/run40-complete-manifest.json --repo . --index 0 --variant current --output run40-current-complete.json
python topics/visible-flex-larger-amplitude/scripts/restore_run40_completed_output.py --manifest /tmp/run40-complete-manifest.json --repo . --index 0 --variant original --output run40-original-complete.json
```

原观测 `topics/visible-flex-larger-amplitude/notes/run40-bent-end-phase-46148644102-1.json`：current 62928 B / Git `005fd0995071fbf2e83bf9b87b578dea35ca0ce5` / SHA256 `157060b88a62d7be04528c22155f94700ed8c4b483854601ccde5e4717125b15`；original 70611 B / Git `62cd14f5f1549f18290f53ad9f27001e72ee05e0` / SHA256 `69114b54a54dcf207b3f3cd53806987a1c7535a28e045b2c9d991cca2cebd5c8`。完整历史对象解释原 Markdown 已声明的精确指针；没有以摘要替代完整父件。

旧有263件消费者审阅仍在 `.github/publication/visible-larger/run38-run40-run41-ended-output-consumer-review.json`（70434 B，Git `952f8f12e8186292f5851c143f95160c20391dcd`，SHA256 `864fc91b32b599953715136aa2fb221e52a13a5648a3652faaf65ef1b6207e59`），其明确范围、六个输出前缀命中及独立 I/O 分析完整留在固定旧说明；不扩称覆盖全仓库。Run39 是 Run39b 的真实父观测，保持原位；36/37/43/46/48/49/旧R48/RET63/75、prepared154/155、原157、活158/159/160及161/162输入和所有未知状态不动。此前已经退出的原观测容量不再计账；本次仅计旧说明 10287 B 与完整清单 18544 B 相对本入口的实际变化。
