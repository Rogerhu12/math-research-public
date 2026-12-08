# 第二次移出可重算旧原生返回

根README第15条要求可重算的原生输出不留在main。2026-12-08以元数据快照 **7d16594d1b27f67b037fe95d4970b453d8a2ef42** 核到课题198747125 bytes；随后持续新增数学正文和源码，故在200000000 bytes以前再移出下面13份2026-11-28/29的完整原生返回、原费用包和端点恢复数据，共 **2048995 bytes**。只作普通删除提交，旧git对象和已推送历史不改写。

所有旧请求、调度参数、科学源码、小回执和数学结论都保留。本次不选择request-*、配置/调度/未执行模板，也不删除当前分支的任何实系数入口。对确需旧完整返回的历史复核，可用 `git show 7d16594d1b27f67b037fe95d4970b453d8a2ef42:topics/visible-flex-new-mechanism/computations/<名称>` 取得原件。原生成脚本和其输入仍是复算入口；不为这次维护重新执行任何旧科学计算，也不把载荷转入Release或分块。

清单依次为文件名、原git blob和原字节数：

```text
original-endpoint-metadata-recovery-20261128.json 827a963169b1764c1cf13df77ebcdb89196e6366 235998
r675-natural-five-responses-for-r685-20261128.json f47e7d2f12081becba93d6b55d87ae294ceb9c37 252620
r685-natural-finite-correction-for-r691-20261128.json b5678604d306cc1f12a0a17a8dbbd19c9140cb8b 144732
r691-natural-bowed-state-for-r711-20261128.json 64d725399cc3cc101cac5298f706422e7b5d0e42 231540
r765-actual87-paid53-complete-native-and-exact-next-leaf-20261129.json 88fede5fd22ab64c24584ac668f5a8bacb2a072f 108576
r778-original-paid31-state-and-all-fees-20261129.json 6b494e9bf1cd7530ee4509ee17302bbab0c344a0 147574
r792-original-complete-three-level-shape-20261129.json 4b8f7217333dc34f880e99a25fde0723cd9cfd89 112791
r805-paid3-complete-original-merge-provider-20261129.json aa42f5ca9dc642a7470e4dd6db8beed79ba315ac 102948
r805-paid3-first-full-original-metadata-literal-packet-20261129.json 4c6f9b1921983f361791cc14020fb26527e8f0c6 102603
r809-actual103-complete-paid41-native-field-20261129.json b89aa017f4b9847f29fe356ffb145e895fc40d09 103896
r809-first-natural-full-original-fees-20261129.json 678770643af08cf83fbe4950c52790d3450ad5d8 154665
r809-first-natural-native-final-20261129.json a378228548553a41cac29f79c172288efd84a74a 104211
r825-original7996-native-final-20261129.json 6f30db84346c66f2e2e76de348f5662ef7b8fc86 246841
```

删除前从最新main重查每个blob；有变化即中止该批，防止把新实际参数误当旧载荷。提交保持非强制快进；冲突取新main重新合并。元数据检查不把大于100KB的文件读入对话。
