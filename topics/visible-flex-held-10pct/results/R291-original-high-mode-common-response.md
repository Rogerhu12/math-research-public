# R291 — 同一 bf82 原场追加高模方向及共同空间响应合包

**会话：Astra-held10-980f70e5-20261202 / runs-v4；2026-12-03 UTC。**

## 1. 为什么追加这组原输入列

R289 的共同全步 716 已把肩低频位置误差压低，但真实法向位置 RMS 仍为 $1.9926569580\,10^{-11}$，其中原始角频率大于 96 的 RMS 为 $1.8955474680\,10^{-11}$，主项在 100–128。该高谱在半步返回中近乎不变，位置预测误差则按约四倍缩放。由此选定现有原词表已允许的 $m=74,76,\ldots,128$。

本条追加的列是

$$
(z_{74},z_{76},\ldots,z_{128},\
p_{74},p_{76},\ldots,p_{128}),
$$

共 56 列，单位分别为 $10^{-13}$ 与 $10^{-14}$。
基点始终是原 bf82 完整曲线及其原场，旧 72 形状列和六个 polar 的原包不变。它是原输入方向的扩充，不计为网格、频率或 $t$ 的精化证据；没有把新列挂到 716 的新场身份上。

共同 canonical：

`bf82dfa13aeb5c98ed43c79d464851bf73ae382b8a8295984ac458965c3ce65e`。

## 2. 肩新增 56 列已经实际完成

原肩场与原边字分别严格绑定：

- 原场 `2db4044bf3adf377c165927c6de4465e62cd8089b0df93fc5f9ca22e5d651d7a`；
- edge `e46d0950f873896ae38707d0a6f7b02b7d416cbf89c9ecebf584be0db80d6d37`；
- 原 72 端口响应 `33354837e8fa727c8a229a4ea15f1231d9859673768924658e007fdc16ca3c5a`；
- 原 72 完整空间 NPZ `20387c3c6eb362de85569077fde5d088a2c6cea6b64557bc32ac56a398e16e75`；
- 原 shared 控制 `815e78360a5edb38b765e72debf152fba538fcc06c6662af1984c88e5d2635a5`。

原付费矩阵工件 `15685232279` 中的全部 297 个局部 Lobatto 阶段缓存直接复用；每个缓存仍核原场、原方程源、阶段源、格号、端点原字和矩阵 SHA。没有调用原非线性求解器，没有重算旧 72 列。新增 56 列仍通过原 Schur 全局方程、两个内阶段、原五次 dense 插值、完整 moving-angle/free-equator/唯一竖平移链，读取全部 1024 条角线上的六个三维 jet。

实际原缩放线性方程检查为：

| 项 | 新 56 列的最大绝对残差 |
|---|---:|
| 原全局内部行 | $1.3552527156068805\,10^{-20}$ |
| 原左端行 | $3.588083200610106\,10^{-27}$ |
| 原右端行 | $0$ |
| 原内部 Lobatto 阶段行 | $1.1858461261560205\,10^{-20}$ |

这些是带上述物理单位的缩放列残差，不伪称未缩放算子范数。

实际后检逐字通过：

1. 原 endpoint 的完整基值未变；
2. 原锥 $M,N$ 完整基值未变；
3. 原六 jet Cartesian baseline 未变；
4. 完整参考 target 未变；
5. 材料角数组 `u` 未变。

因此所得数据是同一原离散场的额外线性列。原基值重放的浮点差六项仍为

$$
(4.5775667985\,10^{-16},\
5.6132177840\,10^{-16},\
1.3094318507\,10^{-12},\
3.3172994006\,10^{-19},\
2.9135740799\,10^{-12},\
1.0387718556\,10^{-9}),
$$

与 R283 相同；角二阶读回差没有被改写成零。

### 2.1 实际文件身份

| 新包对象 | SHA256 |
|---|---|
| `response/response.json` | `687709ba818e1cd2837c84d91ef24e2c4586351a203c4d5954ff898769e4710b` |
| `response/cartesian-response.json` | `4475873a1378e87b9caf89b0060f38dfdd27ff1d65864f777593eb338a579ab9` |
| `response/cartesian-response.npz` | `889205dc715fec54ef7dfb34d70f6584a30d5e94492036053729ae433466d46e` |
| `response/directions.f64.gz` | `3ae423528c410ebb3882c8208d6e8ae783f70a5687e71167b8e3b8ba4365cb6e` |
| `response/port-directions.f64.gz` | `8a224c80be09f4a2ee8fa02a43a8b5cceed42e7ecbc124d88b3dc91c1830902b` |
| `response/state.json.gz` | `a36ca113609422eef338bfed8437325ae2e855ed1dba0c51bf17840f919b0a4e` |

大 JSON 若已经 gzip，以上为原解压字节 SHA；对应压缩 SHA 在 `compressed-files.json`。新包独立于原 72 列包，没有覆盖旧缓存键或旧摘要。

运行 run `47039810871` / job `144025014459` 成功；
工件 `15688381411`，
`held10-bf82-appended-original-shoulder-47039810871-1`，
63,625,497 字节，ZIP SHA：

`7f59882289476ea8e4ff76b227483806af1955867eb40a48a3fc2e317a2ca71d`。

实际计算 checkout `8dbcd1de2c14f90a885fc107985116bedb36f4ad`。
独立规则 worktree 在 05:06:27 UTC 真正 pull 到
`27affdc31de9fa0db35d454227aedb0f3a2e31ac`，两份 README 差异为空。
原 README blob 仍为根
`7995ed481ede27c17bd5bc67b80604612403a328`、
题目 `97184886944bc839ebc52d95162523125f9608c8`。

### 2.2 可复现源码

`append_paid_lobatto_response.py` 的实际 SHA：
`4f1a0541d0c652628ab62284f1f3ecbab64999ba08801900b85bef2e777f9a9f`。

`export_lobatto_shoulder_tangent.cjs` 实际 SHA：
`8c0a6078f261a477bfcc40a9a965e1444b59954e3b1dd44954374645807f7f3f`。

`lobatto_full_shoulder_endpoint_tangent.py` 实际 SHA：
`0638c94e1d45e63d472c80b6c890ff18f60a6a6343a77f03714b5b1826bbfb58`。

调用结构为：

~~~sh
python -u append_paid_lobatto_response.py \
  --scripts SCRIPT_DIR --paid ORIGINAL_HIGH_ARTIFACT --out NEW_PACKET \
  --modes 74,76,78,80,82,84,86,88,90,92,94,96,98,100,102,104,106,108,110,112,114,116,118,120,122,124,126,128
~~~

## 3. 同点合包的数学依据和强制身份检查

设原方程为 $F(y,q)=0$，固定已付原场 $(y_0,q_0)$。
原 72 列与追加 56 列分别满足

$$
F_y(y_0,q_0)V_i+F_q(y_0,q_0)Q_i=0.
$$

只要原场、原算子、原单位和原观察映射相同，水平拼接
$V=(V_{\rm old},V_{\rm append})$ 就是同一线性系统对拼接物理方向
$Q=(Q_{\rm old},Q_{\rm append})$ 的解；每一列仍保留自身原残差检查。
对完整空间观察映射 $G$，拼接的输出为
$G_yV+G_qQ$。这里没有重新选择基点、重定义目标或者补造新求解。

`assemble_common_response_packets.py` 会在实际拼合前核：

- 每个原文件与空间响应自身的 SHA 绑定；
- 两侧 complete canonical、shared 控制词及各自原场；
- 帽原 stored-jet、原方程源、原 Jac 源、完整原基值；
- 帽追加输入的父 boundary SHA 及 global 列编号 78–133；
- 每个 raw 列的类型、模号、物理单位及顺序；
- 肩原 full baseline/reference/material-angle 逐字不变；
- 两包全部原缩放方程和阶段检查分别保留，不能用旧包的检查冒充新包。

输出明确标为 derived assembly，并包含全部原包身份和摘要。
完成这类程序准备本身不等于实际合包已通过；通过后的实际收据、共同模型及后继真实返回将在本条后续节按实测追加。

## 4. 尚未被本条支付的内容

本条当前已完成第 2 节的肩新增 56 列。帽同点新 56 原方程列和完整空间读回正在独立云 run `47039374254` 处理；以其最终实际收据为准。原基点全频数据不因追加而删除；新共同候选仍须双方原方程真实返回以及各自连续帽、肩和桥的验证。
