# W/b0、f=0 的整个第一 NV 因子：新完整 N1 范数与 C63 合成原排除

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**结论：在本篇明确的特征 1009 原单位图内，整个 $f=0$、$T+u\sigma=0$ 附加图已经排除。** 新完整 N1 的唯一首次八阶范数输入实际返回一个 110 次纯 $\zeta$ 必要式，其全不可约因子次数为 $1,1,1,3,14,83$，没有 63 次因子。它与此前已证的单重不可约 C63 必要覆盖互素；一元 Bézout 定理与两条完整原来源合成原理想为 1。

这一结论严格属于特征 1009 的当前 W/b0 原图。本文不把模排除直接抬升为特征零 f0 排除，不宣称整个 f0 或整个 W 为空，也不恢复已撤回的 Bv 单位。

## 1. 当前原图与结论的准确含义

沿用当前 W/b0 图的原单位环，并附加

$$
f=0,\qquad T+u\sigma=0,\qquad
\zeta=u\sigma=-T,\qquad v=1/u.
\tag{1}
$$

设

$$
\mu=2\lambda-3,\quad
A=2\lambda^2-2\lambda+1,\quad
B=4\lambda^3-6\lambda^2+3\lambda-1,
$$

$$
\kappa=\frac{uQ\ell}{A_*},\qquad
T=\kappa\mu,\qquad
D=\ell A-T^2.
$$

本输入沿用的分母支持来自已刊原单位 $u,e,k,V_{\rm bar},Q,\delta,\ell,M,m,k+2,Q-2,\Phi,k+4,T_0,A_*,J-Q,2u-1,P_{02}$；原 $\sigma$ 单位使 $\zeta$ 为单位。式 (1) 与 b0 还使 $\mu=-\zeta/\kappa$ 在本附加图为单位，但没有由此支付整个 W 的 $\mu$。

新源没有使用 Bv 或 $\mu+2\zeta v$ 的单位，没有 G36 的模单位，也没有反演旧支持的范数。Bv0 整图此前被撤回的泛覆盖不参与本证明。

令 $\mathcal I$ 表示这个准确原坐标图中所有必要原条件的理想，保留 W、真正 dual E1、两个 singleton 均值、原矩与完整 N/P。本文证明

$$
1\in\mathcal I.
\tag{2}
$$

因此在当前特征 1009 的完整 f0 原商中，$T+u\sigma$ 的整个零闭支为空；等价地，它在该原商中是单位。这个支付不被移到 $f\ne0$ 或未局部化的其它原图。

## 2. 此前已完成的 C63 原覆盖

此前唯一 source4c9f 的实际范围见：

[第一 NV 因子的 C63 原覆盖及 504 参数长度](R150-appendix-unit211-W-b0-f-zero-first-NV-factor-C63-original-cover-and-504-parameter-length.md)。

它使用正确 dual E1 的两个交叉项，已经实际返回：

1. 泛域完整原 C102 必要式；
2. 全因式分解及原重数；
3. 前五个完整常数域的真原返回，其中一个 rank6 域用旧支持八次正目标和完整 atom DAG；
4. 由这些原返回支付前五个因子在原商中的单位性，连同其中一个因子的四重厚度，严格缩至单重不可约 C63。

准确代数后果为

$$
C_{63}(\zeta)\in\mathcal I.
\tag{3}
$$

不是仅断言有限点集属于它的零集。C63 首一不可约，次数 63，规范系数序列 252 字节，SHA256 为

d833dd23363a57fb25c36bf1ec3011ea96a46ad090c436c27302ffa756ba92f0。

旧 63 次域没有完成 32 列、秩或目标 checkpoint。它的整个未返回尾保持冻结；本次没有再生 C63 系数、重新执行四均值 32 列或进入那个域。

此前必要参数长度 $\le504$ 是未闭时的有效上界；本篇用新原条件排除了该命名图，而非续做旧域矩阵。

## 3. 新完整原 N1 与真正自由八元环境

新目标是之前四均值输入未使用的完整 N1：

$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP_{02},
\qquad w=\lambda-1+\zeta.
\tag{4}
$$

完整 N4 始终定义为

$$
N_4(z)=2\tau(dz^2)-F_2\tau(z^2)
-4\tau(z)\tau(dz)+2F_2\tau(z)^2+\tau(zKz).
\tag{5}
$$

新源先从同一原 Gram 返回 $F_2=0$、原 E0/N0/P1 及二、三矩恢复，再以 (5) 的完整极化构造 (4)。没有调用普通 mean(1) 替代 dual 系数。

紧凑计算按新纯证：

[完整 N1 极化与八阶原范数接口](R150-appendix-unit211-W-b0-f-zero-first-NV-factor-original-N1-polarization-and-eightfold-norm-interface.md)。

源实际返回其中三个原 trace 及全部极化。记 $a=1-\ell$、$U_2=bX^2+cY^2$、$S_2=bpX^2+cqY^2$，完整式为

$$
\begin{aligned}
N_1=4\{&
S_2-uU_2+aQV-\tfrac12VT_0+a(u-1)T_0\\
&+bct[T_0+(2u-1)x-3\delta y-aQ-ut/2]\}
-4\lambda wP_{02}.
\end{aligned}
\tag{6}
$$

必要三角环境仍是

$$
q_\lambda=-F(\lambda,\zeta)/8,\qquad
q_v=v^2-\frac{9A+2\zeta^2+2\mu\zeta}{4\zeta^2}v
+\frac{\mu A-4B}{4\zeta^3},
$$

$$
\begin{aligned}
F={}&4(\lambda-1)\zeta^3+4(3-2\lambda)\zeta^2\\
&+(-12\lambda^3+8\lambda^2+4\lambda-6)\zeta
-8\lambda^4+12\lambda^3-8\lambda^2+4\lambda-1.
\end{aligned}
\tag{7}
$$

其准确普通原来源是

$$
q_\lambda=-\frac{\sigma}{8}NV,\qquad
q_v=\frac{L_b}{4\zeta u^3},\qquad
L_b=A_*T-uQ\ell\mu.
\tag{8}
$$

这里 $NV$ 是完整原值。源没有把商中零余式代替 (8)。

由于两条显示首一关系，环境

$$
\mathcal B=\mathbb F_{1009}[\zeta,\zeta^{-1}]
[\lambda,v]/(q_\lambda,q_v)
$$

在固定基

$$
(1,\lambda,\lambda^2,\lambda^3,
v,\lambda v,\lambda^2v,\lambda^3v)
\tag{9}
$$

上真自由秩八。原图是它加其它关系、旧单位局部化后的商；自由性并没有被反向冒充完整原图自由。

## 4. 固定八阶范数及所有普通原乘子

写实际原有理式

$$
N_1=N/d_N,\quad NV=N_V/d_V,\quad L_b=N_b/d_b,
$$

所有实际 $d_i$ 都已检查只含旧原单位支持。

只计算新 N 的八个基倍，先除 $q_v$、再除 $q_\lambda$。每列完整返回

$$
b_jN=\sum_i M_{ij}b_i+L_jq_\lambda+V_jq_v.
\tag{10}
$$

实际矩阵 $M_N$ 为 $8\times8$，64 个条目全部非零。其规范矩阵序列 5868 字节，SHA256 为

81876618b2730b1f92a0be1513a8d873751ebc9bd79afd867d211590376111da。

新目标完全按输入预定：

$$
\Delta_N=\det M_N,\qquad
c=\operatorname{adj}(M_N)e_0.
$$

唯一实际返回了非零范数、首伴随全部八坐标，以及

$$
M_Nc=\Delta_Ne_0.
\tag{11}
$$

范数的约分后分子次数 113，分母仅为 $\zeta^{10}$；八个首伴随坐标的分母仅为 $\zeta^{11}$ 或 $\zeta^9$。没有把内部高斯主元支付为原单位。

令 $C=\sum_jc_jb_j$。普通短除及全部坐标实际返回

$$
NC-\Delta_N=Q_\lambda q_\lambda+Q_vq_v.
$$

由 (8) 得完整原身份

$$
\boxed{
\Delta_N=d_NC\,N_1+
\frac{\sigma Q_\lambda}{8}NV-
\frac{Q_v}{4\zeta u^3}L_b.
}
\tag{12}
$$

源先合并这三个实际 raw 乘子，再清终端纯 $\zeta$ 分母；终端 LCM 次数 12。随后对目标与全部三个实际乘子同时约去共同纯 $\zeta$ 内容，次数 3，并重新回乘 (12)。

同时取消共同内容后，纯目标次数 112。只剥已付 $\zeta^2$，得到

$$
G_{110}(\zeta)\in\mathcal I,\qquad \deg G_{110}=110.
\tag{13}
$$

其规范序列 437 字节、111 个非零系数，SHA256 为

181b86074fff4789e2f9036d677552a386a98fccc65a8ebd1f0a8d6102831b56。

这里的共同内容精除没有删除它的零纤维：三个实际原乘子与目标一起普通精除后又完整回乘。只有 $\zeta^2$ 的单独剥除使用旧单位性。

为排除仅有理函数相等而未回原多项式的缺口，源最后还将全部实际原分母乘回。若精除后的 raw 原乘子为 $A_i$、目标为 $\zeta^2G_{110}$，实际普通身份是

$$
\boxed{
\zeta^2G_{110}\,d_Nd_Vd_b
=\sum_{i=1}^3 A_i\,\frac{d_Nd_Vd_b}{d_i}\,N_i.
}
\tag{14}
$$

三项 exact 除法及 (14) 的全部普通系数已经返回。它的目标 profile 为
$(\deg_\zeta,\deg_\lambda,\deg_v)=(126,13,12)$、总次 143、
7568 项，SHA256 为

38aebea51cd7b93a7177409f5346446dd181dd7319bae9a6e0e825bc7921e384。

因此 (13) 是完整原局部化理想中的必要式，既非裸八坐标零余式，也非模秩外推。

## 5. 新 G110 的完整不可约因式

对本次新 $G_{110}$ 的唯一首次完整 $\mathbb F_{1009}$ 因式分解已完成，所有因子与重数乘回恰为目标。

| 因子序号 | 次数 | 重数 | 规范 SHA256 |
|---|---:|---:|---|
| 0 | 1 | 1 | 583222f5a677efbc09c568332540303d066e341bd50a453f1b9db6bc6a04863d |
| 1 | 1 | 8 | c02cbd4631d9e470be6c1dbdcaa0ea5e26531e78aaf6d7bb4cd4e98c4ba46245 |
| 2 | 1 | 1 | e8965fe3414f3b3f5178f03092f9d68ff88ebba98fe93652d53b6e41f2b6e65d |
| 3 | 3 | 1 | 6f7353c1b77164a4f5c6889e76e07f030252be7a15f072f1766a83e72e6a8588 |
| 4 | 14 | 1 | fdb84f76205d12bd9fcf7636711fa7df51359a7817d8a4167c8b9dcad77a790f |
| 5 | 83 | 1 | b7f6b778a2fee7455ff87e7996c7bba38c8d519542689787a75da0897c4e7ff4 |

加权次数为 $1+8+1+3+14+83=110$。
这里不删除八重一次因子，也不把多个根各自选择后拼成同一点。

表中没有 63 次不可约因子。因为 C63 已证不可约，完整分解立即给

$$
\gcd_{\mathbb F_{1009}[\zeta]}(G_{110},C_{63})=1.
\tag{15}
$$

**本次实际只凭不可约因子的次数就已经足够。**
没有使用哈希相等推断多项式相等，也没有载入或再生旧 C63 系数。新源中事前写好的 SHA 比较保留规则未被用来排除一个同次数候选，因为根本没有 63 次新因子。

## 6. 全原商的 Bézout 合成与厚度

由 (15)，存在普通 $A(\zeta),B(\zeta)\in\mathbb F_{1009}[\zeta]$ 使

$$
A(\zeta)C_{63}(\zeta)+B(\zeta)G_{110}(\zeta)=1.
\tag{16}
$$

将 (3)、(13) 的完整原来源代入 (16)，即得 (2)。

这个最后步骤是由两条已完成的原必要身份和新完整因式所支持的严格一元 Bézout 推论。程序没有实际打印对旧 C63 的 Bézout 乘子，本文不冒称已计算或保存该组新系数；其存在性已经由已证互素充分确定。

所有原厚度保持：前一 C102 到 C63 的原四重因子已经通过整域单位性消去；新的 G110 的八重因子在全乘回中保留。式 (16) 是理想恒等式，因此排除的是整个原商及其任意幂零厚度，不仅 reduced 点集。

也不要求 C63 域中任何未返回秩。旧域尾仍然冻结；本次新的 N1 条件通过独立普通原范数提供了与 C63 互素的支持。

在原 f0 商内，(2) 亦等价于

$$
1=A_0+(T+u\sigma)A_1,\qquad A_0\in I_{\rm f0},
$$

所以 $T+u\sigma$ 在这个准确商中为单位。本文没有给 Bv、全局 $\mu$ 或 G36 新支付。

## 7. 唯一实际执行与只读核对

本次是本地 Linux 终端 Python 的一次执行，不是 GitHub Actions 数学 run。

- source blob：3efcd3a3c23e9edf1a86212dc64adee9e3283043。
- source SHA256：1f837a8a76ec76ebd16b88954cd07af8cff96b3691c5844429307518ba20f6df。
- source 大小：24391 字节。
- source/read commit：9f139cde825a94a0249c1a5145998c56b672cd95。
- input blob：4ff66519443c0146560b6d8d644d04cc645f444b。
- input SHA256：7600a52c18cc19f1df13a8771d31bc0be5106561aef4034ad7b7240b823a0a15。
- 开始：2026-11-29 04:02:05.376470 UTC。
- 结束：2026-11-29 04:02:07.897554 UTC。
- driver：2.5210655580012826 秒，最大子进程 RSS 48568 KiB，exit 0。
- 数学最后完整记录：2.468105469997681 秒。
- Python 3.12.14，python-flint 0.9.0。
- 原限额：120 秒 / 1 GiB；外 135 秒，没有 timeout 或追加预算。
- stdout：11689 字节，SHA256 ec717132daf57f4b247b9f2049f4bf3485d2e59129b3b2780b1f100cd8b6b206。
- 共 **5 条**完整数学记录，stderr 0 字节，无未解析 stdout。
- 源调用次数：1。

五条实际 checkpoint 是：完整新原恢复、全部八列、非零范数/首伴随、三个完整原终端及全部分母、完整新因式与 C63 比较。最终统计包括八列、八伴随坐标、九次普通首一除法、一次完整原 numerator 返回、两次实际原分母返回、一次最终普通全分母返回及一次全因式乘回。

本文作者只读了现成回执全部五记录，并用相同 JSON 规范重新组成已经存在的记录文本，得到与 driver 完全一致的 11689 字节及 stdout SHA。没有执行数学源、补跑因式、重新计算范数或进入旧 63 次域。

源、输入及小 metadata 回执：

- [唯一源](../notes/2026-11-29-unit211-W-b0-f-positive-first-NV-factor-new-N1-eightfold-original-norm-mod1009-8542.py)；
- [事前冻结输入](../notes/2026-11-29-unit211-W-b0-f-positive-first-NV-factor-new-N1-eightfold-original-norm-mod1009-8542-input.md)；
- [实际小回执](../notes/2026-11-29-unit211-W-b0-f-positive-first-NV-factor-new-N1-eightfold-original-norm-mod1009-8542-execution-summary.json)。

## 8. 保持的未闭范围

本篇关闭的是特征 1009 原单位图内的整个第一 NV 因子 (1)。f0 的其它原支和 Bv 补图仍按现有准确来源保留；原 char0 的积分模型与逐单位约化是另一个必须独立证明的步骤。

本文没有任何特征零 f0 空性、整个 W 空性、总规范点数、未知矩阵轨道或通常 Hilbert 不变子空间问题的结论。
