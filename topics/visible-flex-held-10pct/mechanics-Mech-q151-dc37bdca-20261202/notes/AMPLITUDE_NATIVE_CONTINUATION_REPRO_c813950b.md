# 原生续算、局部加密和不可变图表的复现

本说明对应 `Mech-q151-c813950b-20261202`。只补充工程复现步骤，不修改已经接受的规定族、材料和几何。每个运行的完成状态及物理验收以其实际小回执为准；启动请求、软件检查、同场重积分均不能替代新空间的平衡和相邻收敛。

## 1. 已保存的父场与唯一后继

| 用途 | 实际运行 | 数值源码或冻结来源 | 父场与状态 |
|---|---|---|---|
| L48零幅单场 | 46973500651 | 数学入口 `b12c86175c1abcac29da3103269ece02bc61310f`；修复封装 `0ab4425a2fcc0d7e9489e94eb380d4f6b076b1a1` | 原L24场 `88ef75de37ce12d4b6825600922c4a4d1fc48b0040088f868a8835834182cd98`；得到9070维场 `ba21b59412de4077ad2a9f282625347316578a2225bec5278262a0b24e30ec50` |
| 赤道附近16段二分 | 47002812056 | `2a093644f4ee7405dd53f76e1345aa0a66ceddf7`；请求提交 `2d5d80fcb432abc105be6acd59d3cd055f055bd7` | 上一行的真实L48场；先在共同积分网上重放，再精确插入结点到12142维空间 |
| 原8条临界厚度搜索的前3条续算 | 46997330822 | 数值 `afad9d25816e1c064f73c6166780c1a23c99e35b`；请求 `d2ec5664f2f7098690efbcc4b11d5681698bc415` | 30°粗/细、45°粗；由实际终止工件恢复 |
| 原60°两级续算 | 47001639212 | 同一 `afad9d…`；请求 `2a093644f4ee7405dd53f76e1345aa0a66ceddf7` | 终止清单02中的实际父截面与正厚度窗口 |
| 原45°细及90°两级续算 | 47002812090 | 同一 `afad9d…`；请求 `2d5d80fcb432abc105be6acd59d3cd055f055bd7` | 终止清单03中的实际父截面与正厚度窗口 |
| H150/.6粗级方位续段 | 47008393513 | `b81f247f780c77423bb5ffa0db5eeb1290f90143`；唯一活动请求提交 `320e2a72ca511e84e40a4937e6781a2ad090e92e` | 原46948623547的8个接受态，不从固定幅路径另选起点 |

原8个折叠工件合计187个截面及24个种子状态，实际211个系数文件均在恢复核验中逐个检查。三个小回执为 `results/amplitude_c813950b/terminal_fold_recovery_01_c813950b.json`、`02`、`03`，相应参数为 `parameters/amplitude_fold_recovery_terminal_01_c813950b.json`、`02`、`03`。这些数字记录恢复范围，不表示211个场已通过新源码的驻点门，更不表示已有临界厚度收敛。

## 2. 共同积分网格上的局部空间加密

在独立的复现克隆中取得冻结提交后执行以下命令。不要在多人共享的工作树上运行改变浅边界的 `fetch --depth`；若使用浅克隆，在专用副本内取得所需提交。GitHub认证与依赖按 [REPRODUCE第1—2节](../REPRODUCE.md) 设置，令牌不写入参数、脚本或仓库。

```bash
Q151_TASK=topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
Q151_SOURCE=2a093644f4ee7405dd53f76e1345aa0a66ceddf7
Q151_WORK=/tmp/q151-local16-reproduce
Q151_DONOR="$Q151_TASK/results/amplitude_c813950b/runs/46938303361/H150-h060-P-F24-L12x16-S32-a30-native-recovery/oneoff_native_cap_parameters_c813950b_parameters.json"
mkdir -p "$Q151_WORK/frozen" "$Q151_WORK/out" "$Q151_WORK/states" "$Q151_WORK/work"
git archive "$Q151_SOURCE" "$Q151_TASK/scripts" "$Q151_TASK/parameters" "$Q151_TASK/requirements.txt" "$Q151_DONOR" topics/visible-flex-held-10pct/scripts | tar -x -C "$Q151_WORK/frozen"
Q151_FROZEN="$Q151_WORK/frozen/$Q151_TASK"
gh api repos/Rogerhu12/math-research-public/actions/artifacts/15666035590/zip > "$Q151_WORK/source.zip"
printf '%s  %s\n' 1a03daf4f1ea7ef16d7045da2db2ad96a6d7ba9228967d15960e0871461f4fe1 "$Q151_WORK/source.zip" | sha256sum --check
python -m pip install -r "$Q151_FROZEN/requirements.txt"
python "$Q151_FROZEN/scripts/recover_inputs.py" --cache "$Q151_WORK/cache" --archived-basis
python "$Q151_FROZEN/scripts/run_meridian_local16_c813950b.py" \
  --parameters "$Q151_FROZEN/parameters/amplitude_meridian_local16_c813950b.json" \
  --artifact "$Q151_WORK/source.zip" --cache "$Q151_WORK/cache" \
  --out "$Q151_WORK/out" --states "$Q151_WORK/states" --work "$Q151_WORK/work" \
  --local-run-id local-q151-local16-reproduce --frozen-commit "$Q151_SOURCE"
```

本地运行有独立编号，不伪造 `GITHUB_RUN_ID`。已有未完输出时，仅在原源码、参数、父场、积分坐标和同一本地运行号均相同时加 `--resume`；入口逐项拒绝不相容的续算。官方工件失效时应依原生成脚本重建，并登记实际新父场及哈希，不能给新数组套原哈希。

算法保持周向64单元，只二分原经向48段中的16—31段。Boehm结点插入保持原解析极帽支撑及F24族场，先核位置、两组一阶和三组二阶材料jet、刚体规范、双谐波及能量；不是再次位置拟合。两级均用共同N96正权分段，分别执行G4、G6校正和真Hessian惯性，分别保存原生自然态H范数与紧凑预条件范数，再核512/1024峰网。任何尚未执行的门保持未决。

数学源码、原20参数、14份上游几何模块及输入哈希随运行冻结；不能把动态主分支的同名文件当作原生产源码。完整自动化命令见 [局部加密工作流归档](../workflows/mechanics-q151-meridian-local16-checkpoint-c813950b.yml)。已有L48值直接复用；只有新增空间与必要的独立积分才求解。

## 3. 折叠截面的真实恢复与临界点门

三个实际工作流归档分别为 `workflows/mechanics-q151-recovered-fold-checkpoint-c813950b.yml`、`checkpoint02`、`checkpoint03`。数学源码均为 `afad9d…`，但02、03的终止清单及ZIP核验入口在各自请求提交中；复现时须同时取请求版本的参数，不可假定全部清单已存在于较早的数学提交。

严格按工作流顺序：核官方ZIP全文件哈希；用 `check_terminal_fold_zip_tables_c813950b.py` 核终止截面表和种子表；用 `restore_historical_fold_sections_c813950b.py` 逐个恢复原系数；最后用 `amplitude_exact_axes_bridge_c813950b.py` 重建并逐轴核对真正的正权积分坐标。各参数、原任务号、父状态SHA与正厚度搜索窗口从对应清单读取，不手填估计值。完成这些门后，内部数值命令为：

```bash
python "$Q151_FROZEN/scripts/run_radial_fold_c813950b.py" \
  --alpha "$Q151_ALPHA" --level "$Q151_LEVEL" \
  --cache "$Q151_CACHE" --states "$Q151_STATES" --out "$Q151_OUT" \
  --resume "$Q151_RECOVERED" --restart-section-sha256 "$Q151_PARENT_SHA" \
  --restart-manifest "$Q151_TERMINAL_MANIFEST" --native-jacobian --minutes 270
```

上面是已通过外层身份门后的内部调用，不是跳过积分轴检查的替代入口。新截面必须同时满足紧凑与原生H0对偶范数门；临界区域阈值按 `2e-6 min(1,(h/h_ref)^(3/2))` 收紧。每个中心、根、连接段及半步Jacobian检查使用同一规则。外层残差用消元后真实径向反力和切线，并扣除厚度相关内层规范坐标的导数；不能靠 `h→0` 时所有力变小制造假根。

径向刚度接近零、但反力仍非零的截面不是折叠点。即使两者都小，还须有同一厚度上的谷与相邻峰、与高幅支路的实际连接、完整约束切线谱、厚度两侧括区以及相邻空间/积分/差分步长核对。返回的临界厚度只在全部适用门通过后才可进入REPORT的工程结论。

## 4. 方位续段、封包与图表

原H150/.6粗首段46948623547的工件15668627884为109150 B，ZIP SHA256为 `bd5c7e5b8cc2697b84f8df7d6b47128645ec6f49077b4ff1f86d095b5fa69152`。密封清单SHA为 `18ba400b0777b8105a5930990e279ebed77c3d2c734bf214c0f3c4419f98abbf`，覆盖24个成员和8个真正接受态。原包内较早的小表只有7行；结束发布器在核完封包后于临时目录派生8行小表，既不改原包，也不把四个失败试探角列为接受态。

原细首段46949320372也已真正封存：工件15673613636，283519 B，ZIP SHA256 `f23d8164e4070139df8715e2d2c069aa6b950e664571b5197713f57623320127`；密封清单SHA `714433ca7967f31387dff253df7cea21679559bdc0e5e36e9fe45064202f55a7`。其8个接受态及24个密封成员由原发布器检查，续段还会再次检查原始包、旧链、九轴和H0身份。粗细首段均到45.46875°，不代表已走完去程与返程。

`b81f247f780c77423bb5ffa0db5eeb1290f90143` 允许显式的源码时期迁移：保留旧数值字段及原始来源，登记新时期；刷新方位切线并启用严格零幅别名。只有已验前态在整段角区间上满足单边互补和切线稳定条件时才复用同一场。粗级专名参数为 `parameters/amplitude_native_cycle_H150h060_L12_from_46948623547_b81_migration_c813950b.json` 和配套 `request`；迁移SHA为 `674c3cb374e084e246ca803c54abe505a9c258cd86804ef1af0c8b80a0747f78`。专名参数存在不触发运行，只有一次更新活动请求产生唯一后继；后续每段编号从真实push事件读取。

两张已生成PNG位于 `results/amplitude_c813950b/snapshot_20261202T2355Z/`。准确再生须冻结绘图源码 `2cd2a4688909b7be04a9e60ba7fb806ff87b35d1` 和数据提交 `7adf174b51663279a26d59e76d51b4996bb598ba`。从源码提交取 `scripts/amplitude_curve_snapshot_c813950b.py`、`amplitude_collect.py`、`amplitude_plots.py` 及当时的 `SOURCE_MANIFEST.json`、`results/engineering_summary.json`；从数据提交取请求列出的14份固定幅回执、12份原生串行回执，以及每份固定幅回执同目录的 `run.json`。参数 `parameters/amplitude_curve_snapshot_20261202T2355Z_c813950b.json` 的SHA256为 `907dc1ded0eafcf5185f0807b9279a6e20368712fa73720de53bbb45eb864d3d`。

```bash
python scripts/amplitude_curve_snapshot_c813950b.py \
  --request parameters/amplitude_curve_snapshot_20261202T2355Z_c813950b.json \
  --out /tmp/q151-frozen-curves
```

在包含上述冻结工程结构的专用副本中执行，输出目录应为空。动态主分支上的运行回执会继续增加；直接把它们交给旧请求会正确触发哈希拒收。原包是182个固定幅点和46个原生前缀点，虚线保留未通过空间与角步门的状态，没有完整循环或临界厚度图的验收含义。

膜应变RMS的只读上下界另见 [数学与有限源误差](AMPLITUDE_METRIC_RMS_c813950b.md) 及 `scripts/amplitude_metric_rms_c813950b.py`。固定场的h与h³系数、有限正权积分下的应变界、松弛后的物理收敛是三个分别记录的量，不相互替代。大数组仅在工件中保存；本目录提交生成脚本、小表、图及完整哈希，不提交数组或PDF。
