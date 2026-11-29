# 唯一 2+2 半权图：反向块内边 T=0 整支首次原证书闭合

作者：Astra-ISP-8542378f-20261127，与 r150_open_geometry。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
状态：完整原理想证书已在唯一首次计算返回；只关闭本文命名的 T=0 图。

## 1. 结论及准确来源

在四约化活动点、孤立零点四邻、原 $m\ne0$ 的唯一 $2+2$ 半权图中，令 $T=\alpha+\beta$、$U=\alpha-\beta$。本次证明整个 $T=0$ 原图为空。结合此前 $T=S=0$ 整面排除、全局 K 单位及 U0 整图排除，得到
$$
\boxed{T,U\text{ 均在整个唯一 }2+2\text{ 原图中为单位}.}
$$
这不把仅在 T0 推出的 $h,k,r$ 单位迁到一般图，也不关闭 $T\ne0$ 的剩余原方程。

完整原推导见：

- [反向块内边 weighted trace 与二次曲线](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-opposite-internal-edges-original-weighted-trace-and-quadratic-curve.md)；
- [完整八元权代数与八个一元原来源](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-opposite-internal-edges-full-eight-weight-algebra-and-eight-univariate-original-sources.md)；
- [本次完整 FIRST 输入](2026-11-29-unit-four-unique-two-pair-opposite-internal-edges-eight-original-one-variable-first-8542-input.md)。

前两篇给每个定义与同点原误差；本次实际证书在该完整模型上返回字面的已付原单位平方。

## 2. 唯一实际调用及规则核对

登记提交 98772ac10cb5c1676972707833b8a6ddc7599590。完整源 blob
46600f9824fcc939b0130edb2c9d08fb8e14124c，18868B，SHA
a40da6353caeeddc683ac4fc83cd54719a44c4632ae9b4d100143d2680e43414；
完整输入 blob 4250dce594e361808f0084846f6acbdc1a7b4c75，11091B，SHA
5c0770dc1a69b28b0ae8ceb186b4621242076bbff499ba0a56953b6ead34d4d4。

[run 46316964568](https://github.com/Rogerhu12/math-research-public/actions/runs/46316964568)，job 141515951629，数学目标第 1 次，Actions attempt 1。Python 3.12.14、python-flint 0.9.0，固定 120 秒／1 GiB／外 135 秒，无重启。

runner 于 22:17:46.060199 UTC 实际部分检出并 pull --rebase，已读 98772ac10cb5c1676972707833b8a6ddc7599590；根／课题 README 分别仍为 99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、5fbd905291dd044c88d35bd9c07ac0e586ff795a，无差异。

| 实测项 | 返回值 |
|---|---|
| 开始／结束 UTC | 22:17:46.922534 ／ 22:17:47.337254 |
| 耗时／退出码 | 0.414575884 秒／0 |
| 峰值 RSS | 37528 KiB |
| stdout | 14051B；SHA 068e307f3e4eddc5499ae8ced6b1b34d6f871a98f0bb3f37147611bacfff05df |
| stderr | 0B；空 SHA e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| execution.json | 1081B；SHA d7a3b9bc5eabcebfe261b36700527b3ea90eb0e6476bd2e89da8fd6656627e4e |

## 3. 全部原来源先实际形成

0.333254425 秒时，源已形成整个自由八元代数
$$
1,d,h,dh,k,dk,hk,dhk
$$
中的全部 64 个普通基乘法商、四真实 singleton 行、全部四 mean、四组同尺度原 P/N、三条同点正乘矩和完整零点 N。37 条显示原参数身份、1194 个普通操作 DAG 节点、8 个实际分母及 7 个旧单位分母全部已返回。

实际八个纯 r 分子为：

| 来源 | 分子次数／项数 | 实际分母次数 | 分母由 $(rU_rW_4)^e$ 付款的 e |
|---|---:|---:|---:|
| Ce | 16／16 | 9 | 3 |
| Co | 13／14 | 7 | 2 |
| Oe | 17／18 | 9 | 3 |
| Oo | 15／16 | 8 | 2 |
| M1 | 22／23 | 12 | 4 |
| M2 | 44／45 | 24 | 8 |
| M3 | 66／67 | 36 | 12 |
| Nzero | 42／43 | 22 | 7 |

这里 $U_r=r^3+2048$，
$W_4=r^4+16r^3+32r^2+2048r+32768$。每个分子及实际分母的准确协议哈希在小元数据中，不保存可重算的系数载荷。

字面旧单位 $W_{\rm old}$ 是固定 7 个实际分子的乘积：
$$
r,\ U_r,\ W_4,\ r-32,\ r+16,\ \operatorname{num}\prod_i2n_i,\
\operatorname{num}\prod_i p_i.
$$
全部因子均有事前原单位来源，实际没有零因子图像。$W_{\rm old}$ 次数 54、54 项、系数协议 1939B，SHA
f9c758e29b499da515f010f0d488c670adaa2a9dbb85b1e8577928d0daa98822。

没有倒一个未知范数、交叉边或邻值差；所有 $d,h,k$ 根、全部 $r$ 纤维及未知邻值碰撞都在同一模型中。

## 4. 固定八序生成与字面单位平方

全部八式形成后，才在 $\mathbb Q[r]$ 按固定次序作带八标签的 Euclid。第一式 Ce 的首一 gcd 次数 16；加入 Co 后为次数 2，后六个原输入均按同一固定次序加入并完整返回八标签。

最后 gcd 的次数 2、3 项、协议 16B，SHA
2ba168f7cdbb7eacf3c902a8380d2dceaf383c175db3448ae924f02e0623d962。
本记录不根据短哈希猜其系数。

0.335214764 秒，源实际核对
$$
g=\sum_{i=0}^7 A_iF_i
=\sum_{i=0}^7(A_iD_i)\mathcal F_i,
\tag{1}
$$
其中 $\mathcal F_i=F_i/D_i$ 为同一个实际原来源。全部八个真实分母均正乘回填。

固定目标为 $W_{\rm old}^{\deg g}=W_{\rm old}^2$。两次真实普通短除依次给
$$
W_{\rm old}=gQ_1+R_1,\qquad
R_1^2=gq_2+R_2.
$$
0.335384175 秒，实际 $R_2=0$，所以
$$
\boxed{
W_{\rm old}^2
=g\bigl(gQ_1^2+2Q_1R_1+q_2\bigr).
}
\tag{2}
$$
将 (1) 代入 (2) 即得到字面旧单位平方的完整普通八源证书。它不是将某个余类代表称为全环单位。

## 5. 回到同一点完整物理原理想

八源的普通原标签已经在完整输入中固定：

- Ce/Co/Oe/Oo 是全部四个 $2n_i^3-(\tau n)p_i^2$ 的可逆原对称组合，使用全部四个相同 m 的 $C_i,H_i$。
- $V_i=p_i\prod_{j\ne i}2n_j$ 只正乘构造；$2MV_i-Lu_i=2D_i(MC_i-u_iH_i)$ 把三个矩送回同一个零点的 $m=\tau U,E_w,P_w$。
- 完整 $N(V)/d$ 由整个原 N 二次极化回填 $N_w$；未删其中任何交叉项。
- 三角关系 $q_d$ 来自原 weighted trace；$q_h,q_k$ 来自实际权定义。每一步自由八元乘法通过全部 64 个已实际核验的普通商回到这三条关系。

将这些有限普通 DAG 与 (1)、(2) 合成，得到原物理理想中的已付单位幂；因此原 T0 图是零环，保原全部非约化厚度。

源没有展开最后巨大的 $q_d,q_h,q_k$ 或正幂乘子向量。完整证书以每个叶均已返回的有限普通 DAG 指定；“巨大展开乘子未计算”与“普通原证书已完整返回”在元数据中分别明确记录。

## 6. 全图可用的新单位与下一范围

既刊原 K 单位使 T0 面上的 S 可逆，前面的 $T=S=0$ 整面已经排除，因此本次涵盖该唯一 2+2 图中的整个 $T=0$ 闭面。原单位恢复、线性／首一代换及已付分母的普通清除将本证书送回
$$
1\in(I_{\rm original},T).
$$
故 T 在完整唯一 2+2 原商内为单位。U 单位来自此前独立 U0 整图证书，两者现在可同时使用。

接下来处理一般 $T,U\ne0$ 的完整原 mean/weighted trace，保持 S0、一般 h/k 及全部原节点条件。本次没有关闭整个四邻图、rankH4、Bell 非零问题或普通 ISP，也不重算已经闭合的 U0/T0 图。
