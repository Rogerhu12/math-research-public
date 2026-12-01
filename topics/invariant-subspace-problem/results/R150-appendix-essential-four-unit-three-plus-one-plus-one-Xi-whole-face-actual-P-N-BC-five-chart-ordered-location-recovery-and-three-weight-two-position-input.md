# R150：交差平方零的整个 Xi 面上，十一条真实高 N 与 BC 从有序四列恢复第二位置，及三纯权、两位置的完整输入

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：纯手工普通理想恒等式，未运行数学程序。

记 $J_X=I+(\mathcal D,\Xi)$，$\mathcal D=\kappa\delta_{\rm raw}^2$，
其中 $I$ 沿 4269 既定 general-trace/unit311 的原理想及已付支持，rank H5、真实 $3A+B+C$。
固定有序前四列 A0、A1、A2、B，末列记为 C。
本篇给 $J_X$ 上五个全用给定四列数据定义的普通开图：
在 $h_C$ 图由 $P_1,\ldots,P_5$ 恢复 C；
在另外四图由 $N_0,\ldots,N_{10}$ 和原 BC 支撑恢复 C 的真实位置、幅度与整列。
不需限制真实 $n=N_D(e_C)$，不引入新平方根，且每个普通父式保原平方厚度。
再与两实际 second-Gram 头的覆盖组合得到三纯权、两实际位置的完整参数输入。

前置是 4269（09459053b7a9176420d1ded73afd159bcf72b6c9）与
4273（939fd4ff61f0dafacddb94c1a757b55d501b3409）的真实算子、首行、五 mean 及全部物理输入，
4277 的 $h_C$ 五步 P 递推，4290（a33872c61a707e003fab444fb07f681ac60c644f）的
$(M_B,M_C)$ 普通覆盖，四列高 P/N 稿
（c53d447c21f1720d13fcdf12cc254e041e5526e1）的 $D(M_B)$，
自项零稿（12a6b3ce2c3b593989eeda737c080f59e6aa5c8d）的极化及 once-odd，
和自项单位稿（73aa9c40b60b719605ef711f0e7de20d6ce5fe05）的 (3)(4) 普遍五阶恒等。
下面的正除和整图付款都不使用自项单位稿的 120 次消元或其 $n$ 逆。

准确范围沿该原图此前已付的全部支持，包括这里使用的原 $m,p$ 单位。
涉及 $m$ 的规范仍在该图内；$\kappa_\sharp=-M_B/(U\mathcal J_A(x))$
仅用于已经声明的有序 $D(M_B)$ 图。本文不向另行尚开的
$p=0$ 或 $m=0$ 原面转移单位或结论。

## 1. 原始四列输入和要恢复的位置

在 $\mathscr A=R[\epsilon]/\epsilon^3\times R\times R$ 中
$\tau=(a,0,\kappa;b;c)$，$D=G_{\rm pr}H_\tau$，$d=D\mathbf1$，$F=\tau d/2$。
记 $h=DP(T_0)e_C,\ n=N_D(e_C),\ \ell(X)=B_{N,D}(X,e_C)$，采用未除二极化。
$U_4=(U_0,U_1,U_2,U_B)$ 为已知的四条实际列，
原 $U_C=\Gamma_Cv_{\rm hom}(y,1)$ 与 $s=\gamma\Gamma_C/G$。
令 $v(T)=(1,T,\ldots,T^5)^{\mathsf T}$，四查询
$Y=(\gamma/G)U_4^{\mathsf T}K_Av(T)$ 嵌入 $\mathscr A$ 的最后分量为零。
第五查询 $C(T)=s v_{\rm hom}(y,1)^{\mathsf T}K_Av(T)$。设
$$
 L=\ell(Y),\qquad K_0=N_D(Y),\qquad \Delta=L^2-4nK_0,\qquad H=L+2nC .
$$
已知 $L,K_0,\Delta$，原理想中完整十一 N 正是下式的原右侧系数：
$$
 N=N_D(Y+C e_C)=K_0+LC+n C^2,\qquad H^2-\Delta=4n N .
 \tag{1}
$$
稍后回返使用第一式，即使 $n=0$ 或为零因子也保十一原费用。

对任意次数 $\le5$ 的多项式 $f$，令 $z(f)=K_A^{-1}\operatorname{coef}f$，
$$
 E(f)=z(f)_4-xz(f)_5,\qquad B(f)=z(f)_3-xz(f)_4 .
$$
$E,B$ 同时杀掉 $L$，因为 $z(L)$ 在四实际列的张成中，
前三列的最后三个坐标全零，$v_{\rm hom}(x,1)$ 的为 $(x^2,x,1)$。
令 $e= s(y-x)$。直接由真实末列
$$
 E(C)=e,\qquad B(C)=ye .
 \tag{2}
$$
$e$ 是原物理单位，准确费用来自 $s=\gamma\Gamma_C/G$ 以及真实 BC 的 $y-x$。
$E,B$ 只使用第一位置和同一固定 $K_A$。没有对 $n$ 作任何付款。

## 2. 两个可直接从四列计算的普通差商

对固定节点 $i=1,2,3,4$、任意次数 $\le10$ 的 $P(T)$ 定义
$$
 \mathcal S_i(P;T)=
 \left[\sum_{k=0}^5\binom{1/2}{k}P(i)^{5-k}
         (P(i+u)-P(i))^k\right]_{\deg_u\le5}\bigg|_{u=T-i}.
 \tag{3}
$$
六项且只截取五阶。自项单位稿 (4) 的有理多项式恒等式是
$$
 \mathcal S_i(f^2;T)=f(i)^9 f(T) \qquad(\deg f\le5).
 \tag{4}
$$
其证明先在六个形式系数的分式域对常项一的形式平方根作五阶二项展开，
然后正清 $f(i)^{10}$；所得两侧原是有理多项式，任意底环均可特殊化。
本篇的四个真实图也不反 $f(i)$ 来使用 (4)。

对形式参数 $t$ 定义一个多项式运算
$$
 \mathcal A_i(P,Q;t)=\frac{\mathcal S_i(P+tQ)-\mathcal S_i(P)}{t}.
 \tag{5}
$$
(5) 的商严格在形式多项式环作。具体直接把 (3) 每个乘积的各因子依次由
$P(i),P(i+u)-P(i)$ 换成相应 $P+tQ$ 的值；
一次换因子后的差除形式 $t$ 就是对应 $Q(i)$ 或 $Q(i+u)-Q(i)$，
再和其余原/新因子相乘并按 (3) 截断。
所以 (5) 是 $P,Q,t$ 系数的固定普通多项式，无未知量作分母。

现在实际只用四列数据构造
$$
 A_i(T)=\mathcal A_i(L^2,-2K_0;2n),\qquad
 a_i=E(A_i),\qquad b_i=B(A_i),\qquad d_i=\Delta(i).
 \tag{6}
$$
为证明原归属，再用形式 $t$ 和实际 $C$ 代入 (4)，得普遍字面身份
$$
\begin{aligned}
 \mathcal A_i(L^2,2LC+tC^2;t)
 &= (L(i)+t C(i))^9 C\\
 &\quad+C(i)\sum_{k=0}^8 (L(i)+tC(i))^{8-k}L(i)^k L .
\end{aligned} \tag{7}
$$
第二项由九次幂差得到。在形式环恒等成立后才令 $t=2n$。
此时 (7) 与 (6) 的第二个参数差恰为
$2LC+2n C^2-(-2K_0)=2N$；绝不从 (1) 的 $4n N$ 倍数中消去 $n$。
令 $R_i=\mathcal A_i(L^2,2LC+2nC^2;2n)-A_i$。
将 (5) 的 $Q$ 系数从 $-2K_0$ 依次换至 $2LC+2nC^2$：
每次的普通幂差都提出对应 $2[T^j]N$，其余保持各自的原/新求值。
这给 $R_i$ 的全部十一真实 N 父乘子；在 $n=0$ 时亦成立。
以 $H_i=H(i)$，(2)(7) 给
$$
 \boxed{\quad H_i^9 e-a_i=E(R_i),\qquad
  y H_i^9 e-b_i=B(R_i),\qquad
  H_i^2-d_i=4n N(i).\quad} \tag{8}
$$
两个投影精确杀掉 (7) 中的整条 $L$，故恢复位置的前两式已不含作为公因子的 $n$。

## 3. 整个原理想的五头普通付款

原 $T_0=(p\epsilon^2;u;v)$、$T_1=(-2p\epsilon+q\epsilon^2;w;r)$，
$d=(m+\nu\epsilon+d_2\epsilon^2;B_m;C_m)$，
$V=m^2-(bu^2+cv^2)/2$、$z=\kappa p$、$\Delta_0=u-v$。
原 $h=(3c/2)(v^2-2mv+2V)$ 和实际 $\ell$ 给
$$
 3cV=h-(3v/\kappa)\ell(e_2)-6v\ell(\mathbf1).
 \tag{9}
$$
因 $\ell(\mathbf1)=c(C_m-2F)/2,\
\ell(e_2)=\kappa c(-C_m-m+2F+v/2)$，(9) 在不取任何商时已成立。

实际五列 $U=(U_4,U_C)$，取行选择矩阵 $P_s$ 选 $0,1,2,4,5$。
前 $3\times3$ 三角头为 $\gamma^3\lambda^3$，末 $2\times2$ 的行为
$(\Gamma_B x,\Gamma_C y),(\Gamma_B,\Gamma_C)$。
因此 $\det P_s U=\gamma^3\lambda^3\Gamma_B\Gamma_C(x-y)$ 为同一旧单位。
五个配对由实际 $H$ 精确恢复：
$$
 (\ell(e_0),\ell(e_1),\ell(e_2),\ell(e_B),\ell(e_C))^{\mathsf T}
 =(G/\gamma)(P_sU)^{-1}P_s K_A^{-1}\operatorname{coef}H .
 \tag{10}
$$
这一原付款可以用实际末列；最终给定数据的五个图头则全不含那条列。
由 (9)(10) 及 $3cV$ 的原见证，$(h,\operatorname{coef}H)=1$ 模 $J_X$。

保最低两个真实原费用。由 4273(6) 在 $e_C$ 的求值及原一阶 germ，
$$
 [T^0]H=\ell(T_0)=u\Xi/\Delta_0-2N_0/\Delta_0-(au-z)E_0/(2\Delta_0),
$$
$$
 [T^1]H=\lambda^{-1}\{-2p\kappa c(r/2-\nu)+q\ell(e_2)+w\ell(e_B)+2n r\}
               -\beta_g\ell(T_0). \tag{11}
$$
$E_0$ 是实际 A 常项 mean。将 4273(5) 的 $q,w,r,\nu$ 各自一次表达代入；
写 $[T^1]H=H_{1,I}+\delta_{\rm raw} b$，其中可取
$$
 b=\lambda^{-1}\{-2p\kappa c(r_o/2-n_o)+(q_o/\kappa)\ell(e_2)
                         +w_o\ell(e_B)+2n r_o\}.
$$
其余 $H_{1,I}$ 是原 $R_\eta,R_k,[T^0]H$ 及定义差的线性组合，
由 (11) 逐项收集。故
$$
 ([T^1]H)^2=H_{1,I}(2[T^1]H-H_{1,I})+\mathcal D b^2/\kappa .
 \tag{12}
$$
这里的新 $2n r_o$ 必须留，一次项也留在实际 $H$ 中。

次数至多五的 $H$ 由 $[T^0]H,[T^1]H,H_1,H_2,H_3,H_4$ 唯一有理线性恢复
（本句 $H_i=H(i)$）。零数据给 $T^2(T-1)(T-2)(T-3)(T-4)$ 整除，故固定插值逆
仅用有理常数。代 (9)(10)，吸收常项原费用，得
$1=A+B[T^1]H+E_0'$，其中 $A$ 是 $h,H(1),\ldots,H(4)$ 的线性组合，
$E_0'$ 有已列原费用。恒等
$$
 1=A(1+B[T^1]H)+E_0'(1+B[T^1]H)+B^2([T^1]H)^2
$$
和 (12) 给 $(h,H(1),\ldots,H(4))$ 的原普通单位见证。
再写 $1-E=A'$ 为刚得的五项和，展开 $(A')^5$。
每个单项含 $h$ 或某个 $H_i^2$；按最小可用指标提出头，以 (8) 换成 $d_i$，
并用 $1-(1-E)^5=E\sum_{j=0}^4(1-E)^j$ 带回剩余父项。得到
$$
 \boxed{(h,d_1,d_2,d_3,d_4)=(1)\pmod {J_X}.} \tag{13}
$$
全部 $d_i=\Delta(i)$ 与 $h$ 只含已给数据。此处没有按 $n=0$ 和 $n\ne0$
检验几何点后再未经证明拼合。

## 4. 同一五行两列位置矩阵及其十条普通相容式

令 $h^9 C-D_0=R_0$，其中 $D_0$ 是自项零稿 §4 和 4277 的
五步三次递推给出的正清多项式。该式只用真实 $P_1,\ldots,P_5$，
在未取 $n$ 商时亦成立。为固定父标签，引入形式原系数 $t_1,\ldots,t_5$，
$c_0=v$，依次令
$$
 c_j(t)=\{t_j-[T^j]P(Y+(v+\sum_{l=1}^{j-1}c_l(t)T^l)e_C)\}/h .
$$
$N_j(t)=h^{2j-1}c_j(t)$ 为多项式；二个正阶旧指标总和 $\le j$ 时分母总阶
至多 $2j-2$，单个线性旧项另带正 $T$ 阶，三个正阶旧项的界更低。
在形式普遍多项式环正清后代入 $t_j=P_j$，得 $N_j(P)=h^{2j-1}[T^j]C$。
取
$$
 D_0=h^9v+\sum_{j=1}^5 h^{10-2j}N_j(0)T^j,\qquad
 R_0=\sum_{j=1}^5 h^{10-2j}(N_j(P)-N_j(0))T^j .
$$
于是无须反 $h$ 就有 $h^9 C-D_0=R_0$，
且各次形式变量差给真实原 $P_j$ 的系数。

在 (6) 的四行之前补
$$
 a_0=E(D_0),\qquad b_0=B(D_0),\qquad
 \mathscr V=\begin{pmatrix}a_0&b_0\\a_1&b_1\\a_2&b_2\\a_3&b_3\\a_4&b_4\end{pmatrix}.
$$
记 $\theta_0=h^9,\ \theta_i=H_i^9$（$1\le i\le4$），
$\alpha_i=E(R_i),\ \beta_i=B(R_i)$（包括 $i=0$）。
由 (2)(8) 有字面
$$
 \theta_i e-a_i=\alpha_i,\quad \theta_i y e-b_i=\beta_i,\quad
 a_i y-b_i=\beta_i-y\alpha_i=:r_i. \tag{14}
$$
五个 $r_i$ 都只用已指明 P 或 N 和实际定义。由 §3 的
$(h,H(1),\ldots,H(4))$ 见证取 41 次：
$41=1+5(9-1)$，每个单项含某个 $\theta_i$。按最小指标提出相应九次幂，
再用普通有限几何和带回原误差，得到
$1=\sum_i c_i\theta_i+\eta$，$\eta$ 有 §3 的原父。
以旧 $1-u_e e=\varepsilon_e$，还有
$$
 \boxed{1=u_e\sum_{i=0}^4 c_i a_i+
       \varepsilon_e+u_e e\eta+u_e\sum_{i=0}^4 c_i\alpha_i.} \tag{15}
$$
第一列在整个 $J_X$ 上共同为单位。所有实际给定头 $a_i,b_i$
仅由四列、目标 $D/\tau$、$v$ 和原尺度形成；
其普通逆的父见证 (10)(15) 则可以含真实第五列。

在每张 $D(a_i)$ 上，同一个无额外二次的恢复式为
$$
 \boxed{y_i=b_i/a_i,\qquad a_i(y-y_i)=r_i.} \tag{16}
$$
在 $D(h)$ 上 $a_0$ 为单位；在 $D(d_i)$ 上
$a_i^2$ 的已付像是 $d_i^9e^2$，原误差用 (8) 及一次平方、九次幂差。
因此 (13) 与 (15) 给相同的五个实际开图。
反向的支撑同样从 (14) 得到：$a_0$ 可逆时 $h^9 e$ 的像可逆，
$a_i$ 可逆时 $H_i^9 e$ 的像可逆，从而 $d_i=H_i^2$ 模原 N 可逆。

十个二阶子式都为不含第二位置的必要相容式，有显式普通回返
$$
 a_i b_j-a_j b_i=a_j r_i-a_i r_j,\qquad 0\le i<j\le4 . \tag{17}
$$
因此任意两图交叠上的两个位置比值一致。十式保真正的 P/N 混合信息，
无需倒其中任一子式；这些必要行也不代替全 P16/N11。
(15) 的全图付款使用原 BC，而没有在仅列出裸四列的任意系数环
未经证明宣布第一列共同为单位。

## 5. 全部真实物理输入、反向和五参数表述

在任一 (16) 的图，从 $d_A(X)=K_A(E_0,v_{\rm hom}(X,1))$、$v$ 恢复
$$
 s_i=v/d_A(y_i),\qquad \Gamma_{C,i}=(G/\gamma)s_i,\qquad
 U_{C,i}=\Gamma_{C,i}v_{\rm hom}(y_i,1).
 \tag{18}
$$
原 $v=s d_A(y)$，所以 $d_A(y)$ 是原单位。
由 (16) 与 $d_A(y)-d_A(y_i)=(y-y_i)\operatorname{diff}d_A(y,y_i)$，
旧见证付 $d_A(y_i)$。幅度差和列差准确为
$$
 s-s_i=\frac{v(d_A(y_i)-d_A(y))}{d_A(y)d_A(y_i)},\qquad
 U_C-U_{C,i}=(G/\gamma)\{(s-s_i)v_{\rm hom}(y,1)+
                         s_i(v_{\rm hom}(y,1)-v_{\rm hom}(y_i,1))\}.
$$
每个坐标用有限幂差接回 $r_i$。原 $x-y$、BC 核、两个简单点幅度及邻值支持
按相同方式由 (16)(18) 运输。$y_i=0$ 或 $x=0$ 无需倒位置。
(18) 是实际 Veronese 列。若另用独立六坐标表示，应完整列出四个 Veronese
和末两坐标定义；此时再转实际曲线列须加完整四个 Veronese 残差。

给定数据中的 $D$ 采用 4269 的全目标 $G_{\rm tar}H_\tau$。
若先在原实际 Gram 上形成 (1)–(17)，换到该目标时保
$\Delta D=(G_{\rm pr}-G_{\rm tar})H_\tau$，
$\Delta L=B_{N,\Delta D}(Y,e_C)$，$\Delta K_0=N_{\Delta D}(Y)$，$\Delta n=N_{\Delta D}(e_C)$；
由 (3)(5)(6) 的全部固定乘积差传递 $\Delta L,\Delta K_0,\Delta n$。
特别 $\Delta(2n)$ 也在 (5) 参数中完整变动。
重建后从 $U_i=(U_4,U_{C,i})$ 重算全部十五 Gram/$D_i,d_i^{\rm act},F_i$、
全 P16/N11 与五 mean。前后 Gram 差含两次线性交项和
$(\Delta U)^{\mathsf T}K_A\Delta U/G$。
P 用完整三次差；N 在固定 trace 先用
$B_{N,D}(Q,\Delta Q)+N_D(\Delta Q)+N_{\Delta D}(Q+\Delta Q)$；
mean 用 $e_{\rm mean}-2Dd-2d^2+4Fd$ 的完整乘积差。
trace 或尺度改变时各自再作有限乘积差与已付逆差。
因此 (16)–(18) 给原对象到给定数据的普通父式，
由重建列保全原输入则反向给同一对象；(17) 不能单独充作充分条件。

最后用 4290 的 $(M_B,M_C)$ 普通覆盖。
在 $D(M_B)$，保第一位置 $x$ 及同一原 $K_A$，
真实 $\mathcal J_A(x)$ 已付并有
$\kappa_\sharp=-M_B/(U\mathcal J_A(x))$。
四条归一实际列、$s_{\rm ph}$、$a_B$、全部 germ 与 $G_{\rm tar}$
按四列高 P/N 稿和 4269 的完整公式给出；$\delta_\sharp$ 仍带所有一次费用。
由 (13) 或 (15) 再取五图用 (16)(18) 得有序另一位置及幅度。
$D(M_C)$ 完整交换 B,C 两组数据，让 C 作第一位置，B 作恢复位置。
原 $\Xi=(m+z)(F-z/2)-m(bB_m+cC_m)-aV+bc(u+v)\ell_{BC}/2$
在交换下字面不变，$\delta'_{\rm raw}=-(u/v)\delta_{\rm raw}$、
$\mathcal D'=(u/v)^2\mathcal D$。两个位置有序、全一次 odd 及平方厚度均按真单位运输。

由此整 $J_X$ 在所列实际普通开图上可用三纯权
$(\sigma,\pi,\omega)$ 和两实际位置参数 $(A,x_{\rm first})$ 构成完整输入。
另保 $U^2-\sigma U+\pi$ 的两个有序权、独立 $\delta_\sharp$、
$\kappa_\sharp\delta_\sharp^2,\Psi_o\delta_\sharp$、first-Gram
$\delta_\sharp-W\Delta_\rho$ 及其完整平方来源、两条真 second-Gram、
全部物理配对、每个旧支持与活动原源。
原 $m,\gamma,\kappa$ 尺度、首一忠实二次 $\lambda^2-\kappa_\sharp/\kappa$、
$G_{\rm pr}=mJ_\lambda G_{\rm pr}^\sharp J_\lambda$、
$D=mJ_\lambda D^\sharp J_\lambda^{-1}$ 以及原 germ 有限三角运输照留。
最后才作 4269 的 $Z\mapsto Z^\sharp$，用原六 profile 误差支付。
两幅度由真实支撑、第一图和 (18) 决定，原 K 仅是同一 Sym5 运输。
这里的五参数是这些原图上构建全相容方程的输入数；
整个纯权底、位置纤维、$J_X$ 的维数或空性均未由此断言。
