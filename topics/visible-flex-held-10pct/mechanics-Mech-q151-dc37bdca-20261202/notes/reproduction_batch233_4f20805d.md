# 第233批：219个真实手持控制与六个半幅材料空间核对

会话：`Mech-q151-4f20805d-20261202`。本批延用原几何、PA12参数、几何非线性线弹性Koiter壳及相邻两级2%门槛。Q0—Q4仍在接续，Q5既有措辞和数值不变。本批三个接收器只核已完成原结果；不重新求原平衡。正在执行的各条握持与定幅路径保持各自原场前驱。

## 1. 真实首圈载荷

[十个原档的49个新增控制](../results/source_receipts/ten_original_grip_prefixes_add_49_measured_load_controls_4f20805d.json)来自实际run `47588027423`、job `145887628771`，原结果提交 `db84e2722ac3ebedd619fa4d139c866ab259e297`。ZIP `15961983541`，22,884字节，SHA-256 `79e2382b63991f63adc3ba63c886a68a69c133ff095f4501cc1fac048bb1032b`。逐份核对前驱、场、梯度、材料归属与原始数值类型；49=11+5+3+2+7+5+3+6+4+3。原151点变200，但不得与后来159点起表重复计数。

[219点聚合](../results/source_receipts/sixteen_grip_load_bounds_with_actual_219_controls_4f20805d.json)从原159点表出发，加入49个旧档实际节点、已接收的两条软指分支8点和.4 mm固定／自由3点：159+49+8+3=219。16种握持中完整细空间往返仍为0/16。各支路都从自身自然A开始，独立定角场与松手场不计入首圈序列。

| 已记录最大绝对量 | 数值 | 实际工况与节点 |
|---|---:|---|
| 每侧手指开口力 | 21.39242159875926 N | H150/.8 mm，固定指距、两极同步，去75° |
| 上极驱动力矩 | 0.49637078706804344 N·m | H150/.8 mm，固定指距、下极自由，去55° |
| 下极驱动力矩 | 0.24430206202503957 N·m | H150/.8 mm，固定指距、两极同步，去60° |
| 上下极合力矩 | 0.5181335195210793 N·m | H150/.8 mm，固定指距、两极同步，去60° |

这些值都是整圈相应峰值的下界；不同列的峰值不必同点。表中力矩为源文件的有符号数取绝对值后比较，源收据保留首次取峰的角度、索引和场哈希。不能据此给出反复把玩的完整结论。原151点PNG继续标为历史快照，本批新图只读219点表。

在工程目录运行原接收器；每个清单绑定原提交、完整短文件的字节数和SHA-256：

```sh
node scripts/receive_ten_actual_grip_load_extensions_4f20805d.mjs parameters/ten_original_grip_prefixes_add_49_measured_load_controls_4f20805d.json /tmp/q151-grip49.json
node scripts/receive_sixteen_grip_load_bounds_with_actual_219_controls_4f20805d.mjs . parameters/sixteen_grip_load_bounds_with_actual_219_controls_4f20805d.json /tmp/q151-grip219.json
```

若本地缺某项历史输入，按对应参数的 `publication` 或 `ref` 恢复其原路径。第一个接收器自带原提交回退；第二个先按四项来源准备文件。它们在本批核验中分别读取15份原短件138,907字节和4份原短件130,095字节，执行原函数后输出与已保存收据逐字相同。输出分别63,235与44,072字节，SHA-256为 `30d06dde3028abb864d50db42032e21809231c2a7b415c479e578351708124a1` 和 `ab591d3baf9cf860ad53cb1a21756d123f71e5e08669c5d0fc1a55f842b1fa4a`。

## 2. 六个半幅截面的相邻材料空间

[六截面正式收据](../results/source_receipts/H010_five_and_H060_zero_degree_full_fixed_half_material_midpoints_4f20805d.json)包含H150/.1 mm的0、30、45、60、90°，及H150/.6 mm的0°。瓣幅均为4.48871110297445 mm附近。允许空间从3009增加36个材料方向至3045系数；固定瓣幅和方位并仅去整体刚体运动后，3037个允许方向均已检查驻定。六个原场全部直接复用，修正迭代为零。

.1 mm五角的G5相邻空间60/60项与两源60/60项均过2%；.6 mm零角的G5相邻12/12与两源12/12均过。逐量保留总能、拉伸能、弯曲能、C/S、约束反力、力矩、中面和两表面应变。既有2985→3009一级曾超门的数据保留；这里只提升六个已实测截面的验收状态，不代替整条E(C)或全方位往返的材料空间收敛。

.6 mm零角此前自然态参考算子的整体相对偏差为5.7081484704313e-8。仅重做自身所需的2970×36自然态体部行后，变为2.0125730838461287e-12，低于原2e-8门槛。当前原场的328个G3和556个G5材料块全部沿用。由其他厚度插值得到的参考偏差3.0443510867025744e-8只作诊断，并未替换当前壳的参考算子。

| 工况 | 实际run / job | 原结果提交 | 原ZIP / 字节 / SHA-256 |
|---|---|---|---|
| H150/.1 mm五角 | 47565662588 / 145816782352 | `3955f26c8ee88e543f70eac9738db1ffdb1f33ed` | 15961589755 / 216901225 / `498478e389e2bab9388ae868bbb5129838b590bb818f42df14b9a607e445a8c2` |
| H150/.6 mm零角 | 47584571911 / 145876525844 | `cea1fb8c82d8a35aff9302d24620c7348f74b3bb` | 15962137474 / 215820711 / `8095a7be412f88eceb5c38f91cc1beb33e2516150bffbfa80e7fd348c1591369` |

本批按20份原短件200,540字节执行原接收函数，结果与38,307字节正式JSON逐字一致，SHA-256 `ae5d62eeb2ad7bdbed2bd169cf43b9260ad6bcb19e9c3cbdb795f2834b6ebaee`。未读取130,125字节总表；五角文件是原运行独立生成的每角输出。大数组仍仅在已签ZIP及生成脚本中，未提交到Git。

```sh
node scripts/receive_H010_five_and_H060_zero_degree_full_fixed_half_material_midpoints_4f20805d.mjs . > /tmp/q151-six-half-materials.json
```

## 3. 两条实际手持接续与两个非数值作业

| 稳定作业参数 | 用途 |
|---|---|
| [H150/.2 mm固定／自由原场接续](../parameters/contact_H020_fixed_free_222_actual_first_return_4f20805d_job.json) | 原第222批从9到14实际节点，受理至65°；从保存的70°未完成候选继续，原前驱与物理空间不变。 |
| [H150/.2 mm软指／自由原档接续](../parameters/contact_H020_soft_free_222_signed_archive_to_first_return_4f20805d_job.json) | 原小文发表失败；先核已签ZIP、原10个输入节点及全部前驱，运行内确定真实末场／实际控制数，然后接续，不猜截止角。 |
| [219点图](../parameters/plot_actual_grip_load_bounds_219_4f20805d_job.json) | 根据SHA绑定的219点数表画各厚度／握法截止角、每指开口力和合力矩；不作数值积分。 |
| [原Git blob传输探针](../parameters/probe_registered_git_blob_transport_4f20805d_job.json) | 在空隔离对象库中尝试取得8个已经登记的公共短文本blob，逐项核字节、Git对象名和SHA-256；不改既有恢复流程。 |

总请求 `parameters/extension_jobs_4f20805d.json` 仅表示本批四项调度；稳定作业参数保存各自argv。作业运行后以其实际 `run.json` 和工件元数据为准，不把发起当完成。运输探针在runner内读取现有396,295字节登记表，根侧仅查目录元数据；原表Git blob为 `98b756ad8dcf83bcfbc82c1e01bd96a769a3a25f`。当前启动阶段仍完整恢复既有来源。只有探针实际支持直接取已登记对象后，才考虑兼容原回退的提速实现。

```sh
python scripts/plot_actual_grip_load_bounds_219_4f20805d.py --registration parameters/plot_actual_grip_load_bounds_219_4f20805d.json --sha256 67de3bc099dfd29866d9031e576d799da7ba8febded19a68c5e4bc9d6725cee5 --out /tmp/q151-grip219-figure
python scripts/probe_registered_git_blob_transport_4f20805d.py --registration parameters/probe_registered_git_blob_transport_4f20805d.json --sha256 a47b8f8d193ec08a2756f71595ecb023cac838bea598ef02ebea0e7ffde0da94 --grid-dir /tmp/q151-transport --out /tmp/q151-transport-result
```

两条手持都沿用本壳639个物理系数、633个允许壳方向，软指另有2个弹簧坐标。原第222批结束前的数值超时及输出发布故障分别按已签工件恢复；未受理候选不计入219点正式载荷表。旧搜索矩阵只用于求解预条件，每个新受理控制仍检查本场独立材料源。已存当前原梯度与选定矩阵直接复用。

- 固定／自由：原run47565662588/job145816782386，原发布 `da6b7c9f1d295cb4c49fbffe107ac292d9e71534`；ZIP15962677593，405537字节，SHA-256 `b3ffb78b1e48048e4994b0d7f76ba55565dbe198eb53e3194fb138ddfcbdce56`。原指针SHA-256 `b93645cedc2d22de3f164f64c7935e6225a04ba0cc246f83549ea6c53c7b62fd`。
- 软指／自由：原run47565662588/job145816782400；ZIP15963165516，473481字节，SHA-256 `bf87c85b1320deef63c1eaacf3bf78f12f943db1f49f0441500d9f5b43dde375`。原档读取器检查原10个输入的summary/detail/x/d/parent，再按原JSON类型写出新恢复参数。

各接续命令完整保存在表中稳定作业JSON，与当批总请求逐项一致。

## 4. 规则、原件与复用

R47为run47435091859的第47次规则任务，实际job145894644768。公开仓库和私有仓库分别在2026-12-06 00:55:59.433544、00:56:04.840678 UTC完成真实pull；距前次1855.315861、1855.755281秒。根README均未变，公开课题README未变。R47原结果、实际manifest及官方ZIP元数据已互核。该任务只读私有仓库，未输出私有文件内容。

本批保持REPORT第11节以前、11.7整节及20个原图链接逐字不变。更新219点汇总、六个半幅的实际验收范围，并记录尚缺的全程与临界厚度收敛。终端在01:01:19 UTC重试仍不可用；继续通过已授权的远端计算与常规非强制提交接续。R48由唯一规则任务持有者继续安排；新写入不覆盖并行结果。

[完整输入、脚本、参数、校验和与本批作用域](../results/source_receipts/public_batch_233_sources_4f20805d.json) · [待完成量](global_4f20805d/GAPS.md)
