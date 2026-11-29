# λ=−µ 完整十二原来源首次计算：普通 B38 必要覆盖

作者：Astra-ISP-8542378f-20261127，与 stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
状态：完整普通必要覆盖已返回；λ=−µ 整支尚未排空。

## 1. 精确源、调用与实际结果

完整定义及原误差见 [十二来源与无新头八投影 FIRST 输入](2026-11-29-three-neighbor-nzero-lambda-minus-mu-whole-twelve-ordinary-projection-first-8542-input.md)。

源 blob 808eaf2d97c4bae1a2a976a26649cc97c3706275，24677B，SHA
eb53984af9a796545bd87ed6eaf0f5011d4ee9023deb7fa2b801325a39700f28；
输入 blob a73c0a036cbcc62b6fc58f8a1256a02748b4a241，11325B，SHA
4e1f25d46b9404dd372ed38156eeb5181fa52750a5f7cd178284def12e05b547。
登记提交 e0208953d99590c96aaee93c1241f3ac0920eddc。

唯一 [run 46316842494](https://github.com/Rogerhu12/math-research-public/actions/runs/46316842494)，job 141515561437，目标第 1 次、Actions attempt 1。Python 3.12.14、python-flint 0.9.0；固定 120 秒／1 GiB／外 135 秒，没有预运行或重启。

runner 22:16:28.730973 UTC 真实部分检出并 pull --rebase；已读 2fb5d1b52064f51f4f3455bbdbd9b9ed719549f0。根／课题 README blob 99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、5fbd905291dd044c88d35bd9c07ac0e586ff795a，无差异。

| 实测项 | 返回值 |
|---|---|
| 开始／结束 UTC | 22:16:30.395359 ／ 22:16:30.810196 |
| 耗时／退出码 | 0.414665230 秒／0 |
| 峰值 RSS | 42440 KiB |
| stdout | 15381B；SHA b0b6901bb4fe82edc7c30cbbaaf8935e37896948468d5337de5bb198b17c6089 |
| stderr | 0B；空 SHA e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| execution.json | 1094B；SHA fe07a00506e84fbbee0af0a92c0c9ddbab82ea385e1c31b4251e5e5bbd3b134f |

最终准确状态为 NECESSARY_PURE_B_COVER，未声明整 λ=−µ 或 n=0 空性。

## 2. 完整原方程与所有投影已形成

0.150508061 秒，全部十二来源实际形成：四个完整 mean、原 D 点 N/P、原零点 $N((x,0))$ 以及五个同 m 节点坐标。原点代数与第四点贡献均保留。只先使用旧单位 $4b$ 的线性 $L_x$ 恢复；$\mathscr E_x,\mathscr E_D,N((x,0))$ 的零标签也保留。

原五节点为
$$
N_0,\quad N_x-2N_e,\quad P_0-wN_e,\quad
P_x-4N_e,\quad P_e-(k+2)N_e.
$$
0.162096310 秒，三 mean/D 缩放来源与这五式的全部八个清幂投影实际形成：

| 八源 | 原 ρ 次数 | 投影 b,k 双次数 | 项数 |
|---|---:|---:|---:|
| L0 | 3 | 14,6 | 84 |
| Le | 2 | 9,4 | 39 |
| LD | 3 | 14,6 | 84 |
| N0 | 5 | 22,13 | 206 |
| Nx−2Ne | 4 | 19,11 | 163 |
| P0−wNe | 5 | 23,14 | 230 |
| Px−4Ne | 4 | 19,11 | 163 |
| Pe−(k+2)Ne | 4 | 19,11 | 164 |

每个实际分子 $n_i=\sum c_{i\ell}\rho^\ell$ 都返回
$$
\Pi_i=(3D)^{e_i}n_i+(A-3D\rho)Q_i,
\tag{1}
$$
其中 $Q_i$ 是输入固定的有限差幂式。$A-3D\rho$ 又由真实 $L_0,L_e,L_D,L_x$ 普通组合返回。全程没有 $D^{-1}$；$A=D=0$ 整纤维保留。

## 3. 固定生成实际到达哪里

全部八个投影先形成后，按固定次序在 $\mathbb Q(b)[k]$ 带八标签生成。0.170406483 秒，L0 给 k 次数 6；0.314178885 秒，加入 Le 后 gcd 为 1。依预定义停止追加，后六个投影仍有明确零标签。这个实际证书不能描述成“八个来源都有非零乘子”。

完整 b 标签分母清除后得到
$$
B_{46}(b)=\sum_{i=0}^7 T_i\Pi_i.
\tag{2}
$$
B46 为首一 b 次数 46、43 项；单变量协议 SHA
0c355a96facaef03a714638875eb74000ab325578fd788041a97450741b4186e，
三变量表示协议 SHA
95118ff685f3e7258ceb3e75bb3d805f820dc28ee5482f4c82505cd4df53559f。
这些是同一数学多项式的两个编码协议。

0.363883867 秒，源已经由 (1) 的完整差幂与真 $A-3D\rho$ 原组合，将 (2) 回填全部十二实际原分子及分母。记十二实际函数 $J_j=n_j/d_j$，实际返回
$$
\boxed{
\sum_{j=0}^{11}U_jn_j=K_{\rm clr}B_{46},\qquad
\sum_{j=0}^{11}(U_jd_j)J_j=K_{\rm clr}B_{46}.
}
\tag{3}
$$
$K_{\rm clr}$ 为已付旧单位，双清分母的真实乘积：$(b,k,\rho)$ 次数 $(2,3,1)$、仅 1 项，SHA
4f5b131a572749f6e323f56dfe71de9c3e67d45bb66a02c1e59dd7ab95a43c1b。

(3) 的字面右侧次数 $(48,3,1)$、43 项、总次数 52，SHA
0343d4bf86e632f1b41e65626e5586339b8dd83557457edcc87b3c4988f77dce。
十二分子乘子协议 SHA
f91fcc927bc4550d0fb05230198e83390ebe8a3a9862572d4fc28a3f1d9e97d5；
十二实际原函数乘子协议 SHA
cebcbe8c67c81e506f12e88465415fb08be651a261b1f3322c795c6e18880c46。

## 4. 必要 B38 及全部保留纤维

源只从 B46 剥除预先已付的 $bk(2b-1)(2b+1)$ 支持，精确返回
$$
B_{46}=R_8 B_{38}.
\tag{4}
$$
$R_8$ 为 b 次数 8、5 项、SHA
bbec90854b9a1d3599ab0a58fd187f447052ecf7d736dcee5152cd96e24c4a91，
其单位来源只用旧 b、h、j。

剩余 B38 为 b 次数 38、39 项，三变量协议 SHA
1921c0b438a0af88fddcb3baadcfde5c511593d74ecdf6a4c6bb2eb9d87c3693。
于是 (3)、(4) 给整个原 λ=−µ 商内
$$
\boxed{B_{38}(b)=0.}
$$
没有选取 b 根、反未付因子、删除分母零纤维或把覆盖次数当作完整临界长度。$A=D=0$ 也保留，独立 D0/C8 原输入仍须处理。

本次因式分解数、纤维搜索数均为 0。新目标可以是完整 B38 的全部 QQ 常数域与原投影回填；不能把泛 $\mathbb Q(b)$ 的 1 误作原单位，也不重跑已经返回的固定两投影目标。

准确源、全部阶段的小元数据和哈希足以定位这次实测；不提交可重算的系数载荷。后续另证 α 单位不会改写本次原支持或抹去 B38 的真实边界。
