# 首次输入：唯一 2+2 半权 T0 全二次曲线、同点八原一元普通返回

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
状态：源码已冻结待 root 统一登记；本代理数学执行次数为 0。

## 1. 冻结身份、固定资源与去重范围

源码 Git blob：

$$
46600f9824fcc939b0130edb2c9d08fb8e14124c.
$$

18868 bytes，502 lines；SHA256：

$$
\texttt{a40da6353caeeddc683ac4fc83cd54719a44c4632ae9b4d100143d2680e43414}.
$$

建议文件：

notes/2026-11-29-unit-four-unique-two-pair-opposite-internal-edges-eight-original-one-variable-first-8542.py

固定单次 120 秒、1 GiB，外层 135 秒。绝对时钟、RLIMIT_AS 与 SIGALRM 均在首次导入 FLINT 前设置，后续没有重置。运行需 Python 3 与 python-flint 0.9.0；实际版本、PYTHONPATH、真实 source bytes、Git blob 和 SHA 由 root 的唯一 driver 读取登记。不能因当前默认解释器没有依赖而把未启动 source 的文件/导入准备误报成数学执行。

此目标是原四约化活动点、孤立零点四邻、$m\ne0$ 的唯一 2+2 半权图内

$$
T=\alpha+\beta=0.
$$

它没有施 $U=\alpha-\beta=0$，不重新生成已成功的 U0 八原/全部 eta 域，也不重做更早的 $T=S=0$ 平衡面。现图上 $\alpha=g,\beta=-g$，原 $g$ 单位已使 $U=2g$；不借 U0 首算来猜任何新式非零。

数学来源是两篇新纯稿：

- 反向块内权边的完整 weighted trace 与二次曲线，blob bdb28847425e9fe191d7379fc6d0c21715105af0。
- 完整八元权代数、同点四节点与八个一元原来源，blob dfd4f9cb1efd3034e4de3cf9e0e04cdc5df3c5f5。后稿 §7 文字“这些八个实际分子”应读“这些实际分子”：式(31)有 7 个支撑，八个原目标数量仍为 8。

没有任何 pilot、gcd 试算、点值秩检验或源导入。本次只固定下述一个完整新目标。若发生已知实现错误，按 root README12/3795 保留原失败记录、说明错误与修复次数；不能把数学或资源未返范围记成已经返回。

## 2. 原模型和所有参数分母

原权满足

$$
a+b=c+d_{\rm wt}=\frac12,\quad A=ab,\ B=cd_{\rm wt},\quad
h=b-a,\ k=d_{\rm wt}-c,\quad A-B\in R^\times.
$$

在 $T=0$ 图，原四 mean 及真实 weighted 节点 trace 已给

$$
rH=d,\quad
U_r=r^3+2048,\quad
d^2=r^5/U_r,\quad
X=(r+32-d)/2,\quad Y=(r+32+d)/2.
$$

令

$$
W_4=r^4+16r^3+32r^2+2048r+32768.
$$

普通恒等式给

$$
XY=16W_4/U_r,\quad
h^2=\frac14-\frac4X,\quad k^2=\frac14-\frac4Y,\quad
h^2k^2=2r^2/W_4,\quad z=\frac{dW_4hk}{2r^3}.
\tag{1}
$$

尤其 $h^2,k^2$ 中是 $4/X,4/Y$，不是 $1/X,1/Y$。$r,U_r,W_4$ 均有原单位来源；$r-32,r+16$ 的付款来自完整

$$
T_N=\tau n_i=3H(r-32)(r+16)^2/128=-2(m/g)^3.
$$

三角环境的三个首一式为

$$
q_d=d^2-r^5/U_r,\quad
q_h=h^2-\frac14+\frac{4Y}{XY},\quad
q_k=k^2-\frac14+\frac{4X}{XY}.
\tag{2}
$$

固定基为 $1,d,h,dh,k,dk,hk,dhk$。源码完整验证每个基乘积在先 $k$、再 $h$、再 $d$ 短除下的普通返回；64 项全部保留其三个实际商。后续每次乘法保操作 DAG，三个普通商就是这 64 项的双线性组合。不是假设三个任意坐标自由，也不使用某个数值嵌入。

原逆有具体普通式：

$$
d^{-1}=dU_r/r^5,\quad
h^{-1}=hk^2W_4/(2r^2),\quad
k^{-1}=kh^2W_4/(2r^2).
\tag{3}
$$

没有一般八元元素逆，没有未知范数分母。三角定义层仅允许有理常数除法及 (1)–(3) 中事前列出的旧原分母。

源码的 Fr 层会用一元 gcd 规范化有理系数。这只是精确系数算术；在八个原式形成前不对任何原式理想做联合 gcd、域求解或探测。

## 3. 真四 row、全部 mean、完整 P/N

源码按四原权

$$
(a,b,c,d_{\rm wt})=(1/4-h/2,1/4+h/2,1/4-k/2,1/4+k/2)
$$

构造零对角对称 $\widehat G=G/g$，内边为 $X,-Y$，cross 为

$$
4H+\varepsilon hX-\epsilon kY+\varepsilon\epsilon z.
$$

全部未知 cross 边零面、相同 $U_i$ 与不同块的碰撞均保留。任何 cross 边都不进入支撑。

令 $\widehat D=\widehat G\operatorname{diag}(a_i)$、
$\widehat{\boldsymbol d}=\widehat D1$、$f=\tau\widehat{\boldsymbol d}/2$。每个节点都按完整

$$
\widehat P(Z)=\tau Z^3/2-3\tau Z\,\tau Z^2/2+(\tau Z)^3,
$$

$$
\widehat N(Z)=\tau[(\widehat{\boldsymbol d}-f)Z^2]/2
-\tau Z\,\tau(\widehat{\boldsymbol d}Z)+f(\tau Z)^2
+\tau(Z\widehat DZ)/4
$$

取值。源码在任何联合原式计算前形成四个 $p_i,n_i$、全部四 mean，并返回

$$
E_i=\tau(\widehat G_{i\bullet}^2)
-2(\widehat D\widehat{\boldsymbol d})_i-2\widehat d_i^2+4f\widehat d_i=0,
$$

以及 $f=2H+d/8$、上述完整 $T_N$ 公式。当前四节点都是真 reduced singleton，完全不涉及 unit211 的错误 dual-row helper。

## 4. 前四个纯 r 目标的普通来源

置

$$
S_i=2n_i^3-T_Np_i^2.
$$

使用 $M=m/g,u_i=U_i/g$，原 $C'_i=p_i+u_i^3,H'_i=n_i+Mu_i^2$ 给

$$
\begin{aligned}
S_i={}&2H'_i(n_i^2-Mu_i^2n_i+M^2u_i^4)\\
&-(\tau H'-ME'_w)u_i^6-T_NC'_i(p_i-u_i^3).
\end{aligned}
\tag{4}
$$

这四条是完整原节点标签；不把各节点独立的比例选择拼成同点解。

源码固定形成

$$
C_e=(S_A+S_B-S_C-S_D)/4,\quad
C_o=(S_A+S_B+S_C+S_D)/(4d),
$$

$$
O_e=((S_A-S_B)/h-(S_C-S_D)/k)/4,\quad
O_o=((S_A-S_B)/h+(S_C-S_D)/k)/(4d).
\tag{5}
$$

它们在整八元代数中须实际返回为纯 $r$，并逐一回乘

$$
\begin{aligned}
S_A&=C_e+dC_o+h(O_e+dO_o),\\
S_B&=C_e+dC_o-h(O_e+dO_o),\\
S_C&=-C_e+dC_o-k(O_e-dO_o),\\
S_D&=-C_e+dC_o+k(O_e-dO_o).
\end{aligned}
\tag{6}
$$

(5)–(6) 使用全部两个块/每块两个节点及全部根。若任何纯性或普通回返失败，程序立即按真实失败停止，不删除一个分量来继续。

## 5. 后四个目标与真零点原标签

先仅作正乘：

$$
L=\prod_i2n_i,\quad D_i=\prod_{j\ne i}2n_j,\quad V_i=p_iD_i.
$$

四个 $2n_iV_i=Lp_i$ 全返回。$L$ 实际属于纯 $r$ 环；不把某个未知范数倒掉来构造 $V_i$。同点差的未取商标签为

$$
2MV_i-Lu_i=2D_i(MC'_i-u_iH'_i).
\tag{7}
$$

剩余目标固定是

$$
M_j=\tau V_i^j-L^j/2\quad(j=1,2,3),\qquad
Z_0=\widehat N(V)/d.
\tag{8}
$$

它们四个也须实际返回为纯 $r$。其中 $M_1$ 的原尾是 $m=\tau U$ 定义；
$M_2$ 的尾是 $E_w$；$M_3$ 的尾是

$$
\tau u^3-4M^3=2P'_w+3ME'_w.
$$

(7) 与完整幂差给每个 $M_j$ 的全部普通来源，不能仅称“12 标签”。具体为

$$
\begin{aligned}
(2M)^jM_j={}&
\sum_i a_i(2MV_i-Lu_i)
\sum_{\ell=0}^{j-1}(2MV_i)^{j-1-\ell}(Lu_i)^\ell\\
&+L^j(\tau u_i^j-2^{j-1}M^j).
\end{aligned}
\tag{9}
$$

令 $\mathcal B_N$ 为完整 $\widehat N$ 的双线性型，则

$$
(2M)^2dZ_0=L^2N'_w+
\mathcal B_N(2MV-Lu,2MV+Lu).
\tag{10}
$$

$N'_w=N(U)/g^3$ 是全原 $H$ 在同一个真实零点的取值。程序使用整个 $\widehat N(V)$，并实际返回 $dZ_0=\widehat N(V)$。

所以本次八式的完整根来源为：四个真活动 mean 的恢复、四个 $C_i$、四个 $H_i$、零点 $E_w,P_w,N_w$ 与原定义 $m=\tau U$。$q_d$ 再由完整 weighted trace 的普通身份

$$
U_rd^2-r^5=-2048(rH-d)(rH+d)
$$

回同一组原条件；$q_h,q_k$ 只是权定义。不以这组必要条件冒称 physical 五次的全部系数已经逐点实现。

## 6. 实际八个分子与真原支撑

源固定顺序：

$$
C_e,C_o,O_e,O_o,M_1,M_2,M_3,Z_0.
\tag{11}
$$

全部先形成，才对其实际规范分子 $F_i(r)$ 做任何 source-ideal Euclid。实际分母 $D_i(r)$ 必须返回

$$
D_i\,\mathcal F_i=F_i.
$$

源码对每个 $D_i$ 用精确除法证明 $D_i\mid(rU_rW_4)^e$；这是实际分母审计，不提前把中间分母当异常 cover。

固定 literal 支撑 $W_{\rm old}$ 是以下 7 个实际分子的乘积：

$$
r,\quad U_r,\quad W_4,\quad r-32,\quad r+16,\quad
L,\quad P_{\rm all}=\prod_i p_i.
\tag{12}
$$

$L$ 和 $P_{\rm all}$ 均是四个真正原节点值的完整乘积；原 $m,U_i$ 单位以及 $C_i,H_i$ 付清它们。它们也必须在源码中返回 pure $r$，不能仅凭一个数值例子或范数名字付款。

(12) 不含未知边、未知节点差、后算的联合 gcd 或任何新式。若某个列出的旧单位在整个参数代数中恒零，程序先完成全部八式，再把这一完整 old-unit-zero 作为真实矛盾记录；不进入另一目标试算。

## 7. 唯一固定的一元联合目标

全部八个 $F_i$ 形成后，在 $\mathbb Q[r]$ 按 (11) 顺序做完整 extended gcd。即使前缀已经常数，仍沿既定八个输入完成普通乘子。每一次除法返 $a=qb+r$，每个前缀返

$$
g_j=\sum_{i=0}^7 A_{j,i}F_i.
$$

最后若 $g=1$，目标是 $1$；若 $\deg g>0$，目标唯一固定为

$$
W_{\rm old}^{\deg g}.
\tag{13}
$$

若 $g=0$，保整曲线。若 (13) 模 $g$ 非零，保完整必要 $g$ 及全部原重数，不临时切换算法、权根、源序或目标，也不追加一个域输入。

这里没有一个被泛 $\mathbb Q(r)$ 理想计算遗漏的有限参数面：联合计算直接在 $\mathbb Q[r]$，八式都已清实际原单位分母。每个 $r$ 的整个 $d,h,k$ 代数由同一普通证书覆盖。

## 8. 正幂目标的完整普通 DAG

为避免把一个大正幂展开成可再生系数库，(13) 用完整可核的除法 DAG 返回。对任何已返

$$
W^a=gQ_a+R_a,
$$

实际短除 $R_a^2=gq+R_{2a}$ 给

$$
Q_{2a}=gQ_a^2+2Q_aR_a+q.
$$

若取奇次，再实际短除 $R_{2a}W=gq'+R_{2a+1}$，则

$$
Q_{2a+1}=Q_{2a}W+q'.
\tag{14}
$$

每个实际小除式都逐项乘回；最终余零才得到 literal (13)，不是仅把余类代表称作全环旧单位。

终端八源 $g=\sum A_iF_i$ 已完整乘回，再把同一个 $Q_{\deg g}$ 正乘这条身份。每个源的实际 $D_i$ 也返回

$$
g=\sum_i(A_iD_i)\mathcal F_i.
$$

合 (14)、(5)–(10) 与全部已核基乘积的普通商，就定义了有限、完整的普通原标签。实现不展开最后巨大 $q_d,q_h,q_k$ 或正幂全乘子；日志必须如实区分“完整 ordinary DAG 已返回”和“expanded multipliers 未计算”。

原重数保留在 $\deg g$ 的正幂和普通理想身份内。没有用 reduced fiber 空性替代整厚度，也没有把两个共轭嵌入分别选来拼同根。

## 9. 输出、边界与停止规则

预定阶段包括：全部八式及真实分母/64 基乘积返回；固定八个一元前缀；完整八分子与实际分母返回；最后常数目标、正幂目标或完整保留结果。每条输出只存 degrees、terms、SHA、时间、统计和严格作用域，不把全部可再生系数或原 stdout 上传为仓库结果。

若任何断言、资源或实现错误终止，只有已返回记录可以登记；未返回的八式、gcd 或正幂目标不能预记完成。已知实现错误的修复按 root 的实际记录规则另行说明，不能抹去原失败。

只有 literal $1$、literal old-unit-zero，或 (13) 完整普通返回后，才可关闭本篇命名的 $T=\alpha+\beta=0$ 全曲线。任何结果都不自动关闭 $T\ne0$，不代表整个四邻或整个 ISP 已解决。

本输入及源码截至交付时没有数学执行。
