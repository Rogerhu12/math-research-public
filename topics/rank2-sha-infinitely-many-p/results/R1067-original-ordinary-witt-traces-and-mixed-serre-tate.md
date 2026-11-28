# R1067续：普通反位的完整Witt迹与真实Serre–Tate混合读者

本卷续[§§112–120](R1067-original-fixed-source-arithmetic-and-divided-power-traces.md)，原曲线、原源、完整权与精度沿用。没有把新的局部读数当作主目标已完成。

## 121. 普通反位的三条完整Witt迹及全有限轨道消元

**已证明。** 假设$p>211$在原固定正规域$M$完全分裂，
并且$\Sha(E_{17}/\mathbb Q)[p^\infty]$无限。
本节从(BU2)的同一两变量全源出发，
在逆Tate分量的另一个普通位给三条完整必要零；
保留真实第二Witt坐标及其平方，再用同一AS曲线的有限留数
消去整个移动轨道。
没有把某一最高列或某个合法换框单独当成完整约束。

### 121.1 物理运输、反位及整对数

先在$E_{17}$执行(BT5)、(BU2)的原Kummer与射线操作。
随后使用同一$\theta^6=17$及全部同步标记把曲线运至$E_1$。
在本节完全分裂位，这些数据都在同一未分歧整环中。
准确尺度为
$x_{17}=\theta^2x_1$、$y_{17}=\theta^3y_1$、
$X_{17}=\theta X_1$、$D_{17}=\theta D_1$。
$F_k$相应乘$\theta^k$；
第二Witt坐标还可多出一个共同$b\,u_R$，
下文完整三行的三角变换处理它。
不能把一般$\theta$当作Teichmüller常数。

在实际反位，记$\alpha$为分离CM同源、
$\beta=\bar\alpha$为真实Frobenius同源，$\alpha\beta=p$，
并固定$a=\alpha\bmod p=a_p(E_1)\in\mathbb F_p^\times$。
整个$M$完全分裂保证原驯点在两个同源下固定。
$1-a$是单位：若$a_p\equiv1\pmod p$，
Hasse界在本范围迫$a_p=1$，与$E_1$的有理六挠矛盾。

设$f=D\log M$，原$M(-P)=M(P)^{-1}$使$f$偶且$f(O)=0$。
第一野层群环为
$\mathbb F_p[x,y]/(x^p,y^p)$，
$x=G_F-1$是formal野方向，$y=G_E-1$是étale方向。
对$j=p-3,p-2,p-1$，
$$
       x^{p-1}\bigl(\log(1+y)\bigr)^j\,I^3=0 .
$$
这里$\log$只取次数$p-1$的有限截断。
$x^{p-1}$是真formal野范数；连同原formal驯平凡分量，
它将全部primitive formal点的乘积准确变为
$M(\beta^2V)/M(\beta V)$。
原(BT6)给两个完整核范数和常数一；
没有删另一$p$位或原$103^2-103[g_{103}]$。

Frobenius平方减Frobenius在当前逆Teich行上的
半单部分为$a^2-a$，余部为野幂零，所以可逆。
去完整Euler单位后，三测试的原乘积在真实未分歧域中为$p$次幂。
这里限制无核不能靠除未分歧次数：
总局部扩张阿贝尔，驯惯性中心元素在$\mu_p$上非平凡，
Sah引理和inflation–restriction使未分歧域的
$K^\times/(K^\times)^p$限制单射。
其单位对数因此属于$p^2$。

用实际Frobenius提升定义
$$
       G_M=\frac1p\log\frac{M^p}{\beta^*M}\pmod p .
$$
于是
$$
   DG_M=f-a^{-1}f^p,\qquad
   D^{p-1}f=af-f^p,\qquad
   \boxed{G_M=a^{-1}D^{p-2}f.}                              \tag{CK1}
$$
最后等式包含完整主部核验。
在每个原驯点取中心参数$v$，
$\beta^*v=v^p+p h(v)$且$h(0)=0$；
故$G_M$约化后的极阶至多$p-1$。
右端有相同导数和同一极阶界。
差被$D$杀，其$p$次根无极，只能为常数；
原奇性使常数为零。

### 121.2 真AS图的最高三列及真实Witt坐标

令$H=D-xJ$、$J=\partial_Z$，
$G=D^{p-2}x$。
同一分离同源的实际图为
$$
   S\longmapsto(\alpha S,Y=K_\alpha(S)),\qquad
   Y^p-aY=G(\alpha S),\qquad D_{\rm up}=aH.
$$
在核$E[\alpha]$上，平移使$Y$加$t_R$，
$t_R^p=at_R$；这是真椭圆核，而非任意AS插值。

令
$$
 K_t=X_t-\frac{y+y_t}{x-x_t},\qquad
 f_m=-\sum_t I_tX_t^mK_t\quad(m=0,1,2).
$$
$f_0=f$。
把上层$f(S)$写为唯一$Y$次数小于$p$的函数$F$，
则最高三列是
$$
 [Y^{p-1-m}]F=-\frac{\alpha}{a}f_m,\qquad m=0,1,2.           \tag{CK2}
$$
第一列由真实$\operatorname{Tr}_\alpha f=\alpha f$
及$\operatorname{Tr}Y^{p-1}=-a$准确给出。
其它两列可在每个实际驯点用唯一选中原页的
$1-(Y-X_t)^{p-1}/a$核定全部极部。
在$O$图$V=Y+y/x$中系数正则；
换图的附项只涉及$(y/x)f_1$、$(y/x)^2f_0$，
因$f_1$奇且$O$处无极、$f_0$至少二阶而正则。
剩余常数在$m=1$由奇性消去，
在$m=2$由两个非平凡$\mu_6$权消去。
这保留原两个$\varepsilon$分支，未先删一个常数列。

令$R_2\in E[\alpha^2]$本原，$R=pR_2$、$P_1=\alpha R_2$。
原野作用为$(1+p)[d]R_2=[d]R_2+dR$，
所以在这个唯一有限$Y$展开上
$\log G_E=d\,t_RJ$；
不能把它当作全域乘法导子。
(CK1)、(CK2)及三个非零阶乘给三行
$$
 \sum_d d^{-k}H^{p-2}B_k(dP_1,Y_d)=0,\quad k=1,2,3,
$$
其中
$B_1=f$、$B_2=f_1-Yf$、
$B_3=f_2-2Yf_1+Y^2f$，$Y_d=K_\alpha([d]R_2)$。

对每个$R\in E[\alpha]^\times$，定义真实整第二位
$$
 u_R=\operatorname{red}(pX(R)),\qquad
 e_R=\operatorname{red}\frac{pX(R)-[u_R]}p .
$$
规范自然提升在étale$p$挠上可有$p^{-1}$极；
这里没有把$X(R)$本身非法约化。
实际$K_{p+1}(R)=-pX(R)$给
$u_R=-t_{\beta R}\ne0$、$u_R^p=au_R$。
若$q_d=(d^p-d)/p$，则原Teich提升满足
$$
 Y_d=dY_1+K_d(P_1)+q_dt_R,\qquad
 e_{dP_1}-d e_{P_1}=K_d(P_1)+q_dt_R .
$$
两者差为同一个$dC$。
用完整低行作三角消元，即可把全部$Y_d$换成$e_{dP_1}$；
不能逐点任意挑第二位。
真实未分歧Frobenius还给
$$
       e_R^p-ae_R-G(R)=\kappa u_R,\qquad
       \kappa=(\alpha-[a])/p\bmod p .                       \tag{CK3}
$$

最后用原(CA2)完整加法律，
$B_2=-\frac12\sum I_t\tau_{-\widetilde T_t}^*F_2$、
$B_3=\frac13\sum I_t\tau_{-\widetilde T_t}^*F_3$，
以及$B_1=\sum I_t\tau_{-\widetilde T_t}^*F_1$。
$\mu_6$在$u_R,e_R$上为$u^{-1}$，
$H^{p-2}$的真实权使留下的原分支为$\bar\varepsilon$。
因此得到三条完整必要零
$$
 \boxed{\quad
 \sum_{R\in E[\alpha]^\times}u_R^{-k}
     \sum_t\bar\varepsilon(t)\,
          H^{p-2}F_k\bigl((R,e_R)-\widetilde T_t\bigr)=0,
       \qquad k=1,2,3 .
 \quad}                                                       \tag{CK4}
$$
$F_1=Z$、$F_2=Z^2-x$、$F_3=Z^3-3xZ-2y$。
全部原标记、Fermat补项及第二Witt位已经包含在(CK4)。

### 121.3 同一AS曲线的完整留数插值

以下有限消元完全不使用任意猜测的Witt有理插值。
定义$F_n=(H+Z)^n1$。
在$O$图$V=Z+y/x$，$F_n$至多有简单极，
其相对$\omega$的留数是
$\Pi_n(V)=nV^{n-1}+\text{低次项}$。
可由特征零的
$\sigma(z)^{-1}(\partial_z+v)^n\sigma(z)$逐项核定；
$V-v=\zeta(z)+y/x$在$O$正则且为零。
递归减去低阶$F_m$的整线性组合，
对$1\le n<p$取得$p$整的$B_n$，准确满足
$$
              \operatorname{Res}_{O}(B_n\omega)=nV^{n-1}.
$$
递归只除$1,\ldots,n-1$，均为$p$单位；
未在$n=p-1$时使用可能带$p$分母的$\sigma$级数顶常数。

给核上质量$b_R$，延长$b_O=0$，并假设$\sum_Rb_R=0$。
$u(E[\alpha])$是一条$\mathbb F_p$直线，
所以唯一插值多项式可写为
$P_b(u)=\sum_{i=1}^{p-2}b_i u^i$：
$O$值去掉常数，总和去掉$u^{p-1}$项。
置
$$
 \mathcal H_b(T)=
   \sum_{i=1}^{p-2}
       \frac{a(-a)^i b_i}{i+1}
       \left(
          B_{i+1}(\alpha T,K_\alpha(T))
            -B_{i+1}(\alpha O,K_\alpha(O))_{\rm lim}
       \right).                                             \tag{CK5}
$$
$O$处写的是实际AS图的有限极限。
在$T=R$处，下层微分拉回为$a\omega$，
而$V=-u_R/a$；
故(CK5)的唯一简单极留数准确为$b_R$。
在$O$处该留数为零且已归一$\mathcal H_b(O)=0$。
椭圆曲线上有这些简单极和归一的函数唯一，故没有额外自由项。

当$b_R=u_R^{-j}$、$j=1,2,3$，
由$u_R^{p-1}=a$，
$$
 \mathcal H_{u^{-j}}
      =C_jB_{p-j}(\alpha T,K_\alpha(T))+\text{常数},
 \qquad
 C_j=\frac{(-1)^{p-j-1}a^{p-j-1}}{p-j}.                     \tag{CK6}
$$

### 121.4 全部第二Witt修正都留下的三式

定义原完整有限轨道函数
$$
 S_j(T,Z)=\sum_{R\in E[\alpha]^\times}
                  u_R^{-j}F_j((R,e_R)-(T,Z)).
$$
使用(CK5)的同一真实质量，有以下精确式，等号允许一个
与$T,Z$都无关的标量：
$$
 \boxed{\begin{aligned}
 S_1&=-\mathcal H_{u^{-1}},\\
 S_2&=2Z\mathcal H_{u^{-2}}
                         -2\mathcal H_{u^{-2}e},\\
 S_3&=-3F_2\mathcal H_{u^{-3}}
       +6Z\mathcal H_{u^{-3}e}
       -3\mathcal H_{u^{-3}(e^2+x_R)} .
 \end{aligned}}                                               \tag{CK7}
$$
所有出现的质量都总和为零，由原$\mu_6$权逐个验证，
所以(CK5)确实适用。

证明只比较完整留数。
左边在$T=R$处的留数为
$-j u_R^{-j}(e_R-Z)^{j-1}$。
右边前两式显然相同；
第三式在该点给
$$
 -3u_R^{-3}(Z^2-x_R)+6Z u_R^{-3}e_R
                  -3u_R^{-3}(e_R^2+x_R)
       =-3u_R^{-3}(e_R-Z)^2 .
$$
其中$x_R$项不可省去。
在$O$纤维，$\mathcal H_b(O)=0$使右边各项正则，
左边亦正则。
差因而是整个$E^\natural$上的正则函数，竖次数至多二。
原(CG12)后的次数引理在次数小于$p$时使它只能为常数，
得到(CK7)。

平移不变性给$H_T^{p-2}$与作用于差点的$H$只相差共同号。
于是(CK4)等价为
$$
       \sum_t\bar\varepsilon(t)
                  H^{p-2}S_j(T_t,X_t)=0,\qquad j=1,2,3.     \tag{CK8}
$$
(CK7)中的常数被该导子杀掉。
这一步消除了整个移动$R$轨道，
而且保留两个真正的Witt质量
$u^{-3}e$及$u^{-3}(e^2+x_R)$。

特别，$H^{p-2}S_3$的$Z^2$最高系数准确为
$$
       -a^{-4}
           (H^{p-2}B_{p-3})(\alpha T,K_\alpha(T)).           \tag{CK9}
$$
因为$C_3=a^{-3}/3$，
完整链式导数另乘$a^{p-2}$。
这只识别最高系数，不能删除(CK7)其它两项。

合法换框$e_R\mapsto e_R+b u_R$按Appell恒等式
将$S_j$三角地变为低阶$S_l$之和，另加常数$S_0=p-1$；
(CK8)不变。
若先消去$e(u)$的一次项，$\mu_6$使剩余指数从$7$起，
而$x(u)$指数为$2\bmod6$。
因此$\mathcal H_{u^{-3}e}$只用到$B_{p-8}$；
$\mathcal H_{u^{-3}(e^2+x_R)}$中最高的绕回项是旧
$\mathcal H_{u^{-1}}$，其余只用到$B_{p-7}$。
这个六次间隔也不意味着最高列独立消失。

当前须比较的是整个(CK7)–(CK8)，而不是单独(CK9)。
原倒数目标的普通函数仍是
$j_p=-D^{p-2}x^{(p-3)/2}$（§119同一规范）；
尚未证明(CK8)会杀其完整原标记读数。

## 122. 真Serre–Tate混合邻点、水平Witt提升与三条原ε迹

**已证明。** 本节在§121的同一普通设置中，使用原完整二变量类的另一正式方向，得到三条新的完整必要零。第二Witt位始终为实际$p^2$点给出的$e_R$；不以任意AS根替代它。所获三行本身还未强迫R1073的整个固定曲率母量消失。

### 122.1 原层、实际范数及保边界的绝对微分

设$p>211$，在原标记正规域$M$完全分裂。原曲线普通；完整(BT5)中的可逆因子$103^2-103[g_{103}]$先除掉，再沿同一个$\theta_6^6=17$运输原单位、标记及微分：
$$
 (x,y)\longmapsto(\theta_6^2x,\theta_6^3y),\qquad
 \omega_{17}=\theta_6^{-1}\omega_1,\qquad X_{17}=\theta_6X_1.
$$
以下都在$E_1:y^2=x^3+1$上。令$\alpha$为分离CM商、$\beta=\bar\alpha$为坐标Frobenius，$a=\alpha\bmod p=a_p(E_1)\bmod p\ne0,1$；这里$a$表示分离商$\alpha$的约化，不表示$\beta$的约化。$a\ne1$也直接由$E_1(\mathbb Q)$的六挠点及$p\equiv1\bmod6$、Hasse界得到。Igusa基在未分歧基变换后固定；若基变换次数含$p$，沿§109已付的$H^1_{\rm unr}=0$限制单射运输原零，不能除该次数。

在实际第二层写形式点$P_2=\zeta_{p^2}$、étale点$R_2=1/p^2$，令$l=G_F$只动formal方向、$e=G_E$动étale方向，$\mathfrak J=(l-1,e-1)$。原角投影保全部étale标签。通常全$\Sha[p^\infty]$无限时，(BU1)–(BU2)给原Kummer类
$$
 r_2=e_\omega M(P_2+R_2)
 \in(\mathfrak J^3+p\mathfrak J^2)\mathcal P_2
      \pmod {p^2\mathcal P_2}.                         \tag{CL1}
$$
$\mathcal P_2$为原第二层Kummer乘法模，式中使用其加法记法。这里真实生成子满足已付的$\mathfrak J+p$比较，$d\equiv1\bmod p^2$的残项消失；没有把系数截断零改写成$I^3H^1$。

对$s_0\in\mathbb F_p$置
$$
 h_{s_0}=l^{s_0}e,\quad N_h=\sum_{i=0}^{p-1}h_{s_0}^i,\quad
 L=\sum_{k=1}^{p-1}\frac{(-1)^{k-1}}k(l-1)^k.
$$
取$j=0,1,2$、$r=p-1-j$。因$N_h(h-1)=0$、在$N_h$后$e-1$化为$l^{-s_0}-1$，且$(l-1)^p\in p(l-1)$，(CL1)逐项给
$$
 N_hL^r r_2\in p(l-1)\mathcal P_2+p^2\mathcal P_2.    \tag{CL2}
$$
右边特意只保纯formal的$l-1$；不能把étale野作用也当作固定未分歧系数。

令$S=\zeta_{p^2}-1$、$t=(1+S)^p-1$，则
$$
 v_S(p)=e_0=p(p-1),\quad
 v_S(\mathfrak D)=2e_0-p>e_0+1,\quad
 lS-S=(1+S)t.
$$
$l$固定未分歧系数；整单位$V$满足$d\log(lV/V)\in S\Omega$。所以(CL2)的真实绝对$d\log$落在$pS\Omega$，$p^2$误差也在所需边界之外。

为核查微分的另一项，暂把$S,t$视为独立变量。实际和写为
$$
 \sum_{A,B\in\mathbb F_p^\times}[A]^{-1}
 \sum_{i,k} b_k\log M\!\left(
 \operatorname{formal}\big((1+S)^{[A]}(1+t)^{[A](is_0+k)}\big)
 +[B]/p^2+i[B]/p\right),                            \tag{CL3}
$$
$b_k$是$L^r$的真实系数。此式只作对数微分，不声称每一对数可独立整除。
$\partial_t$在$(0,0)$产生的$k$次数至多一，被$r\ge2$的$L^r$杀掉；又$t'=p(1+S)^{p-1}$。故固定$t$的$D_S=(1+S)\partial_S$仍在$pS\Omega$，其链式因子$[A]$准确抵消外面的$[A]^{-1}$。

### 122.2 真实核图与可下降的整移动截面

实际核为
$\langle(\zeta_p^{s_0A},B/p)\rangle$。记$d=s_0A/B$。
在以$(q,1)=0$记号表示的Serre–Tate extension中，真实商为
$$
 G(1)\longrightarrow G(q'),\qquad(x,y)\longmapsto(x,py),
 \qquad q'=\zeta_p^d.
$$
在$q=(1+v)^p$的覆盖上，定义真$p$截面及其formal差
$$
 e_B(v)=((1+v)^{[B]},[B]/p),\qquad
 s_B(q)=e_B(v)-\operatorname{formal}((1+v)^{[B]}).
$$
$v$的$\mu_p$ deck作用使两项都增加同一个
$\operatorname{formal}(\xi^{[B]})$，因此其差由fpqc下降给出整截面$s_B(q)$。商点准确是
$$
 s_B(q')+\operatorname{formal}((1+S)^{[A]}).
$$
核范数的原函数是prime-to-$p$除子唯一提升的$M_q$；中心$\alpha T=T$，核按$\pm$配对给$M_q(O)=1$。不能换成另一个拥有相同约化除子的函数。

令
$$
 f_B(q,X)=D_X\log M_q\big(s_B(q)+\operatorname{formal}(1+X)\big),
 \qquad D_X=(1+X)\partial_X .
$$
$B\ne0$，故这是整函数。真实$l$在商上加
$\operatorname{formal}((1+t)^{[A]})$。由§117所用的少于$p$项截断对数，
$$
 \frac{L^r}{\ell_{<p}(t)^r}
   =[A]^rD_X^r+O(t^{p-1}).                          \tag{CL4}
$$
这里$v_S(t)=p$，所需$j p\le2p<p(p-1)$。除去共同整因子后，(CL2)的$pS$边界恰给
$e_0+1-rp=jp+1$，故包括$S^{jp}$在内都可读取。约化$t=S^p$，得到
$$
 \sum_{A,B}A^rD_X^r
 f_B\big((1+S^p)^d,(1+S)^{[A]}-1\big)
       =0\pmod {S^{jp+1}}.                          \tag{CL5}
$$
取$S^{jp}$系数对$s_0$的最高$j$次项。其系数为$D_q^j/j!$，
而$A^{r+j}=A^{p-1}=1$、$\sum_A1=-1$；$j!$可逆。因此
$$
 \boxed{\quad
 \sum_{B\in\mathbb F_p^\times}B^{-j}
   (D_q^jD_X^{p-1-j}f_B)(1,0)=0,\qquad j=0,1,2 .
 \quad}                                             \tag{CL6}
$$

### 122.3 真实水平提升及实际第二Witt位

此段用$\vartheta=\log q$作特征零有限jet参数。Katz,
*Serre–Tate local moduli*，Theorem 4.3.1–2（印本p.176）给Igusa框架
$\omega_0$及水平unit-root类
$\eta_{\rm ur}=\operatorname{Fix}(T_pE(k)^\vee)$，满足
$$
 \nabla\omega_0=\eta_{\rm ur}\otimes d\vartheta,\qquad
 \nabla\eta_{\rm ur}=0.
$$
参见作者原文
[Serre–Tate local moduli](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf)。
以$H_0,J_0$为对偶，真实群型连接的水平场$\mathcal T_\vartheta$满足
$$
 [\mathcal T_\vartheta,H_0]=0,\qquad
 [\mathcal T_\vartheta,J_0]=-H_0.                    \tag{CL7}
$$
$e_B(v)^\natural$是特征零真$p$挠点的唯一挠提升，因此水平。从它减去
$\exp(H_0[B]\vartheta/p)$，投影恰为$s_B$，增加速度$-[B]H_0/p$；
再加恒竖向$-[B]J_0/p$，由(CL7)增加速度$+[B]H_0/p$，两项严格抵消。
这得到投影为$s_B$的真实水平提升。沿formal变量再加
$\exp(H_0\log(1+X))$，仍因$H_0$水平而保持水平。

这里使用的formal提升也可在整模型中验证。把$E^\natural$限制到每个
对角化的$\mu_{p^n}$：在仿射基上先取Ga截面；若群余循环为$c(x,y)$，
在第二变量取常系数Reynolds投影$\Lambda$，则
$b(x)=\Lambda_zc(x,z)$满足
$c(x,y)=b(x)+b(y)-b(xy)$。修正截面后得到群劈分。
$\operatorname{Hom}(\mu_{p^n},\mathbb G_a)=0$保证唯一及逐级相容，
从而给真$W[[X]]$提升；并未假设特征零指数的所有系数自动整。

在短模型$E_A:y^2=x^3+Ax+1$中，$A$与$\vartheta$同为versal参数，
其$\mu_6$原始三次权相同，所以
$$
 A=a_1\vartheta+O(\vartheta^4),\qquad a_1\in W^\times.
$$
Igusa微分与$\omega_A$的比为权零单位，前两Taylor系数为零。
中心$\eta_{\rm ur}$是另一个CM特征线，故
$$
 H_0=hH,\qquad J_0=cJ,\qquad h,c\in W^\times,\qquad
 H=D-xJ,\quad J=\partial_Z.
$$
原(CG12)还给$h=a_1c/6$；本节保留这些实际单位直到最后消去。

水平$s_B$在中心的坐标为
$Z=X_R-c[B]/p$。它确实整：$s_B$的$x$坐标对$\vartheta$的导数整，
而(CG11)中$Z$的系数$2a_1C_{01}y_R$是单位（非零$p$阶点不是二挠点），
其余项整。沿§121的同一个étale标签写$u_R=B u_0$，于是
$c\equiv u_0\bmod p$，并且约化中心坐标准确是
$$
 Z=e_R+b_0u_R,\qquad
 b_0=\frac{[u_0]-c}{p u_0}\bmod p.                  \tag{CL8}
$$
$e_R$始终为§121从实际$p^2$点读出的第二Witt坐标。$b_0u_R$只是同一个
水平框架造成的共同平移，不是可独立选择的AS根。

### 122.4 将混合导数化回原三条全迹

由(CL7)、原(CG13)–(CG14)，对$j=0,1,2$有
$$
 (D_q^jD_X^{p-1-j}f_B)(1,0)
 =h^{p-j}a_1^j c_j
   \sum_t I_t H^{p-1}F_{j+1}
       \big(\widetilde R_{b_0}-\widetilde T_t\big),
 \qquad
 (c_0,c_1,c_2)=\left(1,\frac1{12},\frac1{108}\right).
                                                            \tag{CL9}
$$
其中$\widetilde R_{b_0}=(R,e_R+b_0u_R)$，
$\widetilde T_t=(T_t,X_t)$。$j=0$的原函数就是
$D\log M=\sum I_t\tau_{-\widetilde T_t}^*Z$；
二阶(CG12)余项含$J(D\log M)=0$，因此没有遗漏的竖导数。
此处所有共同单位仍是实际微分和Igusa框架的单位。

把(CL9)代入(CL6)，按完整$\mu_6$作用取原字符。
$u_R$的权为$-1$，$F_k$为$-k$，$H^{p-1}$为零权；
两支中只留下原$\varepsilon$支。由此得到
$$
 \sum_t\varepsilon_t
 \sum_{R\in E[\alpha]^\times}
 u_R^{1-k}H^{p-1}F_k
      (\widetilde R_{b_0}-\widetilde T_t)=0,
 \qquad k=1,2,3.                                  \tag{CL10}
$$

接着使用全$E^\natural$上的点态恒等式
$$
 \boxed{\quad
 (a-H^{p-1})F_k(P,Z)
   =a^{1-k}F_k(\operatorname{Fr}P,aZ+G(P)),
 \qquad G=D^{p-2}x,\quad 0\le k\le3.
 \quad}                                             \tag{CL11}
$$
为证(CL11)，先限制到真AS椭圆图
$Z^p-aZ-G(P)=0$。其$\alpha$拉回把下层不变微分变成$a$倍上层微分。
$F_k\omega$在每个原核点的简单极留数为$k\,t_R^{k-1}$，
且$t_R^p=a t_R$；Cartier逐留数取$p$根给因子$a^{1-k}$。
差是全纯微分，其$\mu_6$权排除额外常数；$k=0$另由$C\omega=a\omega$。
用
$C(f\omega)^p/\omega^p=af-H^{p-1}f$
得到图上的恒等式。最后按$Z\mapsto Z+v$的Appell展开，
从$k=0$起逐阶把它延伸至全部纤维，得到(CL11)。
此论证保留了普通Cartier常数列。

真实第二Witt标记满足
$$
 \beta^\natural(R,e_R+b_0u_R)
   =(\beta R,e_{\beta R}+b_0u_{\beta R}-\kappa u_R),
 \qquad u_{\beta R}=a u_R,\qquad
 \beta^\natural\widetilde T_t=\widetilde T_t.
$$
把(CL11)代入(CL10)，再按$R\mapsto\beta R$重标。
最高$F_k$项的系数分别为$a$与
$a^{1-k}a^{k-1}=1$；其余Appell项准确是更低的
$u_R^{1-l}F_l$完整行。由于$a-1$可逆，按$k=1,2,3$递推可去掉
$H^{p-1}$；共同$b_0u_R$也按同一三角展开消去。最终得到
$$
 \boxed{\quad
 \sum_t\varepsilon_t
  \sum_{R\in E[\alpha]^\times}u_R^{1-k}
     F_k\big((R,e_R)-(T_t,X_t)\big)=0,
 \qquad k=1,2,3 .
 \quad}                                             \tag{CL12}
$$

这是原通常全$\Sha$坏所强迫的三条完整必要零。它们与§121的反位
$\bar\varepsilon\,H^{p-2}F_k$行使用不同的正式方向；两者都保实际$e_R$。
(CL12)没有把真实Igusa参数替成物理$\tau=1/\sqrt{x}$，也没有付出
R1073固定倒数权的完整跨字符比较；后者继续是未完成的主桥。

## 123. 真二层Wiles全配对、倒数测试的抵消与原混合高槽

**已证明。** 本节给真实二层局部符号的完整比较和一条测试路线的排除。对全部好惰性$p>211$，原通常全$\Sha$坏条件强迫
$$
 [s^{p^3+p^2-2}]D\log M_\theta(P(s))=0\pmod p,
 \qquad\text{等价地}\quad B'_{p^2+p+1}=0.            \tag{CM1}
$$
这里$s$是原严格Lubin–Tate参数，$M_\theta$是同一个原Robert单位，
$B'$沿§109的$-T$相位。本节从真实第二层局部符号证明(CM1)，保全部野和、
角权、外嵌入与除$p^2$的精度。(CM1)亦已由§117.7的三条中间完整迹蕴含；下文不是将它登记为独立加强。同时证明：属二倒数点$Q(P)-R_-$这个
看似自然的测试在原五槽下实际自动为零，不能用它强迫固定全标记曲率数。

### 123.1 原两层点、完整六行及真实局部符号

置$q=p^2$、$b=q-1$、$\pi=-p$、$\Phi=\mathbb Q_{p^2}$、
$k=\mathbb F_q$、$\Delta=\mu_b$。沿原$\theta^6=17$运输$M$到$E_1$，
记$M_\theta$；$\theta\in\Phi$，原(BT6)给严格范数恒等式
$[\pi]_*M_\theta=M_\theta$。实际相容点取$Q_j=(-1)^jP_j$，
因此$Q_2$就是原(BU3)的阶$p^2$点。严格参数及微分满足
$$
 [\pi]s=\pi s+s^q,\qquad \omega=\ell'(s)\,ds,\qquad
 \ell'(s)\equiv1\pmod p.
$$
写$s_j=s(Q_j)$、$v=s_2^b$。由$s_1=s_2(v-p)$及$s_1^b=p$，
$$
 L=\Phi(s_2)^\Delta=\Phi(v),\qquad
 F(v)=v(v-p)^b-p=0.                                 \tag{CM2}
$$
$F$为$q$次Eisenstein多项式，$G=\operatorname{Gal}(L/\Phi)\simeq k^+$。
$z\in k$用$u=1+p[z]$提升，$[z]$为Teich提升或零。
原$\mathfrak f=34\delta$层只添次数素于$p$的未分歧扩张；
其剩余群阶仅含$2,3$，故已知Kummer零限制后可用范数除单位退回$\Phi(s_2)$。

通常全$\Sha$坏时，取(BU2)–(BU3)的$k=1$，先除原完整可逆Euler
因子$103^2-103[g_{103}]$及$\varepsilon(p)^2(1+\omega_K)/6$。
对$w=\zeta u$，原两个一次行、三个二次行及常数行的$k$张成空间，
准确对应原单位$M_\theta([w]Q_2)$的权
$$
 \zeta^{-1}\cdot1,\quad
 \zeta^{-1}z,\quad\zeta^{-1}z^p,\quad
 \zeta^{-1}z^2,\quad\zeta^{-1}z^{p+1},\quad
 \zeta^{-1}z^{2p}.
$$
这是原圆/反圆坐标的模$p$线性部由$z,z^p$张成、且$2$可逆的直接结果。
把外$\mathcal O$通过非平凡嵌入$\sigma$与LT Tate模配对后，
$\zeta^{-1}$成为$\zeta^{-p}$，五个非恒指数仍是
$$
 \mathcal L=\{1,p,2,p+1,2p\}.
$$
可用实际整权$\zeta^{-p}[z]^l/\bar u$提升：最终在$E[p^2]$中乘$p$
再读取$E[p]$，所以提升差不改变最后的模$p$符号；完整$\bar u$不得先丢。

在$C_1:v_C^2=\lambda^6+1$的原$\infty_-$支取
$\lambda=\sqrt{x}\sim s^{-1}$，
$Q(P)=(1/x,y/\lambda^3)$、$R_-=(0,-1)$。
真实形式点$B(P)=Q(P)-R_-$在$s=0$有二阶零。
记
$$
 h(s)=-\log_E B(P(s))=I_1(\ell(s)),\qquad
 a(s)=D\log M_\theta(P(s))=\sum_{n\ge0}a_n s^n.
$$
$D$以真实$\omega$为单位，故$a(s)\in\mathcal O[[s]]$。
对每个$\zeta u$，Coleman输入仍是同一严格范数系
$M_\theta\circ[\zeta u]$，其不变导数乘$\zeta u$。

使用Wiles, *Higher explicit reciprocity laws*,
Ann. of Math. **107** (1978), 235–254,
[期刊出处](https://annals.math.princeton.edu/1978/170-2/p04)；
所用规范可直接见Venjakob,
*Explicit reciprocity laws in Iwasawa theory* (2024),
[Theorem 4, p.10](https://www.mathi.uni-heidelberg.de/~venjakob/papervenjakob/explizitreciprocityLaw.pdf)。
对于真实范数相容Coleman单位$g$及$\xi\in F(s_2\mathcal O)$，
符号的$s_2$坐标是
$\pi^{-2}\operatorname{Tr}(\log_F\xi\,D\log g(s_2))$。
此处$B(s_2)\in F(s_2^2\mathcal O)$，满足所需条件；
所有外$\mathcal O$权按双线性逐项作用。

令$r=q-p$，$e_i$抽取$s$指数模$b$等于$i$的全$\Delta$分量，定义
$$
 A(V)=\sum_{j\ge0}a_{p-1+jb}V^j,\quad
 H(V)=s^{-r}e_rh(s),\quad
 r_u(V)=\frac{[u]s}{s},\quad V=s^b.
$$
$r_u\in\mathcal O[[V]]$，$v_u=v\,r_u(v)^b$。先取原全部$\zeta$和，
再取$\Phi(s_2)/L$的真实$\Delta$迹，得到五个完整Wiles坐标
$$
 \boxed{\quad
 -\frac{b^2}{\pi^2}\operatorname{Tr}_{L/\Phi}
       \big(vH(v)S_l(v)\big),\qquad
 S_l(V)=\sum_{z\in k}[z]^l\frac{u}{\bar u}
          r_u(V)^{p-1}A(Vr_u(V)^b),
 \quad l\in\mathcal L .
 \quad}                                             \tag{CM3}
$$
$\zeta^{-p}$与链式导数中的$\zeta$恰抽$p-1$格；
$h$必须取$r=q-p$角，两角和为$b$，给出$v$。
两个$b$分别来自原完整角和及真实$\Delta$迹。
通常全$\Sha$坏时，(CM3)模$p$均为零。

### 123.2 真积分差、不同及全迹的$p^2$归一

置
$$
 J(s)=h(s)-\pi^{-1}h([\pi]s),\qquad J_r(V)=s^{-r}e_rJ(s).
$$
$B([\pi]s)$与$[\pi]B(s)$模$p$为同一个实际$q$次Frobenius；
其真群差的参数在$p s^2\mathcal O[[s]]$，群对数除$\pi$仍整。
故$J_r\in\mathcal O[[V]]$，不需要选择任意Coleman修正。

设
$$
 X=(v-p)^{1-p}A(v),\qquad
 Y_j=\frac{(e_rh)(s_j)}{s_1^r},\qquad
 \alpha_z=[z]^l u/\bar u.
$$
由$s_1=s_2(v-p)$，
$$
 Y_2=\pi^{-1}Y_1+(v-p)^{-r}J_r(v),\qquad
 vH(v)S_l(v)=pY_2\sum_z\alpha_z\gamma_zX.             \tag{CM4}
$$
$Y_1\in\mathcal O$：$B(s_1)$的赋值$2/b$超过LT对数保赋值界$1/b$；
抽$r$角再除$s_1^r$所得属于$\Phi$且赋值严格大于$-1$。
又
$$
 F'(v)=(v-p)^{b-1}(qv-p),
$$
所以$L/\Phi$的不同指数为$2q-2$。
由$v_L(X)\ge1-p$，得$\operatorname{Tr}X\in p\mathcal O$。
另一方面，把$(1+p[z])/(1+p[z]^p)$展开至$p^2$，
每个出现的Teich幂次都严格在$0$和$b$之间，因此
$\sum_z\alpha_z\in p^3\mathcal O$。
故(CM4)的$\pi^{-1}Y_1$整项在原模$p$符号中消失，剩下准确是
$$
 -\frac{b^2}{p^2}\operatorname{Tr}_{L/\Phi}
               \big(vJ_r(v)S_l(v)\big).             \tag{CM5}
$$

写$T_n=\operatorname{Tr}(v^n)$。由(CM2)的倒数多项式，
$$
 \sum_{n\ge1}\frac{T_n}{n}t^n
 =-b\log(1-pt)+
   \sum_{k\ge1}\frac{p^kt^{qk}}{k(1-pt)^{bk}}.       \tag{CM6}
$$
右边第二项在$n=qk+j$的贡献为
$n\,p^{k+j}\binom{bk+j-1}{j}/k$。
模$p^3$只有
$$
 T_1=bp,\qquad T_2=bp^2,\qquad
 T_{q+1}\equiv b(q+1)p^2
$$
可能非零；$T_q=bp^q+qp$已在$p^3$，$k\ge3$的估值也至少三。
对$P(V)=J_rS_l$，其常数在$p^2\mathcal O$：
$r_u(0)=u$，$\sum[z]^lu^p/\bar u$模$p^2$的每项仍是非零小幂次的Teich和。
下一段证明$P_1\equiv0\bmod p$。所以(CM5)精确约化为
$$
 \boxed{\quad -b^3(q+1)[V^q](J_r(V)S_l(V)) .\quad}    \tag{CM7}
$$
这里$p^2$分母是在真实全迹后才处理的。

模$p$写真实LT群律为$\mathcal F$，则
$$
 r_z(V)=\frac{\mathcal F(s,-z s^q)}s.
$$
每个非线性项$s^at^d$满足$a+d=1+bk$、$k\ge1$；
代入后是常数乘$z^dV^{d+k}$，线性部分为$1-zV$。
因此$r_z$的任意整数幂，以及
$r_z^{p-1}A(Vr_z^b)$的$V^j$系数，都是$z$次数至多$j$的多项式。
完整$\mathbb F_q$幂和逐格给
$$
 \operatorname{ord}_V S_l\ge b-l.                   \tag{CM8}
$$
特别$P_1\equiv0$，且(CM7)只读取$J_r$的$0$至$l+1$格。

### 123.3 真$p^2$除法误差及全部$p$根的消除

记$\tau=1/\lambda$、$c=c_p\ne0$。在特殊纤维，
$$
 dJ=(\tau-\tau^q)\,ds,\qquad
 dG(P)=c\,ds,\qquad dG(Q)=-c\tau\,ds.
$$
完美系数形式域中的微分核给
$$
 \bar J=-\frac{G(Q)+\tau^qG(P)}c+K(s)^p,             \tag{CM9}
$$
且$K$在原盘正则。这一根并非自由修正，甚至可以用同一真实除法式定全：
在$W_2$写
$$
 x([\pi]P)=x^q+pU_p(x)\pmod {p^2}.
$$
在$\pi_1$的étale部分，真$\Phi_C$由
$\Phi_C(\lambda)^2=x([\pi]P)$、$\Phi_C(\lambda)\equiv\lambda^q$唯一给出。
比较$Q\Phi_C$与$[\pi]Q$的横坐标及共同约化纵坐标，得到
$$
 \bar J=\frac{x^{-2q}U_p(x)+U_p(1/x)}
                  {2(y/\lambda^3)^q},\qquad
 U_p'(x)=-(1+x^3)^{(q-1)/2}.                        \tag{CM10}
$$
完整$U_p$由原$p$除法多项式模$p^2$决定，也由固定真倍点函数
$$
 d_2(x)=\frac{x(x^3-8)}{4(x^3+1)}
$$
的唯一方程决定：
$$
 U_p(d_2(x))-d_2'(x^q)U_p(x)
    =\frac{d_2(x^q)-d_2(x)^q}{p}\pmod p.            \tag{CM11}
$$
右边是真特征零有理式之整商。
若齐次解为$V(x)$，则$V(x)/(2y^q)$在$[2]$拉回下变为两倍；
若非恒，映射次数左边为四倍、右边不变，矛盾；常数解也只能零。
因此(CM11)确实唯一确定包括所有$p$幂项在内的$U_p$。
此外
$$
 M_p(P)^p=\frac{G(P)}c+\frac{U_p(x)}{2y^q},\qquad
 K=M_p(Q)+\lambda^{-p}M_p(P),                       \tag{CM12}
$$
右边第一式导数为零，故在完美基函数域中有唯一$p$根。

现在定义保实际微分的
$$
 \beta_l=s^{p-1}S_l(s^b)\,ds
  =\frac1b\sum_{\zeta,z}\zeta^{-p}z^l
        [\zeta(1+p[z])]^*(d\log M_\theta).           \tag{CM13}
$$
Cartier固定每条真实对数微分，对外权取$p$根。令$l'=pl\bmod b$，
仍属于$\mathcal L$，$D_0(V)=\sum a_{jb}V^j$，则
$$
 C\beta_l=\widetilde S_{l'}(s^b)\,ds,\qquad
 \widetilde S_{l'}(V)=\sum_z z^{l'}D_0(Vr_z^b),\qquad
 \operatorname{ord}_V\widetilde S_{l'}\ge b-l'.       \tag{CM14}
$$
$e_rK^p/s^r=(e_{p-1}K/s^{p-1})^p$；
由(CM8)，$q$格只可能碰到其中$V^{jp}$、$j=0,1,2$。
但
$$
 [V^{q-jp}]S_l=
       \big([V^{p-j}]\widetilde S_{l'}\big)^p=0,
 \qquad j=0,1,2,                                   \tag{CM15}
$$
因为
$p-1+b(q-jp)=p(1+b(p-j))-1$。
这是含$ds$的完整Cartier系数公式，不能少掉加一。
故(CM9)的整个$p$根在真实归一后的符号中消失。

再写$G(P)=cs+H_0^p$，$H_0$仅有简单极。
$\tau^qG(P)=cs\tau^q+(\tau^pH_0)^p$；
后者为正则根的$p$幂，已被(CM15)杀掉。
前者只含$s^{1+qk}$，其$r$角要求
$k\equiv r-1\bmod b$，最小$k=q-p-1$。
首指数$1+q(q-p-1)$严格超过$r+b(l+1)$，所以补偿项也全消。
(CM7)对倒数测试成为
$$
 \frac{b^3(q+1)}c[V^q]
       \left(\frac{e_rG(Q)}{s^r}S_l(V)\right)
 =\frac{b^3(q+1)}c
       \operatorname{Res}_O s^{-q^2}G(Q(P(s)))\beta_l. \tag{CM16}
$$
$r+p-1=b$、$q^2=b(q+1)+1$验证了留数指数及$ds$的加一。

### 123.4 全五行仅可能保留一个混合槽

写$A_k=a_{p-1+kb}$、$Y_i=[s^{r+ib}]G(Q(P(s)))$。
由于特殊纤维不变微分为$ds$，真实群律的两个偏导均为一，
故$\mathcal F-s-t\in k[[s^p,t^p]]$。
置$T=zV$，把$r_z$重排为
$$
 R(T,V)=1-T+\sum_{a\ge1}V^aH_a(T^p).
$$
每个有限截断都是多项式，而且
$Vr_z^b\equiv V/r_z\bmod V^{q+1}$。
(CM16)中$A_kY_i$的系数恰为
$$
 -[T^{b-l}V^{l+1-i-k}]R^{p-1-k},\qquad i+k\le l+1. \tag{CM17}
$$
负号来自全$\mathbb F_q$幂和；总次数界排除了$2b-l$等更高的$z$指数。

写$l=tp+e$、$k=k_1p+k_0$、$0\le k_0<p$，将
$R^{p-1-k}=R^{p-1-k_0}(R^p)^{-k_1}$。
若第一因子取了$j$个非线性项，其余所有$T$指数都被$p$整除；
只有$(1-T)^{p-1-k_0-j}$能提供目标$b-l$的个位$p-1-e$。
因此$k_0+j\le e$。连同$i+k\le l+1$，五种$l$仅允许
$$
 k\in\{0,1,2,p,2p,p+1\}.                            \tag{CM18}
$$

这里必须使用原字符相位，而非重命名$B'$：
原$I=-\omega_K\varepsilon-\bar\omega_K\bar\varepsilon$，
§109的$\nu$以$-T$记标，故
$d\log M_\theta=\omega_K\nu+\bar\omega_K C\nu$。
指数$p-1+kb$只留下$\bar\omega_K C\nu$分量，完整Cartier给
$$
 A_k^p=\omega_K B'_{1+pk},\qquad
 B'_{1+qj}=(B'_j)^q.                               \tag{CM19}
$$
原rank条件使$A_0,A_p$恒零；通常全$\Sha$坏时，
既有五槽使$A_1,A_2,A_{2p}$也零。
仅$l=p+1$、$k=p+1$可能剩下。
此时$k_0=e=1$迫$j=0$，第二因子的$V$次数被$p$整除，
剩余$V^{1-i}$只能是$i=1$。其系数为
$$
 -[T^{q-p-2}](1-T)^{-2}=-(q-p-1)=1\pmod p.
$$
所以倒数测试仅可能给
$$
 A_{p+1}[s^{2q-p-1}]G(Q)=0,\qquad
 [s^{2q-p-1}]G(Q)=c[s^{2q-p-2}]\tau.                \tag{CM20}
$$

### 123.5 倒数测试的无标记因子确实恒零

这不是待假设的非零因子。真$\mu_6$作用
$(\lambda,v_C)\mapsto(u^{-1}\lambda,u^{-3}v_C)$固定两个无穷支。
$\omega_1$、$\tau\omega_1=-\omega_2$的权分别为$u,u^2$。
第二椭圆商超奇异，所以$C(\tau\omega_1)=0$。
令$g=G(P)/c=s+H_0^p$。
$g\tau\omega_1$只可能在两个无穷支有至多$p-1$阶极。
每支的留数必须有平凡角色，而该微分权为$u^3$，
故两处留数均零。Cartier后不剩任何极；
所得全纯微分的权仍为$u^{3/p}=u^3$，不同于全纯基
$\omega_1,\omega_2$的两个权，因此
$$
 C(g\tau\omega_1)=0.
$$
在原严格盘中
$$
 C(s\tau\,ds)=C(g\tau\omega_1)-H_0C(\tau\omega_1)=0,
 \quad\Longrightarrow\quad
 [s^{pk-2}]\tau=0\quad(k\ge1).                       \tag{CM21}
$$
(CM20)的因子确实恒零，原五个倒数点测试在既有五槽下全自动。

同时可核对物理不变参数的整组合：若$\tau(z)=\sum d_nz^n$，
则
$$
 \ell(s)=s+a_\pi s^q+O(s^{2q-1}),\qquad
 a_\pi=(\pi-\pi^q)^{-1},
$$
所以
$$
 [s^{2q-p-2}]\tau
 =d_{2q-p-2}+(q-p-1)a_\pi d_{q-p-1}\equiv0\pmod p.
$$
这里两项只能在整组合后约化，不能删去$a_\pi$一项。

### 123.6 改用合法单项形式点，直接读出混合高槽

原(BU)零可与任何真正LT形式点取同一个局部符号。
取第二层严格LT参数为$s_2^m$的实际点$B_{\rm new}$，其中
$$
 m=r+b=2q-p-1.
$$
它在$F(s_2\mathcal O)$，Wiles公式适用；在第一层的深度$m/b$
也满足前述$Y_1$整性条件。令
$$
 h_{\rm new}(s)=-\ell(s^m),\qquad
 J_{\rm new}(s)=h_{\rm new}(s)-\pi^{-1}h_{\rm new}(\pi s+s^q).
$$
$s\mapsto s^m$仍与$q$次Frobenius相容，真形式群差的对数除$\pi$整。
在$e_r$的整窗口$i\le l+1\le2p+1$内，准确有
$$
 J_{\rm new}(s)\equiv-s^m\pmod p,\qquad
 J_{{\rm new},r}(V)\equiv-V.                        \tag{CM22}
$$
证明是直接的整精度估计：$\ell(s^m)=s^m+O(s^{mq})$，
$mq$超过全窗；另一项首部分
$\pi^{-1}(\pi s+s^q)^m$在$s^{m+kb}$的系数为
$\binom mk\pi^{m-k-1}$，所有可见$k\le2p$均有正赋值。
更高对数项也超过全窗。

对这一不同测试直接使用(CM7)，不套用倒数点的$G(Q)$公式。
(CM17)–(CM19)的五行化简原封保留；
唯一混合行$l=p+1$给
$$
 [V^q]J_{{\rm new},r}S_{p+1}=-A_{p+1}.
$$
其系数为单位，故原通常全$\Sha$坏确实迫$A_{p+1}=0$。
由$p-1+(p+1)(q-1)=p^3+p^2-2$及(CM19)，得到(CM1)。

此完整高槽是原二变量混合行的真实局部读者，不能以任意形式权替换。它与§117.7的既有中间迹同读，不是新增独立必要条件。
本节没有证明它对无穷$p$非零，也没有把它与R1073的完整固定张量母量等同；
这些仍须继续证明。倒数点测试的自动抵消已排除，不原样重做。

### 123.7 与§117.7的既有三条中间迹准确同读

为避免把同一消失换写后登记为独立进展，现给完整对应。
置$k_0=q+p-1$、$N=p+(p+1)b=q(p+1)-1$。
在原紧椭圆核(CC0)中
$\iota(P')=(\operatorname{Fr}_pP',G(P'))$，
$\iota^*F_2=2cL_{p-1}$。竖次数零的真Hasse读取给
$$
 (h_{k_0}F_2)(\iota P')
      =2c\,h_{pk_0}^{\rm ell}L_{p-1}(P')
      =-2cL_N(P').                                  \tag{CM23}
$$
第二等号是(CH5)：$pk_0$为奇数、总$\mu_6$权非平凡，且
$\binom{N-1}{pk_0}=\binom{N-1}{p-2}\equiv1\bmod p$。
这些函数在$\mathbb F_p$下降，故
$$
 (h_{k_0}F_2)^p(\iota P')=-2cL_N(\operatorname{Fr}_pP').
$$
取$P'=T_t^{1/p}$，则$\iota(P')=\widetilde T_t$。
因此完整$\sum_t\varepsilon(t)h_{k_0}F_2(\widetilde T_t)$的$p$次幂，
准确为$-2c\sum_t\bar\varepsilon(t)L_N(T_t)$。
这里在整个真实标记和后取$p$次幂，没有逐点假设$T_t\in E(\mathbb F_q)$。
全局留数定理以$L_N$的唯一主部$s^{-N}$，
将后一整和与(CM1)的$A_{p+1}$识别至同一个非零常数；
沿原$-T$记号只增加统一符号，与(CM19)的$\omega_K$相容。

另一面，令$U_2$保持§117的原整数$I_t$完整平移和。
$h_{k_0}F_2$权为$u^{-k_0-2}=u^{-1}$，因此其全和只留下原$\varepsilon$支。
真实Artin–Hasse乘积逐项给
$$
 h_{k_0}U_2=
 e_{p-1}H^{p-1}LU_2
 +c e_{p-1}e_p JU_2
 -c e_{2p-1}e_{p-1}H^{p-1}K^{p-1}JU_2.             \tag{CM24}
$$
含$L$时只可能$i=p-1,j=0$；
不含$L$时$i=p-1,2p-1,3p-1,\ldots$，
用$K^p=-H$、$H^p=-cJ$及$H^{p-1}J^2U_2=0$逐项得到(CM24)，没有丢高位。

§117.7已分别证明在$e$处的
$JU_2$、$H^{p-1}K^{p-1}JU_2$、$H^{p-1}LU_2$三条中间值为零；
$e_{p-1}=-1$为单位。所以在前两条既有零之下，
(CM1)恰同读§117.7最后一条。单项Wiles测试给的是这一既有条件的
完整互反律解释；本节真正排除的是用倒数点测试的表面非零曲率
来新增该条件或直接实现R1073完整母量的路线。


## 124. 普通第二原参数窗口与既有物理系数的精确同读

**已证明。** 沿用§122的同一完全分裂普通素数$p>211$、同一原标记、同一六次运输和同一真实严格参数$s$。在R1073§§41–42的原$\varepsilon$分支写
$$
 F(z)=\log U(P(z))=\sum_{j\ge7}m_j^\varepsilon z^j,\qquad
 \eta=dF=f_\varepsilon\omega,\qquad
 \tau=x^{-1/2},\quad
 \omega=\frac{d\tau}{\sqrt{1+\tau^6}} .
$$
这里$z=\int\omega$是物理对数，$U$表示原Robert源的这个分支；只在合法整线性投影后使用此记号。原$\mu _6$权给$j\equiv1\bmod6$，中央一次值为零。$a=\alpha\bmod p=a_p(E_1)\ne0,1$。那么
$$
 \boxed{\ [s^{2p-2}]\frac{dF}{ds}
                  =a\,m_p^\varepsilon\pmod p.\ }                \tag{CN1}
$$
(CN1)不假设坏Sha。它说明第二个严格参数窗口就是原(CB15)已经控制的物理系数，不能把它换成R1073(AX12)的裸$\tau$窗口，从而宣称新的$N'_p$强迫。

### 124.1 整性、固定有理原函数与真实对数单位

在本节的普通全分裂位，原完整范数及(CK1)给
$$
 C\eta=\eta,\qquad f_\varepsilon(O)=0,\qquad
 L_F:=\operatorname{red}\left(F-\frac{F\circ[\beta]}p\right)
              =a^{-1}D^{p-2}f_\varepsilon.                     \tag{CN2}
$$
(CK1)对原两个分支的整投影分别成立；没有把新权另当一个原单位。
因此$[\tau^{p-1}](\eta/d\tau)=0\bmod p$。
$\eta$本身整，积分时至次数$p$唯一可能的非单位分母是$p$，
上式恰使该系数整。所以$F(\tau)$至次数$p$整。
又$F$从七次起，$z^j$在总次数不超过$p$时只需$z$中低于$p$次的整系数，
故$m_j^\varepsilon$对$j\le p$全部整。

置$p=6n+1$、$h=(p-1)/2=3n$。在$E_1$上定义
$$
 L_p=y\sum_{j=0}^{n-1}c_jx^{-3j-2},\qquad
 c_0=-1,\qquad
 c_j=-\frac{6j-2}{6j+1}c_{j-1}.                              \tag{CN3}
$$
各分母均是$p$单位。直接微分
$$
 D(yx^{-3j-2})
 =-(6j+1)x^{-3j}-(6j+4)x^{-3j-3}
$$
使相邻项抵消，得到$DL_p=1-bx^{-h}$。
因$[\tau^{p-1}](dL_p/d\tau)=0$而
$[\tau^{p-1}](\omega/d\tau)=a$，必有$b=a$。
因此
$$
 DL_p=1-a x^{-h}.                                           \tag{CN4}
$$
$L_p$为奇函数，$O$处为$\tau+O(\tau^7)$；
在$R_\pm=(0,\pm1)$的极阶至多$h-1$，没有其它极。

固定
$$
 A(\tau)=\tau\left(\frac{2}{1+\sqrt{1+\tau^6}}\right)^{1/3}.
$$
取与$\tau$一致的立方根芽。实际$O$支为
$y=-\tau^{-3}\sqrt{1+\tau^6}$，$\lambda=\tau^{-1}$，
故
$$
 A^3=-2(y+\lambda^3),\qquad d\log A=\omega/\tau.              \tag{CN5}
$$
这是固定$\delta$单位的真实芽，不是任意选择的变参补偿。

### 124.2 严格参数的全部相关误差

同一普通Lubin–Tate规范为$[\beta]s=\beta s+s^p$。
对$\ell(\beta s+s^p)=\beta\ell(s)$微分并约化，
因$p/\beta=\alpha$，得到
$$
 \ell'(s)=(1+a s^{p-1})\,\ell'(s^p)\pmod p.
$$
$\mu _6$对称使$s/\tau=1+O(\tau^6)$；所需截断中
$$
 ds=\omega\{1-a s^{p-1}+O(\tau^{2p-2})\},\qquad
 s^p=\tau^p+O(\tau^{7p}).
$$
在低于$p$次的范围，$s$与$z$相同。
将(CN4)与这两个式子相减，在下述读者能见的精度内有
$$
 d(s-L_p)
       =a\tau^p(d\log A-d\log z).
$$
这里只用$\log(A/z)$低于$p$次的整截断；
不能把普通物理对数在整个盘上说成整。
微分在所需次数中唯一看不见的正次数是$p$，故存在由原严格参数决定的实际常数$d$，使
$$
 s=L_p+d\tau^p+a\tau^p\log(A/z)+O(\tau^{2p-7}).              \tag{CN6}
$$
误差乘上$\eta=O(\tau^6)d\tau$后不进入下面的留数。
不把$d$设为零；它的全部贡献将由(CN2)消掉。

因为$(\tau/s)^{2p}=1+O(\tau^{6p})$，真实留数换参给
$$
 \begin{aligned}
 [s^{2p-2}]\,dF/ds
   &=\operatorname{Res}_{O}s^{1-2p}\eta\\
   &=\operatorname{Res}_{O}\tau^{-2p}L_p\eta
      +a\operatorname{Res}_{O}\tau^{-p}\log(A/z)\eta .
 \end{aligned}                                             \tag{CN7}
$$
$d$项恰为$d[\tau^{p-1}](\eta/d\tau)=0$。
(CN7)保留了整个固定补偿，未用$s\sim\tau$直接换读者。

### 124.3 半窗口分部积分及全标记留数

先在特征零的有限整截断中分部积分：
$$
 \begin{aligned}
 \operatorname{Res}_{O}\tau^{-p}\log(A/z)\,dF
  &=p\operatorname{Res}_{O}\tau^{-p-1}F\log(A/z)\,d\tau\\
  &\quad-\operatorname{Res}_{O}\tau^{-p}F\,d\log A
       +\operatorname{Res}_{O}\tau^{-p}F\,d\log z .
 \end{aligned}
$$
第一项所见系数均整，约化后为零；这是$F=O(\tau^7)$所保证的精度，
不是对一个非整无限对数的形式分部积分。
第二项用(CN5)和$x^{h+1}=\tau^{-p-1}$。
在此窗口$L_F\equiv F$，因为$F(\beta z)/p$的所有相关系数都被$p$整除。
第三项可将$\tau^{-p}$换为$z^{-p}$：
所需低截断中$(z/\tau)^p=1+O(\tau^{6p})$，所有被用系数都整。
故
$$
 \operatorname{Res}_{O}\tau^{-p}\log(A/z)\eta
       =m_p^\varepsilon-\operatorname{Res}_{O}x^{h+1}L_F\omega
       =m_p^\varepsilon-
          a^{-1}\sum_T\varepsilon_T D^{p-2}x^{h+1}(T).       \tag{CN8}
$$
最后一步按$D^{p-2}$在$O$分部积分，$p-2$为奇数。
原$f_\varepsilon\omega$在每个完整原标记$T$的留数是$\varepsilon_T$，
而$D^{p-2}x^{h+1}$只在$O$有极；全局留数定理给(CN8)的正号。
因此没有删原驯点、把单个支的非零冒作完整和，或改变$\varepsilon$。

另一方面，$x^pL_p$在$R_\pm$都正则，
其唯一可能极是$O$。原全部$T$在$\mathbb F_p$上，
所以
$$
 \operatorname{Res}_{O}\tau^{-2p}L_p\eta
       =-\sum_T\varepsilon_T x_T L_p(T).                   \tag{CN9}
$$

### 124.4 全函数恒等式与准确抵消

剩余所需的恒等式是
$$
             D^{p-2}x^{h+1}=-x^pL_p.                       \tag{CN10}
$$
先以Cartier直接核
$C(x^{h+1}\omega)=x\omega$：
在$x^{3n+1}(x^3+1)^{3n}$中，
$x^{p-1}$格不存在，$x^{2p-1}$格的系数恰一，
且没有更高的Cartier格。
由$D^p=aD$的真实Cartier公式，
(CN10)左边的导数是$a x^{h+1}-x^p$；
右边由(CN4)有同一导数。

两边都只在$O$有至多$2p-1$阶极，故其差的$p$次根
只可能在$O$有至多一阶极。椭圆曲线上没有仅有一个简单极的非常数函数，
此根为常数；两边的奇性迫该常数为零。
这证明全函数(CN10)，而不仅是单盘的有限系数身份。

将(CN8)–(CN10)代入(CN7)，全部原标记项逐点抵消：
$$
 -\sum_T\varepsilon_Tx_TL_p(T)
 +a m_p^\varepsilon
 -\sum_T\varepsilon_TD^{p-2}x^{h+1}(T)
       =a m_p^\varepsilon .
$$
(CN1)得证。坏Sha给出的这个严格窗口必要零因而没有增加
§112原$m_p$条件；R1073的完整$N'_p$仍要求物理$\tau$窗口，
(CN6)的真实补偿不能删除。下一步须使用原全类的其它完整高位或其它正面输入，
不重复此已关闭的变参路线。

## 125. 普通位真实局部四阶整除与第四条完整Serre–Tate迹

**已证明。** 沿§122取 $p>211$ 在原正规标记域完全分裂。固定原 $E_{17}$、$\mathfrak f=34\sqrt{-3}$、$\varepsilon$、$M$ 与完整平滑算子。通常全 $\Sha(E_{17}/\mathbb Q)[p^\infty]$ 无限时，在§122的同一个普通位有
$$
 \sum_T\varepsilon_T\sum_{R\in E[\alpha]^\times}
      u_R^{-3}F_4((R,e_R)-(T,X_T))=0,
 \qquad F_4=Z^4-6xZ^2-8yZ-3x^2.                              \tag{CO1}
$$
这里 $e_R=\operatorname{red}((pX_R-[u_R])/p)$ 是(CK3)的实际第二Witt位。以下证明同时给出其三次质量；(CO1)没有单独证明完整曲率读者消失。

### 125.1 同一普通位的当地整除和有限化

在 $\mathfrak p$ 完成，写 $\beta=\psi_{17}(\mathfrak p)$ 为形式Frobenius、$\alpha=\bar\beta$ 为分离同源，$a=\alpha\bmod p\ne0,1$。取 $V=\rho_{\mathfrak p}$，增广系数 $W_0=V^{-1}(1)=\rho_{\bar{\mathfrak p}}$ 在本位未分歧。这正是(CL3)在formal端取 $[A]^{-1}$、étale端取平凡驯角的原分量。§112.7(CB15)先在两个变量都保留的当地模 $P=H^1(K_{\mathfrak p},\mathbb W)\simeq\Lambda_2$ 中给
$$
 \operatorname{loc}_{\mathfrak p}\boldsymbol Z\in I^sP,
 \qquad s=2+\operatorname{corank}_{\mathbb Z_p}\Sha[p^\infty]\ge4 .
$$
它使用全域首齐次项与非挠有理点的局部Tate正交性；(CB15)是在取另一变量增广以前成立的。全域只使用§105的系数截断消失。

现在对这个当地模作原Shapiro第二层专门化，保留完整两方向、原标记及原逆Tate作用，再取 $p^2$ 系数。若当地射线代数有多个因子，先保其全直积：有限群在因子上的置换与限制、Kummer同构、幂映射全相容，取指定因子只在群环算子完成以后进行。没有对未分歧次数作除法。把规范可逆的 $103^2-103[g_{103}]$ 除去并同步作 $\theta^6=17$ 的物理运输，得到(CL1)的原 $r_2=e_\omega M(P_2+R_2)$。记 $l,e$ 为真正formal、étale野作用，$\mathfrak J=(l-1,e-1)$。每个源增广生成子在此层作用为一项 $d g-1=(g-1)+(d-1)g$，其中 $g$ 是 $l,e$ 的积、$d\equiv1\pmod p$ 是原Tate标量。四个这样的因子展开，无 $d-1$ 的部分在 $\mathfrak J^4$，恰有一个者在 $p\mathfrak J^3$，至少两个者在 $p^2$。故
$$
 r_2\in(\mathfrak J^4+p\mathfrak J^3)\mathcal P_2
                       \pmod {p^2\mathcal P_2}.                 \tag{CO2}
$$
这里没有用全域 $I^4H^1$。

对 $s_0\in\mathbb F_p$ 取 $h_*=l^{s_0}e$、$N=\sum_{i=0}^{p-1}h_*^i$，$L$ 用(CL2)的真实截断对数，$r=p-4$。有 $N(h_*-1)=0$，故在 $N$ 后 $e-1$ 换成 $l^{-s_0}-1\in(l-1)$，且 $L\in(l-1)$。无 $p$ 部分包含 $(l-1)^{r+4}=(l-1)^p\in p(l-1)$，由 $l^p=1$ 的二项展开即得。有 $p$ 部分包含 $p(l-1)^{r+3}\in p(l-1)$。因此 $NL^rr_2\in p(l-1)\mathcal P_2+p^2\mathcal P_2$。按§122.1的同一绝对微分，$S=\zeta_{p^2}-1$，$t=(1+S)^p-1$，$e_0=p(p-1)$，$v_S(t)=p$，$v_S(\mathfrak D)=2e_0-p$。纯formal的 $(l-1)$ 保证 $pS\Omega$ 边界；把 $S,t$ 暂作独立变量时，$\partial_t$ 的常项在 $L^r$ 后为零，因为它对平移指标至多一次且 $r\ge2$。故固定 $t$ 的 $D_S$ 同有该边界。

沿§122.2的原核商、整截面 $s_B(q)$ 和 $f_B(q,X)$，(CL4)的余量 $O(t^{p-1})$ 的 $S$ 阶为 $p(p-1)>3p$。除共同因子后的准确边界 $e_0+1-rp=3p+1$ 给
$$
 \sum_{A,B\in\mathbb F_p^\times} A^rD_X^r
 f_B((1+S^p)^{s_0A/B},(1+S)^{[A]}-1)=0\pmod {S^{3p+1}} .
$$
在 $S^{3p}$ 格取 $s_0^3$ 系数。只有 $q$ 方向的三次Taylor项能出现，系数 $(A/B)^3D_q^3/6$；$A^{r+3}=1$ 而 $\sum_A1=-1$。所以
$$
       \sum_{B\ne0}B^{-3}D_q^3D_X^{p-4} f_B(1,0)=0.          \tag{CO3}
$$

### 125.2 三阶水平热方程

继续用(CL7)的真正水平 $D_X$ 和 $\vartheta=\log q$。它们可交换。先对 $\log M_A$ 使用(CG13)，最后再施 $D_X^{p-3}$，这保留Igusa微分随基的全部变化。写 $\mathcal T=\mathcal T_A$ 如(CG11)，$\kappa=A'(0)$ 是真正单位，$A(\vartheta)=\kappa\vartheta+O(\vartheta^4)$。由 $C_{01}=(9/2)/(4A^3+27)$，$C_{01}(0)=1/6$、$C_{01}'(0)=C_{01}''(0)=0$。原驯标记水平且 $\mathcal T$ 与群律相容，因此
$$
 D_q^3\log M_q|_0=\frac{\kappa^3}{12}\sum_T I_T
              \tau_{-\widetilde T}^*(\mathcal T^2F_2|_{A=0}).
$$
全部式子先在通用 $A$ 族微分。直接由(CG11)得
$$
 \mathcal T F_2=2(C_{11}-xC_{01})Z^2-4C_{01}yZ
                      -(6A+2A^2x+9x^2)/(4A^3+27).
$$
中心 $\mathcal T x=(yZ+x^2)/3$、$\mathcal T y=(x^2Z+xy)/2$、$\mathcal T Z=-(xZ+y)/6$。再次求导时，显式项 $-6A/(4A^3+27)$ 另贡献 $-2/9$。代 $y^2=x^3+1$ 正得
$$
 \mathcal T^2F_2|_{A=0}=-\frac{yZ^3+3x^2Z^2+3xyZ+y^2}{9}
                         =\frac{1}{72}H^2F_4 .
$$
最后一式可直接对 $(H+Z)F_3=F_4$ 微分两次核定。于是 $D_q^3\log M_q|_0=(\kappa^3/864)H^2\sum_T I_T\tau_{-\widetilde T}^*F_4$。在中心 $D_X=hH$；先前真实水平截面的值仍是 $(R,e_R+b_0u_R)$，$b_0$ 由(CL8)固定。(CO3)的共同因子 $h^{p-3}\kappa^3/864$ 为单位，$u_R=Bu_0$。完整 $\mu_6$ 权中 $H^{p-1}$ 为零权，$u_R^{-3}F_4$ 的权为 $-1$，留下原 $\varepsilon$ 支。得到(CO1)左式在真实框上加 $H^{p-1}$ 后为零。

### 125.3 逐点Cartier与固定框的消去

(CL11)的图上留数证明同样适用于 $k=4$。在真 $\alpha$ 图 $Z^p-aZ-G=0$ 上，$F_4\omega$ 在核点的简单极留数是 $4t_R^3$。这是完整留数，因为 $\sigma(z)=z+O(z^7)$；$t_R^p=at_R$。Cartier逐留数取 $p$ 根给因子 $a^{-3}$；全纯余项由 $F_4\omega$ 的 $\mu_6$ 权 $1-4\equiv3\pmod6$ 与 $\omega$ 的权 $1$ 不同而为零。按(CL11)由 $k=0,1,2,3$ 的Appell平移展开到全部纤维，得
$$
 (a-H^{p-1})F_4(P,Z)=a^{-3}F_4(\operatorname{Fr}P,aZ+G(P)).
$$
在真实水平标记求值，$\beta^\natural$ 使 $u_{\beta R}=a u_R$，并留下共同的 $-\kappa_F u_R$ 竖校正，$\kappa_F=(\alpha-[a])/p\bmod p$；$\widetilde T$ 固定。按 $R\mapsto\beta R$ 重标，最高项系数为 $a^{-3}a^3=1$，全部其余项是(CL12)的三个低行经真实共同框平移，另有由 $\sum_T\varepsilon_T=0$ 杀的常数。故最高项余系数 $a-1$ 是单位。再按相同Appell式去掉(CL8)的固定 $b_0u_R$，即得(CO1)。

### 125.4 完整四次有限轨道及第三个Witt质量

令 $b_U=u_U^{-3}$。对 $E[\alpha]^\times$ 上的质量 $d_U$，取底椭圆函数 $M_d$，使 $M_d\omega$ 的非零核点留数为 $d_U$，$O$ 处留数 $-\sum_Ud_U$，仅有这些简单极。存在性是椭圆曲线简单主部的留数判据，唯一至常数；总质量为零时规定 $M_d(O)=0$。下式前三种质量各由非平凡 $\mu_6$ 权使总和为零，最后一种允许在 $O$ 有极。令 $S_4(T,Z)=\sum_{U\ne O}b_U F_4((U,e_U)-(T,Z))$，则存在两个标量 $\lambda,c$，使
$$
 \begin{aligned}
 S_4={}&4F_3M_b-12F_2M_{be}+12Z M_{b(e^2+x_U)}\\
      &-4M_{b(e^3+3x_Ue-2y_U)}+\lambda Z+c .
 \end{aligned}                                                \tag{CO4}
$$
在 $T=U\ne O$，左式留数为 $-4b_U(e_U-Z)^3$。右式的 $F_3$ 给 $-8y_U b_U$，$F_2$ 给 $12x_U b_Ue_U$，最后质量恰抵消这两项；$Zx_U$ 项也由第三质量准确相消。在 $O$ 纤维，$F_3,F_2,Z$ 的极均至多简单，前三个 $M_d(O)=0$，所以唯一可能的差是标量简单极；$Z$ 在 $O$ 图的留数为一，$\lambda$ 恰消此极。全局正则余项的竖次数至多四且小于 $p$，据(CG12)后的次数引理为常数。这证明(CO4)。在原驯标记 $Z=X_T$ 作 $\varepsilon_T$ 全和，$\sum\varepsilon_TX_T=\sum\varepsilon_T=0$ 杀掉最后两标量。式(CO1)因而带有完整 $u_U^{-3}(e_U^3+3x_Ue_U-2y_U)$ 质量；它与R1073(AY7)的跨素数比较仍待证明。

### 125.5 第四次真实二挠及 $\delta$ 分布

沿§119的 $E_b:y^2=x^3+b$，$\mathscr L$ 为任一原角色的全标记平移，$\mathcal O$ 与这些真实挠平移交换。取非零二挠或 $\delta$ 挠点 $S=(c,d)$，其规范 $Z_S=0$，$m=(y-d)/(x-c)$、$x'=m^2-x-c$、$y'=-y+m(x-x')$、$Z'=Z+m$。直接展开得
$$
 \tau_S^*F_4-F_4
 =4Z^3m+6Z^2(2x+c)+4Z(3y+d)+4x^2-2cx+c^2 .
$$
为核最后一项，令 $Z=0$。此时差为 $m^4-6x'm^2-8y'm-3x'^2+3x^2=4(c-x)m^2+8ym-6cx-3c^2$；而 $(y+d)m=(y^2-d^2)/(x-c)=x^2+cx+c^2$，结论即得。取(CI2)两条原全分布。二挠三个 $c$ 满足 $\sum c=\sum c^2=0$，$\sum m=3\widehat g$，全式除十二。两非零 $\delta$ 挠点有 $c=0$，$d=\pm\sqrt b$，$\sum m=2g$，全式除八。两式共有 $3xZ^2+3yZ+x^2$；相减给
$$
 \mathscr L(\mathcal O F_4)
   =-24\mathscr L(\mathcal O(Z^3(g-\widehat g)))
   =-4\mathscr L(\mathcal O(Z^3 D\log\mathfrak h)).
$$
另以 $\mathscr D_\delta=\tau_{(0,\sqrt b)}^*-\tau_{(0,-\sqrt b)}^*$ 作差，得
$$
       \mathscr D_\delta F_4=-8\sqrt b\,(Z^3/x-Z).              \tag{CO5}
$$
线性补项来自 $4Z(d_+-d_-)$。这些式子可用于(CO1)的整个真实轨道。这一步未将 $Q(P-T)$ 换作 $Q(P)-Q(T)$。

### 125.6 保两个完整有限Fourier和的单变量主单位矩

下面先在特征零用(CL8)的**实际**水平框，然后才约化。设 $\mathfrak f_0=34\sqrt{-3}$ 是原导子的固定生成元，$A=\mathfrak f_0\alpha$，$\bar A=\bar{\mathfrak f}_0\beta$，所以 $A$ 为本位单位而 $v_p(\bar A)=1$。$R_r=rR_0$ ($r\in\mathbb F_p^\times$)，$u_{R_r}=r u_0$。$[r]$ 是真实Teich提升；$c,h$ 是(CL8)与(CL7)固定的两个Igusa单位，$D_X=(1+t)\partial_t=hH$。定义 $1\le k\le4$ 的完整特征零值
$$
 E_k=\sum_{t,r}\varepsilon_t[r]^{1-k}
     F_k\big((R_r,X_{R_r}-c[r]/p)-\widetilde T_t\big).
$$
所求约化只另有原外角 $u_0^{1-k}$。$X_{R_r}-c[r]/p$ 是真实整坐标，未将 $X_{R_r}$ 单独约化。

为确定Fourier常数，取 equianharmonic 物理格 $\Lambda$，$S_\Lambda=\operatorname{area}(\mathbb C/\Lambda)/\pi$，
$\Theta(z,w)=\sigma(z+w)/(\sigma(z)\sigma(w))$。六次对称给格的zeta拟周期 $\bar\lambda/S_\Lambda$；于是 $X_Q=\zeta(Q)-\bar Q/S_\Lambda$。规范中心移位核为
$$
 \Theta_{Q,0}(z,w)=e^{-w\bar Q/S_\Lambda}\Theta(z+Q,w),
 \qquad
 \Theta_{0,Q}(w,z)=e^{-w\bar Q/S_\Lambda}\Theta(w,z+Q).
$$
二者准确相等。对 $V\in E[\bar A],Q\in E[A]$ 用完美配对
$$
 e_A(V,Q)=\exp((\bar A V\bar Q-A\bar VQ)/S_\Lambda).
$$
其不依赖代表，由格对偶和 $A Q,\bar A V\in\Lambda$ 得。真正的分布为
$$
 \Theta_{0,Q}(w,z)=\frac1{\bar A}
    \sum_{V\in E[\bar A]} e_A(V,Q)
                      \Theta_{V,0}(w/\bar A,Az).               \tag{CO6}
$$
核证时把 $w$ 换成 $\bar A w$、把 $z$ 换成 $z/A$。在 $w=-V$ 两侧留数均为 $e_A(V,Q)e^{-z\bar V/S_\Lambda}/\bar A$，在 $w\mapsto w+\lambda$ 下均乘 $e^{z\bar\lambda/S_\Lambda}$。一般 $z$ 的这个次数零非平凡线丛没有全纯截面，延拓即证。原公式中的 $1/z$ 项在 $Q\ne O$ 时由全字符正交消失。所有真正用于求值的标记非零；按下面的原驯Gauss和先消去非primitive $V$ 后，亦不在 $V=O$ 取单项奇值。

因为 $w/\sigma(w)=1+O(w^6)$，$n![w^{n-1}]\Theta_{Q,0}(0,w)=F_n(Q,X_Q)$ 对 $1\le n\le4$ 全部成立。故(CO6)的 $z^0w^{n-1}$ 系数为
$$
 F_n(Q,X_Q)=\frac{n}{\bar A^n}
       \sum_V e_A(V,Q) H^{n-1}Z(V,X_V).
$$
此处与全 $Q=R_r-T_t$ 原和配对解释；万一 $V=O$，先作原驯字符和，整项为零。此推导也可在两形式变量中先对全部 $t,r$ 求和，再令 $z=0$。规范挠抬升与群律相容，故左式就是平移后的原值。竖平移 $-c[r]/p$ 的 Appell 展开中，第 $n$ 项的外系数为 $\binom{k}{n}(-c/p)^{k-n}[r]^{1-n}$，$n=0$ 整项由 $\sum_t\varepsilon_t=0$ 消失。

写 $V=U+P_j$，其中 $U\in E[\bar{\mathfrak f}_0]=E[\mathfrak f_0]$，$P_j$ 为真实formal点 $1+t=\zeta_p^j$。两交叉因子因阶互素而一。固定和 $T_t=tT_1$ 同一标记的 $U_*=T_1$，置
$$
 C=\sum_t\varepsilon_t e_A(U_*,-T_t),\qquad
 e_A(P_j,R_r)=\zeta_p^{\ell jr}\quad(\ell\in\mathbb F_p^\times).
$$
在 $U=sU_*$ 处 $e_A(sU_*,tT_1)=e_A(U_*,\bar s tT_1)$；原 $\varepsilon(\bar s)=\bar\varepsilon(s)$ 给驯和恰为 $C\varepsilon_s$。非primitive $s$ 处为零，因为原 $\varepsilon$ 的准确导子是 $\mathfrak f$；primitive 的Gauss和与其逆角色配对之积为 $\varepsilon(-1)N\mathfrak f$ 的单位倍，所以 $C$ 是 $p$ 单位。$C$ 与 $\ell$ 对全部 $n$ 都是同一对实际常数。由标准代数Kronecker系数与上述根单位等式运输到选定 $p$ 进嵌入；也可从已给的代数 $F_n,H^{n-1}Z$ 与有限配对直接读出同一身份。

令 $\mu_U$ 是整函数芽 $Z((U,X_U)+\operatorname{formal}(1+t))$ 的Amice分布。$U$ 原始且阶素于 $p$，故此芽整。置 $\mu_\varepsilon=\sum_U\varepsilon_U\mu_U$；$U\mapsto-U$ 给其变换准确为 $-f_\varepsilon$ 的真实formal芽。$\sum_{j=0}^{p-1}\zeta_p^{j(\ell r+x)}=p\,1_{x\equiv-\ell r\ (p)}$，而 $H^{n-1}$ 乘 $(x/h)^{n-1}$。因此连接点与全部 $r$ 求和后，恰给 $p(-[\ell]/h)^{n-1}\int_{\mathbb Z_p^\times}\langle x\rangle^{n-1}d\mu_\varepsilon$，$\langle x\rangle=x/[x\bmod p]$。以 $n\binom kn=k\binom{k-1}{n-1}$ 合并全部 $n$，得到
$$
 E_k=\frac{Ckp}{\bar A}
       \int_{\mathbb Z_p^\times}
           \left(\frac{K\langle x\rangle-c}{p}\right)^{k-1}
                       d\mu_\varepsilon(x),
 \qquad K=-\frac{[\ell]p}{h\bar A}.                          \tag{CO7}
$$
这是一条特征零全和等式，无须令 $K=c$ 或舍去框的真Fermat位。

最后，令任一真一变量范数单位 $V$ 的泛函为
$\Lambda_j(V)=\int_{\mathbb Z_p^\times}\langle x\rangle^j\,d\mu_{D_X\log V}(x)$。它整且连续；$D_X\log([d]^*V)$ 的分布是 $d$ 倍的 $x\mapsto dx$ 推前，Tate因子 $d^{-1}$ 精确抵消前面的 $d$。所以 $g_d$ 在该泛函上的特征为 $\langle d\rangle^j$（逆生成子取倒数，整除相同）。于 $j=0$ 它杀 $I$，$j\ge1$ 在 $I^s$ 上取值于 $p^s$。原 $M$ 的另一 $\bar\varepsilon$ 支被 $\mu_6$ 的非平凡权杀，$f_\varepsilon$ 支与 $D_X\log M$ 的平凡驯角只差已给的物理单位；(CB17)和原平滑也都是完整单位。(CB15)推至真正单变量LT塔故使(CO7)的 $k\le4$ 各值在 $p$ 中。这样说明第四行确有(CO4)–(CO5)的曲线几何，同时其完整Gauss测量已由原单变量主单位矩蕴含；没有将它另计独立的算术强迫。

## 126. 原 17 一层支撑使复逆单值、有限阶且超越

本节是已证明的中间结论。固定 $E=E_{17}$、$\mathfrak f=34\delta$、原 $M$ 及 R1067 §112 的物理参数 $z$。令 $U(z)=M(P_E(z))$、$A(z)=\log U(z)=\sum m_nz^n$、$C_n=n!m_n$。$U(0)=1$，$m_1=0$。以 $\Lambda=\varpi\mathcal O_K$ 为复周期格。没有新的数值计算。


置 $a=17$、$D_aF(z)=F(az)$，在无常数及一次项的形式幂级数上令 $B=(D_a-a)^{-3}A$、$H=\exp B$。则 $H$ 在整个复平面单值亚纯，Nevanlinna 特征满足 $T_H(R)=O(R^2)$，且 $H$ 在 $\mathbb C(E)$ 上超越。

确实，令 $c_k=\binom{k-1}{2}a^{k-3}$，$k\ge3$。对 $n\ge2$ 有 $\sum_{k\ge3}c_ka^{-kn}=(a^n-a)^{-3}$，所以
$$
 H(z)=\prod_{k\ge3} U(z/a^k)^{c_k},\qquad [z^n]B=m_n/(a^n-a)^3.
$$
$A=O(z^2)$ 使每一紧集的尾部对数绝对一致收敛，因为其上界是常数乘 $\sum k^2a^{-k}$。各指数均为正整数。第 $k$ 层的零极恰为 $z=a^k\varpi(t/\mathfrak f+u)$，$u\in\mathcal O_K$、$t$ 模 $\mathfrak f$ 可逆。此时 $v_{17}(z/\varpi)=k-1$，不同层的支撑完全不交。其真实阶数为 $c_k I_t$，绝对值无界。若 $H$ 满足 $\mathbb C(E)$ 上一个非零方程，则 $H(z+\lambda)$，$\lambda\in\Lambda$，都是该方程在亚纯函数域中的根，故只有有限多个。稳定子为有限指数格，从而 $H$ 下降为紧环面上的亚纯函数，与阶数无界矛盾。

取 $r_0>0$ 使 $|A(w)|\le C|w|^2$ 在 $|w|\le r_0$ 成立，$K=\max(3,\lceil\log_a(R/r_0)\rceil)$。固定椭圆函数 $U$ 的面积特征由基本域铺砌给 $T_U(r)=O(1+r^2)$。前 $K$ 项的特征至多是 $\sum_{3\le k\le K}c_k O(1+R^2a^{-2k})=O(R^2+R\log^2R)$。余积在 $|z|\le R$ 无零极，且其 $\log^+$ 至多 $CR^2\sum_{k>K}k^2a^{-k}=O(R\log^2R)$。这证明完整增长界。$z\mapsto(P_E(z),H(z))$ 在 $E\times\mathbb P^1$ 代数稠密。

### 126.1 精确的算术边界

对真实整形式参数 $b$ 及任一原 Coleman 单位 $F$，$D=(d\ell/db)^{-1}\partial_b$ 保持整幂级数。故 $C_n(F)=(D^{n-1}(DF/F))(0)$ 为连续整加法读者，未扭 $[w]$ 对其作用为 $w^n$。记 $s=2+t_p$、$h=s-1$、$k=n-1>0$。普通 $a_p\ne1$ 处，若 $p-1\mid k$，(CB15) 给
$$ v_p(C_n)\ge s(1+v_p(k)). $$
主单位生成元 $d$ 满足 $v_p(d^k-1)=1+v_p(k)$，原平滑 $103^2-103^n$ 及另一普通位因子 $1-\alpha^{-n}$ 均为单位。惰性 $q=p^2$ 处，若 $n\equiv1\pmod{q-1}$，(CB8) 给 $v_p(C_n)\ge h(1+v_p(k))$。若 $n\equiv p\pmod{q-1}$，共轭真特征为 $d^n/\bar d$，给 $v_p(C_n)\ge h$。其全部主单位差的共同赋值恰一，因为实方向与范数一方向分别给 $n-1$、$n+1$，其中至少一项为 $p$ 单位。全程保完整驯幂等和平滑算子。这里的阶乘归一不取代 §112 三个指定权的较精确整读者。

当 $p\nmid17$ 时，三次 17 逆需付 $3v_p(17^{n-1}-1)$，这在 $\operatorname{ord}_p(17)\mid n-1$ 就可能出现。普通原驯块只覆盖 $p-1\mid n-1$，惰性只覆盖前述两个同余类。例如 $307=17^2+17+1$ 为素，在 $n=7$ 已出现原驯块未覆盖的逆分母。此例没有确定 $v_{307}(m_7)$。在覆盖的普通块中，还须保 $v_p(17^{p-1}-1)$ 及从 $C_n$ 到 $m_n$ 的 $n!$。故尚未证明对该超越叶应用代数化定理所需的算术型界或 LG 整性。

## 127. 原全部普通权支付一个固定 CM–Hurwitz 乘子的分母

取 $t=-x/y$、$w=-1/y=t^3u$。曲线方程给 $u=1+17t^6u^3$，故 $u\in1+t^6\mathbb Z[[t^6]]$。不变微分为
$$\ell'(t)=1+t u'/(2u)\in1+t^6\mathbb Z[[t^6]].$$
写 $\ell'(t)=\sum f_j t^j$。对 $6\mid k>0$ 置
$$g_k=[z^{k-1}](-y/x)(P_E(z)),\quad B_k=(k-1)!g_k,\quad J_k=C_{k+1}B_k^3.$$
由 $z/t(z)=\sum \widehat B_jz^j/j!$，$B_k$ 正是通用 divided Bernoulli 数 $\widehat B_k/k$ 的这一特化。Y. Ônishi, *Generalized Bernoulli–Hurwitz Numbers and the Universal Bernoulli Numbers*, 作者校订稿 2012-06-05，§2.1 及 Proposition 2.9（Clarke 定理），[作者原稿](https://math-meijo-u.heteml.net/research/pub/bho_e.pdf)。其公式给每一奇素 $p$ 处只有 $p-1\mid k$ 才可能有分母。此时唯一非整候选项为 $p^{-1-v_p(k)}$ 乘一个 $p$ 单位再乘 $f_{p-1}^{k/(p-1)}$。惰性 $p>3$ 有 $f_{p-1}=0$。普通 $p>3$ 的 Cartier 不变微分常项给 $f_{p-1}\bmod p$ 为非零 Hasse 不变量，故若 $p-1\mid k$ 则 $v_p(B_k)=-1-v_p(k)$。

因此，对前节全部普通 $p>211$、$a_p\ne1$，当 $p-1\mid k$ 时
$$ v_p(J_k)\ge (s-3)(1+v_p(k)). $$
若 $t_p\ge2$，$J_k$ 对每个 $k$ 都 $p$ 整，且在该同余内至少有 $1+v_p(k)$ 位。惰性好素处无须坏假设。固定有理函数 $M$ 的 $t$ 展开可在一个固定整数 $d$ 缩放后满足 $M(t=dv)\in1+v\mathbb Z[[v]]$。具体只须将有理式写为 $t$ 和上述整 $u$ 的式，提出首个 $t$ 次幂、吸收分母常数。因 $dD_z=\ell'(dv)^{-1}\partial_v$ 为整导子，$d^n C_n\in\mathbb Z$ 对所有 $n$ 成立。有限素的 $B_k^3$ 分母在 $k\le N$ 的最大对数成本为 $O(\log N)$，在 2 同用 Proposition 2.9（$f_1=f_3=0$）。若原主目标失败，则仅有限个 $p$ 可有 $t_p=0$。剩余例外普通素满足 $4p=1+3b^2$。$p\le N+1$ 至多 $O(\sqrt N)$ 个，每个的统一分母指数至多 $3(1+\log N/\log p)$。所以
$$ \log\operatorname{lcm}_{6\mid k\le N}\operatorname{den}(d^{k+1}J_k)=O(\sqrt N\log N). $$

### 127.1 两个归一化的准确增长

$(-y/x)(P_E(z))=-\tfrac12\partial_z\log x(P_E(z))$。其简单极在 $\delta^{-1}\Lambda$，在 $\Lambda$ 上留数为 $1$，另两平移格上为 $-1/2$。由绝对收敛的极和（或对椭圆函数作足够次导数以消去正则项），对 $k\ge3$ 有
$$ g_k=(\delta^k-3)G_k(\Lambda)/2,\qquad G_k(\Lambda)=\sum_{\lambda\in\Lambda\setminus\{0\}}\lambda^{-k}. $$
$k=6r$ 时六个最短周期的相位相同，其余格点距原点至少为严格较大的第二半径；将绝对收敛的四次尾作为常数即得 $|g_k|=(3+o(1))(|\delta|/|\varpi|)^k$。原 $A$ 的 $1\bmod6$ 投影 $A_1=\tfrac16\sum_{u\in\mu_6}u^{-1}A(uz)$ 的导数在 $T_t$ 的留数为 $\tfrac16\sum u^{-1}I_{ut}=-\omega\varepsilon(t)\ne0$。故该芽收敛半径 $0<R_1<\infty$，且 $\limsup_{6\mid k}|m_{k+1}|^{1/(k+1)}=1/R_1$。Stirling 公式给
$$
\limsup_{6\mid k}\frac{|m_{k+1}B_k^3|^{1/(k+1)}}{k^3}=\frac{(|\delta|/|\varpi|)^3}{e^3R_1},\qquad
\limsup_{6\mid k}\frac{|J_k|^{1/(k+1)}}{k^4}=\frac{(|\delta|/|\varpi|)^3}{e^4R_1}.
$$
故这些算术归一分别有精确 Gevrey 阶 3、4，复收敛半径为零。将 $B_k$ 换回指数增长的 $g_k$ 要除以 $(k-1)!$，三次乘子需除 $((k-1)!)^3$。前述 $v_p(J_k)$ 下界不提供这一阶乘补偿，例如 $k=(p-1)(1+pj)$ 下所获保证为常数而阶乘赋值随 $j$ 无界。这些分母与增长结论没有证明固定 $E$ 的无穷多个通常全 $\Sha[p^\infty]$ 有限。
