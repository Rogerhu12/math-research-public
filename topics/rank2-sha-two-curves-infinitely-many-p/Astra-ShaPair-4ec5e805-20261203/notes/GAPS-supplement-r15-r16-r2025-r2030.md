# 全局补充：原半层范数与四角色余项

核读时间：2026-12-03 07:55:54 UTC。仅记录新已发表输入的适用性及G0边界；不改GAPS-next，不改仓库。

## 1. 私库R2025/R2030已经支付惰素原局部费用

已全文读：
- Rogerhu12/math-research，topics/bsd-selmer-to-analytic-rank/results/R2025-supersingular-diagonal-relative-trace-exact-norm-and-visible-lambda-kernel.md；合入610047cfa6025dadca227faf9e39e165949b8efd。
- 同题results/R2030-all-good-supersingular-primes-relative-norm-half-growth-and-whole-kernel-certificate.md；最新提交b75a50064952b0e34a5e219e3074330cba814ab6。并读该提交HANDOFF更新及最新HANDOFF的R2019–R2035范围。

R2030对全部良超奇异p（包含2,3及非零a_p）给原实圆分塔的对角相对范数费用$u_{p,m,h}=h/2+O_m(1)$，其显式上界为$\min(h,\lfloor(m+h+\delta_p)/2\rfloor)$。它保持原实塔、全层生成元、B[λ]=E[p^h]及usual条件；p=2没有误把完整圆分塔当实塔。

本题用较早且更强R2025即可：每个充分大惰p满足p≥5、a_p=0，对所有m,h有精确原对角公式
$$
E_d(\mathbf Q_p)\cap\mathrm{Tr}_{L_{m+h}/L_m}E_d(L_{m+h})
=T_0\oplus p^{\lfloor h/2\rfloor}\widehat E_d(\mathbf Q_p),
\qquad u_{p,m,h}=\lfloor h/2\rfloor.
$$
其§8完整全球费用中，p外只有split multiplicative位的Tamagawa修正。两原曲线j=1728，已核坏位均加性，故本题全部原地方的总费用就是
$$u_{d,p,h}=\lfloor h/2\rfloor.$$
所以不能继续把惰素u_h的斜率列为未付缺口。

在R2014/R2017真实rank-zero圆分窗口取固定m，令
$K_{d,p,h}=\Sha(B_{m,h})[1-\sigma]$，始终为整个指定核。
两曲线都有已证非挠有理点，R2025式(7.4)的前件满足，直接给
$$
0\le\ell_p K_{d,p,h}+\lfloor h/2\rfloor
-2h-\ell_p\Sha_d[p^h]\le2c_{d,p},
$$
其中真实原点局部余指数$c_{d,p}$依p但不依h。由此
$$
\ell_p K_{d,p,h}=h\,s_d(p)-\lfloor h/2\rfloor+O_{d,p}(1).
$$
因$s_d(p)=2+\delta_d(p)$且δ偶，本题可直接用充要证书
$$
\boxed{\Sha_d[p^\infty]\ {\rm 有限}
\iff \exists h\ge1:\ \ell_pK_{d,p,h}+\lfloor h/2\rfloor<4h.}
$$
这不要求先证明母解析秩恰2。前向取充分大h，反向由原长度下界与奇偶性。

CM已刊rank0 BSD数量$b_h=v_p\#\Sha(B_{m,h})$给更强的充分预算
$$
b_h+\lfloor h/2\rfloor<4h.
$$
可通过精确λ像或整Smith数据减弱它。Néron周期与辅助B的全部Tamagawa仍在b_h中，不能与母当地费用相消；整个原辅助B的p挠此时已为零。

### 对G0的实际变化

这是节点(b)的费用门被准确支付：目标指定核的允许斜率清楚是小于7/2；有限母主部时实际斜率为3/2。尚没有任何已读定理给一次所需h，或无穷p的核增长上界。辅助Sha有限、总BSD数可写、固定层呈现有限，均未提供该上界。

私库HANDOFF预留R2032“真秩零λ核固定自由部分加一循环因子及无范数估计的全p高Fitting证书”。目前只看到认领，不当成已证输入。R2023已登记的是全称Fitting存在性判据，HANDOFF明确母复首项到见证仍缺。

## 2. #14 R15：四角色Fay式的原余项准确抵消

提交8bf9fabcb2f8be6b812ed42542deb028981aac12，全文已读：
topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R15-original-four-character-fay-identity-and-primitive-remainder.md。

同一原完整标记给
$$f_{137}f_{219}=f_1f_{30003}+h_{\rm rem}.$$
角色乘积、dyadic主类和两边总权均保持。对无限进程$p\equiv-1\bmod120012$，三项都是固定有限scalar组合的真正norm-fixed Miller单位微分。其primitive Mellin在原算术点满足
$$
\mathscr M_{137,219}(0)=0,\qquad
\mathscr M_{\rm rem}(0)=-(1+p^{-1})f_1(0)f_{30003}(0)\ne0.
$$
因此rank-zero非零项在同一归一化中被真实余项完整抵消，并未强迫两目标低jet之一非零。

raw Fourier函数相乘对应分布的加性卷积，实际测试是$x+y\in\mathcal O^\times$上的$\log\langle x+y\rangle$，且混合互补tame分量。它不等于两个原Mellin矩的乘积；文中还给实际单位的角分量反例。节点(c)不能把这一步当作已得非零互反律，但原Fay及余项可直接引用。

## 3. #14 R16：下一短中央层的真四次平方形

提交8ab744e31d091aa5a6549361879680f10da63020，全文已读：
同会话results/R16-quartic-square-profile-of-the-next-original-central-layer.md。

沿本会话R5原有理中央根和相同标记，M=p+1；若首位消失$R_M\in p^2\mathbf Z_p$，对充分大惰p、全部1≤j≤p−1有
$$
(\lambda^{-j}R_{jM}/p^2)^2=j^2(A_p+B_pj)^2\pmod p.
$$
实际四共振整块先给degree≤4多项式；其每个Fp值都是平方，p≥37时Weil界强迫它本身为真平方。故或者所有短根均再深一层，或者至多一个短权例外、其余估价恰2。

它收紧了原中央O(p)块的结构，但没有给A_p、B_p的横向非零，也没有将此下一层转为原usual Sha上界。G0未推进到无穷量词。#14继续该块的真实Gram传递，避免重复。

## 4. 三节点保持

(a) cofinite两原全深度失败如何产生全球矛盾；
(b) 已付u_h后，原指定λ核或原带权迹如何得到足够上界；
(c) 原signed二/三jet如何接到已知非零固定period且余项可控。

新界面中(b)的费用已有明确答案；真正核大小依旧未知。其它新增原关系未给(a)/(c)的完成论证。
