# R150：真实两个 N 自项同时零的一元纯权、原八行与 QQ 普通 Bézout 目标

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：手推、静态成员输入；不预报一次执行的成员结果。

仍在原 rank H5、实际 $3A+B+C$ 已付旧支持（特别 $m,p\ne0$）的
$J_X=I+(\mathcal D,\Xi)$ 工作，$\mathcal D=\kappa\delta_{\rm raw}^2$。
新目标原理想为
$$
 J_{NN}=J_X+(n_B,n_C),\qquad n_B=N_D(e_B),\quad n_C=N_D(e_C).
$$
前件为 4266（50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f）的全部纯权低行及七个原节点/mean、
4269（09459053b7a9176420d1ded73afd159bcf72b6c9）的真物理输入，
以及整单半八行排除所付 $2b-1$、$2c-1$（定理 3befb7e4ebbba156ca22147c1138b3a63b82a515，唯一回执 633402ad207c1d737b15642f62a0cb5b30ed0f6b）。
本文未再运行该单半输入。本节的纯权有限性不包含物理中心、actual germ 和其它未消元物理量。

## 1. 双自项使两个实际 mean 值等于 $f$

用 4266 的原归一 $U=u/m,\ W=v/m,\ \sigma=U+W,\ \pi=UW,\
 Z=\kappa p/m,\ \omega=V/m^2,\ f=F/m$，实际 $B=B_{\rm raw}/m,\ C=C_{\rm raw}/m$。
$f$ 与有序 primitive 查询 $C(T)$ 分开。实际 Gram 的两个自配对都为零，
保独立 Gram 时记其对角为 $g_{BB},g_{CC}$。直接代入完整 N 得
$$
 n_B=\tfrac12 mb(1-2b)(B-f)+\tfrac14 b^2g_{BB},\quad
 n_C=\tfrac12 mc(1-2c)(C-f)+\tfrac14 c^2g_{CC}.
$$
故 $\varepsilon_B=B-f,\ \varepsilon_C=C-f$ 用两式解回各自原 $n_i$、
原 Gram 自项及 $m,b,c,1-2b,1-2c$ 的同图旧付款。
令 $q=1-Z,\ n_m=b+c,\ a=1-n_m,\ S_2=2(1-\omega)$，
$T=bc\ell/m$、$l=\ell/m$、$D_{\rm wt}=(U-W)^2$、
$E=n_m S_2-q^2=bcD_{\rm wt}$。$q,n_m$ 在此处未预付。
记三个完整费用
$$
 x_e=bU\varepsilon_B+cW\varepsilon_C,\quad
 y_e=bU^2\varepsilon_B+cW^2\varepsilon_C,\quad
 m_e=b\varepsilon_B+c\varepsilon_C.
$$
真实低 moments 因而为 $X=fq+x_e,\ Y=fS_2+y_e,\ M=fn_m+m_e$。
沿 4266 记 $p_0=P_0/m^3,\ e_0=E_0/(2m^2),\
 n_0=N_0/m^3,\ \xi=\Xi/m^2$；这四个独立原行始终保留。

## 2. 已知一元函数及每一步的普通父

4266(5)(14) 的原 $E_0,N_2$ 先给
$$
 r_x=(1+Z)f-Z-\omega=e_0+x_e,\qquad
 \varepsilon_f=f-\{1-Z-\omega/(4Z)\}
 =-e_\lambda/(2pm^2 Z)-\xi L_2/[2p(u-v)Z].
$$
$e_\lambda=N_2-B_0(T_2)-\chi_o q_{\rm raw}-R_{11}$ 带全部实际 once-odd 与 odd 平方。
所以
$$
 (1+5Z)\omega-4Z(1-Z-Z^2)=4Z\{(1+Z)\varepsilon_f-r_x\}.
 \tag{1}
$$
多项式 $4Z(1-Z-Z^2)$ 在 $Z=-1/5$ 取 $-116/125$。
将其减该常数除以 $1+5Z$ 是普通有理多项式，代 (1) 给 $1+5Z$ 的普通逆与原误差。
因而对纯坐标 $z=Z$ 定义
$$
 A=1+5z,\qquad
 \omega_*=\frac{4z(1-z-z^2)}A,\quad f_*=\frac{z(5-4z)}A,\quad d_*=1-f_* .
 \tag{2}
$$
$\omega-\omega_*=$ (1)右边/$A$，$f-f_*=\varepsilon_f-(\omega-\omega_*)/(4Z)$。

原 $N_0$ 与 $\Xi$ 给下列未取商身份，便于复核所有正负号：
$$
\begin{aligned}
 r_T&=\pi T-2Z^2(f-1)=2x_e-y_e+2n_0-2Zr_x,\\
 r_\xi&=Zq+2n_mZ(f-1)+\sigma T=2\xi+2m_e-2a r_x,\\
 r_\pi&=\pi q+2(f-1)(\sigma-S_2)
                 =(\pi r_\xi-\sigma r_T)/Z .
\end{aligned} \tag{3}
$$
第一式用 $Y=2X-2(f-Z)\omega-\pi T+2n_0$；
第二式用 $2\xi=2(1+Z)(f-Z/2)-2M-2a\omega+\sigma T$；
第三式用 $\pi n_m=\sigma q-S_2$。
$\pi,T,Z$ 均是原单位，(3) 第一式付 $f-1$。
$f-\omega=Z(1-f)+r_x$ 随即给 $f-\omega$ 的原逆。
(2) 的恢复像 $d_*$、$f_*-\omega_*$ 也按实际差付款。

由原 $P_0$ 的 $\pi q=2\sigma(1-\omega)-4+6\omega-2p_0$ 与 (3) 得
$$
\begin{aligned}
 (f-\omega)\sigma-(2f-\omega-2f\omega)&=p_0+r_\pi/2,\\
 (f-\omega)(\sigma-S_2)-\omega(1-2\omega)&=p_0+r_\pi/2,\\
 Z\pi q-2\omega(1-2\omega)&=2p_0+(1+Z)r_\pi-2r_x(\sigma-S_2).
\end{aligned} \tag{4}
$$
在 $Z=1$，式 (2) 给 $\omega_*(1)=-2/3$，
$2\omega_*(1)(1-2\omega_*(1))=-28/9$。
对其有理式的分子作 $z=1$ 的普通幂差，分母 $A^2$ 及
$A(1)=6$ 已付；用 (4) 的最后原式和 $\omega-\omega_*$ 的费用归回，得 $q=1-Z$ 单位。
随同原 $\pi,Z,\omega$，同一式亦给 $1-2\omega$ 的原付款。
从此在 $\mathbb Q(z)$ 固定实际恢复函数
$$
 \pi_*=\frac{2\omega_*(1-2\omega_*)}{z(1-z)},\qquad
 S_{2,*}=2(1-\omega_*),\quad
 \sigma_*=S_{2,*}+\frac{\omega_*(1-2\omega_*)}{f_*-\omega_*},
$$
$$
 n_*=\frac{\sigma_*(1-z)-S_{2,*}}{\pi_*},\quad a_*=1-n_*,
 \quad T_*=\frac{2z^2(f_*-1)}{\pi_*},\quad
 D_*=\sigma_*^2-4\pi_*,\quad E_*=n_*S_{2,*}-(1-z)^2,\quad l_*=\frac{D_*T_*}{E_*}.
 \tag{5}
$$
反向保完整首一有序 $U^2-\sigma_* U+\pi_*$，$W=\sigma_*-U$。
两根在原底环上可以含 nil，不取数值嵌入。实际 $D_{\rm wt},E,T,\pi,\omega$ 都有原旧逆，
所以 (1)–(5) 的每个评价逆按 $1-u t_*=(1-u t)+u(t-t_*)$ 顺次支付；
实际函数减 (5) 的每一项用有限乘积差/已付逆差归回上面各 $r$。
这里 $n_*$ 是总 simple 质量，与 $n_B,n_C$ 的原二次自项不同。

## 3. 一个确实非零的一元原 P2 与未计算的完整普通目标

在双自项零面，真实 $M=n_m f$。4266(6)(9)(10) 给原 P2 的简式
$$
 G=(\pi+2\sigma-\sigma^2)T-6z^2+2\omega(f+z-n_m f).
 \tag{6}
$$
(6) 左边先取实际量再取 (2)(5) 恢复像。其原费用详细如下：
从 $A_wT=R_A+E_A,\ A_w=\pi+2\sigma-\sigma^2-2\omega,\
R_A=6Z^2-2\omega K_f$，
$K_f=f+Z-M+T-(Qe_0+2n_0)/\pi,\ Q=\sigma-2$，$M=n_m f+m_e$，得
$$
 G_{\rm act}=E_A+2\omega\{m_e+(Qe_0+2n_0)/\pi\}
            =2c_P-2q_{\rm odd}+2\omega m_e,
 \tag{7}
$$
其中 $c_P=(\kappa P_2/3+aP_0-N_0)/m^3$，
$q_{\rm odd}=\kappa\{b(u-m)w^2/2+c(v-m)r_{\rm raw}^2/2-
 \nu(buw+cvr_{\rm raw})+m\nu^2\}/m^3$。
每个平方按 4224 的 once-$\delta$ 恢复、完整交项和
$\delta_{\rm raw}^2=\mathcal D/\kappa$ 返回；原一次 $\Psi_o\delta_\sharp$ 不丢失。

设 $\operatorname{ht}(r)$ 为既约有理函数的分子/分母次数的最大值。
由 (2)(5) 直接有 $h_f\le2,h_\omega\le3,h_\pi\le6,h_\sigma\le12,
h_n\le22,h_T\le10$，乘积和相加各至多把两个高度相加。
故 (6) 的既约分子次数不超过 84。它确实非零：
在 $z=2$ 模 19，$A=11,f=15,d=5,\omega=5,\pi=7,\sigma=16,n_m=7,T=16$，
代 (6) 得 $G=13$。这里的分母均非零，该手算只证有理分子非零。
因此整个双自项面在支持局部化后的纯 $z$ 底是维数 $\le84$ 的有理代数，
有序首一 $U$ 二次扩张的纯代数维数 $\le168$。保独立 once-odd 和物理位置的
全原系统并没有被这个纯权维数界代替。

把 (6) 与原六个 simple 节点 P/N/mean、原 weighted mean 放进同一个一元普通输入。
剩七行仍使用 4266(20)–(33) 的原闭式。
用 $U^2-\sigma_*U+\pi_*$ 的基 $1,U$，令
$$
 c(U)=\{(n_*\sigma_*-2q)U+2S_{2,*}-\sigma_*q\}/D_*,\quad
 b(U)=n_*-c(U),\quad W=\sigma_*-U .
$$
$\mathsf B(U)=\mathsf C(U)=f_*$，$h(U)=f_*-a_*U-c(U)l_*$，
$j(U)=f_*-a_*W-b(U)l_*$。定义
$$
 d_{\rm ev}=2f_*-a_*-n_*f_*,\qquad
 S_{\rm ev}=2(f_*-n_*f_*-a_*z+T_*).
$$
真实规范五阶算子在 $(e_A,\epsilon,\epsilon^2/\kappa,e_B,e_C)$ 基中为
$$
 \begin{pmatrix}
 z&0&0&bU&cW\\0&-2z&0&0&0\\
 a_*z+S_{\rm ev}&0&z&b h&c j\\
 a_*U+h&0&U&0&c l_*\\a_*W+j&0&W&b l_*&0
 \end{pmatrix}.
$$
按该矩阵从 $D\mathbf1,\tau D\mathbf1/2$ 和真两个节点查询重算 P/N/mean；
两节点共轭给余式 $P_0^\#,P_1^\#,N_0^\#,N_1^\#,E_0^\#,E_1^\#$。
同一对共轭值 $R_B,R_C$ 的系数分别为
$(U R_C-W R_B)/(U-W),\ (R_B-R_C)/(U-W)$，只用原 $U-W$。
weighted 原行取
$$
 W_X=3z^2-2z-4f_*+4f_*^2+4n_*f_*-2n_*f_*^2
                    +T_*(l_*-2\sigma_*)-2n_*\omega_* .
$$
亦等于原全五阶 $(\operatorname{tr}D^2-4\tau(d^2)+8f_*^2)/2$
加上此恢复模型的 $2e_0=0$；$-2z$ 的 $\epsilon$ 行参与完整迹平方。

对独立 profile/原 Gram 的差，先施 4266(28)–(31)。
实际与 even 节点的 primitive $P$ 差是 $3\kappa(u_i-B_{i,\rm raw})w_i^2/2$，
$N$ 差是 $w_i Z_\epsilon(g_{i,\rm ev})+\kappa(m-F-z_{\rm raw})w_i^2/2$，
mean 差是 $\kappa(w_i^2-2\nu w_i)$；
$w_i=w,r_{\rm raw}$，$z_{\rm raw}=\kappa p$。
$Z_\epsilon$ 每个系数均含原 odd。weighted 行按原
$\{\tau E-2\kappa(bw^2+cr_{\rm raw}^2-2\nu^2)\}/(2m^2)+2e_0$ 返回。
相应 $P,N$ 各用 $m^{-3}$，mean 用 $m^{-2}$。
$B,C$ 到 $f_*$ 的差含 $\varepsilon_B,\varepsilon_C$ 及 (2) 原费用，
$D,d,F$ 随真实 Gram/trace 全部移动。
采用三次完整 Taylor、$B_{N,D}(Y,\Delta Y)+N_D(\Delta Y)+
N_{\Delta D}(Y+\Delta Y)$ 以及 mean 中完整
$\Delta D\Delta d,(\Delta d)^2,\Delta F\Delta d$，
可逐步接回 (1)–(7) 和原 $n_B,n_C$。不把两真实节点的 even 限制
当作取消 $\epsilon$ 的整个原代数。原 $\Psi_o\delta_\sharp$、首一有序 $U$、
$K_A$、物理尺度 $m,\gamma,\kappa$、$\lambda^2-\kappa_\sharp/\kappa$
及剩余全部 P16/N11、five mean、十五 Gram、BC 支撑仍保原样的约束。

作为两种原 mean 的独立符号校验，取 $d=1-f$，
双自项模型中 4266(25) 对真实 B 给
$$
 E_B=2f(f-1)+aU(2d-U)+cl(l+2d-2U),
$$
C 交换。由于 $S_2=2(1+z)d$、$bU+cW=q$，
$(bE_B+cE_C)/2=-n_m f d-2azd+T(l+2d-\sigma)$。
用 (3) 的 $\sigma T=-zq+2n_m z d$，
$$
 W_X-(bE_B+cE_C)/2
 =2z^2+z-2zf-4fd+n_m d(3f-2z)-2Td .
$$
该校验不增加第九个独立原输入。

## 4. 正支持、一次普通算法和两种准确终端

按次序登记十个非零有理函数
$$
 z,\quad A,\quad 1-z,\quad \omega_*,\quad 1-f_*,\quad
 \pi_*,\quad D_*,\quad E_*,\quad T_*,\quad 4E_*/D_*-2n_*+1.
$$
最后一个是两个原已付因子 $(2b-1)(2c-1)$ 的像。
每个既约分子都由其真实单位及已付分母正乘得到普通逆。
置 $S$ 为这十个有理分子的积（有理常数倍不影响付款）。
新计算对每个函数的分母先按更早的分子积求正因子分解，
再对每个原八行的分母按最终 $S$ 做同样检查。
具体从 $v$ 反复提出 $\gcd(v,S_{\rm old})$ 的正次因子，共取 $r$ 次，
乘上诸 $S_{\rm old}/\gcd$ 的积，验证 $v=v_0 b,\ b c=S_{\rm old}^r$ 且 $v_0$ 是非零有理常数。
这给实际分母的普通付款，既不反任意 irreducible，也没有事后添加支持。
坐标变换的 $D_*,E_*$ 分别是已付 $\Delta^2$ 和 $bc\Delta^2$ 的真实像，
并非新取一个子式非零。

输入八行按以下固定顺序取既约正分子 $p_j$：
$$
 G,\quad P_0^\#,\quad P_1^\#,\quad N_0^\#,\quad N_1^\#,\quad
 E_0^\#,\quad E_1^\#,\quad W_X .
$$
对每一行验证 $p_j=d_j r_j$，并把此前的原父乘子乘以 $d_j$ 回到这些正分子。
在 $\mathbb Q[z]$ 依次求实际首一前缀 gcd $g_j$，从真实非零 $G$ 开始。
每个非平凡步的 extended gcd 同时核其线性组合，前后整商也逐步回乘，
并把原八父系数向量乘回，验证
$g_j=\sum_{i\le j}h_{ji}p_i$。
最终 $g=g_8$ 再逐一核 $g\mid p_i$，所以此 $g$ 确为原八分子生成元。

固定目标取 $S^{d},\ d=\deg g$，首一常数时 $d=0$。
在未局部化 $\mathbb Q[z]$ 作普通除法并核
$S^d=Qg+R,\ \deg R<d$ 或 $R=0$。
若 $R=0$，程序必须再核
$$
 S^d=\sum_{i=1}^8 Qh_{8i}p_i
$$
并保全部八个原父边和原始分子，不以仅报告 gcd 代替。
以 $1-u_S S=\eta$ 和已经显示的原乘子作
$$
 1=u_S^d\sum_{i=1}^8 Qh_{8i}p_i+
   \eta\sum_{l=0}^{d-1}(u_S S)^l
$$
才可得到整个 $J_{NN}=(1)$。$d=0$ 时几何和为空。
若 $R\ne0$，至少一个 $g$ 的正次因子不整除 $S$：
若每个不同不可约因子都整除 $S$，其在 $g$ 的次数均 $\le d$，必有 $g\mid S^d$。
程序还必须正除并找到与 $S$ 互素的确切剩因子。
该终端只说明这八条原低源不能单独完成排除。
完整原高 P/N、物理位置与其它约束仍可能排空该面。

## 5. 单次输入的执行约定

唯一引擎为 Ubuntu Noble 官方 `singular`/`singular-ui`
`1:4.3.2-p10+ds-1.1build1`，一 CPU，数学进程设 900 秒及 6 GiB，
外监护 960 秒。首先在 $\mathbb Q(z)[U]$ 按固定的首一二次余式重建两真实列，
逐项核全部矩阵/closed form、两个节点的双向、weighted 和 P2。
然后原分子分母、十支持均映回 $\mathbb Q[z]$ 并往返核验。
唯一实际运行只在 root 将全部不可变输入登记 main、实际 pull/read 两 README、
核全部 pins 后开始。原 JSON 整个 payload 一次写入并关闭；
数学构造、原始系数、扩展 Euclid、全部正乘与证书摘要均在内层预算内。
全输出/标准错误的严格小监护及证书实际字节数须返回，
展开证书仅在 runner 的 /tmp 内。本稿没有执行结果，不预付整个 $J_X$ 的任一单 $n_i$。

精确引擎 2026-12-01-unit311-double-N-self-eight-ordinary-8542.sing
为 ce9a05e6d94c62a66b06dff0364a3818b1810f6f，11496 B / 295 换行，
SHA256 a5b4e0db704a4c40132ec510acf32b72ef483b544973c84203fd60e26dbb7b6a。
同 PID entry 2026-12-01-unit311-double-N-self-eight-entry-8542.py
为 5558bfe4c199f4f1e541408277af773cba029517，4533 B / 85 换行，
SHA256 1a6438571e6f446da250073d40ed40a2375ed1c8927ff12158a8a36caafd66b2。
实际 1564 B / 75 换行原输入 2026-12-01-unit311-double-N-self-eight-input-8542.json
为 e40a877edae49660598c124fae687725b951a010，
SHA256 5c8d7b77e5820234686c6d9bbc729458b93ffeb90c57d5b79bba905c0ce2d1c2。
官方 extgcd 返回 gcd 与两个 Bézout 系数，次序还在运行中用完整多项式身份逐步核验。
