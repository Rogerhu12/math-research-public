# R150：整 Xi 单半质量的完整八条真实低源、双变量普通成员目标与唯一执行输入

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：静态输入证明。本稿写成时没有数学执行、import、AST、pilot或成员回执。

## 1. 准确原面及有序原坐标

只在一般 rank H5、真实 $3A+B+C$ 的原图
$$
 J_C=I+(\mathcal D,\Xi,2c-1),\qquad \mathcal D=\kappa\delta_{\rm raw}^2
$$
工作。原 $\mathcal D$ 用平方，所有一次 odd 余源保留。
直接父证明为 4266（50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f）、
4269（09459053b7a9176420d1ded73afd159bcf72b6c9）、
整半质量偏导（f12d68ba5efe037dac72e1287b527340eb2f1a50）、
整 Xi 双半排除（08ce48bc376953a7215bf4bece05abe9ec3e4b73）及单半三节点单位
（cdcfe4b1620cb53d467562d0867700f9c5c26a02）。
本次不取 $M_B=M_C=0$，不调用其三均值 S32 成员，也不迁旧 $p=0$ 或 $m=0$ 的单位。

采用原 $m$ 归一 $U=u/m,\ W=v/m,\ k=2-W,\ Z=\kappa p/m,\ \omega=V/m^2$。
$k$ 为纯权参数，与物理固定核 $K_A$ 的真实曲率头名称分开。
本输入仅有两个自变量 $U,k$。先在 $\mathbb Q(U,k)$ 形成实际函数，再把每行
正分子、分母严格映回 $\mathbb Q[U,k]$；任何未付参数的倒数不得进入最终普通身份。
沿单半三单位的原 $P_0$，有
$$
 b_0=\frac{k^2(k-3)}{2U^2(U-3)},\qquad
 b-b_0=\frac{2\mathfrak p}{U^2(U-3)},\qquad \mathfrak p=P_0/m^3 .
$$
$c=1/2,\ a_0=1-b_0-c$；
$W=2-k,\ \sigma=U+W,\ \pi=UW,\ \Delta=U-W,\ Q=\sigma-2=U-k$。
以下除明确 actual 减 rec 的差式外均以恢复的 $b_0$ 表示 $b$。
$$
 Z_0=1-bU-cW,\quad \omega_0=1-(bU^2+cW^2)/2,\quad
 f=1-Z_0-\omega_0/(4Z_0).
$$
实际 $b$ 减 $b_0$ 若为 $\epsilon_b$，则
$a-a_0=-\epsilon_b,\ Z-Z_0=-U\epsilon_b,\ \omega-\omega_0=-U^2\epsilon_b/2$。
外层质量与 $m,V$ 如另立为独立变量，先把原质量、$m,V$ 定义差加入这些式子。
全程计算的是上述实际 $Z$ 的恢复像，不另付无来源的 $Z^\sharp$。

两个单位分解字面为
$$
 2U(U-3)Z_0=k(U-k)(U+k-3),\quad
 4(U-3)\omega_0=kO,\quad O=(4-k)U-k^2+6k-12,
$$
$$
 (2b-1)U^2(U-3)=-(U-k)D_b,\qquad D_b=U^2+Uk+k^2-3(U+k).
 \tag{1}
$$
原 $\pi,Z,\omega,b,c,\Delta$ 均已付，且 $U-3,k,k-3$ 由上述三坐标面排除。
所以 $Z_0,\omega_0$ 由实际父值付，(1)随后支付 $Q=U-k,\Delta-1=U+k-3,O$；
$D_b$ 的普通逆来自本半面 $2b-1$ 的双半排除及其 actual-minus-rec 差。
这里只在已经声明的整个 $J_C$ 上付这些单位。

## 2. 全部原八行

省写恢复像 $Z_0,\omega_0$ 的下标。按以下固定顺序用真实低源形成
$$
 X=2f-Z-\omega,\quad H_f=\{QX+2(f-Z)\omega\}/\pi,\quad
 A_w=\pi+2\sigma-\sigma^2-2\omega,
$$
$$
 R_Q=2\{H_f+a\omega-(1+Z)(f-Z/2)\},\quad
 R_A=6Z^2-2\omega(f+Z-H_f),\quad T=R_Q/Q,\quad l=T/(bc),\quad M=H_f+T.
$$
然后
$$
 B=(X-WM)/(b\Delta),\quad C=(UM-X)/(c\Delta),\quad
 h=B-aU-cl,\quad j=C-aW-bl,\quad d_2=2f-a-M,\quad S=2(f-M-aZ+T).
$$
$T$ 是实际 $bc\ell/m$ 的恢复像。第一条完整新源为 $A_wT-R_A$。
其余七条取同一原模型的 $P_B,P_C,N_B,N_C,E_B,E_C,\frac12E_\Sigma$，
其中 $E_\Sigma=\operatorname{tr}D^2-4\tau(d^2)+8f^2$。
节点记号 $B,C$ 在上式是 $D1$ 的分量，实际查询分别为
$g_B=(U,0,h;0;l)$、$g_C=(W,0,j;l;0)$。

完整五阶 even 矩阵在 $(e_A,\epsilon,\eta,e_B,e_C)$ 顺序取
$$
 D=\begin{pmatrix}
 Z&0&0&bU&cW\\ 0&-2Z&0&0&0\\
 aZ+S&0&Z&bh&cj\\ aU+h&0&U&0&cl\\ aW+j&0&W&bl&0
 \end{pmatrix}.
$$
$\eta=\epsilon^2/\kappa$ 且 $\tau\eta=1$，原物理 $\kappa$ 未置1。
真实 $d=D1=(1,0,d_2;B;C)$，$f=\tau(d)/2$ 从同一矩阵重算并核验。
在查询对的 $\epsilon$ 一次坐标为零时，函数积的 $\eta$ 坐标是
$X_A Y_\eta+X_\eta Y_A$。程序先逐次核两个操作数确为 even。
其完整 $P,N,E_i$ 为
$$
\begin{aligned}
 P(Y)&=\tau(Y^3)/2-\tfrac32\tau Y\,\tau(Y^2)+(\tau Y)^3,\\
 N(Y)&=\tau((d-f)Y^2)/2-\tau Y\,\tau(dY)+f(\tau Y)^2+\tau(YDY)/4,\\
 E_i&=\tau(g_i^2)-2(Dd)_i-2d_i^2+4fd_i .
\end{aligned}
$$
全八行形成后再分别检验 4266(23)–(25) 的两组三条节点短式及
(32)的完整 weighted mean。$\operatorname{tr}D^2$ 包含 $\epsilon$ 对角的
$4Z^2$；$a\omega$、$lq$ 和实际 $D1$ 的变化均保留。
机器还核 $P_0$、$M$、$X$ 及原低 $N_0$ 的真实矩恢复；
它不重新执行所有已刊物理父证书。

## 3. 原物理回返及全部一次费用

令 $e=E_0/(2m^2),\ n=N_0/m^3,\ \xi=\Xi/m^2,\ c_P=(\kappa P_2/3+aP_0-N_0)/m^3$。
4266(3)(5)(6)(9)(10)(14)给 actual 的精确式
$$
\begin{gathered}
 f_{\rm act}-(1-Z-\omega/(4Z))
 =-e_\lambda/(2pm^2Z)-\xi L_2/(2p(u-v)Z),\\
 X_{\rm act}=2f_{\rm act}-Z-\omega-e,\quad
 M_{\rm act}=H_{f,\rm act}+T_{\rm act}-(Qe+2n)/\pi,\\
 QT_{\rm act}=R_{Q,\rm act}+2\xi-2(Qe+2n)/\pi,\\
 A_{w,\rm act}T_{\rm act}=R_{A,\rm act}+2c_P-2q_{\rm odd}-2\omega(Qe+2n)/\pi .
\end{gathered}
$$
$e_\lambda=N_2-B_0(T_2)-\chi_oq_{\rm raw}-R_{11}$；
$q_{\rm odd}$ 是 4266(3)完整的
$\kappa\{b(u-m)w^2/2+c(v-m)r_{\rm raw}^2/2-\nu(buw+cvr_{\rm raw})+m\nu^2\}/m^3$。
这些原 odd 来自4224的实际一次恢复。例如
$w=w_o\delta_{\rm raw}+uR_k$，$r_{\rm raw}=r_o\delta_{\rm raw}+vR_k$，
$\kappa q_{\rm raw}=q_o\delta_{\rm raw}+R_\eta+zR_k$，
$\nu=n_o\delta_{\rm raw}+R_\eta+mR_k$。
每次平方保 $2\delta_{\rm raw}$ 乘原误差及原误差平方，
只将 $\delta_{\rm raw}^2$ 按 $\mathcal D/\kappa$ 支付。
原 $N_4$ 等未消费源及 $\Psi_o\delta_s$ 的一次约束全部保留。

以§1的 $\epsilon_b$ 和上述低源，依 $Z,\omega,f,X,H_f,R_Q,T,l,M,B,C,h,j,d_2,S$ 的
顺序作实际差。每步用 $ab-a'b'=(a-a')b+a'(b-b')$，
$y^{-1}-(y')^{-1}=-(y-y')/(yy')$。
例如 $T_{\rm act}-T=(2\xi-2(Qe+2n)/\pi+R_{Q,\rm act}-R_Q)/Q$；
$B,C$ 由同一个 $X,M$ 线性恢复，另加 $b_{\rm act}-b$ 对 $b^{-1}$ 的差。
每次评价逆先由 $1-e_y y_{\rm act}=\eta_y$ 及
$1-e_y y_{\rm rec}=\eta_y+e_y(y_{\rm act}-y_{\rm rec})$ 支付。
据此第一行 $A_wT-R_A$ 用原 $P_2,N_0,P_0,E_0,\Xi,N_2$ 等上述源普通返回。
这一步也给 $T$ 分子作为支持的真实先后顺序。

两节点回实际 primitive 查询时，4266(28)逐项给
$$
 P_i-P(g_{i,\rm ev})=3\kappa(u_i-B_{i,\rm raw})w_i^2/2,\quad
 N_i-N(g_{i,\rm ev})=w_i Z_\epsilon(g_{i,\rm ev})+b_\epsilon w_i^2/2,
$$
$$
 E_i-m^2 E_{i,\rm ev}=\kappa(w_i^2-2\nu w_i).
$$
其中 $u_i=u,v$ 且 $w_i=w,r_{\rm raw}$；$Z_\epsilon$ 的每个系数是原 odd 线性式，
$b_\epsilon=\kappa(m-F-z)$。原 $P,N$ 按各自 $m^{-3}$ 规范、mean 按 $m^{-2}$。
weighted 行准确使用 4266(33)
$\{\tau E-2\kappa(bw^2+cr_{\rm raw}^2-2\nu^2)\}/(2m^2)+2e$。
此模型 $e=0$，实际与模型的差仍带该 $2e$。

改变 $D$、查询和迹后，用实际三次有限 Taylor 及
$$
 N_{D+\Delta D}(Y+\Delta Y)-N_D(Y)
 =B_{N,D}(Y,\Delta Y)+N_D(\Delta Y)+N_{\Delta D}(Y+\Delta Y)
$$
并逐项加 $\Delta\tau$。$d=D1,\ F=\tau(d)/2$ 随动；
$\Delta D=\Delta G H_\tau+G\Delta H_\tau+\Delta G\Delta H_\tau$。
对于 weighted，原迹相同的一步完整差为
$2\operatorname{tr}(D\Delta D)+\operatorname{tr}(\Delta D^2)
-8\tau(d\Delta d)-4\tau((\Delta d)^2)+16f\Delta f+8(\Delta f)^2$，
改变迹时再加 $\Delta\tau((d+\Delta d)^2)$ 相应系数项。
simple mean 同时保 $\Delta D\Delta d,(\Delta d)^2,\Delta f\Delta d$。
所有查询都来自同一固定 $K_A$ 与原五列；
本次仅用这些必要低源，未删除实际 first/second-Gram、$BC$、germ、全五 mean、
实际幅度或全 $P_{16}/N_{11}$。原 $m,\gamma,\kappa$、
$J_\lambda=\operatorname{diag}(1,\lambda,\lambda^2,1,1)$ 与
$\lambda^2=\kappa_\sharp/\kappa$ 的忠实物理二次层沿4269(35)–(39)保留。

## 4. 唯一的双变量支持及正清

固定环 $R=\mathbb Q[U,k]$，采用全局次数逆字典序 dp。
前十个支持因子是
$$
 U,\ 2-k,\ U+k-2,\ U-3,\ k,\ k-3,\ U-k,\ U+k-3,\ D_b,\ O .
$$
它们分别由原 $U,W,\Delta$、三坐标面排除和(1)付款。
令前十项积为 $S_b$。将 $T=T_n/T_d$ 在原有理函数域中取分子／分母
（有理常数比例可变且不影响证明）；先检验 $T_d$ 的全部不可约非常数因子
都整除 $S_b$，具体正乘见下式。然后 $T_d$ 和原 $T_{\rm act}=bc\ell/m$
的见证与§3的差支付 $T_n$。第十一因子才取 $T_n$：
$$
 S=S_bT_n .
$$
令 $1-e_i s_i=\eta_i$ 为这些普通见证，则取
$e_S=\prod_i e_i,\ \eta_S=\sum_i\eta_i\prod_{j<i}e_js_j$，
有 $1-e_SS=\eta_S\in J_C$。不倒任何 Groebner 头、norm、额外位置参数或
未支付的有理函数。在外层若 $c$ 与 $1/2$ 仍独立，先加入实际 $(2c-1)$
乘法差；所有 $m,V$ 定义按原规范运输，而非给无来源的新自由参数。

八条有理行记 $F_i=n_i/d_i$。程序对每行检查
$n_i=d_iF_i$，将 $n_i,d_i$ 从参数域映到 $R$，再反映到原参数域核对；
$T_d$ 及全部支持同样双向检查。对于多项式 $n\ne0$，以给定支持 $S$ 反复取
$g=\gcd(n_{\rm work},S)$ 的非常数部分，短除当前 $n_{\rm work}$。
每步核 $n_{\rm next}g=n_{\rm work}$ 和 $(S/g)g=S$。
于是得到有限整数 $e$ 及多项式 $n',g_*,h_*$ 的完整普通身份
$$
 n=n'g_*,\quad g_*h_*=S^e,\quad \deg\gcd(n',S)=0.
 \tag{2}
$$
$n=0$ 不除任何因子，固定 $n'=0,g_*=h_*=1,e=0$。
对 $T_d$ 只用基支持 $S_b$，其 $n'$ 必须是非零有理常数；
对八个 $d_i$ 用 $S$，各自也须得到非零常数。
对八个 $n_i$ 则保全部余下 $n'_i$，包括零行，及八组(2)。
所以所做去因子仅涉及同一原图的已付单位。

## 5. 预定的QQ成员算法

固定 $I'=(n'_1,\ldots,n'_8)\subset R$。先对全部非零行取最大公因子。
若全零则此八源在 $R[S^{-1}]$ 内不能给1。
若存在非常数公共因子 $g$，验证 $g\mid n'_i$ 和 $\deg\gcd(g,S)=0$。
$g$ 的每个非常数不可约因子都不整除 $S$，故这个分支也证明
**本组八源**在 $R[S^{-1}]$ 里不能给1。二者都不推出原物理解存在。

否则公共因子为单位。二元多项式环是维数二的 UFD，每个高一素理想由不可约
多项式生成；非零 $I'$ 如有正维分量，必有一个不可约多项式整除全部原行。
因此 $R/I'$ 只能为零环或是有限维 Artin 环。保持所有幂零。
固定调用一次 $G=\operatorname{liftstd}(I',L)$，成非零标准基，再检查
$$
 [G]=[n'_{\rm active}]L,\qquad \operatorname{NF}_G(n'_i)=0 .
$$
八个初始行形成、分子分母以及 active 行编号全存。全部 $G$ 的 S 对按首单项式
的 lcm（代码等价用 gcd 形成两个乘子）检查零正规形。除法和标准单项都在
$\mathbb Q[U,k]$，没有把 $U$ 或 $k$ 变成系数域的单位。

若 $\operatorname{NF}_G(1)=0$，定义 $d=0$、目标为 $1=S^0$。
否则要求 $\dim R/I'=0$，取 $d=\dim_\mathbb Q R/I'$，
用 vdim 和完整 kbase 的长度核对。唯一目标为 $S^d$；
它在 $I'$ 中当且仅当 $R[S^{-1}]/I'R[S^{-1}]=0$，
因为有限 $d$ 维空间的幂零乘法指数至多 $d$。
$d$ 是预先指定的规则，不按中途观察的素因子、秩、资源或某次较小幂决定重跑。

从输入 $1$ 的除法开始，之后做恰好 $d$ 次 $\operatorname{NF}_G(Sr_{i-1})$。
每步检查实际带余身份 $Y_i=r_i+[G]q_i$，
其中 $Y_0=1,\ Y_i=Sr_{i-1}$；并核全局 division 的单位修正为1、
$r_i=\operatorname{NF}_G(r_i)$。若已出现零余数，仍登记后面每条真实零边。
将 $q_i$ 乘 $L$ 回到原八个 $n'_i$ 的乘子。
记 $E=\max e_i$，由(2)
$$
 S^E n'_i=\{S^{E-e_i}h_i\}n_i .
$$
程序对每一步在 $R$ 内检查完整八原分子等式
$$
 S^E(Y_j-r_j)=\sum_i a_{ji}n_i .
$$
临时证书保存所有 $a_{ji}$ 及 $a_{ji}d_i$，
后者是每条边对完整有理原父 $F_i$ 的多项式乘子。
由有限递推，对任何 $d$ 均有
$$
 S^E(S^d-r_d)=
 \sum_i\left(\sum_{j=0}^d S^{d-j}a_{ji}d_i\right)F_i .
 \tag{3}
$$
这是从全初始原行到末端的原父有向无环图。
若 $r_d=0$，式(3)给 $S^{E+d}\in J_C$；
由于 $U=u/m,k=(2m-v)/m$，任一实际边多项式 $A(U,k)$ 均可用
$m^{\deg A}$ 正清。完整DAG的总度可从已存每条非零 $a_{ji}d_i$ 的度
加 $(d-j)\deg S$ 取最大，再与 $(E+d)\deg S$ 取最大。
这给一个确定有限的正清幂；这里不提前报一个尚未返回的数。
每条旧父费用按§3及已刊原式复合，再用旧 $m$ 的有限几何和撤正清。
最后以 $N=E+d$ 用
$$
 1=e_S^NS^N+\eta_S\sum_{j=0}^{N-1}(e_SS)^j
 \tag{4}
$$
才得该原图的普通1。$N=0$ 时取空和，此时已经有普通1。
若 $r_d\ne0$，(3)和标准基正规形只证明这个完整八源输入在规定支持下非成员；
原高 $P/N$、两条 second-Gram 及其它独立原约束仍可能排除该物理图。

## 6. 不可变文件、唯一预算及终端

推荐的相对文件名为

- 2026-12-01-unit311-single-half-C-eight-ordinary-8542.sing，
  blob 840085da76ff66a7a4b10bd69c349259cb462bdc，14136B/355换行，
  SHA256 ba68694d76f137420f730bff7e0d0c595078223dcace2336d424cfba8bd13e62；
- 2026-12-01-unit311-single-half-C-eight-entry-8542.py，
  blob 127e009300f22fb12ad8bff403beff49c41dce6e，4679B/88换行，
  SHA256 4a4717e5b538861097a573b2ecbc88da2e17bd75a1ce9c055f34df3fbb013eb5；
- 2026-12-01-unit311-single-half-C-eight-input-8542.json，
  blob 763e4fb998127563406d1042dabd6899777f0bc6，1654B/82换行，
  SHA256 3194f5a7cc690b6ed0339736a7015cb706c41cd8cbe1ddf006d966d0cd289d1a。

唯一实际执行只在 root 把全部不可变输入登记 main、实际 pull/read 两 README 并核 pins 后进行。
系统固定 Ubuntu 24.04 amd64 官方 universe，软件包 singular 与 singular-ui 版本
1:4.3.2-p10+ds-1.1build1。安装步骤可在内层数学时钟前，用 dpkg-query 核已装版本；
不调用 Singular 作预探。版本与接口的公开说明分别见
[Ubuntu Noble 软件包](https://packages.ubuntu.com/noble/amd64/math/singular)、
[该版本命令行手册](https://manpages.ubuntu.com/manpages/noble/man1/Singular.1.html)、
[Singular 4.3.2 手册](https://www.singular.uni-kl.de/Manual/4-3-2/)。
主要普通接口为
[liftstd](https://www.singular.uni-kl.de/Manual/latest/sing_294.htm)、
[division](https://www.singular.uni-kl.de/Manual/4-4/sing_239.htm)。
原 proof 使用各自返回的多项式身份再次核实，不依接口名称推论成员。

按原 JSON **1654个字节**一次写 STDIN，再关闭；
参数为同一 Python entry 和已核 .sing 文件路径。
entry 从首个 monotonic 时钟起设实时时限900秒、地址空间6442450944字节，
不在 exec 前重置，实际使用 JSON 的质量、行序、支持次序、pins、临时路径和哈希
形成 Singular 顶层前导。随后同 PID exec /usr/bin/Singular，
单核线程设置及随机种子140311固定。构造、全部原八源核对、去因子、
liftstd、全 S 对、全部目标边、展开数据写临时证书及该证书 SHA256/wc
均在唯一内层900秒之内。外960秒只负责监护同一进程及输出。
数学程序不得作 import 测试、AST 测试、pilot、重播已成功或未返回的旧输入；
不能因本次分支或超时决定再执行。

公开仅保源、输入、证明、实际 run/job/时间/RSS/环境/退出、返回阶段与证书 SHA；
完整证书只在 runner 的 /tmp。判断成功要求完整终端、退出、哈希、实际字节并无解释器错误。
Singular 在脚本错误时可能仍退出0，因此不能仅凭进程状态；若输出有错误、
FAILED、缺证书或缺终端，记最后已返回阶段，不冒报普通1。
本篇无数学执行、无终端结果、无新单位或排空预告。
