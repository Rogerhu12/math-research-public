# q151 工程分析复现说明

## 完整历史与当前来源

[截至440的完整命令、失败与恢复说明](https://github.com/Rogerhu12/math-research-public/blob/18f73cfe9148072916eadae6cfd4f37a2f58b614/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)，19908 B，SHA-256 `6e6144b978d56d693db26d764f4896c8be637f8e42fe1762e45664df88654907`。旧命令及更早固定版本索引均保留于该版本。复现某个已发表结果时，先从其 `run.json` 取实际 `source_sha`、程序和参数SHA，检出该提交；本页的441作业只用于本批登记的真实断点。

[报告](REPORT.md) · [当前精度与剩余检查](notes/global_4f20805d/GAPS.md) · [运行记录](RUN_LOG.md) · [当前作业清单](parameters/extension_jobs_4f20805d.json)

## 检出和恢复

以下在独立目录执行。先读公开根README全部规则和授权段；进行中至少每小时pull main，逐次核根README，有变化则读差异并依新规矩执行。工程文件均在本目录；课题README、QUEUE和研究会话文件不改。复现固定来源时可另建detached检出，保留用于规则检查的main检出。

```sh
git clone --filter=blob:none --sparse https://github.com/Rogerhu12/math-research-public.git
cd math-research-public
git sparse-checkout set topics/visible-flex-held-10pct/scripts topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
git pull --ff-only origin main
cat README.md
cd topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export Q151_CACHE=/tmp/q151-inputs Q151_OUT=/tmp/q151-mechanics-output
mkdir -p "$Q151_CACHE" "$Q151_OUT"
python scripts/recover_inputs.py --cache "$Q151_CACHE" --archived-basis
python scripts/restore_completed_optimizer_diagnostics_4f20805d.py
python scripts/restore_archived_run_manifests_4f20805d.py
```

恢复器对来源正文、已归档run清单及成员逐件核字节、SHA-256和Git blob。307–310与313的新小登记为 `results/source_receipts/archived_completed_launch_sources_307_to_310_and_313_4f20805d.json`，SHA-256 `b7e1e90ae204adfd009152bd7d8d813213f71daf2d891a8818337fcb5c1c3db1`。原正文固定在1256228ff0ef0bd5dffff5566b4d5afb287d76b3。八份较早的操作／运输目录以固定原件指针保留；同一恢复器在读取目录记录前，按嵌入的八份原件和指针大小、SHA-256、Git blob白名单恢复并重验，原目录正文及原记录校验不改。恢复步骤的输出列restored_bookkeeping_catalogs；未知内容或符号链接直接失败。禁止拿外层搬运ZIP替代登记的原物理ZIP，也不把不同试点的积分游标拼接。

## 441四项稳定入口

| 作用 | 脚本／参数 SHA-256 | 具体作业 |
| --- | --- | --- |
| H2四步后的4096材料搜索 | 3867619f6faa00c34432fa9c00d5593217248a6e8088d895fd00849830c1d6d6／4e108fd117f18510f148eb2540cd92b668f1e369a6fee93ce564871724e0ab06 | [H2作业](parameters/contact_H020_soft_free295_paired_material_work_and_measured_projected_residual_directions_4f20805d_job.json) |
| H4三十二步后的正权材料搜索 | 07b6eb000596955cbe75b01ab166043334eeaad6378658a3aa90cf79e369fdb0／01df70e5ef832e9cef3b3a18b5038da5ccd36ea1b50b85499125a2fe02b1e99d | [H4作业](parameters/contact_H040_fixed_free75_positive_steps_from_measured_projected_residual_secants_4f20805d_job.json) |
| H8十三步后的正权材料搜索 | 同上／08900b6e63cc7f8a3ed5ba2dc6d421dce65ae41d6fe83e1b340df04e4430f2c1 | [H8作业](parameters/contact_H080_fixed_free50_positive_steps_from_measured_projected_residual_secants_4f20805d_job.json) |
| 411两个原始邻角档的纯读取 | 55e67135a81a932f789f2d9945abf26c97d336ce301909d64051d0b6ff639b01／3f756f760f126bf2553c9c2444a4c7d9f7a75bf184bbf7226af814b137d38b07 | [邻角作业](parameters/read_H080_soft_free_two_local_neighbour_fields_after_the_411_continuations_4f20805d_job.json) |

所有CLI参数以各job JSON为准，包含脚本、参数路径、参数SHA和270分钟墙钟等原设置。每个独立作业使用独立out/grid目录；原档恢复由签名参数控制。以下从工程目录执行一个具体作业，其余仅替换job_path：

```sh
job_path=parameters/contact_H020_soft_free295_paired_material_work_and_measured_projected_residual_directions_4f20805d_job.json
python - "$job_path" <<'PY'
import json, os, subprocess, sys
from pathlib import Path
task = Path.cwd().resolve()
job = json.loads(Path(sys.argv[1]).read_text())
out = Path(os.environ["Q151_OUT"]).resolve() / job["name"]
grid = out / "grid"
out.mkdir(parents=True, exist_ok=True)
grid.mkdir(parents=True, exist_ok=True)
paths = dict(task=str(task), cache=str(Path(os.environ["Q151_CACHE"]).resolve()), grid=str(grid), out=str(out))
args = [value.format(**paths) for value in job["args"]]
subprocess.run([sys.executable, str(task / "scripts" / job["script"]), *args], check=True)
PY
```

## 必须保留的恢复身份与验收

H2参数的measured绑定440接收的438原JSON，paired_archive=null；400经该原JSON取得395物理ZIP，并先完成i4两短步192/2218的原搜索。paired_archive只可用于以后真正由400自身生成且带对应来源标记的档案。H4/H8的407参数measured同样固定绑定438，archive固定绑定395；以后同适配器接续只改continued_archive，不能把measured替换为另一回执而改变原来源标记。

407先恢复当前direction和trial，不重标32／13行历史；后续选向才由两端同规则实测projected_total构成割线。395恢复范围含accepted_material_field.npz、material_fields及held_material_search中的登记JSON/NPZ。最新物理ZIP若已有独立源或面网，先直接提取并核验这些成员；不可假定再次续跑会自动回拷全部顶层面网。

纯读先确认真实run/job/source、ZIP与成员SHA、最新受理x/d、历史前缀、方向、试点与游标。主残差门2×10⁻⁵；独立积分源、公共表面网及相邻空间各用原2%相对差，零分母列绝对差。只通过其中一项就只报告这一项。411的265°是局部卸载，270°已接受母场不重算。

## 已完成结果的使用

604个高阶受控点的16握法载荷图已在435生成并逐项核对；本批不重画。750条幅值数据、六规格只控方位往返、临界厚度及30°M15／90°M17同厚净垒，按REPORT中的原结果和来源使用。大数组不提交，保存生成程序与原档／成员哈希；不把有限精度的驻点、峰值或无分辨能垒写成证明。

### 6.1 自然 A 的初始释放与实际候选加密

原命令见[固定完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/18f73cfe9148072916eadae6cfd4f37a2f58b614/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#61-自然-a-的初始释放与实际候选加密)，其历史索引保留K8候选和K24/K32实际候选加密。

### 6.2 自由自然 B 的候选与加密

原命令见[固定完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/18f73cfe9148072916eadae6cfd4f37a2f58b614/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#62-自由自然-b-的候选与加密)。

### 10.5 跨运行器的实际积分坐标与续段身份

原身份核对及更早命令见[固定完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/18f73cfe9148072916eadae6cfd4f37a2f58b614/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#105-跨运行器的实际积分坐标与续段身份)。

## 规则拉取记录

[R132原始规则回执](results/runs/47761635857/extension-29-rules-refresh/output/rules.json)记公开／私有仓库的实际只读稀疏检出、pull时间和三份README blob。2026-12-07 22:38 UTC两仓完成，均未变。自动计算工作流只写本工程目录，令牌不写入文件或提交。
