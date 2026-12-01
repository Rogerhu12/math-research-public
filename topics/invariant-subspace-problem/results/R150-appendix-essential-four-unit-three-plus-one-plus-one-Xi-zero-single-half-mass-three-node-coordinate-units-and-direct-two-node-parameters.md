# R150：整 Xi 单半质量上三个真实坐标面的普通排除与直接两节点参数

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：已证明。只有纸面有理恒等式和两个小素数非零检查，数学程序执行次数为零。

## 1. 范围及主要结论

仍用一般 rank H5、真实 $3A+B+C$ 的 $J_X=I+(\kappa\delta_{\rm raw}^2,\Xi)$。
置 $J_C=J_X+(2c-1)$，在同一原尺度下令 $U=u/m,W=v/m,x=Z=\kappa p/m$。
则
$$
 \boxed{U-3,\qquad W-2,\qquad W+1\quad\text{分别为 }R/J_C\text{ 的单位}.}
 \tag{1}
$$
故整个 $c=1/2$ 的真实 $\Xi$ 面可直接采用其**两个实际有序节点** $U,W$，
由 $k=2-W$ 恢复
$$
 b=\frac{k^2(k-3)}{2U^2(U-3)},\quad
 a=\tfrac12-b,\quad x=1-bU-W/2,\quad
 \omega=1-(bU^2+W^2/2)/2 .
 \tag{2}
$$
(2)为带实际 $P_0$ 父差的普通恢复，下文给出误差。
交换 $B,C$ 得到 $b=1/2$ 面的三条对应单位。
两个 simple 支撑仍不同，所有质量与原尺度仍按一般311保留。单独半质量面尚未排空。

沿 4266，blob 50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f，
使用实际 $\sigma,\pi,f,\omega,M,T$ 及原 $P_0,E_0,N_0,P_2,N_2,\Xi$。
半质量条件迹及其原来源见 f12d68ba5efe037dac72e1287b527340eb2f1a50；
整 Xi 双半排除见 08ce48bc376953a7215bf4bece05abe9ec3e4b73。
本篇中的两个剩余节点对均未假定 $b=1/2$。

## 2. 半质量 $P_0$ 保下的整个乘积

取规范 $m=1$ 的原矩（即各阶按原 $m$ 缩放）。
对 $A3+B$ 的质量 $1/2$ 使用条件迹 $2\tau|_{A3+B}$。
在实际 $T_0/m$ 的条件一、二、三阶矩恰为
$$
 k=2(x+bU)=2-W,\quad S=2bU^2,\quad US .
$$
因此沿前述条件中心三阶矩的原展开，或直接代原 $P_0$，准确有
$$
 \boxed{4\mathfrak p=S(U-3)-k^2(k-3),\qquad \mathfrak p=P_0/m^3 .}
 \tag{3}
$$
$S$ 是原单位。若另加 $U=3$，得到 $k^2(k-3)\in J_C+(U-3)$；
$k$ 的一次值仍保。下文分别排除 $k=0$ 和 $k=3$，最后用完整乘积回返。

为固定下文两次一变量代换的原父式，设 $Q=\sigma-2$，
$A_w=\pi+2\sigma-\sigma^2-2\omega,\ X_f=2f-x-\omega$，以及
$$
 H_f=(QX_f+2(f-x)\omega)/\pi,\quad K_f=f+x-H_f,\quad
 R_Q=2\{H_f+a\omega-(1+x)(f-x/2)\},\quad R_A=6x^2-2\omega K_f .
$$
4266(5)–(15)的完整等式为
$$
\begin{gathered}
 f-(1-x-\omega/(4x))=-e_\lambda/(2pm^2x)-\xi L_2/(2p(u-v)x),\\
 QT=R_Q+E_Q,\qquad A_wT=R_A+E_A,\qquad
 M=H_f+T-(Qe+2n_0)/\pi,\qquad X=X_f-e .
\end{gathered}
\tag{4}
$$
$e=E_0/(2m^2),n_0=N_0/m^3,\xi=\Xi/m^2$，
$E_Q=2\xi-2(Qe+2n_0)/\pi$，
$E_A=2c_P-2q_{\rm odd}-2\omega(Qe+2n_0)/\pi$，
$c_P=(\kappa P_2/3+aP_0-N_0)/m^3$。
$e_\lambda$ 是原 $N_2-B_0(T_2)-\chi_oq_{\rm raw}-R_{11}$；
$q_{\rm odd}$ 是原 $T_1$ 奇部的全二次和交叉，按4224的两条一次恢复差与
$\kappa\delta_{\rm raw}^2$ 回原。本篇保持这些普通源，未设 $\delta_{\rm raw}=0$。

$B,C$ 为实际 $D1/m$ 的两个 simple 分量，$M=bB+cC$、$X=bUB+cWC$，
故若 $U,W$ 已定，
$$
 bB=(X-WM)/(U-W),\quad cC=(UM-X)/(U-W),\quad
 M_2=(bB)^2/b+(cC)^2/c .
$$
4266(32)(33)的真实 weighted 行为
$$
 \mathcal W=3x^2-2x-4f+4f^2+4M-2M_2
        +T\{T/(bc)-2\sigma\}+2(a-1)\omega .
 \tag{5}
$$
其实际原值正是
$\{\tau E-2\kappa(bw^2+cr_{\rm raw}^2-2\nu^2)\}/(2m^2)+2e$，
包括 $\epsilon$ 对角 $-2x$ 的 trace 项。以下表中均写由(4)恢复的值；
每个实际值减表值，用(4)与显示的常数线性消元得到的原乘子送回。
(5)按有限乘积差及两端点逆差运输，不另立自由 weighted 行。

## 3. 第一端 $U=3,W=2$

在精确此面，原 $m,V$ 定义给
$$
 \sigma=5,\quad\pi=6,\quad b=-x/3,\quad c=1/2,\quad
 a=1/2+x/3,\quad \omega=3x/2,\quad f_0=5/8-x .
$$
此时 $Q=3,A_w=-3(x+3)$。代入(4)的实际定义得到
$$
 H=5/8-31x/16-x^2,\qquad K=31x/16+x^2,
$$
$$
 R_Q=2x^2-5x/8,\qquad R_A=3x^2/16-3x^3 .
$$
这些符号是 $f=f_0$ 处的恢复值；与(4)实际值的差均带
$f-f_0$ 的原父费用。因 $A_w=-(x+3)Q$，有
$$
 R_A+(x+3)R_Q=-x(16x^2-89x+30)/16.
$$
$x$ 已付，故 $A_1=16x^2-89x+30$ 属上述面之普通原理想。
其判别式 $6001$ 严格介于 $77^2$ 和 $78^2$ 之间，故不可约。

在(5)中取
$$
 T=R_Q/3,\quad M=H+T,\quad X=2f_0-x-\omega,\quad
 M_2=(X-2M)^2/b+(3M-X)^2/c .
$$
取 $B_1=b\,\mathcal W$ 正清(5)（$c=1/2$），成为 $\mathbb Z[1/6][x]$ 多项式。
模5取 $x=4$，有 $A_1=0$，并且
$$
 a=1,\quad b=2,\quad c=3,\quad \omega=f_0=1,\quad H=0,\quad
 T=M=4,\quad X=2,\quad M_2=3,\quad T/(bc)=4 .
$$
代回(5)得 $\mathcal W=3-8-4+4+16-6+16=21=1\bmod5$，
故 $B_1=2\ne0$。首项16模5非零，$A_1$ 与 $B_1$ 在 $\mathbb Q[x]$ 互素。

## 4. 第二端 $U=3,W=-1$

实际定义给
$$
 \sigma=2,\quad\pi=-3,\quad b=1/2-x/3,\quad c=1/2,\quad a=x/3,
 \quad \omega=3(x-1)/2,\quad f_0=(1-x)(1+3/(8x)).
$$
此时 $Q=0,A_w=-3x$；没有反零头 $Q$。
$H_f=(1-x)(f-x)$，故
$$
 R_Q(f_0)/2=x(-2f_0-1+2x)=(16x^2-9x-3)/4 .
$$
由(4)的第一条 $T$ 行，即得普通源 $A_2=16x^2-9x-3$。
其判别式 $273$ 严格介于 $16^2,17^2$ 之间，故不可约。
同一行及 $x$ 的旧逆又给 $f_0-(x-1/2)=-A_2/(8x)$ 的普通差。
于是可以用
$$
 f_r=x-1/2,\quad H=(x-1)/2,\quad K=3x/2,\quad
 R_A=3x(x+3)/2
$$
写第二条 $T$ 恢复，得到
$$
 T=-(x+3)/2,\quad M=-2,\quad X=(1-x)/2,\quad
 M_2=\frac{(X-2)^2}{16b}+\frac{(-6-X)^2}{16c}.
$$
实际与这些值的差首先带(4)，然后带 $A_2/(8x)$；
仅除旧单位与有理常数。将其代入(5)取 $B_2=b\,\mathcal W$，
同样为 $\mathbb Z[1/6][x]$ 多项式。模11取 $x=5$，$A_2=0$，且
$$
 a=9,\quad b=8,\quad c=6,\quad \omega=6,\quad f_r=10,\quad
 H=2,\quad T=7,\quad M=X=9,\quad M_2=9,\quad T/(bc)=10 .
$$
从而 $\mathcal W=75-10-40+400+36-18+42+96=581=9\bmod11$，
故 $B_2=8\cdot9\ne0\bmod11$。首项16模11非零，
$A_2$ 与 $B_2$ 在 $\mathbb Q[x]$ 互素。

## 5. 两个二次域的普通返回与平方厚度

两面的有限 Bézout 系数可用同一显示作法取得。固定
$A_i/16=x^2-s_i x+p_i$，令 $B_i=Q_iA_i+r_i+t_i x$，
$R_i^\flat=r_i+t_i(s_i-x)$，
$N_i=r_i^2+s_i r_i t_i+p_i t_i^2$。
前两节的小素数值只证 $r_i+t_ix\ne0$；
因有理二次不可约，$N_i$ 是非零有理常数。
故
$$
 1=\{B_iR_i^\flat+(t_i^2/16-Q_iR_i^\flat)A_i\}/N_i
 \tag{6}
$$
为两个对应面各自的完整有理系数多项式恒等式。
所有原分母由 $u,v,u-v,m,\kappa,p,b,c$ 等旧单位及已经带父差的端点逆支付。
普通正清若给 $s^jY$ 且 $1-es=\eta$，再用
$Y=e^js^jY+Y\eta\sum_{l<j}(es)^l$。

记 $J'=J_C+(U-3)$。第一组(6)的有限展开给 $1=B+kD$，
第二组给 $1=C+(k-3)E$，其中 $B,C\in J'$；
这里 $W-2=-k$、$W+1=3-k$，符号吸入相应乘子。
这些身份从精确面返回是直接沿 $b,c,U,W$ 的线性生成元取差：
如 $b=(1-x-cW)/U$，$x,\pi,\omega$ 及各原归一量的定义都随同评价；
多项式项逐变量以 $t^j-s^j$ 的有限差幂回返，双端点逆先由实际原逆运输。
在 $R/J'$ 中，$k^2(k-3)=0$ 而 $(kD)^2(k-3)E=1$；
在原环中精确差为
$$
 1-(kD)^2(k-3)E=(1-kD)(1+kD)+(kD)^2(1-(k-3)E).
$$
右侧在 $J'$，左边减下的那一项也由(3)普通回到 $J'$。得 $J'=(1)$。
这里实际使用 $k^2$ 的完整幂零厚度，不曾断言 $k(k-3)$ 是父行。

于是由 $1\in J_C+(U-3)$ 先付 $U-3$。在 $R/J_C$，
(3)又给 $k^2(k-3)=S(U-3)$ 为单位；一个乘积的单位见证逐因子给
$k$、$k-3$ 的普通逆。这就是(1)。最后
$$
 b-\frac{k^2(k-3)}{2U^2(U-3)}
 =\frac{2\mathfrak p}{U^2(U-3)}
$$
给(2)的真实父差。剩余 $\Xi,P/N$、五 mean、实际 $BC$ 及原两条
simple 列仍需在同一恢复值上施加。
本篇没有再取 $Z^\sharp$，也没有特化 $m,\gamma,\kappa$ 或
$\lambda^2=\kappa_\sharp/\kappa$ 的原忠实二次尺度。
原 $\delta$ 一次费用仍由(4)及未消费的原行全保。
普通 Hilbert ISP 主问题仍未解决。
