# 径向积分的真实驻点修正与独立检查

会话：Mech-q151-4f20805d-20261202。本页是未完成空间收敛的数值工程记录。

## 已实际执行的均匀积分修正

原H150/0.6 mm、90°、固定满瓣幅K17场来自run46931697963，源码fa0a95e4e175de96e00964c071820d20b799863f。官方artifact15645460880的SHA256为a1704038d86d6c12ca43a6015be14c9a4c9067b213649c2ee747db97ab418aac。原576系数、材料环、体架和白化矩阵保持；没有重新定义幅值或逐点支撑。

六项场及导数在两侧肩/帽160个同材料点的最大绝对传递差9.95e-14；原能量、幅值、体架同时复现。原系数哈希57df18c098ee30b2013e31bc0860f21a3babd7bcecd58ae25cec353a4da1ef8c。真实96×128纠正后新系数哈希e02cfdbc97752c3cdc62802c5a5ebc9ef2f46ab3fe174c2fa4fe53dbc4d3cf64，L2系数步长0.0168855，一次全步下降。

| 量 | 96×128纠正后 | 同一新场192×128独立读取 |
|---|---:|---:|
| 总能/J | 0.166957214933 | 0.166905828662 |
| 原坐标投影余力无穷范数 | 7.15060969e-7 | 0.002100353294 |
| 驻点门2e-5 | 通过 | 未通过 |

细级分母下总能差0.03078758%，三项能量及三项积分节点应变最大差0.1248593%；这些量通过2%不替代驻点。纠正后的幅值误差3.55e-15 mm，两步长能量导数校验误差1.90e-10。旧48×128读取新场余力约0.00804478，说明新场确实在不同积分上重新驻定，不能同时把旧、新积分都称为充分。

原v1脚本和实际13KB输出保持原字节；v2只读后处理用细级绝对值为分母，保留旧对称分母为辅助。输入哈希、实际父场与新场在以下文件：

- `results/free_shell_H060_K17_full90_uniform_radial_4f20805d.json`
- `results/free_shell_H060_K17_full90_uniform_fine_denominator_4f20805d.json`
- `scripts/amplitude_radial_equilibrium_4f20805d.py`
- `scripts/amplitude_radial_refine_4f20805d.py`

复现真实修正：

```bash
python scripts/amplitude_radial_equilibrium_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT" --uniform-pilot --case full90 --max-steps 14
python scripts/amplitude_radial_refine_4f20805d.py --postprocess "$Q151_OUT/radial_equilibrium.json" --out "$Q151_OUT/fine_denominator.json"
```

## 源肩分片的下一组必要纠正

保留源肩855个多项式跨度、材料转换点及整个帽，主积分每段Gauss3/周向128/帽16片，独立读取Gauss5/周向128/帽32片。主求解只使用前者，后者不参与修正。固定90°满幅、固定90°零幅及只控30°方位低幅谷采用各自已保存真实父场，控制与原PathSolver类文本逐字核对。

`parameters/free_shell_H060_K17_radial_source2_4f20805d.json`仅派zero90和well30两项云计算。full90由本地`--stream`逐块计算，避免约2GB常驻缓存且不派重复云任务。每次已完成更新保存NPZ和小JSON检查点；NPZ不入Git。源分片结果未返回前不增加径向通过数；即使将来径向门通过，位移空间、完整新Hessian惯性、专用峰值搜索和完整路径仍须分别核对。
