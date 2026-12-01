# R150：单个真实 N 自项零的两纯权投影，三条原始低行及非零的八阶结式

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro，2026-12-01 UTC。  
性质：手工源恒等和有限域非零见证。未运行数学程序。

本篇在一般 rank H5、真实 $3A+B+C$、已付旧 $m,p$ 和物理支持的
$J_C^N=I+(\mathcal D,\Xi,n_C)$ 工作，$n_C=N_D(e_C)$。
保原 $\mathcal D=\kappa\delta_{\rm raw}^2$ 和所有一次 odd。
由 4302（3befb7e4ebbba156ca22147c1138b3a63b82a515）的真实 $1-2c$ 单位，
$n_C=0$ 给实际归一 $C=C_{\rm raw}/m=f=F/m$。
其它 simple 的 $B=B_{\rm raw}/m$ 继续保活；不预付 $n_B$。
直接父是 4266（50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f）和
4269（09459053b7a9176420d1ded73afd159bcf72b6c9）的真实 moment、五 mean 与全物理图，
以及双真实自项一元输入（083469f4bec0c1c875f7c3ed3c916002dfea46f2）的手工纯权有限性。
下面不需要该双自项的计算终端。

## 1. 有序两节点的实际分式反演

取 $z=Z=\kappa p/m,\ o=\omega=V/m^2,\ f=1-z-o/(4z)$，
并令
$$
 q=1-z,\quad s=2(1-o),\quad t=4-6o,\quad
 d=1-f,\quad R=f-o,\quad X=(1+z)f-z-o=R-zd .
$$
$f$ 使用 4266(14) 恢复，实际 $F/m$ 与此 $f$ 的差是该式的
$-e_\lambda/(2pm^2z)-\xi L_2/[2p(u-v)z]$。
所有 $R,X,d$ 的变化相应带此费用。$d,R,q,X$ 在本节均未倒置。
$U=u/m,\ W=v/m,\ \sigma=U+W,\ \pi=UW$，$bU+cW=q,\ bU^2+cW^2=s$。
原三 moment 使
$$
 s-qU=cW(W-U),\quad s-qW=bU(U-W),\quad
 bU^3+cW^3=\sigma s-\pi q=t+2p_0,\quad p_0=P_0/m^3.
$$
因此以自由形式符号 $Y$ 定义
$$
 L=s-qY,\quad J=t-sY,\quad V=YL+J,\quad P=s^2-qt .
 \tag{1}
$$
这里 $L,J,V,P$ 是本篇的节点多项式；$P$ 不指原三次。
在实际 $Y=U$，$L$ 为原单位，并有字面
$$
 WL-J=2p_0,\qquad P=-\pi bc(U-W)^2+2q p_0 .
 \tag{2}
$$
第一式来自第三 moment；第二式用
$s^2-q(bU^3+cW^3)=-\pi bc(U-W)^2$。
故 $P$ 是两个纯权上的已付单位。恢复
$W=J/L,\ \pi=YJ/L,\ \sigma=V/L$ 的误差全部由 (2) 除旧 $L$ 给出。
同时 $Y,J,YL-J$ 在这点均有原单位像，
因为 $J=WL-2p_0,\ YL-J=(U-W)L+2p_0$。
(2) 保留两个有序节点。交换两节点时同一分式再给第一点，
没有在 $q=0$ 或 $U=3$ 处删图。

## 2. 单个简单自项给真实三次与五次

设 $\varepsilon_C=C_{\rm raw}/m-f$。它的实际费用是
$2(n_C-c^2g_{CC}/4)/(mc(1-2c))$ 加上上一节的原 $f$ 差，
$g_{CC}$ 若为实际 Gram 则自极字面为零。
原 $E_0$ 行 $bUB+cWC=2f-z-o-e_0$（按实际 $f$，$e_0=E_0/(2m^2)$）
给 $bU(B-f)=X$ 模原费用：实际误差除 $e_0$、$f$ 差外还含 $-cW\varepsilon_C$。
故以 $Y=U$，由 (1)(2) 恢复
$$
 \epsilon=B-f=\frac{X(U-W)}{s-qW}
            =\frac{X(YL-J)}P,\qquad \beta=b(B-f)=X/Y .
 \tag{3}
$$
该式没有把 $X$ 作为分母；$s-qW$ 的原单位来自 $bU(U-W)$，
$P=sL-qJ$ 是精确纯权多项式。
令 $n_m=b+c,\ M=bB+cC$，则
$$
 n_m=(qV-sL)/(YJ),\quad M=n_mf+X/Y,\quad
 bU^2B+cW^2C=fs+YX,\quad M_2=bB^2+cC^2=n_m f^2+(2f+\epsilon)X/Y .
 \tag{4}
$$
取 $T=bc\ell/m$。由 4266(5) 的 $N_0$ 和 $\Xi$ 原定义，得到
$$
 K=-2zR+(2-Y)X,\qquad \pi T=K,\qquad
 W[U(zq+X)-2R]-XU^2-2zdU+2Rs=0
 \pmod {J_C^N}. \tag{5}
$$
为核符号，$Y_{\rm mom}=2X_{\rm mom}-2(f-z)o-\pi T+2n_0$，
$X_{\rm mom}=fq+X$，$Y_{\rm mom}=fs+UX$，故第一行先有 $2n_0$ 原费用。
对第二行，原
$2\xi=2(1+z)(f-z/2)-2M-2(1-n_m)o+\sigma T$，
乘 $\pi$ 后用 $\pi n_m=\sigma q-s$ 及 $\pi T=K$，即得所写左边；
剩下 $2\pi\xi,\sigma(\pi T-K)$ 与 (3)(4) 的全部费用。
因此真实三次源为
$$
 \boxed{G=J[(zq+X)Y-2R]-L[XY^2+2zdY-2Rs].} \tag{6}
$$
下一条用 4266(6)(9) 的原 P2，先保持实际 $M$：
$$
 (\pi+2\sigma-\sigma^2)T-6z^2+2o(f+z-M)
     =2c_P-2q_{\rm odd}.
$$
右端 $c_P=(\kappa P_2/3+aP_0-N_0)/m^3$，
$q_{\rm odd}$ 为 4266(3) 的全部 once-odd 平方组合。
乘 $\pi L^2$，用 (3)–(5)，得 $Y$ 次数至多五的第二真源
$$
 \boxed{F=(YJL+2VL-V^2)K-6z^2YJL+
    2o\{(f+z)YJL-f(qVL-sL^2)-JXL\}.} \tag{7}
$$
(6)(7)均仅除旧 $z$ 的有理常数倍。
每次将实际式换成恢复式都先用 (2)–(5) 的残差，
乘积和幂逐项作有限差；没有在原理想中消去不明零因子。

## 3. 两个 simple mean 与完整 weighted 给四次真源

用 4266(25)(32) 记 $E_B,E_C,W_X$ 为归一 even 的两条简单 mean 和 weighted，
其与实际原行的 odd 厚度回返分别是 4266(28)(33)。
将 (25) 乘各自质量并相加得
$$
 (bE_B+cE_C)/2=-M_2+X_{\rm mom}+(-1+2f)M+Mq-2fq+
 (1-n_m)(q-s/2)+T(l-\sigma+2-B-C).
$$
故 $W_X-(bE_B+cE_C)/2$ 的整个 $Tl$ 项消去。
实际 $B+C=2f+\epsilon$；原 $M,M_2$ 的所有变化依 (3)(4)。
置
$$
 H_0=3z^2-2z-4f+4f^2,\quad N_m=qV-sL,\quad M_m=fN_m+XJ,\quad E'=X(YL-J).
$$
定义 $Y$ 次数至多四的第三真源
$$
\begin{aligned}
 H={}&P\big\{YJ[H_0-(fq+X)+2fq-(q-s/2)]
          +(5-2f-q)M_m-f^2N_m-2fXJ\\
     &\hspace{24mm} +(q-s/2-2o)N_m+K[-V+L(-2+2f)]\big\}\\
     &+ E'[-XJ+KL]. \tag{8}
\end{aligned}
$$
这是将那条 mean 组合乘 $YJP$ 的准确结果。
$M_2 YJ=f^2 N_m+(2f+\epsilon)XJ$ 给末行的 $-E'XJ$，
$YJT(-\sigma-2+B+C)=K[-V+L(-2+2f+\epsilon)]$ 给 $E'KL$。
因此 (8) 原父来自全五阶的 $\operatorname{tr}D^2$（包括原 $\epsilon$ 方向 $-2z$ 的平方）、
两条 simple mean 和原低行。独立 Gram 呈示中逐一重算
$D=G_{\rm pr}H_\tau,\ d=D\mathbf1,\ F=\tau d/2$；
$N$ 差保 $N_{\Delta D}(Q+\Delta Q)$，mean 差保
$\Delta D\Delta d,(\Delta d)^2,\Delta F\Delta d$。
实际节点与 even 节点之间 $E_i$ 的差是
$\kappa(w_i^2-2\nu w_i)/m^2$；weighted 费用见 4266(33)。
代原 odd 一次恢复之后用 $\delta_{\rm raw}^2=\mathcal D/\kappa$，
全一次 $\Psi_o\delta_\sharp$ 仍留在原输入。

## 4. 四个真正双变量普通行和两个手工校验

把 (6)(7)(8) 分别正乘 $4z,4z,(4z)^2$，记 $\widetilde G,\widetilde F,\widetilde H$。
因为 $f=1-z-o/(4z)$ 且 (6)(7) 在 $f$ 中至多一次、(8) 至多二次，
三者都在 $\mathbb Q[z,o,Y]$。只有原已付 $z$ 和有理常数参与正清。
引入独立形式 $\theta$，按升幂基取八阶矩阵
$$
 {\cal S}(\theta):(a,b)\longmapsto a\widetilde G+
                 b(\widetilde F+\theta\widetilde H),\quad
 \deg a\le4,\quad\deg b\le2,\quad\deg\operatorname{out}\le7 .
$$
它的列明确为 $Y^j\widetilde G,\ 0\le j\le4$ 和
$Y^j(\widetilde F+\theta\widetilde H),\ 0\le j\le2$。
因此
$$
 \boxed{\det{\cal S}(\theta)=R_0(z,o)+\theta R_1(z,o)+
                           \theta^2R_2(z,o)+\theta^3R_3(z,o).} \tag{9}
$$
用 $\operatorname{adj}({\cal S}(\theta)) e_0$ 作前五/后三系数，
得到 $\det{\cal S}=a\widetilde G+b(\widetilde F+\theta\widetilde H)$ 的普通恒等。
在实际 $Y=U$ 并取各 $\theta$ 系数，即给四项全部原乘子。
即使实际最高次降头或出现多重根，仍是相同的普通归属。
反向不以四个投影行代替原 $G,F,H$ 或其余实际来源。

$R_0$ 确实为非零有理多项式。只为证明这一常系数事实，取
$z=2,\ o=-16$ 模 5；此处 $4z$ 非零，且
$q=4,\ f=1,\ d=0,\ R=X=2,\ s=4,\ t=0,\ L=Y-1,\ J=Y$。
$V=Y^2,\ K=1-2Y$。
忽略正清的非零标量，(6)(7) 成为
$$
 g=3Y^3-3Y^2+2Y-1,\qquad
 p=2Y^5+3Y^4+2Y^3+2Y+2.
$$
在首一 $g$ 的商中 $Y^3=Y^2+Y+2$，
$Y^4=2Y^2+3Y+2,\ Y^5=4Y+4$，故 $p$ 的余式为 $Y(3Y+1)$。
$g(0)=g(3)=4$ 模 5，因此两者互素；三次、五次的最高项均保留。
故同一八阶行列式在该特化非零，$R_0\ne0$ 于 $\mathbb Q[z,o]$。

第三原父的顶次系数也确实提供不同的原投影多项式。
在 $o=0$ 的形式多项式中 $s=2,\ t=4$，直接置 $Y=0$，
(6)(7) 都为零，故 $o$ 整除 $R_0$。
为检查 $R_3$，仅作另一手工特化 $z=3,o=0$ 模5，$4z$ 仍非零。
$q=3,f=3,R=3,X=4,s=2,t=4,P=2$，
$L=2-3Y,\ J=4-2Y$，(6) 为 $2Y(Y-2)(Y-3)$。
按 (8) 得
$$
\begin{array}{c|ccc}
 Y&0&2&3\\ \hline
 L&2&1&3\\ J&4&0&3\\ V&4&2&2\\ N_m&3&4&0\\
 M_m&0&2&2\\ E'/P&2&4&2\\ K&0&2&3\\ H/P&1&1&1 .
\end{array}
$$
所以 $H$ 避开三根；$G$ 在无穷远没有根，因为其三次头非零。
在 (9) 中取 $\theta^3$ 即把后三列换成 $\widetilde H$ 的相应列；
按五次槽的同次补零不会产生与 $G$ 的公共无穷远根。因此 $R_3(3,0)$ 模5非零。
这些特化只证固定有理多项式的非零和不同原始因子行为，
并不证明在物理已付 $o$ 去除之后两式无公因子。

## 5. 整单自项零的纯权维数与其余原输入

$\mathbb Q[z,o]$ 的真非零式 $R_0$ 已在 $J_C^N$，故两纯权的每个残余泛点
至多有一个独立超越参数。还须控制有序 $U$，不能仅凭这个投影推全纯权维数。
在每个实存的纯权素点上，若 $X=0$，(3) 与 $b,U$ 的旧单位给 $B=f$。
这时也有 $n_B=0$，双自项一元稿的手核非零 P2 已使该处所有纯权代数于 $\mathbb Q$，
无需预报双自项计算会得单位理想。
若 $X\ne0$ 且 $q\ne0$，(6) 的三次头为 $qX$；
若 $X\ne0,q=0$，则二次头为 $-2sX$，而 $s=L(U)=cW(W-U)$ 为旧单位。
两种情形 $U$ 都代数于 $\mathbb Q(z,o)$ 的该点函数域。
随后 (2)–(5) 依序给 $W,b,c,n_m,M,B,C,T$，以及
$l=T/(bc)$ 与 $d_{\rm ev},S_{\rm ev}$ 的原模型。
因此整个单真实自项零纯权 locus 每个不可约分量的超越度 $\le1$，
超过一维的纯权分量已排除。与此维数论证并行，(2)–(9) 对含 nil 的底环都是普通原父式；
维数计数本身没有把原平方厚度换成约化方程。

若用 $(z,o,U)$ 表示原输入，按 (2) 的原 $W$ 支撑、(3)(4) 及 $T$ 恢复
$D,d,F$ 和两节点，继续保原全 P/N/mean、十五 Gram、两 second-Gram、
原 $M_B,M_C$ 支持图、固定核 $K_A$ 及全部实际条件。
恢复质量可用
$b=(s-qW)/(U(U-W)),\ c=(s-qU)/(W(W-U))$，其每个评价分母由 (2) 已付；
回到任意实际物理列时仍保 $m,\gamma,\kappa$ 和自由忠实
$\lambda^2-\kappa_\sharp/\kappa$，原 firstjet 的 $\delta_{\rm raw}=m\lambda\delta_\sharp$
及 $\Psi_o\delta_\sharp$ 的一次来源照列。
(6)–(9) 为新供进一步双变量消元的真实输入；
没有把一个公共必要结式或两次有限域手算升级为整个 $J_C^N$ 已空。
交换 B,C 后得到另一个实际自项零面的同一结论，
因为 $\Xi$ 对称且交换将 $\mathcal D$ 乘已付 $(u/v)^2$。
