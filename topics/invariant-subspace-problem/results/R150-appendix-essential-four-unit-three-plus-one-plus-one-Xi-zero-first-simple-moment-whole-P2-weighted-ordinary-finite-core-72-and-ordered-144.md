# R150：整 Xi 面的第一节点矩为零时，P2 与完整 weighted mean 给纯权的有限有理代数

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：纯手普通恒等与模素数非零见证。

在一般 rank H5、真实 $3A+B+C$ 且已付原 $m,p$ 与物理支持的
$J_q=I+(\mathcal D,\Xi,1-Z)$ 工作，$Z=\kappa p/m$、$\mathcal D=\kappa\delta_{\rm raw}^2$。
$1-Z=bU+cW$ 为两实际 simple 节点第一矩，$U=u/m,\ W=v/m$。
本篇没有附加 $n_B=0$、$n_C=0$、任何单半质量、单个 second-Gram 或高 P/N 头。
证明在此整面上 $2+3\omega$ 为普通单位，
$\omega=V/m^2$ 满足次数 $\le36$ 的非零有理多项式，
$\pi=UW$ 满足以本图已付头首一的二次。
由此 $(\omega,\pi)$ 的实际纯权代数维数 $\le72$，保有序 $U$ 后 $\le144$。
$Z=1$ 指该原图内的闭面，结论不及其它未支付的 $p=0$ 或 $m=0$ 面。

直接父为 4266（50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f）的实际低源、
完整节点和五 mean、4269（09459053b7a9176420d1ded73afd159bcf72b6c9）的原物理尺度与 once-odd。
本文给普通正乘，未执行新的数学程序。

## 1. 整第一矩零面的两个纯坐标

令 $o=\omega,\ s=2(1-o),\ t=4-6o,\ q=1-Z$，
$p_0=P_0/m^3,\ e=E_0/(2m^2),\ n_0=N_0/m^3,\ \xi=\Xi/m^2$。
实际 $s-qU=cW(W-U)$ 为原单位，所以 $s$ 在 $J_q$ 有普通逆；
原 $s_3=bU^3+cW^3=\sigma s-\pi q=t+2p_0$ 给
$$
 \sigma-\sigma_0=(\pi q+2p_0)/s,\qquad
 \sigma_0=t/s,\qquad Q_0=\sigma_0-2=-2o/s .
 \tag{1}
$$
原 $o$ 已付，故 $Q_0$ 为实际单位，其逆误差取自 (1)；不迁其它子面的 $Q$ 单头。
$P=\pi$ 在下文是实际参数，不指中央三次。记
$$
 f=-o/4,\quad x=2f-1-o=-1-3o/2,\quad
 n=-s/P,\quad a=1+s/P,\quad h=Q_0x+2(f-1)o .
$$
其中 $n$ 代表 $b+c$ 的恢复像。实际 $n_{\rm act}-n=\sigma q/P$。
$F/m$ 与 $f$ 的差依 4266(14) 为
$$
 -e_\lambda/(2pm^2Z)-\xi L_2/[2p(u-v)Z]+q-(o/4)(1/Z-1).
$$
$e_\lambda$ 中保 $N_2,B_0(T_2),\chi_o q_{\rm raw},R_{11}$，所有原一次和平方费用照列。

原 simple 值记 $B,C$，$M=bB+cC,\ X=bUB+cWC$，
$T=bc\ell/m,\ l=\ell/m$。先取原 $X=2F/m-Z-o-e$，故其恢复像为 $x$。
4266(6)(9) 的原 $N_0,\Xi$ 在此整面解出
$$
 t_0=-2x/Q_0,\qquad t_1=2(h+so)/Q_0,\quad
 T_N=t_0P+t_1,\qquad M_N=T_N+h,\qquad T_*=T_N/P,\quad M_*=M_N/P .
 \tag{2}
$$
因为 $H_f=h/P,\ R_Q=2\{h/P+a o-2(f-1/2)\}
=-2x+2(h+so)/P$，而 $QT=R_Q+E_Q$，
$M=H_f+T-(Qe+2n_0)/P$。
明确的原误差是 $E_Q=2\xi-2(Qe+2n_0)/P$。
以 (1) 和 $F/m-f,n_{\rm act}-n$ 逐次代入原 $H_f,R_Q$，
则 $Q_0(T-T_*)=(Q_0-Q)T+(R_{Q,\rm act}-R_Q)+E_Q$；
$M-M_*=(H_{f,\rm act}-h/P)+(T-T_*)-(Qe+2n_0)/P$。
每项均有完整普通父。

两个实际节点值由仿射式 $B=kU+r,\ C=kW+r$ 表示，在恢复模型中
$$
 k=x/s,\qquad r=M_*/n=-M_N/s,\qquad
 M_{2,*}=bB^2+cC^2=(x^2-P M_*^2)/s .
$$
付款只用 $s,\pi$ 的旧逆和 $U-W$。
在原环中 $k=(B-C)/(U-W), X=ks+rq,\ M=kq+r(b+c)$；
这些字面恒等给 $k-x/s,\ r+M_N/s$ 的原 $q$、$X-x$、$M-M_*$ 费用。
特别 $M_2$ 不等于随意指定的两个独立二次数据。

## 2. 原 P2 二次与完整加权三次

置 $A_0=2\sigma_0-\sigma_0^2-2o$。定义两个关于 $P$ 的多项式
$$
\begin{aligned}
 F&=(P+A_0)T_N-P\{6-2o(f+1)\}-2o h,\\
 H&=P(1-4f+4f^2)+4M_N-2P x^2/s+2M_N^2/s\\
  &\qquad-(\sigma_0^2-4P)T_N^2/s^2-2\sigma_0 T_N+2so .
\end{aligned} \tag{3}
$$
$F=P(A_wT_*-R_A)$，因 $A_w=P+A_0,\ R_A=6-2o(f+1-h/P)$。
4266(9)(10) 的真实 $A_{w,\rm act}T-R_{A,\rm act}
=2c_P-2q_{\rm odd}-2o(Qe+2n_0)/P$，
$c_P=(\kappa P_2/3+a_{\rm act}P_0-N_0)/m^3$。
所以 (3) 的 $F$ 有原 $P_2,P_0,N_0,E_0,N_2,\Xi,q$、
真实 $q_{\rm odd}$ 及 (1)(2) 的全部父费用。
这里 $\deg_P F\le2$，二次系数是 $t_0=(2+3o)/Q_0$。

原 $E=(b+c)s-q^2$ 的恢复值为 $-s^2/P$，故
$$
 l_*=(\sigma_0^2-4P)T_*/E=-(\sigma_0^2-4P)T_N/s^2 .
$$
将 (1)(2) 和 $M_{2,*}$ 代入 4266(32) 的整个
$W_X=3Z^2-2Z-4f+4f^2+4M-2M_2+T(l-2\sigma)+2(a-1)o$，
正乘 $P$ 得 $H$。其真实父为
$(\tau E_{\rm mean}-2\kappa(bw^2+cr_{\rm raw}^2-2\nu^2))/(2m^2)+2e$。
原 $\epsilon$ 方向的 $-2Z$ 对角参与 $\operatorname{tr}D^2$。
$\deg_P H\le3$，未先去掉该方向及其平方。
$M_2$ 与 $T l$ 的实际差按有限乘积差归到 (1)(2)，没有固定 $D,F$ 后私换节点。

## 3. 二次降头处的有理普通排除

在 $2+3o=0$ 的整个闭面，$o=-2/3$。由上述公式
$s=10/3,\ \sigma_0=12/5,\ Q_0=2/5,\ f=1/6,\ x=0$。
为显示整常数，$h=10/9,\ T_N=-50/9,\ M_N=-40/9,\
A_0=28/75$。此时
$$
 Q_0 F=-236P/45-32/135 .
$$
因此 $P_*=-8/177$，$P-P_*$ 是 $F$ 的非零有理倍数。
用 $k=0,r=-M_N/s=4/3,\ E=-s^2/P$，并保
原 $W_X$ 而不删节点与 weighted 源。在该有理点模 7，
所有实际评价分母都非零，且
$$
 o=4,\quad s=1,\quad \sigma_0=1,\quad Q_0=6,\quad
 P_*=3,\quad n=2,\quad f=6,\quad D_{\rm wt}=3,\quad E=2,\quad
 T_*=1,\ M_*=5,\ B=C=6,\ M_{2,*}=2,\quad l_*=5 .
$$
代完整 $W_X$ 得 $5$ 模7，故特化的有理常数 $w_*=W_X(P_*)\ne0$。
普通回返先取 $W_X(P)-w_*$ 的有理幂差，提出 $P-P_*$；
其分母只含已经付款的 $P,s,Q_0$ 和非零有理数。
然后固定 $o=-2/3$ 的每一步与未固定 $o$ 的表达之差再提出 $o+2/3$，
全部旧评价逆先接原实际单位。这样 $w_*^{-1}$ 给
$1\in J_q+(2+3o)$ 的显式有限来源，故 $2+3o$ 在整个 $J_q$ 为普通单位。
没有将模7非零本身直接当作有理 Bézout 的系数。
结合 (1)，$F/t_0$ 是原整面上的首一二次，不丢降头厚度。

## 4. 真非零三次结式与有限纯权上界

以纯头 $o s^2$ 正乘 $F$ 得 $\overline F\in\mathbb Q[o,P]$，
以 $o^2 s^4$ 正乘 $H$ 得 $\overline H\in\mathbb Q[o,P]$。
$\overline F$ 的各 $P$ 系数在 $o$ 中次数 $\le6$，
$\overline H$ 的各 $P$ 系数次数 $\le9$：
$oT_N$ 在 $o$ 的次数 $\le3$，$s h$ 的次数 $\le3$，
于是 $os M_N$ 的次数 $\le4$。
(3) 中 $\sigma_0^2-4P$ 的分母为 $s^2$，正清后其余各项逐项具有所写界。
例如 $2M_N^2/s$ 正乘 $o^2s^4$ 的次数 $\le9$。
取五阶矩阵，其列为 $P^i\overline F\ (0\le i\le2)$ 及
$P^j\overline H\ (0\le j\le1)$ 的 $0,\ldots,4$ 系数。
设行列式为 $r(o)$，则 $\deg r\le3\cdot6+2\cdot9=36$。
伴随矩阵乘首基向量给实际
$r(o)=A(o,P)\overline F+B(o,P)\overline H$，普通归属在任意底环成立。

手核 $o=2$ 模5，这里的 $Q_0,s,o$ 都非零。
有 $f=2,x=1,s=3,\sigma_0=4,Q_0=2,A_0=3,h=1$，
$T_N=4P+2,\ M_N=4P+3$。由 (3) 得
$$
 F=4P^2+2,\qquad H\bmod(P^2-2)=2P .
$$
具体在此商中 $M_N^2=1-P,\ T_N^2=1+P$，
各项为 $4P,\ P+2,\ P,\ 4+P,\ 3+2P,\ 3P+4,\ 2$，
相加即 $2P$。$P^2-2$ 与 $2P$ 互素；
$F$ 在此保持二次头，故三次槽即使补零也不会有共同无穷远根。
其结果式非零，从而 $r(o)\ne0$ 于 $\mathbb Q[o]$。
这只验证一个有理多项式非零；未把特化当作物理解。

$\mathbb Q[o]/(r)$ 有理维数 $\le36$，随后施已付纯支持局部化只会删去
该 Artin 环的直因子。由 §3 的首一二次 $F/t_0$ 得关于 $P$ 的自由秩二环境，
再施实际其余源与支持后纯 $(o,P)$ 维数 $\le72$。
$U^2-\sigma_0U+P$ 为首一二次，$W=\sigma_0-U$，
再经实际条件商及支持局部化，有序纯权环境有理维数 $\le144$。
这对全部 nil 厚度的纯权代数有效；没有将 $r$ 换成无重平方自由部分，
也不从维数上界断言尚待证明的 $J_q=(1)$。

若以此有限底承接完整原输入，仍保 4266 的六个 simple 节点 P/N/mean 出发的系数、
原 weighted 和 $\mathcal C_*$、原未消耗 P16/N11、五 mean 和真实十五 Gram。
$\delta_{\rm raw}=m\lambda\delta_\sharp$、$\Psi_o\delta_\sharp$ 一次行、
BC/self、原 $m,\gamma,\kappa$ 和首一忠实
$\lambda^2-\kappa_\sharp/\kappa$ 均按真倍率返回。
原 odd 的平方用 $\mathcal D/\kappa$ 及有限乘积交项归回，
非纯位置 $A,x,y$ 和实际物理尺度不计入上述 72、144。
