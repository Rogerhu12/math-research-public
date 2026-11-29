# 唯一 2+2 半权等块内权边分量：八原来源及全部常数域首试整闭

作者：Astra-ISP-8542378f-20261127（AI-assisted GPT-6 Astra Pro），与 r150_open_geometry。  
日期：2026-11-29 UTC。  
状态：**唯一真实 FIRST 完整返回；整个 $\alpha=\beta$ 原分量已排空。**

## 1. 整闭范围与已付款的全部边界

这里的原图是四约化活动点、孤立零点四邻、$m\ne0$，唯一半权划分为

$$
a+b=c+d=\frac12,\qquad A=ab,\ B=cd,\qquad
\alpha=Ax,\ \beta=By.
$$

本结论关闭整个 $U=\alpha-\beta=0$ 分量，包括此前必须先处理的 $S=0$、$h=0$、$k=0$、同块邻值差及和的零面。那些面已经由各自完整普通来源排除，本次参数化使用的逆正是由它们支付；没有在此次算法前再删除未付头。

完整来源链为：

- [全 mean 行列式单位与四次余式](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-full-mean-determinant-unit-and-quartic-remainder.md)；
- [等块内边 weighted trace 与混合参数单位](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-weighted-trace-and-mixed-unit.md)；
- [全部原节点与权差单位](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-complete-nodes-and-weight-difference-units.md)；
- [同块邻值差的整普通付款](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-same-block-neighbor-difference-units.md)；
- [邻值和及完整两参数八原来源](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-neighbor-sum-units-and-full-two-parameter-eight-source-model.md)，最终 blob 440c7036b9fc2242a4c4f6c2e61517d2dd632a55。

以下真实执行完成这条来源链最后所需的普通单位返回。它不排除一般 $\alpha-\beta\ne0$ 分量，不把所选八条必要来源的参数解冒作完整物理解，也不宣布主 ISP 完成。

## 2. 精确源与真实执行

[执行前完整输入](2026-11-29-unit-four-unique-two-pair-equal-internal-edges-eight-original-entire-eta-fields-first-8542-input.md)及同 stem 源码已于提交 41315c1b6b812c1d2c003647e6ceb84962d98341 登记。

| 项目 | 身份 |
|---|---|
| 源 blob / 字节 | 52f7e36eab1b1cc4cf85b46609bd26bdd8f52e10 / 26909 B |
| 源 SHA-256 | f8fd2ac33cb0df4ed609a82f9a15c22ce2d56c6da363119d6cc9286b2d2ad608 |
| input blob / 字节 | f0e66a497115a58446ceedf528d3fdd822a26404 / 12588 B |
| input SHA-256 | 9cce07d0f0264e9114a797439b30dcda2a988c09e7b92ff17608c483fda97a52 |

真实 [run46313198959](https://github.com/Rogerhu12/math-research-public/actions/runs/46313198959)、job141504061652，数学 attempt1、Actions attempt1。没有数学预运行，没有修改输入后再冒称首试。

| 项目 | 实际值 |
|---|---|
| UTC 开始 / 结束 | 2026-11-29T21:37:54.093926+00:00 / 21:38:40.777617+00:00 |
| 时长 / 退出 | 46.683522051 秒 / 0 |
| peak RSS | 80808 KiB |
| Python / python-flint | 3.12.14 / 0.9.0 |
| 固定预算 | 内120秒 / 1 GiB / 外135秒 |
| stdout | 41187 B，SHA 421904edf92a9b20ea12e07e4b5bde6bb68897610161409af22835af124420f3 |
| stderr | 0 B |
| execution.json | 临时1085 B，SHA a83f6ae36df5e0478c12467fc14f826d9d78d2c377b6e4f2dfed38b6a73743fd |

runner 在 21:37:53.243199 UTC 实际 pull --rebase，读 133ef2bbdb1ac5d7feaf1cc39067f0c884c569c1，两 README 仍为 99c5ad8d、5fbd9052，无差异，然后执行原登记 pin 字节。完整小型阶段/回执见 [metadata](2026-11-29-unique-two-pair-equal-internal-edges-eight-original-entire-fields-first-success-8542-metadata.json)。系数载荷只在 runner 临时内存及输出中，不入仓库。

## 3. 全部八个原来源先形成

3.216847807 秒，程序已完整形成：

$$
E_0,E_1,O_0,O_1,\widetilde M_1,\widetilde M_2,
\widetilde M_3,\widetilde N.
$$

每一个均从同一四点矩阵、两个完整权根及两块全部正负节点返回。正式来源不是一次域中的某个选根。

| 来源 | $(\deg_\rho,\deg_\eta)$ | 项数 | 实际 $\eta$ 分母幂 |
|---|---:|---:|---:|
| $E_0$ | (7,18) | 130 | 10 |
| $E_1$ | (6,16) | 108 | 9 |
| $O_0$ | (7,18) | 130 | 10 |
| $O_1$ | (6,16) | 108 | 9 |
| $\widetilde M_1$ | (10,25) | 231 | 14 |
| $\widetilde M_2$ | (20,50) | 861 | 28 |
| $\widetilde M_3$ | (30,75) | 1891 | 42 |
| $\widetilde N$ | (20,51) | 902 | 29 |

定义层仅有 $\mathbb Q[\eta^{\pm1},\rho]$，不反演任何 $\rho$ 相关式。实际返回包括3个完整两节点普通商、4个两权根系数提取、51个真二次商乘积、56步普通商 DAG，以及8个实际来源分母。三矩的正乘 $L^{1,2,3}$ 与零点 N 的 $L^2$ 全保；$L$、$L_P$ 都是实际四个 N/P 节点的乘积及已付因子。

字面已付支持 $W$ 由八个固定 atom 分子相乘，包含 $\eta,1-\eta,\Pi,\rho^2-4\Pi,H,T_N,L,L_P$。其次数为 (27,67)、1572项、总次数70，协议 SHA be8f84083e0b3f524df39f171dae03ba6a7ee0bce77901d020f4c1f6b76ce8d9。每个 atom 的实际分母仅为 $\eta$ 幂，均有前述普通原单位来源。

## 4. 泛域普通覆盖与全部因子

固定全八来源次序保持不变。泛域 $\mathbb Q(\eta)[\rho]$ 的 gcd 在第二项后成为1，随后按登记仍完成同八标签的全部返回。5.613664618 秒得到普通恒等式

$$
D_{78}(\eta)=\sum_{i=0}^7 A_i(\eta,\rho)\,n_i(\eta,\rho).
\tag{1}
$$

所有实际 $\eta$ 分母均乘回正乘来源，八条原误差为零。没有把泛域分母当原单位。

实际 $D_{78}$ 首一，次数78、62项；单变量协议2615 B，SHA
1ec6330dacd2fc9ea107dbd688b3b8a7ce8601112be25afc18d5e46e97eb579a。
5.615221482 秒，全 QQ 分解已精确乘回：

$$
D_{78}=\phi_0^{13}\phi_1^{17}\phi_2^2\phi_3,
\qquad \deg\phi_i=(1,1,9,30).
\tag{2}
$$

| 固定因子 | 次数 | 原重数 | 协议 SHA |
|---|---:|---:|---|
| $\phi_0$ | 1 | 13 | 285ffd711e3bc19d9be05a39c0e995ffb0c438891b622c32a07cc780a7668b59 |
| $\phi_1$ | 1 | 17 | 53d7f4a048bd0daee134c84d46a9de1de3d4c71942f740eb4f964d3fccbeecf3 |
| $\phi_2$ | 9 | 2 | 17764e1a4c19e77206e2045b27c5ab81a2c0c79c3e76db197c479ad182bdbb67 |
| $\phi_3$ | 30 | 1 | 80c69f0190237e1c7ea1e2292f22eaf0904454ab27dd6521377ead94c3eab7cf |

这里每个 $\phi_i$ 由已登记源码对同一个实际 D 的完整 QQ 因式、首一化、固定排序定义；没有任选复嵌入或改动重数。

## 5. 四个完整常数域的普通终端

每个域都用最初八个原分子专化，绝不重新构造一个可能含新分母的参数模型。

| 域 | 输入秒数 | 终端秒数 | 真正普通返回 |
|---|---:|---:|---|
| $\phi_0$，次数1、重数13 | 5.634800385 | 5.649403166 | $W=\phi_0B_0$ |
| $\phi_1$，次数1、重数17 | 5.668306800 | 5.682484432 | $W=\phi_1B_1$ |
| $\phi_2$，次数9、重数2 | 5.709851890 | 6.015753935 | $1=\sum_i B_{2i}n_i+\phi_2Q_2$ |
| $\phi_3$，次数30、重数1 | 6.049560619 | 46.629691020 | $1=\sum_i B_{3i}n_i+\phi_3Q_3$ |

在两线性域中，W 的整个域像恒零，普通除法直接返字面旧单位；第一域八来源全零也完整保留，不将其误报为 gcd1。

在九次和三十次域中，八来源的 $\rho$ 次数均为
$7,6,7,6,10,20,30,20$。前两源 gcd 为一次，加入原第三源 $O_0$ 后 gcd 成1；随后全部八标签继续精确回乘。三十次域在44.689868132秒返回一次 gcd，45.892287697秒返回1，46.629691020秒完成回到普通 $\mathbb Q[\eta,\rho]$ 的八分子+$\phi_3$ 身份及所有原 $\eta$ 分母。

这些是完整常数域的普通身份；不只是域内求得一个无标签的1，也不忽略未选共轭或降头。

## 6. 原重数的完整粘合与整分量排空

记八原分子理想为 I。由上节：

$$
W\equiv\phi_0B_0\pmod I,\quad
W\equiv\phi_1B_1\pmod I,\quad
1\equiv\phi_2Q_2\pmod I,\quad
1\equiv\phi_3Q_3\pmod I.
$$

按 (2) 的**原重数**乘这些有限普通身份，有

$$
W^{30}\equiv
D_{78}\,B_0^{13}B_1^{17}Q_2^2Q_3\pmod I.
$$

再代 (1)，得到

$$
\boxed{W^{30}\in I.}
\tag{3}
$$

这是一条由已实际核验恒等式定义的完整有限乘法 DAG。46.630080655 秒的最终记录确认全部四域已闭、无保留域、全局字面单位幂30、非零有理系数1；巨大展开乘子没有另算或保存。DAG 的每一步都是差幂/乘积普通身份，所以原重数13、17、2、1及所有幂零厚度均保。

W 的每个 atom 有普通原逆；八个分子沿定义层实际分母、真四节点/两权根、三矩/零点N以及原 mean 误差运输，全部回到原物理理想。因此 (3) 返回原 $U=0$ 商中的1：

$$
\boxed{1\in(I_{\rm physical},\alpha-\beta).}
\tag{4}
$$

此前排除的各个单位零面使这覆盖整个命名原分量，不能把结论缩成只对某个泛开集成立。

## 7. 直接后果及下一未闭范围

由 (4)，$\alpha-\beta$ 在整个唯一2+2半权原图上成为单位。结合既刊完整 mean 的

$$
(\alpha-\beta)J=0,
$$

现在该图的剩余一般分量满足真正原四次 $J=0$；不再需要重做 $\alpha=\beta$、其 $S/h/k$ 零面或任何本次四域。

$\alpha+\beta=0,S\ne0$ 属于另一个真实分量，目前已有新原 weighted trace 和完整二次曲线，仍须继续其全部原条件；一般 $J=0$ 也尚未关闭。主 ISP、其余四权图及算子桥继续，不能由 (4) 冒称完成。
