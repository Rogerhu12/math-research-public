# telaviv/p-adic-log-products：固定提交的 Lean 声明、依赖与本题适用范围

核对日期：2026-12-03。职责：全局文献与接口审计。这里没有宣布本题取得新的非消失输入，也没有把作者提供的编译日志称为本会话独立执行的内核验证。

## 1. 冻结版本与实际读取范围

公开仓库：<https://github.com/telaviv/p-adic-log-products>。

- 主提交：`9e4570067a2140f7193e3befee3bf0f1335419d8`，提交时间 2026-10-19T17:51:03Z；实际 commit 对象给出的 tree 为 `c646d8493b401f0dc789381886f9af5d1e706c25`。
- `lean-toolchain`：`leanprover/lean4:v4.35.0`。
- `lake-manifest.json` 固定 StrongSix 为 `telaviv/strong-six-exponentials` 的 `1625bdf3c0a7d9222bacd876d738d7540109bea6`；Mathlib 为 `56a005855ea17e0b0958f73ec801ae140b0a1679`。
- 本次通过只读 GitHub 文件接口读取主仓全部 50 个 Lean 文件和固定 StrongSix 的全部 78 个 Lean 文件，共 128 个文件、1,223,724 个字符；每个返回的 blob SHA 都与对应冻结树一致。README、TRUST、manifest、toolchain、Axioms 亦已读取。
- `LogIrr.Final` 与 `LogIrr.General` 的递归 import 闭包共 90 个模块，其中本两仓 89 个；唯一外部顶层 import 是固定 Mathlib。不是只读了标题或摘要。

关键源码的冻结链接如下。

| 文件 | 实际内容 | blob SHA |
| --- | --- | --- |
| [LogIrr/Lp.lean](https://github.com/telaviv/p-adic-log-products/blob/9e4570067a2140f7193e3befee3bf0f1335419d8/LogIrr/Lp.lean) | `L`、`Lt`、RoyCor2、BakerBrumer 的精确定义 | `83a84089e55ca383694f5bb405b2215145a496a5` |
| [LogIrr/Final.lean](https://github.com/telaviv/p-adic-log-products/blob/9e4570067a2140f7193e3befee3bf0f1335419d8/LogIrr/Final.lean) | 无外加主定理假设的 Roy、BB 及 E2 声明 | `aeea181233245b57d5a90971b045ce24f924de18` |
| [LogIrr/General.lean](https://github.com/telaviv/p-adic-log-products/blob/9e4570067a2140f7193e3befee3bf0f1335419d8/LogIrr/General.lean) | 一般 Galois 对数乘积定理 | `c90a6dabc2fe0405ea82f25f20a5efa32edaa665` |
| [LogIrr/Roy/Theorem1.lean](https://github.com/telaviv/p-adic-log-products/blob/9e4570067a2140f7193e3befee3bf0f1335419d8/LogIrr/Roy/Theorem1.lean) | 所谓 field-generic Theorem 1 的量词与对象 | `763e41b238b62caf03e2d4a0ac67ec5f23d0d512` |
| [LogIrr/Padic/Main.lean](https://github.com/telaviv/p-adic-log-products/blob/9e4570067a2140f7193e3befee3bf0f1335419d8/LogIrr/Padic/Main.lean) | p 进插值行列式、Liouville 与 multiplicity estimate 的主证明拼接 | `7a6fb61fe4e4645fea95429027ed17fb5103814e` |
| [LogIrr/Padic/MultEst.lean](https://github.com/telaviv/p-adic-log-products/blob/9e4570067a2140f7193e3befee3bf0f1335419d8/LogIrr/Padic/MultEst.lean) | 把 StrongSix 的代数重数估计用于 Qbar 内嵌于 Cp | `4123b21588548ba4041eb66d5388e95def5f1825` |
| [StrongSix/Thm1/MultEst.lean](https://github.com/telaviv/strong-six-exponentials/blob/1625bdf3c0a7d9222bacd876d738d7540109bea6/StrongSix/Thm1/MultEst.lean) | 实际群 `GPt`、不变微分和 `MultEst` | `bedde884f1b9e3227697d6a6d90e815e59318ea9` |
| [StrongSix/M2/Classify.lean](https://github.com/telaviv/strong-six-exponentials/blob/1625bdf3c0a7d9222bacd876d738d7540109bea6/StrongSix/M2/Classify.lean) | Ga × Gm 的代数子群分类 | `063b4f9a65cfae00af032b0cc36cbf6d1eac77c8` |

## 2. 主声明究竟是什么

固定素数 p。Lean 中 `Qb p` 是 Cp 内 Q 的相对代数闭包，`U p` 是 `||x−1||<1` 的开盘，`logU` 是通常的收敛对数幂级数。精确定义为

\[
L_p=\operatorname{span}_{\mathbf Q}\{\log_U(x):x\in\overline{\mathbf Q}\cap U_p\},
\qquad
\widetilde L_p=\operatorname{span}_{\overline{\mathbf Q}}(\{1\}\cup L_p).
\]

`LogIrr.royCor2` 的结论是：若 `x : Fin 2 → Cp` 和 `y : Fin 3 → Cp` 各自对 Qbar 线性独立，则六个乘积中至少一个 `x i * y j` 不属于 `Lt p`。这是 toric 强六指数定理的乘积形式，并非关于任意六个半阿贝尔对数的声明。

`LogIrr.bakerBrumer` 的定义只收录本证明所需的 n≤2 两种情形：L 中非零元素不代数；L 中两个 Q 线性独立元素与 1 一起对 Qbar 线性独立。

`LogIrr.e2_unconditional` 给出 p≡3 或 5 mod 8 时，规范化的 `log_p 2 · log_p(3+√2)` 不在上述 `Lt p`；另有共轭版本。两个对数在代码中都是先取 N=p²−1 次幂进入 U，再除以 N 定义。源码没有用一个未定义的全局 Iwasawa 对数代替它们。

`LogIrr.General.thm51_unconditional`（实际 namespace 是 `LogIrr`，声明名为 `thm51_unconditional`）的假设是

\[
t,u\in L_p,\quad t\ne0,\quad
\sigma(t)=a+bt\quad(a,b\in\overline{\mathbf Q}),\quad
u,\sigma(u)\text{ 对 }\mathbf Q\text{ 线性独立},
\]

其中 σ 是 Cp 的连续自同构；结论为 tu∉Lt。`thm51_fix_unconditional` 取 σt=t；`thm51_pm_unconditional` 用 u 的有限 σ 轨道、u≠0 和 σu≠u、σu≠−u 推出所需独立性。它没有删去 `t∈L`、`u∈L`，也没有把某个一般高度值自动识别为这种对数。

## 3. import 追溯排除了隐藏的一般半阿贝尔扩展

主要证明链实际为

`Final` → `FromThm1` 与 `Padic.Main`；

`Padic.Main.waldschmidtTheorem1_p` → `theorem1_of_multEst' multEst_Qb'`；

`multEst_Qb'` → `Padic.MultEst.multEst_of_isAlgClosed` → `StrongSix.M2.MainB.multEstB`。

`StrongSix.Thm1.MultEst` 中的点类型明确为

\[
\operatorname{GPt}(K,d_0,d_1)=K^{d_0}\times(K^\times)^{d_1}.
\]

群律是第一部分相加、第二部分相乘。不变导数是 `Σ w_i ∂X_i + Σ w'_j Y_j ∂Y_j`。`M2.Geom` 使用 `(x,y)↦(x,y,y⁻¹)` 的仿射嵌入；`M2.Classify` 把代数子群写成加法线性子空间与由整特征切出的环面的乘积。这些是 Ga^d0 × Gm^d1 的具体构造，不是以任意交换代数群为参数的抽象接口。

`Roy.Theorem1` 虽然对底域 K 与子空间 LK 使用泛型参数，但在那里 `WaldschmidtTheorem1 K LK` 只是待证明的命题；无条件实例只在 LK=`L p` 上构造。不能把 LK 换为椭圆或半阿贝尔对数空间后仍引用同一个已证明实例。

全部 128 个 Lean 文件的源码中未发现 elliptic、semiabelian、Coleman、高度配对或 regulator 的定义/桥接；结合上述实际类型和完整主声明，可以确认此冻结档案没有提供本题需要的半阿贝尔至 toric 对数 reduction。StrongSix 的 `CM/` 是 **Cohen–Macaulay** 环与模，而不是 complex multiplication 椭圆曲线。

## 4. 额外公理的核查级别

本次对两冻结仓全部 128 个 Lean 文件去除嵌套块注释、行注释和字符串后，检查代码中的 `axiom`、`sorry`、`admit`、`sorryAx`、`native_decide`、`implemented_by`、`unsafe`、`macro`、`elab`、`syntax`、`run_elab`、`initialize`，没有命中。也没有依赖一个仓外自写 theorem 模块；主闭包在两仓外只进入固定 Mathlib。这是源码静态审计，支持“未看到自加公理或绕过证明的代码”的结论。

[Axioms.lean](https://github.com/telaviv/p-adic-log-products/blob/9e4570067a2140f7193e3befee3bf0f1335419d8/Axioms.lean) 实际包含 44 条 `#print axioms` 命令。作者的 [TRUST.md](https://github.com/telaviv/p-adic-log-products/blob/9e4570067a2140f7193e3befee3bf0f1335419d8/TRUST.md) 记录了一次 9142 jobs 的成功构建，并把每条声明的依赖列为 `[propext, Classical.choice, Quot.sound]`。这是作者提供的结果；本会话没有在当前机器重新运行 `lake build` 或这些命令。该子代理执行环境当时没有 Lean/lake/elan，并报告空间不足；根执行环境后来仍可使用，尚未在其上执行此构建。本审计不把这个限制改写成数学否定，也不把未运行说成已通过。

TRUST 还准确注明：从上述盘内定义到所有代数数的 Iwasawa 对数之对应只在随附纸面说明中证明，未形式化为全局定义。对于现有 toric 定理，可以继续使用已发表的原文；如以后确实调用此档案新增声明，则应保留上述精确定义，并在可用环境对冻结版本运行对应的内核与 axioms 检查。

## 5. 与本题两个实际对象的接口

### 5.1 四个 mixed heights

#16 R16/R19 中的四个固定 mixed heights 具有半阿贝尔解析子群定理给出的 Qbar 线性独立性质。当前没有把这四个数写成上述 Lt 中元素的恒等式，亦没有从通常 Sha 的两个正余秩推出一个满足 toric 六指数独立假设的 2×3 纯对数矩阵秩一。这个档案没有补上这两步。不能把它的 field-generic 命题当成已经证明的任意半阿贝尔版本。

### 5.2 R17 的实际交叉单位

R17 已算出的原始交叉单位 U 属于 M=Q(√30003)，且 N(M/Q)(U)=1。因而每个相关 Galois 共轭都是 U 或 U⁻¹；对 u=log_p U，总有 σu=u 或 σu=−u。于是 `thm51_unconditional` 要求的 `u,σu` 对 Q 独立失败，`thm51_pm_unconditional` 的两个排除条件亦失败。在 R18 的素数集合上 M 本就完全分裂，更直接有 u∈Qp 和 σu=u。

这说明不能仅把 R17 的 u 填入档案的二次对数乘积实例，就得到缺失的原始低阶类非零。R17 的混合全局杯积 β≠0 仍是有效的独立进展；尚需证明原始坏 jets 导致这个**同一个 U**具有 β 所阻碍的特定提升，或其他真正连接通常 Selmer 的互反律。Lean 的 toric 定理没有提供该连接。

## 6. 对剩余主命题的影响

本次得到的是准确的可引用范围与一项已完成的形式化档案审计。没有新增无穷多个 p 的 original low-jet 非消失，没有新增 actual augmentation Fitt2 非零，也没有新增从 R17 非零 β 到两原 Robert/Katz 类的比较。因此全局 G0 保持不变；对纯代数数对数的六指数输入早已有原文可用，不必为相同 toric 结论另开一条数学路线。
