# 用已独立重算的前代续算 D150/45°

在原工程目录内，`--previous-directory` 用于展开后仍与官方工件成员 SHA 完全一致的目录。若在本机独立从原几何、参数及此前的真实场求得前代，使用 `--regenerated-directory`。它读取该前代目录中的 NPZ、相邻级汇总、同级原生结果、同级和上一级 G4。若上一级 G4 在另外的本地目录，以 `--regenerated-coarse-g4` 指明。两个来源模式互斥，输出需与前代分目录。以下从本地 K144 续算到 K160。

```sh
python scripts/continue_d45_faces.py \
  --cache "$Q151_CACHE" \
  --out "$Q151_OUT/d45-local-K160" \
  --previous-run parameters/d45_continuations/K144_to_K160.json \
  --regenerated-directory "$Q151_OUT/d45-local-K144" \
  --regenerated-coarse-g4 "$Q151_OUT/d45-local-K128/D150-K128-G4.json" \
  --K 160
```

入口核对连续级别、前代的 K/M 及积分网格、NPZ 系数形状/相位、原始几何给出的 D150 比例与两份 G4 和 NPZ、冻结厚度与 G4 网格、固定角前支路、余力与驻点报告、能量/力矩/极值与同级 G4 和 native 两份回执的对应关系。两级 G4 必须使用相同设置。已有本地生成者的 run.json 时也检查其中声明的哈希。所用 NPZ、两份 G4、原生结果和相邻汇总的实际 SHA-256 写入 `D150-local-predecessor.json`；此文件声明本地来源，不赋予官方 Actions 身份。驻点依据本地求解器已保存的余力，未为核对重复运行已完成的前代求解。新的层级共用原求解器、每面收敛门和独立 G4 入口。

一次入口测试从真实 K144 NPZ 取出原数组，以无压缩 NPZ 重封装，状态 SHA 因而从 863b83d0… 变为 a9eb4478…，数值数组逐项相同。在截住 K160 优化调用之前，本地模式通过全部检查，并将新 SHA 记入独立来源回执。另一次仅改本地原生报告的余力，使它与同级汇总不一致，程序在优化前拒绝。另将 NPZ 与粗细两份 G4 的比例都改为 H150 的 1.0，它们内部相符，但与原几何独立给出的 D150 比例 0.8268001397201997 不符，程序同样拒绝。可运行 scripts/check_regenerated_d45_input.py 重建三例的小回执。此测试验证输入识别及语义检查，没有独立重算 K144 力学场。
