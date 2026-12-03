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

冻结[batch37请求](parameters/extension_jobs_4f20805d_batch37.json)，SHA-256 b5bd7d584d1fb1e0c548dbaca33a608ad51fd7e0796501ede1b00fb7e43d5318。完整argv在四项jobs；已逐项核既有工作流的80字符名称、脚本文件名与字符串argv规则。

30°、60°分别用自己的真实48环K25/G5继承至K33，复用原e53a8139…后继，不混原64环。90°用真实64环K49/G5的1632系数及原控制，明确保留全部旧系数、加528个零系数到K65；原天然三方向HVP、六jet、控制和原场身份先核，新种子如实标未评估，再进入真正G3平衡/折点与G5检查。原K49的已变形完整源H不重装，新K65截面2152维由本级源实际组装。跨段旧进度/源块仍保存到独立父目录，精确身份与恢复窄窗保护沿用。h_c相邻门单列，不将不同h中心能差当作同h空间误差；本级上下两侧与角峰核对仍另列。

F1.875三新脚本按同一母张量/极片/marker公式，只把48新增方向的材料六jet、转柱、FFT及归一线性组合保留到long double末端后再回float。旧1404坐标沿原采样、四原native输入逐字核SHA；48×48变换双向验、48真相位目标再验。G3/G5的正/半角格确实调用生产model.sample，按每图侧17选纬×7选角的全部48新列与异批次显式DFT比较；这是四种生产采样的独立算法核对，未冒称逐点覆盖所有积分点或另一个几何模型。原1e−7门与自然秩都保持，失败先于新H/平衡。

h.2固定同步原末15态和10释放仅接收既有档，真实85+45+15父链与零分母逐项保留，返零末态不借去360释放判断。12:35双根README blob与上小时相同；12:47:59 UTC执行器重试仍不可用，下一退避13:18，API/PR发布不冒称git pull。[progress43及所有来源SHA](results/extension_progress43_source_folds_and_extended_phase_4f20805d.json)

### 11.51 第三十八计算批：真实周向、峰带与五条幅值支路后继（4f20805d）

不可变请求是 [batch38](parameters/extension_jobs_4f20805d_batch38.json)，SHA256 `dbca82384ffd2b60e370d9b5dcb0fe277cc789e867e8d5afdf79bbf03e603d69`。五个计算任务均从实际签名父场续算，不重算已验收的原平衡。

- 手持去30°固定K24，从run47106720222/job144254473324的真实M8末态增加M9–12。旧1233允许方向逐字保留，新576方向先读同场完整余力；需要时在新1809维允许空间实际松弛，并重算该新场的完整切线、独立源/峰量。输入 `contact_F15_30deg_increasing_K24_M8_M12_4f20805d.json`，SHA256 `661903537522fb9fd533888ca2c3c617688d645ed69eecfbd63685817ac19f90`。原K24自身源、峰与本级谱过，手力/矩及能量空间差仍未过。
- H150/0.6满幅90°保留真实L3全部3447坐标，在内外实测峰带新增8个独立C2经线函数×33分量，达到3711坐标；以原材料结点、全部六jets、原体架/控制和完整自然度量核真实嵌入。源G3校正后G5复核，实际新场的全G5角峰和局部中点分别按原2%验；未算变形全谱不称局部极小。输入SHA256 `e0c26ade4582c7c09a6a7553a7a60a2d200959081daeec31eec5e551c8af84b0`；入口SHA256 `dd72c0b20e07891c44964dfa7248959318ac372c2b1e3bcc76cfb076410864fd`。到迭代预算仍未驻定时保存真x为可续状态，不写永久完成；恢复契约绑定物理结构和场哈希，每次独立重验容许浮点诊断。
- 45°只从自己的原48环K25实际源中心进入K33，原入口保持不变；原K21→25临界h相邻差12.39114%，不以另一控制环或不同临界h的能量差代替。
- 五条L2幅值支路从run47106720222已经通过两源规则的实际i1续算。0°/30°/60°一组，45°/90°一组，共61个新点；原入口及恢复接口不改。原i0/i1、另项正在计算的中间点和零端不重复求解。不同作业的路径段接头必须凭真实场及连续支路核对，不能只以相同序号拼接成已验收循环。

L4收尾独立执行 `free_fold_signed_ring_resolution_figure_4f20805d.py`，仅读取17个签名小JSON，生成分开原生/源积分及48/64材料环的PNG、CSV和绘图回执；图的失败单列，不改变物理结果或门槛。绘图参数SHA256 `59f9f92149cc5824a501fa2711ea62cbbede9ba53412746fc55c3981351dbabf`，脚本SHA256 `df6193f367abf3244c4932ad02c9247936e5a1f3618238d632927bec1af1f4b7`。

本次只将本会话已列过的逐级折点、K20手持明细和第26–36批复现日志逐字归档，保留原段SHA256；REPORT第1–10节及11.7保持不变。

### 11.52 第三十九计算批：80°真实K20后继与原0.8 mm整圈归档（4f20805d）

不可变请求 [batch39](parameters/extension_jobs_4f20805d_batch39.json)，SHA256 `de221c543ef154d5107a9437f9404b71d016febcc42785bd6898bb81f6712ea5`。只运行一个必要物理任务，从run47106720222/job144254473304的原96×3072细指网、kp256 N/mm³、80°、K20/M8签名末态继续K24；输入 `contact_F15_80deg_actual_K20_to_K24_4f20805d.json` SHA256 `ce239547a759af2add02a5eb88b867bf3be1cb4ca9690100ca320ce9c503405c`，入口SHA256 `7c5528f1163f4363a29c936bd8f81163bb8975c4b54a571be6ebbce2df59f62a`。

原K20的1029允许方向全部保留，新204方向实际校正；旧K20只补尚失败的纬向峰读取，读取96×512。新K24分别读48×512、96×256、96×512，父子物理面峰统一96×512比较，原已过K20角向轴不重复。新场再核原独立源轴和完整1233维谱，接受门不变。原细指网/罚轴的失败项仍留存，不由K轴覆盖。

主物理run结束或保存失败/超时后，main finally才用独立签名参数读取原h.8固定指距/自由下端工件；600秒子进程上限，接收失败和副回执失败不覆盖主物理的返回或异常。原运行46926975423/job143624525752，工件15722124435，ZIP SHA256 `dc526afcb9131d18ce0e0b59d50d8f6e2f5474bd156a8b9ce678852d95457abd`；这里只读145加载+8释放，逐项核原能峰、二维幅最小、首次45°/90°/360°父索引去重的两种松手记录，不预先称缺少两次释放，也不把去360°视作返0°。

原档参数SHA256 `7e64515271ad068ff47456c31e896d0aad90dc1c4ddb3486853101534bc63d81`，原只读入口SHA256 `e94fbfd6ac1b73b0bead687f4db70a4a0737128657d5062e49fa5c4a2e23d1bb`。输出独立放在 `held_h080ff/`，包括释放父选择和缺/多配对；没有新增原生平衡。


### 11.53 第四十计算批：实际L4、相位轴与原厚度后继（4f20805d）

第40批请求为 [冻结参数](parameters/extension_jobs_4f20805d_batch40.json)，SHA256 `266235a2b744b5f55ffe3a6c1076fb1be210bb678504b9735f6b80ecb6bbc841`；与活动文件相同。只安排五项实际后继，既存L4满幅点已过的源/经向空间/峰读轴不重算。此批准备本身不构成新平衡结果。

1. **已返回L4的纯文本接收。** [接收脚本](scripts/receive_H060_full90_L3_L4_actual_4f20805d.mjs)（SHA256 `b6daaaecb9a892f8fe76f2e10738c7fa10500962223e2e9ae8981d6048d2ad96`）读第44运行 `47114020726` 的官方run、小进度、实际结果、逐面配对与作图回执；逐份校验字节SHA及官方登记，不下载二进制。输出[实际接收](results/free_shell_H060_full90_L3_L4_actual_received_4f20805d.json)。3711物理坐标、264新方向，双规则完整及旧子空间余力与全部列出物量过门。M5不变，变形态局部极小性未假定。原L3整域角峰直接用已接收值，仅新增局部行读旧场。PNG已有实际生产哈希，78,739 B；17个签名观察的作图没有新增平衡或积分。
2. **两真实L2低幅锚继续宽肩L3。** 入口 `amplitude_actual_L2_zero_well_to_L3_4f20805d.py` 的SHA为 `9614f9a3bca36c9e21f23cbf3ad2fd69313d546156644ea8a81573a33a2711ae`，参数SHA为 `5ec6868ead8e90e3fb45429e9641e38c876cf43e731a7ed63214dd7ed062f851`。well30只控方位、C自由；zero90固定两个谐波为零。原L2的2985方向全部保留，目标3447；原full90不重解。旧宽肩天然H未在原工件保存，只重生一次并存入正式输出reference目录供两锚/续算共用，不声称已找回不存在的数组。原场、控制环、六jet及实际G3/G5分别核对。每个真实评估场的B配准与其签名x同次保存；恢复只定向补缺失B读场。单场控制/可行下降/线搜失败保留实际x，不阻另一独立锚；步数预算和墙钟预算可沿该x继续。未知异常仍报错。
3. **其余真实厚度的源锚。** H150的h=.1/.2/.4/.8、D150的h=.6各取原K17的90°零幅与30°只定方位态，共10个自身父场，不借用H150/.6的场或验收。H、D各自原几何、材料控制与尺度；共同L2试形空间的源码 `amplitude_multithickness_{source_geometry,registered_sweeps,source_corrector,L2_anchors}_4f20805d.py` 在本批源表逐份签名。相同H150几何只共享天然膜/弯矩阵分量，各h重新按物理h与h³组装，并以实际h直接HVP核验。完整矩阵的32行NPZ片只进Actions工件。积分缓存绑定实际q/w和布局，主物理合同不绑定跨CPU浮点条件数；实际六jet、控制及姿态数值见证必须过门。已读同一x的G5可复用，改变了的场另读。
4. **两个独立K后继。** 60°从本身48材料环的实际K33继续K49（参数SHA `3f3f8c9b29da41fd84a16bbd1fdda89ef74314fc7302cd9097ce35f3a7556183`），不混用64环原生60°中心。H010/5°从已过F1.875密度轴的实际1452维K41场到1716维K49（参数SHA `1b81f74c14d084425b8adbb094536442ec420728f2659be5cf59c7c8025ed27a`）；旧方向字节零嵌，保留实际48载体，目标自己的sample须过独立六jet/伴随审计。原K41和新K49度量的余力分别检查。预算用尽且任一余力未过，保存真实K49进度并退出，不封完成标志；真实线搜停另标未决。两份driver均已独立静态复核，实际新结果由后续运行产生。
5. **独立接收原h=.8弹性指距自由端圈。** 两锚入口finally调用既有只读接收器，参数SHA `0fe12df389f0e7092d59737fc753ef88b3328cb0d898db5cfb5a0826d4809b27`，最多600秒；其失败单列，不覆盖主解。原完整145加载+8个去重释放的真正原件在工件15723762624，ZIP SHA `90f1ae960c35295b6c838bf859595ec1a7d33fb1a0fda5d3e9f0d89615c11491`。原选择是多个控制点的并集再去重，不能由8推断缺少2个释放。

复算已接收小JSON时，在本目录执行：

```sh
node scripts/receive_H060_full90_L3_L4_actual_4f20805d.mjs .
node scripts/receive_H060_L2_common_zero_arc_4f20805d.mjs .
```

零幅射线解析转换只用原L2真场，不增加平衡；50°–130°共17角的候选要经真实历史衔接与截面稳定性核对后才可进入循环。最新11内段/方位点的两规则22行CSV保留45°实际余力失败，不把能量接近或行号相同当作同场/支路相连。上列每个脚本、参数与结果的SHA及出处见本批 `prepared_sources` 和主manifest；旧11.5–11.6节逐字存入[历史](notes/FREE_SOURCE_ACCEPTANCE_HISTORY_before_batch40_4f20805d.md)。

同批追加[90°真实K65小接收](results/free_shell_fold_a90_source64_actual_K65_center_received_4f20805d.json)，源run47110704060、正式工件15730061081，h=.014742302733978568 mm；K49→65细分母邻差1.35244223%已过。本级G5完整2152固定截面最低值+.00206814290、余力3.38705e−10。只关闭这个同环K轴，不以两中心不同h的能量差追加h门。原源模型的实际上下侧尚未计算；不将中心称为完整临界厚度认证，也不追加K81。

原h=.4固定/同步的[145+8完整接收](results/contact_h040_fixed_sync_full_cycle_received_4f20805d.json)及[55个新增加载边和8个释放边](results/contact_h040_fixed_sync_90_to_145_lineage_4f20805d.json)均由main既有接收器逐行核对三CSV的实际x、原/新控制和能量功；大原档已在生产CI核验，无须再为这次接收派二进制作业。原90点不重解、不重复计数；9个全圈峰的同场双读网通过只关闭该读峰轴。


### 11.54 第四十一计算批：K65真实两侧和原L2尾段（4f20805d）

[第41批冻结请求](parameters/extension_jobs_4f20805d_batch41.json) SHA256 `16b58cd26416b0a135863797ecd0b144dc1e2ac297cacda0a59383db5cfeb148`。四作业均续接真实父场，禁止把预测、插值极值或输入计划写成新结果。

**90°真实K65中心的两个厚度侧。** 父场来自run47110704060/job144268462434、工件15730061081；原G5中心h=.014742302733978568 mm，原64材料环、M5、K65不变。两侧分别固定h=(1−.01)h_c与(1+.01)h_c，每侧3个真实固定幅截面态，先G3后由实际G3父核G5。

恢复入口 `fold_actual_K65_saved_directions_4f20805d.py`（SHA256 `836c8e37b6b91c5f9aca2bb4eb51e71b71f06965d8bdc2d0bb50c2da7db2236b`）逐片核原G5已完成556块的H、g、弯曲梯度和控制；没有重装中心H。用同一正固定截面Schur恢复径向切向量w和厚度响应v_h，后者使用真实线弹性厚度导数(g+2g_b)/h。仅以它们预测两侧初值，预测场未声称平衡。

求解入口 `fold_K65_actual_side_brackets_4f20805d.py`（SHA256 `e14de5e9559abc7ae8983f4ad132dc6e9d272a5556ac5f45c453a83dbf6f52b9`）在低侧实际求两个零反力根及其中间的反力极小。以完整2152截面和两种径向Schur符号区分鞍与谷；高侧实际求反力极小及相邻两个固定C探点，以正反力和左负/右正斜率说明所跟踪折叠支的局部侧别，不声称全幅区间没有别的根。每态保留自身G3/G5物量。低侧同h的鞍井能差另报绝对差、细分母相对差及2%状态，不把这项量值门追加为h_c或侧别存在性的门。

断点恢复仅收 `points/<case>/G3|G5/segment-xxxxx/progress.json` 的正式层；跨runner可移植辅助progress完整保存而不误作正式段。真线搜/谱或物理未决态原样返回，独立点继续；真正步数/时间预算按原x/contract和块记录续算。没有重复原中心或提升到K81。

**43个尚未计算的尾点。** 保持原48环、L2、M5及固定幅控制。0°/60°/90°各从自己的已收i12实际场算i13…23；30°从已收i13算i14…23。共11+11+11+10=43点，分0/30与60/90两作业，复用main既有 `amplitude_H060_signed_L2_path_segments_4f20805d.py`，不另设wrapper、不重复共同零端。高幅段、独立中段和零端的真实场/支路连接仍需核对；同一控制序号不是连接证据。逐父NPZ与x SHA见两份参数，原中段来源为run47106720222/job144254473305。

全部参数和源码SHA由本批 `prepared_sources` 纳入主manifest。第40批已实际进入计算的四项及其排队D150在本批运行记录列出，未把等待中的新结果写为完成。

### 11.55 第四十二计算批：独立周向、真实相位与新厚度锚（4f20805d）

[冻结请求](parameters/extension_jobs_4f20805d_batch42.json) SHA256 `10d06a46aefaa9a603eb720e9bc4fd0e4dd8fd3c40c7720c3f75a09439c0706f`，六个作业保留各自实际父场。

1. **80°K24的M8→M12。** 原source run47116264978/job144288056575、工件15731729986、ZIP 5f5e482fa682abc0beefc6b10d02f2311c6d770f6557041c505eb8e9b251bebe。源1233允许方向已驻定，新增M9–12所有576方向，共1809；先读全部新增余力，必要才松弛。接触96×3072、罚256及已验逐面96×512不重加密。使用独立80°文件名，原30°入口字节不变，不破坏既有恢复contract；具体新文件SHA见prepared_sources。
2. **薄壳5°F1.875的K49材料坐标修复。** #46在独立转移试点出现Unknown material coordinate，零新平衡。新入口把原任意坐标试点注册为只读材料组，并核原native/G3/G5/极端lookup不变；保留原4q×2chart×2side×5u与1e−9门，不以易过的积分点替换。旧已验F轴不重求。
3. **0.6 mm真实45°失败场。** 从实际x08cbf…与原C/S控制作活动截面校正，分别核G3/G5相位单边KKT，只有径向力指示允许正幅下降才释放C。旧零态、40°和失败45°的完整源梯度按原556块读回，不重求旧零或重复其梯度积分；读形状到B、六jet与虚功。变形谱未计算则明确未完成。
4. **30°/45°折点。** 使用各自同48材料环的实际K33中心继续K49。新的K33 h分别.02789152319332404/.020618499112917195 mm，K25→33 h差20.411866%/18.839043%，不能提前验收。复用原successor，不混64环或另一支。
5. **真实A的前向相位。** 自然A解析零场复用，只新求5°/10°/15°并逐真父接续；旧30→25→20是反向段，不能按角标签拼成前向轨迹。

本批接收的原生0.8自由端各145+8、两个30°K24、去30°M12、80°K24、H150四厚八锚与D150两锚都有独立小JSON/CSV。H150所有新低锚与D两锚仅宣称源积分通过，空间和变形谱未完成。0.6 mm两个实际低锚来自run47122671430、工件15730129569、ZIP 8070e4f0349dbbfc9d46956aed3ab6f2992f5fd81ac40feb77df3d7cd35113da；其L2→L3膜能、两面和源门均通过，停止经向加密。原L3自然H0的63979713B文件留工件，SHA6126dd7236cf751f6b2dff84a35f9df6b3d0015ecb818b86a65824904956ac93，不入仓库。最大后继空间的新自然矩阵与稳定性分别验收。

本批只改本会话报告段，并逐字保留第11.2及11.6旧段到notes历史；第1–10与第11.7原文保持。普通UTF8小件每个小于100000字节；大数组仍只在原Actions工件及生成脚本/哈希中。未在当前失效执行环境声称本地测试。

### 11.56 第四十三计算批：真实周向空间与软指塌幅场（4f20805d）

[冻结请求](parameters/extension_jobs_4f20805d_batch43.json) SHA256 `8876135fa2b29979e9a4be75b9161125cd3abd3ca983e9cd0104339466ad4050`，五项必要计算均从实际已签父场启动，结果尚待返回。

**手持30°M12→M16。** 父run47114020726/job144280111562、工件15734561978、ZIP bd1d62cf2f646b47d13f46a636c7ad76f148fa4d09e46908d340c32439796f6e。保原1809允许方向，加入M13…16两奇偶×24经向×3分量576方向，总2385；旧W列逐字保留，新级A/W/H0在第一次非线性更新前分块保存。异机恢复核旧列、控制与自然度量后沿实际保存W继续，不以eigh符号变化重置真实物理x。双源、新逐面和完整变形谱各验自己的场。

**0.8 mm弹指自由端去270°。** 严格读原i54真x与非零两指行程（各约10.02154 mm），完整621壳方向加两指独立行程共623，不改原1 N/mm弹簧。i18去90°原态共用同批G5只读，不冒称已校正/稳定。对两真态作半转换指虚试时，复用各自壳E/g、只重新评价接触，检验实际球心、623全余力、指力/矩及活动集；另比实际两历史x/d/六jet与度量，未预置同支。该检验失败不阻主i54计算。finally另在独立目录读原两K24真实场（至多900秒）与0.8弹指同步原档（至多600秒），不重解，不覆盖主场或退出状态。

**自由壳三个实际锚M5→7。** 精确原层次和额外15相位场保持。最大5055维G3自然矩阵只装一次，4695维由经向parent_indices取主子阵；旧M5投影用angular_parent_indices，交换图实测。全部新增m6/m7六jet用独立Legendre/分段多项式表达核对。每64原G3块或到时，将真实累计对称矩阵、完成数、HVP与非对称界按32行块保存；恢复只续未做块，最终328块矩阵取代临时前缀。身份含结构/材料/规则/真实父SHA，不含浮点conditioning或特征向量符号。双源完整/retained余力按原门；新增方向对偶范数仅为不同度量的估计，不作新门。实际x未变且G5三能三峰回放通过才复用旧特定峰，其他场独立全域读256角、必要时512。工程能/力与实际物理峰、额外G5采样诊断分列；变形完整谱未计算则保留未完成。

**其他厚度20个满幅端。** H150 h=.1/.2/.4/.8各30/45/60/90，共16；D150/.6四点。从其原K17 250行中的50/100/150/200真x读取，先验实际源余力才决定松弛。用#46已存真实Hm/Hb分片重组该h自然度量，并以3方向HVP核328块布局，不重装旧H，不重求自然A或H150/.6及已收低锚。

两低幅L3正式接收可在本目录运行：

```sh
node scripts/receive_H060_two_low_L2_L3_actual_4f20805d.mjs .
```

接收器的纯计算核心已对六个实际签名UTF8小文件在V8执行，核原run登记、父x/NPZ/嵌入、余力及逐量相邻差，生成52KB JSON与四行CSV；当前无本地Node文件系统执行证据。大矩阵仍只在Actions工件。新源61路径点、60°K49及第15手持原圈的独立回执同批保存。所有代码、参数、回执SHA见本批prepared_sources，未改原30°M12或80°M12入口与断点。
