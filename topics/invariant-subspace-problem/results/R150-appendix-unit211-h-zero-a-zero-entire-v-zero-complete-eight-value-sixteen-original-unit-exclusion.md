# unit211 的 a=h=0 图：整 v=0 的完整八值与十六原普通单位排除

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

**结论：在已刊真实 simple-$B$ 分歧的同一 $a=h=0$、已付单位图中，整个 $v=cp+bq=0$ 原商为空。因此 $v$ 是该特征零原商中的单位。** 这一结论来自本次唯一实际数学执行的完整普通十六源终端；没有停留在有限支持或泛域 gcd。

本篇依据固定源码、修订输入，以及 Actions job 返回的全部 82 条压缩数学记录撰写。原始 stdout 与可再生乘子 payload 仅作运行临时输出，不另存入结果树。本篇保留源码、输入、提交、运行和 SHA 身份及小统计。

## 1. 唯一实际执行及先前解析失败

最终固定源码与输入：

- [源码](../notes/2026-11-29-unit211-h-zero-a-zero-v-zero-complete-eight-QQk-original-sixteen-first-8542.py)：23196 B，SHA256 为
  `a388d6db96902b775fc11419883390a586c63eff6de22a7277d22883966be8f9`；
- [输入证明](../notes/2026-11-29-unit211-h-zero-a-zero-v-zero-complete-eight-QQk-original-sixteen-first-8542-input.md)：13429 B，SHA256 为
  `8adb41968c2926bab399799d64e9545eae2e17ebd6f47433394d3182b383e683`。

两文件固定于提交
`6fee7778f5df00fe114d267c5aba8ca7854ebc05`。
实际 [run 46283407140 / job 141410488223](https://github.com/Rogerhu12/math-research-public/actions/runs/46283407140/job/141410488223) 的事实为：

| 项目 | 实际记录 |
|---|---|
| 开始 | 2026-11-29 16:20:15.934449 UTC |
| 结束 | 2026-11-29 16:20:17.852556 UTC |
| driver elapsed | 1.9179101619999983 秒 |
| source exit | 0 |
| peak RSS | 71392 KiB |
| 外层超时 | false |
| 环境 | Python 3.12.14；python-flint 0.9.0 |
| 固定预算 | 数学 120 秒、1 GiB；外层 135 秒 |
| stdout | 75889 B |
| stdout SHA256 | `29f91a09de3bca67a642061c6c87c55ea20e37ec8df48a83c84d132b22cad98e` |
| stderr | 0 B |
| 已返回数学记录 | 82 条 |
| 最后数学阶段 | 1.8308486650000013 秒 |

runner 在 16:20:15.112731 UTC 实际 pull/rebase 并读取同一提交；两份 README 的 blob 与已登记规则相同，没有规则变更。首次调用标识是
`ISP-8542-20261129-v0-eight-original-3676-first-math`。

必须区分先前的一次解析失败。原 23197 B 源在提交
`ce4ff43e250c63e731248e6918a01686c016a2f9`
经 [run 46282750942 / job 141408421379](https://github.com/Rogerhu12/math-research-public/actions/runs/46282750942/job/141408421379)
请求进程后，于源码第 637 行的最终清分母列表推导式报多余右括号的 SyntaxError。该进程 0.015840576999998746 秒、exit 1、stdout 0 B；Python 没有执行模块的任何语句，源内资源预算和数学操作均未开始。

修订只删除该一个右括号。固定公式、八值顺序、目标、分母处理及数学预算均未改变；修订文本仅先作 AST 语法读取，没有导入或试算。上述成功运行因此是这个数学输入的首次实际数学执行，不是已开始数学尾的重放。原解析失败身份保持可查。

## 2. 本次原图与此前已付来源

基础纸证是
[整 v 零面的两条 NV 头及完整同点一参数模型](R150-appendix-unit211-h-zero-a-zero-entire-v-zero-two-original-NV-head-units-and-complete-one-parameter-model.md)。
该文保持原 U-atlas、真实 simple-$B$ 分歧和同一 $a=h=0$ 范围，并引用已刊 $T_0,u$ 整面单位。

在统一旧单位 $\Delta=p-q$ 的齐次规范后，以下取 $\Delta=1$。原 trace 与 Gram 为
$$
\tau(y)=y_1+by_B+cy_C,\qquad b+c=1,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\
0&A&r&s\\
p&r&0&t\\
q&s&t&0
\end{pmatrix}.
\tag{1}
$$
记
$$
B=bc,\quad d=c-b,\quad u=bp+cq,\quad
v=cp+bq,\quad T=B-u^2,\quad P_0=\frac{Bd}{2}.
\tag{2}
$$
未施加 $v=0$ 前，本次全普通坐标为
$$
(v,\lambda,c,w,A,z,H,t),\qquad k\text{ 为基变量},
$$
$$
b=1-c,\quad d=c-b,\quad u=v-d,\quad
p=v+b,\quad q=v-c,
$$
$$
r=zp+H,\qquad s=zq+H.
\tag{3}
$$
所以 $p-q=1$、$v=cp+bq$、$z=r-s$、$H=ps-qr$ 都是普通身份。没有把三矩、零面或 Gram 恢复只当作根上的关系。

原四行为
$$
g_0=(0,0,p,q),\quad g_1=(0,A,r,s),\quad
g_B=(p,r,0,t),\quad g_C=(q,s,t,0).
$$
乘法与 $D_G$ 均采用原 Frobenius 定义：
$$
(x_0,x_1,x_B,x_C)(y_0,y_1,y_B,y_C)
=(x_0y_0,x_0y_1+x_1y_0,x_By_B,x_Cy_C),
$$
$$
D_Gx=x_1g_0+x_0g_1+bx_Bg_B+cx_Cg_C.
\tag{4}
$$

令 $\mathbf d=D_G\mathbf1$、$2f=\tau(\mathbf d)$，完整 $P,N$ 为
$$
P(x)=\frac12\{\tau(x^3)-3\tau(x)\tau(x^2)+2\tau(x)^3\},
$$
$$
N(x)=\frac12\tau((\mathbf d-f\mathbf1)x^2)
-\tau(x)\tau(\mathbf d x)+f\tau(x)^2
+\frac14\tau(xD_Gx).
\tag{5}
$$
本次从 (4)–(5) 构造全部原值，保留最后的 Gram 交叉项和 $4N$ 中 $+2\tau(\mathbf d x^2)$ 的系数。

## 3. 十二原值和真实三矩

固定十二原值，顺序为
$$
\begin{aligned}
\mathbf F={}&(E_0,E_1,E_B,E_C,F_N,F_P,F_1,P_B,N_B,\\
&\qquad P_C-k^3P_0,\ N_C-\lambda k^2P_0,\ NV).
\end{aligned}
\tag{6}
$$
这里
$$
F_N=N(g_0)-\lambda P_0,\quad
F_P=P_1-3wP_0,\quad
F_1=N_1-2\lambda wP_0,
$$
$$
P_1=[z]P(g_0+zg_1),\quad
N_1=N(g_0+g_1)-N(g_0)-N(g_1),\quad V=(1,w,0,k).
\tag{7}
$$
尤其
$$
E_1=2\tau(g_0g_1)-2\tau(\mathbf d g_1)
-4\tau(g_0)\tau(g_1)+4f\tau(g_1)
\tag{8}
$$
明确是 true dual 交叉式，没有使用简单行平方作为 $E_1$。

原三矩固定为
$$
M_1=w+ck-\lambda,\quad
M_2=2w+ck^2-2\lambda^2,\quad
M_3=3w+ck^3-4\lambda^3.
\tag{9}
$$
最终十六源是
$$
\boxed{\mathbf F,\ M_1,M_2,M_3,\ v.}
\tag{10}
$$
原位置、尺度、六列与二十一 Gram 身份，以及完整最高与二阶多项式尚未列入 (6) 的系数，继续作为物理子系统的附加条件。证明较大的必要系统 (10) 返回单位，就能排其物理子图；无需宣称自由 Gram 数据已经足够构造物理解。

## 4. 三矩到参数线的普通 DAG

置 $j=k-2$，固定必要定义
$$
\lambda_*=\frac{2k-3}{2j},\quad
c_*=\frac{2k-3}{2kj^3},\quad
b_*=1-c_*,\quad w_*=c_*k(k-1)(k-3).
\tag{11}
$$
以下清楚说明 (11) 为什么仍有原来源。

令
$$
\mathcal Q=k(3-2k)M_1+(k^2-3)M_2+(2-k)M_3.
$$
原身份给
$$
\mathcal Q=\lambda(k-2\lambda)
[2(1-\lambda)k+4\lambda-3],
$$
$$
D_\lambda(\lambda-\lambda_*)=-\mathcal Q,\qquad
D_\lambda=2j\lambda(k-2\lambda).
\tag{12}
$$
其余两式为
$$
kj(c-c_*)=(M_2-2M_1)
+2(\lambda+\lambda_*-1)(\lambda-\lambda_*),
$$
$$
w-w_*=M_1-k(c-c_*)+(\lambda-\lambda_*).
\tag{13}
$$
实际源统一乘
$$
D_{\rm par}=kjD_\lambda
=2kj^2\lambda(k-2\lambda)
\tag{14}
$$
构造三条原矩乘子，并在原八变量环完整回乘。这里 $k,j,\lambda,k-2\lambda$ 的单位来自已刊原三矩和当前物理图，$D_{\rm par}$ 不是新泛域分母。

随后，对每个 $F_a$ 固定按
$$
v=0,\quad\lambda=\lambda_*,\quad c=c_*,\quad w=w_*
$$
作普通差商，得到
$$
F_a-F_{a,*}
=vQ_{a,v}+(\lambda-\lambda_*)Q_{a,\lambda}
+(c-c_*)Q_{a,c}+(w-w_*)Q_{a,w}.
\tag{15}
$$
本次实际返回全部 3 条参数 DAG 和 12 条 (15)，这些标签一直保留到最后十六源终端。

## 5. 完整 NV 恢复同一点 t

在 $v=0$ 与 (11) 后，
$$
u_*=-d_*,\quad p_*=b_*,\quad q_*=-c_*,\quad
T_*=5b_*c_*-1.
$$
令 $B_*=b_*c_*$、$C_*=c_*k$，则原 $F_N,F_P,E_0$ 给
$$
A_*=\frac{2B_*d_*C_*}{T_*},\qquad z_*=\lambda_*+C_*,
$$
$$
H_0=-A_*+\frac{T_*(1-2z_*)}{2d_*},\qquad
H_*=H_0-B_*t.
\tag{16}
$$
它们的误差准确为
$$
A-A_*=\frac{4F_N-(4/3)F_P}{T_*},\quad
z-z_*=\frac{4F_N-(2/3)F_P}{B_*d_*},
$$
$$
H-H_*=\frac{E_0}{2u_*}-(A-A_*)+\frac{T_*}{u_*}(z-z_*).
\tag{17}
$$

本次由完整 (5) 生成原 $NV$，对 (17) 依次取普通差商，实际得到
$$
NV_{\rm line}=\nu_0(k)+\nu_1(k)t,\qquad
4\nu_1=2B_*(k+1-2\lambda_*)(b_*k-1).
\tag{18}
$$
两因子已在基础纸证中分别以普通常数身份支付。本次没有重算旧两头证明，只在当前完整原值中使用其已付单位范围。因此
$$
t_*=-\frac{\nu_0}{\nu_1}
\tag{19}
$$
有完整十二原标签：
$$
t-t_*=\frac{NV}{\nu_1}
-\frac{Q_A(A-A_*)+Q_z(z-z_*)+Q_H(H-H_*)}{\nu_1}.
\tag{20}
$$
全部四坐标的普通回乘实际完成。这里没有取任意根，也没有以另一处的 $t$ 配合当前原值。

## 6. 八个完整原值全部先齐备

固定顺序是
$$
\boxed{
E_1,\ E_B,\ E_C,\ F_1,\ P_B,\ N_B,\
P_C-k^3P_0,\ N_C-\lambda k^2P_0.
}
\tag{21}
$$
每个值都在同一 (11)、(16)、(19) 上代入，并在未约化 $A,z,H,t$ 的原环返回完整十二标签：
$$
\frac{n_i(k)}{d_i(k)}
=\sum_{a=0}^{11}T_{ia}F_{a,*}.
\tag{22}
$$
所有 $d_i$ 为首一，$n_i,d_i$ 互素。实际数据为：

| 顺序 | 原值 | 分子次数 | 分母次数 | 本值与十二标签返回时刻 |
|---:|---|---:|---:|---:|
| 0 | $E_1$，true dual | 46 | 46 | 0.303115763 秒 |
| 1 | $E_B$ | 54 | 54 | 0.314831830 秒 |
| 2 | $E_C$ | 53 | 51 | 0.326050246 秒 |
| 3 | $F_1$ | 46 | 48 | 0.337500037 秒 |
| 4 | $P_B$ | 79 | 79 | 0.369779632 秒 |
| 5 | $N_B$ | 76 | 76 | 0.402438650 秒 |
| 6 | $P_C-k^3P_0$ | 81 | 79 | 0.426811371 秒 |
| 7 | $N_C-\lambda k^2P_0$ | 79 | 79 | 0.460217721 秒 |

因此第一次联合运算开始之前，完整八值及各自十二原乘子都已经构造和返回。没有在第一个或第二个值上提前终止源生成。

## 7. 固定单次 QQ[k] 联合返回

原输入预注册的纯权支持 $S$，只由以下十四个实际已付单位分子的字面乘积组成：
$$
k,\ k-2,\ k-1,\ k-3,\ b_*,c_*,d_*,u_*,T_*,
\lambda_*,w_*,k-2\lambda_*,
k+1-2\lambda_*,b_*k-1.
\tag{23}
$$
实际 $S$ 次数 37；其定义没有加入 $t_*$、$r_*$、任何未知 norm 或运行后新增因子。

按 (21) 固定顺序，源码只进行这一次 QQ[k] 联合 Euclid，并逐步保留全部八标签：
$$
g_i=\sum_{j=0}^i a_{ij}n_j.
$$
实际首一联合 gcd 的次数序列为
$$
\boxed{46,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0.}
\tag{24}
$$
第二个值加入后已得 1；其后六个原值仍按固定顺序全部处理、返回。总计 61 条完整 Euclid 边及 8 次联合回乘，最后给
$$
\sum_{i=0}^7 a_i n_i=1
\quad\text{于 }\mathbb Q[k].
\tag{25}
$$
预注册的首目标 1 因而成功；$S^{\deg g}$ 备选没有启用，实际 backupExponent 为 0，没有新增目标或因式域补轮。

关键在于，(25) 后仍继续做原来源运输。合并
$$
\Omega_a=\sum_{i=0}^7a_i d_iT_{ia}
$$
后，本次于 0.721245218 秒完整返回
$$
\boxed{1=\sum_{a=0}^{11}\Omega_aF_{a,*}.}
\tag{26}
$$
(26) 在未约化 $A,z,H,t$ 的同一个原环成立；并非只在一个自由有限商中观察矩阵满秩。

## 8. 从十二标签实际升回十六原源

将 (15) 乘以本次实际合并的 $\Omega_a$，记
$$
V_\eta=\sum_a\Omega_aQ_{a,\eta}
\quad(\eta=v,\lambda,c,w).
$$
由 (26)，
$$
\sum_a\Omega_aF_a-1
=V_vv+V_\lambda(\lambda-\lambda_*)
+V_c(c-c_*)+V_w(w-w_*).
\tag{27}
$$
利用 (12)–(14) 中已经返回的实际参数 DAG，可得完整十六源式
$$
\boxed{
D_{\rm par}
=\sum_{a=0}^{11}(D_{\rm par}\Omega_a)F_a
-\sum_{j=1}^3\Gamma_jM_j-D_{\rm par}V_vv.
}
\tag{28}
$$
源码实际构造全部十六乘子，并在同一
$\mathbb Q(k)[v,\lambda,c,w,A,z,H,t]$
环回乘 (28)。三矩与 $v$ 的乘子没有省略，也没有把“在参数线上相等”直接提升成全原环身份。

之后才对**全部合并后的十六乘子与目标**取实际纯 $k$ 系数分母的 LCM，记为 $D_{\rm act}(k)$。每一个分母都通过固定 (23) 的正幂逐层普通精除付款。实际
$$
\deg D_{\rm act}=11.
$$
清除分母后，只允许取消同时整除目标和全部十六乘子所有系数的纯 $k$ 公因子。实际该首一共同因子 $C_{\rm all}$ 次数为 2；取消后再次在全普通原环回乘。

最终实际目标准确为
$$
\boxed{
\lambda(k-2\lambda)\,T_{12}(k)
=\sum_{a=0}^{11}\widetilde\Omega_aF_a
+\sum_{j=1}^3\widetilde\Gamma_jM_j+\widetilde V\,v,
}
\tag{29}
$$
其中
$$
T_{12}(k)=\frac{2k(k-2)^2D_{\rm act}(k)}{C_{\rm all}(k)}
\in\mathbb Q[k].
\tag{30}
$$
式 (30) 的精除及 (29) 的目标分解在共同取消后也实际核回。

终端小身份如下：

| 项目 | 实际次数 / 项数 | SHA256 |
|---|---|---|
| $D_{\rm act}$ | 11 / 11 | `45386b3b4d6d01f7e0fdb06fe9a299c60b3c1e594b3585a632a85ca5a8e9211a` |
| $C_{\rm all}$ | 2 / 3 | `fa1d2a9057b15be9e59f9ae277a8b86f94065b56cfa3f9abbad2a8b2c0fc82d1` |
| $T_{12}$ | 12 / 11 | `8507f1bc05b1c370c8d9948c879a5a522297db72ebd6866aaefcd97db1ee89a2` |

原普通目标在八个 outer 变量上的次数为
$[0,2,0,0,0,0,0,0]$，共有两个 outer 项；其 SHA256 为
`c3448577326d8a0f8a72069d73e8018210fa0d6bf92775145dbc0c6885eb5e5d`。
这正对应 (29) 的 $\lambda(k-2\lambda)$，并不是把整个目标误记为纯 $k$ 式。

源码随后对 $T_{12}$ 本身也使用同一固定 $S$ 正幂付款，没有把 SHA 当作单位依据。全程完成 101 项去重后的实际分母付款；十六原普通回乘共 2 次，全部共同因子取消返回 1 次。终端普通式于 1.8307273749999986 秒完成，最后字段明确为
`namedAequalsHequalsVzeroExcluded=true`、
`allOriginalMomentsAndFaceReturned=true`、
`retainedWholeFactors=[]`。

## 9. 整面排除、单位与厚度

在当前整 $v=0$ 原商中，(23) 中每个原子均有此前已刊的普通来源；其参数像由 (12)–(17) 同点运输。末两个 NV 头只在这个整 $v=0$ 商中已付，本篇不把它们扩大为全部 $a=h=0$ 图上的单位。于是 $T_{12}$ 的实际付款与旧 $\lambda,k-2\lambda$ 单位使 (29) 的左边成为单位。

因此，以 $\mathfrak I$ 表示当前十二原值及三矩所生成的理想，有
$$
\boxed{\mathfrak I+(v)=(1).}
\tag{31}
$$
在原商中，(31) 直接给 $v$ 的逆。再附加真实位置、尺度、全部 Gram 和完整 $P/N$ 其余系数，只会增大理想，因此同样保持整 $v=0$ 排除。

整个证明使用普通差商、普通 Bézout 标签、全部十六源和实际清分母后的回乘；没有取 radical、没有选择代数根、没有漏掉重因子或把约化点集当厚概形。因此 (31) 排除整个闭子概形，而不只是若干简单根。反向撤去 $\Delta=1$ 规范只需清除已付 $\Delta$ 幂，恢复未规范原来源。

这是一项特征零 QQ 原单位证明。本篇不据 QQ 证书自动宣称某个素数处的赋值单位，也不迁移至其他 $W/\Phi$ 同名变量范围。

本次结果将此前“整 v0 核心只知有限支持”的接口严格升级为“整 v0 原商为空”。当前 $a=h=0$ 图仍有 $v\ne0$ 的真实余支，整个 ISP 目标没有因此被宣称完成；后继必须使用新增原条件或新的完整普通结构，不能重跑本次八值或任何已经冻结的旧尾。
