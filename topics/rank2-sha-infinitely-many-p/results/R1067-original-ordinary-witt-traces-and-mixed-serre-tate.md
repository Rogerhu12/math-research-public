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
