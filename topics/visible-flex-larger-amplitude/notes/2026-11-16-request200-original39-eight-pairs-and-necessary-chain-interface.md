# Request200：从真实 actual98 重做完整 39-query 八对链及必要读回

作者：AI（ChatGPT，exact_refinement）；日期：2026-11-16。

## 1. 目的与实际基线

actual191（run43766271165/source7891ee252147194137c2a933b6407a7c2c0ac19f）已完成八个真实原进展 pair 及其 fresh FD，但两个整链必要对象分别 210886 B、215693 B，超过原 90000 B；未输出正文，返回传输码70。完整证据及未读范围见 [R404](../results/R404-actual191-eight-real39-pairs-and-necessary-summary-overflow.md)。本次不会从 SHA 恢复末 pair、沿用未读 merit/alpha 或把重算标成 actual191 继续。

本次明确从同一个实际可恢复的 actual98 原 warm/status 重新生成一条完整39轨迹。原 39 个 query、全部数学源、真实试步/门、FD 和资源预算不变；只改 necessary reader、worker 身份与记录三个原参数的小附记。数学与读回责任见 [R428](../results/R428-complete39-necessary-chain-readout-and-original-science-contract.md)，14476 B / `16616ba70a4ee0ec535d90d857136c74f1e276c48fee9888c73fa4babfb81ca9`。

当前只有完整源码/配方/工作流，没有未来 run/job/输出 SHA。实际 source commit、run/job 和科学结果必须由发布后的官方事实填写；本接口不预报八对一定完成或摘要一定小于90KB。

## 2. 五件运行文件与来源闭包

[Original interface specification, lines 14–30](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request200-original39-eight-pairs-and-necessary-chain-interface.md?plain=1#L14-L30).

## 3. 真正输入与完全相同的科学问题

唯一首父：

- actual98 run `43677587785`，artifact `14147700690`，原source `918fdb11dbb7a424b6149b405e2c7fab3cc0c737`；
- ZIP 809042943 B / `9917774d965e86b0a8d46677a1f54c0fb23fc8fa61a67cbab998e7493d33151a`；
- 原 warm 4927052 B / `b59f40c003bf924f3f3c10aa6783425a606b3e395fd86311cbba159b835feb67`；
- 原 status 3379453 B / `b7ad389fad867fecf85edc4313145980d6e8686f207acf781ff6a050e7eae6ff`。

原 `51224788...` transport完整核 ZIP size/SHA、中央目录及所取两个真实成员后，只解必要 warm/status；不从摘要伪造输入。四件数学输入仍为原 accepted/prepared/tail-anchor/tail-config，按原 `918f...` 路径和完整 SHA 恢复。原 tail-anchor `e788a28d...` 仍明确是原零H线性输入，不能称已经做了新非零 native H。

全部39 query与actual191字面一致：22 LEFT、16 MID，加原 RIGHT-RMS459 fraction `0.8273268353539885`；所有2048角，79872 selected角行，26个 capture interval。真实B支撑为459、460及462至491，共32节点/10819 local坐标；free461仍完整存在，由原R407全仿射hole QR消去并恢复，不填零B。原C4059和完整H/outside作用保留。

workflow把新recipe与actual191原recipe逐字段核同：query specs、全部实际端点、gap condensation、数学entry、domain/FD入口、参数manifest、原model flags及真实父身份。它不把这些来源检查变为新的科学接受阈值。

## 4. 原命令、预算与真正批次状态

[Original interface specification, lines 47–76](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request200-original39-eight-pairs-and-necessary-chain-interface.md?plain=1#L47-L76).

## 5. 必要读回：保值而减少重复

[Original interface specification, lines 78–95](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request200-original39-eight-pairs-and-necessary-chain-interface.md?plain=1#L78-L95).

## 6. 生命周期与异常边界

原owner/session方案完整保留，只有请求与文件身份切到200：

1. 在恢复或首科学调用前记录本次pid/pgid/sid/start_ticks/boot_id及run/source/request/worker/helper。
2. 原model/FD继承同一个session；每child真实身份记录，逐一wait/reap。
3. 每批完整必要小记录先写、flush/fsync、原字节核回，再移动真实pair并退休该批大raw；不把reader对象当数学输入。
4. 正常整链先打印完整≤90KB必要摘要再删自身work目录。
5. always先按原身份确认own组静止；只有明确本组的活进程可按原TERM15s/KILL5s规则处理。未知/PID复用/未证静止时partial70，既不读也不删活动数据。
6. workflow最终只有necessary、rules实际读回success且新静止核查成功，才删对应 `visible-thirty-nine-200-*`；否则明确skip，保残留直到临时runner销毁。

always CLI：

```text
python -u <comp>/root_20261115_thirty_nine_necessary_chain_readout.py
  --readback-only --temporary-root <RUNNER_TEMP> --code-directory <comp>
```

原stderr读回、失败stdout必要末片范围、规则结果缺失等继续如实记录。原raw/矩阵/每层FD历史均只Actions临时；不用artifact、Release、Git数据、base64或语义分包保存。原原件可再生，不能把末SHA当外部checkpoint。

## 7. 完整差异与交付状态

[Original interface specification, lines 117–129](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-request200-original39-eight-pairs-and-necessary-chain-interface.md?plain=1#L117-L129).

