# q151 原场恢复与既有低幅见证

原文 5488 字节，SHA-256 `9c85669336e1838d7fc9bb0fea028284031d60f1d79fe673c8826c51f86396b8`。[完整原文][原页]

## 原场身份

| 计算缓存相对路径 | 源运行 / 工件 | NPZ 字节数 | NPZ SHA-256 |
|---|---|---:|---|
| `15391484434/tensor.npz` | 46446943906 / 15391484434 | 2969575 | `8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07` |
| `15391678210/cap-field.npz` | 46445950602 / 15391678210 | 17555 | `0f843b2eff12fefc130f98cb6086d5b57ae8ae403507a7413e7007e49b2cbf77` |
| `joined/cartesian-cap-basis.npz` | 46635492522 / 15480168552 | 5419 | `96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e` |
| `15390973981/unjoined-fit-data.npz` | 46447447763 / 15390973981 | 1523570 | `61512aaf2d4ab1524f3a1aef623ac98dca8af438d153145e43d1017156cb0a9e` |

四份原 ZIP 的大小按表中顺序为 3408167、2883421、7247299、1619350 字节，完整哈希见[几何生产记录的 ZIP 表](geometry.md#原场的生产与离线恢复)。接帽归档中的 `joined/definition.json` 与当前缓存定义均为 674 字节，SHA-256 为 `9db743b2f66d04582003790b6dc7cebea690553045129aebfb221f45072aae74`。肩张量、帽场和已接合帽基是 `Q151Geometry.from_cache` 的三个输入。第四件未接帽数据供原重建与来源复核使用。

在保留四个上述成员的环境中，实际通过了以下本地核验。在新 Actions runner 上，可用同一入口加 `--archived-basis` 从原四件工件恢复。该方式要求原工件仍可下载。已经保留原 ZIP 时，按该 ZIP 哈希复核后将相应成员放入表中路径，再运行下面的本地核验即可离线复用。若只有三个原中间场，则原脚本可按 `--angular 127 --radial 24 --order 8` 接合帽基，其输出仍须满足上述成员哈希。详细命令及底层优化种子出处见[生产链](geometry.md#原场的生产与离线恢复)。

```bash
python scripts/recover_inputs.py --cache "$Q151_CACHE"
```

## 最小稀疏检出

固定原文列出稀疏检出的14个几何模块，工件下载使用 `resume_a1252693/recover_artifacts.py`。[稀疏检出的模块和路径，L24–35][原页]

## 既有只控方位见证

H150、0.6 mm 的原方位见证在近赤道积分纬圈读取二次谐波。它固定正弦分量、约束余弦分量非负，并允许瓣幅降低。45°的两空间余弦瓣幅为0.0766864563和0.0638356183 mm，55°均到达数值零幅。[原场身份、积分层级和能量，L37–48][原页]

[主报告](../REPORT.md) · [各量收敛与适用范围](global_4f20805d/GAPS.md)

[原页]: https://github.com/Rogerhu12/math-research-public/blob/0a15dedccb64e2251e3f653d28538525c608ab6d/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/SOURCE_RECOVERY_4f20805d.md
