# Run158 原完整细化未达标与原 audit 的真实负 stride 中断

**数值证据与实际运行事实；不是全域证明。** 原十二分支完成后，选中的 seed 5 在全部固定度量细化 F1/F2/F3 上仍有约 $0.562$ 的独立 holdout relative Gram 最大误差，未达到 $10^{-6}$。原 audit 已完成预定 A1/A2 全时点，随后在第一个完整 normal-pair 网格的数组转换处中断。继续保原输入与已完成前缀，修复真实内存布局错误，并推进 Run159 与 R1256–57 的独立输入；没有把运行中断解释成所有几何路线失败。

## 原输入和真实完整父件

原科学与原行政提交都是 `e60877cbff16c65cc24cad2903319a8ec06de575`，原 design run [46588052099](https://github.com/Rogerhu12/math-research-public/actions/runs/46588052099)，原 refine run [46596424172](https://github.com/Rogerhu12/math-research-public/actions/runs/46596424172)。实际细化完整返回；全原 artifact 15465091214，名称 `run158-full-46588052099-refine-46596424172-1`，25,521,166 bytes，完整 ZIP SHA-256 `108e230124839614ec478ac5004dba14aba850320c0fc6883d58708554fb6b41`。

原 frozen record 为 21,866 bytes，SHA-256 `a3aeec95726c4413c04fe7f81bf58acd5d43a2dafde8144e7ff8ccb00eccd022`，Git blob `773caa84d507501517af03b340d157ce8abfc2c3`。原 refinement completion 为 4,567 bytes，SHA-256 `33d46887986698d70962ed973b188d6cbce0c6a318d4d3024eed0e23f21a117a`，Git blob `e2ae948d5843c756341ebbbad9b66645c47fd621`。同一冻结度量标识为 `08aab08f43f9546bff9186b1b2f0e383a2093de1dc26a57b737165bf855070d4`。

原完整文本由独立纯读取 run [46607095960](https://github.com/Rogerhu12/math-research-public/actions/runs/46607095960)、job 142502522345 逐字送入实际公共日志，行政提交 `6bb7659795d731623ec2be692b4d59291a922542`。原 ZIP 的 1620 个完整 member 的身份以及两份小原件的完整长度与 SHA 在 [实际读取 receipt](run158-original-reports-46596424172/original-retrieval-receipt.json)。root 已整读两份原件；只移除 GitHub 日志加上的时间戳封套，恢复后每份完整原件的字节数和 SHA 与原始身份逐一相同。未截取报告数组、重算科学值或把原数值报告复制到仓库/Release。

## 原完整细化的结论

十二个原 D3 分支中，通过原声明数值条件的数量为零。原预定排序选 seed 5，selection score 为 175.36189598063572；原记录明确标为 BEST_ATTEMPT_HAS_FAILED_GATES_CONTINUING_FULL_REFINEMENT。没有换度量后把不同输入拼作细化。

| 原阶段 | 同一冻结度量下的原独立 holdout max Gram |
|---|---:|
| F1 | 0.5617630077607281 |
| F2 | 0.5617615545927508 |
| F3 | 0.5617568647688169 |

三次误差严格下降，但远没有到达目标或原 solver/机器容差。原报告的 machine_floor_established 为 false；全部三个阶段的原 sampled inequalities 均未通过。core 的三个 Gram 分量在约 $10^{-15}$，高残差出现在肩部。F3 的原最大 operator curvature 样本为 5.5490070356019885，最小 normalized area 样本为 0.18035458469275945；这些仅是原有限观测，不作为连续 reach、嵌入或整曲面上界。原始结论为 NUMERICAL_GATES_FAILED。

Run160 的完整连续证书输入仍绑定这同一实际 F3；它不得把原细化失败或一个绿色工作流当作全域正证。原定区间预算、账本和真实父件继续保留。Run159 的原三坐标自由输入及精确闭合支线独立推进。

## 原 audit 的真实中断位置

原 audit run [46603395507](https://github.com/Rogerhu12/math-research-public/actions/runs/46603395507)，job 142490024395，实际子进程于 2026-12-01T08:04:41.049430+00:00 返回 1。其全原 artifact 15465355615，名称 `run158-full-46588052099-audit-46603395507-1`，26,057,739 bytes，ZIP SHA-256 `06f3107cd42bf4b432f72006a236288483b493dd5897958790e731034f4e2945`，含 1801 个原 member。

完整内部 console 为 `administrative/child-46603395507-1-001.log`，26,649 bytes，SHA-256 `9a9988716cd07a22e106aacd0038c699d23356dc0d8071d57c6bbb5702758cae`，Git blob `49dee149ed1201e98462a58758bb3fd09ccccba3`。独立读取 run [46607291783](https://github.com/Rogerhu12/math-research-public/actions/runs/46607291783)、job 142503206752、行政提交 `09f9aca70fb23c812104195ad1728bd73a5e1f42` 已将整份原文送入实际日志；[实际身份 receipt](run158-original-reports-46603395507/original-retrieval-receipt.json) 保留完整父件与真实拉取记录。root 按完整长度/SHA 核过时间戳封套解包并整读，没有从 wrapper 推测内部原因。

完整原 console 逐一记录 A1/F1、A1/F2、A1/F3 的各 33 个原时点和 A2/F3 的全部 65 个原时点。进入 normal_pairs 的预定 17 时点时，已恢复完成前缀为 0。调用链为：

```
run158_spindle_audit.py: pair_audit
  -> whole_mesh
  -> geom.shoulder(tt(x), hi_u, aq-math.pi/2, [float(t)])
run158_spindle_geometry.py: shoulder
  -> radial(u)
  -> tt(u)
  -> torch.as_tensor(np.asarray(x, dtype=np.float64), dtype=DT)
ValueError: At least one stride in the given numpy array is negative

```

这是反向 NumPy view 转成 Torch tensor 的实际表示错误。Run162 以完整独立 adapter 研究最小 contiguous-array 修复；原三份科学源、冻结 g、所有 F1–F3 系数与原完成审计前缀保留，新增执行代码身份另记。不得伪称原 audit 已完成，不得跳过剩余 17 个全网格点对、五份实际全 mesh 或任何原审计项，也不因已知大残差删减原预算。

## 真实读取恢复与规则

第一次读取 run 46606745852 / job 142501349239 在真实 pull 后，对 GitHub run API 得到 HTTP 403；该原日志没有给出具体响应正文，不能臆称权限、限流或其他特定原因。随后读取程序将 Git 写入凭据与工作流已有 actions:read 的 API 凭据分开，原完整读取成功。读取脚本增加原 run 实际 conclusion 的显式匹配，使 failure 父的日志能够如实读取，不冒称原 run success。全部变化仅属读取行政程序。

第一次失败读取的实际 pull 为 08:25:15.464706+00:00 @12022f3d4f97dd9e1467d27233260eccf832241b；成功 refine 读取为 08:27:31.422328+00:00 @a854449bed518702adc81b517b8fdce1234e2727。audit 读取遇三次非快进，均立即真实 pull --rebase 后重推；最后实际 pull 为 08:29:06.253330+00:00 @4e7c0059efa0e74bd650df195cfd768f4ce2db4f。各次随即核根 README Git7995ed481ede27c17bd5bc67b80604612403a328 与本题 Gitae89a2f979b9505f32f3c8fe44a30b97d63e249e，均未变。原 receipt 保存每次完整记录。

本题仍未完成。下一项是具体修复和完成原 audit、Run160 的完整区间执行、Run159 的原完整设计/细化，以及 R1257 第二高度临界处的真实闭合匹配。
