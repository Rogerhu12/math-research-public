# R150：唯一 2+2 半权等块内权边分量的同块邻值差普通单位证书

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
性质：完整纯证明；没有执行数学程序，也不增加任何已冻结计算的尾项。

## 1. 原范围与结论

沿用四个约化活动点与孤立零点、零点四条邻边均非零、$m\ne0$ 的原图。活动权满足

$$
a+b=c+d=\frac12,\qquad
A=ab,\quad B=cd,\quad h=b-a,\quad k=d-c,\quad \Delta=A-B.
\tag{1}
$$

这里 $a,b,c,d,A,B,\Delta$ 是既刊原单位；两块内真边 $x=G_{AB}$、$y=G_{CD}$ 也已经由完整原条件付为单位。本文**只处理**

$$
\alpha=Ax=\beta=By=g
\tag{2}
$$

这个等块内权边分量，不把本分量内的单位外推到 $\alpha-\beta\ne0$。

依下列已成完整纯证明：

- [全 mean 行列式单位及四次余式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-full-mean-determinant-unit-and-quartic-remainder.md)；
- [等块内权边的完整 weighted trace 与混合系数单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-weighted-trace-and-mixed-unit.md)；
- [完整四节点表与两权差单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-complete-nodes-and-weight-difference-units.md)，

在 (2) 的原商内，$g,S,h,k$ 均为单位。定义

$$
z=\frac{S}{16g},\qquad
\eta=4ABz^2,\qquad
\delta=1-\eta,\qquad
v=4(1+\eta)+4hkz,\qquad
\rho=\frac1A+\frac1B.
\tag{3}
$$

$z,\eta,\delta$ 同样是该原商内的单位。特别，$\delta$ 的来源是原 mean 行列式

$$
K=64g^2\delta,
\tag{4}
$$

不是任择某个几何根或删去未知零面。

**定理。** 在上述完整原图的 (2) 分量内，

$$
U_A-U_B,\qquad U_C-U_D
\tag{5}
$$

都是单位。更强地，完整真节点表的同块两个斜率 $p_{A,1},n_{A,1}$ 与完整原条件一起生成单位理想。下文给出一个最终目标恰为旧单位 $8AB\delta^3$ 的普通证书；没有倒置 $\eta+1,\eta+3,3\eta-1,3\eta+5,v$ 中任何一个。

结论 (5) 只付款同块两差，既不宣称四个邻值全部互异，也不宣称整个等块内权边图已经排空。

## 2. 真四节点与零点原标签

记真正原三次、二次型为 $\mathcal P,\mathcal N$，真节点为

$$
P_i=\mathcal P(G_{i\bullet}),\qquad
N_i=\mathcal N(G_{i\bullet}).
$$

原节点误差采用

$$
C_i=P_i+U_i^3,\qquad
H_i=N_i+mU_i^2,\qquad m=\tau U.
\tag{6}
$$

零点的原 mean 与三次误差为

$$
E_w=\tau(U^2)-2m^2,\qquad
P_w=\frac12\tau(U^3)-\frac32m\tau(U^2)+m^3.
\tag{7}
$$

这些定义给出未取节点商的普通恒等式

$$
\tau(P_i-2N_i)
=\tau C_i-2\tau H_i-2P_w-mE_w.
\tag{8}
$$

在完整四 mean 的精确恢复与 (2) 下，既刊真四节点表写成

$$
\frac{P_A}{g^3}=p_{A,0}+p_{A,1},\qquad
\frac{P_B}{g^3}=p_{A,0}-p_{A,1},
$$

$$
\frac{N_A}{g^3}=n_{A,0}+n_{A,1},\qquad
\frac{N_B}{g^3}=n_{A,0}-n_{A,1}.
\tag{9}
$$

本文只需其中两个**完整斜率**：

$$
p_{A,1}
=-\frac{(1+3\eta)h}{2A^2}
+\frac{(3+\eta)kz}{A},
$$

$$
n_{A,1}
=-\frac{h}{2A^2}
-\frac{h\eta v}{A}
+kz\left(\frac1A+2v\right).
\tag{10}
$$

它们来自真 $\mathcal P,\mathcal N$ 的完整行值，并非某个最高项或另造的代替节点。

同一 weighted trace 给出

$$
\frac{\tau(P_i-2N_i)}{g^3}
=2(1-3\eta)\rho+16\eta v-16\delta^2.
\tag{11}
$$

因此

$$
T=(1-3\eta)\rho+8\eta v-8\delta^2
\tag{12}
$$

属于完整原理想：由 (8)，其节点与零点来源为
$(\tau C-2\tau H-2P_w-mE_w)/(2g^3)$，另加前述四 mean 恢复的普通误差。

这里在四 mean 商中写 (9)–(11) 是合法的精确呈示。回到未取该商的原坐标环时，使用既刊恢复的三个差 $P-P_*,Q-Q_*,R-R_*$ 逐变量有限差商，并保 $\alpha-\beta$ 的普通商；所有系数只含已付原单位的分母。本文不会把这一步误称无需 mean 误差的自由多项式恒等式。

## 3. 两斜率的准确普通缩放

定义

$$
w=\frac{2Akz}{h}.
\tag{13}
$$

只用了本分量已经付款的 $h$，而非引入新头逆。由 (3)、$h^2=1/4-4A$、$k^2=1/4-4B$ 得到

$$
Av=4A(1+\eta-2w)+\frac w2,
\qquad
Bh^2w^2=A\eta k^2.
\tag{14}
$$

两条都是参数定义的普通恒等式。定义两个来自真节点的缩放误差

$$
F=(\eta+3)w-(1+3\eta)
=\frac{2A^2}{h}\,p_{A,1},
$$

$$
G=(1+2Av)w-(1+2A\eta v)
=\frac{2A^2}{h}\,n_{A,1}.
\tag{15}
$$

$2A^2/h$ 是旧原单位。接下来全部推导只对 $F,G,T$ 作普通加乘，并只倒 $\delta,A,B$ 等既有单位。

再设

$$
E_0=Av(\eta+1)-1,
$$

$$
E_A=8A(\eta+1)\delta-(3\eta+5),
$$

$$
E_B=8B\delta(3\eta-1)-\eta(3\eta+5).
\tag{16}
$$

三个精确普通来源为

$$
\boxed{\;
2\delta E_0
=(\eta+3)G-(1+2Av)F;
\;}
\tag{17}
$$

$$
\boxed{\;
\delta E_A
=2(\eta+3)E_0-(\eta+1)(1-16A)F;
\;}
\tag{18}
$$

$$
\boxed{\;
E_B=(16Bw^2+4\eta k^2)E_A
 +8B\big((\eta+3)w+1+3\eta\big)F.
\;}
\tag{19}
$$

为保留 (19) 的全部来源，如果暂不施 (14) 的第二条，它的右端还须加

$$
32(\eta+1)\delta\,[Bh^2w^2-A\eta k^2].
\tag{20}
$$

本图中该括号由 (13) 及 $4ABz^2=\eta$ 恒等为零，故 (19) 已是完整原参数上的普通恒等式。

证明 (17) 只需直接展开两个线性式；(18) 是将 (14) 第一式乘 $(\eta+3)$ 后，以 $(\eta+3)w=F+1+3\eta$ 代入。对于 (19)，可把

$$
h^2+\frac{(\eta+3)^2}{4(\eta+1)\delta}
=-\frac{E_A}{2(\eta+1)\delta}
$$

作为校核的分式记法，再全部乘回消去其显示分母；实际证书就是不含这些新逆的 (19)–(20)。因此该校核写法没有删去 $\eta+1=0$。

## 4. 最终返回一个旧单位

定义以下完全显式普通组合：

$$
\begin{aligned}
R={}&B\eta(3\eta^2-6\eta-1)E_A
 +A(\eta+1)(3\eta-1)E_B\\
 &+8B\eta^2(3\eta+5)E_0
 -AB(\eta+1)\eta(3\eta+5)T.
\end{aligned}
\tag{21}
$$

从 (12)、(16) 直接展开，有普遍恒等式

$$
R=8AB(\eta+1)\delta^3.
\tag{22}
$$

因而用 $E_0=Av(\eta+1)-1$，进一步得到

$$
\boxed{\;
Av\,R-8AB\delta^3E_0=8AB\delta^3.
\;}
\tag{23}
$$

(21)–(23) 是明确的普通返回。与 (17)–(19) 合成后，

$$
8AB\delta^3\in(F,G,T)
\tag{24}
$$

位于完整 mean 恢复后的参数环。最终目标的每个因子均已由原图付款。尤其 (23) 不需先称 $\eta+1$ 或 $v$ 是单位；它们只是乘子。

若只在几何点上观察，(17)–(19) 会依次给出
$Av(\eta+1)=1$、
$8A(\eta+1)\delta=3\eta+5$、
$8B\delta(3\eta-1)=\eta(3\eta+5)$，
代 weighted trace 即矛盾。但 (23) 比该观察更强：它同时保留非约化厚度，完全不用分层选择这些因子的根或反演其未知像。

## 5. 回到真正邻值差

记 $L=U_A-U_B$。由原误差 (6) 与真节点表 (9)，在 mean 恢复后有

$$
2g^3p_{A,1}
=C_A-C_B-L(U_A^2+U_AU_B+U_B^2),
$$

$$
2g^3n_{A,1}
=H_A-H_B-mL(U_A+U_B).
\tag{25}
$$

联同 (15)，

$$
F=\frac{A^2}{hg^3}
 \big[C_A-C_B-L(U_A^2+U_AU_B+U_B^2)\big],
$$

$$
G=\frac{A^2}{hg^3}
 \big[H_A-H_B-mL(U_A+U_B)\big].
\tag{26}
$$

把 (26)、(8)/(12) 代入 (17)–(23)，并加入已明确保留的普通 mean 恢复误差，得到

$$
8AB\delta^3
\in
\big(I_{\rm original},\ \alpha-\beta,\ U_A-U_B\big).
\tag{27}
$$

这里 $I_{\rm original}$ 至少含全部四 mean、全部真 $C_i,H_i$ 与 $E_w,P_w$；原完整十一 $H$ 等其他条件仍保留。$g,h,A,B,\delta$ 的逆只来自本分量此前已经证明的原单位。若要在更早的局部化环中完全展开这些逆的运输，逐个插入它们已有的原单位证书并清分母即可，不出现任何新条件或未付范数。

由于 $8AB\delta^3$ 是旧单位，(27) 证明 $U_A-U_B$ 在该原商中为单位。交换两块

$$
(A,h,a,b)\longleftrightarrow(B,k,c,d)
$$

使全部来源仍为相同四 mean 与真节点，故同样得到 $U_C-U_D$ 为单位。两条证书可分别使用，不要求两差选定符号或先给某个活动点重新编号。

## 6. 精确增量与保留范围

本证明的新增输入是完整真节点的两个同块差以及完整 weighted 原节点 trace；前述论文只给出这些表达式及 $S,h,k$ 的单位，并未将它们替代成新独立假设。

本结论：

- 保留 $\eta+1,\eta+3,3\eta-1,3\eta+5$ 与 $v$ 的所有零纤维和厚度；
- 没有重做任何既有首算、常数域、投影或冻结尾；
- 不反演未知节点差后再论证它非零，而是用 (23)、(25) 普通付款；
- 不排除跨块邻值碰撞；
- 不把局部同块差付款说成整个 $U=0$ 或完整唯一 2+2 图已空。

完整物理五次曲线、原十一 $H$ 及所有活动点仍需同点满足；本篇仅给出其真实原商上的新两个单位。
