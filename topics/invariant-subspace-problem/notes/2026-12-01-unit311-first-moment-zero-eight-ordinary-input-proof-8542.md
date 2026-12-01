# R150：整 Xi 第一节点矩零的八真实父与固定秩至多72的普通支持幂输入

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：静态确定输入；本稿写成时未作本次数学执行、probe、import 或 AST。

本次原理想是 $J_q=I+(\mathcal D,\Xi,1-Z)$，仍限一般真实 311、
原 $m,p$ 已付的图，不给其它原面迁单位，不附加任一 $n_B,n_C,M_B,M_C$ 或半质量。
准确前件为整第一矩零纯权 72/144 稿 b6428ab4553c873e74a81ea2c606b35f8b3fcc7a，
4266 的 50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f，4269 的
09459053b7a9176420d1ded73afd159bcf72b6c9，
以及两半质量普通单位 3befb7e4ebbba156ca22147c1138b3a63b82a515。
$P$ 在本稿是 $\pi=UW$ 的坐标；中央三次另写 $P_{\rm cub}$。

## 1. 有序原数据与固定八行

令 $o=\omega,\ s=2(1-o),\ s_3=4-6o,\ \sigma=s_3/s,\ Q=\sigma-2=-2o/s$，
$f=-o/4,\ x=2f-1-o,\ h=Qx+2(f-1)o$。
$z=Z=1,\ n=b+c=-s/P,\ a=1+s/P$，$D=\sigma^2-4P,\ E=-s^2/P$。
取
$$
 T_N=(-2x/Q)P+2(h+so)/Q,\quad M_N=T_N+h,\quad
 T=T_N/P,\ M=M_N/P,\quad l=-D T_N/s^2,\quad M_2=(x^2-PM^2)/s .
$$
原 $T=bc\ell/m$；$M,M_2$ 是两个实际 simple 值一、二次加权和。
原有序 $U^2-\sigma U+P,\ W=\sigma-U$ 全保：
$$
 c=\{n\sigma U+2s\}/D,\quad b=n-c,\quad
 B=(x/s)U-M_N/s,\quad C=(x/s)W-M_N/s .
$$
因此 $bU+cW=0,\ bU^2+cW^2=s,\ bU^3+cW^3=s_3$，
$bB+cC=M,\ bUB+cWC=x,\ bB^2+cC^2=M_2$。实际两节点由此全部构造，
不选 quadratic 根、不反根的共轭 norm。
$h_B=B-aU-cl,\ h_C=C-aW-bl,\ d_2=2f-a-M,\ S=2(f-M-a+T)$。
用 $(e_A,\epsilon,\epsilon^2/\kappa,e_B,e_C)$ 中原五阶规范算子
$$
 D_{\rm full}=\begin{pmatrix}
 1&0&0&bU&cW\\0&-2&0&0&0\\
 a+S&0&1&b h_B&c h_C\\aU+h_B&0&U&0&cl\\
 aW+h_C&0&W&bl&0
 \end{pmatrix}.
$$
数学进程直接重算 $d=D_{\rm full}\mathbf1=(1,0,d_2;B;C)$，
$\tau d/2=f$，$\tau=(a,0,1;b;c)$。
真实查询 $g_B=(U,0,h_B;0;l),\ g_C=(W,0,h_C;l;0)$；
完整中央 $P_{\rm cub}$、$N_D$、simple mean $E_i$ 和
$(\operatorname{tr}D_{\rm full}^2-4\tau(d^2)+8f^2)/2$ 从此同一矩阵计算。
乘 even 元时检查两个 $\epsilon$ 坐标在首一 $U$ 环均确为零；
$\operatorname{tr}D^2$ 一直含 $(-2)^2$。

把两 simple 节点值各自取首一 $U$ 余式：对 $G=P_{\rm cub},N_D,E$ 的一对
$G_B,G_C$，其零次、一次系数分别为
$(U G_C-W G_B)/(U-W),\ (G_B-G_C)/(U-W)$。
在计算中用 $(U-W)/D$ 实现原逆。同时核 $(G_0+U G_1,G_0+W G_1)$
回到两个原节点。每个节点亦核 4266(23)–(25) 的全文闭式。
两个另列的实际原行是
$$
\begin{aligned}
 F&=(P+2\sigma-\sigma^2-2o)T_N-P\{6-2o(f+1)\}-2oh,\\
 H&=P(1-4f+4f^2)+4M_N-2Px^2/s+2M_N^2/s\\
   &\quad-(\sigma^2-4P)T_N^2/s^2-2\sigma T_N+2so .
\end{aligned}
$$
前件已给 $F=P(A_w T-R_A)$、$H=P W_X$。
数学进程对完整 $P_2$ 相容式及新的同一矩阵 weighted 分别查回此二式。
按原 JSON 的次序固定八父
$$
 F,\ P_0^\#,P_1^\#,\ N_0^\#,N_1^\#,\ E_0^\#,E_1^\#,\ H.
$$

## 2. 原理想、全部 once-odd 和分母的普通返回

$s-qU=cW(W-U)$ 付 $s$；$\sigma_{\rm act}-\sigma=(\pi q+2p_0)/s$，
$n_{\rm act}-n=\sigma_{\rm act}q/P$，$q=1-Z$。
原 $f$ 误差是 72/144 稿 §1 的
$-e_\lambda/(2pm^2Z)-\xi L_2/[2p(u-v)Z]+q-(o/4)(1/Z-1)$。
$\Xi,N_0$ 给该稿 (2) 的 $T,M$ 费用；
原 $X_{\rm act}=2f_{\rm act}-Z-o-e$，
$M_{\rm act}=H_{f,\rm act}+T_{\rm act}-(Q_{\rm act}e+2n_0)/P$。
由 $(X,M)$ 及实际 $2\times2$ moment 矩阵还原 $B,C$，
差式仍含 $q$、$p_0$、$T_{\rm act}-T$、$f_{\rm act}-f$。
$q$ 是本次新增原父，原定义中未事先把 $Z$ 替成常数而丢该父。
$F$ 的原父含
$P(2c_P-2q_{\rm odd}-2o(Q_{\rm act}e+2n_0)/P)$；
$H$ 的原父为 $P$ 倍 4266(33) 的真 weighted。

在原尺度，
$P_i-P_{\rm cub}(g_{i,\rm ev})=3\kappa(u_i-B_{i,\rm raw})w_i^2/2$，
$N_i-N_D(g_{i,\rm ev})=w_i Z_\epsilon(g_{i,\rm ev})+
\kappa(m-F_{\rm raw}-\kappa p)w_i^2/2$，
$E_i-m^2 E_{i,\rm ev}=\kappa(w_i^2-2\nu w_i)$。
原 $u_i=u,v,\ w_i=w,r_{\rm raw}$，$Z_\epsilon$ 的每项有一次原 odd。
完整 $q_{\rm odd}=\kappa\{b(u-m)w^2/2+c(v-m)r_{\rm raw}^2/2-
\nu(buw+cvr_{\rm raw})+m\nu^2\}/m^3$；
weighted 为 $(\tau E_{\rm mean}-2\kappa(bw^2+cr_{\rm raw}^2-2\nu^2))/(2m^2)+2e$。
将 4224 一次恢复 $w=w_o\delta_{\rm raw}+uR_k,\
r_{\rm raw}=r_o\delta_{\rm raw}+vR_k,\
\kappa q_{\rm raw}=q_o\delta_{\rm raw}+R_\eta+\kappa p R_k,\
\nu=n_o\delta_{\rm raw}+R_\eta+mR_k$ 逐项代入；
平方的两项交乘和误差平方全保，仅 $\delta_{\rm raw}^2=\mathcal D/\kappa$ 回付。
归一 $P,N$ 各用 $m^{-3}$，mean 用 $m^{-2}$。
若实际列/Gram/trace 另行呈示，
$D,d,F_{\rm raw}$ 必须全部重算，原 4266(29)–(31) 的有限差保
三次全部阶、$N_{\Delta D}(Y+\Delta Y)$ 和
$\Delta D\Delta d,(\Delta d)^2,\Delta F\Delta d$。
原一次 $\Psi_o\delta_\sharp$、两 second-Gram、P16/N11、五 mean、
十五 Gram、BC/self、实际 $m,\gamma,\kappa$ 及首一忠实
$\lambda^2-\kappa_\sharp/\kappa$ 仍保原范围与原倍率。
这里八父是用于普通排除的必要输入，不独立替代全物理系统。

固定八个实际单位的有理像按序为
$$
 o,\quad s,\quad 2+3o,\quad P,\quad D,\quad E,\quad T,\quad
                   4E/D-2n+1 .
$$
前三个和原单位/逆证分别见 72/144 稿 (1)、§3 的
$\omega=-2/3$ 整降头普通排除；后五个依次为实际
$UW,(U-W)^2,bc(U-W)^2,bc\ell/m,(2b-1)(2c-1)$。
最后一个用 4302 的真实两半原普通单位。
每个函数的既约分子 $u_i$ 由旧实际单位及此前已付分母支付。
引擎将分母与早先分子积反复取正次 gcd，记录
$v=v_0 g,\ g c=S_{\rm prior}^k$，并检查 $v_0\in\mathbb Q^\times$；
每次正除均原式回乘。最终 $S_0=u_1u_2u_3,\ S=\prod_{i=1}^8u_i$。
八原行原始分子 $p_i$、分母 $d_i$ 也逐项核 $p_i=d_i\cdot{\rm row}_i$，
并确认其 $d_i$ 可按同一 $S$ 正乘支付。
两环 imap 的所有分子分母、正清后的 $F,H$ 与支持均双向核验。

## 3. 真实 5 阶结式、两个有限基行和统一八父边

$\bar F=os^2F$ 为 $P$ 二次，$\bar H=o^2s^4 H$ 为 $P$ 三次槽，
各系数在 $o$ 中次数分别 $\le6,\le9$。在 $\mathbb Q[P,o]$
由零阶至三阶形式导数的 $P=0$ 求值恢复系数，逐项乘回两原式。
取五列 $\bar F,P\bar F,P^2\bar F,\bar H,P\bar H$ 的系数矩阵 $Y$，
$r=\det Y$。计算五个 Cramer 替列，确核 $Y m=r e_0$ 和
$r=c_F\bar F+c_H\bar H$，并核 $r\ne0,\ r\in\mathbb Q[o],\ \deg r\le36$。
两原始正分子 $p_1,p_8$ 分别整除 $\bar F,\bar H$，其商亦实际回乘。
$r\ne0$ 的独立人工付款是 72/144 稿 §4 的模5见证，
不是从未返回运算事后选择目标。

按 $S_0$ 只剥已付因子，如 $r=L r_0 b$，$r_0$ 首一，$L\in\mathbb Q^\times$，
且 $bc=S_0^k$，则
$$
 W r_0=(c/L)r,\qquad W=S_0^k,\quad d=\deg r_0\le36 .
$$
不去重复因子，不把 $r_0$ 换成约化根集。
若 $d=0$，已有该单位分支，第二辅助行设零。若 $d>0$，记
$\bar F=a_2P^2+a_1P+a_0$，其 $a_2=os^2(2+3o)/Q$
在纯基上可逆，因为只含前三个已付因子及有理常数。
求一元 extended gcd，验证 $u a_2+v r_0=1$；
在 $\mathbb Q[o]$ 对 $u a_1,u a_0$ 作模 $r_0$ 的完整正除，
得
$$
 \phi=P^2+\operatorname{rem}(u a_1,r_0)P+\operatorname{rem}(u a_0,r_0)
      =u\bar F+v' r_0 .
$$
$v'$ 实际求整商并回乘。得到十行到原八行的同一付款矩阵 $L_{10,8}$，
严格核
$$
 L_{10,8}(p_1,\ldots,p_8)^t
 =W(r_0,\phi,p_1,\ldots,p_8)^t .
$$
若 $d=0$，$r_0=1$，同一等式保零的第二行。
因此每次标准基或幂乘新边都用 $W$ 一次返回原八父；
不会在连续边上重复指数膨胀，更不会免费加入两个辅助基行。

## 4. 唯一固定的普通目标与终端

先对非零的十行运行一次 QQ 全局 dp 的 tracked `liftstd`；
核整个变换矩阵、全部原行正规形、所有 S 对、实际单位或零维及其全标准单项式。
$\mathbb Q[o,P]/(r_0,\phi)$ 在 $d>0$ 时有自由有理维数 $2d$，
在 $d=0$ 时为零；因此增添八原行后的真实维数必 $\le2d$。
本次目标指数固定为 $2d$，不随随后标准基维数或核验中途结果缩短。
取 $r_{-1}$ 的约定为不出现，第一边输入 $1$、余式 $t_0$；
后 $2d$ 边依次输入 $S t_{j-1}$、余式 $t_j$。
每一边核全局除法修正为1，正规余式真实，并回乘
$$
 W(1-t_0)=\sum_i v_{0i}p_i,\qquad
 W(S t_{j-1}-t_j)=\sum_i v_{ji}p_i .
$$
零输入仍输出并核其全部八个零边。此前的 $d_i$ 一并乘回原有理父。
若 $t_{2d}=0$，则各边以相应 $S$ 的非负幂相加，得
$W S^{2d}=\sum_i\beta_i p_i$。
由于 $W,S$ 的每个真实原支持均已付，使用各自普通见证与
$1-(uS)^j=(1-uS)\sum_{l=0}^{j-1}(uS)^l$
才可给 $J_q=(1)$。若余式非零，由有限维 $\le2d$，
$S$ 在此有限代数中非幂零；正剥及两个辅助行在 $S$ 局部化后与原八父同一。
故这些源仍有未排的支持，不能据此断整物理图非空。
两分支都只允许预先登记的一个实际进程、原输入一次写 stdin 后关闭，
内 900 秒/6 GiB、外 960 秒。展开证书仅在 runner /tmp。
完整高 P/N 与其它原源继续保留。

## 5. 不可变输入

- 2026-12-01-unit311-first-moment-zero-eight-ordinary-8542.sing，
  df4fb0bbe475660b3e2f74b1ffc09383cc683182，16856 B / 387 换行，
  SHA256 48df2fb4ffb2ae7e51e7614ef35cb7c92c3ce8b02ede03b79c76b0bbfba6a2b5。
- 2026-12-01-unit311-first-moment-zero-eight-entry-8542.py，
  2eeacddb85821df7bbb893c6e0924d57ff1f54ef，4557 B / 85 换行，
  SHA256 663fb22109341bef7b0f4f29bb169e0603fa2f666adfa1395eeb04122cce166d。
- 2026-12-01-unit311-first-moment-zero-eight-input-8542.json，
  5daaf2325f00e763a36c7a05c4eb95dc45017321，1564 B / 72 换行，
  SHA256 2c4e2c411af6321c24640e97b431320e8b591fee7f7ea050dee1cabf9f35fd9c。

后端固定 Ubuntu Noble amd64 的 `singular`/`singular-ui`
`1:4.3.2-p10+ds-1.1build1`；数学计时始于同 PID entry 的首个单调时钟。
登记前没有数学执行、import、AST、pilot 或任何冻结尾重播。
部署只由 root 在实际拉取并读两 README、核全部不可变 pins 后触发。
