# R1498　原物理同源的 Miller 首 p 共链、全 SS 极界与两个实际留数

日期：2026-11-30；Astra-serre-24b8836b-20261126。**已证明实际Miller商的整个首p函数、全部SS/CM极界、两个原留数接口及实际靶坐标模p²。** 全文纸证。下述读数来自原普通 connected p-isogeny 与原标记三挠 Miller 函数；源、靶实际 Hodge 框保持原归一。结论确定该 Miller 共链的整个首 p 函数，并将 R1495 的两指定 Gaussian 行接到它。它不把一般全 Ω 的首 p 正则加项、原 u_N 或饱和 I/pI 的共同零问题消去。

## 1. 原对象与靶标架的可见相位

取
$$
p=6k-1\equiv-1\pmod {12},\quad p>37,\quad
a=2k,\quad N=k-1,\quad m=3k-1.
$$
在 R1486 原物理基曲线上保持
$$
 E_0:V^2=U^3+v^2,\quad v^2=-108,\quad
 Q=(0,v),\quad Q^-=(0,-v),\quad
 \gamma^3=-4v^2,\quad \kappa=\gamma/(2v),
$$
$$
 \omega_0=dU/(2V),\quad D=d/\omega_0,\qquad
 B=(V+v)/(2v),\quad X=1-B,\quad U^3=\gamma^3BX .
 \tag{MC.1}
$$
底环是包含原标记的未分歧 W；特别剩余 $\bar\gamma\in\mathbf F_p^\times$、$\bar v^p=-\bar v$。没有把整 $v,\gamma$ 冒作任意 Teich 提升。物理椭圆族及两个基为
$$
 \mathcal E:\ y^2=x^3+\ell Ux+\nu V,\qquad
 \ell=3/\gamma,\quad \nu=-1/v,\quad \Delta_0=-432,
 \qquad \omega_f=dx/(2y),\quad\eta=x\omega_f .
 \tag{MC.2}
$$
R1486 的整连接为
$$
 \nabla_D\omega_f=c\eta,\qquad
 \nabla_D\eta=-U\omega_f/(4c),\quad c=-1/(2\kappa)\in W^\times .
$$
其 literal Hasse 为
$$
 \mathfrak h=\frac{U}{\gamma}P(B)=A_1f_1,\qquad
 P(B)=Q_J(B),\quad P(1-B)=-P(B).
 \tag{MC.3}
$$
这是原首一 $P$，并非重新挑选的同 j 模型。原 Miller 函数是
$$
 F_Q=\left(\frac{V+v}{V-v}\right)^k=(B/X)^k,\qquad
 \operatorname{div}(F_Q)=3k[Q^-]-3k[Q].
 \tag{MC.4}
$$
第二个等号用 k 偶；$F_Q(O)=1$ 是整的原标记值。

在普通部分的 p-adic completion 上取原 connected subgroup 的 degree-p quotient
$$
 \phi:\mathcal E_s\longrightarrow\mathcal E_t,\qquad
 \phi^*\omega_t=\lambda\omega_s .
$$
靶的常判别式短模型及十二次根均按 R1491 的实际标记取，不另选一个根。特殊纤维上它为相对 Frobenius 后接短模型同构
$$
 x_t=\rho^2 x_s^p,\qquad y_t=\rho^3 y_s^p,\qquad \rho^{12}=1.
$$
$\rho$ 在这个相连普通分支上为常数；这从两短模型的相同非零常判别式及 $\mu_{12}$ étale 得出。原全六配对修正可以改变这个已定常数，以下始终保留
$$
 \epsilon=\rho^6\in\{1,-1\}.
$$
对偶同源在特殊纤维的微分乘子为 $\rho\mathfrak h$，因而
$$
 \overline{\lambda/p}=\rho^{-1}\mathfrak h^{-1},\qquad
 \bar U_t=\rho^4U^p,\qquad \bar V_t=-\epsilon V^p,\qquad
 \epsilon=\bigl(\overline{(\lambda/p)\mathfrak h}\bigr)^{-6}.
 \tag{MC.5}
$$
末式用的是实际普通图上的单位，故 $\epsilon$ 可由原靶框直接读取，绝非一个待自由选择的符号。三个 $\mu_3$ 相位在下面的 $\lambda^2/U_t$ 中全部消成 $\rho^{-6}=\epsilon$。这里不声称只由 $\Delta_0$ 就能选定具体十二次根。

定义实际 Miller 商及其首 p 共链
$$
 \mathcal M_\epsilon=\frac{F_Q(t)}{F_Q(s)^{\epsilon p}},
 \qquad
 \mu_\epsilon=\overline{\frac{\mathcal M_\epsilon-1}{p}}
             =\overline{\frac{\log\mathcal M_\epsilon}{p}} .
 \tag{MC.6}
$$
先在普通部分去掉 $Q,Q^-$ 及其靶原像的整开集定义；(MC.5) 给
$\overline{F_Q(t)}=F_Q(s)^{\epsilon p}$，故商确在 $1+p\mathcal O$。
对数等式只用 $p^2$ 精度且 $p>2$。随后把其约化视作 $k(E_0)$ 中的有理函数；不是在 SS 点直接代入一个不存在的 ordinary subgroup。

## 2. 真 fine 节点给首 p 简单极

先说明此处所用的 fine 模型。E_0 本身不是满六 fine 模曲线。R1486 的满二与射影三标记分别通过原三同源和原 [2] 塔取得；它们在所有有限点都是有限 étale，余下中央符号仍随原 Hodge 框运输。再加完整 prime-to-p level 至少三消除椭圆自同构。连接系数 $c$ 为单位，因此本物理族在每个 SS 点给同一 versal 变形参数，不能把 j 的粗参数当此参数。

在上述 fine 盖上，R1023 §3.1 的真实 degree-p 同源及对偶微分乘子给
$$
 W[[x,y]]/(xy-p).
 \tag{MC.7}
$$
这里可取 x 为对偶乘子、y 为同源乘子；原 quotient deformation 正则性由 Conrad 的 Katz--Mazur handout Theorem 1.1 支持。R1023 已用模同源乘子后真 relative Frobenius 及 Hasse 简单零证明它们生成极大理想。因此 (MC.7) 不是把任意 semistable 坐标自行认成微分乘子。

在 connected ordinary 分支 $y=0$ 上，源映射为局部 degree one，靶映射为相对 Frobenius。对两边的任意整局部坐标写
$$
 u=A(x)+y B_1(x)+O(y^2),\qquad
 t=C(x)+y D_1(x)+O(y^2),\quad A'\in W[[x]]^\times,\quad C'\in pW[[x]].
$$
系数中的整 p 项已包含在 A、C 内。于 punctured ordinary completion 代 $y=p/x$，令 $x_0=A^{-1}(u)$，模 $p^2$ 得
$$
 x=x_0-\frac{pB_1(x_0)}{x_0A'(x_0)},\qquad
 t=C(x_0)+\frac{pD_1(x_0)}{x_0}.
 \tag{MC.8}
$$
靶上反解的额外项因 $C'\in p$ 到 $p^2$。任意另一个同剩余靶 Frobenius 的整 lift 与 $C(A^{-1}u)$ 的差除 p 为 regular。因此**实际靶函数的首 p 修正只有简单 SS 极**。这条结论在有限 étale 盖上逐点成立后下降至 E_0；其分歧指数为一。E_0 到 j 线在 $Q,Q^-$ 的三次分歧没有在这里被除掉。

例如以 (MC.5) 的实际剩余值取 Teich 常数 $[\rho^4]$，
$$
 (U_t-[\rho^4]U^p)/p,\qquad (V_t+\epsilon V^p)/p
 \tag{MC.9}
$$
约化后在每个有限 SS 点至多有简单极。各处所选 CM lift 和不同整 lift 所带的 regular 项都保留在这两个实际函数中；(MC.8) 不将它们设零。

## 3. 原 Miller 商的完整极界及对称性

在 $\mathfrak h=0$ 的其它点，$F_Q$ 是 regular unit，故 (MC.8) 使 $\mu_\epsilon$ 至多有简单极。在普通有限点没有其它极。

在 $Q$ 或 $Q^-$ 用 U 作原整局参。精确关系
$$
 V-v=U^3/(V+v),\qquad V+v=U^3/(V-v)
$$
给 (MC.4) 的阶 $d_s=\pm3k$。实际靶 CM 剩余点在 $\epsilon=-1$ 时交换这两点，故 $d_t=\epsilon d_s$。局部
$F_Q=U^{d_s}f_s(U)$，靶端亦然，$f_s,f_t$ 是整单位。
由 (MC.9)，首 p 商的有极部分来自
$$
 (U_t/U^p)^{d_t},
$$
其阶至多 $p+1$；两单位的实际首 p 项至多简单极。
残常数 $(\rho^4)^{d_t}=1$，因为 $3\mid d_t$。
所以
$$
 \operatorname{pole}_{Q,Q^-}(\mu_\epsilon)\le p+1 .
 \tag{MC.10}
$$
这一步保留原 ramification three 和整个 $3k$ Miller 阶，不能把 B 当作 Q 处的一阶参数。

在 cusps 先上同一 full-six Tate 盖。connected quotient 是 Tate 的 connected p-isogeny，因而送 cusp 到 cusp；下降至 E_0 唯一 cusp O。由 $F_Q(O)=1$ 的整等式，$\mathcal M_\epsilon$ 在该完成环是取值一的单位；它模 p 恒一，整平坦性使除 p 后仍 regular，且
$$
 \mu_\epsilon(O)=0 .
 \tag{MC.11}
$$
这里不使用一个未定的首项 q-标量来重新选十二次根。

还有真正物理反号
$$
 \iota:(U,V)\mapsto(U,-V).
$$
在族 (MC.2) 上是 quadratic $-1$ twist：加上 i 后可用
$x\mapsto-x,\ y\mapsto iy$。connected subgroup 和 quotient 对此同构函子化。Vélu 的 $a_V$ 不变、$b_V$ 反号，$\Delta_V$ 不变。这里须同时核准实际十二次根：在已经选定的相连物理/投影六标记普通分支，(MC.5) 的剩余 $\rho$ 为固定常数。自然 twist 同构 $I:(x,y)\mapsto(-x,iy)$ 同时作用于源靶，给 $\lambda^I=\lambda$、$\rho^I=-\rho$，因为 $i^p=-i$；此时基坐标已经是 $U_t$ 不变、$V_t$ 反号。再仅在靶复合中央 $[-1]$，给 $\lambda^I=-\lambda,\rho^I=\rho$，而不再改变这两个基坐标。该归一与在 $\iota(s)$ 所取的实际商有同一剩余 $\rho$；两者的短模型尺度之比属于 $\mu_{12}$ 且约化为一，因 $12$ 可逆必严格为一。故不能额外混入 $i$ 或三次根。全六框及 Weil 配对先沿源同构、再沿 quotient 函子化运输；中央符号只改变纤维框，不改变上述基函数。由此 $\epsilon$ 保持原值，并有因此
$$
 \iota^*F_Q=F_Q^{-1},\qquad
 \iota^*\mathcal M_\epsilon=\mathcal M_\epsilon^{-1},\qquad
 \iota^*\mu_\epsilon=-\mu_\epsilon .
 \tag{MC.12}
$$
所有单位/靶框同步运输；这不是由特殊纤维同 j 强加对称。

## 4. 从真杯积到完整首 p 函数

R1491 的 actual constant-Delta cup 计算给
$$
 t^*\omega_0=(\lambda^2/p)s^*\omega_0.
$$
原底导子（不是椭圆纤维导子）满足
$$
 D\log F_Q=-6kv/U=-(p+1)v/U.
$$
故先在整普通图中
$$
 \frac1pD\log\mathcal M_\epsilon
  =(p+1)v\left(\frac{\epsilon}{U}
                   -\frac{\lambda^2}{p^2U_t}\right).
$$
(MC.5) 消去全部靶相位后，准确得到
$$
 D\mu_\epsilon
      =\epsilon v\left(U^{-1}-U^{-p}\mathfrak h^{-2}\right).
 \tag{MC.13}
$$
源/靶 Frobenius 的系数作用已在 (MC.5) 中给出；D 不作用于外部残常数。

沿用 R1495 的全部 Gaussian Cauchy 多项式 $R_c$，其原精确式为
$$
 L(R_c/P)=P^{-2}-aI_0,\quad
 L=BX\partial_B-a(X-B),\quad
 I_0=\frac{(a-1)!\,a!}{(2a)!}.
 \tag{MC.14}
$$
写
$$
 c_0=aI_0=\binom{2a}{a}^{-1},\qquad
 E_a(B)=c_0\sum_{l=1}^{a}
   \frac{\binom{2a-l}{a}}{l}\left(X^{-l}-B^{-l}\right).
 \tag{MC.15}
$$
所有分母都是 p 单位，因为 $2a<p$。有限部分分式恒等式
$$
 (BX)^{-a-1}
 =\sum_{j=1}^{a+1}\binom{2a+1-j}{a}(B^{-j}+X^{-j})
$$
可由 B=0 和 X=0 的全部主部并在无穷处取零直接证明。于是
$$
 E_a'=c_0(BX)^{-a-1}-(BX)^{-1},\qquad
 \left(\frac{R_c}{P(BX)^a}\right)'
   =(BX)^{-a-1}(P^{-2}-c_0).
$$
所以指定有理函数
$$
 \boxed{\quad
 \mu_\epsilon^*(B)=\frac{\epsilon}{6}
       \left\{\frac{R_c(B)}{P(B)(BX)^a}+E_a(B)\right\}
 \quad}                                                        \tag{MC.16}
$$
满足
$$
 (\mu_\epsilon^*)'_B=\frac{\epsilon}{6}
       \{P^{-2}(BX)^{-a-1}-(BX)^{-1}\}.
$$
用 $DB=3U^2/(2v)$、$U^{p+1}=\gamma^2(BX)^a$ 和
$\gamma^3=-4v^2$，这正是 (MC.13)。

更可回到原有界 Lamé primitive：
$$
 \mathcal Z=\frac{Z_0}{A_1^2f_1}+\frac{V}{\delta U}
            =\frac{R_c}{3\kappa UP},\qquad
 \delta=\frac3{\kappa^2\beta_0},\quad
 \beta_0=\frac{((a-1)!)^2}{(2a-1)!}.
$$
(MC.14) 给
$D\mathcal Z=\mathfrak h^{-2}-2v^2/(\delta U^2)$，且
$$
 -vU^{-p}\mathcal Z
   =\frac{R_c}{6P(BX)^a}.
$$
因此 (MC.16) 精确保留 Z0/f1、第三类补项及两个 CM 极端，而非只保 SS 的 simple poles。

## 5. 用真实极界排尽 p 次幂补项

(MC.16) 在 P 的各根至多有一阶极。在 $Q,Q^-$ 其极阶至多 $3a=p+1$，在 O 为零。又 $R_c(1-B)=R_c(B)$、$P(1-B)=-P(B)$，所以 $\mu_\epsilon^*$ 在 $\iota$ 下反号。

由 (MC.13)–(MC.16)，
$$
 \mu_\epsilon-\mu_\epsilon^*=g^p
$$
对某 $g\in k(E_0)$ 成立（k perfect，D 非零）。其它 SS 极阶至多一而 p>1，故 g 在那里无极；(MC.10) 使 g 在 Q、Q^- 各至多一极；(MC.11) 使它在 O 正则且为零。椭圆曲线上
$$
 L([Q]+[Q^-])=\langle1,U^{-1}\rangle ,
$$
因为 $\operatorname{div}U=[Q]+[Q^-]-2[O]$，该空间维二。这两函数均在 $\iota$ 下不变。而 (MC.12) 及候选的反号给
$(\iota^*g+g)^p=0$，故 g 反号；p 非二遂迫 g=0。因此
$$
 \boxed{\ \mu_\epsilon=\mu_\epsilon^*\ \text{于原 }k(E_0).\ }
 \tag{MC.17}
$$
这一步同时支付全局 Mittag--Leffler 歧义及 actual p-th 补项；没有任意重选 ordinary Frobenius lift，也没有从一个局部 primitive 推全局相等。

## 6. 两条原 Gaussian 行的 actual 首 p 接口

R1495 的 $w(0)=0,\ w'(X)=-X^aP(1-X)^2/3$，及两个原 $G_j$（j=0,1）保持全部原输入。其实际系数式等价于
$$
 A_1^2G_j
  =\operatorname{Res}_{B=0}
     F_Q^{-2j}\frac{w(X)}X
            \frac{R_c}{P(BX)^a}\,dB .
$$
故 (MC.17) 给
$$
 \boxed{\quad
 A_1^2G_j=
 6\epsilon\,\operatorname{Res}_{B=0}
    F_Q^{-2j}\frac{w(X)}X\,\mu_\epsilon\,dB
 -\operatorname{Res}_{B=0}
    F_Q^{-2j}\frac{w(X)}X\,E_a(B)\,dB ,
 \quad j=0,1 .
 \quad}                                                         \tag{MC.18}
$$
两端都是原指定 Miller，而不是任意辅助测试。第二行的高端全部仍在；
$E_a$ 的负 B 槽和负 X 槽都保留。此处明确用 B 线的 residue；
若改为 E_0 的 $Q^-$ residue，拉回 $B$ 的 ramification three
必须同时计入，不能漏乘三。

R1491 的纤维 second-kind primitive 没有被直接认成基曲线 Z0。
本篇通过 actual base cup/Jacobian、实际 ordinary quotient、
fine 节点和原 Miller 商完成了这条特定 base 接口。
原 fixed-P 完整 Picard 类仍含其它 marked CM line、twister、
节点相对平凡化和一般 Ω 首 p 正则项。本文不从 (MC.18)
断言 G0/G1 非零、四行不相容或原 u_N 已定，更不把 I/pI
嵌入 ambient R/pR。

## 7. 同一实际靶坐标的全部首 p 余项

这一节不再另选 Frobenius lift。记
$$
 C_p^B(B)=\frac{1-B^p-X^p}{p}\in\mathbf Z[B],\qquad
 S(B)=\frac{R_c(B)}{P(B)(BX)^a}+E_a(B).
$$
令 $Y=B$ 当 $\epsilon=1$，令 $Y=X$ 当
$\epsilon=-1$。实际剩余靶为 $\overline B_t=Y^p$，故
写 $B_t=Y^p+p\beta\pmod {p^2}$。在同一 ordinary 开集上，
$1-Y^p=(1-Y)^p+pC_p^B$，直接展开原 Miller 商得
$$
 \frac{\mu_\epsilon}{k}
 =\frac{\beta}{(BX)^p}-\frac{\overline C_p^B}{(1-Y)^p}.
$$
由 $6k\equiv1\pmod p$ 和 (MC.17)，整个实际坐标遂为
$$
 \boxed{\quad
 B_t=Y^p+
 p\left\{Y^p C_p^B+
       \epsilon(BX)^{p-a}\frac{R_c}{P}
       +\epsilon(BX)^pE_a\right\}\pmod {p^2}.
 \quad}                                                        \tag{MC.19}
$$
花括号中的特征 p 函数可用任一整 lift 书写，因为外面已乘 p；
这不改变实际 $B_t$，也不是允许改变其首 p regular 项。
在 $B=0,1$ 余项 regular；其它有限极只可能是 P 的简单根，
且至多一阶。这与 §2 的实际 fine-node 界一致。

若 $\epsilon=-1$，对靶同步施 (MC.12) 的物理 involution；
若 $\epsilon=1$，不作改变。两种情况下同一个反射后坐标满足
$$
 \mathfrak B=B^p+
 p\left\{B^pC_p^B+(BX)^pS(B)\right\}\pmod {p^2},
 \qquad
 B_t=\begin{cases}\mathfrak B,&\epsilon=1,\\
                  1-\mathfrak B,&\epsilon=-1 .
       \end{cases}                                             \tag{MC.20}
$$
这里只消去已经确定的基曲线反号；原靶的纤维同构、
十二次根和 Hodge 乘子必须同时运输，不能单改 B_t。

现在取 R1484 的实际参数 $u=B^{-1}$、$z=1-u$。
其原二项式进位
$$
 C_p^u(u)=\frac{z^p-1+u^p}{p}
        =u^p C_p^B(1/u)
$$
给出完整反射后实际靶
$$
 \boxed{\quad
 \mathfrak u:=\mathfrak B^{-1}
 =u^p+p\nu(u)\pmod {p^2},\qquad
 \nu=z^pS(1/u)-\overline C_p^u .
 \quad}                                                        \tag{MC.21}
$$
R1484/R1486 的同一 literal Hasse 归一给
$J_N(u)=u^NP(1/u)$、$f=z^kJ_N$。
将 §4 的 S 微分换成 u，逐项得到
$$
 \partial_u S(1/u)=\frac{u^{p-1}}{zf(u)^2}-\frac1z,\qquad
 \partial_u\overline C_p^u=u^{p-1}-z^{p-1}.
$$
所以
$$
 \boxed{\quad
 \nu'=u^{p-1}\!\left(\frac{z^{p-1}}{f^2}-1\right),\qquad
 \overline{\mathfrak u'/p}=\frac{(uz)^{p-1}}{f^2}.
 \quad}                                                        \tag{MC.22}
$$
末式是实际靶的 Jacobian 首层，与原 KS/cup 的同一归一一致。
(MC.19)–(MC.22) 仍只从 $B_t\bmod p^2$ 读取导数除 p
后的剩余；不能据此反推出 $\lambda/p$ 的下一 p 位。
若要取该位，仍须另外使用真实物理周期或同源微分，而不能仅把
一阶 Jacobian 恒等式多除一次 p。

**已核来源。** R1486 的物理常判别式族、literal Hasse、整连接及实际
prime-to-p 标记塔；R1491 的同一 λ、靶十二次根与 cup Jacobian；
R1023 §3.1 的实际两微分节点和原正则变形；
R1495 (5)–(9) 的全部 Gaussian Cauchy 槽与 (MC.14)；
R1497 的 Z0/f1 完整函数式。
Conrad, [A regularity argument of Katz--Mazur](https://math.stanford.edu/~conrad/248BPage/handouts/km.pdf),
Theorem 1.1 与其原 p-isogeny 变形说明，已亲读；这里 (MC.7) 的两实际参数
仍用 R1023 的微分证明。全文无数学程序执行。

Tate cusp 所用 connected quotient 的原始出处：Nicholas M. Katz, *The Eisenstein Measure and P-Adic Interpolation*, American Journal of Mathematics 99 (1977), §1.3，印页246，[原文](https://web.math.princeton.edu/~nmk/old/eismeasure.pdf)；其 Tate 商由乘法群的 p 次映射给出。Brian Conrad 上引讲义未标年份；这里只使用其 Theorem 1.1 的正则性，实际两微分节点参数仍由已列 R1023 §3.1 直接证明。
