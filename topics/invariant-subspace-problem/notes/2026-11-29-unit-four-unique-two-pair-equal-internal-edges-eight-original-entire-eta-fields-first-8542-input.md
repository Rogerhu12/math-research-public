# FIRST 输入：唯一 2+2 半权等块内权边八原标量、实际 eta 覆盖及全部整常数域

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
状态：**数学未执行**。只构造代码、解析 Python AST、核文本字节和 SHA。根统一登记、发布并安排唯一真实首试。

## 1. 精确源身份与固定预算

源码 blob：52f7e36eab1b1cc4cf85b46609bd26bdd8f52e10。  
26909 B，777 行；SHA256 f8fd2ac33cb0df4ed609a82f9a15c22ce2d56c6da363119d6cc9286b2d2ad608。

建议仓库路径：
notes/2026-11-29-unit-four-unique-two-pair-equal-internal-edges-eight-original-entire-eta-fields-first-8542.py。

本地交付副本：
/workspace/scratch/8542378f2b73/staging/r150-open-unique-two-pair-U0-eight-first.py。
已实际只读匹配以上字节/SHA 并完成 AST parse；源码模块没有导入或执行。

固定 **120 秒、1 GiB，外层最多 135 秒**。源内第一时钟覆盖导入、全部定义、原恒等式、泛 gcd、因式、每个整域和末返回，不在阶段间重置。运行采用根实际 Python 3.12 / python-flint 0.9.0；外层按当时实际安装路径设 PYTHONPATH 并记真实版本。源码无外部数学文件或旧 run 数据依赖。

## 2. 原范围、去重与证明来源

原四约化活动点、孤立零点四邻、$m\ne0$；唯一半权划分为

$$
a+b=c+d=\frac12,\quad
A=ab,\ B=cd,\ h=b-a,\ k=d-c,\quad Ax=By=g\ne0.
\tag{1}
$$

这里只施 $\alpha-\beta=0$，不是已经关闭的 $\alpha+\beta=S=0$ 平衡面；也不是单半权 C69、unit211 或任何冻结投影/整域尾。此次八源由新的完整 (1) 节点与零点模型定义，不读取旧必要多项式系数或续算旧域。

主证明：

R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-neighbor-sum-units-and-full-two-parameter-eight-source-model.md。

冻结 blob 440c7036b9fc2242a4c4f6c2e61517d2dd632a55，12195 B，SHA256
44414308c1b060eb107dd5c73533ebda83e9b16729508922641495473b7ea8fd。

依赖仅为已经完整普通付款的全 mean 行列式、(1) 上 $S,h,k,\eta,1-\eta$、同块邻值差，以及主稿新付的同块邻值和。所有条件单位均只用于 (1)，不外推到 $\alpha-\beta\ne0$。

真原标签明确为

$$
P_i=\mathcal P(G_{i\bullet}),\quad N_i=\mathcal N(G_{i\bullet}),\quad
C_i=P_i+U_i^3,\quad H_i=N_i+mU_i^2,\quad m=\tau U,
$$

$$
E_w=\tau(U^2)-2m^2,\quad
P_w=\frac12\tau(U^3)-\frac32m\tau(U^2)+m^3,\quad
N_w=\mathcal N(U).
\tag{2}
$$

$i=A,B,C,D$，并保全部四原 mean。$N_w=0$ 是完整原 $H$ 在零点的真实取值；本输入不把有限个节点评价当作全部十一系数的充分条件。

## 3. 两参数及完整两个权根

固定

$$
\delta=1-\eta,\quad
v=\frac{8\delta^2-(1-3\eta)\rho}{8\eta},\quad
H=\frac{v-4(1+\eta)}4,
$$

$$
\Pi=16\rho-256+\frac{64H^2}{\eta},\qquad
q(T)=T^2-\rho T+\Pi.
\tag{3}
$$

这里 $v$ 是 cross 边中心，零点邻值另记 $\upsilon_i$。$q$ 的两个完整根为 $T=1/A$、$s=1/B=\rho-T$，不任选根或嵌入。原像为

$$
H=hkz,\quad \eta=4ABz^2,\quad
(T-s)^2=\rho^2-4\Pi=\frac{(A-B)^2}{A^2B^2},
$$

$$
(T-16)(s-16)=\Pi-16\rho+256=\frac{64H^2}{\eta}.
\tag{4}
$$

$\eta,\delta,\Pi,\rho^2-4\Pi,H$ 均有既有原单位来源。$v$ 消去来自准确 weighted 原节点组合

$$
2g^3[(1-3\eta)\rho+8\eta v-8\delta^2]
=\tau C-2\tau H-2P_w-mE_w
\tag{5}
$$

模完整 mean 恢复；未取该商的普通误差在主稿中明确保留。设左侧括号为 $T_{\rm tr}$，则 $v_{\rm old}-v=T_{\rm tr}/(8\eta)$，且

$$
\Pi_{\rm old}-\Pi
=\frac4\eta(v_{\rm old}-v)
[v_{\rm old}+v-8(1+\eta)].
\tag{6}
$$

各来源由有限差商普通运输，不把自由参数约束冒作原条件。

定义阶段的 LP 类只表示 $\mathbb Q[\eta^{\pm1},\rho]$，仅允许 $\eta$ 单项式与非零有理常数作分母，任何非单项式或 $\rho$ 相关逆会报错。定义阶段不作多项式 gcd，不反演完整二次商元素。

## 4. 全四节点的两个普通七次式

记

$$
C=2\delta^2+(\eta-3)v,\qquad
T_N=(\rho^2-2\Pi+C\rho)/4.
$$

它是准确 $T_N=\tau(N_i/g^3)$，原条件上 $T_N=-2m^3/g^3$ 为单位。设置

$$
N_0=2T^2+8(\delta^2-v)T+4v^2+\eta\Pi,
$$

$$
N_2=-T^2+(16-2\eta v+8H)T+32\eta v+16Hv,
$$

$$
P_0=3\delta T(T-2v),\quad
P_1=-(1+3\eta)T+16(1+3\eta)+8(\eta+3)H.
\tag{7}
$$

在完整形式二次 $4Th^2-(T-16)$ 下，真两节点为

$$
n_\pm=N_0/8\pm h\,TN_2/[2(T-16)],\quad
p_\pm=P_0/4\pm h\,T^2P_1/[2(T-16)].
\tag{8}
$$

另一块完整保 $T\mapsto s,h\mapsto k$。四真同点条件 $S_i=2n_i^3-T_Np_i^2$ 的普通来源是

$$
\begin{aligned}
g^9S_i={}&2H_i(N_i^2-mU_i^2N_i+m^2U_i^4)\\
&-(\tau H-mE_w)U_i^6-(\tau N)C_i(P_i-U_i^3).
\end{aligned}
\tag{9}
$$

源码固定形成

$$
E=(T-16)N_0^3+12TN_0N_2^2
-16T_N[(T-16)P_0^2+T^3P_1^2],
$$

$$
O=3(T-16)N_0^2N_2+4TN_2^3
-16T_N(T-16)P_0TP_1.
\tag{10}
$$

两个 $T$ 次数均至多七。程序先按形式 $h$ 计算完整两节点误差、乘共同分母 $8(T-16)$，实际返回

$$
S_c=2(T-16)^2E+8T(T-16)O\,h
+[4Th^2-(T-16)]Q_h.
\tag{11}
$$

两节点乘积的同一普通二次商也实际返回；不丢奇部，不把二次商当域。

随后只对首一 $q$ 普通短除：

$$
E=Q_Eq+E_0+E_1T,\qquad O=Q_Oq+O_0+O_1T.
$$

程序完整核两块系数提取，例如

$$
E(T)-E(s)-E_1(T-s)=[Q_E(T)-Q_E(s)]q(T),
$$

$$
TE(s)-sE(T)-E_0(T-s)
=[TQ_E(s)-sQ_E(T)]q(T).
\tag{12}
$$

只有两块都保留且 $T-s$ 已由 (4) 付款，才可取全部系数。前四个源固定为 $E_0,E_1,O_0,O_1$，其 $\rho$ 次数上界 $7,6,7,6$。

## 5. 同一邻值三矩与完整 N 的纯正乘定义

为避免反演节点范数，令 $c=T-16$，

$$
D(T)=cN_0^2-4TN_2^2,\quad
V(T)=cP_0N_0-2T^2P_1N_2,\quad
B_0(T)=TP_1N_0-2P_0N_2.
\tag{13}
$$

普通乘积身份给 $D(T)=64(T-16)n_+n_-$。定义

$$
L=D(T)D(s),\quad
R(T)=V(T)D(s),\quad B(T)=B_0(T)D(s).
$$

于是同一个实际邻值

$$
\upsilon_\pm=\frac{p_\pm}{2n_\pm}
=\frac{R(T)\pm2hTB(T)}L.
\tag{14}
$$

$L=4096(T-16)(s-16)\prod_i n_i$ 是四个实际原 $N_i$ 单位乘积，绝非未知权 norm 的擅自局部化。

三个块正乘矩分子为

$$
F_1=R-cB,\quad F_2=R^2-2cRB+TcB^2,
$$

$$
F_3=R^3-3cR^2B+3TcRB^2-Tc^2B^3.
$$

接下来三源固定

$$
\widetilde M_j=[F_j(T)+F_j(s)-L^j]/2
=L^j[\tau(\upsilon^j)-1/2],\quad j=1,2,3.
\tag{15}
$$

全部原标签为

$$
D_i:=\upsilon_i-U_i/(2m)
=[C_i-(U_i/m)H_i]/(2N_i),
$$

$$
M_1=\tau D_i,\quad
M_2=\frac{E_w}{4m^2}
+\tau[D_i(\upsilon_i+U_i/(2m))],
$$

$$
M_3=\frac{P_w}{4m^3}+\frac{3E_w}{8m^2}
+\tau[D_i(\upsilon_i^2+\upsilon_i U_i/(2m)+U_i^2/(4m^2))].
\tag{16}
$$

$m=\tau U$ 是原定义，未漏一个被误称“未取商”的定义误差。$M_2,M_3$ 虽可从四 $S_i$ 推出，仍按 (16) 完整形成，不包装成其他独立目标。

令 $x_0=F_1(T),y_0=F_1(s),c_s=s-16$。第八个源

$$
\begin{aligned}
\widetilde N={}&(x_0-y_0)^2/2
+2(c-4H)x_0B-cy_0B\\
&+2(c_s-4H)y_0B(s)-c_sx_0B(s)\\
&+c(2T-28+4\eta-8H)B^2\\
&+c_s(2s-28+4\eta-8H)B(s)^2+128HBB(s)
\end{aligned}
\tag{17}
$$

是 $L^2\mathcal N(\upsilon)/g$ 的完整二次值。其普通原桥是

$$
\mathcal N(\upsilon)/g
=\frac{N_w}{4gm^2}
+\frac1g\mathcal N_{\rm pol}
(\upsilon+U/(2m),\upsilon-U/(2m)).
\tag{18}
$$

所有二次项保留，确实加入同一零点原 $N_w$。

(13)–(17) 在完整首一二次商中正乘，没有任何商环逆。每次乘法实际返回普通 $q$ 商/余式并保可复合 DAG。最终交换 $T,s$ 后实际检查一次余式系数为零，全部落回纯 $(\eta,\rho)$。

## 6. 八源、正乘和固定旧单位列表

固定顺序一律

$$
E_0,E_1,O_0,O_1,\widetilde M_1,\widetilde M_2,\widetilde M_3,\widetilde N.
\tag{19}
$$

先全部形成，再允许泛 gcd。每条实际源只含 $\eta^{k_i}$ 分母。RAW 是取消共同 $\eta$ 因子后乘回该分母的分子，真实 $k_i$ 全记录。generic/field 终端再次乘回全部 $\eta^{k_i}$，实际核正乘八源身份；矩的 $L^{1,2,3}$ 与 $N$ 的 $L^2$ 自定义起完整保留。

另置

$$
D_P(T)=(T-16)P_0^2-T^3P_1^2,\quad L_P=D_P(T)D_P(s).
$$

$D_P(T)=16(T-16)p_+p_-$，所以

$$
L_P=256(T-16)(s-16)\prod_i p_i
\tag{20}
$$

有四个实际 $P_i=-U_i^3$ 的单位来源。

八个支撑 atom 固定为下列 Laurent 式的实际分子：

$$
\eta,\quad 1-\eta,\quad\Pi,\quad\rho^2-4\Pi,\quad
H,\quad T_N,\quad L,\quad L_P.
\tag{21}
$$

每个分母只有 $\eta$ 幂，每个分子均为旧原单位。W0 是八个分子的完整乘积。没有添加 $v\pm z$、$1-3\eta$、未付头或未知 norm。若某个上述旧单位像在完整模型恒零，程序先完成八源与定义返回，再记录准确零标签并结束：它自身与原单位相矛盾；不伪报泛 gcd/field。

## 7. 唯一泛域阶段与实际异常覆盖

按 (19) 完整 extended gcd，每次都返回八坐标

$$
g=\sum_{i=0}^7A_i\,RAW_i.
$$

零源、降头、次数下降按实际系数全保。固定目标：$g$ 非零常数取 $1$；$d=\deg_\rho g>0$ 只尝试 $W_0^d$；$g=0$ 或有未付余因子时完整保留，不更换目标或加算法。

$d$ 是整个 gcd 的次数，故若其所有不可约因子都支持在 $W_0$，该正幂覆盖其全部重数。程序实际除法与全坐标返回，不依点集删厚度。

成功后先合八个真实乘子，取其最终 pure-eta 分母 LCM；只约掉此分母与全部八乘子的共同 pure-eta 因子，随后重新核

$$
D(\eta)W_0^r=\sum_iC_i(\eta,\rho)RAW_i.
\tag{22}
$$

再乘全部实际 $\eta^{k_i}$，核对应正乘八源。只有最终 $D$ 定义异常覆盖，不能用某个中间分母或未知 $\rho$ 头宣布支付。

所有原物理点的 $\eta,\rho$ 都是实际非零原单位的有限有理值；形式 $\rho=\infty$ 不属于这个仿射原像。若某个 $\eta$ 特化使 $\rho$ 最高项消失，下一阶段保完整降阶多项式，不沿用泛头逆。

## 8. 全部 QQ 因子和整常数域

若 $D$ 非恒，完整 QQ 分解并逐项乘回原 $D$；排序固定为次数、再全部系数串，保原重数。每个不可约 $\phi(\eta)$ 都在整个 $K_\phi=\mathbb Q[\eta]/(\phi)$ 中用最初同八 RAW 和字面 W0，保全部共轭与 $\rho$ 根重数。不拆根、不选嵌入、不在域中重建可能有分母的源。

若 W0 的整个域像恒零，普通除法直接返

$$
W_0=\phi B,
\tag{23}
$$

八原乘子全零，仍是字面旧单位目标。否则同顺序全八 gcd，目标仅 $1$ 或 $W_0^{\deg g}$。失败即保整个域，记录实际模数/重数/原因，不挑其中根。

成功后目标必须是全原环的**字面** $W_0^r$，不得把其模 $\phi$ 系数代表冒作全原旧单位。先核域像一致，再普通短除差式，实际返回

$$
W_0^r=\sum_i B_i RAW_i+\phi Q.
\tag{24}
$$

再乘回 $\eta^{k_i}$ 核正乘八源+$\phi$。未知权零只由既有单位正幂付款，没有 $\rho$ 相关 norm 逆。

## 9. 全原重数和最大结论范围

任何未返回域均保留；资源中断时只认真实 checkpoint，不推测其后的列/gcd/终端。

只有全部域实际 (23)/(24) 返回后，设

$$
D=\kappa\prod_j\phi_j^{e_j},\qquad
W_0^{r_j}=I_j+\phi_jB_j,
$$

把每个身份按**原重数** $e_j$ 相乘，并与 (22) 合成，定义普通乘法 DAG

$$
\kappa W_0^{\,r+\sum_j e_jr_j}\in(RAW_0,\ldots,RAW_7).
\tag{25}
$$

不需要重算 CRT、选根，或以约化纤维空性擅删厚度。源码保各原重数、指数、普通终端并记录 (25) 的定义，不展开可再生巨大乘子。经 (9)、(12)、(16)、(18)、原 mean 与 (6) 的普通差商 DAG，(25) 回到真正原标签；最终每个目标因子已由 (21) 付款。

最大可关闭范围仅是 (1) 的原等块内权边分量。不能据此宣布一般 $\alpha-\beta\ne0$ 唯一 2+2 图、其他 degree4 权图或 ISP 完成。反向恢复只是所选 mean/节点/零点子系统，仍须另施物理 polars、完整十一 $H$ 与秩条件；不把抽象参数解当物理解。

## 10. 回执与真实失败边界

只提交源、输入、实际 pin/run/job 或真实本地身份、UTC、elapsed/RSS/exit、stdout SHA 和小 metadata。程序打印阶段、次数/项数/系数协议 SHA、乘子 profile 及原返回状态，不将大系数或可再生完整 stdout 入仓库。

本次数学零执行。由根代理登记后唯一首试。若出现已知实现错误，保留真实失败并依根规则 12/3795 记录修复版本和修复执行次数；没有自设永久禁修门。资源未返或数学目标未排的实际范围须准确保留，不把输出不足写成空性，也不擅自补跑旧尾。
