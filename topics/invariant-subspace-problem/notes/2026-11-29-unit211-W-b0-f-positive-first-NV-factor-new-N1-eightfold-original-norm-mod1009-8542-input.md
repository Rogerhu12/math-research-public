# FIRST 输入：W/b0、f=0、第一 NV 因子的新完整 N1 八阶原范数

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：数学未执行。** 本文件冻结一个真正新的原始条件及唯一固定目标；仅保存和静读源文本，已作语法与字节核对，没有运行该源。

## 1. 唯一源、资源与范围

源 basename：

2026-11-29-unit211-W-b0-f-positive-first-NV-factor-new-N1-eightfold-original-norm-mod1009-8542.py

- Git blob：3efcd3a3c23e9edf1a86212dc64adee9e3283043。
- 大小：24391 字节。
- SHA256：1f837a8a76ec76ebd16b88954cd07af8cff96b3691c5844429307518ba20f6df。
- Python 3.12.14 / python-flint 0.9.0；零代码依赖，自含算术和完整新原恢复。
- 从源开始计时：一次绝对 120 秒，地址空间硬限 1 GiB；外驱动 135 秒。
- 不追加预算、不重启、不换另一 N/P 行、不续任何旧整域或投影尾。
- root 负责发布后唯一数学执行；当前没有首次实际结果。

范围严格为特征 1009 的当前 W/b0 剩余图，加

$$
f=0,\qquad T+u\sigma=0,\qquad
\zeta=u\sigma=-T,\qquad v=1/u.
\tag{1}
$$

整个 W 的 $\mu=2\lambda-3$ 不被预付为单位。只在 (1) 中，旧 $\kappa=uQ\ell/A_*$、$T=\kappa\mu$、$\zeta$ 单位使本支 $\mu$ 为单位。

本输入不使用已撤回的 Bv 单位，不把 $\mu+2\zeta v$ 加入支持；没有 G36 的 1009 单位，也不使用任何原权支持的范数逆。

## 2. 与既有输入的严格分界

前一个 source4c9f 的新输入是四原种子 W、真 E1、EBe、EBo 的全部八个基倍，共 32 列。其唯一实际执行已返回：

- 原必要 C102；
- 前五个完整常数域的原返回；
- 只剩单重不可约 C63；
- 63 次域没有完成矩阵、秩或目标 checkpoint；其全部未返回尾冻结。

准确实际结论见：

[R150-appendix-unit211-W-b0-f-zero-first-NV-factor-C63-original-cover-and-504-parameter-length.md](../results/R150-appendix-unit211-W-b0-f-zero-first-NV-factor-C63-original-cover-and-504-parameter-length.md)。

**本次唯一新原输入是完整 N1。** 源只生成它的八个基倍，构造一个固定八阶乘法矩阵及其首伴随列；不生成旧四均值列，不再生 C102 或 C63 系数，不进入旧 63 次域，不读取旧源作为代码依赖。

此前 sourcee207 的错误 E1 不被引用。当前源只使用完整 N4 极化构造 N1；不调用 singleton mean(1)，不把 dual 的两交叉项换成平方。

## 3. 首一三角环境及普通原来源

记

$$
A=2\lambda^2-2\lambda+1,\qquad
B=4\lambda^3-6\lambda^2+3\lambda-1,\qquad
\mu=2\lambda-3,
$$

$$
\begin{aligned}
F={}&4(\lambda-1)\zeta^3+4(3-2\lambda)\zeta^2\\
&+(-12\lambda^3+8\lambda^2+4\lambda-6)\zeta
-8\lambda^4+12\lambda^3-8\lambda^2+4\lambda-1.
\end{aligned}
$$

固定

$$
q_\lambda=-F/8,\qquad
q_v=v^2-\frac{9A+2\zeta^2+2\mu\zeta}{4\zeta^2}v
+\frac{\mu A-4B}{4\zeta^3}.
\tag{2}
$$

$q_\lambda$ 对 $\lambda$ 首一四次，$q_v$ 对 $v$ 首一二次。因此在 $\mathbb F_{1009}[\zeta,\zeta^{-1}]$ 上，先施 $q_\lambda$、再施 $q_v$ 的代数真正自由秩八。固定基为

$$
\mathscr B=(1,\lambda,\lambda^2,\lambda^3,
v,\lambda v,\lambda^2v,\lambda^3v).
\tag{3}
$$

实际普通短除先消 $v^2$，再消 $\lambda^4$；后一条 $q_\lambda$ 不含 $v$，所以第二步不会重新提高 $v$ 次数。每次短除必须返回

$$
P=R+Q_\lambda q_\lambda+Q_vq_v
\tag{4}
$$

的全部普通系数，而非仅八个余坐标。

完整原恢复为

$$
\Omega=2A\zeta v+B,\qquad
\Lambda=2\zeta^2v-A,
$$

$$
u=v^{-1},\quad Q=\frac{\Omega}{\zeta^3v^2},\quad
\ell=\frac{\zeta\Lambda}{\Omega},\quad
e=\frac{1-v}{v},\quad k=\frac{\Omega}{\zeta^3v(1-v)}.
\tag{5}
$$

它先由原二、三矩准确解出 $u,Q,\ell$，不施原 W 权式。W 仍是整个原图的额外关系，但本次新 N1 范数不需要再生成其旧种子。

继续用原权定义

$$
\delta=1-Q,\ m=u-\ell,\ M=\delta\ell^2-m^2,\ bc=M/(4\delta),
$$

$$
J=2u(1-u)+\ell Q,\ A_*=4uQ-J,\quad
V_2=2u-\ell Q,\ V_3=2V_2-Qu,
$$

$$
T_0=V_2-2u^2,\quad
P_{02}=V_3-3uV_2+2u^3,\quad
\Phi=T_0+4u-4+Q,\quad \theta=u-\ell Q.
$$

原 f0 恢复固定为

$$
S=\frac{(1-u)T_0-\lambda P_{02}}Q,\qquad
t=-\frac{T_0S+(\ell+T)P_{02}}{bc\Phi},\qquad
V=S+bct,\quad W_1=T_0/2,
$$

$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M}.
\tag{6}
$$

这里 $T=-\zeta$、$\sigma=\zeta v$、$w=\lambda-1+\zeta$。
所有分母来自旧 $\zeta,u,e,Q,\delta,M,\Phi$ 等原单位；$\Omega=Q\zeta^3v^2$、$1-v=e/u$ 只是它们的准确拉回，不反演它们的范数。

完整 NV、b0 残差为

$$
NV=N_4(1,w,1-p\sigma,1-q\sigma),\qquad
L_b=A_*T-uQ\ell\mu.
$$

源逐式普通返回

$$
q_\lambda=-\frac{\sigma}{8}NV,\qquad
q_v=\frac{L_b}{4\zeta u^3}.
\tag{7}
$$

这两条是每次普通短除和最终原回返的两个来源，不能丢弃它们的商。

## 4. 唯一新原 N1 的完整构造

原 dual 乘法为

$$
(ab)_0=a_0b_0,\qquad
(ab)_1=a_0b_1+a_1b_0,
$$

singleton 分量按点乘，迹 $\tau(a)=(1-\ell)a_0+a_1+ba_B+ca_C$。
使用原四行

$$
g_0=(0,0,p,q),\quad
g_1=(0,-2S,X-(1-\ell)p-ct,\ Y-(1-\ell)q-bt),
$$

$$
g_B=(p,r_B,0,t),\qquad g_C=(q,r_C,t,0).
$$

完整 N4 保留两个 $F_2$ 项：

$$
N_4(z)=2\tau(dz^2)-F_2\tau(z^2)
-4\tau(z)\tau(dz)+2F_2\tau(z)^2+\tau(zKz).
\tag{8}
$$

源从同一原 Gram 直接计算

$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)
-4\lambda wP_{02}.
\tag{9}
$$

$f=0$ 使 $F_2=0$ 是已返回的原恢复身份，不能提前删改 (8) 的定义。

为降低中间表达，令 $a=1-\ell$，

$$
U_2=bX^2+cY^2=\ell(x^2+\delta y^2)+2mxy,
$$

$$
S_2=bpX^2+cqY^2=u(x^2+\delta y^2)+2\theta xy.
$$

新紧凑式是

$$
\begin{aligned}
N_1=4\{&
S_2-uU_2+aQV-\tfrac12VT_0+a(u-1)T_0\\
&+bct[T_0+(2u-1)x-3\delta y-aQ-ut/2]\}
-4\lambda wP_{02}.
\end{aligned}
\tag{10}
$$

源必须把 (10) 与 (9) 完整返回，并独立返回三个中间原迹

$$
\tau(dg_0g_1)=S_2-a(2W_1-QV)-bct(2x+2\delta y),
$$

$$
\tau(dg_1)=-2uS+U_2-aW_1-2bctx,
$$

$$
\tau(g_0Kg_1)=-2SV_2+bct(2x-2\delta y-2aQ-ut).
$$

纯证明见
[R150-appendix-unit211-W-b0-f-zero-first-NV-factor-original-N1-polarization-and-eightfold-norm-interface.md](../results/R150-appendix-unit211-W-b0-f-zero-first-NV-factor-original-N1-polarization-and-eightfold-norm-interface.md)。

## 5. 预定八阶矩阵、零分支与所有原乘子

写三个实际原有理式为

$$
(N_1,NV,L_b)=(N/d_N,N_V/d_V,N_b/d_b).
$$

源先核每个 $d_i$ 只含旧付支持，再由 (7) 给两个真正 raw numerator 归一系数

$$
\alpha_\lambda=-\frac{\sigma}{8d_V},\qquad
\alpha_v=\frac1{4\zeta u^3d_b}.
$$

$\alpha_\lambda$、$\alpha_v$ 的分母必须是旧 $\zeta$ 的正幂乘非零常数；源直接检查，不能按预期略过。

只取 (3) 的八个基倍 $b_jN$，按 (4) 构造新八阶真乘法矩阵 $M_N$。固定列序就是 (3)，不挑列、不换原条件。每列包含全部八坐标以及两个普通商。

唯一固定目标为

$$
\Delta_N=\det M_N,\qquad c=\operatorname{adj}(M_N)e_0.
\tag{11}
$$

实现以 $\mathbb F_{1009}(\zeta)$ 中的固定高斯行操作同时得到行列式及逆的首列；行交换符号和每个实际主元都计入行列式。若某列没有可用主元，行列式为零，立即报告零范数并保整个 C63，不尝试别的 N/P 输入。

非零时，源将 $c=\Delta_N M_N^{-1}e_0$ 的八个坐标全部乘回。内部主元仅用于恒等式算法，从不被加入原单位支持。实际 $\Delta_N,c_j$ 的分母都必须再核为旧 $\zeta$ 正幂；矩阵条目本来在 Laurent $\zeta$ 环，故此检查有原代数根据。

令 $C=\sum_jc_jb_j$，再作一次完整普通短除，必须返回

$$
NC-\Delta_N=Q_\lambda q_\lambda+Q_vq_v.
\tag{12}
$$

返回真正三个原式的身份为

$$
\boxed{
\Delta_N=d_N C\,N_1+
\frac{\sigma Q_\lambda}{8}NV-
\frac{Q_v}{4\zeta u^3}L_b.
}
\tag{13}
$$

程序先合并这三个实际 raw 原乘子，再同时清全部最终纯 $\zeta$ 分母。随后只将目标与全部三个实际乘子的共同多项式内容一起精除，并在除后重新核 (13)。

最后进一步乘 $d_Nd_Vd_b$，返回完整普通多项式

$$
\Delta_{\rm final}d_Nd_Vd_b
=\sum_{i=1}^3 A_i\frac{d_Nd_Vd_b}{d_i}N_i.
\tag{14}
$$

所有 (14) 的除法与系数必须实际乘回。这是普通原 numerator 身份，不能只以三角商中的余式为零代替。

目标因只依赖 $\zeta$，共同内容也须只依赖 $\zeta$。在此后只剥旧 $\zeta$ 支持，得到新的必要 $G_N(\zeta)$。所有其它零点都保持；不反演 $\Delta_N$ 或新的纯 $\zeta$ 因子。

## 6. 新支持首次全因式与既刊 C63 的严格比较

若 $G_N$ 为非零常数，式 (13)–(14) 及旧单位直接给当前第一因子命名图排除。若它非常数，只对这个新多项式进行首次完整 $\mathbb F_{1009}$ 因式分解，并完整乘回全部因子及原重数。

已刊不可约 C63 的参数接口仅为以下旧小 profile：

- 次数 63、重数 1；
- 首一，规范系数序列含 64 个非零系数；
- 同一 JSON 数值系数列表规范序列 252 字节；
- SHA256：d833dd23363a57fb25c36bf1ec3011ea96a46ad090c436c27302ffa756ba92f0。

源不载入或再生旧 C63 系数，不求它与新目标的旧域秩。新因子都先首一并使用完全相同的规范序列格式。

若新完整因式没有 63 次因子，或所有 63 次因子的规范 SHA 都与上值不同，那么每个新不可约因子都不同于 C63，严格推出 $\gcd(G_N,C_{63})=1$。这是“相同系数必给相同 SHA”的正向使用，不需要从相同 SHA 推出相同多项式；若出现同 SHA，源完整保留可能共同的整 C63，不作互素结论。

只有上述完整实际返回成功后，才可在论文中用一元 Bézout 定理，将两个已成原必要式合成当前图理想为 1。程序不会冒称已经计算了对旧 C63 的完整原单位乘子；该最后合成属于已有原身份与实际全因式所支持的纯代数推论。

预算触界、零范数、因式未返或同 SHA 可能共同因子均保留未闭范围。禁止据某一个测试点、部分因式或泛矩阵秩宣布当前图为空。

## 7. 事前固定的记录与实际边界

固定输出顺序：

1. 完整原 N1 三迹、完整极化及 NV/Lb 两首一来源。
2. 新 N1 的完整八列与固定八阶矩阵。
3. 非零范数及全部首伴随八坐标；零范数则结束并保留。
4. 三原终端、共同内容、全部实际分母及 (14) 的普通回返。
5. 仅新 $G_N$ 的完整因式乘回与 C63 次数/SHA 比较。

只保存 source/UTC/耗时/RSS/退出码、阶段、次数、项数、SHA 与统计；不把可重算大系数或完整 stdout 作为新的永久缓存。未完成的阶段只按最后实际 checkpoint 登记，不猜内部进度。

本输入不改变任何旧 actual、不补跑旧 63 次域、不复开旧 32 列；不以模结果抬升整个特征零 W，不把当前附加第一因子的结论移到其补图。
