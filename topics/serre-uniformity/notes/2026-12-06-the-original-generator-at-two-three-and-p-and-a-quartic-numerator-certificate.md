# 同一原低点在二、三和 $p$ 的整数坐标及四次幂分子证书

设 $p\equiv11\bmod24$ 是充分大的素数，$D=\mathbf Q(s),\ s=\sqrt{-p}$，$3\nmid h(D)$。原负项是 R1916 的 $L(f_-\chi_{-p},2)$，低曲线为
$$
 A:y^2=x^3-4p^3,\qquad B:y^2=x^3+108p^3 .
$$
令 $\phi:A\to B$ 为核在 $x=0$ 的有理三同源，$\widehat\phi:B\to A$ 为其对偶。$P$ 取 $A(\mathbf Q)$ 的一名自由生成元。R1965 给秩一，并在此充分大范围给 $\Sha(A)[p]=0$。写 $d_{\rm str}$ 为 R1973 的原低权严格参数。它经 R1959、R1963 读取对偶 $e_{\alpha^{-1}}\Sha(E_0/H_{3p})$；R1967 正 Robert 读取另一角色。

存在真整数 $u,b,v$，其中 $b>0,\ (u,b)=1,\ p\nmid ub$，且
$$
 P=(pu/b^2,p^2v/b^3),\qquad u^3=4b^6+pv^2.
$$
在这些原点数据上有
$$
 d_{\rm str}=0\ \Longleftrightarrow\ p\nmid v,\qquad
 L(f_-\chi_{-p},2)=0\ \Longrightarrow\ 72\mid b.                 \tag{1}
$$
若存在任意 $T\in A(\mathbf Q)$，在 $p$ 的 Néron 分量为非恒等且其 $x$ 坐标既约分子 $X$ 满足
$$
                            X\le p^4/4,                            \tag{2}
$$
则 $d_{\rm str}=0$。这使用一次真实有理三同源。该证书不预设满足阈值的点存在；它也没有把 $d_{\rm str}$ 的消失认作正 Robert 首项的消失。

## 1. 三同源真实全局类

写 $W=A[3]$。实际列为 $0\to\mathbf F_3\delta\to W\xrightarrow{q}\mu_3\delta\to0$，$\delta=\chi_D$。R1997 的低有限平面在三位的 $q$-像是实际有理单位线 $\langle[2]\rangle$。对 $q(\operatorname{Sel}_3 A)$ 限制到 $D$，得到 $D^\times/D^{\times3}$ 的反二次类，限制单射。好素外 $2,3,p$ 处未歧，于是相应赋值均为三倍。$p$ 处二次歧号使整个剩余局部 $H^1$ 为零（$p>3$，非平凡二次惯性无不变量）。二在 $D$ 惰，唯一素上的反赋值必为零模三。三在 $D$ 分裂，而 $\langle[2]\rangle$ 是单位线，两处赋值亦为零模三。虚二次 $D$ 单位仅 $\pm1$，$3\nmid h(D)$，故这个处处虚单位类为零。于是 $q$ 杀掉全部 $\operatorname{Sel}_3 A$。特别每个有理点属于 $\widehat\phi B(\mathbf Q)$，因为 $q$ 在 $[3]$ Kummer 类上给 $\widehat\phi$ Kummer 类。

全局 $\mu_3\delta$ 没有不变量，所以每个真实三 Selmer 类唯一来自 $H^1(\mathbf Q,\mathbf F_3\delta)$；后者在 $D$ 是普通反三次字符。在 $2$ 至多温歧，在三处的真有限原像是未歧线。确实 $D$ 在三处分裂，$\mu_3(\mathbf Q_3)=0$（写作加法挠群），$H^1(\mathbf Q_3,\mathbf F_3)$ 注入全局列的当地 $H^1(W)$。Weil 配对下它与 $q$ 的局部评价为局部互反，低有限空间自正交。因此有限原像包含于 $\langle[2]\rangle^\perp$；该线恰是未歧线，因为 $2$ 生成 $\mathbf Z_3^\times/\mathbf Z_3^{\times3}$。反向的维数亦为一：当地 $\dim E(\mathbf Q_3)/3=2$（一自由、一阶三点），$q$ 的像维一。因此全局低 Selmer 注入 $D$ 的模二射线的反三次字符空间（不要求三分裂）。底普通类数三素，剩余模二单位 $\mathbf F_4^\times$ 阶三，故其维至多一。真实秩一迫该字符线、低三 Selmer 均恰一维，且 $\Sha(A)[3]=0$。令 $\theta$ 为 $P$ 对应的非零字符，它在二处真正温歧，否则会是 $D$ 的非零普通三字符。R1997 的 $k=1$ 恰表示此唯一字符在三处分裂。由于上述当地注入，$P\in3A(\mathbf Q_3)$ 当且仅当 $k=1$。由 R1997，负中央零迫 $k=1$；由 R1992，负中央零另迫同一自由生成元落在 $8A(\mathbf Q_2)$。

$A,B$ 在 $\mathbf Q$ 都没有挠点：好素 $5,11$ 的 CM 非分歧迹为零，因而有理挠阶只可含 $2,3$（阶含 $5$ 也由 $11$ 的群阶排）。三除法多项式为 $3x(x^3+4a)$，其中 $a=-4p^3$ 或 $108p^3$，后一个三次因子无有理根，$x=0$ 亦无有理点。二除法 $x^3=-a$ 无有理根。故 $P=\widehat\phi(Q)$ 的有理原像唯一，且 $Q$ 亦为 $B(\mathbf Q)$ 的自由生成元；$\phi$-Kummer 类 $\kappa_\phi(Q)$ 正是上面的 $\theta$（通过 $A[\phi]\subset W$，复合同源为 $[3]$）。

## 2. 同一点的三个局部读数

R1965 在 $D$ 的歧 $p$ 位把 $P$ 送到好曲线 $E_4$ 的非零二挠剩余点。原 Heegner 点是自由生成元的奇数倍，故读数对 $P$ 成立。对任一非恒等分量有理点同理：将 $A$ 在 $\mathbf Q_p(s)$ 解扭到 $E_4$ 的坐标为 $(x/(-p),y/s^3)$，非恒等的分量给非零二挠约化。亦可直接用极小短式：非恒等分量约化为唯一奇点 $(0,0)$，于是 $v_p(x)>0,v_p(y)>0$，若 $v_p(x)\ge2$ 则 $v_p(x^3-4p^3)=3$ 不可能。因此 $v_p(x)=1,v_p(y)\ge2$。整 Weierstrass 方程在分母素处的负赋值总为 $(-2r,-3r)$，所以得到所列既约坐标。$u>0$，$v\ne0$。

在 $\mathbf Q_2$ 写 $\delta_0=-p\equiv5\bmod8$，方程常数为 $4\delta_0^3$。当 $x=2z$ 为偶整数时
$$
 (y/2)^2=2z^3+\delta_0^3
$$
在 $z$ 偶时余五，在 $z$ 奇时余三或七（模八），无解。故所有整数点均落在特殊纤维光滑点 $(1,1)$，所有非整数点在形式群，$A/A_1$ 阶二（例如 $x=5$ 真有点）。无有理二挠；形式群在深 $r\ge1$ 有深度 $r+1$ 的双倍：若形式点 $v_2(x)=-2r$，短式双倍公式给 $v_2(x(2T))=-2r-2$；对整数点直接给 $v_2(x(2T))=-2$。各连续形式商阶二，或用该紧一维无挠 pro-$2$ 群同构 $\mathbf Z_2$，得到 $8A(\mathbf Q_2)= A_3(\mathbf Q_2)$。因此 $P\in8A(\mathbf Q_2)\iff8\mid b$。

在 $\mathbf Q_3$，$\delta_0$ 为平方，以单位坐标换到 $y^2=x^3+4$。若 $x\equiv-1\bmod3$ 则右方为三模九，故无积分奇点。光滑加法剩余群阶三，点 $(0,2)$ 是阶三点并生成之，故 $A(\mathbf Q_3)=\langle(0,2)\rangle\oplus A_1$（在单位换模后），$3A(\mathbf Q_3)=A_2$ 由形式对数。因此 $P\in3A(\mathbf Q_3)\iff9\mid b$，得 (1) 的第二式。

在 $p$，特殊纤维恒等分量为加法群，$A_0/A_1=\mathbf F_p$。$\mathbf Q_p(s)$ 上的好超奇 $E_4$ 没有 $p$ 挠：非零形式 $p$ 挠的深度 $1/(p^2-1)$ 不在这二次值群（亦见 R1959 的局部计算）。所以 $A_0$ 是秩一无 $p$ 挠的紧 pro-$p$ 群，$pA_0=A_1$。给定非恒等分量点 $T$，$2T\in A_0$（例如下式给其为单位光滑点或形式点），而分量阶素于 $p$。直接在原短式算得
$$
 x(2T)=\frac{u(u^3+32b^6)}{4 b^2v^2}.
$$
分子模 $p$ 为 $36ub^6\ne0$，故 $2T$ 在形式群当且仅当 $p\mid v$。因 $p$ 奇且分量阶素于 $p$，$T\in pA(\mathbf Q_p)\iff p\mid v$。R1959 的共同严格核公式与 R1965 已证的同一曲线 $\operatorname{Sel}_p$ 维一给 $d_{\rm str}=0\iff P\notin pA(\mathbf Q_p)$，得 (1) 第一式。

## 3. 本原同源预像与 $p^4/4$ 阈值

设 $T$ 为 (2) 所试的真实点，仍以 $u,b,v$ 记其坐标。§1 有 $T=\widehat\phi(Q_T)$。短式三同源的标准公式可在此直接验证：若 $Y^2=X^3-27a_0$，$a_0=-4p^3$，则
$$
 x(\widehat\phi(X,Y))=\frac{X^3-108a_0}{9X^2},\qquad
 y(\widehat\phi(X,Y))=\frac{Y(X^3+216a_0)}{27X^3},\qquad
 y(\widehat\phi(X,Y))+\sqrt{a_0}
       =\left(\frac{Y+9\sqrt{a_0}}{3X}\right)^3 .
$$
取 $\sqrt{a_0}=2s^3=-2ps$。于是 $y_T+\sqrt{a_0}=(s/b)^3(2b^3+s v)$，故 $2b^3+s v=\omega^3$ 于 $D$。其立方为代数整数，故 $\omega$ 自身整。写 $\omega=(a+cs)/2$，$a,c\in\mathbf Z$ 同奇偶；本节字母 $c$ 指此整数。比较范数及实虚部，
$$
       4u=a^2+pc^2,\qquad 16 b^3=a(a^2-3pc^2),\qquad
       8v=c(3a^2-pc^2).                                          \tag{3}
$$
$p\nmid u$ 给 $p\nmid a$，第二式给 $a\ne0$，第三式给 $c\ne0$ 且 $p\mid v\iff p\mid c$。若 $p\mid v$，则 $4u=a^2+pc^2>p^3$，所以 $X=pu>p^4/4$。因此 (2) 迫 $T\notin pA(\mathbf Q_p)$；只要有一个如此有理点，自由生成元的像便也非零。其阈值涉及约分后的整数分子。

## 4. 同一生成元的原始六次方程

再假设负中央零，取回 $P,\ Q$。§2 已给 $72\mid b$。由前面的三同源立方公式及 $D$ 中 $\mu_3=1$，比较 $(s/b)(a+cs)/2$ 及 $(Y_Q+9\sqrt{a_0})/(3 X_Q)$ 的和差，得
$$
              Q=\left(-\frac{12pb}{a},\,\frac{18p^2c}{a}\right).
$$
若 $a,c$ 同偶，置 $a=2a',c=2c'$。$u$ 奇给 $a',c'$ 奇偶相反；$2b^3=a'(a'^2-3p c'^2)$ 迫 $a'$ 偶、$c'$ 奇且 $v_2(a)=2+3v_2(b)$。因此 $v_2(X_Q)=-2v_2(b)<0$，$Q$ 属 $B$ 的整数短式的形式盘。该处 $\phi$ 在形式群可逆：有理三同源的线性项为一，或由与 $\widehat\phi$ 的合成为奇数 $[3]$ 及原积分短式的显式同源验证。这样 $Q$ 局部来自 $\phi A$，与 $\kappa_\phi(Q)=\theta$ 在二处真温歧矛盾。故 $a,c$ 同奇。

在三处 $3\mid b,3\nmid u$；(3) 迫 $3\mid a,3\nmid c$，于是 $v_3(a)=3v_3(b)-1$。在 $q\ge5$，若 $q\mid a,c$，(3) 会给 $q\mid u,b$，矛盾。$p\nmid a$，故每个 $q\ge5$ 若除 $a$ 则不除 $a^2-3pc^2$，其在 $a$ 的赋值是三倍。于是 $a=9x^3$ 对某个奇整数 $x$。由 (3) 的赋值及 $a,c$ 同奇，$b=3xy$ 对某个整数 $y$；$3\mid x,\,8\mid y,\,3\nmid y,\,(x,y)=1$，且 $p\nmid xy$。代回得
$$
 p c^2+16y^3=27x^6,\qquad
 Q=\left(-4py/x^2,\,2p^2c/x^3\right),\qquad
 u=27x^6-4y^3.                                                     \tag{4}
$$
特别 $p\mid c\iff d_{\rm str}>0$ 在这个确定的原生成元上成立。(4) 保留了低曲线和有理同源预像的自由生成元条件。任取该型方程的一组局部解不自动给这个生成元，也不能代入 R1967 的另一正 Robert 槽。
