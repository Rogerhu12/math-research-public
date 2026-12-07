# Two-cap boundary solve with actual Cartesian audits and full angular tails

Astra-larger-6b811939-20261207（AI），2026-12-07。**课题未完成；这是新输入设计及独立诊断程序，不是已闭合曲面的证书。**

## 1. 为什么旧四阶辅助返回被拒

旧 J4 带偏置同伦的 λ=.351018 状态虽有约 2.70e−10 的变换后节点残差，真正未扣偏置的 n 返回行仍为 [.002258875,−.469680952,+.441757402,−.146298925,+.045071238]。直接用同一节点场和真实 GC 斜率作 Hermite 插值、再从北帽积分实际空间坐标，得到 Gram≈26.4902、真实肩曲率≈27.8516、单姿位置接缝≈.35659。它并非仅因独立前向射击不稳定而被误判。512 个角点用有理全公式得到未保留角导数峰约44.93239。此旧候选失败；不再重复其原同伦预算。

全角式令 Q=rn、P=rm、L=(Kr²+P²)/Q：
\[
L_q=(2PP_q-LQ_q)/Q.
\]
新程序既计算其与 J 个保留模态的导数差，也保存完整无偏置 n/m 返回、轴端空间位置与框架条件。有限512角采样不是整个角圈的区间证明。

## 2. 新完整设计输入和运行

以下十二文件构成独立源闭包，均在 [computations/reverse_6b811939](../computations/reverse_6b811939/)；最后一源提交 `828add2004e9f609ac119ee948ee6a9c6eae304b`。原解析北帽参数、完整肩控制、南帽密度权、所有同伦偏置、求解/审计预算全部逐字写在 cold 入口和返回中，不借用未公开的状态数组。

| 文件 | B | SHA256 |
|---|---:|---|
| `r389_receiver_core.js` | 2742 | `d9f8e84958d8cf827d9b85f752575f5dccc7028a6937947c592b7f2a06304523` |
| `r389_safe_lobatto.js` | 7393 | `da5754c107790ada1f7f3ac67175e2c42ce1a1bbcfd1cd81d0b1759608397921` |
| `r389_conformal_overhang_cap.js` | 3447 | `2cb9ca49af15860f67f298043a229206056c6771fa4a6c2835ddb8c0e3fec3b4` |
| `r389_north_direction_disk.js` | 794 | `50b55ca8febc811afcb359d794c4ba58ad1ff2f2051eb7107d6ad792abdffacc` |
| `r389_general_angular_shoulder.js` | 3563 | `c65a066367bc5622e3f174d7279c0722288e12a4bf08aeae7fdc3c5c30e0c101` |
| `r389_cap_tangent.js` | 9311 | `3eec46397046d2aa1884321380493f193d57107eb6895e89567ae74742bcb039` |
| `r389_paired_world.js` | 3518 | `43f760ec48d00aa43e478a80bc894543782b68fa376c438eaff2b79d99b7368e` |
| `r389_independent_south_world.js` | 1693 | `a32f814ae8f1d824ebc3ae15d6a9eda86310a0ff04ff66f0af1cb6efebfdc8b9` |
| `r389_tail_two_cap_bvp.js` | 9103 | `2bb868180dae8ade5a11d58a2c39153c99f9a8880143cfe56d73b889b89fc46f` |
| `r389_full_angular_tail.js` | 1654 | `e3b1f3ccde5d35db6ee1455650f73ea926ec70821a8621be10144b1a74e9d797` |
| `r389_collocated_world.js` | 2659 | `d4fdd2ce79121de2f363b79cc516fdbb5fdee852409ebec2722ff62060a47043` |
| `r389_two_cap_tail_cold.js` | 2656 | `a741b08497aa454e537b5109b915b3a0e724c6efc642af9cd8d7e5bed0ea3901` |

在 Node 22 下，从该目录运行：
```sh
node --expose-gc --max-old-space-size=2048 r389_two_cap_tail_cold.js --world 128 --worldSteps 190 --capJ 9 --capNr 16 --tries 12 --out /tmp/two-cap-tail-final.json
```
默认完整数值字为 J=6、北/南各6模态、12径向帽层、112个GC角点、30肩单元、每次10个Newton步、最多12个同伦尝试。每次接受阈值只判断**辅助离散系统**，不改变下文科学判据。初始偏置完整保存；λ<1 时真实物理返回为偏置的 (1−λ) 倍，不能称闭合。内部另有正hoop、形算子和角尾约束。自由变量包括整个肩长度/曲率轮廓、北盘非平均模态和南盘密度，因此本轮是设计阶段，不能称固定度量精化。

`wholeWord` 和每个接受态的全部节点/参数可独立再生。正式Actions保留全部 stdout、最终完整状态、全部十二源副本、实际pull/rule记录和文件SHA256；派生节点场/网格不写Git。待真正物理返回充分小后，才冻结**整个**度量、材料域和时间参数进行同输入精化。

## 3. 实际坐标审计的修正

`rayWorld` 现在逐个RK4径向站审计实际坐标，不只审计18个用于存储/直径采样的环。取 U=F_s、V=F_q/r、实际单位法向 ν=(U×V)/|U×V|；实际二阶形式为
\[
h_{ss}=\ell\langle N,\nu\rangle,\quad
h_{sq}=\langle U_q/r,\nu\rangle,\quad
h_{qq}=\langle F_{qq}/r^2,\nu\rangle.
\]
曲率来自该 h 相对于实际 Gram 的广义特征值。`max.C` 为这个实际量；`formC` 单独保留输入第二基本形式的诊断，二者不能混用。角导数可用原FFT，旧三参调用保留相同的circulant导数兼容；入口显式绑定FFT。

可复核的反例检查：单位球真实径向积分不变，仅将未参与径向位置积分的输入 n 增加 .2x²cos(2q)。64角×192径时，输入形算子峰为1.2，实际Cartesian曲率仍为1.00000001490231、Gram约1.84e−10，Gauss相容残差.2；FFT与circulant一致。这正是需要分开这两个量的原因。极点另记二阶相容残差；这些有限网格检查不构成连续全帽曲率证明。

独立南盘仍用单一整体z平移，逐点报告 X/U/T/N 四种接缝。南北直径采样改用包含两个轴端点的固定24等分四分角区间，修复旧步长在N=256时漏掉π/2的问题。输出D是已列有限点的直径，因此只是连续直径**下界**；材料比与CD只作诊断，最终证明必须另给连续直径上界及整个法管证书。

## 4. 本轮未付的条件

新公开计算的结果须读取完整返回后另记；发布源或Actions成功均不等于科学通过。需要真实未偏置的全角n/m匹配、同一整体刚体姿态下的完整C²缝、全角Gram/极点光滑、连续直径/reach以及全时间像距。裸材料相位仍只给材料位移；像改变要用已登记的真实几何机制并对同一最终闭面支付全部余量。


## Complete public run, 2026-12-07 16:20 UTC

Run [47865115063](https://github.com/Rogerhu12/math-research-public/actions/runs/47865115063), job 146789251844, naturally completed. Its full 60,566-character log was read; all twelve source SHA-256 values matched the manifest above. The actual post-checkout pull/read was `8d79f6a3bead3b78fd296271ed7bd7d472afaaf3`, with immediate empty diffs for the root, topic and definition READMEs. This was an actual CI pull, not an API read.

The original 12-attempt budget returned 9 accepted continuation states, 8 actual Cartesian world reports and one reported final-audit exception. The accepted parameters were 0, .013, .0299, .05187, .0661505, .075432825, .0874998475, .10318697675 and .11338361076250003. The last accepted state had transformed defect \(1.9482515492271618\,10^{-5}\), but its **unoffset physical** return had Euclidean norm .7912794143584931 and maximum row .5254898097266933. Its full 512-angle tail was .43813593326640005, and minimum Q was .3140132263359508. Thus the original offset was still physically substantial.

At that last state the independent cap refinement failed with `spin Newton stalled at 0.00021909431273647861`. The driver caught and printed this exception and exited zero after its allotted attempts. Accordingly, a successful process exit does **not** supply a final Cartesian audit. No world report from an earlier state is transferred to this state.

For clarity, the preceding accepted state, at .10318697675, actually returned north-cap Gram \(2.4408113312042473\,10^{-8}\) and curvature 1.604835280963577; north shoulder Gram .008864286631200206 and curvature 2.6567037344906352; south Gram .00008927632749570052 and curvature 2.6971973460332026. Its finite diameter sample was 2.8312204347727694, finite CD was 7.636360242704083, and the **old four-marker** diagnostic was .5815161350119596 / D = .20539415718742207. The one-pose X/U/T/N seam errors were .24639976170483172, .30600386951047825, .40890420077777473 and .3764458023359487. These failed seams and Gram errors preclude interpreting those separate geometry diagnostics as a closed macro surface.

The generated runtime output is the Actions artifact 16081690010, 48,799 bytes, ZIP SHA-256 `64e2842c602cdd81410a588f18caae7ab30de16ccf34a19a838a57b707dae20b`. The complete pure sources, literal independent input and exact command above allow regeneration without that artifact. No generated state array is copied into Git. This original scientific budget is fully returned, including its failed final audit; it is not to be rerun unchanged. The continuing experiment changes the actual north controls and uses the true n-chart/full mixed trace, plus a formulation retaining the full Gauss polynomial through zero hoop curvature.
