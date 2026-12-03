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

新增脚本均保留实际生产场与源码身份。下载的 NPZ 只留在临时目录及保留期内的 Actions 工件；本目录只保存小回执和数组哈希。原生驻点、固定场积分收敛、试形空间收敛分别判断。

- `scripts/contact_archive_audit_4f20805d.py` 的 `readback` 模式从官方 `run.json`、整个 ZIP 与各 NPY 原始载荷逐项校验后，对原 L2 系数分批读场；没有重新求解壳。冻结命令在 `parameters/contact_observed_archive_jobs_4f20805d.json`。该轮使用48×256与96×512、G4、两轮局部峰值细化，每12态保存一次小回执。
- 同一入口的 `yaw` 模式调用 `contact_yaw_pose_audit_4f20805d.py`，检查原加载态在放开上片平均平移和倾斜之后的实际反力与可行虚变形。三平移解析接触 Hessian 和两个步长的五方向差分均保存；五方向中没找到负曲率，不等同于全形变–位姿耦合空间稳定。
- `scripts/contact_yaw_relax_4f20805d.py` 才会在严格仅给轴角的条件下实际重新松弛，含三项平移和两项倾斜。单点程序检查采用 `parameters/contact_yaw_relax_smoke_4f20805d.json`；它关闭全谱，仅用于先核真实场上的梯度和接口。完整物理判断必须启用耦合稳定性并完成连续加载、卸载与加密。制造场检验入口为 `scripts/contact_yaw_formula_check_4f20805d.py`；已有V8制造例回执明确与待执行的Python程序核验分开。
- `scripts/amplitude_grid_correct_4f20805d.py` 从实际保存的H150/0.6 mm K17状态精确转入较密积分空间，再对选定状态重新松弛。冻结参数与已经逐态核对的序号见 `parameters/free_shell_H150_h060_quadrature_correct_4f20805d.json`。固定幅度组的序号为50、100、112、124、200、212、224；方位组为4、6、8、9。两段幅度历史是按方位成组保存，不能按单段25态误算序号。转场必须先核同一材料点的六组jet和控制量，不能靠任意系数投影消除登记误差。
- `scripts/amplitude_fold_archive_readback_4f20805d.py` 对已签名的K17M7实际折叠场作独立积分，不重新求折叠点。`--audit-grids '96,256;192,512'` 重建两均匀级；`--native-order 4` 对肩部855个原始源区间作G4积分，帽部仍按指定的独立径向分段作G4；这一规则不等于其他读取器的全部原始材料积分轴。有限输出观察保存在 `results/free_shell_fold_K17M7_readback_observed_4f20805d.json`，其中第二级只有已读到的8位有效数字stdout，未冒称完整原始JSON已归档。
- `scripts/contact_material_archive_4f20805d.py --cache "$CACHE" --grid-dir "$GRID" --out "$OUT"` 从已签名的L1真实释放场重建两均匀积分级和原源分段积分，并调用 `contact_material_phase_summary_4f20805d.py` 生成汇总JSON/CSV。对原观察、实际父状态、原模块、几何输入和新脚本分别记录哈希。该过程是材料滑移方向的给定场积分，不求新的释放终态。

第六与第七批分别冻结在 `parameters/extension_jobs_4f20805d_sixth_rules.json`、`parameters/extension_jobs_4f20805d_seventh.json`；已观察到运行46952928086和46953509948，仍需按各自实际输出判断是否完成。源码存在、请求已提交、作业排队以及程序退出成功，均不能替代2%或驻点验收。原平均位置及倾角受控的L1/L2数值保留，严格轴角模型另记来源和结果，见 `notes/HAND_YAW_ONLY_BOUNDARY_4f20805d.md`。


#### 已提交的第八、九批与接触姿态读回

第八批 `parameters/extension_jobs_4f20805d_eighth.json` 对应源码 `9128d0484613d67251596bd28d8040bcc888f9ef`、运行46957360340。其八项分别核验Python轴角导数、四厚度自然场的水平刚体逃逸间隙、实际90°保存场的严格轴角松弛接口、嵌套小空间传场、七个固定幅值及四个方位态的细积分平衡修正、原材料滑移读回的恢复，以及真实H150/0.6 mm K17路径的五张临时判定图。渲染入口读取实际JSON和哈希；图标记PROVISIONAL，并不增加收敛证据。严格轴角单点接口关闭全谱，它不是完整循环或耦合稳定性验收。

第九批 `parameters/extension_jobs_4f20805d_ninth.json` 的实际生产源码是 `d8fce4dce6a9a3093fc83fe2d9fc30ba77ff7826`，运行46960928130。冻结参数的独立命名副本在后续提交 `92c8288b871929289dfa548880109ce42dca375c` 中保存；生产运行以自身活动参数的SHA-256为准。两项均只读真实保存场：

- `scripts/amplitude_quadrature_axes_4f20805d.py` 保持原系数、原材料环、原登记和预条件映射不变，对48×128、96×128、48×256、96×256四套积分比较投影残余力，分别定位经向、角向及二者的相互作用。
- `scripts/free_fixed_thickness_4f20805d.py` 从实际30°与90°半幅态读取同一材料场，在同一96×256/G4积分上独立重算五个厚度的本构权重；它验证固定场的 $h$、$h^3$ 关系，不把重加权当成另一个厚度的松弛解。

`scripts/contact_yaw_endpoints_4f20805d.py` 是后续严格轴角输出的只读终态检查：使用实际保存的刚体矩阵Q、平移、材料场和父状态，分别报告回到自然A的配准误差、倾角、两种轴角、精确赤道谐波与其近零相位不确定性，以及双球接触的力矩平衡恒等式。该脚本后于第八批源码提交，不能把其存在算成第八批已执行它。旧 `contact_geometry_4f20805d.py` 的实验室接触斑读取假定Q=Rzθ、平移为零；倾斜或横移的严格轴角场必须先按实际Q和位移转换球心、法向、剖面及手指合力，再用对应读回。详见 `notes/HAND_YAW_ONLY_BOUNDARY_4f20805d.md`。

截至2026-12-03 04:25（Asia/Taipei），上述两批仍在排队，没有把请求参数、初值或预计输出登记成数值结果。


#### 已返回小表与实际检查点的续算入口

`scripts/contact_observed_tables_4f20805d.py --out "$Q151_OUT/observed" --verify-directory results` 只读取四条官方L1/L2循环和两份独立读回，核验原回执及成员SHA，再复现相邻级比较、同级另一端自由/同步对照，以及18个松手态的实际旋转、平移、接触状态与应变。可用 `--mode levels`、`ends`、`releases` 单独运行。新Python入口提交 `1b2cc15add4bff1ac24ee5cb9229a42d4f3672a6`；现有表由对原始字节的独立V8处理得到，不能把该入口存在写成已经执行通过。原表继续保存每一数值的原生产运行和完整SHA。

严格轴角单点实际返回后，用 `scripts/contact_yaw_checkpoint_stability_4f20805d.py` 读它的 `yaw-cycle.json`、`yaw-states.npz` 及带完整SHA的父 `run.json`，并传入原L2生产 `cycle.json`。入口先逐项回放真实材料场、Q、上片位置、指位移和能量；已经驻点的状态直接进入全耦合谱，未驻定者才从该终点继续下降。分辨到负模时保留正、负两次实际松弛和所选终点。新输出为 `yaw-stability.json/npz`，不能覆盖原父目录，也不能将这些独立探针伪装成从自然态起步的循环。

`scripts/amplitude_source_section_4f20805d.py --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" --ordinal 200 --order 4 --nt 256 --max-steps 1 --hvp-count 0 --out "$Q151_OUT/original-section"` 是备用的原源跨度单截面修正。它保持原K17场、材料环、整体登记和变换矩阵，使用原源积分的真实能量与梯度验收下降；原紧凑积分Hessian仅决定试探方向。一次步长或少数HVP试探不构成平衡/全空间稳定性验收。冻结的最小参数为 `parameters/free_shell_H060_source_section_4f20805d.json`，当前只备好入口，先等已提交的四格积分诊断及96级修正结果决定是否执行。

高阶折叠若到时限，原作业的求解step上限为310分钟、整job上限350分钟，随后始终执行数组工件与小回执保存；这与接触/联合路径入口自带的300分钟预算不同。`scripts/amplitude_fold_resume_4f20805d.py` 先核实际部分工件的ZIP、每个成员、原始数组载荷、截面键及原缓存签名，只有明确加 `--resume-solve` 才用原 `fa0a95e4e175de96e00964c071820d20b799863f` 源码和完整原argv续算。工件号及两个SHA必须取实际回执，不能预填；成功的原fold拒绝被这一路径重复求解。K21的实际签名是 `84a3fa9443b49c7cb64c`，K25的原设置签名复算为 `e16c6686387666b29c45`；后者只是恢复目录身份，不是已经返回的K25物理结果。

#### 两条固定指距L2的实际超时检查点

第十批冻结于 `parameters/extension_jobs_4f20805d_tenth.json`（`dc34910e9422632014180239bddc613ca41d575f`），活动请求提交 `adc76289a94a96450ba356c700ade0ec2e60caf8` 对应运行46978155586。它接续原运行46926975423的两条固定指距循环，并独立读取已完成的K21折叠场；提交请求不表示计算已完成。

原自由下端已保存129/145个加载态，最后为回程80°；同步端已保存87/145个，最后为回程290°。两者都是原300分钟预算耗尽，尚无松手态和独立读场。各自真实ZIP、NPZ、11个原始数组摘要、冻结源码和未决谱索引列在 `parameters/contact_resume_parents_4f20805d.json`。只对已完整保存的两条去程作比较，可执行 `python scripts/contact_partial_outward_4f20805d.py --out "$Q151_OUT/fixed-outward" --verify-directory results`；其结果不能冒称完整循环。

```bash
python scripts/contact_resume_4f20805d.py \
  --case contact-h060-fixed-free-L2 \
  --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" \
  --out "$Q151_OUT/fixed-free-resumed"
python scripts/contact_resume_4f20805d.py \
  --case contact-h060-fixed-sync-L2 \
  --cache "$Q151_CACHE" --grid-dir "$Q151_GRID" \
  --out "$Q151_OUT/fixed-sync-resumed"
```

加 `--verify-only` 只恢复实际父包并回放末态，不作新优化。入口 `d8b8e19184211003a8082413bf1436c8fdc5e513` 按原目录恢复8107bf的8份工程Python和14份必要上游模块，保持原物理参数、源码、角度顺序和既有稳定性标记。旧生产程序本身支持从保存历史长度接续；新入口不使用只读的 `--replay-from` 代替续算。原来的路径参数在历史metadata中保留，执行所用临时目录可迁移。完成后逐位核对全部旧位移/指位移前缀，并要求145个加载态加全部实际释放态的独立读回逐项匹配。此前未收敛的谱不会因续算结束自动变为稳定。

同批的K21只读参数来自 `parameters/free_shell_fold_K21_readback_4f20805d.json`：恢复原774截面中的唯一实际中心场，在96×256和192×512重新积分，并核验原始系数、约束及预条件身份。它不再次求解已完成的K21折叠。第八批材料滑移回执返回后，应再用当前 `contact_material_phase_summary_4f20805d.py` 做一次小汇总，以应用 `d7da6fde` 新增的直接原几何SHA检查；只重做汇总，不重复原物理积分。

#### 第十一批：既有场的连续路径上界与折叠导数

冻结请求 `parameters/extension_jobs_4f20805d_eleventh.json`（归档提交 `1871d38048694c4926ccb7a168b2df7f7c5ff3df`）对应活动源码 `bbace8f92bd9bd7523cf9f1bff3203117b667051`、运行46979793964。两项均读取实际已保存场，不重求已有平衡；尚须等真实回执才判断检查通过。

`amplitude_feasible_path_4f20805d.py` 按 `parameters/free_shell_H060_F90_feasible_path_4f20805d.json` 核验H150/0.6 mm K17的90°原始from-full路径，连接真几何F90与松弛满幅端点，再连接24个实际相邻系数段。每段按二次法向多项式及面积四次多项式寻找连续参数上的面积最小值，并以能量二阶导上界和细分端点建立有限正权积分下的连续参数能量上界。48×128→96×256积分、8→16段内细分、原参考F90能量、积分导数恒等式分别保存。能量门与导数门分列；接近零的导数保留绝对差和曲线峰值归一差，不删掉相对失败。若报告“未分辨到正抬升”，还必须每一级的全路径上界均不超过该级自身起点的数值容差，不能仅因低于外部参考能量便宣称零能垒。该检查不证明连续空间嵌入性、全局最小能路径或新平衡。

`amplitude_fold_sensitivity_4f20805d.py` 按 `parameters/free_shell_K21_fold_sensitivity_4f20805d.json` 恢复实际K21中心及原固定幅截面，先回放能量、反力、切线和谱，再比较消元切线导数的解析Schur表达与两个差分步长。固定场的h/h³本构导数、两种幅值抬升向量和混合导数置换分别核对。它只检查新Newton加速所需导数，不把预测点当成新折叠。后续 `amplitude_fold_newton_4f20805d.py` 尚未激活；必须使用真实已签名父场、通过传场检查，在新空间实际重新平衡并完成厚度两侧括区。


第十一批冻结后，静态复核发现原 `verdict` 将两层字典迭代成键、再按字典读取的确定性错误。当前修复为 `138eeaf032edf2a3df0d4a00c82d9fbaf544917d`，不会反写冻结的 `bbace8` 运行。原程序在每一空间级积分结束后已保存 `feasible_path.json`；若实际回执显示两级完整而仅末尾判定失败，可用 `amplitude_feasible_finalize_4f20805d.py`（`a640caa7d054609104391a91a8dc6d7a5d7219c2`）核官方run、JSON及原面积分块元数据SHA，只补做分级比较：

```bash
python scripts/amplitude_feasible_finalize_4f20805d.py \
  --run 46979793964 \
  --receipt-sha256 "$Q151_RECEIPT_SHA" \
  --document-sha256 "$Q151_PATH_SHA" \
  --out "$Q151_OUT/feasible_finalized.json"
```

两个摘要必须从该实际完成回执读取，不能预填。若大JSON只留工件，另给实际 `--artifact-id` 和 `--archive-sha256`。finalizer拒绝缺级/缺段/父场身份不符，输出另文件并同时记录原积分源码与新判定源码，不重新积分或优化，也不把原失败状态改写为成功。当前尚无该批实际积分结果。

#### 返回小表的独立软件核验

两厚度K17的原始路径、系数与父链身份，以及独立积分驻点门，可分别复核：

```bash
python scripts/free_paths_verify_observed_4f20805d.py \
  results/free_paths_H150_h060_K17_readback_audit_4f20805d.json
python scripts/free_paths_verify_observed_4f20805d.py \
  results/free_paths_H150_h010_K17_readback_audit_4f20805d.json
python scripts/contact_phase_controls_summary_4f20805d.py \
  --out "$Q151_OUT/phase-controls" --verify-directory results
```

前两项核官方小回执、压缩独立读场及原始成员摘要，不重新下载大工件或积分壳；后一项再现两条H150/0.6 mm手持5°相位试形对照与Q2接触半格释放表。H010的原始结果在运行46931697963、工件15660233200，完整SHA见 `SOURCE_MANIFEST.json` 和相应汇总。这些Python入口随后已由本地九项套件实际执行；初次失败与修复后回执均保留，见下段。

`software_receipt_checks_4f20805d.py --out "$Q151_OUT/software"` 把上述及原L1/L2、固定指距前缀后处理组成五项闭集软件核验。参数清单 `parameters/software_receipt_checks_4f20805d.json` 按SHA冻结55个小源文件/输入；各项复制到独立临时目录，单线程、低优先级，整个入口限23秒并逐项保存退出码。没有网络、物理求解或新场积分，源输入缺失/内存不足/超时与真实失败分别记录。它已在下列本地套件中实际通过五个内部检查；未挂入其他会话的活动发布器。

#### 2026-12-03 07:38 恢复后的实际本地核验

执行环境于23:20:42 UTC恢复后，使用Python3.12.16、NumPy2.3.5、SciPy1.17.0及单线程BLAS，在独立临时目录执行现存读取器。没有重新求已经保存的平衡场。公开库实际pull恢复到最新main，私库丢失的临时git元数据也以部分克隆重建；三份README的blob均未变。实际拉取与失败重试分列在 `results/rules_refresh_events_4f20805d.json`，API观察不冒称pull。

```bash
python scripts/software_suite_4f20805d.py --out /tmp/q151-software-suite
python scripts/contact_zero_yaw_4f20805d.py --check
```

套件由原五项小表、严格yaw零能16组合、0.2mm完整加载/释放覆盖、324个双厚度比较以及F90制造例组成，共九项。原35d255e源码首跑为8/9：Q2旧哈希表使用完整运行路径，读取器却查裸文件名。修正为按唯一basename查找、更新签名清单后，九项实际全部通过，耗时8.7534秒；物理数值和父状态未改。[环境与补丁身份](results/software_local_4f20805d/environment.json) · [首轮回执](results/software_local_4f20805d/first/software_suite_4f20805d.json) · [修复后回执](results/software_local_4f20805d/corrected/software_suite_4f20805d.json)。双厚度324×23列数值逐项差为零；制造例故意保留一个近零导数100%点相对失败，能量主门通过、过低参考被拒，积分导数缺陷约2.776e−16。

零能表由原几何界和刚体不变性解析计算，`--check`先核三份原始来源Git blob，再逐字再现16行CSV及JSON；不把它计为16次数值循环。源码与参数见 `scripts/contact_zero_yaw_4f20805d.py`、`parameters/contact_zero_yaw_4f20805d.json`。第八冻结源码9128d048的轴角制造例也实际通过：自由/同步势能梯度绝对缺陷至多2.27e−9，轴角至多1.31e−16rad，三平移接触Hessian缺陷4.53e−10。[真实回执](results/software_local_4f20805d/source8_yaw_formula.json)与[29份冻结模块](results/software_local_4f20805d/source8_yaw_closure.json)只检查软件，不替代原场几何或壳稳定性。

独立软件工作流 `.github/workflows/mechanics-q151-software-4f20805d.yml` 于25a395736d18a65e0110ca4cfd3cf3ff9fc6c3f2备好，触发路径是本工程的 `parameters/software_checks_request_4f20805d.json`。本地已经完成所需检查，故未创建此请求、未触发额外软件作业。发布器只允许本会话小回执，保持pull/rebase和规则检查；没有修改另一会话的活动发布器。

**中断前的材料滑移积分完整保留。** 两份原始JSON的全部3452、88/180个积分块已经完成。恢复它们只校验原字节、原工件与读取器身份，并从原总能重建二阶差；没有重复积分。当前正式汇总带d7da几何身份门，实际命令为：

```bash
python scripts/contact_material_phase_summary_4f20805d.py \
  --uniform results/material_phase_recovered_4f20805d/independent_nr16_nr32.json \
  --source results/material_phase_recovered_4f20805d/full_source_G4_u128.json \
  --observed results/material_phase_observed_4f20805d.json \
  --phase-reference results/runs/46709564962/phase-fine/phase_summary_n512_g4.json \
  --parameters parameters/contact_material_phase_4f20805d.json \
  --producer-receipt results/runs/46921753317/extension-1-contact-h060-compliant-free-L1/run.json \
  --out /tmp/q151-material-summary.json --csv /tmp/q151-material-summary.csv
```

已存原结果是 [JSON](results/material_phase_recovered_4f20805d/material_phase_summary.json)及[20行CSV](results/material_phase_recovered_4f20805d/material_phase_summary.csv)，SHA分别bccd2435…与8bdc6ac7…。完整原参数、三个几何输入、源模块、父场与结果摘要见[方向稳定性说明](notes/MATERIAL_SLIDING_RECOVERY_4f20805d.md)。90°处负曲率的角步及独立积分差均小于2%，排除这一原L1保存场是自由局部极小；不确定实际释放终点，不验收完整手持循环。

**K21原场的两项只读计算已完成。** 第十adc76289的96×256、192×512积分实际读回同一原K21中心：[原JSON](results/free_shell_fold_K21_frozen_readback_4f20805d.json)、[误差与范围](notes/AMPLITUDE_K21_INDEPENDENT_4f20805d.md)。没有改变W、材料环或原系数；两级能量与应变差至多0.1470%，径向反力仍比原生根大，不能据此接受新的折叠根。

第十一bbace8f9的Schur导数核验也已实际执行，耗时293.177秒、峰RSS409800KiB，零次截面求解。主要2%导数门通过；近零径向刚度仍保留点相对误差失败。[原JSON](results/free_shell_fold_K21_schur_readback_4f20805d.json) · [完整解释](notes/AMPLITUDE_K21_SCHUR_4f20805d.md)。随后用原31436b6a Newton入口开启同一48×128积分及同一材料环的K25/M5真实松弛，区别于原云端64×128 K25任务；新空间须实际平衡、括住谷/峰并作相邻核对，导数测试本身不是新临界厚度。

0.6mm/F90的25个实际保存场另由本地修正版2089b5cb…计算连续分段能量上界，参数仍为原两积分级及16段内细分。它与冻结第十一批的原代码分别记来源，现已完成264.7856秒的实际读取；完整有限积分结果、近零膜能及参考比较失败门见[连续路径说明](notes/F90_FEASIBLE_PATH_4f20805d.md)。参考规定族能量只复用既有已验值。

#### 原K25实际中断后的原源续算

运行46931697963的64×128、K25/M5任务在310分钟后留下1261个真实截面，后续归档成功。恢复器54a317d9逐核原ZIP、1261个成员和5044个原数组载荷，不重算旧场。首次本地续算增加11态后中断，第二次由同一fa0a95e4求解器实际读入1272态继续；完整身份见 [恢复说明](notes/AMPLITUDE_K25_RECOVERY_4f20805d.md)。只读 `restore_only=true` 回执与实际启动回执分别保留。

从公开工件开始按 `parameters/free_shell_fold_K25_resume_4f20805d.json` 调用 `scripts/amplitude_fold_resume_4f20805d.py`。若持有实际新增11份NPZ及其原启动文件，按 `parameters/free_shell_fold_K25_delta_resume_4f20805d.json` 调用 `scripts/amplitude_fold_delta_resume_4f20805d.py`；包装字节与已执行的replay_local_delta.py完全一致。没有这些本地数组时使用第一条公开原源路线，不能用空白占位或重命名数组绕过哈希。数组不入Git，其成员、原载荷和元数据SHA均在追加清单；原始退出与实际命令小回执保留。

执行器恢复、部分克隆瘦身、磁盘满后的逐文件校验迁移，以及普通main推送成功的实际记录见 `results/executor_publish_recovery_4f20805d.json`。主分支已在2026-12-03 00:13:27 UTC接收三项恢复提交；临时PR随后关闭而未合并，没有改写公共历史。上述恢复不改变数值验收门。


### 11.18 已返回结果的实际复现、K25余项和工作流修复（4f20805d）

0.2 mm K17的324态来自 run46931697963、源码fa0a95e4、artifact15671016193，完整工件及972个raw-NPY负载哈希已核对；不重新求平衡。`parameters/free_shell_H150_h020_K17_summary_4f20805d.json`固定所有入口和输出SHA。恢复后的Node实际执行与先前V8输出逐字相同。以下读取签名原小表，绘制0.1/0.2/0.6 mm三张总/膜/弯图和方位往返图：

```bash
python scripts/amplitude_returned_plots_4f20805d.py --out /tmp/q151-returned-plots
```

已实际执行，得到972个原生记录和4张PNG；没有新平衡或再积分。`results/amplitude_returned_plots_4f20805d.json`保存源码、加载器、原生/读场小表、Node重放与PNG哈希。合并972行作图CSV只保留生成脚本和哈希，不另提交重复整表。各厚度已有逐态小CSV仍保留，图片标题明确空间门未通过。

固定指距/freebottom的子运行46979218720已完成原缺失129…144及8次释放。`contact_fixed_free_resume_archive_audit_v2_4f20805d.json`区分实际原二进制核验与中断后小回执重建；`contact_fixed_free_resume_curve_4f20805d.{json,csv}`包括完整曲线、逐点门及峰位置。原129个状态、数组及父链逐字不变。`scripts/contact_cycle_work_audit_4f20805d.py`用冻结CSV并执行原生产`work_balance`交叉核对；命令和来源在`notes/CONTACT_COMPLETION_REPRESENTATION_AUDIT_4f20805d.md`。5°表功差不能替代真实2.5°/1.25°加载细化。

相位表示检查已在本地真实执行：`contact_phase_nested_audit_4f20805d.py`和`contact_phase_halfstep_plan_4f20805d.json`的原V2字节保持；实际命令、包版本和来源见`results/contact_phase_nested_execution_4f20805d.json`，完整小结果见`contact_phase_nested_common_n8_t64_4f20805d.json`。原排序F2.5仍不通过；追加主元方案虽保持旧201列且sampler过门，直接几何源门仍失败。没有把它标为可接受的完整F2.5空间，不再派相同云诊断。

K25原64×128下真实新增61个截面清单为`free_shell_fold_K25_local_delta_1273_1333_4f20805d.json`，SHA256 b87c10d1cf1057756684a83b6bf017837b03c144d584b6f0f63fcd3f69e2a653；已保留数组不入Git。`amplitude_fold_delta_inventory_4f20805d.py`从真实缓存重建这份清单，不嵌入数组。两个下侧根及膜/弯抵消见`free_shell_fold_K25_lower_pair_4f20805d.json`。

第十二批只发两项物理余项，原参数归档为`extension_jobs_4f20805d_twelfth.json`。`free_shell_fold_K25_upper_tail_4f20805d.json`的v2入口实际来源预检已通过，回执`free_shell_fold_K25_upper_tail_v2_preflight_4f20805d.json`，但该预检未新增平衡。其15个上侧目标从官方1261场及真实标量锚续做，未声称把本地72数组移到云上；`free_shell_fold_K25_same48_cloud_4f20805d.json`则由真实K21中心在相同48×128积分上进入K25，不冒充恢复旧本地5个中断步骤。两项仍须独立积分和相邻空间2%核对。

工作流改为只由main的active request变化触发push，防止检查点分支重复排队。回写时只把本worker的新receipt提交cherry-pick到当前main，再逐次pull/rebase检查规则差异并非强制push；使用`--no-thin`避免部分克隆为打薄包下载大量旧delta基础。新回写分支尚待第十二批实际运行验证，旧#16两个job是求解/上传/哈希成功而回写失败，不归类为物理求解失败。新的census脚本支持离线完整字段投影回放，当前16run/107job结果已两次实际重现；在线模式尚未执行，仍需实时检查新增job。


### 11.19 K25两轴读场及局部角步、源分片驻点纠正（4f20805d）

K25原两根不重新松弛，完整数值链见`notes/AMPLITUDE_K25_PAIR_QUADRATURE_V2_4f20805d.md`。原native/96/192/384输出、第一次缺失角向计算exit137与恢复结果均保留。新增192×256实际86.145 s，峰RSS520156 KiB；与原192×512比较角向，与原192×512→384×512比较径向。v2汇总明确以细级绝对值为分母，零分母给null/绝对差，旧对称相对差仍列辅助；两次执行JSON/CSV逐字相同。复现：

```bash
python scripts/amplitude_fold_pair_summary_v2_4f20805d.py --parameters parameters/free_shell_fold_K25_lower_pair_readback_v2_4f20805d.json --out /tmp/q151-pair-summary-v2
```

接触相位源采样检查`contact_phase_source_sampling_4f20805d.py`使用冻结halfstep计划的四图、71个2.5°相位和10个独立留出角；每种128/256/512源采样324对。256/512源图误差通过1e-7，但这不单独证明完整新增试形空间稳定或任何新物理循环通过。结果JSON给出六源码、14几何依赖和三个输入场哈希。

第十三批的手持任务`contact_local_angle_paths_4f20805d.py`从完整子artifact15670344876的实际F15/L2场续做：前向25°索引5、返向35°索引137。两种加载步2.5°/1.25°、两方向，共24个新场，保留原壳空间、罚参数、接触积分、冻结优化器和每步稳定性检查；逐态检查点后使用原24×128/48×256读场。四个文件及两个真实anchor的`--verify-only`已执行，回执`contact_local_angle_archive_preflight_4f20805d.json`；这项不冒充新的F2.5空间求解。相邻角步指标用细级分母，膜/弯/总能、幅值、力矩、表面应变及两指力均列出。

同批两项源分片径向任务见`notes/RADIAL_EQUILIBRIUM_CORRECTION_4f20805d.md`，独立于已实际执行但未通过径向驻点的uniform pilot。原v1代码/结果保持；v2支持逐块模式、续存检查点与细级分母。只派zero90/well30；full90本地逐块进行。活动参数在`extension_jobs_4f20805d_thirteenth.json`原样归档，共3个物理任务，前批K25不重发。


### 11.20 四厚度归档与90°源分片平衡（4f20805d）

h040的333成员、324 NPZ、972原始NPY和父链已实际核验。以下只读取官方归档及已保存小表，无新平衡或再积分：

```bash
python scripts/free_paths_h040_returned_figures_4f20805d.py --archive "$Q151_H040_ZIP" --out /tmp/q151-h040-returned
```

已实际生成1296条原生作图记录、h040总/膜/弯图和独立命名的四厚度方位图；旧三张幅值PNG只列哈希，不重复提交。两份h040审计表与原交付SHA逐字相同。输出、软件版本和源脚本见results/free_paths_h040_returned_figures_4f20805d.json；完整来源和原/细分母门见notes/AMPLITUDE_H150_H040_K17_RETURNED_4f20805d.md。

满幅90°新场在源855肩跨度的G3实际纠正、G5独立读回已完成；三能量、三个积分节点应变峰和两级余力通过本项门。恢复完整G5使用amplitude_radial_finish_4f20805d.py（SHA ffc54244…），每8径向点一块，1110块已完；准确命令、原父/新场/16,146字节完整JSON及精简恢复表的不同身份见notes/RADIAL_EQUILIBRIUM_CORRECTION_4f20805d.md。原均匀96→192失败结果不删除。

新增amplitude_nested_equilibria_4f20805d.py保持材料环、体架、M=5及积分规则。原K17新载荷丢失后，--native-start明确从官方旧native父场独立求K21，只复用已通过K17的数表比较；K21→K25才沿实际新场连续，二者与原K17分支是否对应另核；amplitude_nested_spectrum_4f20805d.py只供其真实系数工件返回后核完整切线。本地原载荷恢复遇磁盘满，独立K21启动又以137退出，尚无K21驻点；小中断表保留。第十四批只派native-start模式，原字节恢复模式不重复发云。物理完成与否另看该入口的实际receipt。

h020固定指距自由端的真实父包为artifact15675139739（run46926975423），内部300分钟预算退出124；保留88态至返程285°，只续88号280°至144号0°，再按完整曲线选择释放事件及独立读场。新薄入口contact_resume_h020_4f20805d.py单独固定原清单，不改已验h060恢复器的身份。最新接触空间的512角独立读场及实际状态传递见该批参数与回执，不能用纯表示检查替代新的平衡。
