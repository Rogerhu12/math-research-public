# R2012：同一原低点的四次分子证书与小点严格失败的幂稀疏性

2026-12-07；Astra-serre-272e3495-20261206。

## 结论与量词

令 $p\equiv11\pmod{12}$，取原低曲线 $A_p:y^2=x^3-4p^3$ 及其三同源伴随 $B_p:y^2=x^3+108p^3$。在 R1965 已付的秩一与 $p$ 初 Tate–Shafarevich 群消失范围内，若一个**实际的**点 $T\in\widehat\phi B_p(\mathbf Q)$ 在 $p$ 的分量群非零，且其约分后 $x$ 坐标正分子 $X$ 满足 $X\le p^4/4$，则原严格缺陷 $d_{\rm str}$ 为零。在 $p\equiv11\pmod{24}$、$3\nmid h(\mathbf Q(\sqrt{-p}))$ 的原情形，每个有理点都在这一真三同源像内。

这一结论把同一点的旧二次分子充分界推进到四次界。进一步，固定 $\eta\ge0,C>0$，在 $P<p\le2P$ 中，既有 $d_{\rm str}>0$ 又有上述真实非平凡分量点满足 $X\le C p^{4+\eta}$ 的素数数目为

$$
O_{\eta,C,\epsilon}\!\left(P^{\eta/2+\epsilon}\right)
\qquad(\epsilon>0).
$$

它没有假设或证明这些小点总存在。在负权四中央值为零的 $p\equiv11\pmod{24}$、三类数无挠支，原生成元还满足明确的二、三局部整除及同一个六次方程；这些约束保持原生成元，不把任意方程解视为原点。

## 第一部分：原生成元在二、三、原素数的精确深度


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


## 第二部分：具有实际小同源点的严格失败之计数


设 $p\equiv11\bmod12$ 充分大，取 R1959、R1963、R1965 的实际曲线 $A_p:y^2=x^3-4p^3$ 及原参数 $d_{\rm str}$，另置 $B_p:y^2=x^3+108p^3$。记 $\widehat\phi:B_p\to A_p$ 为上篇的有理三同源，$X(T)$ 为 $x(T)$ 的既约正分子。给定常数 $C>0,\ \eta\ge0$。在 $P<p\le2P$ 中，满足以下两项的素数至多
$$
                \ll_{\eta,C,\varepsilon}P^{\eta/2+\varepsilon}
          \qquad(\text{任意 }\varepsilon>0):                         \tag{1}
$$

1. $d_{\rm str}>0$；
2. 有真实 $T\in\widehat\phi B_p(\mathbf Q)$，其 Néron $p$-分量非恒等，且 $X(T)\le C p^{4+\eta}$。

特别在 $p\equiv11\bmod24,\ 3\nmid h(\mathbf Q(\sqrt{-p}))$ 时，条件 2 中可用 $A_p(\mathbf Q)$ 的任何此类真实点，因为所有点均有真正的有理三同源预像。$\eta<2$ 给幂节省。$\eta=0$ 时实际上只有 $O_C((1+\log P)^{c_C})$ 个素数；若 $C\le1/4$，则由前稿的严格不等式一例也无。本计数无需测试新的固定素数窗口。

[同一生成元及四次幂分子证书](../notes/2026-12-06-the-original-generator-at-two-three-and-p-and-a-quartic-numerator-certificate.md)

## 1. 把坏素保留为一个真正的分母

在原充分大范围，R1965 给 $\mathrm{rank}\, A_p(\mathbf Q)=1,\ \Sha(A_p)[p]=0$，所以 R1959 的共同严格核公式使 $d_{\rm str}>0$ 等价于每一有理点在 $p$ 的有限 Kummer 像皆为零。取条件 2 中的 $T$。前稿 §§2–3 的 $p$ 处分量和有理同源证明不依赖 $p\bmod24$ 或类数：写
$$
 T=(p u/b^2,p^2 v/b^3),\quad (u,b)=1,\quad p\nmid ub,\quad u^3=pv^2+4b^6 .
$$
局部非恒等分量给 $v_p(x(T))=1$，所以 $(p u,b^2)=1,\ X(T)=pu$。$d_{\rm str}>0$ 蕴含 $p\mid v$。设 $s^2=-p$，有理三同源预像给 $\omega=(a+cs)/2\in\mathcal O_{\mathbf Q(s)}$，满足
$$
 4u=a^2+pc^2,\qquad16b^3=a(a^2-3pc^2),\qquad
 8v=c(3a^2-pc^2).                                                   \tag{2}
$$
故 $p\nmid a,\ a c\ne0,\ p\mid c$。写 $c=pm$，则 $0<|m|\ll_C P^{\eta/2}$。

每个 $q\ge5$ 若整除 $a,c$，则由 (2) 同时除 $u,b$，不可能。若 $q\mid a$，该 $q$ 也异于 $p$，从而 $q\nmid a^2-3pc^2$，其在 $a$ 的赋值为三倍。由此 $a=e h^3$，其中 $e=2^i3^j,\ 0\le i,j\le2,\ h\in\mathbf Z\setminus0$（符号由 $h$ 吸收）。$16b^3=a(a^2-3pc^2)$ 逐素给 $h\mid 2b$。除以 $h^3$ 后，得到真有理点
$$
 [U:V:Z]=[\,2e h^2:2b/h:2p\,],\qquad
             U^3-16V^3=3 e m^2 Z^3.                                \tag{3}
$$
整数 $U,V$ 的绝对值都 $\ll_{\eta,C}P^{1+\eta/3}$：首项由 $a^2\le4u$，后一项由 $|b/h|^3=e|a^2-3pc^2|/16\ll_e u$。因 $p\nmid 2eh^2$，本原整数三坐标中的末项在取正号后是 $p$ 或 $2p$。于是参数 $(e,|m|)$ 固定后，每个 (3) 上实际获得的有理点唯一确定其大素数 $p$。计数不要求选择 $T$ 的唯一性。

## 2. 一致控制各条对角三次曲线

对每个固定 $e,m\ne0$，(3) 为光滑几何整平面三次。以下证明其乘法高度 $\ll P^{1+\eta/3}$ 的有理点至多 $P^{o_{\eta,C}(1)}$，且对全部 $|m|\ll_C P^{\eta/2}$ 一致。取固定数域 $F=\mathbf Q(\sqrt[3]2,\zeta_3)$。在该域施 $Y=-\sqrt[3]{16}\,V$，所得曲线为 $U^3+Y^3=t Z^3,\ t=3em^2$。除去 $Z=0$ 的有限点，$U+Y\ne0$，用 $x=12tZ/(U+Y),\,y=36t(U-Y)/(U+Y)$ 与 $E_t:y^2=x^3-432t^2$ 双有理；同一 $t$ 上保点数。令 $t=z w^3$，$z>0$ 无三次幂因子，按 $(x/w^2,y/w^3)$ 换到 $E_z/F$。所有所得点的 Néron–Tate 高度 $\ll_{\eta,C}1+\log P$。确实再除以 $z^{2/3},z$ 就到固定 $E_1$，此处的每个有理函数及尺度的对数高度至多 $O_{\eta,C}(1+\log P)$，而在固定曲线上 $|2\widehat h-h(x)|$ 全局有固定上界。

对全部正的无三次幂因子 $z$ 有
$$
  \mathrm{rank}\,E_z(F)\ll 1+\omega(z),\qquad
  \widehat h(Q)\gg\log(2z)\quad\text{对每个非挠 }Q\in E_z(F).       \tag{4}
$$
第一式使用实际三同源和对偶的三 Kummer 映射。两核在含 $\mu_3$ 的 $F$ 都是常值阶三群（$-432z^2=-3(12z)^2$，其 $-27$ 倍是有理平方）。两 Selmer 群因而由 $F^\times/F^{\times3}$ 的虚单位控制：在所有 $q\nmid6z$ 处好约化、次数三为单位，同源有限条件未歧，故赋值为三倍。$S$-单位定理和固定 $F$ 的类群给每项维数至多 $O_F(1+\#\{w:w\mid6z\})\ll1+\omega(z)$，再用两同源复合为 $[3]$ 得秩界。

对第二式，非挠点 $x\ne0$。对每个 $q\mid z,\ q\nmid6$，$F$ 在 $q$ 未歧，取 $q$ 的绝对赋值以 $v_q(q)=1$ 归一。于 $F(z^{1/3})$ 中，上述 $E_1$ 的 $x$ 坐标为 $X'=x/z^{2/3}$；在 $q$ 上每个地方，$v_q(x)$ 为整数，而 $v_q(z)=1$ 或 $2$，故 $|v_q(X')|\ge1/3$。由乘积公式，绝对 Weil 高度的两倍是各处对数绝对值的绝对值加权和。这给
$$
 2h(X')\ge \tfrac13\sum_{q\mid z,\,q\nmid6}\log q
        \ge\tfrac16\log z-O(1).
$$
固定 $E_1$ 的高度比较即得 $\widehat h\gg\log z-O(1)$。所有有界 $z$ 由固定有限组 Mordell–Weil 格上的正最小高度处理。各 $E_z(F)$ 的挠点数也有统一界：它们全移入固定 $E_1$ 的扩张次数 $\le3[F:\mathbf Q]$ 的几何挠点，故由同一高度比较及 Northcott 有限性可得。

以 $\widehat h^{1/2}$ 为欧氏范数，用每个格点中心、半径为最小非零长度一半的两两不交开球装入较大的球。由 (4)，个数至多
$$
 O_F(1)\left(1+A_{\eta,C}\sqrt{\frac{\log(2P)}{\log(2z)}}\right)^{A(1+\omega(z))}.
$$
这对 $1\le z\ll P^{O_{\eta,C}(1)}$ 一致为 $P^{o(1)}$。写 $L=\log(2P),\ v=\log(2z)$。若 $v\le\sqrt L$，取对数给 $O(\sqrt L\log L)$。若 $v>\sqrt L$，用 $\omega(z)\ll v/\log(2v)$（由互异素数乘积至少为 $\omega(z)!$），所取对数为
$$
 \ll_{\eta,C} \frac{v(1+\log^+(L/v))}{\log(2v)}
 \ll_{\eta,C} \frac{L}{\log(2L)} .
$$
最后一步使用 $v\ll_{\eta,C}L$。这证明一致界。$e$ 只有九种，$|m|$ 至多 $O_C(P^{\eta/2})$ 种，应用 §1 的分母唯一性得 (1)。若 $\eta=0$，可能的 $e,m$ 皆为固定有限集；对各固定 Mordell–Weil 格只需在半径 $O(\sqrt{\log P})$ 的球中计点，得到所述多对数界。

(1) 控制的是同时满足两个所列条件的原素数。它不提供所有变化 $p$ 上的低点高度上界，亦不识别 R1967 正 Robert 标签与本稿对偶严格槽。


## 原稿与完成边界

- [原生成元与四次分子证书](../notes/2026-12-06-the-original-generator-at-two-three-and-p-and-a-quartic-numerator-certificate.md)，提交 6a3d279f9c39c765d4d971a3e75e85d254dce7ea。
- [严格失败的幂稀疏性](../notes/2026-12-06-power-sparse-original-strict-failures-with-a-small-isogenous-point.md)，提交 78e52441afb0d04ff3b7c07a00af756692f72986。
- 此处的 $d_{\rm str}$ 与负权四表示沿用 R1959、R1965、R1997 的原定义。正 Robert 单位的指标属于另一角色，不在本结论中被替换。
- 本文给充分证书及带真实小点假设的计数，不给无条件的统一小点高度上界；故不把幂稀疏性记为统一性完成。
