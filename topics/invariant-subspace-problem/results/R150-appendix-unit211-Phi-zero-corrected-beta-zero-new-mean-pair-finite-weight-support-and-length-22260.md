# 正确 Phi 的整个 beta 零面：完整均值十二列、两个新原投影与长度至多 22260

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

> **2026-11-28 23:50 UTC 恢复记录：** 本地环境恢复后，原完整回执已只读找回；72392 B、SHA256 `2847e664c7823b1134b49c269e8ab12e2cedafbbe5ca0225037013fbb208694d` 与失联前身份完全一致。现附[原完整执行回执](../notes/2026-11-29-unit211-Phi-zero-corrected-beta-zero-new-mean-pair-twelve-columns-two-lambda-projections-8542-execution.json)。原八阶段摘要保留失联时的证据状态；正文 §8 的失联叙述是当时的历史记录。没有再次启动数学源。

## 1. 已实际得到的结论与范围

本文处理正确 $\Phi=0$、当前物理 $D\ne0$ 图内，第二完整 NV 头上的整个 $\beta=b_N=0$ 支。所有坐标、均值及 N4 都取已经纠正的原 germ 定义。

唯一首次执行得到两个非零纯权多项式
$$
C_{\mathrm{cross}},C_{\mathrm{norm}}\in\mathbb Q[u,Q],
\qquad
\gcd_{\mathbb Q[u,Q]}(C_{\mathrm{cross}},C_{\mathrm{norm}})=1.       \tag{1}
$$
它们分别有完整七原式的理想身份，总次数为 $53,70$。因此整个支的必要权支持零维，连同权幂零的长度至多
$$
53\cdot70=3710.                                                \tag{2}
$$
再用既有四原三次头的全权单位证明，七原必要代数由
$$
1,\lambda,\lambda^2,t,\lambda t,\lambda^2t                     \tag{3}
$$
六元全权生成。结合实际纯权身份，整个复代数的长度至多
$$
6\cdot3710=22260.                                              \tag{4}
$$
这个长度包含权、$\lambda,t$ 的非约化结构，不是把不同权点数与约化纤维点数相乘。数值未计额外的 $\rho$ 坐标或孤立尺度 $U_0$；七原必要条件不被称作原问题全部条件的充分刻画。

**没有得到整个支排空。** 两个纯权式共同零处的全部原纤维保留；既有 $C_{37}=0$ 必要曲线、各 $\lambda$ 首项为零及全部重根均未删除。执行没有重建或重跑 $C_{37}$，也没有把多变量 gcd 等于 $1$ 误作二元理想等于单位理想。

目前可恢复的执行证据见[八阶段实际摘要及原完整文件身份](../notes/2026-11-29-unit211-Phi-zero-corrected-beta-zero-new-mean-pair-twelve-columns-two-lambda-projections-8542-execution-summary.json)、[自含原源](../notes/2026-11-29-unit211-Phi-zero-corrected-beta-zero-new-mean-pair-twelve-columns-two-lambda-projections-8542.py)及[首次输入与文字修正](../notes/2026-11-29-unit211-Phi-zero-corrected-beta-zero-new-mean-pair-twelve-columns-two-lambda-projections-8542-input.md)。

## 2. 原权环与同一点恢复

沿[特殊 beta 三规则及十五列精确原呈示](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-beta-three-overlaps-and-exact-fifteen-column-original-presentation.md)，令
$$
s=u-1,\quad\delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,\quad\theta=u-\ell Q.
$$
系数环为
$$
A=\mathbb Q[u,Q,U^{-1}],\qquad R=A[\lambda],
$$
$$
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J.                            \tag{5}
$$
$3Q-2L$ 只用第二 NV 头内已闭的 $\ell=3/2$ 交集，$J$ 用正确整 A0 的两个原线性支排除，分别见[第二头与 ell 三半的完整原交集](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-ell-three-halves-complete-original-exclusion.md)、[正确 A0 第一原支](R150-appendix-unit211-Phi-zero-true-Azero-first-linear-branch-exclusion.md)及[正确 A0 第二支与整个曲线](R150-appendix-unit211-Phi-zero-true-Azero-second-linear-and-whole-curve-exclusion.md)。没有新增 $u,\lambda,t,D,C_{37}$ 或任何几何首项的逆。

直接令 $\beta=0$，使用原仿射恢复
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\qquad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=\frac{T_0E}{P_{02}}-\ell,\quad
\sigma=\frac{\ell(\lambda-\tfrac32)-T}{m},\quad
w=\lambda-1-T,
$$
$$
V=f-E+bc\,t,\quad A_1=2E,\quad W_1=T_0/2+2uf,
$$
$$
x=\frac{\theta V-mW_1}{M},\qquad y=\frac{\ell W_1-uV}{M}.        \tag{6}
$$
这些分母都由 (5) 支持；恢复不依赖本次投影或 $C_{37}$。

源在完整二次代数 $\rho^2=\delta$ 中取
$$
b_w=\ell/2+\frac{m\rho}{2\delta},\quad c_w=\overline{b_w},\quad
p=1+\rho,\quad q=1-\rho,\quad X=x+\rho y,\quad Y=\overline X.
$$
原四行是
$$
(0,0,p,q),\quad(0,A_1,r_B,r_C),\quad(p,r_B,0,t),\quad(q,r_C,t,0),
$$
其中 $r_B=X-(1-\ell)p-c_wt$，$r_C=\overline{r_B}$。真正的 germ 乘法为
$$
v\cdot w=(v_0w_0,\ v_0w_1+v_1w_0,\ v_Bw_B,\ v_Cw_C).          \tag{7}
$$
特别地，$E_1$ 使用真正 germ 平方的第二坐标，不用被撤回的错误 compact 均值。

固定七条完整原式及次序
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\quad
I=(F_0,\ldots,F_6)\subset A[\lambda,t],\quad
\mathcal B=A[\lambda,t]/I.                                    \tag{8}
$$
$E_2,E_3$ 是同一 $\sigma$ 的原两矩，$N_1$ 为完整 N4 极化误差，$NV=N_4(1,w,h,k)$，其中 $h=\lambda-\tfrac12-\rho\sigma$、$k=\overline h$。末两个为同一点完整 B/C 均值偶、奇部。七式全部保留。

## 3. 真首一 t 二次与完整十二列

定义自然三角代表
$$
a=-E_2,\qquad b=-(N_1-2sE_1),\qquad
a_E=-\frac{bc\,\ell Q}{2\delta}\in A^\times,
$$
$$
q_t=E_1/a_E=t^2-c_2t-c_0.                                    \tag{9}
$$
实际全式返回 $a,b$ 不含 $t$，$\lambda$ 次数均为 $2$；$q_t$ 首一，$\deg_\lambda c_0\le2$、$\deg_\lambda c_2\le1$。这里 $a,b$ 是当前完整原式定义的代表，不是把旧规则的 $a_0,b_0$ 当作新输入；与旧代表的准确三角身份已在输入 §3 明列，旧系数没有在本源重建。

由首一性，
$$
\mathcal E=R[t]/(q_t)=R\oplus Rt                              \tag{10}
$$
是真正自由二元环境，保留重根及任意系数零点。六个种子
$$
S=(a,b,E_3,NV,E_{B,e},E_{B,o})
$$
作普通首一除法
$$
S_i=p_i+h_it+k_iq_t.                                         \tag{11}
$$
实际六对 $\lambda$ 次数为
$$
(2,-1),(2,-1),(3,-1),(3,-1),(2,1),(2,1),                      \tag{12}
$$
$-1$ 表示零多项式。前四式不含 $t$，故其 $h_i,k_i$ 均为零。

乘 $t$ 的矩阵以及每个种子的两列是
$$
H_t=\begin{pmatrix}0&c_0\\1&c_2\end{pmatrix},\qquad
v_i=\binom{p_i}{h_i},\qquad
H_tv_i=\binom{c_0h_i}{p_i+c_2h_i}.                            \tag{13}
$$
源完整返回十二列的 $24$ 坐标及全部七原标签。若第一列标签为 $T_i$，且
$$
T_q=(0,a_E^{-1},0,0,0,0,0),
$$
第二列标签精确为 $tT_i-h_iT_q$。七条逆向身份也全返回，其中
$$
E_2=-a,\quad E_1=a_Eq_t,\quad N_1=2sa_Eq_t-b;                 \tag{14}
$$
其余四式用 (11) 恢复。

由于 $H_t^2=c_2H_t+c_0I$，两列已经生成每个种子的全部更高 $t$ 倍。因此有精确 $R$-模呈示
$$
R^{12}\longrightarrow R^2\longrightarrow\mathcal B
\longrightarrow0.                                          \tag{15}
$$
此处自由环境与乘法闭合都已证明，不依赖泛型秩或未经证明的相容性。

## 4. 新完整均值 cross 与 norm

记两均值余式为 $L_B=p_B+h_Bt$、$L_O=p_O+h_Ot$。本次只新增
$$
K=p_Bh_O-p_Oh_B,\qquad
N_B=p_B^2+c_2p_Bh_B-c_0h_B^2.                                \tag{16}
$$
普通原恒等式是
$$
K=h_OL_B-h_BL_O,\qquad
N_B=(p_B+c_2h_B-h_Bt)L_B+h_B^2q_t.                            \tag{17}
$$
执行把它们完整合回七原式。实际 $\lambda$ 次数为 $3,4$：

| 分子 | $\deg_u$ | $\deg_Q$ | $\deg_\lambda$ | 总次数 | 项数 |
|---|---:|---:|---:|---:|---:|
| $K_{\rm num}$ | 18 | 8 | 3 | 19 | 365 |
| $(N_B)_{\rm num}$ | 34 | 17 | 4 | 37 | 1754 |

$K$ 的原标签只用 $E_1,E_{B,e},E_{B,o}$，$N_B$ 只用 $E_1,E_{B,e}$。没有反演 $h_B,h_O$ 或任何 $\lambda$ 首项。$h_B=0$ 时，范数保留实际的 $p_B^2$ 重数。两个必要标量并不单独保证同一 $t$ 根；完整十二列仍是同点精确模型。

## 5. 固定 5 阶、6 阶伴随及七原最终返回

两个目标事前固定为
$$
\operatorname{Sylv}_{2,3}(a,K),\qquad
\operatorname{Sylv}_{2,4}(b,N_B),                             \tag{18}
$$
实际次数恰为 $(2,3)$、$(2,4)$。矩阵使用各有理多项式约分后的原分子，不取消未知内容、不反演首项。容量 $(d,e)$ 的列依次为第一分子的 $1,\lambda,\ldots,\lambda^{e-1}$ 倍及第二分子的 $1,\lambda,\ldots,\lambda^{d-1}$ 倍，坐标从 $1$ 到 $\lambda^{d+e-1}$。固定容量不因头退化而改变。

对矩阵 $S$，令 $\omega_j=(-1)^j\det S_{\widehat0,\widehat j}$，完整返回
$$
S\omega=(\det S)e_0.                                         \tag{19}
$$
两次共 $11$ 个伴随坐标、两个完整 $\lambda$ 身份及七原合成都实际返回。中间 Bareiss 除法只是完整乘回的多项式精除；非常数主元不被当作原权单位。两个原行列式的双次、总次、项数为
$$
(84,42;\ 87;\ 1923),\qquad(116,58;\ 119;\ 3808).              \tag{20}
$$

写 $F_i=n_i/d_i$。将最后的真实乘子约分为 $\Omega_i=\Theta_i/d_i$，只取这七个实际分母的 LCM $D_{\rm den}$，返回
$$
D_{\rm den}\det S=\sum_{i=0}^6P_in_i.                         \tag{21}
$$
只取消左边与全部七个实际 $P_i$ 的共同因子，再逐项精除及重新返回。这个普通整环中的全身份取消保留共同因子的整个零面，不要求它是物理单位。最后只剥已由 (5) 支付的因子，并同步运输全部乘子。

| 目标 | 最终分母 LCM 双次/总次 | 全身份共同因子双次/总次 | 末旧单位剥离双次/总次 |
|---|---|---|---|
| cross | $(0,2)/2$ | $(15,6)/15$ | $(17,11)/21$ |
| norm | $(0,3)/3$ | $(29,11)/29$ | $(19,13)/23$ |

这些 profile 不代替实际因子的定义。源对完整原多项式和全部乘子逐式返回。最终得到
$$
C_{\rm cross}=\sum_i\Omega_{{\rm cross},i}F_i,\qquad
C_{\rm norm}=\sum_i\Omega_{{\rm norm},i}F_i,\qquad
\Omega_{\cdot,i}\in A[\lambda,t].                            \tag{22}
$$
第一式只有 $E_2,E_1,E_{B,e},E_{B,o}$ 四个末乘子非零；第二式只有 $E_1,N_1,E_{B,e}$ 三个非零。所有末分母均逐个确认只由原已付权支持。

## 6. 有限纯权支持，包含交重数

| 最终支持 | $\deg_u$ | $\deg_Q$ | 总次数 | 项数 |
|---|---:|---:|---:|---:|
| $C_{\rm cross}$ | 52 | 27 | 53 | 780 |
| $C_{\rm norm}$ | 68 | 37 | 70 | 1424 |

两个规范 profile SHA256 为：

43ef649e535227d40899782e19e3fd081678816037867ba4d97b2e5e7ed7a161

10bf0fc1ad269b7723467c3f256edc38a56f66de87c5273a57ac74d95334ff45

这些对象由 §5 固定原矩阵、伴随及七原末乘子定义；SHA 只钉住对象，不作为系数来源。唯一新共同支持比较实际得到 (1)，且两个 gcd 商均完整乘回。没有重建 $C_{37}$ 或重跑旧同 $f$ 目标。

两个非零互素多项式在 $\mathbb Q[u,Q]$ 中构成正则序列；平坦扩标量到 $\mathbb C$ 后仍然如此。因此无共同复曲线。射影齐次化也无共同曲线，Bézout 给总交长 $53\cdot70$；取仿射图及局部化 $U$ 只减少长度，得到 (2)，包含全部交重数。执行末记录仍明确
$$
\text{wholeBetaZeroExcluded}=\mathrm{false}.                  \tag{23}
$$

## 7. 全权六生成与总长度 22260

此处引用[第二头四原头单位及五生成代数](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-global-four-head-unit-and-five-generator-algebra.md)，不新增计算门。

在原 moment/NV 环境，四条原三次
$$
\lambda E_2,\quad\sigma E_2,\quad E_3,\quad NV
$$
对四个三次单项式 $\lambda^3,\lambda^2\sigma,\lambda\sigma^2,\sigma^3$ 的系数矩阵行列式为
$$
2P_{02}m\delta(3-2\ell)\in A^\times.                          \tag{24}
$$
所以全部三次有原降次。再以 $E_2$ 的已付头 $\ell\delta$ 消去 $\sigma^2$，得到 $1,\lambda,\sigma,\lambda^2,\lambda\sigma$ 五个全权生成元，未假定自由。

已刊[真实斜率坐标及八生成代数](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-true-slope-coordinate-and-eight-generator-original-algebra.md)给
$$
\beta=c_\beta\sigma+d_0+d_1\lambda,\qquad
c_\beta=\frac{\ell^2JQ^2m}{2\delta T_0}\in A^\times.            \tag{25}
$$
因此五生成也可取 $1,\lambda,\beta,\lambda^2,\lambda\beta$。整个 $\beta=0$ 商由 $1,\lambda,\lambda^2$ 生成，故存在 $\alpha_j\in A$ 使
$$
q_\lambda=\lambda^3-\alpha_2\lambda^2-\alpha_1\lambda-\alpha_0
\in(E_2,E_3,NV)\subset A[\lambda].                            \tag{26}
$$
这是真正全权原理想关系，不由有限点数或泛型秩推测。本文不声称本次执行另外展开了这张系数表。

顺次两个首一多项式给辅助环境
$$
\mathcal T=A[\lambda,t]/(q_\lambda,q_t),                       \tag{27}
$$
它在 $A$ 上确实自由秩 $6$：先取首一 $\lambda^3$ 的三基，再在可能非约化的系数环上取首一 $t^2$ 的两基。式 (9)、(26) 给 $\mathcal T\twoheadrightarrow\mathcal B$，证明 (3)。

令
$$
A_{\mathbb C}=\mathbb C[u,Q,U^{-1}],\qquad
A_0=A_{\mathbb C}/(C_{\rm cross},C_{\rm norm}).
$$
实际身份 (22) 说明两纯权式在 $\mathcal B_{\mathbb C}$ 上均作用为零，因此六生成满射下降为
$$
A_0^6\twoheadrightarrow\mathcal B_{\mathbb C}.                 \tag{28}
$$
由 $\dim_{\mathbb C}A_0\le3710$，
$$
\dim_{\mathbb C}\mathcal B_{\mathbb C}\le22260.                \tag{29}
$$
这一步包含权幂零，不能替换成“有限权点乘纤维点数”。每个固定合法权的必要纤维长度也至多 $6$。继续加入原系统的关系，或在这个已经有限维的代数中取物理单位开集，不增加长度。$\rho$ 与 $U_0$ 扩张不计入 (29)。

## 8. 唯一真实执行与版本记录

本次为本地 Linux 唯一执行，不是 Actions 数学任务，未第二次启动。

| 项目 | 实际值 |
|---|---|
| 源及发布提交 | e364db3dfe5935f3509168e05f08ae2305ba134b |
| UTC 开始 | 2026-11-28T23:14:13.844750+00:00 |
| UTC 结束 | 2026-11-28T23:14:29.337617+00:00 |
| driver 秒数 | 15.492724051997357 |
| 数学末阶段秒数 | 15.298515713999222 |
| 最大 RSS | 65672 KiB |
| 退出码 / 源调用数 | 0 / 1 |
| 解释器 / flint | Python 3.12.14 / python-flint 0.9.0 |
| 数学 JSON 记录 | 8 |
| stderr / 未解析记录 | 0 B / 空 |

原 stdout 为 $34679$ B，SHA256：

8853fbf9f25af17a819661effe6fed295eeecad379c11517eddc43cb8def8b9a

曾在本地完整读取的原回执为 $72392$ B，SHA256：

2847e664c7823b1134b49c269e8ab12e2cedafbbe5ca0225037013fbb208694d

运行完成后，本文作者已全文读取八条数学记录及回执元数据；随后执行环境失联。原完整回执和 stdout 当时没有保存为已知 Git blob，目前未恢复。现随本文保存的是已亲读字段的明确阶段摘要，不是原 JSON 全文的重建；上述大小及 SHA 仅记录原文件身份。没有因此再次运行数学源，也没有补造未保留字段。本文的所有实际次数、原返回与范围结论均来自失联前的真实输出。

源 $16421$ B，Git blob 6fe68191c21edcebaabb13404d90aa7dd9f7ae7e，SHA256：

cc11c06844ee5ebfab5d27202be14e0782d02bd9f12d43abf088645fcf6eb5c7

driver 复制的原输入 blob 为 195912762df5ff3feffd3ec632c45cd8f5f32176，SHA256 为 55ba56617d184cfb1121bdb5d462f26c111a7487ab4e14f9bc88104bddd65f62。其后文字版本 ff2237362313c2efb93edd8a3513d3ece49d4986，SHA256 d22fbee3cab49325e0d5330b54613349280f3727ec64f39b2d369875a2d36a3f，只把“其余十个原列”改成“完整十二原列”；数学源、预算、列序和目标均未改变。实际源从一开始就是十二列。

八条数学记录依次为：自然原代表；完整十二列；新均值 cross/norm；第一固定伴随；第一七原最终支持；第二固定伴随；第二七原最终支持；两个新支持的 gcd 及范围。

计数包括 $24$ 个十二列坐标、$6$ 次种子首一除法、$7$ 个逆向原式、$11$ 个伴随坐标、$250$ 次 Bareiss 精除与 $500$ 次乘积、$7968$ 次多项式精确乘回；末 $14$ 个分母乘回、$16$ 个共同内容乘回、$16$ 个旧单位剥离乘回和 $35$ 次旧付分母检查。没有模素数取点、C37 重算或头零支删除。

## 9. 完成与后继边界

已成结论是整个所述 $\beta=0$ 支的零维必要权支持及整个七原必要代数长度上界。完整十二列仍保存同一点 $\lambda,t$；两个投影不替代全部原式。

下一原目标应在有限权支持的全部常数域及全部重数上，使用 (26)、(9) 的六元首一环境，保留七原式的全部基倍及原物理条件。只有完整原坐标返回单位或真正正幂目标，才可排除相应整域或 primary。当前尚未执行这个后继，未把既成两个投影或 C37 作为可重复门；有限性本身不排除任何剩余解。
