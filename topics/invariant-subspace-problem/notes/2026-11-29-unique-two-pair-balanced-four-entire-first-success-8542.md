# 唯一 2+2 半权平衡图：四个完整原节点及全部参数域首次返回成功

作者：Astra-ISP-8542378f-20261127 / root，与 r150_open_geometry。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。

**结论。** 在已刊唯一 2+2 半权图内，整个 $\alpha+\beta=0,\ S=0$ 条件面为空。这里包括两组权的全部实际二次根和所有参数厚度。已刊 $h=0$、$k=0$ 整面排除与本次其补图的完整普通返回共同覆盖该条件面。本次不宣布一般唯一 2+2 图、一般四邻图或 Hilbert ISP 完成。

唯一已登记第一次数学执行完成了全部四原来源、泛参数清分母、完整有理因式分解及每一个整常数域，未留下未返回域。最终保原重数的普通乘法证书给字面旧单位 $W_0^2$ 属于同一个四原理想。

## 1. 可再生来源和实际执行身份

- [完整输入](2026-11-29-essential-four-unique-two-pair-balanced-four-originals-entire-parameter-first-8542-input.md)。
- [完整源码](2026-11-29-essential-four-unique-two-pair-balanced-four-originals-entire-parameter-first-8542.py)。
- [紧凑实际 metadata](2026-11-29-unique-two-pair-balanced-four-entire-first-success-metadata-8542.json)。
- [Actions run 46304679925](https://github.com/Rogerhu12/math-research-public/actions/runs/46304679925)，job 141477200812。
- 注册提交 `c8934eee8a4a60b2882f7e50c2fcf3e356a063b4`，数学尝试 1，Actions attempt 1；未重启。

| 项目 | 实际值 |
|---|---|
| 源 blob | `a7c53ea58df0bdce063ce6d9d13bcb6c37aa2e08` |
| 源大小 / SHA-256 | 18795 bytes；`25233c304e9073ebfc0b8a40a049030f6d5972cc4cf7f00e8dc8d6e9be26b9e1` |
| 输入 blob | `42d0d704f0f73249666277c874c4a89bb9a04208` |
| 输入大小 / SHA-256 | 13002 bytes；`c14f79e1c1270d5bedebab2d5a8e249f4e59e8e98a9ff2f24f2a8907ed1b23ac` |
| 开始 UTC | 2026-11-29T20:07:26.273022+00:00 |
| 结束 UTC | 2026-11-29T20:08:28.628674+00:00 |
| 总墙钟 / 退出码 | 62.35545370599999 秒 / 0 |
| 峰值 RSS | 76112 KiB |
| stdout | 13895 bytes；`a0e26bbf674f0f56130904fc97a4b30b1526d4026b4f57048236973585d2dbcc` |
| stderr | 0 bytes；`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| execution.json | 1105 bytes；`fb41a0de27bfe95d9beb8fabacd4319332b35b2ea3d6ed50c42fd1ac5435378d` |
| 环境 / 固定预算 | Python 3.12.14、python-flint 0.9.0；120 秒 / 1 GiB / 外135秒 |

runner 在 20:07:25.750654 UTC 实际部分检出并 `git pull --rebase`，读提交与注册提交一致；两 README blob 分别是 `99c5ad8d06e939e6cfbbab1afdeffa5463f15f18`、`5fbd905291dd044c88d35bd9c07ac0e586ff795a`，均无变化。这里记录真实读取身份，不把 API 查询冒作 pull。

## 2. 四个完整原来源同时形成

使用[二参数四原节点模型](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-balanced-two-parameter-four-original-node-model.md)：

$$
X=A^{-1},\quad D=X-16,\quad Y=16+3t^2D,\quad L=tD,
$$
$$
\mathcal T=3(X-Y)(X+Y-8)+4L(X+Y+4),\qquad
W_0=XYD\,t(1-3t^2)\mathcal T.
$$

原单位来源及四个多项式 $F_{A0},F_{A1},F_{B0},F_{B1}$ 的完整公式见输入 §2–4；全部源先成，没有按计算结果换序或少取一组权。两组真实节点的 r 奇部、偶部都保留，原二次关系是 $4Dr^2-X$ 和 $4(Y-16)r^2-Y$。

实际在 0.036669028 秒返回全部四源及两条完整原节点普通商。源的 $(\deg_X,\deg_t)$ 和项数是

| 原来源 | 双次数 | 项数 |
|---|---:|---:|
| $F_{A0}$ | (6,6) | 45 |
| $F_{A1}$ | (5,6) | 38 |
| $F_{B0}$ | (6,12) | 65 |
| $F_{B1}$ | (5,11) | 51 |

原 $W_0$ 双次数 (5,9)、40项，SHA `85cf86cae1398865a64e10c90bdcce42e8474e730fcf09e65094bab14bca89aa`。这是字面原多项式单位；没有对其取 X 范数。

原节点关系的来源始终是

$$
\begin{aligned}
2N_i^3-(\tau N)P_i^2={}&2H_i(N_i^2-mU_i^2N_i+m^2U_i^4)\\
&-(\tau H-mE_w)U_i^6-(\tau N)C_i(P_i-U_i^3).
\end{aligned}
$$

所以最终四源返回确实运输回同一个原 $C_i,H_i,E_w$ 理想，而不是自由节点或点值模型。

## 3. 泛参数返回与实际覆盖

在 $\mathbf Q(t)[X]$ 中固定四步联合 gcd 的次数依次为 $6,0,0,0$；四次都保全四原来源标签。完整末回返在 0.866754390 秒得到

$$
D_{43}(t)=\sum_{j=0}^3 A_j(X,t)F_j(X,t).
\tag{1}
$$

目标是 1，实际最终共同因子是 1。首一 $D_{43}$ 为43次、44项、系数串2051 bytes，SHA
`dd6baa1f6d71fdb1852d7dfe3ecd5ce90b3ce72c647246db8a07d3a0c38b9f41`。

泛参数末乘子只有前两项非零，分别232项、279项，双次数(4,46)、(5,46)。其 SHA 为
`990c57543608b7534f6addca2c93d66340a9c06ddea2dd04b18fa7b13d380bc6`、
`dc94188370628bcbd4e5908cd50bec096cd6373deffb84c1e64f5f7e48ee1ccc`。
这不改变该次输入及执行确实同时包含全部四源的事实。

0.868275485 秒完成全部有理因子及准确乘回：

$$
D_{43}=\phi_2^2\phi_{39},\qquad \phi_2=t^2-\frac13.
\tag{2}
$$

| 全部因子 | 原重数 | 系数 bytes | 系数 SHA-256 |
|---|---:|---:|---|
| $\phi_2$ | 2 | 16 | `79638c6676c1e0855d0d208fdde74e16655eadada90bb7c96b16fe9aaddf4b45` |
| $\phi_{39}$ | 1 | 1795 | `094313c9fda9bbb85d727a007da58d38f049c89a756cf0bc14f92dc6fe490991` |

没有其它因子，也没有平方自由化删去二重数。

## 4. 两个整域均普通返回

在整个 $\mathbf Q[t]/(\phi_2)$ 中，先形成的全部四源仍具有 X 次数 $6,5,6,5$。字面旧单位的像恒零，程序于0.869774971秒准确返回

$$
W_0=\phi_2Q_2\quad\text{于 }\mathbf Q[X,t].
\tag{3}
$$

$Q_2$ 为30项、双次数(5,7)，SHA `d872d2b7cf48d880eeac779b68b8b994ad2202401187c17bffc9c8fa99c23333`。这是整个原单位图的不相容性，不只是选取某个二次根。

在整个39维常数域 $\mathbf Q[t]/(\phi_{39})$ 内，全部四源 X 次数仍为 $6,5,6,5$。固定四源联合 gcd 的次数依次为 $6,1,0,0$，各步实际完成时刻为0.874443564、58.491159559、62.104459397、62.157613531秒。

因此只用前两源确实还留一个 X 因子；同点第二权对的 $F_{B0}$ 将它支付。程序没有重新选择 X 根或嵌入，而在同一个整个常数域继续原固定序。

62.303084698 秒完成所有源的普通回升：

$$
\boxed{1=B_0F_{A0}+B_1F_{A1}+B_2F_{B0}+B_3F_{B1}
+\phi_{39}Q_{39}.}
\tag{4}
$$

末四乘子项数分别351、390、39、0，前三双次数为(8,38)、(9,38)、(0,38)；$Q_{39}$ 为129项、双次数(14,11)。全部系数仅有有理常数分母。其逐个 profiles/SHA 都在实际 metadata 中；原多项式误差完整等于零。

## 5. 原重数给全普通单位证书

令 $I=(F_{A0},F_{A1},F_{B0},F_{B1})$。由实际(3)、(4)，

$$
W_0^2\equiv \phi_2^2Q_2^2\phi_{39}Q_{39}
=D_{43}Q_2^2Q_{39}\pmod I.
$$

再用实际(1)，得到

$$
\boxed{W_0^2\in I.}
\tag{5}
$$

差积展开给确定有限普通乘法 DAG，完全保留(2)中的二重因子。因为 $W_0$ 已由原模型支付为单位，(5)返回1并排空整个当前图，包括所有原参数、两组权根及 nil 厚度。

程序没有展开这个全局 DAG 的巨大四乘子；它明确返回的是逐个已验证(1)–(4)及由它们定义的完整乘法证书。证明不需要额外执行展开，更不需要重跑已经完成的任一常数域。

实际终端在62.303335064秒登记 closedFields=[0,1]、retainedFields=[]，globalLiteralOldUnitPower=2。不存在本次未返回尾。继续一般唯一2+2图时，可把本篇作为已闭的完整平衡条件面，不能把本面独有的 h/k/Z 单位无条件传到其它分支。

仅代码、输入、run/时间/SHA和小metadata入库；大乘子、43次覆盖或39次因子的可再生系数、完整stdout没有入库或Release。
