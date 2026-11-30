# Run41：延迟转弯固定初g、空间中央和双独立fan帽的真实全相位求解

会话 Astra-larger-e4e2a2bf-20261126。六件完整入口、物理场、参数、workflow、request、delivery已全文读取并同次入main。**实际run/job/点/度量费用此刻尚未知；课题未完成。**

## 固定目标与实际自由

本任务使用[R752新完整初度量](../results/R752-cap-shortcut-and-delayed-turn-central-chord-compatibility.md)：Y=.37、额外低角肩长.81、角度1/1024。它与40的旧初g不同，是独立新输入；本任务所有设计和后续三层都保持同一个新初g、同一个完整材料球和全相位0…π/2。R753已证明全部允许中央幅度|a|≤2^-21的所有中央点对均通过原闭面任意路径距离必要条件，不能把该条件冒称全端填充。

[R753真实物理接口](../results/R753-spatial-rectifying-cylinder-and-independent-ruled-cap-fans.md)给一条可动闭空间rectifying中央柱、两个完整独立直纹fan端帽；三块各自对初g精确等距。每个正时间结实际联合优化19个边界形状/位姿坐标：1中央控制，双帽各3纬度控制与6刚体位姿；另有两个完整圆端的三分量场。帽中正cubic项保证最终真实非C³法向germ，但只有实际整像嵌入等条件另付后才能推正商距。较大优化control不自动承继命名微量场的厚度界。

圆端包含真实v和逆原v0两套严格嵌套径向多项式、完整角向Fourier及真实切向量列、两端各v^(5/2) C²项；所有物理分量保留。逐层凭完整字典名把原系数精确直拷，新列零，不用近似投影偷换旧解空间。全部四接缝六jet残差和各图的正式R753六jet直接比较均由原任务返回。中央/两个帽面没有因求解只覆盖端部而从全闭检查中排除。

## 原完整任务与预算

原五设计 legacy-free-pose、omega-free-pose、plateau-free-pose、omega-shortened-cap、plateau-shortened-cap 全跑各2个正时间结；据原完整评分选支后依次4/8/16个正时间结，全部进行独立空间与时间检查。自然三次样条定义整个时间区间的物理系数，不以端点或Lie估计代全时。最细独立65时间样本，另有七个完整像/体矩相位；所有独立检查仍是有限工作值，不是区间证书。

以下为原参数完整全文（与实际冻结参数文件逐字一致）：

```json
{
  "schema": "delayed-hard-central-disk-roll/v1",
  "source_sha256": {
    "r748_developable_axial_caps.py": "947245856229ddeb95b83c763403e86bdd867c63b63b6013929d2e2a13a87b46",
    "r747_offset_arclength_closed_two_jets.py": "09b29cd06eec6887bf8f103f104cdd9ca598b691c3e7503fa2220dbafc71e3ac",
    "r746_axial_translation_closed_two_jets.py": "e5ab4d4a0921cb83c7eefc485147883d6dcea92ff9df6f3f3da8604440f174ef",
    "r744_extruded_closed_two_jets.py": "35bb8a1612dd22a8e215a7682ead0c9836b26f3a6c6b525a876fff178a3d6c24",
    "r742_tilted_disk_two_jets.py": "5088d1e5183b91f78d8fd1af056bd774ce6ef54b5c578277c3dc7ef04fe183bd",
    "r740_rolled_disk_seed.py": "b812afa381e2775433710edb9cfa9bd54f0b1b892935c21f2f785675bb4d866f",
    "bent_end_phase_fields.py": "5305a955f3f5a0f37a3097388b025889584ce2033fe82bcab0140ab8330b31ba",
    "bent_body_atlas.py": "873bcabafc61a7223736d7806201e289349f838359e59c539f27fafc066ad102",
    "r753_rectifying_cylinder_and_cap_fans.py": "8115dea654acb925db30357e675db07879dcedfecfe3c4f4fb0c5d0539217a81",
    "r752_delayed_turn_closed_two_jets.py": "762717cc9bd895893b9538683a588217d2f8fc4f236f997a3120880acbe161c6",
    "bent_end_phase.py": "0b2ce5d260bdc4160b972d7b36cc0567660c6bbc18d56eb722265e6f0b04b701",
    "bent_hard_end_fields.py": "af0422bc6ed3e8823594b955550ef980c665d1b24e5330a46a595c19c5b333ba"
  },
  "designs": [
    {
      "id": "legacy-free-pose",
      "method": "legacy",
      "middle": 0,
      "upper_cubic": 0.000001,
      "lower_cubic": 0,
      "cap_y": 0
    },
    {
      "id": "omega-free-pose",
      "method": "arc",
      "middle": 0,
      "upper_cubic": 0.000001,
      "lower_cubic": 0,
      "cap_y": 0
    },
    {
      "id": "plateau-free-pose",
      "method": "plateau",
      "middle": 0,
      "upper_cubic": 0.000001,
      "lower_cubic": 0,
      "cap_y": 0
    },
    {
      "id": "omega-shortened-cap",
      "method": "arc",
      "middle": 5.960464477539063e-8,
      "upper_cubic": 0.006,
      "lower_cubic": 0.003,
      "cap_y": -0.15
    },
    {
      "id": "plateau-shortened-cap",
      "method": "plateau",
      "middle": -5.960464477539063e-8,
      "upper_cubic": 0.008,
      "lower_cubic": -0.005,
      "cap_y": -0.22
    }
  ],
  "metric_loss_scale": 1.5,
  "curvature_cap": 9.5,
  "bend_weight": 0.9,
  "support_goal": 0.103,
  "support_weight": 8,
  "normal_displace_goal": 0.15,
  "normal_displace_weight": 1.5,
  "travel_goal": 0.55,
  "travel_weight": 0.6,
  "jacobian_probe": 5e-8,
  "dense_jacobian_entries": 32000000,
  "coarse": {
    "id": "all-five-coarse",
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
    "extra_check": false,
    "radial_degree": 2,
    "turn_degree": 2
  },
  "refinements": [
    {
      "id": "fixed-target-space-time-1",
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
      "radial_degree": 4,
      "turn_degree": 3
    },
    {
      "id": "fixed-target-space-time-2",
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
      "radial_degree": 6,
      "turn_degree": 5
    },
    {
      "id": "fixed-target-space-time-3",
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
      "radial_degree": 9,
      "turn_degree": 7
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
  ],
  "immersion_weight": 4,
  "minimum_eigenvalue": 0.73,
  "hard_parameter_difference": 0.00004,
  "geometry_source": "r753_rectifying_cylinder_and_cap_fans.py",
  "target": "One exact initial phase-zero R752 delayed-turn metric, both finite material ends and all t, Y=.37/extra=.81/small angle=1/1024, independently from run40."
}
```

公开ubuntu-latest、4 vCPU/16GB、Python3.12.14、numpy2.3.5/scipy1.17.0、BLAS各单线程。原workflow总360分钟；未加科学子任务墙钟截断。主入口先设兄弟真实几何目录再import，按正式CLI直接运行，不依赖40返回或重放旧点。

```sh
python -u topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_hard_end_phase.py --params topics/visible-flex-larger-amplitude/computations/bent-hard-end-phase-design-v1.json --geometry-source topics/visible-flex-larger-amplitude/scripts/resume_20261126/r753_rectifying_cylinder_and_cap_fans.py --out "$RUNNER_TEMP/run41-field"
```

原完整observer每8秒观察、120秒发布、最多2700秒真pull/rebase比较双README；源由触发提交固定独立科学worktree。NFF立即真pull/rebase重推，失败/未返原样记录。完整NPZ仅runner，报告完整字节数、float64系数矩阵/时间/各结SHA与文件SHA，不上传raw；全部实际小报告单独入notes并记HANDOFF。

## 新刊六件与冻结原来源

|新文件|bytes|SHA256|Git blob|
|---|---:|---|---|
|topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_hard_end_phase.py|14837|0dc5bab5445f2a0eb0cfe1387c2accd42bdf5a9d99396f4b6421384cf786ab97|1b8d69a94c80aac6a989f942b755e6370aa4d1a2|
|topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_hard_end_fields.py|10678|af0422bc6ed3e8823594b955550ef980c665d1b24e5330a46a595c19c5b333ba|125e94b27ac85f964318e0280a84f4d1fd428514|
|topics/visible-flex-larger-amplitude/computations/bent-hard-end-phase-design-v1.json|4685|836cb24a757f7d4b494dd65f9358b916713da3e30c9efbc394d9e96f504a8aac|c4e067979b28a6bbbbfec52f38260b3e83fe6c06|
|.github/workflows/visible-larger-run41-bent-end-fan.yml|3871|e2acde78f982b781544dfd0627a9f17cbd7d0ff36f9721598b16ead41ed2573d|230b11ab47d4bb29af13e1ca00fbe66b7b2606bc|
|topics/visible-flex-larger-amplitude/computations/run41-bent-end-fan-request.json|18364|d57b3512f7ac2d6c58a49409e702ef1fc53eb2e46afb1bc2304697bc996d6549|0012caaefde888f2ce874cc180042f5090cbe792|
|topics/visible-flex-larger-amplitude/computations/run41-complete-bent-end-fan-source-and-launch-delivery.json|23064|5f6cf90c2844c36ad4055c50586dd02a5a2d350eedf708d5d4f7c555b45e7281|6bcecea3b894a0c9c2190210d8867e28c202d924|

14科学输入的完整身份均在[request](../computations/run41-bent-end-fan-request.json)及[delivery](../computations/run41-complete-bent-end-fan-source-and-launch-delivery.json)，其中新三件和11个完整parent；科学程序核对12 import实际字节SHA。原控制observer14863B/c47dde7a91a32216afdb5f41ef2952fa3cb4b22c、run36控制18649B/67d3e096ab4a6417860d8aa1a413984002bc4523不变。

## 未付标准

实际同g相对算子峰≤1e−6、同参数连续收敛、整个时间/空间嵌入与reach、完整D/握持/held/含反射商距及多张全闭mesh均须由这一真实分支自身支付。参考几何或有限粗样本不代成品。40、33–35保持原预算并行，本任务不取消旧活求解。

## 新固定g的全部五粗真实返回

公开run46151180968/1、job140997950457，原科学源/触发99b21d94acad01b4f3101fda9afde7acd3f74bdb；实际Python3.12.14/numpy2.3.5/scipy1.17.0、4逻辑CPU、PID2553，13:45:38 UTC真正进入原科学CLI。初双README真pull也为该触发提交。

根完整读取 [固定原实际记录](https://github.com/Rogerhu12/math-research-public/blob/a5a8e03bc5e4ec769716356854d5cbe67f2255a2/topics/visible-flex-larger-amplitude/notes/run41-bent-end-fan-46151180968-1.json)，62801B/SHA256 `e77ee2cf7fb8b9d2694e355d7d8d3bc173a1a5e13361714b639dd7350aa45a6c`/Git `22b5cc0d33f911a16422ebae51f012d4d220a0a0`。其中原完整summary25226B/SHA256166c615a6e9c35674d6b9b5f8da5522e231264a1ad589bd2a4277eee4a073672。此时为五个粗分支返回、后续三精化在跑，非科学最终返回。

|阶段/原设计|完整实际合点|独立时空Gram峰|K峰|最小support|原score|
|---|---|---:|---:|---:|---:|
|0 / legacy-free-pose|b6c5ae4b076b0c4716b7e706e01638b2ba045ec6677ce4c00d789a588d562dc5|0.5359637311880721|281.71387511686964|0.02624885269566457|20.824081655396736|
|1 / omega-free-pose|f4ec51354bd19a062fca64baf902bf92bcc9141b028cb9bccac551581a8bb8c9|0.5376073551549275|282.859182672427|0.02672967933657716|20.90867388248192|
|2 / plateau-free-pose|781d1029243bd923b120d0d55823f7359ecbb4b0836379b77d921628e37a6812|0.42564767589672875|348.52835724298143|0.0233101030900085|25.64575421610954|
|3 / omega-shortened-cap|15537e0fcb7969d4f4a48f81f0dccb3958bc8d14ef9a0a48d92f15504791bf7a|0.5255541408830331|266.9027055347551|0.029269422273374007|19.713261018729078|
|4 / plateau-shortened-cap|333220e4f96cb1dde37e121bf0a1e3b97b121f6db022eabb081b2433afdc5e1b|0.38983100248880337|362.9413119802532|0.031248648895983444|26.648129096451086|

原评分选择 `omega-shortened-cap`（合点15537e0f，score19.713261018729078），随后仍对同一R752初g按原4/8/16时间区间完整细化，严格继承整个原字典。不能把其他输入或阶段的较小单项费用换入此点。

所有五粗为真实3×451系数矩阵，全部十个正时间结都执行原52 nfev后状态0，未删任何设计。每个阶段初相六jet差0。中央整柱独立Gram约3.33e−16到4.44e−16，两完整帽及其接缝小图约6.56e−13到7.58e−13；四实际接缝全部六jet余差至2.2737367544323206e−13，正式R753与缓存全图六jet比较至1.7763568394002505e−15。真实剩余大误差位于双卷，不是遗漏中央/帽检查。完整峰地址、原两结/train/独立相位、19边界control及各NPZ身份逐字保留如下。所有finite工作值不构成全时厚嵌入或1e−6证书，三精化/整像几何仍继续。

```json
{
  "schema": "visible-larger-run41-actual-rectifying-body-end-fan-v1",
  "run_number": 41,
  "handoff_marker": "<!--run41-bent-end-fan-->",
  "run": "46151180968",
  "attempt": "1",
  "source_commit": "99b21d94acad01b4f3101fda9afde7acd3f74bdb",
  "initial_readme_checked_commit": "99b21d94acad01b4f3101fda9afde7acd3f74bdb",
  "command_identity_sha256": "674c75e88e42d7557dc5cdd1ba188f70a6f005fd701a9c1632a7bc89446d04c9",
  "request": {
    "path": "topics/visible-flex-larger-amplitude/computations/run41-bent-end-fan-request.json",
    "bytes": 18364,
    "sha256": "d57b3512f7ac2d6c58a49409e702ef1fc53eb2e46afb1bc2304697bc996d6549"
  },
  "scientific_inputs": {
    "script": {
      "role": "complete Run41 actual finite-phase closed rectifying body search",
      "name": "bent_hard_end_phase.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_hard_end_phase.py",
      "bytes": 14837,
      "sha256": "0dc5bab5445f2a0eb0cfe1387c2accd42bdf5a9d99396f4b6421384cf786ab97",
      "git_blob_sha": "1b8d69a94c80aac6a989f942b755e6370aa4d1a2"
    },
    "physical_fields": {
      "role": "complete true geometric hard modes, free shoulder field and fixed-metric jets",
      "name": "bent_hard_end_fields.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_hard_end_fields.py",
      "bytes": 10678,
      "sha256": "af0422bc6ed3e8823594b955550ef980c665d1b24e5330a46a595c19c5b333ba",
      "git_blob_sha": "125e94b27ac85f964318e0280a84f4d1fd428514"
    },
    "parameters": {
      "role": "complete independent true target and all physical stage budgets",
      "name": "bent-hard-end-phase-design-v1.json",
      "path": "topics/visible-flex-larger-amplitude/computations/bent-hard-end-phase-design-v1.json",
      "bytes": 4685,
      "sha256": "836cb24a757f7d4b494dd65f9358b916713da3e30c9efbc394d9e96f504a8aac",
      "git_blob_sha": "c4e067979b28a6bbbbfec52f38260b3e83fe6c06"
    },
    "r740_source": {
      "role": "complete R740 geometric source for the elliptic starts",
      "name": "r740_rolled_disk_seed.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r740_rolled_disk_seed.py",
      "bytes": 10834,
      "sha256": "b812afa381e2775433710edb9cfa9bd54f0b1b892935c21f2f785675bb4d866f",
      "git_blob_sha": "72ef28649a33d115ef9a646a581f61dc3f3ddece"
    },
    "r742_source": {
      "role": "complete R742 tilted seed analytic two-position-jets six-field provider",
      "name": "r742_tilted_disk_two_jets.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r742_tilted_disk_two_jets.py",
      "bytes": 9706,
      "sha256": "5088d1e5183b91f78d8fd1af056bd774ce6ef54b5c578277c3dc7ef04fe183bd",
      "git_blob_sha": "eacaa69d88eae15963aee90d948391abfb9c745a"
    },
    "r744_source": {
      "role": "complete R744 extruded closed physical body atlas and six positional derivatives",
      "name": "r744_extruded_closed_two_jets.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r744_extruded_closed_two_jets.py",
      "bytes": 10327,
      "sha256": "35bb8a1612dd22a8e215a7682ead0c9836b26f3a6c6b525a876fff178a3d6c24",
      "git_blob_sha": "729efd888029dbaf9953617edfde81c0c7394fdd"
    },
    "r746_source": {
      "role": "R746 original full axial-translation closed source and proof",
      "name": "r746_axial_translation_closed_two_jets.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r746_axial_translation_closed_two_jets.py",
      "bytes": 5465,
      "sha256": "e5ab4d4a0921cb83c7eefc485147883d6dcea92ff9df6f3f3da8604440f174ef",
      "git_blob_sha": "f17399df53201a251da42198019f1c5a229baa62"
    },
    "r747_source": {
      "role": "complete R747 offset-ring arclength transport on closed physical body",
      "name": "r747_offset_arclength_closed_two_jets.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r747_offset_arclength_closed_two_jets.py",
      "bytes": 7820,
      "sha256": "09b29cd06eec6887bf8f103f104cdd9ca598b691c3e7503fa2220dbafc71e3ac",
      "git_blob_sha": "b9af0788b2ffea92bd6755d05a43fdb2509007f9"
    },
    "r748_source": {
      "role": "complete R748 physically bending developable cap germs on the closed axial geometry",
      "name": "r748_developable_axial_caps.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r748_developable_axial_caps.py",
      "bytes": 1809,
      "sha256": "947245856229ddeb95b83c763403e86bdd867c63b63b6013929d2e2a13a87b46",
      "git_blob_sha": "5d60e4e2683faa5564072f120280421d32e515bf"
    },
    "r752_source": {
      "role": "complete fixed parent science for Run41",
      "name": "r752_delayed_turn_closed_two_jets.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r752_delayed_turn_closed_two_jets.py",
      "bytes": 4359,
      "sha256": "762717cc9bd895893b9538683a588217d2f8fc4f236f997a3120880acbe161c6",
      "git_blob_sha": "d48422a671ff34944bb51f990035e2a5bc2dd661"
    },
    "geometry_source": {
      "role": "complete R753 rectifying central cylinder with two true developed fan caps",
      "name": "r753_rectifying_cylinder_and_cap_fans.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r753_rectifying_cylinder_and_cap_fans.py",
      "bytes": 8178,
      "sha256": "8115dea654acb925db30357e675db07879dcedfecfe3c4f4fb0c5d0539217a81",
      "git_blob_sha": "9a8c8040dc027a378be3ab6b0de2dee621923c21"
    },
    "atlas": {
      "role": "Run39 actual closed material atlas and field anchoring data",
      "name": "bent_body_atlas.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_body_atlas.py",
      "bytes": 7229,
      "sha256": "873bcabafc61a7223736d7806201e289349f838359e59c539f27fafc066ad102",
      "git_blob_sha": "493b8aeed145723f91c69acd834da0617974b1ac"
    },
    "run40_phase_entry": {
      "role": "complete Run40 direct finite-phase physical shape search",
      "name": "bent_end_phase.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_end_phase.py",
      "bytes": 14744,
      "sha256": "0b2ce5d260bdc4160b972d7b36cc0567660c6bbc18d56eb722265e6f0b04b701",
      "git_blob_sha": "269265194f8f7230ba9d46ea501efb8d838e52a6"
    },
    "run40_fields": {
      "role": "complete original closed axial geometry, accurate jets and fractional phase directions",
      "name": "bent_end_phase_fields.py",
      "path": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_end_phase_fields.py",
      "bytes": 10301,
      "sha256": "5305a955f3f5a0f37a3097388b025889584ce2033fe82bcab0140ab8330b31ba",
      "git_blob_sha": "bb38c6577c143a2cebb7fe76d5cd9a24eb9fa1fb"
    }
  },
  "actual_frozen_inputs": {
    "script": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_hard_end_phase.py",
      "git_blob_sha": "1b8d69a94c80aac6a989f942b755e6370aa4d1a2",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_hard_end_phase.py",
      "bytes": 14837,
      "sha256": "0dc5bab5445f2a0eb0cfe1387c2accd42bdf5a9d99396f4b6421384cf786ab97"
    },
    "physical_fields": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_hard_end_fields.py",
      "git_blob_sha": "125e94b27ac85f964318e0280a84f4d1fd428514",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_hard_end_fields.py",
      "bytes": 10678,
      "sha256": "af0422bc6ed3e8823594b955550ef980c665d1b24e5330a46a595c19c5b333ba"
    },
    "parameters": {
      "original_path": "topics/visible-flex-larger-amplitude/computations/bent-hard-end-phase-design-v1.json",
      "git_blob_sha": "c4e067979b28a6bbbbfec52f38260b3e83fe6c06",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/computations/bent-hard-end-phase-design-v1.json",
      "bytes": 4685,
      "sha256": "836cb24a757f7d4b494dd65f9358b916713da3e30c9efbc394d9e96f504a8aac"
    },
    "r740_source": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r740_rolled_disk_seed.py",
      "git_blob_sha": "72ef28649a33d115ef9a646a581f61dc3f3ddece",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261126/r740_rolled_disk_seed.py",
      "bytes": 10834,
      "sha256": "b812afa381e2775433710edb9cfa9bd54f0b1b892935c21f2f785675bb4d866f"
    },
    "r742_source": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r742_tilted_disk_two_jets.py",
      "git_blob_sha": "eacaa69d88eae15963aee90d948391abfb9c745a",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261126/r742_tilted_disk_two_jets.py",
      "bytes": 9706,
      "sha256": "5088d1e5183b91f78d8fd1af056bd774ce6ef54b5c578277c3dc7ef04fe183bd"
    },
    "r744_source": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r744_extruded_closed_two_jets.py",
      "git_blob_sha": "729efd888029dbaf9953617edfde81c0c7394fdd",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261126/r744_extruded_closed_two_jets.py",
      "bytes": 10327,
      "sha256": "35bb8a1612dd22a8e215a7682ead0c9836b26f3a6c6b525a876fff178a3d6c24"
    },
    "r746_source": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r746_axial_translation_closed_two_jets.py",
      "git_blob_sha": "f17399df53201a251da42198019f1c5a229baa62",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261126/r746_axial_translation_closed_two_jets.py",
      "bytes": 5465,
      "sha256": "e5ab4d4a0921cb83c7eefc485147883d6dcea92ff9df6f3f3da8604440f174ef"
    },
    "r747_source": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r747_offset_arclength_closed_two_jets.py",
      "git_blob_sha": "b9af0788b2ffea92bd6755d05a43fdb2509007f9",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261126/r747_offset_arclength_closed_two_jets.py",
      "bytes": 7820,
      "sha256": "09b29cd06eec6887bf8f103f104cdd9ca598b691c3e7503fa2220dbafc71e3ac"
    },
    "r748_source": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r748_developable_axial_caps.py",
      "git_blob_sha": "5d60e4e2683faa5564072f120280421d32e515bf",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261126/r748_developable_axial_caps.py",
      "bytes": 1809,
      "sha256": "947245856229ddeb95b83c763403e86bdd867c63b63b6013929d2e2a13a87b46"
    },
    "r752_source": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r752_delayed_turn_closed_two_jets.py",
      "git_blob_sha": "d48422a671ff34944bb51f990035e2a5bc2dd661",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261126/r752_delayed_turn_closed_two_jets.py",
      "bytes": 4359,
      "sha256": "762717cc9bd895893b9538683a588217d2f8fc4f236f997a3120880acbe161c6"
    },
    "geometry_source": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261126/r753_rectifying_cylinder_and_cap_fans.py",
      "git_blob_sha": "9a8c8040dc027a378be3ab6b0de2dee621923c21",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261126/r753_rectifying_cylinder_and_cap_fans.py",
      "bytes": 8178,
      "sha256": "8115dea654acb925db30357e675db07879dcedfecfe3c4f4fb0c5d0539217a81"
    },
    "atlas": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_body_atlas.py",
      "git_blob_sha": "493b8aeed145723f91c69acd834da0617974b1ac",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_body_atlas.py",
      "bytes": 7229,
      "sha256": "873bcabafc61a7223736d7806201e289349f838359e59c539f27fafc066ad102"
    },
    "run40_phase_entry": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_end_phase.py",
      "git_blob_sha": "269265194f8f7230ba9d46ea501efb8d838e52a6",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_end_phase.py",
      "bytes": 14744,
      "sha256": "0b2ce5d260bdc4160b972d7b36cc0567660c6bbc18d56eb722265e6f0b04b701"
    },
    "run40_fields": {
      "original_path": "topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_end_phase_fields.py",
      "git_blob_sha": "bb38c6577c143a2cebb7fe76d5cd9a24eb9fa1fb",
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_end_phase_fields.py",
      "bytes": 10301,
      "sha256": "5305a955f3f5a0f37a3097388b025889584ce2033fe82bcab0140ab8330b31ba"
    }
  },
  "command": [
    "/opt/hostedtoolcache/Python/3.12.14/x64/bin/python",
    "-u",
    "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261128/bent_hard_end_phase.py",
    "--params",
    "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/computations/bent-hard-end-phase-design-v1.json",
    "--geometry-source",
    "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/source/topics/visible-flex-larger-amplitude/scripts/resume_20261126/r753_rectifying_cylinder_and_cap_fans.py",
    "--out",
    "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/field"
  ],
  "runner_scope": "public ubuntu-latest 4 vCPU 16 GB",
  "python": "3.12.14 (main, Aug 13 2026, 02:45:55) [GCC 15.2.0]",
  "machine": "x86_64",
  "system": "Linux-7.0.0-1020-azure-x86_64-with-glibc2.43",
  "actual_logical_cpu_count": 4,
  "actual_cpu_affinity": [
    0,
    1,
    2,
    3
  ],
  "setup_python_step": "success",
  "run_started_utc": "2026-11-28T13:45:29Z",
  "phase": "candidate-return",
  "terminal": false,
  "child_started": true,
  "child_pid": 2553,
  "child_returncode": null,
  "latest_observed_scalar_line": {
    "ordinal": 15,
    "utc": "2026-11-28T13:51:41Z",
    "original": {
      "event": "stage",
      "stage": 4,
      "point": "333220e4f96cb1dde37e121bf0a1e3b97b121f6db022eabb081b2433afdc5e1b",
      "score": 26.648129096451086,
      "gram": 0.38983100248880337,
      "K": 362.9413119802532,
      "support": 0.031248648895983444
    }
  },
  "scientific_summary": {
    "file": {
      "path": "/home/runner/work/_temp/run41-bent-end-fan-46151180968-1/field/summary.json",
      "bytes": 25226,
      "sha256": "166c615a6e9c35674d6b9b5f8da5522e231264a1ad589bd2a4277eee4a073672"
    },
    "complete_small_json": {
      "elapsed_seconds": 363.26620878,
      "in_progress": {
        "call": 1,
        "cost": 0.013744746912497987,
        "design": "omega-shortened-cap",
        "knot_index": 1,
        "phase": 0.39269908169872414,
        "point_sha256": "42f4ffa52d9d9b2559e520ca90ee4dda0642f288c68acfeb1fed290f24386c3f",
        "stage": 5
      },
      "numpy": "2.3.5",
      "params_sha256": "836cb24a757f7d4b494dd65f9358b916713da3e30c9efbc394d9e96f504a8aac",
      "schema": "hard-central-caps-delayed-end/v1",
      "scipy": "1.17.0",
      "scope": "Actual finite phase geometry and Gram estimates on complete spatial chart grids and independent time refinements. Continuous exact isometry, tube bounds for corrected fields, and convergence require separate evidence.",
      "selected_coarse_design": {
        "cap_y": -0.15,
        "id": "omega-shortened-cap",
        "lower_cubic": 0.003,
        "method": "arc",
        "middle": 5.960464477539063e-08,
        "upper_cubic": 0.006
      },
      "selected_design": {
        "cap_y": -0.15,
        "id": "omega-shortened-cap",
        "lower_cubic": 0.003,
        "method": "arc",
        "middle": 5.960464477539063e-08,
        "upper_cubic": 0.006
      },
      "source_sha256": "0dc5bab5445f2a0eb0cfe1387c2accd42bdf5a9d99396f4b6421384cf786ab97",
      "sources": {
        "bent_body_atlas.py": "873bcabafc61a7223736d7806201e289349f838359e59c539f27fafc066ad102",
        "bent_end_phase.py": "0b2ce5d260bdc4160b972d7b36cc0567660c6bbc18d56eb722265e6f0b04b701",
        "bent_end_phase_fields.py": "5305a955f3f5a0f37a3097388b025889584ce2033fe82bcab0140ab8330b31ba",
        "bent_hard_end_fields.py": "af0422bc6ed3e8823594b955550ef980c665d1b24e5330a46a595c19c5b333ba",
        "r740_rolled_disk_seed.py": "b812afa381e2775433710edb9cfa9bd54f0b1b892935c21f2f785675bb4d866f",
        "r742_tilted_disk_two_jets.py": "5088d1e5183b91f78d8fd1af056bd774ce6ef54b5c578277c3dc7ef04fe183bd",
        "r744_extruded_closed_two_jets.py": "35bb8a1612dd22a8e215a7682ead0c9836b26f3a6c6b525a876fff178a3d6c24",
        "r746_axial_translation_closed_two_jets.py": "e5ab4d4a0921cb83c7eefc485147883d6dcea92ff9df6f3f3da8604440f174ef",
        "r747_offset_arclength_closed_two_jets.py": "09b29cd06eec6887bf8f103f104cdd9ca598b691c3e7503fa2220dbafc71e3ac",
        "r748_developable_axial_caps.py": "947245856229ddeb95b83c763403e86bdd867c63b63b6013929d2e2a13a87b46",
        "r752_delayed_turn_closed_two_jets.py": "762717cc9bd895893b9538683a588217d2f8fc4f236f997a3120880acbe161c6",
        "r753_rectifying_cylinder_and_cap_fans.py": "8115dea654acb925db30357e675db07879dcedfecfe3c4f4fb0c5d0539217a81"
      },
      "stages": {"complete_stage_rows_from":"run41-bent-end-fan-46151180968-1.json","pointer":"/scientific_summary/complete_small_json/stages","prefix_count":5,"omit_later_fields":{"zero_based_rows":[3],"keys":["moments","whole_phase_clouds"]},"exact_rendered_array_sha256":"522c51f1a56305b21c54fed153b64577248a8b2d9f74e100ab4f2c7f1bec649c","original_note":"https://github.com/Rogerhu12/math-research-public/blob/963034c966270fcac1d746f2fb2a1bd28c75743e/topics/visible-flex-larger-amplitude/notes/2026-11-28-run41-delayed-hard-end-complete-launch.md"},
      "target": "One R752 phase-zero unmarked physical pullback, Y=.37/e=.81/angular cutoff 1/1024, on every point with t in [0,pi/2]. Fixed across all designs/refinements."
    }
  },
  "whole_runner_field_files": null,
  "scientific_sampled_success_inferred_by_launcher": false,
  "exact_metric_or_global_geometry_inferred_by_launcher": false,
  "dependency_command": [
    "/opt/hostedtoolcache/Python/3.12.14/x64/bin/python",
    "-m",
    "pip",
    "install",
    "--disable-pip-version-check",
    "--no-input",
    "--only-binary=:all:",
    "numpy==2.3.5",
    "scipy==1.17.0"
  ],
  "dependency_returncode": 0,
  "actual_numeric_versions": {
    "numpy": "2.3.5",
    "scipy": "1.17.0"
  },
  "scientific_environment": {
    "PYTHONUNBUFFERED": "1",
    "PYTHONDONTWRITEBYTECODE": "1",
    "PYTHONHASHSEED": "0",
    "OPENBLAS_NUM_THREADS": "1",
    "OMP_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1"
  },
  "child_started_utc": "2026-11-28T13:45:38Z",
  "observed_utc": "2026-11-28T13:51:48Z",
  "original_scalar_line_count": 15
}
```
