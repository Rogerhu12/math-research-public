# 同一完整真实场的 R98／R99 时间证书整合入口

日期：2026-11-28。**本条只有完整源码与真实 compile/help 准备；没有真实 own-fixed 场或新时间网格证书。**

新增源 `analytic/qr_fixed_actual_linear_time_certificate.py` 把已完成的真实 R98 时间常数、R99 空间 Hessian、全闭图 metric 以及由 metric 引用的完整几何四份证书接在同一来源上。它不给调用者提供手填 η、R、σ、K 或 H₂ 的入口，也不从有限采样补造缺失常数。

## 1. 唯一实际来源与完整身份

入口只接受真实 own accepted QR fixed-metric return 的完整结果。两份时间／空间报告须同 source_run、final physical-H、raw、完整 packet、mean/runtime/baseline/port/native manifest、fixed_problem、geometry bundle、完整 atlas、规范帽与 phase/held/cut/字面半柱长。原时间报告必须完成全部11组件并有完整输入检查；空间报告还必须保留完整高度零模和真实背景空间导数。

完整 metric 的 `closed_geometry` 引用直接给第四份实际证书；其真实 source、全部依赖与 original tail、mean、accepted packet、cut、physical-R identity 必须对应同场。几何的原 accepted-gate provenance 与时间来源逐项相同，不把旧场或仅 design 来源改 label。

时间报告可来自真实 direct complete-map 或 own-geometry complete-definition 两种壳；整合器分别读原壳，不改其 status。它比较两份实际 atlas、节点引用、bundle 和 accepted source，不能单以文件名不同误说定义改变，也不能仅因数据相近混用两个场。

六份数学生产者／代数源固定到已登记 SHA；实际输入和所有 source hashes 在消费及发证前检查。此项是完整场的数学身份要求，不另设人工审批或旧证书重跑。

## 2. 读取的准确量及保守选择

真实 R98 三常数从 `R98_constants` 读取，真实空间界从同场 `R99_constants` 读取。当前入口使用已证明的保守选择

$$
B_2=\gamma H_2,\qquad
(e_0,e_1,b_2)=\frac1{8n^2}(M_2,M_{g,2},\gamma M_2).
$$

Hessian companion 同时给出的较紧独立 B₂ 保留在报告中，但没有默默混进另一个公式。完整 metric 直接给 operator η，原 whole geometry 直接给 R、σ、K，所有数均为真实严格证书的 Fraction 字符串。

入口调用原冻结 `linear_time_geometry_transfer.py`。原 R99 的正支撑、完整曲率及全局 reach 下界适用于全部材料点、全部真实时间和直线同伦参数 u∈[0,1]。原 R98 Gram 界

$$
\eta_{\rm lin}\le\eta+\frac{V_{g,1}^2}{4n^2}
$$

用于理想分段线性时间族本身；本整合器**不把这个 metric 目标上界额外宣称给每个中间直线同伦**。两项报告分别记录，避免把全同伦的几何传递范围误写成更强 metric 结论。

无 `--intervals` 时，原 Fraction helper 找到这组充分界首次同时达到原 metric≤1e−6、reach/D≥3/100 的正整数，并按原算法核前驱。指定该参数时只检所给整数。基础几何没有足够严格余量或给定层不足时，输出 `unresolved` 并返回2；它不是实际图失败或不可能性证明。

## 3. 保留的完成责任

结论只针对同一真实积分定义场在真时间节点上的理想线性插值。它不加载 Cartesian 数值模型，不重建有限 prefix mean，不执行 BVP/native、旧连续盒或旧角积分，也不产生实际时间采样或网格。

原时间端点在定义上保留；一个**已经真实证明**逐点固定的共同 H 会由线性性保留，但入口不凭此证明本题所需 H 的存在或尺寸。原端点 full-E(3) 距离若已另证也保留，入口没有支付该端点距离。原有限 GL 位置函数的返回 jet 不冒真导数。

数值时间精化、同固定 g 的径向／谱精化、完整空间 Cauchy 或精确等距存在性以及 README 其余完成标准仍是独立责任。本条的所有实际运行旗标均保持未执行，不能以该入口收尾。

## 4. 复现接口与真实准备

```bash
python topics/visible-flex-held-10pct/scripts/resume_20261128/analytic/qr_fixed_actual_linear_time_certificate.py \
  --complete-time /scratch/SAME_ACTUAL_OWN_FIELD/time/summary.json \
  --spatial-hessian /scratch/SAME_ACTUAL_OWN_FIELD/spatial-hessian/summary.json \
  --complete-metric /scratch/SAME_ACTUAL_OWN_FIELD/closed-metric/summary.json \
  --outdir /scratch/SAME_ACTUAL_OWN_FIELD/linear-time-certificate
```

以上是未来真实输入齐备时的复现示意，没有对这些示意路径调用程序。输出必须在源仓库之外，保留完整参数、引用和准确界；没有科学数组进入 Git。

实际工具块 `5d8cbe` 的 py_compile 与 `--help` 均返回0，合计0.42684118899887835秒，最大子进程RSS11520KiB。没有载真场或假接受包，没有重跑 R98/R99 已付代数。实际小 receipt 位于 `held10-root-preparation/linear-time-certificate-20261128-a/preparation.json`，SHA256 `6170b012cb4f90cad175251abc9063e738de442f837b0dab05772d08d46a3458`。源SHA及六个真实来源 SHA 的只读一致检查保存在配套JSON中。
