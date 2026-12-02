# H150/45°受控支路的实际前代

所有相邻级均使用c=1的原H150壳、0.6 mm和全瓣幅双约束。每级的 `HeldPath` 依据当前网格取最近的赤道材料环。固定原胞G4、256个方位点。每一级检验两状态投影余力 $2\times10^{-5}$、原生总能/相位矩及G4总能1%、全域原有有符号极值/VM 2%，以及每物理面全域/夹圈的最大绝对主应变和VM八项2%；十二个逐面有符号量/VM均留作诊断。

**正式工件。** 从两项只读G4作业各自的run.json与提交的综合comparison.json构造参数。在工程目录执行：

```sh
python scripts/make_h150_45_request.py --coarse-receipt "$READBACK/H15045-K80/run.json" --fine-receipt "$READBACK/H15045-K96/run.json" --comparison results/h150_45_replay/comparison.json --out parameters/run_request_h150_45.json
python scripts/continue_h150_45.py --cache "$Q151_CACHE" --out "$Q151_OUT/H150-45-K112" --K 112 --request parameters/run_request_h150_45.json --check-only
python scripts/continue_h150_45.py --cache "$Q151_CACHE" --out "$Q151_OUT/H150-45-K112" --K 112 --request parameters/run_request_h150_45.json
```

正式参数记录K80/K96读场运行号、源码、两份能量/应变源文件和原生控制来源文件及综合判定的SHA-256。K96温启动取原运行46743470285的实际45° NPZ。K80/K96若已经通过，参数生成器不生成新请求。

**重新计算的本地状态。** 先按 REPRODUCE 的 `local_replay.py h-polish --K 80/96` 分别生成两级H150输出，然后用下面的入口在这些真实状态上补算45°G4；不改变其位移系数。输出记录实际本地状态与原生报告哈希，以及同一标准的完整相邻判定，不登记历史Actions运行身份。前一命令加 `--check-only` 仅检查真实状态、原生控制和哈希。

```sh
python scripts/prepare_local_h150_45.py --cache "$Q151_CACHE" --coarse-polish "$Q151_OUT/held-polish-K80" --fine-polish "$Q151_OUT/held-polish-K96" --out "$Q151_OUT/H150-45-local-baseline"
python scripts/continue_h150_45.py --cache "$Q151_CACHE" --out "$Q151_OUT/H150-45-K112" --K 112 --previous-directory "$Q151_OUT/H150-45-local-baseline"
```

若有实际完成且驻点合格的K112，之后仅在相邻判定未通过时接续真实K112；后续每次K增加16，输出目录分别指定。完整云端工作流按此条件推进。

```sh
python scripts/continue_h150_45.py --cache "$Q151_CACHE" --out "$Q151_OUT/H150-45-K128" --K 128 --previous-directory "$Q151_OUT/H150-45-K112"
```
