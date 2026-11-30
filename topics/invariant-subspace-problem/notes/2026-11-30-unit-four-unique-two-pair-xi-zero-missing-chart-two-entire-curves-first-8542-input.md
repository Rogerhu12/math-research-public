# FIRST 输入：ξ0 缺图的两个完整 QQ[D] 原曲线及十七原普通回返

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30 UTC。  
状态：本源码、输入仅静态形成，数学 0 次、导入 0 次、AST 0 次、pilot 0 次。root 统一登记、发布并进行唯一实际运行。

## 1. 冻结身份与严格新增目标

源码 Git blob：cd4aa534f2cb904310f3e5e962912c74035e9d8e。  
源码 50,128 B / 1,138 行，SHA256：  
f1edf98585e048a9a0b9f4585e273aa6df674a8574711ad6542341ba93201816。

建议文件名：

2026-11-30-unit-four-unique-two-pair-xi-zero-missing-chart-two-entire-curves-first-8542.py。

完整纯输入模型：f840c2eaed366ad2de45b7900f51c6d6a552fe39，
12,776 B / 386 行，SHA256：
2d9149d6302e67ff72c049d460e3931e92e547fd6b184c61057cdc24526f7054。

本次只处理准确的原图
$$
\Xi=u_A-u_B=0,\qquad t=2/D.
\tag{1}
$$
它是已经实际关闭的 $v_+=t-2/D$ 可逆开图的完整缺面。
此前 run46350226351 / job141621808974 完成 C26 的整 QQ 域，准确结论为
$v_+\ne0,\Xi=0$ 及其真实块交换像。那次成功没有直接覆盖(1)。

本次不生成 C26、不重做它的泛域、因式分解、26 次常数域或搜基；也不生成旧 3897 六元目标或继续其失败尾。共同的完整 G、P、N、七原低值和算术定义是新条件图必要的数据。

本次固定两个互素的完整一参数分量：
$$
\mathscr C_1:\ t=2/D,\ \rho=D/2,\qquad
\mathscr C_2:\ t=2/D,\ \rho=4/D^2-D/2.
\tag{2}
$$
固定次序为 $\mathscr C_1$ 后 $\mathscr C_2$。每个分量在整个 QQ[D] 上处理所有 D 根与重数；不是 QQ(D) 泛域试算，也不在结果后另选分量。

## 2. 原 conic 与全部厚度

完整原 conic 为
$$
Q_\rho=D\rho^2-2t\rho+1+D^2(t^2-D)/4,\qquad F_c=D^3-4.
$$
D、Fc 已由此前完整原返回付款。置 $\rho_1=D/2,\rho_2=4/D^2-D/2$，则
$$
Q_\rho-D(\rho-\rho_1)(\rho-\rho_2)
=(t-2/D)[-2\rho+D^2(t+2/D)/4],
\tag{3}
$$
$$
\rho_1-\rho_2=F_c/D^2\in R^\times.
\tag{4}
$$
因此准确闭面(1)是(2)的精确 CRT 直积。没有将高次理想取根，没有挑几何或权嵌入。

此前开图普通证书给某个有限 r，使 $(t-2/D)^r\in I+(\Xi)$。
如果本次两分量都返回单位，则(3)–(4)给
$1=A+B(t-2/D)$，$A\in I+(\Xi)$。随后
$$
1=A\sum_{j=0}^{r-1}[B(t-2/D)]^j+[B(t-2/D)]^r
\tag{5}
$$
关闭整个 Xi0，完整保 r 次厚度。r 来自已登记证书的有限分母链，不重新运行或生成旧 C26；不将这个未数值展开的指数冒称机器输出。

真实块交换同时运输 t、rho、g、M 的负号、全部权和原行，因此(5)也给整个 $u_C-u_D=0$ 排除。一般唯一 2+2 全非零差图仍开放。

## 3. 同一次固定资源和准确记录

内层 120 秒 / 1 GiB，外层135秒。源码只先导入 time 并立即计时；所有其余标准库、flint、全部原定义、两个分量、七源 Euclid 和普通 DAG 都计入同一绝对期限。分量与阶段都不重置预算。

依赖 python-flint 0.9.0。实际解释器/库版本、UTC、pin、读规则来源、elapsed、RSS、exit、stdout 字节和 SHA 由 root 驱动记录。本文不预报次数、gcd、闭合、耗时或输出哈希。

stdout 仅 degree、term count、SHA、固定原标签、已返身份数、DAG 数量、阶段时间和准确状态。不输出可再生大系数、巨大乘子或完整 raw JSON。实际乘子、普通身份、分母链在本次内存中保留；持久材料只为源码、输入、精简 metadata 和结果正文。

资源边界只认已返 checkpoint，不猜后续内部进度，不换序、加预算或算法续尾。已知实现错误按根 README12/3795 保原失败及修复计数；本文不另设绝对禁止修复的规则。

## 4. 同一个完整 G 和权代数

每条(2)置
$$
\eta=t^2-D,\quad L=t^2-1,\quad
d_{\rm gap}=4D^2/(L\rho),
$$
$$
r=16t/(L\rho)-8(3t^2+\eta)/L,\qquad
H=(t^2+\eta)/(2L\rho)-t(t^2+3\eta)/(2L),
$$
$$
X=(r+32-d_{\rm gap})/2,\qquad
Y=(r+32+d_{\rm gap})/2.
\tag{6}
$$
保整个
$$
\mathcal B=\mathbb Q(D)[h,k]/(h^2-A_h,k^2-A_k),
\quad A_h=1/4-4/X,\quad A_k=1/4-4/Y.
\tag{7}
$$
源码返回全部16个四基普通乘法余商。所有 h/k 共轭同时保留，随后才施原式。

权为
$a=1/4-h/2,b=1/4+h/2,c=1/4-k/2,d=1/4+k/2$，
$A=ab=1/X,B=cd=1/Y$。
以原 $z_G=H/(hk)$、$e_A=(b,-a),e_B=(d,-c)$ 形成全 G：
$$
G_{AB}=(t+1)X,\quad G_{CD}=(t-1)Y,
$$
$$
G_{ij}=\mathcal P+\mathcal Q(e_A)_i+
\mathcal R(e_B)_j+16z_G(e_A)_i(e_B)_j.
\tag{8}
$$
Pcal/Qcal/Rcal 是纯模型第4节完整式。没有删未知跨块边，没有反演物理 F。

令 $\tau Z=\sum a_iZ_i,\mathcal D=G\operatorname{diag}(a_i)$，
$\boldsymbol d=\mathcal D1,f=\tau\boldsymbol d/2$。
四原 mean 为
$$
E_i=\tau(G_i^2)-2(\mathcal D\boldsymbol d)_i-2d_i^2+4fd_i.
\tag{9}
$$
原 P/N 为
$$
P(Z)=\tau Z^3/2-3\tau Z\,\tau Z^2/2+(\tau Z)^3,
$$
$$
N(Z)=\tau[(\boldsymbol d-f)Z^2]/2
-\tau Z\,\tau(\boldsymbol dZ)+f(\tau Z)^2+\tau(Z\mathcal DZ)/4.
\tag{10}
$$
全部四 $p_i=P(G_i),n_i=N(G_i)$ 按(10)形成。
源码另对 N 全部10个二次系数及四行值回乘完整 trace。
没有添加非原 derivative 条件。

## 5. 十七原标签与同点七值

固定标签：
$$
\begin{gathered}
E_A,E_B,E_C,E_D,\quad C_i=p_i+u_i^3,\quad H_i=n_i+Mu_i^2,\\
E_w=\tau u^2-2M^2,\quad
P_w=\tau u^3/2-3M\tau u^2/2+M^3,\quad N_w=N(u),\\
\Xi=u_A-u_B,\qquad J_0=\tau u-M.
\end{gathered}
\tag{11}
$$
$i=A,B,C,D$。M 和全部 u 在原 DAG 中仍为真实变量。
$t-2/D,\rho-\rho_i$ 是本次准确附加闭面标签，不伪装成原梯度。

$T_N=\tau n_i$ 使用真实来源
$$
T_N+2M^3=\tau H-ME_w.
\tag{12}
$$
ξ0 下 $y=(u_C-u_D)/M$ 由全局 $A\xi^2-By^2$ 单位付款，不借旧 U0 面的一般邻差。
原完整立方及二矩为
$$
P_w=-2BM^3y^2(3\mu-ky),\qquad
Jy^2-9=36Q_0-4(3\mu-ky)(3\mu+ky),
\tag{13}
$$
$J=1+2B,\ Q_0=\mu^2+By^2/2-1/4$。
J 只在当前 ξ0 图由普通式付款。

固定七序
$$
(F_1,\ldots,F_7)=(n_{1A},p_{1A},L_A,L_{BN},L_{BP},L_N,F_Q).
\tag{14}
$$
记
$$
n_0=(n_A+n_B)/2,\quad p_0=(p_A+p_B)/2,\quad
n_{1A}=(n_A-n_B)/(2h),\quad p_{1A}=(p_A-p_B)/(2h),
$$
$$
n_{1B}=(n_C-n_D)/(2k),\quad p_{1B}=(p_C-p_D)/(2k),
$$
$$
q=k^2,\quad Z=Jn_0-(1-7B)T_N,\quad
\Omega=3Z/(2JT_N),\quad x=1/2+\Omega/3.
$$
全部低值：
$$
\begin{aligned}
L_A&=J^2p_0-J(2-5B)n_0+81B^2T_N,\\
L_{BN}&=8q n_{1B}-6n_0+3T_N,\\
L_{BP}&=4J^2q p_{1B}-9(1-B)Z-18JqT_N,\\
L_N&=kb_N+q/3+\Omega Q_B,\qquad
F_Q=Z^2-4JqT_N^2.
\end{aligned}
\tag{15}
$$
$b_N,Q_B$ 是原 N 矩阵的 ξ0 完整式，不换成 y0 的不同符号。
同一点三值
$$
v_A=v_B=x,\quad v_C=(2x+1+\Omega/k)/4,\quad
v_D=(2x+1-\Omega/k)/4
$$
来自原 H 平均，最终 $u_i=2Mv_i$，未选 C/D 根。
源码返回全部 H/C 平均、奇差和三个矩，并保
$$
N(v)=\Omega L_N/q,\quad
L_N=(J\Omega/9)N(v)-F_QL_N/(4JqT_N^2).
\tag{16}
$$
不倒 Ω 或 LN。

普通投影固定为 Xi、J0、Pw 线性 μ 恢复、H 平均同 Ω 恢复。
各步对 C/H/Ew/Pw 保有限幂差，对 Nw 保真二次极化。
$q_M=M^3+T_N/2$ 的原标签完整保留。最终每个低值都有全部17原系数 DAG。

## 6. 实际单位清单：16 项

按顺序先付分母再加入实际分子：

| 标签 | 原付款范围 |
|---|---|
| D | 原 mean 的 $K/(64g^2)$ |
| $F_c=D^3-4$ | 整 D³4 唯一实际排除 |
| t | 整 T0 原排除 |
| $L=t^2-1$ | 原 α、β 单位 |
| ρ | 原已付权 gap 的倒数恢复 |
| η | 整 S0 原排除 |
| $D-2$ | 完整 N trace 与 M |
| $\sigma=t-D\rho$ | $4\sigma^2=-\eta F_c$ |
| X | 原 $(ab)^{-1}$ |
| Y | 原 $(cd)^{-1}$ |
| $d_{\rm gap}=Y-X$ | 七半权分离 |
| H | 原 h、k、z 的真乘积 |
| $h^2,k^2$ | 整 h0/k0 后真平方，两项 |
| $T_N$ | (12) |
| J | 仅当前 ξ0 的(13) |

没有把 s、图 C、v+ 当作本次单位，没有倒个别 n_i、物理 F、新节点头或未知范数。
实际支持 LCM 只用于付款检验，不代替最后字面目标。

若某个旧单位像恒零、分母未付或完整原身份失配，按此次真实失败停，不绕标签、换分量或隐瞒。这是准确实现边界，不预报将发生或不发生。

## 7. 固定全 QQ[D] 七序与正幂目标

每条曲线先形成全部七值、完整四 mean/四 P/N、权16余商和17原标签，再令
$$
F_j=N_j(D)/d_j(D),\qquad d_jF_j=N_j.
\tag{17}
$$
源码明确断言所有分子/分母无 s 系数。

从 g=0 开始按(14)全七序扩展 Euclid，逐步返回
$$
g_i=\sum_{j=1}^7a_{ij}N_j.
\tag{18}
$$
即使早得1，剩余源仍按固定顺序处理。每次除法完整乘回，首一化只除 QQ 常数，不反演未知 D 头。

最后 g 非零常数则目标为1；否则固定 $d=\deg g$ 和
$$
W(D)=\prod_{\ell=1}^{16}n_\ell(D),
\tag{19}
$$
其中 $n_\ell$ 为实际旧/条件单位像的约分分子，目标严格 $W^d$。
它不是 norm、结式或泛域单位。
若 $g\mid W^d$，实际返回
$$
W^d=\sum a_jN_j=\sum a_jd_jF_j.
\tag{20}
$$
第一式在普通 QQ[D]、第二式在实际 Rat 中完整回乘，再合原17标签。
所有原因子重数至多 d；若 g 的因子都落 W，则这个固定正幂完整覆盖厚度。

若 $g\nmid W^d$，仅按 W 反复剥已付支持，完整保留未付多项式、全 g 与正目标余式；不声明该分量空，不加 D 域或新尾。七值全零时完整曲线保留。

## 8. 曲线分子不能冒称全局单位

(19)先只在精确曲线内为单位。Rat 同时保分量值和原参数表达节点。t、ρ 的实际 branch values 是(2)，原节点仍是 t、ρ。分量值为零的节点也不丢其原表达。

源码实际形成完整有限有理差商 DAG
$$
e-e_i=A_e(t-2/D)+B_e(\rho-\rho_i).
\tag{21}
$$
明确递推：
$$
\Delta(a+b)=\Delta a+\Delta b,\qquad
\Delta(ab)=a\Delta b+b_i\Delta a,
$$
$$
\Delta(a^n)=\Delta a\sum_{j=0}^{n-1}a^{n-1-j}a_i^j,\qquad
\Delta(a^{-1})=-\Delta a/(aa_i).
\tag{22}
$$
原 a 的分母只用真旧单位；分量 a_i 的逆只用已有条件 witness，最后正乘清除。
函数 rational_boundary_homotopy 为每个实际表达节点生成(21)两个系数的有限 DAG，不展开大多项式。

权乘法保全部16普通余商以及
$$
h^2-A_{h,i}=(h^2-A_h)+(A_h-A_{h,i})
$$
和 k 同式；最后两差由(21)给。因此 E4 运算保真实权关系及两个参数边界，不只认数表中的零。

具体地，原单位 a 的分量像为 n/d，清原分母后
$$
d\,a-n=(t-2/D)U+(\rho-\rho_i)V.
\tag{23}
$$
d 的前序付款与原 a 的逆给 n 在该分量的普通逆。合(20)即
$$
1\in I+(\Xi,t-2/D,\rho-\rho_i).
\tag{24}
$$
整个链不把任取模代表或分量分子当成全局 unit。

所有有理表达、差系数、原17投影、权余商及付款 DAG 在内存保留。这里只声明这些明确有限规则与已回乘七源构成 ordinary 证书；不伪称另外执行了展开的巨大原空间检查。

## 9. 最终合成与未返边界

两分量均返回(24)时，CRT 系数
$$
e_1=(\rho-\rho_2)/(\rho_1-\rho_2),\qquad
e_2=(\rho_1-\rho)/(\rho_1-\rho_2)
$$
与(3)给整个精确缺面单位返回；再接已成 C26 开图证书，用(5)保全有限幂。真实块交换处理另一同块差。

最终 metadata 区分本次已返分量、保留分量、17原标签与两个参数边界、本次机器返回及既刊纯 CRT/有限幂推论。未展开的全局系数不冒称机器输出。一般唯一 2+2 的全非零差图不因此排空。

本次不含第三曲线、全非零差目标、D 因式域或冻结一般六元尾。
任何资源或实现失败只记录实际已返前缀；root 据原来源及注册范围决定后继，不自行补本次未返尾。

所有新 gcd、次数、未付因子、闭合和用时均待唯一实际记录。
