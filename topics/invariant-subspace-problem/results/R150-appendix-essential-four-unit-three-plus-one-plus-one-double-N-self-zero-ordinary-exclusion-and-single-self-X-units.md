# R150：两个真实 N 自项共同零的普通排除、整 Xi 面两头覆盖及各单自项面上的 X 逆

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：唯一一次实际有理 Bézout 回执与原普通理想证明。

设 $J_X=I+(\mathcal D,\Xi)$，$\mathcal D=\kappa\delta_{\rm raw}^2$，
$I$ 为原一般 rank H5、真实 $3A+B+C$、旧 $m,p$ 已付图上的全部原输入。
$D=G_{\rm pr}H_\tau,\ d=D\mathbf1,\ F=\tau d/2$，
$n_B=N_D(e_B),\ n_C=N_D(e_C)$ 使用同一个真实算子。
在此范围有
$$
 J_X+(n_B,n_C)=(1),\qquad (n_B,n_C)=(1)\pmod {J_X}.            \tag{1}
$$
令 $z=Z=\kappa p/m,\ o=V/m^2,\ f_*=1-z-o/(4z),\
 X=(1+z)f_*-z-o$。在 $J_X+(n_C)$ 上 $n_B,X$ 各为普通单位；
在 $J_X+(n_B)$ 上 $n_C,X$ 各为普通单位。
在 $J_X+(X)$ 上两个真实自项均为单位且实际成比例。
(1) 的整图结论是两个头的共同单位。

## 1. 唯一实际回执

完整输入证明为 083469f4bec0c1c875f7c3ed3c916002dfea46f2。
数学源 ce9a05e6d94c62a66b06dff0364a3818b1810f6f，
同 PID 入口 5558bfe4c199f4f1e541408277af773cba029517，
原 JSON e40a877edae49660598c124fae687725b951a010（1564 B），
外监护 6e8d2c64f70b830a8319f0a58522f8f21c8ea96f，
workflow 72ba395788ca0dd8bc6c25ab9f8469d8ae9a3199。
唯一 run 46763842963 / job 143059172858 / attempt 1，
helper 540d815d57e0327912fcc33159ee1a78692c6041；
实际 main pull 22:54:23.756640 至 22:54:24.953312 UTC，
读 main fa2c6b6cc5b6979faffb9bf1d0d9bfdb63d5acb4。
根与题 README 分别为 7995ed481ede27c17bd5bc67b80604612403a328、
5fbd905291dd044c88d35bd9c07ac0e586ff795a，均未变。
22:54:24.988662 至 22:54:25.055740 UTC 为唯一数学进程；
实际 wall 0.06709799500001168 秒、exit 0、RSS 19196 KiB，
stdout 999 B、stderr 0。原 JSON 一次写入关闭，六件输入身份匹配。

四阶段检查累计为 46、151、184、186。固定八个正分子依次为
$G_{P_2},P_0^\#,P_1^\#,N_0^\#,N_1^\#,E_0^\#,E_1^\#,W_X$；
其实际一元次数为 $10,12,16,9,13,7,6,7$，支持积次数 44。
最终完整八父首一 gcd 次数 0，余式次数 $-1$，目标支持指数 0。
终端为 MEMBER_FULL_EIGHT_ORDINARY_PARENT_DAG。临时证书 39583 B，
SHA256 1dee9d1067a7404fae32de291d603f4f296a96002fe76bd82a3168c79fc58374；
只保留 runner 临时证明标识与小回执，未下载、重构或回放证书。

## 2. 八个 QQ[z] 父返回整个真实双自项面

在 $J_{NN}=J_X+(n_B,n_C)$，令 $B=B_{\rm raw}/m,\
C=C_{\rm raw}/m,\ f_a=F/m,\ U=u/m,\ W=v/m$。
原二次型直接给
$$
 n_i=\tfrac12m a_i(1-2a_i)(B_i-f_a)+\tfrac14 a_i^2g_{ii},
 \quad (a_B,a_C)=(b,c),\quad (B_B,B_C)=(B,C).                 \tag{2}
$$
实际 $g_{BB},g_{CC}$ 为原自配对零；独立 Gram 呈示中保各自原自项费。
旧普通两半质量证明 3befb7e4ebbba156ca22147c1138b3a63b82a515
给 $1-2b,1-2c$ 的原逆。故两差 $\varepsilon_i=B_i-f_a$
由 (2) 在 $J_{NN}$ 普通支付。
$x_e=bU\varepsilon_B+cW\varepsilon_C,\
y_e=bU^2\varepsilon_B+cW^2\varepsilon_C,\
m_e=b\varepsilon_B+c\varepsilon_C$ 使实际 $E_0,N_0,P_0,\Xi,N_2$
各自保留输入稿 (1)–(4) 的全原乘子。

具体输入稿先付 $A=1+5z$，定义
$o_*=4z(1-z-z^2)/A,\ f^\circ=z(5-4z)/A$；
由原 $\pi T=2z^2(f_a-1)+r_T$、$\pi q+2(f_a-1)(\sigma-S_2)=r_\pi$，
再用原 $P_0$ 得输入稿 (4)。
$z=1$ 处 $2o_*(1-2o_*)=-28/9$ 给此双自项面上的 $q=1-z$ 逆。
随后原 $\pi_*,\sigma_*,T_*,D_*,E_*,l_*$ 完整依输入稿 (5)，
由同一首一 $U^2-\sigma_*U+\pi_*$、$W=\sigma_*-U$ 保留整个有序权环。
交换两实际评价时，每对真实 $P,N,E$ 的常/一次系数准确为
$(U R_C-WR_B)/(U-W)$ 与 $(R_B-R_C)/(U-W)$。
实际 $U-W$ 是原支付头；正规形的六个父保两实际有序源，不取单根。
原 $G_{P_2}$ 的费用为 $2c_P-2q_{\rm odd}+2o\,m_e$ 加恢复差。
$W_X$ 由整五阶 $\operatorname{tr}D^2$ 得到，
含 $-2z$ 的对角平方及全部五 mean。

按实测顺序十支持
$z,A,1-z,o_*,1-f^\circ,\pi_*,D_*,E_*,T_*,4E_*/D_*-2n_*+1$；
末项由真 $(2b-1)(2c-1)$ 支付，$D_*,E_*,T_*$
来自真 $(U-W)^2,bc(U-W)^2,bc\ell/m$。
每一函数分母按此前支持正除，保 $v=v_0B,\ BC=S_{\rm prev}^k$ 的整个普通证，
八个原行的分母再按完整支持正除。故若原有理行是 $r_i$，正分子为
$p_i=d_i r_i$，其已付 $d_i$ 在原物理图无新逆。前缀 extended gcd 逐一
核实际 Bézout 系数、正除商、前缀对所有原父的乘回；
最终首一 $g=1$，全部原 $p_i$ 的整除也逐行核。实际最后边为
$$
 1=S^0=\sum_{i=1}^8 h_i p_i=\sum_{i=1}^8 h_i d_i r_i
 \qquad\hbox{于 }\mathbb Q[z]\hbox{ 的八个普通正分子模型}.         \tag{3}
$$
固定算法的支持逆几何和为空。代真正 $z=Z$，给每个 $r_i$ 加回上述
(2)、原函数差、$P_0,E_0,N_0,N_2,P_2,\Xi$ 与剩余实际父，即得
$1\in J_{NN}$。物理回返来自定义好的原父链，单报 gcd 次数不足以给 (1)。

在原 $P,N,E$ 中，even 查询到实际查询的差分别含
$3\kappa(u_i-B_{i,\rm raw})w_i^2/2$，
$w_i Z_\epsilon(T_{i,\rm ev})+\kappa(m-F-\kappa p)w_i^2/2$，
$\kappa(w_i^2-2\nu w_i)$；归一乘 $m^{-3},m^{-3},m^{-2}$。
weighted 的原费为
$(\tau E_{\rm mean}-2\kappa(bw^2+cr_{\rm raw}^2-2\nu^2))/(2m^2)+2e_0$。
$D,d,F$ 从同一张 Gram/trace 与两真实查询重算；
有限差保 $N_{\Delta D}(Y+\Delta Y)$、完整三次与
$\Delta D\Delta d,(\Delta d)^2,\Delta F\Delta d$。
原 $q_{\rm odd}$ 的平方及交乘按 4224 的 $w,r_{\rm raw},q_{\rm raw},\nu$
一次恢复付回，仅 $\delta_{\rm raw}^2=\mathcal D/\kappa$ 降回平方父。
$\Psi_o\delta_\sharp$、固定 $K_A$、实际 $m,\gamma,\kappa$、
首一忠实 $\lambda^2-\kappa_\sharp/\kappa$ 与原 P16/N11、五 mean、
十五 Gram、BC 和两 second-Gram 全部保留。由 (3) 的实际父收集全部
$n_B,n_C$ 系数即得 (1) 的全图共同单位见证。

## 3. 每个单自项面和 X 零面的准确普通结论

置 $\varepsilon_f=f_a-f_*=
-e_\lambda/(2pm^2z)-\xi L_2/(2p(u-v)z)$、$e_0=E_0/(2m^2)$。
原 $E_0$ 和两节点一矩 $bU+cW=1-z$ 给
$$
 X=bU(B-f_a)+cW(C-f_a)-(1+z)\varepsilon_f+e_0 .
 \tag{4}
$$
令 $\Lambda_B=m(1-2b)/(2U)$，$\Lambda_C=m(1-2c)/(2W)$；
两者在同一 $J_X$ 上是原普通单位。用 (2) 逐项代入 (4) 给准确原式
$$
 X-\Lambda_B^{-1} n_B-\Lambda_C^{-1} n_C
 =-(1+z)\varepsilon_f+e_0
   -\Lambda_B^{-1} b^2g_{BB}/4-\Lambda_C^{-1}c^2g_{CC}/4 .
 \tag{5}
$$
因此 $(X,n_C)=(n_B,n_C)=(1)$ 及
$(X,n_B)=(n_B,n_C)=(1)$ 模 $J_X$，
每条普通逆见证由 (1) 的原系数与 (5) 直接相加得到。
例如写 $1=j+a_Bn_B+a_Cn_C,\ j\in J_X$，再由
$n_B=\Lambda_B X-(\Lambda_B/\Lambda_C)n_C-\Lambda_B e_X$，
其中 $e_X$ 就是 (5) 右边，得到 $X$ 在 $J_X+(n_C)$ 中的实际逆
$a_B\Lambda_B$，所有余项的原父均已指定。
对称地 $a_C\Lambda_C$ 给 $J_X+(n_B)$ 上 $X$ 的逆。
在 $J_X+(X)$ 中两自项按
$n_B=-(\Lambda_B/\Lambda_C)n_C$ 成比例，(1) 随即各给单项逆。
本结论未给 $q=1-z$ 在整单自项面或整个 $J_X$ 的单位；
单自项上已知 $X$ 单位后，原 $D(qX)$ 等于该面 $D(q)$。
交换 B,C 仅将原 $\mathcal D$ 乘已付 $(u/v)^2$，$\Xi$ 对称。
一般 Hilbert ISP 和其它未付物理范围继续保持开放。
