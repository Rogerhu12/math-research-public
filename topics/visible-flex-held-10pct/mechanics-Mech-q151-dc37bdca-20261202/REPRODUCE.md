# q151 工程分析复现说明

本文档针对 Mech-q151-dc37bdca-20261202 的工程目录。大数组不在 git；输入由原研究运行恢复并核完整 SHA-256，缓存及中间场置于仓库外。报告中的出处索引 P/N/E/C/T/B 分别对应规定相位、非线性夹持释放、独立表层检查、高阶收敛及预加载、横向模态、旋转自然形在固定端下的释放。全部脚本的工作单位为 mm、N、MPa；结果中 J 与 N·m 都已各自除以 1000。

## 1. 检出与依赖

只需公开库中两段目录。两仓库的最初实际部分克隆和 pull 已记录在 RUN_LOG；公开数据足以运行这里的力学分析。

    git clone --filter=blob:none --sparse https://github.com/Rogerhu12/math-research-public.git
    cd math-research-public
    git sparse-checkout set topics/visible-flex-held-10pct/scripts topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
    git pull --ff-only origin main
    cd topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202

需要逐位追溯某次计算时，以该次 run.json 的 source_sha 检出对应源码提交执行；当前 main 包含后续修复、审核及已生成的小回执。恢复输入的 SHA-256 不随源码重构而替换。

数值环境与 Actions 一致：Python 3.12、NumPy 2.3.5、SciPy 1.17.0、mpmath 1.3.0、Matplotlib 3.10.8。全相位表层扫描用系统 C11 编译器 cc 编译源文件中内嵌的小循环；编译产物留在外部缓存。原研究脚本均由当前公开库提供。

    python -m pip install -r requirements.txt
    export OPENBLAS_NUM_THREADS=1
    export OMP_NUM_THREADS=1
    export MKL_NUM_THREADS=1
    export Q151_CACHE=/tmp/q151-inputs
    export Q151_OUT=/tmp/q151-mechanics-output
    mkdir -p "$Q151_CACHE" "$Q151_OUT"

必要的 GitHub 工件认证由终端环境 HELD10_GH_TOKEN 读取；工作流直接使用本次运行的 GITHUB_TOKEN。恢复程序不把凭证写入文件，下载重定向只把认证送到 GitHub API。

## 2. 恢复实际 q151 原输入

    python scripts/recover_inputs.py --cache "$Q151_CACHE" --archived-basis
    python scripts/q151_geometry_audit.py --cache "$Q151_CACHE" --out "$Q151_OUT/geometry_audit.json"

recover_inputs.py 校验三份原 ZIP、肩张量、帽场、未接帽字段及完整接帽基。接帽基优先读取源 run 46635492522 / artifact 15480168552；并非另外拟合出一个几何相近的替代物。缺省模式也可调用原 regular_tensor_cap.py，但只有字节哈希完全吻合才采用生成结果，否则恢复原档案。CPU SIMD 分派差异及原档案哈希见 notes/geometry.md。

原工件是源几何输入，其身份、生产脚本和运行号是复现链的一部分。若原 Actions 工件已过期，须先恢复相同 SHA 的源输入或按对应源运行重新生成、核验；不能把新的优化候选冒充本报告的 q151。力学输出、临时 Fourier 场和 Ritz 位移系数均可从这些输入重算，不提交大数组。

## 3. 规定相位路径：两级积分、0.1° 能量和力矩

    python scripts/phase_mechanics.py --cache "$Q151_CACHE" --out "$Q151_OUT/phase-coarse" --nt 256 --order 2 --direct
    python scripts/phase_mechanics.py --cache "$Q151_CACHE" --out "$Q151_OUT/phase-coarse" --nt 256 --order 2 --direct-only --reference revolution --phases 0,45,90
    python scripts/phase_mechanics.py --cache "$Q151_CACHE" --out "$Q151_OUT/phase-fine" --nt 512 --order 4 --direct
    python scripts/phase_mechanics.py --cache "$Q151_CACHE" --out "$Q151_OUT/phase-fine" --nt 512 --order 4 --direct-only --reference revolution --phases 0,45,90

输出包括完整 0–360°/0.1° CSV、能量谐波、连续角度优化力矩峰、直接积分、表面热点和 144 个壁厚误差组合。每个自然形、厚度模式与方向的参数都在 JSON 记录中。独立相位谱审计可以只用标准库和已提交的 CSV 重算：

    python scripts/check_phase_spectrum.py

其运行 46729639370 的源码为 d5a42112d1b088e7353d5129b863d6a6bef97ef4，输出 results/phase_spectrum_audit.json 记录投影范围、截断尾和噪声项；不把这个离散谱核验当作连续壳稳定性证明。

第一轮运行是 46709564962，原计算源码为 330d45e32dd5148665a903919da37d2f45266dbc。源恢复失败的两个作业没有参与报告数值；后续用原档案恢复修复并重跑了需要的算例。

## 4. 全相位应变/应力与独立极值

    python scripts/phase_surface_envelope.py --cache "$Q151_CACHE" --out "$Q151_OUT/surface-envelope" --checkpoint "$Q151_OUT/envelope-checkpoints"

独立计算 0–90° 的 901 个相位，按精确镜像和 180° 周期扩展到 3601 行；不在相位之间插值。粗、细分别取原 855 个肩跨度的二分/四分站点与 1°/.5° 初搜索材料角，再作 .1° 材料角候选精查。两面均计算，帽也单独搜索。每个胜出点用原 jets 回读；576 个独立点交叉核验 Fourier 重采样的应变与应力。CSV 存搜索层面的极值，八个固定相位的连续局部精化另记 JSON，不混成连续上界。

独立联合搜索的运行命令是：

    python scripts/independent_refinement.py --cache "$Q151_CACHE" --out "$Q151_OUT/hotspot_audit.json"

hotspot_audit.json 记录两级搜索站数、相位角对、源结点、精化状态和一侧导数。它与全相位表独立，故报告保留两套证据。最终扫描 Actions 为 46715502967，源码 aea054046006848468fbb1e70c2246b5cb61cb1f。

## 5. 夹持与释放

以下单个入口与第二轮 Actions 的九个矩阵作业相同：

    python scripts/run_refinement.py --cache "$Q151_CACHE" --out "$Q151_OUT/held-main" --case held-main

可选 case 为 held-narrow、held-main、held-wide、angle-only、a90-both、a90-one、a90-free、revolution-enriched、release-medium。完整命令会打印到日志；配置见 run_refinement.py。第二轮 run 46713691421 的源码为 5698e89dfe47e1263895e5d98c57f4ebf5b88e45。

A90 的三个实际低阶候选来自第一轮 release-fine artifact 15523140543，ZIP SHA-256 bca5320504152174b3538cc7bc62b2aacbb86b585285b73d3bf10052dcadbefe。每种支撑只提取对应的实际保存位移，先嵌入大空间，再进行独立扰动。reference-mode 是固定的自然形差 Cartesian 试位移，幅值自由；它增加一个物理容许方向，不更改能量定义或夹持边界。

两端固定的全瓣控制还独立比较 K48 与 K64：

    python scripts/run_final_checks.py --cache "$Q151_CACHE" --out "$Q151_OUT/held-high-order" --case held-high-order

该入口先计算 K48/M14、再以已保存每相位形状延拓到 K64/M16，分别使用 (n_s,n_u)=(40,128)/(56,160)。held_peak.py 对同一个保存场沿全部原肩跨度重新用 G2/G4 积分，分开记录 Ritz 空间误差与积分误差。它还能保留源结点、过渡带、材料测地位置和两物理表面的峰值。不要把最后一个输出文件存在、优化器 success 或总作业 success 自动等同于所关心局部极值已收敛；阅读每条余力、网格差、模式差和报告可信度表。

更高阶续算使用原 K64 已保存场，先在同阶抛光，再延拓到 K80/M18、K96/M20；每个阶段保存状态，梯度条件和相邻两级能量/力矩/峰值差单独记录：

    python scripts/run_held_ultrafine.py --cache "$Q151_CACHE" --out "$Q151_OUT/held-ultrafine"

输入为 run 46715502967 / artifact 15525146814，ZIP SHA-256 53cdc11e163e033dc65ed211f69df3a7b6e3f0354b433098b024040e1461c2f5。使用相同保存场上的原跨度 G4，避免把积分改变混入基空间收敛。原 K64 的 900 次迭代截断不算最终收敛。续算 run 为 46720253136，源码 56b95c3bd1989349f3b7f86a690c35db1058c21a。

该次K80/K96虽完成，但仍有原投影余力超标；后续保持同一约束与接受门槛，以解析Hessian作用及Newton/Krylov抛光：

    python scripts/run_h150_polish.py --cache "$Q151_CACHE" --out "$Q151_OUT/held-polish-K80" --K 80
    python scripts/run_h150_polish.py --cache "$Q151_CACHE" --out "$Q151_OUT/held-polish-K96" --K 96

对应run46743470285，源码d668f8874c7011b867d10476c495d52e560e0f06。源工件为46720253136 /15538386624，ZIP SHA-256为39860511516c97eb2b417e5a8b0a82e2e177ae46968d3e0e6fbd7972b2a60d07。末态必须同时核对原投影余力、S/C约束、面积比及相邻级原跨度G4量，不能只用Newton方法名宣称收敛。

指定的三种夹片适配环预加载路径用完整原跨度重新积分，不依赖最优支路：

    python scripts/held_preload_path.py --cache "$Q151_CACHE" --out "$Q151_OUT/held-preload" --checkpoint "$Q151_OUT/preload-checkpoints"

它同时算 G2/256 与 G4/512、三宽度和 19 个相位，输出 CSV 和独立峰值/积分误差 JSON；同属 run 46720253136。

在 K48 全瓣控制的 45°、90° 实际基态上，低阶横向及破镜面对称探针入口为：

    python scripts/run_transverse_check.py --cache "$Q151_CACHE" --out "$Q151_OUT/held-transverse"

原保存场为 run 46713691421 / artifact 15523774544，ZIP SHA-256 73892779b92b54edaee1d594db659ce4e53ca60835feba124a852d00e369f9e4。检查 K12/16、Cartesian 角阶 0–3、约束切空间 Hessian、方向差分与有限幅正负扰动。run 46718637047，源码 774cd645fb21b91aac20cff4285c4b4d960cf4ed。不能把此有限模态检验写成完整无限维壳的稳定性证明。

旋转自然形 Y 与 q151 保持同一个长度换算；其天然高度不同。把 q151 两极片严格保持在原位置时，另作：

    python scripts/run_reference_clamps.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held"

它比较初始瓣幅方向的两网格解析导数，以及 K24、K32、不对称扰动和小瓣初值的释放。此边界条件的自然 Y 零能态不可直接达到，必须与全自由的 revolution-enriched 分开解释。对应 run 46726262173，源码 878b3f26fa73a05c61b9b631aeece4cb593258e6。从该次实际 K32 状态继续作更高阶自然 B 双夹持检查：

    python scripts/refine_reference_clamps.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-refined"

对应 run 46729156350、源码 28bfdb4044bf17c267d289e0dc313547d7271d15。逐级比较同一个原跨度 G4/256 回读的能量和两面峰量；自适应序列为 K40、56、72、88、104，完整接受规则在脚本和 adjacent-reference-held.json。它检验的是自然 B 的夹持释放，不和自然 A 的受控转相支路混为一组。

旧C²试形额外约束夹缘外侧曲率迹，K104仍未通过局部峰值目标。C¹局部样条续算允许独立外侧二阶迹，保持位移与转角固定；按顺序运行并复用前一级真实保存状态：

    python scripts/refine_reference_clamps_edge.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-edge" --k 40
    python scripts/refine_reference_clamps_edge.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-edge" --k 56
    python scripts/refine_reference_clamps_edge.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-edge" --k 72
    python scripts/refine_reference_clamps_edge.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-edge" --k 88

对应run46743339795，源码35377c8540204154a0bdb94b700d4e588fbd2f5c。局部网格12→24→48→96与全局空间联合加密；接受记录须与后续固定局部网格的独立全局检验一起解释，不把联合差值当作两类误差各自的界。

联合加密在K56/24单元与K72/48单元达到目标后，保持接受态的局部结点及全局/局部角阶不变，单独把全局径向阶数增加到K104，并作完整角域低阶非对称探针：

    python scripts/crosscheck_reference_clamps_edge.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-edge-crosscheck"

对应run46749608839、源码5e63944290fda2e288e71b1b99f8578f07c76acc。脚本先核上游接受状态、原run.json和NPZ完整哈希，再在同局部网格上回读全域与夹缘两侧峰量；它也说明折叠对称积分的未投影gradInf不能当成全域驻点余力。

严格夹片破坏相位中性的指定预加载路径另算：

    python scripts/reference_clamps_preload.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-preload"

对应 run 46732313601、源码 7fd1c19db971e97d0f3e653c7ad9f482eee2c2e1。用一次全域自然 B 形成能作为绝对基线，仅在夹片外过渡环对十九个相位重积分；独立四阶方向差分和余弦谱核对相位力矩。输出为给定路径，不是完全松弛的支路反力。

该路径的第二尺度及谱峰也可完全脱离大场、只从已提交小CSV独立重建：

    python scripts/scale_reference_clamp_path.py

脚本先验证原运行CSV的SHA-256，再从baseline.json和geometry_audit.json计算同一长度缩放c，按c²Um+Ub生成十九节点和DCT-I余弦系数。results/reference_clamp_d150_scaling.json记录两个积分级的H150/D150能量、相位矩、.01°谱峰采样及全部来源哈希。该脚本只用Python标准库，源码提交e3bf16859701bf66b8e63688cdf2377ef795dc00；输出不是独立平衡优化。

整体直径名义 D150 的独立释放直接运行：

    python scripts/run_d150_release.py --cache "$Q151_CACHE" --out "$Q151_OUT/d150-release"

对应 run 46733204233、源码 4562ea0c1f13fe426bb27edce243095e9ee4f2e9。此尺度指 q151 初态的直径区间中点；自然 B 继续使用同一个绝对缩放，不能独立再改成相同高度或直径。以 H150 坐标表示时真实能量为 c²Um+Ub，c=0.8268001397202，物理坐标乘c、表面弯曲应变除c；实际壁厚仍为0.6mm。释放片附加系数和自然形方向附加系数是无量纲，只有普通 Cartesian 位移系数带毫米。

D150保持原赤道二阶瓣幅时的独立两级平衡另用：

    python scripts/run_held_d150.py --cache "$Q151_CACHE" --out "$Q151_OUT/held-d150" --source 46720253136:15538386624:39860511516c97eb2b417e5a8b0a82e2e177ae46968d3e0e6fbd7972b2a60d07 --levels '80,18,80,192;96,20,96,224'

对应run46743470377，源码d668f8874c7011b867d10476c495d52e560e0f06；[run_request_d150.json](parameters/run_request_d150.json)原样保留输入和级别。源H150场只作热启动，其中未达残差门槛的状态不会被当成D150平衡。此命令重新优化c²Um+Ub，并以物理缩放的原几何jets和真实.6mm厚度核对两级结果。

所有非线性运行的完成与收敛状态以 REPORT 及原 JSON 记录为准。

## 6. 原机械工件过期时，从本地重新生成温启动

以下入口均由已经核验的原q151几何重新计算，不依赖重新制作一份“看似原始”的ZIP。按各段给出的冻结源码提交执行；Q151_CACHE是原几何的绝对缓存路径，Q151_OUT是本次重算的绝对输出根目录，沿用第1节依赖和单线程环境。记录新生成NPZ的实际SHA-256，并与正式run.json的成员哈希及报告数值比较。不同平台浮点或归档元数据可能使字节不同；新场与新ZIP不能冒充旧artifact。原研究几何工件的恢复条件仍见第2节。

### 6.1 自然 A 的初始释放与实际候选加密

在源码330d45e32dd5148665a903919da37d2f45266dbc执行第一轮：

    for hold in both one free; do
      python scripts/release_driver.py --cache "$Q151_CACHE" --out "$Q151_OUT/release-fine" --level fine --hold "$hold" --same-preload --angles 15,45,75,90,89.5,90.5
    done

中等级的生产命令将两处fine改成medium。只重建低阶90°候选时可仅保留 --angles 90；原循环的每个初相位独立初始化。在源码5698e89dfe47e1263895e5d98c57f4ebf5b88e45，对上述三个实际重建的90°场分别续算：

    for hold in both one free; do
      state="$Q151_OUT/release-fine/q151-${hold}-fine-s28-u96-k8-m10-w0.05-P1-seed0-ANone-a90.npz"
      args=(--cache "$Q151_CACHE" --out "$Q151_OUT/a90-$hold" --hold "$hold" --same-preload --a90-enrichment --reference-mode --angles 90 --resume "$state" --hessian positive)
      python scripts/release_driver.py "${args[@]}" --level fine --basis 24,10
      python scripts/release_driver.py "${args[@]}" --level extra --basis 32,12 --phase-offset .5 --seed 881
    done

这两次都从同一实际低阶候选出发；第二个命令加入规定扰动并扩大空间，不能误说成只把首个加密终态再作小扰动。

### 6.2 自由自然 B 的候选与加密

在同一第二轮源码执行：

    python scripts/run_refinement.py --cache "$Q151_CACHE" --out "$Q151_OUT/revolution-enriched" --case revolution-enriched

该入口从几何生成未扰动K8/M10、自由自然B的0°候选，随后嵌入K24/M14；K32/M14另从q151形直接开始，不依赖首轮B的NPZ。若重放第一轮另外两组B工况，在首轮源码执行：

    python scripts/release_driver.py --cache "$Q151_CACHE" --out "$Q151_OUT/revolution-fine" --level fine --natural revolution --hold free --angles 0,45 --seed 881 --hessian all
    python scripts/release_driver.py --cache "$Q151_CACHE" --out "$Q151_OUT/revolution-fine" --level fine --natural revolution --hold free --angles 0 --start-lobe 0.1 --hessian all

它们不是第二轮未扰动的K8候选，不能混用生成身份。

### 6.3 受控支路与横向检验的两种 K48 来源

横向检验使用第二轮5698e89dfe47e1263895e5d98c57f4ebf5b88e45的五个前进相位0/30/45/60/90。先由第5节的run_refinement.py --case held-main从几何重建，然后在源码774cd645fb21b91aac20cff4285c4b4d960cf4ed执行：

    state48="$Q151_OUT/held-main/heldPathPositive-extra-s40-u128-k48-m14-w0.05-centralEven-fullLobe-forward"
    mkdir -p "$Q151_OUT/held-transverse"
    python scripts/held_transverse.py --cache "$Q151_CACHE" --inputs "$state48-45.npz" "$state48-90.npz" --probe-K 12,16 --width .05 --step .05 --out "$Q151_OUT/held-transverse/held_transverse.json"

高阶K64的另一路K48使用三个前进相位0/45/90。在源码aea054046006848468fbb1e70c2246b5cb61cb1f执行：

    python scripts/run_final_checks.py --cache "$Q151_CACHE" --out "$Q151_OUT/held-high-order" --case held-high-order

它直接从几何生成K48、K64以及原跨度G2/G4核验。在源码56b95c3bd1989349f3b7f86a690c35db1058c21a继续：

    u="$Q151_OUT/held-ultrafine"
    mkdir -p "$u"
    p64='heldPathPositive-extra-s56-u160-k64-m16-w0.05-centralEven-fullLobe-forward'
    p80='heldPathPositive-extra-s80-u192-k80-m18-w0.05-centralEven-fullLobe-forward'
    p96='heldPathPositive-extra-s96-u224-k96-m20-w0.05-centralEven-fullLobe-forward'
    python scripts/run_held_ultrafine.py --cache "$Q151_CACHE" --out "$u" --solve-level 64 --template "$Q151_OUT/held-high-order/$p64-{deg}.npz"
    python scripts/run_held_ultrafine.py --cache "$Q151_CACHE" --out "$u" --solve-level 80 --template "$u/$p64-{deg}.npz"
    python scripts/run_held_ultrafine.py --cache "$Q151_CACHE" --out "$u" --solve-level 96 --template "$u/$p80-{deg}.npz"
    for k in 64 80 96; do
      case "$k" in 64) pat=$p64;; 80) pat=$p80;; 96) pat=$p96;; esac
      python scripts/held_peak.py --cache "$Q151_CACHE" --inputs "$u/$pat-90.npz" --width .05 --source-knots --integrate-order 4 --grid 256,96,256 --out "$u/held_K${k}_G4.json"
    done

这里重建的是原未完成驻点门槛的K80/K96各45°/90°场；它们分别作为H150驻点抛光与D150独立重优化的起点。D150原路线不能偷偷改用已经完成H150抛光的另一个初始场。

### 6.4 自然 B 的固定片初始场与 C² 前代

在源码878b3f26fa73a05c61b9b631aeece4cb593258e6从原几何生成低阶固定片释放：

    python scripts/run_reference_clamps.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held"

在源码28bfdb4044bf17c267d289e0dc313547d7271d15，以刚生成的唯一K32前进终态继续；下列每一步直接指定本地state，不调用历史ZIP恢复：

    b32=( "$Q151_OUT/reference-held/k32/"*-a0.npz )
    test "${#b32[@]}" -eq 1
    test -f "${b32[0]}"
    prior="${b32[0]}"
    for k in 40 56 72 88 104; do
      python scripts/refine_reference_clamps.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-refined" --step solve --k "$k" --state "$prior"
      prior="$Q151_OUT/reference-held-refined/B-clamped-K$k.npz"
      python scripts/refine_reference_clamps.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-refined" --step audit --k "$k" --state "$prior"
    done

后继C¹链使用其中的真实C²-K40场。高阶C²结果仍保留作被改进的比较路线，不能因新入口可以重建就将其未通过的峰值改判为收敛。 这组solve/audit命令的范围是重建温启动与K40–K104逐级G4，不会自行生成G4-K32.json、full-residual-K*.json或adjacent-reference-held.json；完整历史余力与相邻判定回执见第5节的原入口及已提交结果。后面的B交叉检查明确读取已提交的六份历史C²小JSON，因此这些历史汇总文件不是本地续算的缺失依赖。

### 6.5 明确本地身份的后半链适配器

在包含提交8dd3f8e9f936c6425f78694842134b89c34d824e的最终工程源码中，用 [local_replay.py](scripts/local_replay.py) 接续前代目录。它仅替换历史入口的输入恢复函数，沿用原数值内核、控制量、优化预算和接受门槛。每种工况用独立的新输出目录；输入保持只读。每条命令加 --check-only 就只核验真实NPZ/JSON的尺寸、相位、物理尺度、前代驻点条件与SHA-256，不进行求解或写入。

先完成两个尺寸的C²驻点：

    python scripts/local_replay.py h-polish --K 80 --input "$Q151_OUT/held-ultrafine" --cache "$Q151_CACHE" --out "$Q151_OUT/held-polish-K80"
    python scripts/local_replay.py h-polish --K 96 --input "$Q151_OUT/held-ultrafine" --cache "$Q151_CACHE" --out "$Q151_OUT/held-polish-K96"
    python scripts/local_replay.py d-control --input "$Q151_OUT/held-ultrafine" --cache "$Q151_CACHE" --out "$Q151_OUT/held-d150"
    python scripts/local_replay.py d45 --input "$Q151_OUT/held-d150" --cache "$Q151_CACHE" --out "$Q151_OUT/held-d150-45"

D150的原起点仍是未H抛光的前代，而非把H150终态直接作尺寸换算。D45在原门槛下继续K112，必要时再K128；读取D150-45-adjacent.json的实际结果，不能把程序已退出等同于峰值通过。

两种物理尺度的90°受控边缘各自计算：

    python scripts/local_replay.py controlled-edge --size H150 --input "$Q151_OUT/held-polish-K96" --cache "$Q151_CACHE" --out "$Q151_OUT/H150-controlled-edge"
    python scripts/local_replay.py controlled-edge --size D150 --input "$Q151_OUT/held-d150" --cache "$Q151_CACHE" --out "$Q151_OUT/D150-controlled-edge"
    python scripts/local_replay.py controlled-trace --size H150 --input "$Q151_OUT/held-polish-K96" --edge-input "$Q151_OUT/H150-controlled-edge" --cache "$Q151_CACHE" --out "$Q151_OUT/H150-controlled-trace"
    python scripts/local_replay.py controlled-trace --size D150 --input "$Q151_OUT/held-d150" --edge-input "$Q151_OUT/D150-controlled-edge" --cache "$Q151_CACHE" --out "$Q151_OUT/D150-controlled-trace"

前两条联合求解12/24局部单元与原全局自由度；后两条在同一物理尺度与同一真实C²前代的24单元状态上作48/96局部单元的定点检查，并按原逻辑跳过不需要的下一档。适配器强制核对E24记录的C²输入SHA与本次 --input 的真实状态相同。

自然B的C¹与独立交叉检查为：

    python scripts/local_replay.py b-edge --input "$Q151_OUT/reference-held-refined" --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-edge"
    python scripts/local_replay.py b-cross --input "$Q151_OUT/reference-held-edge" --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-edge-crosscheck"

每个本地输出目录的local-replay-inputs.json记录“locally recomputed”身份及本次实际输入哈希；它不伪造原运行号或ZIP。B交叉检查保留工程包中六份已提交的原C²-G4小JSON作为历史比较基准，实际新C¹相邻量、固定局部网格K104与184维检查仍由本次保存状态计算。

[输入适配验证回执](results/local_replay_validation.json)来自提交d990cabe33dfb4deed2c9d5cac53695be8955b18：六份真实工件、九组check-only输入组合、七个原入口的恢复调用契约均已核查；测试在首个数值内核前截停，**没有声称又重跑了一遍高阶数值解**。各新机器求解仍需逐项满足报告的数值接受规则。

### 6.6 最后两类定点加密的本地前代

D150的45°控制态在原K112/K128续算中虽然已经驻点，表层峰仍未达到2%目标。因此从**实际完成的K128且accepted=false**的目录继续原门槛；若一次新的本地重算在较早级别已经通过，应保留该次真实判定，不伪造一个K128目录。以下命令对应源码1daeb711917cda6e68314ee64b75ae41b029d2b8：

    q45="$Q151_OUT/held-d150-45-extended"
    python scripts/run_d150_45_refinement.py --cache "$Q151_CACHE" --out "$q45" --previous-run parameters/run_request_d150_45_extension.json --previous-directory "$Q151_OUT/held-d150-45" --K 144
    python scripts/run_d150_45_refinement.py --cache "$Q151_CACHE" --out "$q45" --previous-run parameters/run_request_d150_45_extension.json --previous-directory "$Q151_OUT/held-d150-45" --K 160

第一条把前代K128的真实NPZ和完整D150-45-adjacent.json载入K144/M26；第二条优先使用同一新输出目录内保存的K144，且当前代已通过时直接跳过K160。指定 --previous-directory 时，参数文件只提供冻结的前代级别及恢复契约，不下载或伪造原工件。重放正式原工件路线时省略 --previous-directory：脚本核验15550296794的ZIP、K128 NPZ和摘要三组完整SHA-256后继续。正式运行46767031361与早先46753526125分开记录，不能把K128未通过的峰值改写为成功。

自然B在固定局部48单元时已完成独立全局K104核验；以下另固定全局K104/M16、局部角阶12，单独细化局部径向至96及必要时192单元。源码1b2a1c26c298a7ad840a24aba3f58d55197b139b：

    python scripts/refine_reference_clamps_radial.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-radial/E96" --elements 96 --previous-directory "$Q151_OUT/reference-held-edge-crosscheck"
    python scripts/refine_reference_clamps_radial.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-radial/E192" --elements 192 --previous-directory "$Q151_OUT/reference-held-radial/E96"

第一次的本地前代就是第6.5节b-cross生成的实际K104/E48目录；脚本验证全局/局部阶数、原局部结点、系数维度及对应JSON。第一次若省略 --previous-directory，则核验并恢复正式15542817719工件。第二次只在E96的radial-convergence.json未通过时继续，E96通过则不再求解。每一级同时优化原全局系数和新的局部系数，比较总能、全球及夹缘环带两面有符号峰/VM、全部单侧迹；不把局部网格加密误说成仅改变积分点。正式云运行46761461471与没有产出平衡态的本地SIGKILL中断分开记录。

### 6.7 本次 D150 接续与独立固定端 B

新接续源码从 `1d238e3146ee71f64c96b2cf61b4f0cc491476a9` 起提供多步长 Hessian 作用核对；原 h=2e-4 的中心差分误差仍单列保留，另以两个连续 Richardson 值各自与解析值、彼此的偏差均不超过2e-5才通过。原投影驻点和能量/面峰门槛不变。该轮 Actions 使用 `OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4 OMP_NUM_THREADS=1`；重放早期来源时仍按其单线程参数。

D45使用第6.6节同一实际K128入口，初始转移场另存 `D150-start-K*.npz/.json`，其存在不表示已驻点。失败时另有 `D150-interruption-K*.json`，完整差分曲线以 `HELD_HESSIAN_FD` 结构化行保留在日志，成功曲线也写入每轮Newton回执。原失败run46767031361不能因诊断改进而追记成功。 续作run46838663799仍未找到原门槛要求的稳定Richardson窗口，七步数据完整保留；后续仅把诊断上端扩至h=.0128/.0064/.0032，总计十个半步长，原h=2e-4和所有阈值不变。

新run46841947055的实际K144已驻点但未过面峰门槛，原字节中途JSON另保存在 `results/runs/46841947055/held-d150-45-K144-checkpoint/`，不冒充完整作业终态。每个物理面的全域与夹圈峰可独立核对：

    python scripts/check_d45_face_peaks.py results/runs/46753526125/held-d150-45/D150-K128-G4.json results/runs/46841947055/held-d150-45-K144-checkpoint/D150-K144-G4.json --out "$Q151_OUT/D45-face-comparison.json"

该入口核两份G4原回执SHA及共同参数，分别记录八项绝对应变/VM和十二项有符号/VM。后继K160或更高阶可替换为其真实前后两份G4文件使用同一入口；不能只检查跨两面的包络。

诊断器可单独复现：

    python scripts/check_held_hessian_audit.py --cache "$Q151_CACHE"

它核对精确多项式、故意偏置的Hessian及原几何上的低阶可行场，不重新求解任何已接受平衡。解析作用、跨作业探针区别及实际对照见 [Hessian核对说明](notes/d45_hessian_audit.md)。

原run46841947055的K160在导数预检停止，无K160驻点。后续只从其已存的真实K144终态接K160，前置步长再增加 .1024/.0512/.0256，原十步与所有数值门槛均保留。实际输入契约在 [run_request_d45_next.json](parameters/run_request_d45_next.json)，绑定最后完整工件15590678570、正式run.json、K144状态及独立旧K128 G4回执；工件内的K160-start不作驻点使用。

    python scripts/continue_d45_faces.py --cache "$Q151_CACHE" --out "$Q151_OUT/D45-next" --previous-run parameters/d45_continuations/K144_to_K160.json

每次仅从真实驻点继续一个相邻级别，K160后必要时才继续K176、K192。原全域门槛与两物理面全域/夹圈的maxabs应变及VM八项须同时通过才停；十二项有符号极值同时保存作诊断。当前严格工件入口的 `--previous-directory` 接受与官方前代逐字节一致的本地成员，输出目录须另设；跨平台自行重算的浮点前代另记实际身份，不应冒充这些官方哈希。 新增互斥的 `--regenerated-directory` 接受独立重算的真实前代；它核对实际几何的D150比例、原厚度与G4网格、连续级别、系数/相位、保存的余力及各份小回执一致性，记录本次实际SHA，不赋予官方Actions身份。完整命令见 [本地重算接续](notes/D45_LOCAL_REGENERATION.md)，三项输入验证见 [小回执](results/d45_regenerated_input_validation.json)。这些验证没有重算旧平衡。K144→K160请求冻结在 `parameters/d45_continuations/K144_to_K160.json`；活动 `run_request_d45_next.json` 可指向后续真实级别，不替代历史请求。

新的G4后处理默认批量查同一SciPy球谐表，加 `--scalar-g4` 可恢复原逐项读场；原求解器及其梯度保持不变；`held_peak`原来已按120环构建基，再按12环读场。高阶生产基矩阵与切片六项jets的等值检查见 [小回执](results/d45_high_order_g4_basis_check.json)，可运行：

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/check_d45_g4_basis.py --out "$Q151_OUT/d45-basis-check.json"

K128→K144的共同积分点、极值点归属和观测环变化另可重建：

    python scripts/check_d45_k144_sampling.py --cache "$Q151_CACHE" --k128-directory results/runs/46753526125/held-d150-45 --out "$Q151_OUT/d45-k144-sampling.json"

D90从真实E96直接继续，先验证输入，再按需细化：

    python scripts/extend_controlled_d90.py --cache "$Q151_CACHE" --out "$Q151_OUT/D90-E192" --elements 192 --check-only
    python scripts/extend_controlled_d90.py --cache "$Q151_CACHE" --out "$Q151_OUT/D90-E192" --elements 192
    python scripts/extend_controlled_d90.py --cache "$Q151_CACHE" --out "$Q151_OUT/D90-E384" --elements 384 --previous-directory "$Q151_OUT/D90-E192"

已有本地E96可给前两条加 `--previous-directory "$Q151_OUT/D150-controlled-trace"`；实际身份、四成员哈希与嵌套B样条传递核验见 [D90接续说明](notes/D90_REPLAY_CONTINUATION.md)、[验证脚本](scripts/audit_d90_edge_transfer.py) 和 [小回执](results/d90_e96_e192_transfer.json)。E192通过则E384记录跳过，两个已接受的H150工况不重复求解。 原受控摘要另作全部物理面逐项核对：

    python scripts/check_controlled_faces.py results/runs/46755455380/held-trace/C1-controlled-comparison.json results/runs/46760602972/held-trace/C1-controlled-comparison.json --out "$Q151_OUT/controlled-face-traces.json"

此入口先核原run.json哈希，再比较全部24个面/半球/固定或自由侧的有符号应变和VM条目。零分母另核绝对变化，保留原固定侧VM小于1e-8 MPa的条件。新D90摘要使用相同命令另核；不得用跨面包络代替各面极值。 正式E192已接受的独立回读为：

    python scripts/check_controlled_faces.py results/runs/46838663806/held-trace-E192/C1-controlled-comparison.json --out "$Q151_OUT/D150-E192-face-traces.json"

run46838663806的实际ZIP与全部5个成员哈希均核验通过；E384已按条件跳过，不需要重跑。 每个物理面的全域和夹圈峰值可从已存G4小JSON独立比较，无需重新解壳：

    python scripts/check_controlled_face_peaks.py results/runs/46755455380/held-trace/C1-E48-peak.json results/runs/46755455380/held-trace/C1-E96-peak.json --out "$Q151_OUT/H150-face-peaks.json"
    python scripts/check_controlled_face_peaks.py results/runs/46760602972/held-trace/C1-E96-peak.json results/runs/46838663806/held-trace-E192/C1-E192-peak.json --out "$Q151_OUT/D150-face-peaks.json"

该标准库入口先核两份峰值JSON的原run.json哈希与共同积分参数，分别比较两面、两区域的绝对主应变/VM八项，并保留全部12项有符号应变/VM相邻差。

D150自然B固定片是补齐第二尺度的新平衡计算，从真实H150 K72/E48只作热启动，所有后继级别均接前一实际D150状态：

    for stage in K72 K104 K136 E96 E192; do
      python scripts/solve_reference_d150.py --cache "$Q151_CACHE" --out "$Q151_OUT/reference-held-d150" --stage "$stage"
    done

若初始历史工件到期，可给第一个K72命令另加 `--h150-seed "$Q151_OUT/reference-held-edge/C1-K72.npz"`，其余命令不加；该种子应来自第6.5节实际完成的K72/E48，不能用任意重命名NPZ。固定局部48单元先核全局K72→104，未过才136；固定已选全局阶再核E48→96，未过才192。求解器在H150归一坐标中把膜系数乘c²，独立原跨度G4把位置和位移系数乘c回读真实D150物理量；两项能量分解另作直接核对。`d150-B-convergence.json` 同时保存全局、径向两个接受标记。原始归一求解器输出中的面应变只作诊断，报告物理面峰取 `physical-G4.json`。输出不覆盖H150结果。 原几何上九点、完整状态系数及非零膜信号的独立换算核对可用：

    python scripts/check_reference_d150_scale.py --cache "$Q151_CACHE" --out "$Q151_OUT/d150_reference_scale_check.json"

此检查不做平衡优化；方法与完整前代说明见 [D150 B 复现笔记](notes/D150_B_REPLAY_CONTINUATION.md)。 原H150三态与D150三态的每物理面面积峰，另按 [逐面回放说明](notes/FIXED_B_FACE_READBACK.md) 从实际存场只读重建；入口为 `scripts/fixed_b_face_readback.py`，不调用优化器。批量与原逐阶球谐查表的等值核对见 [小回执](results/fixed_b_harmonic_lookup_check.json)。

### 6.8 H150/45° 的验收范围修正与必要接续

原run46743470285的K80/K96控制记录中，45°能量、相位矩及驻点已核；原两份G4只读了90°。新run46862625861从两个真实45°NPZ只读重建共同G4，不优化旧状态。两级面峰未通过原2%标准，比较保存在 [comparison.json](results/h150_45_replay/comparison.json)。独立重读可用：

    python ../scripts/resume_a1252693/recover_artifacts.py --out "$Q151_CACHE" 15537799450 15541145852
    python scripts/check_h150_45_frozen.py --cache "$Q151_CACHE" --out "$Q151_OUT/H150-45-readback" --K 80
    python scripts/check_h150_45_frozen.py --cache "$Q151_CACHE" --out "$Q151_OUT/H150-45-readback" --K 96
    python scripts/check_h150_45_frozen.py --out "$Q151_OUT/H150-45-readback"

正式新接续使用已提交读场的原字节和实际K96状态：

    python scripts/continue_h150_45.py --cache "$Q151_CACHE" --out "$Q151_OUT/H150-45-K112" --request parameters/run_request_h150_45.json --K 112

参数绑定两份读场run.json、四份G4/source及上述比较的完整SHA；`--check-only`只核输入。原H150的膜/弯曲系数和HeldPath定义保持，G4默认使用已验证的批量球谐，`--scalar-g4`可回到原逐项后处理。K112以后只在原驻点与各项比较尚未共同通过时继续相邻级别；没有重算K80/K96或已接受90°。 正式run46863831316最终在K160→K176通过：G4能量差0.0280273%、相位矩差0.0234834%、逐面必需八项最大1.4403544%、投影余力4.89918348e−6；K192按条件跳过。最终完整字段与工件核验见 [K176审计](results/H150_45_K176_final_audit.json)，较小有符号诊断与必需门的区分保持原定义。完整后继及本地独立重算路线见 [H15045接续说明](notes/H150_45_REPLAY.md)。

## 7. 汇总及图像

在已检出官方小数值回执的工程目录直接运行：

    python scripts/build_summary.py

此入口重建正式小回执的汇总，并逐个核对 run.json 中已有的输出 SHA；它不是跳过来源核验的任意数据导入器。需要把汇总另存时可加 --out "$Q151_OUT/summary"。--coarse/--fine 可指向搬到其他位置的同一套正式回执；它们须保留 run.json。重新跑 phase_mechanics.py 得到的新机器浮点结果，应与官方表在报告误差范围内比较，不能用伪造运行清单让它冒充原回执。

hotspot 默认取工程目录 results/hotspot_audit.json，可用 --hotspot 指向独立重算的热点表。公开汇总只存已核过的 flat17 必需比较值；原始来源是原复现包 work/mechanics/smooth_phase_n288.json。v2 汇总不接受 --flat17-json 参数。正式汇总由 run 46724617539、源码 f9e75d38c7bf19b704d2c45004e7a9767f70f884 生成；results/summary_run.json 记录输出 SHA-256。

    python scripts/plot_report.py --cache "$Q151_CACHE" --results results --hotspots results/hotspot_audit.json --out "$Q151_OUT/figures"

绘图由实际几何 jets、相位 CSV 和热点 JSON 生成，不调用生成式图片工具。四张完整 PNG 已在 figures/，分别给材料相位、能量/力矩/谐波、应变/应力热点、尺寸壁厚筛查。

相位图由专用作业46741083717（源码f9a88049c3c5556e033da71073d529d797ae6bb0）核对后更新；下栏明确画外部驱动力矩 dU/dα，两个3601点序列与正式CSV逐点相同。results/plot_run.json记录四个输入、绘图源及PNG的SHA-256；最终相位PNG为159297字节，SHA-256 5cac6fc7601282381deacace7921f9af8311c9eacd6240786bdca4a25b453ee3。

原自然A严格固定片的规定路径也可作第二尺度能量重加权：

    python scripts/scale_held_preload_d150.py

该入口先核run46720253136两份原回执的SHA，再按c²Um+Ub重建19个相位/三种过渡环宽的D150能量；不求解平衡，不按比例缩放膜弯混合的峰应变。结果为 [held_preload_d150_scaling.json](results/held_preload_d150_scaling.json)。

最后的控制工况汇总只读取小JSON，不再求解或读取大场：

    python scripts/control_cases.py --out "$Q151_OUT/control-cases" \
      --h45 results/runs/46863831316/held-H150-45-K176 \
      --d45 results/runs/46866644043/held-d150-45

以上命令从48份小JSON重建全部六个已通过工况；两45°均指定正式K176目录，入口拒绝仍未过驻点或峰值门槛的目录。它分开保存原C²的K80/K96全域及历史夹圈差、固定K96的C¹局部E差，以及B两条独立加密轴，不把这些层次合并成未经计算的联合误差保证。两45°另输出十二项有符号/VM的最大辅助诊断；H150的较小内夹圈拉应变峰相邻差2.0242551%，保留该数而不改变原必需验收逻辑。CSV采用LF行尾。

K160→K176的实际输入另冻结于 `parameters/d45_continuations/K160_to_K176.json`，使用与K144→K160相同的单级入口；活动参数只是当前指针。该阶段保持已验证的13个差分步长及原门槛，不重算K160；正式K176已通过，因此没有K192请求。

## 8. 小文件与来源检查

REPORT 是工程结论；notes 保留模型细节、失败/截断路线及材料出处。results/runs/<run>/<case>/run.json 给出源码提交、参数化文件名和每项输出哈希，JSON 中的优化器余力及稳定性指标保留原始值。运行工件中的 NPZ、临时 Fourier 缓存及编译产物不进入 git。小 JSON/CSV 与 PNG 是用户要求的可审阅结果，单文件 <5 MB；超过 1 MB 的文本数据先 gzip。

公开库根与课题 README 每次 pull 后核对；本工程受用户明确范围约束，不写研究 README、QUEUE、HANDOFF 或研究会话文件。工程目录之外、仓库 .github/workflows/ 下的配套工作流仅用于本工程的已授权计算，变更记录放在本工程 RUN_LOG。


## 9. 已完成计算的工作流归档

全部25份本工程临时YAML在计算终止后按原字节保存到 [workflows/](workflows/ARCHIVE.md)，随后从仓库活动 `.github/workflows/` 移除。归档索引逐项保存冻结来源提交、原路径、Git blob和SHA-256；不会删改其他课题或会话的工作流。归档生成器及其使用方法见 [归档说明](workflows/ARCHIVE.md)。

这是关闭时的工作流快照；重现某次历史运行时，以该次 `run.json` 的 `source_sha` 检出当时的脚本、参数和原工作流，不能默认归档的最后版本等于所有历史版本。例如：

    git show 62b03441ce716d8fbb8486aaa92bdbbf9cdba5a7:.github/workflows/mechanics-q151-h150-45-7a71d21b.yml

原工件过期时使用本文件所列真实本地重算路线，并记录新生成场的实际SHA。旧失败、已接受级别与跳过级别的来源身份均保留；没有把重算产物冒充原Actions工件。


## 10. Mech-q151-c813950b-20261202 自由壳瓣幅与方位

运行 [46932471762](https://github.com/Rogerhu12/math-research-public/actions/runs/46932471762) 使用源码 `dd670fab43ae540d38a6ab700c108bdb835ac27b`。冻结参数文件的 SHA-256 为 `d1c8ab93da5bb4459a33e6c3ca5de60cdb4e5e8cd46a39841dcd05e67e6e9257`。矩阵含 60 项定幅路径和 12 项只控方位往返。两组都覆盖 H150 的 0.1、0.2、0.4、0.6、0.8 mm 和 D150 的 0.6 mm。各结果尚待逐项验收。[完整参数及任务标签](parameters/amplitude_batch_c813950b.json) · [求解入口](scripts/run_amplitude.py)

**重现正式批次中的一个任务。** 从第 1 节的工程目录运行下列命令，沿用其 Python 环境、单线程 BLAS、外部 `Q151_CACHE` 和 `Q151_OUT`。第 2 节恢复的三项几何输入可直接复用。两个只读源码工作树分别冻结生产和后来加入的积分审计；首次创建后可沿用。

```bash
Q151_ENGINEERING=topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
Q151_PRODUCER=dd670fab43ae540d38a6ab700c108bdb835ac27b
Q151_AUDITOR=1bfbc49b3e3dbd8466a3ba2b8a2079b0bd17aaad
git worktree add --detach "$Q151_OUT/polar-source" "$Q151_PRODUCER"
git worktree add --detach "$Q151_OUT/qa-source" "$Q151_AUDITOR"
Q151_SOLVE="$Q151_OUT/polar-source/$Q151_ENGINEERING"
Q151_QA="$Q151_OUT/qa-source/$Q151_ENGINEERING"
Q151_LABEL=H150-h060-P-F24-L24x32-a30
Q151_LOCAL="$Q151_OUT/polar-local/$Q151_LABEL"

python "$Q151_SOLVE/scripts/check_amplitude_readback.py"
GITHUB_RUN_ID="local-c813950b-$(date -u +%Y%m%dT%H%M%SZ)-$Q151_LABEL" \
    python "$Q151_SOLVE/scripts/run_amplitude.py" --cache "$Q151_CACHE" \
    --parameters "$Q151_SOLVE/parameters/amplitude_batch_c813950b.json" \
    --case H150-h060 --level P-F24-L24x32 --mode fixed --alpha 30 \
    --out "$Q151_LOCAL/q151-output" --states "$Q151_LOCAL/q151-states"
```

表中 `jobs` 的 `case/level/mode/alpha/angle_step/label` 对应同名工况选择和独立输出目录。重现往返时，取相应 `cycle15` 标签，使用 `--mode cycle --angle-step 15`，省去 `--alpha`。固定方位为 0、30、45、60、90°，在每条射线上各从满幅和近 B 两端延拓，保存 13 个指定幅值。只控方位时保持 `S=0, C≥0`，沿自然 A 的实际前态从 0° 到 180° 再返回。两侧极帽的集体均值给六个整体刚体规范，极距可变；每态保留 `frame_proper` 及刚体轨道秩。集体规范与材料控制环均按 1024 个周向点建立。[规范与控制环实现](scripts/amplitude_free_spline.py)

两级分别为 `P-F24-L12x16` 与 `P-F24-L24x32`，共享 24 阶相位族基函数，紧致初始求解的源节点抽样间距分别为 8、4。正式驻点在相同物质坐标上校正。正权积分保留肩的全部 855 个原跨度，加入共同的 48 级子午样条断点和帽上对应断点，每跨用 Gauss 4，圆周固定 64 个单元，每单元 Gauss 4。另用含原节点和共同断点的径向搜索、512 个均匀角搜索表面峰值。两套节点规则各记 SHA-256。定幅用六规范加两个谐波等式，只控方位在正幅时用六规范加一个方位等式，零幅端另查单边互补。原跨度余力门槛为 $2\times10^{-5}\sqrt{\mathrm{N\,mm}}$；切线惯性在对应容许空间计算。[共同积分与峰值搜索](scripts/amplitude_native_quadrature.py) · [原跨度校正](scripts/amplitude_native_polish.py) · [独立读场量定义](notes/AMPLITUDE_READBACK.md)

**同一组系数的 G4→G6 核对。** 下面用上述本地复现目录。核对原云端工况时，可先下载对应任务工件，并把 `Q151_POINT` 指向解压后的根目录：

```bash
Q151_POINT="$Q151_LOCAL"
# 核对运行 46932471762 已发布的该任务工件时执行以下两行
# gh run download 46932471762 --repo Rogerhu12/math-research-public --name "q151-amplitude-c813950b-$Q151_LABEL-46932471762" --dir "$Q151_OUT/polar-cloud/$Q151_LABEL"
# Q151_POINT="$Q151_OUT/polar-cloud/$Q151_LABEL"

Q151_RECEIPT="$Q151_POINT/q151-output/H150-h060_P-F24-L24x32_a30_from_A.json"
GITHUB_RUN_ID="local-c813950b-$(date -u +%Y%m%dT%H%M%SZ)-G4-G6-$Q151_LABEL" \
    python "$Q151_QA/scripts/amplitude_quadrature_audit_c813950b.py" \
    --cache "$Q151_CACHE" --receipt "$Q151_RECEIPT" --states "$Q151_POINT/q151-states" \
    --index 0 6 12 --soft-mode --out "$Q151_OUT/G4-G6-$Q151_LABEL.json"
```

`--index` 是回执 `records` 的零基下标；该 `from_A` 例取 $C/C_0=1,0.6,0$。脚本核对三项几何输入、系数 SHA、基与控制签名、实际幅值及已存 G4 读场的规则哈希。默认沿原有分区将子午和角向 Gauss 同时从 4 升到 6；加 `--angular-only` 可单独核对角向。两级分别保存正权节点峰，另对同一 G4 径向搜索与 512 角峰值网格读场。输出包括能量分项、膜及两侧表面应变、VM、反力、力矩、原跨度驻点余力与相邻差。`--soft-mode` 额外比较 G4 最软模式在两套积分下的 Rayleigh 商；G6 的完整切线惯性仍须单独求。总能和驱动力矩相对差限 1%，其余物理量 2%，接近零时列绝对差。积分、相邻试形空间、幅值及角步长各自核对。[同场积分审计脚本](scripts/amplitude_quadrature_audit_c813950b.py)

小回执位于 `results/amplitude_c813950b/runs/46932471762/<label>/`，其中 `run.json` 记录源码与文件哈希，各路径回执记录程序、参数、三项几何输入及各态系数 SHA。校正前后场各留哈希，最终 `state.sha256`、`native_readback.state_sha256`、`native_polish.state_sha256` 应相同。位移系数只在任务的 `q151-states/` 工件与本地外部目录，云端工件保留 5 天。工件到期后可按产生回执的源码、参数重算，并使用新回执记录重算场的实际哈希。物理验收状态以报告列明的逐项核对为准。


### 10.1 保存原生场的厚度重读与空间差异

固定几何重读使用源码 `ba75cd5651227ff8dc56f1089092c85d5b457148`。运行46938303361的首个原生零幅工件为15641571684，ZIP SHA-256为 `94bc5977bba5550239c5770aeafa557579119b04c93492a4f1bbcd1200e78c2a`；其中 `first_native.json` 的SHA为 `f45c3828621e1a494199c69b900b91010a219b87ec0439fb12e062bf8c843065`，实际574维场SHA为 `25c6df9172d083430b6c85e5f1ede83d4fd02aebf38e7cddd029b1de23cf30d4`。按第10节同样的方法检出固定源码到外部目录，恢复原几何并下载、解包该工件后可执行：

```bash
python "$Q151_READER/scripts/amplitude_fixed_field_thickness_c813950b.py" \
  --cache "$Q151_CACHE" --receipt "$Q151_FIELD/first_native.json" \
  --states "$Q151_FIELD/states" --index 0 --out "$Q151_OUT/fixed_geometry_thickness.json"
python "$Q151_READER/scripts/amplitude_phase_distance_c813950b.py" \
  --cache "$Q151_CACHE" --receipt "$Q151_FIELD/first_native.json" \
  --states "$Q151_FIELD/states" --index 0 --out "$Q151_OUT/phase_and_B_distance.json"
```

读取器先核实际NPY及来源身份，再用共同正权材料点独立重读。第一项的五个厚度保持同一几何场，不求五次平衡；第二项保留材料标签，只作正确刚体配准，不优化名义方位。实际已执行的云回执位于 `results/amplitude_c813950b/runs/46938303361/H150-h060-P-F24-L12x16-S32-a30-native-recovery/oneoff_ba75_saved_readback_c813950b_*`，外层记录原始小结果的SHA。[五厚CSV](results/amplitude_c813950b/fixed_geometry_h060_alpha30_zero_amplitude_thickness.csv) · [读回含义与限制](notes/AMPLITUDE_READBACK.md)

正式H150/0.6 mm、30°的两原工件分别为15644268669（L12，ZIP SHA `43bdc66ee3e4e854e7556d81e6700e6300b01374ed90d7cc5090fe93ec28dc09`）和15647780086（L24，ZIP SHA `5a5b294c18844ddd58187a971ad80a3628dbc7376d779619480707e89d026285`）。两向各13点的逐项空间比较先从四个原回执独立计算，公式及实际执行的ECMAScript函数一并保存于 [原空间门](results/amplitude_c813950b/official_h060_a30_original_space_gate.json)。其中14个合格状态对已显示空间门未过；不把有26个记录或图已生成当作26个点都验收。

### 10.2 从原生平衡前态继续的方位循环

原72项中的cycle由compact前态推进，再逐点作原生校正，保留为候选记录。它们不能替代每一步都从前一个原生平衡状态出发的准静态历史。独立串行入口为 `scripts/amplitude_native_cycle_c813950b.py`，分段封装为 `scripts/amplitude_cycle_segment_c813950b.py`；参数、源码、几何、控制、父场及180°转向状态均核身份，不通过重置闭合循环。

| 串行计算 | 冻结数值源码 | 参数与软件来源 |
|---|---|---|
| H150/0.6 mm，两空间的首段 | `acc8b37ef68a63144b8880ae27609d954f0f36a9` | `amplitude_native_cycle_H150h060_L12_s075_first_c813950b.json`、对应L24文件；实际运行46948623547、46949320372 |
| H150/0.1、0.2、0.4、0.8 mm及D150/0.6 mm，两空间的首段 | `f92840498a5bd4726cc983abe683612c1039e204` | [十条明确请求](parameters/amplitude_native_cycle_remaining_first_queue_c813950b.json)；实际行为QA见原fold主机46933018738的 `continuation_selfcheck_f9284049_c813950b.json` |

十条请求分别推送，不合并成一个push事件；各自唯一run_id保留独立的 `q151-c813950b-native-cycle-<run_id>` 工件。首段实际参数随工件保存为 `launch_request.json`。每段最多新增10个接受点或在250分钟的完整步边界封存；这不是把不完整段称为完整往返。续段填写上一段 `resume_run_id`，从其经过哈希核验的 `segment.json` 和系数恢复，同源、同参数继续。完整执行配方由运行对应提交下的 `.github/workflows/mechanics-q151-native-cycle-segment-c813950b.yml` 冻结。

新版本只在明确启用 `strict_zero_alias=true` 时复用零幅平台：必须是本条轨迹的真实已验前态，且整个待走角区间内均满足严格的射线互补与固定双谐波正切线条件。不能把另一条固定幅径的零端塞入轨迹；边界力近零、负力或无法确认稳定时仍运行原校正器。该改动有完整正反链的软件核对，仍不能代替实际空间及角步收敛。两条既有acc8首段保留原源码；之后只通过第10.6节的显式时期迁移继续，旧状态与来源不改写。

### 10.3 仅恢复未通过状态和非嵌套空间细化

12个原L12失败态的恢复由 [不可变请求](parameters/amplitude_native_retry_H150h060_L12_a30_c813950b.json) 锁定原ZIP、两份完整回执、14个已过态及12个失败态。运行46960908826只校正失败态，源为 `84454bd3208850ce73edf7686bcb82398c504cc6`；已过场只核NPY后复用。包装器逐行保留原生场的真实run/source和父SHA，另列打包来源。四项实际软件门的回执SHA为 `48b4e81a8f69808a7e2b089a2d39e996840484e154aba79902847507900b0554`，不是物理收敛结论。[恢复入口](scripts/retry_amplitude_native_c813950b.py) · [身份与混源封包](scripts/package_amplitude_native_retry_c813950b.py)

第三级零幅单场试验46961473814冻结 `b12c86175c1abcac29da3103269ece02bc61310f` 和 [L48参数](parameters/amplitude_l48_zero_pilot_c813950b.json)。它从L24原生场 `88ef75de37ce12d4b6825600922c4a4d1fc48b0040088f868a8835834182cd98` 转到9070维L48，方向预条件的stride为16，正式G4/N48物理节点不变。由于极点解析一阶谐波的支撑变化，现有两空间不是严格嵌套；位置拟合后须核六组材料jet、约束、原场能量重放与转入差，再在新空间独立松弛。原生驻点、真H惯性、共同自然态H范数、同场G6及角向峰网加密分别记录，未做的门明确pending。[单场脚本](scripts/amplitude_l48_zero_pilot_c813950b.py) · [冻结工作流模板](workflows/mechanics-q151-l48-zero-c813950b.yml)

### 10.4 只读汇总和图像再生

运行46960791275冻结源码 `5eb18645a01b5e05cf1d930c699dfa04e29d75d8` 及 [后处理参数](parameters/amplitude_original_spatial_report_c813950b.json)，只读取四个实际原回执、来源清单与已接受原规定族参考数据，不读取大数组、不求平衡。它先运行混来源拒收检查，再用Python汇总，并在总能、膜能、弯曲能的各自量程内绘图。结果目录固定为 `results/amplitude_c813950b/official_h060_a30_python/`；每个输出均带数据及生成源码的身份。该运行当前的完成与验收状态以实际回执为准。[生成脚本](scripts/amplitude_original_spatial_report_c813950b.py)


### 10.5 跨运行器的实际积分坐标与续段身份

同一源码、NumPy/SciPy版本和规则名称不一定生成相同字节的坐标。原72批已配对的78态实际使用正权 `f9cf5654…`、峰网 `87a973e4…`；H150/.6两级原生串行首段则使用正权 `0fc668e2…`、配置峰网 `69eda69f…`。后两者不因配置相同而被写成前一组。只规定方位的首段没有实际执行峰搜，配置峰网身份不等于已测峰应变。

实际差异已限定到17个近极分段点中的第14个：原值 `1.7782794100389227e-6` 与另一机的 `1.778279410038923e-6` 相差一个binary64 ULP；三次并入根及其余分段原值保留。这个诊断只涉及已观察到的两组网格，不保证其他运行器也只差此项。[独立审计源码](scripts/amplitude_cap_recipe_audit_c813950b.mjs)（0da0ff91）用完整三帽轴及其余六轴哈希核对，记录在 [0fc参数和审计](results/amplitude_c813950b/native_cap_parameters_0fc_c813950b.json)；其SHA256为 `248218a66b2d0d33c771b4e83b6ce599d7018abfd5d47cb6fdecdde1e19388bf`。

原机46938303361在21:04:08 UTC实际执行只读提取，3.569秒、exit0；[20参数原始回执](results/amplitude_c813950b/runs/46938303361/H150-h060-P-F24-L12x16-S32-a30-native-recovery/oneoff_native_cap_parameters_c813950b_parameters.json) SHA256为 `024c75d9c807127d7f3f875a2eb4cef5c1845a73d8ba7239aefa327f113b218a`。只有17个近极分段点与3个并入点作为普通JSON数值保存，JSON往返后重新生成全部正权/峰坐标，并精确命中原九轴和两个组合哈希。完整三帽轴NPZ只留原运行artifact，SHA256 `bc7bc0d256c09c23ffc792972df18865998ae090e11800592a04a159138fff23`，7378 B。这个只读步骤没有读壳系数数组，也没有新求平衡。

`amplitude_exact_axes_bridge_c813950b.py` 先检查前段每个已接纳态的系数、读回、切线及实际轴身份；目的机原样生成不一致时，只能用已声明的20参数或原轴工件恢复，再逐轴精确核对。若仍不匹配，先停止而不进入数学计算。配置变更、错误工件、不同父态和错误切线均拒绝。物理G6属于独立积分加密：当前入口从已验原20参数直接重建帽分段，先完整重放G4，再在同一分段上生成G6；其实际运行与收敛门分别报告。

实际软件检查冻结220e8c69，在原fold主机46933018738的 [小回执](results/amplitude_c813950b/runs/46933018738/fold-H150-a30-P-F24-L12x16/continuation_selfcheck_220e8c69_c813950b.json) 中两个入口均exit0；回执SHA256 `17f1cd583071a643ec2f606eb8025720e268514e9724f8899fa712c7a64c1a7b`。这是软件制造检查与坐标敏感度检查，不替代真实壳的空间/积分/临界厚度门。独立执行：

```bash
python scripts/check_amplitude_exact_axes_bridge_c813950b.py --out "$Q151_OUT/axes_software.json"
python scripts/amplitude_fold_coordinate_residual_c813950b.py --self-test --out "$Q151_OUT/fold_sensitivity_software.json"
Q151_CAP_ORIGINAL=results/amplitude_c813950b/runs/46938303361/H150-h060-P-F24-L12x16-S32-a30-native-recovery/oneoff_native_cap_parameters_c813950b_parameters.json
Q151_CAP_OTHER=results/amplitude_c813950b/runs/46967981171/peak-H150h060-L24-a30-f0/cap_axes_native.json
node scripts/amplitude_cap_recipe_audit_c813950b.mjs "$Q151_CAP_ORIGINAL" "$Q151_CAP_OTHER" "$Q151_OUT/native_cap_parameters_0fc.json"
```

原生峰回读46957811584、46967981171的失败记录保留，前者已成功的compact峰定位不重算；仅原生场88ef75de…的修复回读为46973166624（请求53d9a8d）。L48第一次46961473814止于网格身份检查，没有9070维驻点；20参数修复后的单场续跑为46973500651，请求f8d0125f、封装冻结0ab4425a，原数学driver/参数仍绑定b12c8617。两项新运行的实际结果以随后保存的小回执为准，排队和软件门通过不构成物理验收。

原生串行小表由 `amplitude_serial_small_c813950b.py` 从同一已接纳journal和两方向规范回执提取，不打开系数数组。字段分别记录系数来源、写入来源、当前角反力读回来源；严格零幅别名保留旧系数来源，180°转向保留同态读回来源。它区分配置峰网与实际峰搜，且不授予空间/角步收敛。每个 `*_i` 列引用同文件哈希字典；原详回执及artifact保留，小表只方便追踪真实已算序列。


### 10.6 已封存父场的接续与共同网格局部加密

[完整命令和来源](notes/AMPLITUDE_NATIVE_CONTINUATION_REPRO_c813950b.md)补充真实终止工件、不可变源码、局部执行编号和图表的固定数据版本。L48单场46973500651已有原生驻点及同场积分核对，但相邻空间门仍失败；局部加密47002812056从同一真实场作精确结点插入，在共同N96的G4/G6上分别核两级平衡，不能把传场准确当成物理收敛。

原8条折叠的211个状态已按官方工件逐个核验；唯一接续为46997330822、47001639212、47002812090，数学源码均冻结afad9d25816e1c064f73c6166780c1a23c99e35b，三个终止清单分别绑定实际父场和正厚度窗口。方位粗首段46948623547的8态封包已产生唯一b81后继47008393513；细首段46949320372也已封存，续段仍须通过原包与迁移身份门。完整循环、临界厚度和相邻空间验收均以真实返回数值为准。

182个固定幅点与46个原生前缀点的PNG使用源码2cd2a4688909b7be04a9e60ba7fb806ff87b35d1、固定数据7adf174b51663279a26d59e76d51b4996bb598ba生成；不要将继续变化的运行回执混入旧图请求。原生封包结束发布保留原字节，只在临时目录派生结束小表。


同幅双厚度的标量竞争场核对见 [松弛能量缩放](notes/AMPLITUDE_RELAXED_SCALING_c813950b.md)：入口 `amplitude_relaxed_scaling_c813950b.py` 按冻结四回执和26对原场计算重权能量、不重新积分；相邻空间未通过的标记保留。

## 11. 自由瓣幅与腰部滑动接触补算

本节对应会话 `Mech-q151-4f20805d-20261202` 和 REPORT 第11节。它与第4节的逐点固定工况采用不同边界；不要用旧夹具解替代新手持解。旧已接受结果直接读小回执。新增状态的运行完成、断点恢复成功、驻点通过与物理收敛分别报告。

### 11.1 源码、输入和参数

输入恢复使用 [SOURCE_RECOVERY_4f20805d.md](notes/SOURCE_RECOVERY_4f20805d.md) 的四个实际字段和完整 SHA-256。与第1节一样，在仓库外建缓存，设置准确的 Python 导入路径或使用工作流中逐文件检出的来源助手，然后：

```bash
export Q151_CACHE=/tmp/q151-source-cache
export Q151_GRID=/tmp/q151-grid-cache
export Q151_OUT=/tmp/q151-mechanics-output
python scripts/recover_inputs.py --cache "$Q151_CACHE" --archived-basis
```

原始 ZIP 下载凭证只从命令行/环境或 Actions secret 传入，不能写入脚本、参数或回执。使用对应运行 `run.json` 的 `source_sha` 检出源码；活动参数只是下一批指针，不能据此重建历史运行。冻结批次为 `parameters/extension_jobs_4f20805d_{initial,second,third,smoke,fourth}.json`，工作流的字节副本在 `workflows/mechanics-q151-extension-4f20805d.yml`。该新工作流仍在执行，与第9节已归档关闭的旧25份工作流分开。

### 11.2 手持完整循环与独立读回

以下是第二壳级 H150/0.6 mm 固定指距、另一端自由的完整算例；其他三种边界和0.2/0.4/0.8 mm采用第三批参数中的实际 argv：

```bash
python scripts/contact_run_4f20805d.py \
  --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT" \
  --readback-nr 24 --readback-nt 128 --readback-order 4 --hotspot-rounds 2 \
  --budget-minutes 300 -- \
  --h .6 --gap fixed --end free --nr 16 --nt 128 --K 12 --M 8 \
  --contact-radial 48 --contact-angular 1536 --penalty 128 --step 5 \
  --gtol 2e-5 --maxiter 2000 --restarts 3 --stability all
```

`cycle.json` 和 `states.npz` 在每个实际加载/释放态后原子保存，恢复时核对参数、模型源码哈希和完整角度前缀。预算耗尽时保留明确 incomplete 状态及实际已算字段，不补造末段。独立读回入口 `contact_readback_4f20805d.py` 可分批读任意已保存状态；原生积分回放先确认同一系数，再提高积分/热点分辨率。连续接触面积和穿入峰使用 `contact_geometry_4f20805d.py --cycle ... --states ... --indices 0,1,3,8,9,17,36,72 --n 24 --out ...`，随后 `--n 48`、`--n 96`；比较两指垫，保留窗口是否完整、原始优化器状态与独立梯度曲率核对。不要用已接受的连续几何读回替代壳空间/罚参数收敛。

`contact_stagger_4f20805d.py --cycle ... --states ... --angles 90,360` 将同一原场分别在原接触积分与半个角向单元平移后的积分重新平衡、释放，再比较终态和去掉已知刚体零模的剩余谱。平移的是数值积分点，不改变球心、材料或接触律。该入口保留完整最小特征值、半步核对和精确双球心连线旋转的有限转动能差；没有把物理中性模丢掉后冒称整个状态严格正定。

### 11.3 幅值曲线、方位往返与折叠

第四批中的联合路径例子为：

```bash
python scripts/free_paths_run_4f20805d.py \
  --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --out "$Q151_OUT" \
  --budget-minutes 300 --readback-nr 64 --readback-nt 128 -- \
  --case H150:.6 --grid 64,128,25,5 --kind all \
  --angles 0,30,45,60,90 --intervals 24 --step-deg 2.5 \
  --histories both --stability endpoints --maxiter 1000
```

`--kind all` 在同一壳/预条件矩阵上计算幅值路径与循环，分别产生两个小 JSON/CSV。`--checkpoint-dir` 下的状态带父系数哈希、参数和源码签名；`from-full`、`from-revolution` 与正反循环各保留正确父链。只允许从真实前态续算。`--smoke` 重放已有状态并断言全部精确恢复；不能把这个软件测试当作网格收敛。

`free_paths_readback_4f20805d.py --path <path.json> --checkpoint-dir <out/states> --cache ... --grid-dir ... --nr ... --nt ... --order ... --out <readback.json.gz> --csv <readback.csv>` 先验证保存字段身份与父链，再在独立节点读膜能、弯曲能、两物理面、精确赤道谐波以及受约束余力。原生产空间保持不变，读回不会重新最小化已存场。运行46929352562只独立抽读两类各前两个状态；四态中仅自然零态通过全局观测与独立余力门，其他三态明确不是工程验收结果。

实际折叠入口示例：

```bash
python scripts/amplitude_folds_4f20805d.py \
  --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" \
  --grid 64,128,25,5 --angle 90 --seed-h .024 --seed-c .9 \
  --h-bounds .001,1.3 --checkpoint-dir "$Q151_OUT/states" \
  --out "$Q151_OUT/fold.json"
```

输出径向反力、消元切线刚度、固定截面稳定性和厚度两侧实际括区。初值及区间不构成结果；局部求根失败、边界命中或相邻阶不通过都保留。`amplitude_nested_probe_4f20805d.py` 是固定网格下的嵌套径向自由度诊断，用实际容许下降来定位遗漏方向，不用它代替折叠收敛。

### 11.4 汇总、极值和图

`amplitude_profiles_4f20805d.py` 读取路径和循环小 JSON；`amplitude_extrema_4f20805d.py` 根据真实约束反力再求解谷/峰，稀疏网格端点反力与能量割线不相容时细分，避免漏掉一对极值。`amplitude_cycle_refine_4f20805d.py` 从实际保存的跳变前态分别做2/4/8倍局部步长细化，不能通过强制重置闭合循环。

相邻验收分别使用 `amplitude_compare_4f20805d.py` 与 `contact_compare_4f20805d.py`。`contact_summary_4f20805d.py --base . --out results --figures figures` 只汇总实际小回执并核哈希；当前两张L1手持图含16条轨迹、1168个加载态，明确标注 PROVISIONAL。`amplitude_plots_4f20805d.py` 从指定实际路径/折叠文件生成 PNG 和逐点 CSV，图来源清单保存数据、源码和 PNG 的 SHA-256。第11节尚未通过的量不得仅因图已生成而改为已收敛。

扩展工作流只提交小 JSON/CSV/PNG 和生成哈希；NPZ/NPY只作5天临时 Actions 工件，过期后依冻结源码/参数重建并记录新生成哈希，不冒充原工件。每个文件仍须小于5MB；本工程没有PDF。


### 11.5 相位试函数采样与加载步长分开

`--family-step-deg 5` 可传给自由路径、折叠和接触循环入口；联合批处理时放在末尾的 `--` 后。省略时默认15°，继续准确恢复旧系数映射。实际富集角列表进入路径签名和接触参数，独立读回按保存的列表重建。`phase_enrichment_4f20805d.sampler_audit` 对每一个归一化附加场跨肩/帽及两半壳验证映射和伴随，阈值1e−7；这是场传递一致性门，不替代工程的2%相邻门。原始2.5°集合已在这一门失败，不用于新结果；加载步长2.5°仍可与通过的5°试形集合组合。

局部相位诊断的精确命令在 `notes/AMPLITUDE_PHASE_RESOLUTION_4f20805d.md`。手持两状态软件检查保存为 `results/contact_phase_basis_smoke_4f20805d.json` 及配套独立读回gzip，其中自然态通过、5°态仍未通过物理积分门；只有代码和映射经核实。第五批使用 `parameters/extension_jobs_4f20805d_fifth.json`；`extension_jobs_4f20805d_family5_full.json` 是保留的未来参数，存在该文件不表示已启动或接受。

连续接触区小汇总可直接执行 `python scripts/contact_footprint_summary_4f20805d.py --out /tmp/footprint.json.gz`，入口核对保留的小输入报告、两份实际生产源码文本和全部源哈希，重建原始小汇总；不读取任何大数组。它只证明H150/0.6mm两种指距、各八个已存态的读回精度，没有改变壳空间或验证整圈。

#### 原存场转入较丰富的相位空间

`scripts/amplitude_phase_transfer_4f20805d.py` 读取原路径JSON、原父链NPZ及可选官方run.json；同积分/同球谐阶数下通过逐个原始增广场的系数递推转入5°空间。先不松弛，验证原网格与独立材料点的六组jet、能量、刚体规范及谐波，再读新允许方向的余力。`--relax-sections`只修正实际指定的固定瓣幅截面，并记录校正前后的真实能量和完整横向谱。方位循环仍从自然A连续追踪。[完整命令及四份真实回执](notes/AMPLITUDE_PHASE_RESOLUTION_4f20805d.md#把已存平衡场转入较丰富的相位基)。

### 11.6 保存场的独立复核与严格轴角控制

第八至第十三批以前的逐条复现、两条固定间距真实检查点和早期失败原文已移至 [补算复现历史](notes/REPRO_EXTENSION_HISTORY_4f20805d.md)，保留全部命令、来源和验收范围。以下保留近期入口；历史归档不改变任何已存数值或已接受结果。

### 11.18 已返回结果的实际复现、K25余项和工作流修复（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.19 K25两轴读场及局部角步、源分片驻点纠正（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.20 四厚度归档与90°源分片平衡（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.21 四厚度同场换权与实际第十四批（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.22 实际接触切空间与30°保存场连接（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.23 完整切线的等价块组装与手持覆盖表（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.24 固定指距两端条件的完整实际往返（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.25 第十五批：接触算子核验与源分片折点（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.26 可恢复F90固定路径读场和K25单位差分布（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.27 H150 0.8 mm的已返回原生路径（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.28 第十六计算批：实际接触前缀与源积分路径（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.29 第十七计算批：固定同步端真实续算和D150首次接收（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.30 第十八计算批：实际握持父场的源积分与源折点空间核对（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.31 第十九计算批：真实释放断点与F90必要读场（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.32 第二十计算批：真实源父场、K41和首次K25归档接收（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.33 第二十一计算批：留手边界、完整分类与必要空间续算（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.34 第二十二计算批：手持空间加密与原门口径（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.35 第二十三计算批：真实手持峰的源校正与相邻相位空间（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.36 第二十四计算批：局部误差定位、实际折点和握持真峰（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.37 第二十五计算批：真实80°峰校正与相位场圆周核对（4f20805d）

本节原命令、参数与当时状态完整保存在[复现步骤11.18–11.37原记录](notes/REPRODUCE_HISTORY_1118_1137_4f20805d.md)。

### 11.38 第二十六计算批：实际手持接触轴、局部经线与30°源中心（4f20805d）

本批原命令、源身份和限制完整保留于[第26–36批原文](notes/REPRODUCE_batches26_to36_history_4f20805d.md)。

### 11.39 第二十七计算批：单个真相位方向与真实握持前缀（4f20805d）

本批原命令、源身份和限制完整保留于[第26–36批原文](notes/REPRODUCE_batches26_to36_history_4f20805d.md)。

### 11.40 第二十八计算批：真实薄折点的物量与临界方向位置（4f20805d）

本批原命令、源身份和限制完整保留于[第26–36批原文](notes/REPRODUCE_batches26_to36_history_4f20805d.md)。

### 11.41 第二十九计算批：接触罚、真实局部空间、同材料环与相位密度（4f20805d）

本批原命令、源身份和限制完整保留于[第26–36批原文](notes/REPRODUCE_batches26_to36_history_4f20805d.md)。

### 11.42 第三十计算批：两个原48环源中心与同场完整周向切线（4f20805d）

本批原命令、源身份和限制完整保留于[第26–36批原文](notes/REPRODUCE_batches26_to36_history_4f20805d.md)。

### 11.43 第三十一计算批：实际K16后继与原始归档（4f20805d）

本批原命令、源身份和限制完整保留于[第26–36批原文](notes/REPRODUCE_batches26_to36_history_4f20805d.md)。

### 11.44 第三十二计算批：独立空间与峰采样的实际后继（4f20805d）

本批原命令、源身份和限制完整保留于[第26–36批原文](notes/REPRODUCE_batches26_to36_history_4f20805d.md)。

### 11.45 原h.2同步断点的精确祖参数恢复（4f20805d）

本批原命令、源身份和限制完整保留于[第26–36批原文](notes/REPRODUCE_batches26_to36_history_4f20805d.md)。

### 11.46 第三十四计算批：真实源折点、采样修复和同场峰（4f20805d）

本批原命令、源身份和限制完整保留于[第26–36批原文](notes/REPRODUCE_batches26_to36_history_4f20805d.md)。

### 11.47 第三十五计算批：实际手持K24与真实L2路径段（4f20805d）

本批原命令、源身份和限制完整保留于[第26–36批原文](notes/REPRODUCE_batches26_to36_history_4f20805d.md)。

### 11.48 第三十六计算批：细指垫真实K16后继与原60°档（4f20805d）

本批原命令、源身份和限制完整保留于[第26–36批原文](notes/REPRODUCE_batches26_to36_history_4f20805d.md)。

### 11.49 第36批计划标签修复（4f20805d）

本批原命令、源身份和限制完整保留于[第26–36批原文](notes/REPRODUCE_batches26_to36_history_4f20805d.md)。

### 11.50 第三十七计算批：三个源折点实际后继与新增列稳定运算（4f20805d）

本批原命令、源身份与限制逐字保留于[第37–39批复现历史](notes/REPRODUCE_batches37_to39_history_4f20805d.md)。

### 11.51 第三十八计算批：真实周向、峰带与五条幅值支路后继（4f20805d）

本批原命令、源身份与限制逐字保留于[第37–39批复现历史](notes/REPRODUCE_batches37_to39_history_4f20805d.md)。

### 11.52 第三十九计算批：80°真实K20后继与原0.8 mm整圈归档（4f20805d）

本批原命令、源身份与限制逐字保留于[第37–39批复现历史](notes/REPRODUCE_batches37_to39_history_4f20805d.md)。

### 11.53–11.55 第40至42批复现历史（4f20805d）

这三批的原命令、来源、门槛与未通过数值逐字保存在[复现历史](notes/REPRODUCE_batches40_to42_history_4f20805d.md)。

### 11.56–11.58 第43至45批复现历史（4f20805d）

三个原段及全部参数、真实父、来源说明逐字归档于[第43至45批复现历史](notes/REPRODUCE_batches43_to45_history_4f20805d.md)，文件头给原片段字节数与SHA。既有验收不变。

### 11.59–11.61 第46至48批复现历史（4f20805d）

原命令、父场、SHA及当时验收范围逐字移至[第46至48批历史](notes/REPRODUCE_batches46_to48_history_4f20805d.md)。

### 11.62–11.63 第49至50批复现历史（4f20805d）

两批的原命令、父场和SHA逐字见[复现历史](notes/REPRODUCE_batches49_to50_history_4f20805d.md)。该段含末空行的SHA256为 `7455f218a1db85d68649b3ba4ae51bd57c48c084865c501978caff1aae7131ca`。

### 11.64–11.65 第51至52批复现历史（4f20805d）

原命令、工件、源入口和参数见[逐字保存的第51–52批说明](notes/REPRODUCE_batches51_to52_history_4f20805d.md)。原段SHA256为 `c5102a22d76475631586a27294427d961e95a9d176b795ab2d2b440d3afa0399`。

### 11.66–11.68 第53至55批复现历史（4f20805d）

[完整原命令、参数和来源](notes/REPRODUCE_53_to55_original_4f20805d.md)。

### 11.69–11.71 第56至58批复现历史（4f20805d）

[原命令、实际物理父与读取范围](notes/REPRODUCE_batches56_to58_history_4f20805d.md)。

### 11.72–11.73 第59至60批复现历史（4f20805d）

[原命令、父场和签名参数](notes/REPRODUCE_batches59_60_history_4f20805d.md)。

### 11.74–11.75 第61至62批复现历史（4f20805d）

[原命令、源工件与实际参数](notes/REPRODUCE_batches61_62_history_4f20805d.md)。

### 11.76–11.80 第63至67批复现历史（4f20805d）

[原参数、命令和来源逐字保留](notes/REPRODUCE_batches63_to67_4f20805d.md)。

### 11.81 第六十八批的去295°相位变分、同步返310°相邻场与12个中面峰（4f20805d）

两项计算分别从0.2 mm软指去295°的已存G3迭代场、0.8 mm固定同步返310°的已收K24/M8驻点继续。第一项在G5用实际势与余力校正839个允许方向；第二项保持两指零行程和七个控制行，在原1232个允许方向外增加576个周向方向。两项的全部参数、时限与原场回执见[独立请求](parameters/extension_jobs_4f20805d_batch68.json)。

由工程目录读取原始签名小件，重建本批三份结果：

```sh
node scripts/contact_phase_partial_reception_4f20805d.mjs . parameters/contact_H020_out295_signed_phase_G5_newton_4f20805d.json /tmp/q151-h020-phase-partial.json
cmp /tmp/q151-h020-phase-partial.json results/contact_H020_soft_out295_F7p5_first_actual_4f20805d.json
node scripts/contact_H080_return310_K24_reception_4f20805d.mjs . parameters/contact_H080_fixed_sync_return310_K24_M8_M12_4f20805d.json /tmp/q151-h080-return310.json
cmp /tmp/q151-h080-return310.json results/contact_H080_fixed_sync_return310_K24_actual_4f20805d.json
node scripts/receive_actual_membrane_peak_sampling_4f20805d.mjs . parameters/receive_H150_11_and_K81_saddle_peak_sampling_4f20805d.json /tmp/q151-12-midpeaks.json
cmp /tmp/q151-12-midpeaks.json results/H150_11_and_K81_saddle_actual_midsurface_peaks_4f20805d.json
```

H150的11个固定幅场与一个0.010 mm鞍的中面峰读取均复用已算256角，再加256个奇角节点，同时检查两半壳的赤道与原材料环。复现文件保留每个位形的签名、粗细峰及相对细值的差。

### 11.82 第六十九批的固定去75°罚参数与位移空间、30°实测折点（4f20805d）

0.4 mm、固定指距／自由下端、去75°从K24/M8、96×3072指垫、kp256的驻点继续。在相同六个上极片控制和两个零行程下把1233个允许方向增加至1809；旧场在新空间有超过原驻点门的余力时才校正。终态测完整截面，比较同网的膜峰和两面峰。[冻结请求](parameters/extension_jobs_4f20805d_batch69.json)。

原#72罚参数比较与#71原48环30°实际M7折点可分别重建：

```sh
node scripts/contact_received_fixed_penalty_field_4f20805d.mjs . parameters/contact_H040_fixed_out75_K24_kp256_M8_M12_4f20805d.json /tmp/q151-h040-penalty256.json
cmp /tmp/q151-h040-penalty256.json results/contact_H040_fixed_out75_K24_fine_pad_kp256_actual_4f20805d.json
node scripts/receive_original_ring_measured_angular_fold_4f20805d.mjs . parameters/receive_30_original48_K81_M7_center_4f20805d.json /tmp/q151-fold30-48-K81-M7.json
cmp /tmp/q151-fold30-48-K81-M7.json results/fold_30_original48_actual_K81_M7_center_received_4f20805d.json
```

30°的两套源折点方程、定幅截面、M5→M7厚度及幅值差、同级经向比较和双侧括区分别列在该折点回件中。

### 11.83 第七十批的压区角积分、固定材料首点和薄壳五条末段（4f20805d）

同一请求有三个独立作业，次序与[第70批冻结文件](parameters/extension_jobs_4f20805d_batch70.json)一致。每个作业的脚本、参数SHA和命令行均在该文件中。实算前先核各自的父场与工作坐标。

1. H150/0.6 mm固定指距去80°使用实际36个压区增量的4149维场，从已保存G5/512梯度读回，再以G5/1024的真实势能和梯度校正。G3/1024独立读同场，96×512同网面峰保留原比较。只有细场上的512梯度仍超门才增加一次2048角同场测量。[物理源、位形与压区归一](parameters/contact_H060_fixed_out80_M28_pressure_regions_G5_1024_4f20805d.json)。
2. H150/0.6 mm固定材料5°首点从自然A与当前解析F5种子起算。在实测三角坐标中核Y00平移、当前39列及独立原始字段。原膜、弯天然矩阵只接受同一2970维体部子阵。328个积分块新增其余39列，检查完整向量作用，再计算本级G3/G5平衡。Actions #62的几何与#73的当前三角坐标分别签名。[坐标参数](parameters/amplitude_canonical_F5_explicit_native_frame_4f20805d.json) · [首点物理计划](parameters/amplitude_H060_canonical_F5_explicit_frame_first_point_4f20805d.json)。
3. H150/0.1 mm的五条i23正幅历史各自接向同厚、同48环的公共零场。两个真实正幅生产档按各自Git blob、原结果、NPZ及位形核验，五支分别保留材料配准、相对入步变化和各源物量。[五条历史及公共零](parameters/amplitude_H150_h010_five_actual_i23_terminal_connections_4f20805d.json)。

三件实测摘要可由原始公开小文件逐字重建：

```sh
node scripts/contact_H060_80_footprint_reception_4f20805d.mjs . parameters/contact_H060_fixed_out80_M28_pressure_regions_G5_1024_4f20805d.json /tmp/q151-70-finger.json
cmp /tmp/q151-70-finger.json results/contact_H060_fixed_out80_M28_pressure_regions_actual_4f20805d.json
node scripts/receive_original_ring_measured_angular_fold_4f20805d.mjs . parameters/receive_45_original48_K65_M7_center_4f20805d.json /tmp/q151-70-fold45.json
cmp /tmp/q151-70-fold45.json results/fold_45_original48_actual_K65_M7_center_received_4f20805d.json
node scripts/receive_positive_fixed_path_suffix_4f20805d.mjs . parameters/receive_H150_h010_45_60_90_actual_i13_i23_4f20805d.json /tmp/q151-70-h010.json
cmp /tmp/q151-70-h010.json results/H150_h010_45_60_90_actual_i13_i23_received_4f20805d.json
```

### 11.84 第七十一批的薄壳正幅覆盖、五条零端连接与同角手持对照（4f20805d）

[两项冻结请求](parameters/extension_jobs_4f20805d_batch71.json)。第一项以0.2 mm的五个真实i23、各自前驱和同厚独立零场核五条材料连接。第二项在同一48环几何上分别恢复5个原生产档，场数30、22、10、33、55；以真实位形和先前60场逐项去重。恢复原G5/128能量与全梯度，加奇128后合成256点，重新投影至完整及保留控制空间。Actions按真实原整份清单的Git blob与字节数、NPZ、556块完整源累计及六组几何读数验身份。[五个i23与独立零](parameters/amplitude_H150_h020_five_actual_i23_terminal_connections_4f20805d.json) · [150个新读场的来源](parameters/amplitude_H150_two_thicknesses_remaining_150_source_angles_4f20805d.json)。

#73的两个手持小件保持官方UTF-8原文。0.4 mm软指的接触积分为96×3072，两场应变峰比较为48×512；0.8 mm固定同步的去返310°独立测量使用原两场和同一世界姿态。由工程根执行：

```sh
cmp results/runs/47250893159/extension-1-contact-H040-soft-out270-K24-M8-to-M12-on-fine-pads/output/ritz_summary.json results/contact_H040_soft_out270_K24_M12_fine_pad_received_4f20805d.json
cmp results/runs/47250893159/extension-1-contact-H040-soft-out270-K24-M8-to-M12-on-fine-pads/output/independent_h8_sync/sync_pair_small.json results/contact_H080_fixed_sync_K16_same_310_actual_pair_4f20805d.json
node scripts/receive_positive_fixed_path_suffix_4f20805d.mjs . parameters/receive_H150_h020_five_actual_i13_i23_4f20805d.json /tmp/q151-71-h020.json
cmp /tmp/q151-71-h020.json results/H150_h020_five_actual_i13_i23_received_4f20805d.json
```

### 11.85 第七十二批的软指M16与0.005 mm谷鞍（4f20805d）

[三项冻结请求](parameters/extension_jobs_4f20805d_batch72.json)。0.4 mm软指去270°从#73取得K24/M12完整场、两指行程和1811维谱。同控制增576个壳自由度，目标2387维。附读在同一外表面测两条正交弦的下凹与两组材料环二次拟合，分别给出自然形与持住形的差，并核到两球的间隙。[原场与指垫参数](parameters/contact_H040_soft_270_M12_M16_on_signed_fine_pads_4f20805d.json)。

90°、原64环、h=.005 mm的两项都沿原位形读材料场。K81/M5仅选真实鞍，保留已存256角峰值，补奇256及南北q=0和原环四条迹。K65/M7两实场各复用G5的556块原梯度、弯梯度和能量；重读2940维天然矩阵，经三个向量作用校对后只积奇128。合成256角的梯度检验固定截面和径向一阶条件。完整谱取原G3/128、G5/128各2932维固定截面。[K81单鞍](parameters/fold_a90_original64_K81_h005_actual_saddle_material_peaks_512_4f20805d.json) · [K65双场](parameters/fold_K65_M7_measured_a90_h005_material_angles_4f20805d.json)。

从工程根执行以下两组命令，可复现本批两个薄壁回件：

```sh
node scripts/receive_fixed_wall_pair_material_angle_4f20805d.mjs . parameters/receive_a90_original64_K81_h005_source_angles_4f20805d.json /tmp/q151-72-K81.json
cmp /tmp/q151-72-K81.json results/fold_a90_actual_K81_M5_common_h005_angular_received_4f20805d.json
node scripts/receive_M7_common_wall_escape_4f20805d.mjs . parameters/receive_M7_h005_K65_common_wall_4f20805d.json /tmp/q151-72-M7.json
cmp /tmp/q151-72-M7.json results/fold_a90_actual_K65_M7_common_h005_received_4f20805d.json
```

### 11.86 第七十三批的返零两种松手、五条D150定幅曲线与零端连接（4f20805d）

从工程根执行下面的命令，第一条用原生产目录内的五份签名文本重建K12/K16释放及材料滑动。其余命令从五个满幅、115个正幅后继和两个独立参考场生成CSV、汇总和图，保留原方位及前驱关系。

```sh
node scripts/contact_H020_released_actual_phase_reception_4f20805d.mjs results/runs/47228614340/extension-1-contact-H020-actual-return-zero-K16-two-releases-and-material-slide parameters/contact_H020_released_actual_phase_run66_4f20805d.json /tmp/q151-73-release.json
cmp /tmp/q151-73-release.json results/contact_H020_released_actual_phase_run66_4f20805d.json
node scripts/compile_D150_original48_five_fixed_C_curves_4f20805d.mjs . parameters/D150_original48_120_positive_fixed_amplitudes_4f20805d.json /tmp/q151-73-D.csv /tmp/q151-73-D.json
node scripts/plot_D150_original48_fixed_amplitudes_svg_4f20805d.mjs /tmp/q151-73-D.csv /tmp/q151-73-D.json /tmp/q151-73-D.svg
cmp /tmp/q151-73-D.csv results/D150_original48_120_positive_fixed_amplitudes_4f20805d.csv
cmp /tmp/q151-73-D.json results/D150_original48_120_positive_fixed_amplitudes_4f20805d.json
cmp /tmp/q151-73-D.svg results/D150_original48_120_positive_fixed_amplitudes_4f20805d.svg
```

[本批两项请求](parameters/extension_jobs_4f20805d_batch73.json)。第一项从K16真实松极原场恢复831个壳坐标、6个刚体姿态量和两腰指球心，沿负材料位移寻找首次势能上升前的最低采样点。先回放已归档七个位移，再以原Koiter积分、两套径向规则和两指独立距离在候选及相邻处复核；输出512个材料位移的实际总势、能量分项、二维幅比及两指活动节点数。两材料环的有符号分量与二维幅值按mm、能量按J、相移按度保存。留下位移量与补偿位姿供自由松弛起步。[一维种子参数](parameters/contact_H020_K16_actual_polar_release_downhill_slide_4f20805d.json)。

第二项沿用原五角末端计划及266分钟预算。0°、30°各38步实际G3驻点直接恢复，45°从第13步实场继续；60°、90°按各自末个实正幅场起步。末段需过原G3/G5和同材料零幅接缝核对。独立附读仅根据已签正幅表绘制PNG；上传后的图文件大小和SHA以图件收据为准。[原预算及三个恢复场](results/D150_five_terminal_connections_first_budget_received_4f20805d.json)。

另保存H150不同厚度的相位历程候选源码。由同几何的单位膜、弯矩阵构成目标厚度的天然参考，满空间与保留空间分别核度量和六个刚体规范；各厚从本身的自然A起步。该入口的生产者和请求须待合格首点实收后登记。[厚度坐标与归档范围](notes/canonical_F5_other_thickness_history_candidate_4f20805d.md)。

### 11.87 第七十四批，四条原生第二圈、薄壁鞍谷源角和两个厚度的定幅曲线（4f20805d）

[五项冻结请求](parameters/extension_jobs_4f20805d_batch74.json)。前四项分别恢复软指／自由、软指／同步、固定／自由、固定／同步的第二圈。原59个状态逐个校验位形、指程和前驱，随后沿相同5°控制继续。每个新松弛场可用该场完整解析原生切线作正谱判断；若余力、原阈值、原扰动步半或接触活动集检验有一项未过，从同一步原始输入执行原双侧扰动与分支判定。仅位形、指程及控制逐字相同才可引用原确定性后段。原局部近似相合仍逐步测量。[四个实前缀](results/contact_H020_measured_second_turn_first_59_4f20805d.json)。

第五项只读H150/.1的60°、i03–09。七场共用512格中新增的奇256角，并补南北赤道及原两材料环的迹。原150场记录由完整档的Git对象及实际文件SHA验证。七个实场的峰与两厚各120个正幅态的CSV、PNG分别登记状态；两张图继续用空心点表示尚未接入的独立零幅。[七个实场与原源归档](parameters/amplitude_actual_h010_a60_seven_membrane_peaks_and_curves_4f20805d.json)。

由工程根重建四份回件可运行以下命令，分别核对对应的results文件。两个薄壁回件分别采用M7的K65与M5的K81。

```sh
node scripts/contact_H020_measured_second_turn_prefix_reception_4f20805d.mjs results/runs/47228614340/extension-1-contact-H020-four-actual-return-zero-second-cycle-branches parameters/contact_H020_measured_second_turn_first_59_4f20805d.json /tmp/q151-74-hand.json
cmp /tmp/q151-74-hand.json results/contact_H020_measured_second_turn_first_59_4f20805d.json
node scripts/receive_registered_material_source_angular_comparisons_4f20805d.mjs . parameters/receive_H150_actual_two_thicknesses_remaining_150_source_angles_4f20805d.json /tmp/q151-74-source.json
cmp /tmp/q151-74-source.json results/H150_actual_150_h010_h020_G5_source_angles_received_4f20805d.json
node scripts/receive_fixed_wall_pair_material_angle_4f20805d.mjs . parameters/receive_a90_original64_K65_M7_h005_source_angles_4f20805d.json /tmp/q151-74-wall.json
cmp /tmp/q151-74-wall.json results/fold_a90_actual_K65_M7_common_h005_angular_received_4f20805d.json
node scripts/receive_fixed_saddle_material_peak_512_4f20805d.mjs . parameters/receive_K81_M5_h005_actual_saddle_peaks_512_4f20805d.json /tmp/q151-74-saddle.json
cmp /tmp/q151-74-saddle.json results/fold_a90_actual_K81_M5_h005_saddle_material_peaks_512_received_4f20805d.json
```

### 11.88 第七十五批，同一材料相位字典的真实方位历程、松极后的联合松弛与三个M9中心（4f20805d）

[冻结请求](parameters/extension_jobs_4f20805d_batch75.json)。0.8 mm软指去270°从K24/M16真实细指垫场开始，在相同96×3072、kp128和两根独立弹簧下，保留2387个允许坐标，加至2963。0.2 mm松极留腰从实测材料相移−12.65625°开始，保持原825个形状坐标、加一个以实际六组几何量表示的位移方向，连同6个世界位姿自由度共同松弛；两固定腰指球心与原接触规则48×1536保持。沿当前位形至自然A的预测分16段取17个实点，核下降功和两指接触；预测未过时按原联合梯度松弛。真实832维驻点的材料相移若仍能降能则记录该方向，否则计算本场完整释放截面。[软指](parameters/contact_H080_soft_270_M16_M20_on_fine_pads_4f20805d.json) · [松极留腰](parameters/contact_H020_actual_downhill_secant_relax_4f20805d.json)。

H150/.6的两条历史沿同一套3009维固定材料F5字典，由0°到180°再返回。5°步长复用该厚度已经双源验收的真实首5°；2.5°步长从自然A另算2.5°再到5°。H150/.1、.2、.4、.8 mm各按5°步长从自己的A起步。每条路径保留相邻真实前驱、能量、幅和力矩。每次历史输出按实际CSV、逐态检查点和回件SHA绘制瓣幅、能量及力矩／应变三张PNG，未完部分留空。[绘图和逐点核验](notes/actual_phase_history_figures_4f20805d.md)。六条历史读取同组已验单位膜、弯矩阵；.6 mm直接恢复两套天然参考，其余厚度用 $hC_m+h^3C_b$ 重建本厚度度量和预条件，不重复天然积分。[源场、固定字典和六个计划](notes/actual_canonical_F5_first_point_and_histories_4f20805d.md)。

60°K65/M9从已经签名的G5首阶段第433块续算；30°K81/M9、45°K65/M9各用本角的真实M7两规则父场及原48环组成M9初始空间。可复用同一参考几何已完成的K65/M9膜、弯分量；30°另核K81/M7与K65/M9的2940维交叠并补缺失矩阵项。变形态或厚度改变后重新计算物理切线。[两个相邻中心](parameters/fold_two_actual_original48_centers_M7_to_shared_M9_jobs_4f20805d.json) · [60°真实G5断点](results/fold_a60_original48_K65_M9_G3_and_G5_prefix_received_4f20805d.json)。

下列命令从工程根逐份重建小回件，运行日志和各算子对应的真实文件SHA均在各自登记中。

```sh
node scripts/reduce_actual_canonical_F5_first_point_4f20805d.mjs . > /tmp/q151-75-first5.json
cmp /tmp/q151-75-first5.json results/amplitude_actual_canonical_F5_first_point_run76_4f20805d.json
node scripts/contact_held_fine_pad_partial_and_M16_reception_4f20805d.mjs results/runs/47232027285/extension-1-contact-H080-soft-270-M12-to-M16-on-actual-fine-pads parameters/contact_H080_soft_out270_fine_pad_actual_K24_M16_4f20805d.json /tmp/q151-75-soft-M16.json
cmp /tmp/q151-75-soft-M16.json results/contact_H080_soft_out270_fine_pad_actual_K24_M16_4f20805d.json
node scripts/contact_held_fine_pad_partial_and_M16_reception_4f20805d.mjs results/runs/47227661233/extension-1-contact-H020-soft-out295-K16-to-K20-on-fine-pads parameters/contact_H020_soft_out295_fine_pad_K20_G3_prefix_4f20805d.json /tmp/q151-75-K20-prefix.json
cmp /tmp/q151-75-K20-prefix.json results/contact_H020_soft_out295_fine_pad_K20_G3_prefix_4f20805d.json
node scripts/contact_H020_true_material_slide_received_4f20805d.mjs parameters/contact_H020_true_material_slide_received_4f20805d.json /tmp/q151-75-material-slip.json
cmp /tmp/q151-75-material-slip.json results/contact_H020_true_material_slide_received_4f20805d.json
node scripts/receive_fold_a60_M9_solved_G3_and_G5_prefix_4f20805d.mjs . parameters/receive_fold_a60_K65_M9_G3_and_G5_prefix_4f20805d.json /tmp/q151-75-fold60.json
cmp /tmp/q151-75-fold60.json results/fold_a60_original48_K65_M9_G3_and_G5_prefix_received_4f20805d.json
```
