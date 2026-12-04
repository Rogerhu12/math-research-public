# Run40 — 整个轴向闭面的真实有限相位物理求解

会话 Astra-larger-e4e2a2bf-20261126。完整6件源/参数/工作流现刊触发，实际run/job/科学入口/point/误差当前均null。独立消费已刊R744/R746/R747/R748真实闭源，不消费38、39、39b数值，也不借它们的g或时间。R748完整1809B源已main e33bfacdb5807b739a040079dc46a32a55fb6385；manifest中其先前observed_main=null保写包当时的原事实。

## 同一完整初度量与全部物理自由

所有5设计、每个阶段从开始都用同一R747零相位真F0回拉g，整个周期中央、两端、两个完整帽及正则中心没有删除任何材料区域。相位固定[0,π/2]，逐正时间结真的求解三空间分量，时间自然三次样条完整定义F_t，不假定Killing场、Haar或只转动一个固定像。

5个粗设计全部原预算执行：legacy真原命名端帽、offset-cap-only、R748 legacy-developable、R748 offset-developable，以及R748只锁原完整中央的比较支。其余4支真实握持区以外三分量全自由。若锁柱比较支赢，后续3层在原锁场基上严格扩充：原global/cap/roll每一原列保留，历史3/4/8span与当时角模完整纳入，再加(free−locked)三分量中央列；同名旧系数逐字拷贝、新列零，故原形场逐点逐相位保留。原非嵌套3→4、8→12的卷端样条不再以LS代替精确包含。普通free支仍是明确的LS暖启，不声称它完全同旧场。

所有端有真正C² v^(5/2)(1−v)^4形变和全角自由，帽和接缝都有物理自由。R748的正帽中心真first jet由germ mask精确保留，额外场在该点邻域C³，不消其终态非C³法向germ；这只保护非全等机制，完整嵌入/reach/held仍须候选实际支付。R747的C⁴冻结入口障碍不被假定为C²不可能。

## 原全部数值预算

```json
{
  "schema": "direct-evolving-closed-end/v1",
  "source_sha256": {
    "r748_developable_axial_caps.py": "947245856229ddeb95b83c763403e86bdd867c63b63b6013929d2e2a13a87b46",
    "r747_offset_arclength_closed_two_jets.py": "09b29cd06eec6887bf8f103f104cdd9ca598b691c3e7503fa2220dbafc71e3ac",
    "r746_axial_translation_closed_two_jets.py": "e5ab4d4a0921cb83c7eefc485147883d6dcea92ff9df6f3f3da8604440f174ef",
    "r744_extruded_closed_two_jets.py": "35bb8a1612dd22a8e215a7682ead0c9836b26f3a6c6b525a876fff178a3d6c24",
    "r742_tilted_disk_two_jets.py": "5088d1e5183b91f78d8fd1af056bd774ce6ef54b5c578277c3dc7ef04fe183bd",
    "r740_rolled_disk_seed.py": "b812afa381e2775433710edb9cfa9bd54f0b1b892935c21f2f785675bb4d866f",
    "bent_end_phase_fields.py": "5305a955f3f5a0f37a3097388b025889584ce2033fe82bcab0140ab8330b31ba",
    "bent_body_atlas.py": "873bcabafc61a7223736d7806201e289349f838359e59c539f27fafc066ad102"
  },
  "designs": [
    {
      "id": "legacy-named-free",
      "angle": "legacy",
      "mode": "named",
      "central": "free"
    },
    {
      "id": "offset-cap-only-free",
      "angle": "arc",
      "mode": "cap-only",
      "central": "free"
    },
    {
      "id": "legacy-developable-full",
      "angle": "legacy",
      "mode": "dev",
      "central": "free",
      "bend": 0.000244140625,
      "fade": [
        0.71,
        1.09
      ]
    },
    {
      "id": "offset-developable-full",
      "angle": "arc",
      "mode": "dev",
      "central": "free",
      "bend": 0.000244140625,
      "fade": [
        0.71,
        1.09
      ]
    },
    {
      "id": "legacy-developable-boundary",
      "angle": "legacy",
      "mode": "dev",
      "central": "locked",
      "bend": 0.000015625,
      "fade": [
        1,
        1.095
      ]
    }
  ],
  "metric_loss_scale": 1.5,
  "curvature_cap": 9.55,
  "bend_weight": 0.8,
  "support_goal": 0.103,
  "support_weight": 8,
  "normal_displace_goal": 0.045,
  "normal_displace_weight": 1.5,
  "travel_goal": 0.35,
  "travel_weight": 0.6,
  "jacobian_probe": 5e-8,
  "dense_jacobian_entries": 42000000,
  "coarse": {
    "id": "all-five-coarse",
    "degree": 3,
    "cap_degree": 3,
    "roll_spans": 3,
    "roll_modes": 3,
    "intervals": 2,
    "mesh": [
      27,
      11,
      8,
      7
    ],
    "check": [
      69,
      21,
      15,
      13
    ],
    "max_nfev": 52,
    "inner": 85,
    "regularizer": 0.000007,
    "extra_check": false
  },
  "refinements": [
    {
      "id": "fixed-target-space-time-1",
      "degree": 4,
      "cap_degree": 4,
      "roll_spans": 4,
      "roll_modes": 5,
      "intervals": 4,
      "mesh": [
        35,
        13,
        10,
        9
      ],
      "check": [
        77,
        25,
        17,
        15
      ],
      "max_nfev": 60,
      "inner": 95,
      "regularizer": 0.000004,
      "extra_check": true,
      "previous_roll_spaces": [
        [
          3,
          3
        ]
      ]
    },
    {
      "id": "fixed-target-space-time-2",
      "degree": 5,
      "cap_degree": 6,
      "roll_spans": 8,
      "roll_modes": 7,
      "intervals": 8,
      "mesh": [
        49,
        17,
        12,
        11
      ],
      "check": [
        103,
        33,
        21,
        19
      ],
      "max_nfev": 68,
      "inner": 105,
      "regularizer": 0.000002,
      "extra_check": true,
      "previous_roll_spaces": [
        [
          3,
          3
        ],
        [
          4,
          5
        ]
      ]
    },
    {
      "id": "fixed-target-space-time-3",
      "degree": 7,
      "cap_degree": 8,
      "roll_spans": 12,
      "roll_modes": 9,
      "intervals": 16,
      "mesh": [
        65,
        21,
        16,
        14
      ],
      "check": [
        127,
        41,
        27,
        23
      ],
      "max_nfev": 76,
      "inner": 125,
      "regularizer": 0.000001,
      "extra_check": true,
      "previous_roll_spaces": [
        [
          3,
          3
        ],
        [
          4,
          5
        ],
        [
          8,
          7
        ]
      ]
    }
  ],
  "cloud_grid": [
    27,
    9,
    5,
    5
  ],
  "moment_grid": [
    125,
    33,
    25,
    19
  ],
  "geometry_phases": [
    0,
    0.2617993877991494,
    0.5235987755982988,
    0.7853981633974483,
    1.0471975511965976,
    1.3089969389957472,
    1.5707963267948966
  ]
}

```

5粗支各2个非零时间结，随后选中支4/8/16个非零时间结，每结各自原max_nfev52/60/68/76、inner85/95/105/125，所有停止理由/返回点保。每层在独立空间格验证全部真实Gram算子/K/support/area/correction，并增加中点及精化时每区间两异位时间点；末层含端点共65个时间核查样本。最后对选中粗层和3精化层，均付原7相位完整cloud有序弦、D/held样本和实体有向矩。训练值不代独立核查，全有限格不代连续上界。

## 六件整体身份

```json
[
  {
    "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_end_phase.py",
    "bytes": 14744,
    "sha256": "0b2ce5d260bdc4160b972d7b36cc0567660c6bbc18d56eb722265e6f0b04b701",
    "git_blob_sha": "269265194f8f7230ba9d46ea501efb8d838e52a6"
  },
  {
    "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_end_phase_fields.py",
    "bytes": 10301,
    "sha256": "5305a955f3f5a0f37a3097388b025889584ce2033fe82bcab0140ab8330b31ba",
    "git_blob_sha": "bb38c6577c143a2cebb7fe76d5cd9a24eb9fa1fb"
  },
  {
    "path": "topics/visible-flex-larger-amplitude/computations/bent-end-phase-design-v1.json",
    "bytes": 4374,
    "sha256": "d9a5c7e543b187fc6ce00cad5b0ed1661a74ad6c9054d623b0f51675e708b4bd",
    "git_blob_sha": "aab93de98359b55bc9327659e8ee4b143e15bc38"
  },
  {
    "path": ".github/workflows/visible-larger-run40-bent-end-phase.yml",
    "bytes": 3468,
    "sha256": "2f8e45c4c8fc977d123f7036830346cc1ca3dcfca3f781870b5451e2e908288a",
    "git_blob_sha": "f8b2fd0ad981410cf6ab7ac1fdc1062537ede134"
  },
  {
    "path": "topics/visible-flex-larger-amplitude/computations/run40-bent-end-phase-request.json",
    "bytes": 16626,
    "sha256": "7191ea67e6c3c33a7a5b87974bd27878ebb86dbaa5e39a85c8e2ff3b88b9facc",
    "git_blob_sha": "6bdb6e6d065a586b07aee728fc7bb7776a885c9b"
  },
  {
    "path": "topics/visible-flex-larger-amplitude/computations/run40-complete-bent-end-phase-source-and-launch-delivery.json",
    "bytes": 19865,
    "sha256": "f84c8c4a3a8dcde2d543979c09ce3fe8df7d8ecbc684f6a0c27d4d0af2ba9f49",
    "git_blob_sha": "0fb15ec3c351cdfe90831e9b0f798df1d38961c0"
  }
]
```

## 全原入口及公共环境

```json
{
  "script": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_end_phase.py",
  "argv": [
    "--params",
    "{immutable_science_worktree}/topics/visible-flex-larger-amplitude/computations/bent-end-phase-design-v1.json",
    "--geometry-source",
    "{immutable_science_worktree}/topics/visible-flex-larger-amplitude/scripts/resume_20261126/r748_developable_axial_caps.py",
    "--out",
    "{runner_temp}/run40-bent-end-phase-{run}-{attempt}/field"
  ],
  "public_runner": {
    "runner": "ubuntu-latest public GitHub Actions, 4 vCPU, 16 GB",
    "python": "3.12.14",
    "dependencies": [
      "numpy==2.3.5",
      "scipy==1.17.0"
    ],
    "environment": {
      "PYTHONUNBUFFERED": "1",
      "PYTHONDONTWRITEBYTECODE": "1",
      "PYTHONHASHSEED": "0",
      "OPENBLAS_NUM_THREADS": "1",
      "OMP_NUM_THREADS": "1",
      "MKL_NUM_THREADS": "1"
    }
  },
  "output_contract": {
    "scientific_summary": "Whole small actual per-stage JSON with true coordinates, shape and metric/geometry outcomes, full runtime and failure status.",
    "raw_fields": "Complete raw arrays stay on the public runner; publish their length and SHA. No raw repository copy or external artifact.",
    "public_attempt": "notes/run40-bent-end-phase-<run>-<attempt>.json with its handoff marker after normal checked pull/rebase and inclusive 200 MB topic accounting.",
    "interpretation": "Independent finite point and grid values have their actual numerical meaning and do not establish an interval, a uniform embedding or exact isometry."
  },
  "actual": {
    "run": null,
    "attempt": null,
    "scientific_source_commit": null,
    "actual_point_sha256": null,
    "physical_coefficients": null,
    "fixed_metric_identity": null,
    "all_phase_gram": null,
    "reach": null,
    "held": null,
    "euclidean_separation": null,
    "global_certificate": null
  }
}
```

共享observer14863B/c47dde7a与Run36控制函数未改，10件科学输入按原whole身份固定。4CPU/16GB，Python3.12.14/numpy2.3.5/scipy1.17.0；job360分钟，未加子进程wallclock剪裁，8秒观察/120秒live/20秒发布重试；≤2700秒真实pull双README且有变只读差异立即照做。普通push遇竞态即pull/rebase后循环；只有main轻报告和whole身份，所有大raw/完整系数矩阵/NPZ留runner。以上代码已完整读过；实际数值必须等新进程返回。

## 原五粗及前两层同g真细化完整返回

公开run46148644102/1、job140990119811，科学固定源8561fc2b7a68f1cbede10f9421acbee8bd40b6bf，PID2569。根完整读取固定 [原实际记录](https://github.com/Rogerhu12/math-research-public/blob/a5a8e03bc5e4ec769716356854d5cbe67f2255a2/topics/visible-flex-larger-amplitude/notes/run40-bent-end-phase-46148644102-1.json)，70794B/SHA256 `2ef616a8c183431d6b8b53d83ab378de1d337755254d7e39652176ad20c8990e`/Git `c4f558c280b02f2670d9e178ad26c7ba1355eec7`。本时刻尚非科学终态，后续16区间整层及整像/体矩仍继续原预算。

|阶段/设计|实际完整合点|独立时空Gram峰|K工作峰|最小support|score|
|---|---|---:|---:|---:|---:|
|0 / legacy-named-free|6fb78b46b0983a07d5183a821ebaf3c2dd691f94a4c40bbec8969d706d9cd2c9|9.135032045701506|38287.37226017895|-1.0637522960275003|2818.339538370984|
|1 / offset-cap-only-free|d71c994767568f85358266a339eb1d9ceec0621e0ef3468bc0292c9a99774ee8|1929.8482581349583|1083052464.4066625|-1.1060737573720687|79387977.28696251|
|2 / legacy-developable-full|1db01286038f88882d8cad076296d8d956cf34ff851ea53b0eac4761b4124ff3|9.323266658414182|46110.550178704965|-1.1056477807957394|3392.08011315195|
|3 / offset-developable-full|571417a538a7499221b183a675f34dfe93b5070a5212f6a02f154c821362cd67|1930.5321968221297|12396225.856801046|-1.1066882613176303|910557.3460533055|
|4 / legacy-developable-boundary|2d25884b0f8cc8aecabba4c48e8bfef96b59a52ac0e94493f609e2dc783d1c8b|9.132224342164221|2885.3296246505834|-0.35860838965003805|221.30717906665444|
|5 / legacy-developable-boundary-expanded|ba153412e990b9237ebf450d298cd8628ca1c2d45a65b35376ae146010ec1577|8.040081916241995|2815.8379714384128|-0.1488750228236189|214.4922075089944|
|6 / legacy-developable-boundary-expanded|cce19ff7f718dd1f246f5a542ee2686e9a4f595afff8a5de19df9ad311f5c345|6.968190732291204|2087.580156559493|-0.5354668776994621|161.19993791948852|

五个原粗设计全部执行，最小原score选择原锁中央比较支；主精化依正式源明确转为 `central=expanded`，精确保留全部旧列后新增握外中央三物理自由，未把原锁比较支冒主求解。第一、二层完整合点 ba153412、cce19ff7 的同g独立时空Gram为8.040081916241995、6.968190732291204，K为2815.8379714384128、2087.580156559493；负support原值保留，不能直接冒已自交或完整reach结论。所有阶段零相位六jet差均0，完整原时结、独立相位、最大值真实材料地址、NPZ和系数/时间身份如下。当前仍不符合1e−6或全时几何要求。

以下逐字保留整份原小报告（含原request/冻结输入、所有7个完整阶段及本时刻unknown）。

该段完整观测 JSON 见[固定提交原文，第 355–648 行](https://github.com/Rogerhu12/math-research-public/blob/b658b6b7c2d1bf971bef34e6f7afd406d9ce771d/topics/visible-flex-larger-amplitude/notes/2026-11-28-run40-direct-full-phase-complete-launch.md#L355-L648)。


## 原16区间终层与自然完整返回（2026-11-28 UTC）

ROOT读固定提交`a7fcb8b9a37f7a8798b071d0e16fc403fe405276`的[完整原终态](run40-bent-end-phase-46148644102-1.json)，70611B / SHA256 `69114b54a54dcf207b3f3cd53806987a1c7535a28e045b2c9d991cca2cebd5c8` / Git `62cd14f5f1549f18290f53ad9f27001e72ee05e0`，全部身份核同，并核十实际冻结输入与原request一致。官方run46148644102/1、job140990119811，源`8561fc2b7a68f1cbede10f9421acbee8bd40b6bf`、七步骤success；真PID2569从13:15:06Z运行至18:03:43Z自然return0，官方18:03:50Z完成。成功退出只说明原有限科学阶段已做完。

原全部五粗、4/8/16三精化共八阶段都完成，各原interval对应完整knots；最高层16个原求解均自然返回，13个达到原nfev76、另3个status3自然停止于70/50/58，不是外部减预算。最高层mesh[65,21,16,14]，独立check[127,41,27,23]，degree7/cap_degree8/roll_modes9/spans12，inner125、regularizer1e−6和原65检查相全部保留。

|stage|设计|完整独立相数|relative Gram|max abs principal|
|---:|---|---:|---:|---:|
|0|legacy-named-free|5|9.135032045701506|38287.37226017895|
|1|offset-cap-only-free|5|1929.8482581349583|1083052464.4066625|
|2|legacy-developable-full|5|9.323266658414182|46110.550178704965|
|3|offset-developable-full|5|1930.5321968221297|12396225.856801046|
|4|legacy-developable-boundary|5|9.132224342164221|2885.3296246505834|
|5|legacy-developable-boundary-expanded|17|8.040081916241995|2815.8379714384128|
|6|legacy-developable-boundary-expanded|33|6.968190732291204|2087.580156559493|
|7|legacy-developable-boundary-expanded|65|8.070534438767147|275522.64527050033|

最终完整时间场点`515e3d3206cbc6cc96b690a3d75791fe205c0be70e2bcee0e3c118f9c653e9ac`，真正前点`cce19ff7f718dd1f246f5a542ee2686e9a4f595afff8a5de19df9ad311f5c345`，shape17×3438，原NPZ468226B / SHA256 `89e95ccafb965543dc7434f5738bc4680abdd5ebe14cc55a4f2dd25a225618f6`；时间节点原小端SHA `a6d7c4ab616f4e28e63d90de4d2ce2a9b8b194a72f11cd2ff308f1944c6c2ec2`。完整summary原58946B/SHA256 `f85172bc9967926efa94fbeca13ca2ba0e0ad73c8405d917524b1f2671e5e338` 已全文嵌在终态，不另截取伪造更小必要结果。

最高有限Gram8.070534438767147在cylinder、t1.395193556091206、u2.2175133096772、v−.7304999999999999；最高主曲率275522.64527050033在end+、t1.227184630308513、u4.270776655973、v.15961003924372968；最小面积密度.00004641327844131543在cap−、t1.493368326515887。零相六jet差仍0，但不推非零相度量。

七额外整面点云时刻各4136点，有限D峰2.962083559875463、sample held峰1.8361170494603458、有序逆法球弦峰321.68974640028307。它们是原点云检查，不是七份完整三角网；不能借未来mesh补成已交付。全点云、体积/矩、各图最坏地址在原终态完整保留。真实固定g精化Gram8.040081916241995→6.968190732291204→8.070534438767147没有趋向0，明确未达本题1e−6和准确解精化标准，连续全管也未证。所有原解析限定结论仍在前文，不因这一失败删去。

该run原末次已发布双README真pull为`0d4fc710a23b0752666f5c52e9b8bdb66c68e348`，不从旧observer未持久化的内存事件补写更晚pull。已自然完成，活动marker撤去；源参/原输出身份和本完整结论保留，后续继续新完整场。
