# 独立零闭合 SO(3) 分支：完整源码静态审查与纯报告读取

本记录只登记完整源码、符号链与实际纯文本检查。没有在本地执行场、残差、根、J/J*、曲率、QP 或科学 fixture；也没有一个实际零闭合方向可据此宣布成功。公开 Actions 的实际新 baseline、完整方向、失败和末场仍须另行返回。

## 1. 本记录精确绑定的完整源码

[Original interface specification, lines 6–22](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-26-zero-closure-SO3-static-review-and-report-reader.md?plain=1#L6-L22).

## 2. 实际静态审查范围

新场采用世界坐标左乘修正，原全量自由 core、全部共享五次旋转变量和 H 均保留。两个泡的轴由固定材料角图给出，不从当前旋转场重选。静态核对了泡的径向导数、轴随角度的一、二阶导数、完整 Rodrigues 一阶及二阶角导数、`T_s`，以及它们到 `F, F_s, F_phi, F_ss, F_sphi, F_phiphi` 的完整积分和拉回。

端点根数值迭代全部 detach。对给定原变量 y，数值根及其角 jets 构成 Z；完整约束为

$$
R_0=C,\qquad R_1=C_\phi+C_z z_\phi,
$$
$$
R_2=C_{\phi\phi}+2C_{\phi z}z_\phi
  +C_{zz}[z_\phi,z_\phi]+C_z z_{\phi\phi}.
$$

实现用该完整约束对 Z 的真实 6×6 或 9×9 数值 Jacobian，而不是只用 C 的 3×3 对角块。值保持的 surrogate 为

$$
Z_{\rm used}=\widehat Z-\operatorname{stopgrad}(R_Z)^{-1}
 \bigl(R(y,\widehat Z)-\operatorname{stopgrad}R(y,\widehat Z)\bigr).
$$

前向仍是已经求得的数值根；一阶参数导数为在该数值点求得的 `−R_Z^{-1}R_y`。这是完整隐式一阶链的数值实现，不是有限 Newton 步的导数。根残差、积分和舍入尚未包围，因此不能把它冒充精确根分支导数的已认证误差界。该 surrogate 不提供二阶参数导数；代码与读取器均明记这一范围。

当前 core 逆图也使用完整一阶隐式导数。core/H 到端点系统及全六 jet 的依赖没有冻结；固定 theta0 与当前 phi_c 没有混为一个变量。全三行 metric 残差保留，包括精确公式中恒零、数值计算仍读取的径向行。未将 `E=1` 当作省掉实际 E 读数的理由。

根缓存按当前全量点及 literal binary64 角身份保存；新点清空缓存，order 1 到 order 2 的升级补齐第二角导数与相应 Jacobian。静态核对未见以旧点根、6×6 Jacobian 或旧有限失败替代新点完整读数的路径。

## 3. 来源、初值与真实失败的边界

几何接口核对新算子的真实 `grid_fields/point_fields/point_vjp/prepare/domain` 的 codefile SHA，继续核对完整 base 模型、固定 scalar 定义和身份；原 192 行选择器只通过新世界坐标六 jet 与原全量自由变量的完整转置使用。新接口没有调用旧物理场拉回。

直接 `hΔ` 分支的完整末场可作为原变量 seed。seed 报告须属于精确完整直接求解器 `606e00485be3625378916cfa66f6da1803b82005ba14959610bb1a4be7cfb1f9`，真实 bundle、base 模型、固定 g、carrier 均核对；其历史地点进入新永久集合。seed 只复制原变量，新零闭合表示改变物理场，重新完整读取新 baseline，不继承旧 Phi、几何值或证书。

同零闭合模型的 restart 另走完整自身 schema/source/model/bundle 检查。工作积分精度和根求解策略仍如实记录，不能从 checkpoint 的旧读数直接宣告新读数。常数 H² 型范数与全量变量保持，阻尼数值及其单位由新完整 norm 记录承担。

初始根、metric 或完整几何读数若失败，求解器现在保存 `complete=False`、`actual_initial_read_error`、实际 root 诊断及 `initial_failed_candidate_is_not_an_accepted_field=True`，然后传播真实异常。该记录不是可接受场，也不是全局不可行证明。已读的完整公共 slack Phase I、逐方向 C 与真实线筛主体保持；顶层 `CommonSlackRows` AST 与直接完整求解器一致。

## 4. 找到并实际修正的报告阻断

零闭合层使用自己的完整 core 逆图。直接 base 的旧有限 Newton core 路径未执行，所以它的 `minimum_inverse_root_rho` 仍为初始化 `+inf`。原新稿直接把 `base.metadata()` 放入报告，会使 `json.dumps(..., allow_nan=False)` 在第一次保存时失败，连诚实的初始根失败报告也写不出来。

最终 `5b4c...` 仅在该嵌套 metadata 中把未执行的 base core 两个诊断置为 `None`，明记 `base_core_inverse_path_used=False`；没有用 wrapper 的成功数值冒充 base 路径执行结果，没有更改 base 定义、源文件或数学场。共享低层 counter 仍完整保存，并声明不作分源执行次数的分离归因。零闭合层真实 current/all-attempted core 统计另有字段。

## 5. 新纯读取器的合同

[Original interface specification, lines 67–86](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-26-zero-closure-SO3-static-review-and-report-reader.md?plain=1#L67-L86).

## 6. 实际检查与尚未支付的责任

最终新读取器已实际通过纯 AST parse、compile、重复字面键/关键字检查、无尾空白检查和 `--help`；完整几何归因函数与原读取器的 AST 相同。没有构造数值 fixture，也没有实际新科学报告可在此读取。静态审查未见余下所核接线的阻断；这不替代 Actions 实际执行。

以下字段始终明确为 false：连续 metric/几何证书、完整 uniform IFT 条件验证、连续闭合 root 分支、根误差包围、角 root jets 向外包围、积分误差包围、由根失败推全局不存在，以及原课题的完成宣告。精确径向恒等式只属于精确公式，不能抵消普通计算的根、积分、逆图、scalar carrier 或舍入误差。后续仍须在实际同场承担全角/全径向几何、幅度/reach、all-t、固定 g 的精化和足够小的 solver floor。
