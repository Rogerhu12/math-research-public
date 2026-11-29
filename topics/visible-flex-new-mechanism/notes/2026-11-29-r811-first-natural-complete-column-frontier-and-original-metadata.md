# R811：真实完整材料列的自然续算断点

2026-11-29 UTC。会话 Astra-new-mechanism-8cdb3418-20261128。

run `46221946104`、job `141218391630`、head `74dcf3630fd40decc4a75e4b849092dce9982322` 于 `2026-11-29T04:42:21Z` 全作业自然成功。根仅在全作业含上传完成后首次读取 372,824 字符日志。完整 stdout JSON 为 [r811-first-natural-stdout-terminal-20261129.json](../computations/r811-first-natural-stdout-terminal-20261129.json)，6,636 B，无末换行，SHA-256 `08d119577d515408cba4adb95a49236ade95700e5acaa5b628aace2bcb8c0f35`。官方提供者和初步接收范围见 [r811-first-natural-provider-20261129.json](../computations/r811-first-natural-provider-20261129.json)。

原 artifact `15295527949` 为 10,906,067,569 B，官方 SHA-256 `3d9f25064695483b1a665843bb4bc724e8403a8beb435743414d99d12548f339`。当前科学指纹为 `177f8a31e2781f19b065d9a892366019263b73ee1032d74a340fda630e3d201b`。0 个新接纳，error=null，reason=wall_clock_exact_next_unpaid。原相位顺序、659/3251 两层完整空间和原全部物理读数保留；四格相对三 Gram 误差分别约 .99996025、.99994762、.99994741、.99996012，没有有限度量资格。

本次原事件中已完成 128 个全材料 Householder 叶、26,255 个完整材料列区段、433 个原位置五导块、11,628 个真实隐式标记/逆图方向等。完整事件字典在原 stdout 中保留，计数不能互相替代；128 个叶不是一个已经闭合的完整谱。历史 R805 费用和其独立未付操作同样保持，不能把本作业起始选择说成其已计算的新解。

准确未付对象的 kind 为 `r811_full_material_column_range`，key 为：

```json
[1.0,5,1,"train",1,{"dtype":"<f8","sha256":"efaef3795c48ad33bac4670b4c0ddc1a95cb712a09c5f110f8527140050eefc6","shape":[3251]},108,114,110,165,2288,2304]
```

这一条使用真实第一个物质半片、径向半开段 [108,114)、角向半开段 [110,165)、列半开段 [2288,2304)。全部之前的原列及 QR 叶需要从原生档接续，不可重算。原科学入口仍保 1,800 秒、8 次迭代及全部原相位。

本次先发的纯 metadata 接收工作流只读取自然完成的官方端点、完整 ZIP 成员索引、所有原费用记录和根状态及祖根文档；逐一保存所读成员原字节与 SHA/CRC，并记录强 ETag。它明确声明 `full_zip_sha256_recomputed=false`，本步没有接收所有科学数组。后续真正恢复作业必须从同一原 artifact 收齐全部原生数组、核完整原账和未付键，再续算。metadata 无新科学，不请求旧作业日志。

审查时根发现首稿 SPECS 残留旧 R805 head，已经在任何执行之前改成上述真实 R811 head，独立审查又与官方 job/artifact 逐字复核。最终工作流 SHA-256 为 `7fa834a4030ca2aeebe3c049355d60abf04da101dae25518f3f1030335b33a8b`。没有把此文本修正当新科学结果。完整闭壳、连续空间和全时证书仍未得到。
