# Run67：三种纵向输运整环面的原始终态与 21 个完整网格身份

2026-11-29。原 [run 46202078993](https://github.com/Rogerhu12/math-research-public/actions/runs/46202078993) attempt 1、job 141156338875 于 2026-11-29T01:08:28Z 自然成功。触发源为 `f646e9c0ee41d47bb8428e9990209a2c9ffa7d89`。原科学 PID 3112 于 2026-11-29T01:08:22Z 以零退出。18 份原阶段报告**全部**记为 complete，三家各九、十七、三十三、六十五相的相应粗细检查均按原层执行。下表的整场指标来自各自最细的 69 个实际几何相位；原科学输出逐家均记录 69 次完整测量，均未返回相位异常。每个固定原场各写出 7 个真网，终态观察逐家确认为全部返回。

| 原家族 | 最细阶段 ss 缺陷 | 独立整周长度差 | 末 69 相最大 Gram | 最大绝对主曲率 | 最大有向倒法弦 | 有限网握持 Hausdorff 下界 | 最多可疑接触 |
|---|---:|---:|---:|---:|---:|---:|---:|
| transverse-cartesian | 0.1384285 | 0.00391498 | 1.229283964 | 93.5336646 | 73.9191629 | 0.461529359 | 0 |
| polar-released | 0.07193290 | 0.00271099 | 1.233364529 | 68.1589220 | 55.7238776 | 0.461529359 | 0 |
| localized-transverse | 0.09700129 | 0.00261431 | 1.005797062 | 111.312624 | 88.2544228 | 0.461529359 | 0 |

纵向材料输运仍有表列的有限独立长度误差与实际六 jet 的纵向 Gram 分量误差。三家真实整 Gram 均大于 1，远超 1e-6，且各自真实曲率与有向法弦仍很大。未检测到的额外接触只针对本次有限网和相位，未建立全时嵌入或 reach。三家终场点分别为 transverse-cartesian `7eb6a40172ea40f6089990ae3e2cf8638e79738b225a109fdca7e5ba97dbcd94`，polar-released `0db81e9d868cc96113766a150e809badad654180f15be78caf6c3547acc07b38`，localized-transverse `7b01707a6130dc9bc7650454c06a032df569938c1f7d26b685d9c9fac4edf5af`。

每一原整几何索引及其原 SHA-256 如下。压缩与解压后的 PLY 是不同的完整字节序列。

| 家族 | 索引字节数 | 索引 SHA-256 |
|---|---:|---|
| transverse-cartesian | 32032 | `31dd8fe2c0f85c36d367790c9d1a7ef959bdf0618d90e8aaebd231916fad0424` |
| polar-released | 32066 | `72d33542b0e10191d76311e1b040bc9bda14702a46906634eeaacd2ad2490e73` |
| localized-transverse | 32016 | `e6500de4e9628adecbc81158b59fa56b23756b4add89ca7a2f06962ca614b46e` |

| 家族 | 相位编号（乘 π/12） | gzip 字节 | gzip SHA-256 | PLY 字节 | PLY SHA-256 |
|---|---:|---:|---|---:|---|
| transverse-cartesian | 0 | 268823 | `b89e4ba626391cb5516e9a873351311d5b8f77021d07a9d2f24ec40532b06f7d` | 714282 | `cb88dc2be700ebf2ef93caaf0bbc3eeef449c54acdaac2fd918d6f418747da96` |
| transverse-cartesian | 1 | 434676 | `381868c31b93ff4f32fbe50d2ec0b4fdcc4912c48afa105b44d07654f0fd72be` | 714294 | `9491337dc9e316a97bc8de92a4b43d1586aac423420bdf32da02daa759184888` |
| transverse-cartesian | 2 | 435486 | `7a7efed34ad21145d6523d28740c49ed30336747450a2bd4bf00b2963372ea23` | 714294 | `3c926bf7b81f44099ba65455789f3a7612d7168f982d1a90cf25fa7886317f6e` |
| transverse-cartesian | 3 | 435476 | `025c8af67f49399b9f332d8c2554154e5b482b8de65626a022ea237ea6f6b63f` | 714294 | `024f3a7b7d0d663140df4e438695f6457b445dd771f53a18491a11f99a7bbb6b` |
| transverse-cartesian | 4 | 436019 | `ab87ef2befa55c60437926cc0fb6ed2783bcabeb3ee8f122cf227794b1a9ebd0` | 714294 | `a1648212e9e2d358d7a73a93dba4b40029d0c040b3b65f3379e50878f0e65270` |
| transverse-cartesian | 5 | 436039 | `9d95a317e73ce2e276fb16242da688bcf112d96acc841508844a1691f6a1dce2` | 714294 | `145f966d615a07bb8dd61839bb978d6268d2b3b03b3bcd620ec6d103ac6c993e` |
| transverse-cartesian | 6 | 435775 | `97e9d27870ed991699dabfa2b4a9341233b178a485e17d3a9163132dc49a2aae` | 714294 | `7a3f7bd29d1650ede78c0031e16019f4d421bf17a9ff5cf5782be73b90b3d4ab` |
| polar-released | 0 | 268819 | `c77341c19833ab8a137600c06c6672c8a8af7441b34106d8b086dba8f69e0daf` | 714282 | `c7b475222bc5a04f5abc1d4ce364d14c12a498fddafce8a3b9466678e52add6c` |
| polar-released | 1 | 435011 | `48f7864b3a29de793cadf304757fc0b2b06ff0645f5fbf318288bd0e5bd4ae16` | 714294 | `77877bbb9da2471670c150d2bb236a731b585a31fbf602908f768e0b58d9c037` |
| polar-released | 2 | 435423 | `1d7fb38527f682084d5d34dc8b1e2bbf6b1172d63ba04b6c2a3d090c0c4b3f59` | 714294 | `ab142265b7c4d9a9cd9160023986b77f41ff6e7a72a9e568988c49d1fb6f5f7a` |
| polar-released | 3 | 435595 | `59682e0227325f86eb981da753383c3b9bf6dfc6cb4edd14fc72ebcb7d667e0d` | 714294 | `4e1b24af9b325148322565cc721837283d78f79c1ab52c98c931049164c6cc9e` |
| polar-released | 4 | 435870 | `fbbdc729b7baf22c0252d8d3379aeb7c5bd431c5b61dcbab2d4a12949ac881ae` | 714294 | `04b9573b4d051226b72ed9aca9bb4a94a74c973dbb9a2831a666ed73cb010546` |
| polar-released | 5 | 436018 | `9a99f9fa6f70a15459e041f93ed5aa830ad3d95920d65ae48b299a3663bdc316` | 714294 | `986844486329c605d603f0ba461494d4813933e39564557a16f9a28360a4fb79` |
| polar-released | 6 | 435952 | `78000675820819b32fb23a51e3910535efa529e90d859bf35887768d38e8df85` | 714294 | `6415e9d62b75f3c76d64d5d0ab28fa79281d01028f288f52587852d44c0876ae` |
| localized-transverse | 0 | 268823 | `8e036014674d803da1569d9cb3f276b81a659ec231ff8db397d3db38f8361cd8` | 714282 | `09fd02e91ea37045ac02214e5513155a3d2cc9cb387c995c1b10e023dd60a7f0` |
| localized-transverse | 1 | 434716 | `d124b315bfff2ad7410a31e44eaf16e543acc046ae894971859b1efb02754cb4` | 714294 | `e0f1434e0841e845d91005e8f8a4bfb4c49b4789e3ae7cfbb1fe476240dcbc98` |
| localized-transverse | 2 | 435510 | `65e44c2cc4ce3e3a12002e836c6bb5a2a7c55254f4efaf49754a9f906e5fb0ec` | 714294 | `c61a41955f475c3013a4fdc277ce345d1425a027cd545f703af1a8b5db497d9c` |
| localized-transverse | 3 | 435482 | `064f4c6322a0c5694c76aebdc4dde526e839e99028527b380181f4258243d4a8` | 714294 | `111e3b9565db2f5acf3d995c1714109362aeb56be9c9fc8415de0c31e192f195` |
| localized-transverse | 4 | 435778 | `c80a6ef01dcb94d50d3dfa34a5347636d8a1ce3684e16daade9375413f6c7575` | 714294 | `ea9e2a45c95c4cdc8c6874ac4b73ccb60996950534dc9d3934b601bf8f7272ef` |
| localized-transverse | 5 | 435925 | `fe8054adb8fc5e92068bdf4968419830ec1c81f8ba6d57195875ec53c5be0ca7` | 714294 | `80c078d69ba81eb6cdaef6f657cd013b01bc25428de3f2f67a1d60ccb54d3d36` |
| localized-transverse | 6 | 435939 | `206b2dffafe50a7bd42b1c4654f3c1355b668ec7ce1dcd811a3abf0620a2284e` | 714294 | `3dd8f5ff088e162e45249132064651fe2b9bd79586558c944ae45db683b61bad` |

原 [Actions 终态观察](https://github.com/Rogerhu12/math-research-public/blob/60f4af1658b6e1791bf24563921e1afa3ffd8525/topics/visible-flex-larger-amplitude/notes/run67-longitude-transport-46202078993-1.json) 33752 字节，SHA-256 `e3801f38dd40b96896683f5a231d767d4dcc9aaf2146d78ab87facb402c25c9e`，Git `b736938a8ecc1766b67af09847082c2338f9dc6b`。原 summary.json 50966 字节，SHA-256 `56bd029d97372215672da9b2fc7c195b917e5268d00a41f16027eaebd05fe3d0`。科学 stdout/stderr 208916 字节，SHA-256 `5a1cae1bb37e761c507f36aa653a394217970237028de8e7bb33c210bf74d864`；公开任务日志的提供方解码文本 275786 字节，SHA-256 `31d6b3977c9c3748a02a51439e3a745fb83d398b3c3b792246cd32ff18c33aae`。完整 runner 文件索引含 271 件，索引 40075 字节，SHA-256 `ebffb94a586402c69bcbc4f9f83c6ad1f7c0da00f0e0d5ac5b03a9d33d16d1e1`。原坐标、数值报告和网格文件可用同一组公开源及参数复算。

原终态观察的上列原始序列化身份保持不变。链接现指向固定历史提交中的后续紧凑副本；该副本的不同字节数、SHA-256与恢复方法见[退役记录](2026-12-07-generated-actions-retirement.md)。数学结论、全部源与独立参数仍保留。
