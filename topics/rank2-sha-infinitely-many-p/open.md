# 原曲线通常主部的无穷素数问题

## 完成目标与当前状态

进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）。须证明一条固定的有理秩至少二曲线，对无穷多个不同研究素数 $p$ 有整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限；固定有限族中每次至少一条通过也足够。**目标尚未完成。**

当前主对象为 $E_{225}:y^2=x^3+225$，有理秩和解析秩准确二；原有限族还含 $E_{-648},E_{-200}$，另有固定非CM秩二曲线 $389a1:y^2+y=x^3+x^2-2x$。有限个已证通常主部、单素数算法及等价判据不替代无穷素数结论。全部旧问题逐字保存在 [本次更新前的完整页](open-through-r1558-first-cartan-comparisons-20261209.md)，沿其中链接保留更早问题；下列只重排目前可继续的具体工作。另读 [GAPS](GAPS.md)、[完整结果索引](results.md) 与 [HANDOFF](HANDOFF.md)。

## 2026-12-09 23:53：完整原测度、整数返回与真固定族

**原惯性功能已有完整整谱。** R1561给原有限图的全部奇导字符、整Cauchy插值及完整Rubin理想 \((\mathscr L_{225})=(Y^2\Delta^2)\)，并付 \(\mu_\Delta=0\)。负整数处 \(N_p(-d)\) 精确等于同一 \(\Delta\) 在主字符点的值乘单位；非零负移及 \(\lambda=2+2\operatorname{ord}(\Delta\bmod p)\) 不等于原 \(\Delta(0)\ne0\)。

**R1563换成固定有理矩阵与整数序列。** 同degree360真实参考给 \(R_{(p+1)i}=F_p(g^{(p+1)i}-1)\)，原功能为 \(F'_p(0)\)。二项返回 \(H_{K,a}\) 的精确Stirling余项、真正正Smith数、指定行窗的共同非零det均已证明。逐素有理Cayley插值又给整数序列：乘单位版保完整原理想，加 \(Z^2\) 版精确保原一导，消掉参考值的乘积分母。全CRT预算除 \(X^2\) 准确趋 \(\frac12\sum p\log p/((p-1)(p+1)^2)\)。其最后native模量与返回阈值的斜率已逐项比较，不能从这个上界本身声称矛盾；须用实际小代表、二项消去或原数据的跨列相关。Pascal标度在共深度时det就是标量返回的乘积，并未新增独立period。[完整证明](results/R1563-fixed-rational-binomial-returns-and-smith-lattices-of-the-original-signed-derivative.md)

**原ordinary功能现在由完整投影读取。** R1562给未加flag的N19反循环log平方 \(-72W(\delta,4)\log_p(\lambda_7/\bar\lambda_7)^2\ne0\)，并以三条真norm-one壳精确回原有限群环；原二阶的径向余项已在每深度消去。四unit weight-two theta的概率球投影准确亏 \(2a-1\) 位，整迹才是原primitive sum乘单位。更直接的真实单列theta满足 \(D_{M,n}=C_{M,n}+C_{M,n-1}\)，有全有界测度身份 \((1+U)e_{\rm ord}\mathcal F=12\alpha^2(\alpha-\beta)^{-1}\Theta_f g_\alpha\)，以及整球迹 \(12P_a(\chi)g\)。所需非零是**原ordinary投影后的二阶**；固定13/19壳的raw非零仍可能落在被投掉的成分。[单列完整源](notes/2026-12-09-the-two-quaternion-columns-and-the-integral-spherical-trace-of-the-native-ordinary-measure.md)

**R1564只采用真实rank2 first characters。** \(E_{37},E_{37^3},E_{-648}\) 的四截面同到degree2664，端点恰三条原未知数；同度的old质量差虽非零，却在独立Hecke角色。小导数完整3696模型证书给split109两条真实rank2的平方类mask。继续支付有限非对角算子对原study-prime功能的完整返回，不能由切到old正值的任意投影证明原族非零。[完整证明](results/R1564-fixed-rank-two-first-character-families-and-their-genuine-local-transfers.md)

原第一/第六Euler核另有56个有限精确Smith证书，已从原有理系数验证高阶核确有额外负格；尚无同一非零det的全prime渐近账。原Heegner路线的高字符usual上界仍保留，下一接口仍是固定曲线的平凡槽。以上结果均未完成无穷素数目标。

## 2026-12-09 22:23：原输入的新接口与正在补的传递

**同一原矩阵的首圈和余项。** R1557的整monic根基把加权中心精确保精度地放到整条反对角线；但在$h=n+2$仍有真$p^{-1}$极点。消去该负格后，small Schur模$p$就是原先低阶Hankel，不能由高中心零推其降秩。两Gauss比较det的全部正负赋值已有固定乘积公式，首带的整小块也已算出；这不自动给原marked小块同样结论。

R1561进一步支付全部真首圈极点后的analytic tail。设$M=ph$，惯$\delta=1$、普$\delta=0$，$P_{1,\epsilon}=S_p+H_p$，其中$S_p$是所有首圈真实principal parts，则
\[
 \|H_p\|_{p^{-4/M}}\le p^{\delta-4(p-2)/M}.
\]
在$p>17,m\ge2h$，原矩阵的$h$个最大负Smith准确为$q+1$（$b$次）和$q$（$h-b$次），其中$2m-h-1=qh+b$；其余块的分母指数至多
$\lfloor\delta+4(2m-p)/M\rfloor$。这是各p的native符号，**不能把相反符号的首圈log删去或免费合成一个固定核**。全p算术任务转到真实剩余块及其与已付Gauss比较的列关系。

**真正正则的代数frame和同det剪切。** 固定$k,L$，令$j=2,\ldots,k+1$，
$z_j=KA^{Lj-1}$，
$\omega_{j,\epsilon,P}=t^6f_2W\,P(K/A)A^{2Lj-2+\epsilon}K^{1-\epsilon}dt$。
原PF点$(t,A,K,A',K')=(0,1,0,0,1)$处一切正则，$D_tz_j=1$。同一组整数插值权把
$\mathcal D_j^p(\mathcal D_j(\omega/dz_j))/(p+1)!$
读回$[Z^{p+\epsilon}]PY$至任意固定$p^k$。取五个场还同时读所有$1\le l<p$的原$y_{l(p+\epsilon)}$，不随$l,p$增加场数。惯性初始frame剪切$A\mapsto A+\lambda K$给
$y_i(\lambda)=\sum_d\binom id\lambda^{i-d}y_d$，由Pascal双边unit变基保每个原principal det；特征$p$的五个场沿同一条$b\partial_\lambda$。第一除$p$后的整个剪切多项式已有固定$y_6$单位的非native项，坏条件只落原$\lambda=0$角。**下一具体计算是这组正则场的模$p^2,p^3$提升和原marked剩余块，不能用首层剪切非零或单个角整除替代全connection。** 完整源及R1561保留所有factorial。

**普通单sphere的独立正输入与原Hecke输出。** R1559的同一CM frame已给水平二阶平方等于垂直二阶平方，原mod$p$测试是深度二sphere上的Fermat商平方和$S_{p,2}$。同一B3旧表产生固定level整theta $F_{p,0}$，全q展准确满足
\[
 T_p(T_p+1)\bar F_{p,0}=12S_{p,2}\,\mathrm{Ha}^4\bar f_{225}^{(30)}.
\]
必须保$F[p^2]+F[p]$的第二项。两个固定split aux的双axis masks保持compact toric trivial；三固定good norm shells的真二差为非零$2h^2\log_p(2)^2$。完整非紧local因子为$(\ell+1)/(\ell+1+a_\ell)$。R1562又把global原$\Pi$投影算成两个真实旧Hecke平移的有理多项式；其增广通常非零，唯一$c=-1$情况只多一个简单零。投影后再保两个incidences的有限shell仍能非零，但**重新插mask的读取与原unmarked研究p测度不同**；有限$p^d$块可用更大的aux隔离，aux是在深度之后选择。当前要补的是这两个实际读取之间的非零传递及固定aux下的深度成本。

**无界p上的真Heegner与usual Selmer上界已经得到的范围。** R1560固定$E_{17}:y^2=x^3-17x$、$F$及$M=13^e$；正比例$q$的窗口中有$p\parallel(q+1),p>x^\gamma$，固定度真迹$U_q$模$p$非零。某个$M$惯性非平的有界阶$\alpha$上，$L=J_{q,M}$的usual Selmer恰一维，$L'=J_{q,Mp}$恰为原迹生成的$k[C_p]$；两域该$\alpha$的整个usual $\Sha[p^\infty]$皆零。这是原曲线的真实无界研究p结论，但仍是变域非平分量。其prime-to-p范数杀掉该分量，**没有给固定$E/\mathbf Q$平凡槽上界**。继续实际未扭$q$导数、全理想类迹和固定辅助塔的底迹，不能把变域或非平角色数量当完成。


## 一、固定225曲线的惯性原端点

### 全精度目标与已经支付的固定核

设 $p\equiv5\bmod6$，$r=p+1,h=r/3,n=h-2,M=ph$，$v=-4t^3/27$，$\theta=v\,d/dv,W=(1-v)^{-1}$。真实周期
\[
 A={}_2F_1(1/12,7/12;2/3;v),\qquad
 B={}_2F_1(5/12,11/12;4/3;v),\qquad Z=tB/A
\]
中 $Z$ 是周期比。原固定 theta 截面 $S=\sigma^{90}P_{225}(x^3)$、全部648平方标记与六个 Eisenstein 项已在 R1549 明确固定。记 $u_j=S^{(j)}(0)$，$Y=AF_2$，$F_2=t^6f_2$，$f_2(0)=1$。

真实 restricted interpolation $N_p(X)$ 满足
\[
 \Sha(E_{225})[p^\infty]\text{有限}\quad\Longleftrightarrow\quad N_p(0)\ne0.
\]
这里只需非零。其非常数系数属于 $p\mathcal O\langle X\rangle$；若通常主部无限，则 $N_p(X)\in pX\mathcal O\langle X\rangle$。**这不表示 $N_p(1)$ 或各非零参数处恒等于零。** 例如
\[
 \frac{[Z^r]Y}{p}
   =C_*^{-1}(-540)^{-r}\frac{r!}{p}\,N_p(1)^2,
 \qquad C_*=35^2\,6!(-540)^{-6};
\]
坏端点给右侧被 $p^2$ 整除，不能将其当作特征零零值。

R1555 已把共振删除与全部短对数精确合成单个固定核
\[
 \mathfrak P=\frac{W}{AB}(3\theta+5)^{-1}
                 \left(\frac{f_2WA}{B^2}\right).
\]
对每个充分大惯性 $p$，$\mathfrak P_n\in\mathbf Z_p$，且
$\mathfrak P_n\equiv\tau_pN_p(0)^2\bmod p$，$\tau_p$ 为已给出的单位。唯一 $3n+5=p$ 的 Euler 分母已在约化前支付。无穷单位系数是足够但更强的目标；首位零不等价于通常主部无限。

### 已有非零矩阵与必须补齐的算术账

完整 $\mathfrak P$ 非代数。其实跳跃有两个实际 primitive；两次 Rolle 消元给有限变号，故每个 $m$ 的前 $m$ 个 Hankel 列在前 $m+d$ 行内有非零子式，$d$ 固定。双变量 unit 变基给同一个原行列式
$-\log4\,m^2+o(m^2)$ 的解析上界。保原槽的第一变换为
\[
 v=\frac{w}{(1+w/4)^2},\qquad
 (1-w/4)(1+w/4)^{-13/3}\mathfrak P(v),
\]
其同det上界为 $-\log8\,m^2+o(m^2)$；第二次变基不另付 dyadic 分母。

尚须在**同一组有理子式**上证明坏条件带来的整除和真实分母成本足以超过解析上界。旧商 $f_2WA^2/B^3$ 的 Bézout 预算为外固定坏素集的保守 $15m^2$，尚不足且不是 $\mathfrak P$ 的预算。$T=(3\theta+5)^{-1}(f_2WA/B^2)$ 与 $\mathfrak P$ 的前缀分母分别为 $\frac32N\log N+O(N)$、$3N\log N+O(N)$；不得直接把前缀成本视为 determinant 成本。

Matsusaka/Bachmann 的真实固定矩阵在其自身区间上有 $13$ 与 $13.5$ 的二次指数矛盾；原加权 Cauchy 子式和短log尚未取得相应坏专属矩阵恒等式。原首 Cartier 多个零、首位留数关系和另一行的单位皆有无条件部分，不能据此宣称坏素使全矩阵降秩。

### 两条固定Euler阶梯与同一矩阵上的实际节省

令 $C=W/(AB)$，$D_\epsilon=3\theta+6-\epsilon$，
$P_{0,\epsilon}=(f_2W/B)(A/B)^\epsilon$，
$P_{s,\epsilon}=CD_\epsilon^{-1}P_{s-1,\epsilon}$。这些都是固定特征零函数；取惯性 $\epsilon=1$、普通 $\epsilon=-1$ 时，
\[
 [v^n]P_{s,\epsilon}U^p=x_0^{-n}y_{p+\epsilon}/p^s,\qquad
 n=(p+\epsilon)/3-2,\quad x_0=-4/27.
\]
所有低于$n$的系数整，最高系数整或被$p$整除准确等价右侧的相应赋值。坏惯性主部额外给 $P_{1,+,n},P_{2,+,n}$ 模$p$为零；坏普通主部额外给 $P_{2,-,n},P_{3,-,n}$ 模$p$为零。两符号任意有限阶核在 $\mathbf C(v)$ 上独立，真正block-Hankel在$O(m)$行内满列秩；这尚不规定坏素下整块秩亏。

进一步取**同一个**有理系数函数
\[
 \mathcal B(v)=v^{-2}\big((Z\partial_Z)^2-1\big)^{-6}Y.
\]
每个$m$有固定行excess $d$内的原非零Hankel子式；在
$m+d\le n\le2m-2$ 的素数带，$L=2m-1-n+O(d)$，实际允许负Smith长度在惯性侧从$5L$降至至多$3L$、普通侧从$4L$降至至多$2L$。若研究曲线只有有限个有限主部素数，这两带在**同一矩阵**上合计节省 $(3+o(1))m^2$。这只是相对无条件上界的节省，没有假定普通单位或$N_p(1)$单位具有某个密度。

同一行窗的最大原有理minor现有匹配两侧估计：
$\log\Delta_m=-\log4\,m^2+o(m^2)$。正权矩的Chebyshev节点盒下界经Cauchy–Binet回到原有理矩阵；不同阶核的同阶已选det比，其复log为$o(m^2)$。**正在补的账**是所有其余素数的真实负格，以及比较det商时分母的正Smith因子。高Euler核的首圈仍有非零log残数，不能用中心坏条件把全p-curvature当零。另一较低成本通道是保留首阶primitive和精确加权 $P_1U^p$，用det为1的双边Toeplitz变换研究完整短log校正。[R1557](results/R1557-the-full-parent-trace-and-successive-cartier-returns-of-the-original-kernel.md)

### 真实 degree-p parent、整格与完整 Jacobi 根权

第一 $A$ 圈的 $h$ 个根是原CM点的 level1 quotient；第一 $B$ 圈的 $M$ 个根是真 cyclic $p^2$ quotient。真实 parent 扩张
\[
 L_1=\mathbf Q_p(b_1)\subset L_2=\mathbf Q_p(b),\qquad [L_2:L_1]=p
\]
来自 $pC$，不是人为配根。原 division-function trace 给每个 parent 的完整物理 residue
$\operatorname{Tr}_{L_2/L_1}s_a=-[Z^a]Y$；外环比较必须保留实际 $GU^a$，不能只用 $R$。

令 $U=A/B,H=W/B^2,c=-H_h$。实际父子坐标首修正为
\[
 b_1=b^p+pL(b),\qquad
 L(v)\equiv(3/c)v^{2h-1}U(v)\pmod{(p,v^p)}.
\]
归一 $\operatorname{Tr}/p$ 在全整数格上的 Smith 因子准确为
$1^{h+1},b_1^{2h-2}$；原截断权
$Q_p=v^2[T/U]_{\le h-2}$ 的加权迹格则为
$1^{h-1},b_1^{2h}$。即使原 corner 为零，这些指数也不增加。

R1557 把全部 $h$ 个 parent 位降到 $m=\lfloor p/12\rfloor$ 个实际 Jacobi 根。对 $\deg Q<p$，
\[
 \frac{\operatorname{Tr}Q(b)}p\bmod p
  =\frac{1-v}{H_h}\sum_{\ell\ge0}
       [x^{h+p\ell}]\frac{Q(x)}{(1-x)J(x)^2}\,v^\ell\bmod v^h.
\]
全迹像恰为 $J^{-1}\mathbf F_p[v]_{\le m+1}$。对原 $Q_p$，端点准确为 cusp 值 $Q_p(1)/J(1)^2$ 减去各根的有权 $Q_p'(\alpha)$ 之和；全迹零另需 $Q_p(1)=0$ 且 $J\mid Q_p'$。原坏首位只给一条有权和为零。两次完整 Cartier 在 $d<h-2$ 的窗返回同一 $R_d$，首次 $p^3+1$ 边界的 $B_<$ 末块尾项已保留。

**正在继续的具体问题：** 用原 $P_{225}$ 的实际跨角关系、固定迭代 Euler 核和其多行结构，使原坏条件对这些同一矩阵产生额外约束。原七参考族的 native 首角只是一条共同 $U_{225}$ 的乘积行；形式上的全角独立和 reference 点稠密本身不把 corner 升为整个 trace 零。[R1555](results/R1555-the-single-original-primitive-and-its-arithmetic-determinants.md)；[R1557](results/R1557-the-full-parent-trace-and-successive-cartier-returns-of-the-original-kernel.md)

### 仍保留的单theta入口

R1549/R1552 的原单角给固定
$\mathcal H=f(1-v)^{-1}\sqrt A/B^2$ 的指定系数。Jacobi双覆盖上的整 Hermite 约化、canonical trace 第一变分、Riccati–Cartier 和全部旧边界，已将原第一 Bockstein 化为一个明确的短log系数减去补周期尾系数。确切两项和下标保存在 [前一完整页](open-through-r1558-first-cartan-comparisons-20261209.md)。其首 Cartier 在中心的 $6p$ 阶零无条件；需要完整除 $p$ 差在无穷素数非零，或改取全精度端点。R1552 的线性行号及半径4只支付解析侧，没有支付坏矩阵秩亏。

## 二、固定225曲线的普通原整行

### 全部充分大 ordinary 素数的整数模符号

R1556 已不要求 $p$ 完全裂于旧射线。令 $d=(p-1)p^m$，同一
$f_d=\operatorname{AI}(\bar\psi^{d+1})$ 的 norm twists 来自同一 cusp polynomial。全Gauss因子、两个端点Euler和scaled Fricke已校准；原CM归一的实际ordinary测度满足
\[
 \mu_d=v_d(g y/x)_*(x^d\beta),\qquad v_d\in W^\times,
\]
$\beta$ 为原双变量 Katz 测度。此式包含全部有限角色和质量，给真正整性。

第一行 $d=p-1$ 的完整 polynomial 被 $p^4$ 整除恰等价
\[
 W_0\in p^4W,\qquad W_2\in p^2W.
\]
同一单位框架下，$W_2\bmod p$ 读原 cyclotomic Hessian，
$W_0/p^2-(d/2)W_2\bmod p$ 读原 anticyclotomic Hessian。前者有固定 weight2 曲线的有限和
$\sum_{r\bmod p^2}^{*}q_p(r)^2m_E^+(r/p^2)$；后者已有原整数 Hamilton 表的一次 Fermat 和。任一非零即迫整个通常主部为零；两者首位为零不能否定有限性。

实际两变量 square Selmer presentation 在闭点 $(p,I)$ 上已支付整单位及所有有限指数，给每条完整临界读数
\[
 v_pH_j(m)\ge2(m+1)+\log_p\#\Sha(E_{225})[p^{m+1}].
\]
无穷不同 $p$ 的一个真实通过，或深层二阶增长，仍需证明。

### 三个固定实二次测地线与有理带符号读数

保留同一四个 primitive 值
\[
 L_1,\ L_5,\ L_6,\ L_{30}
\]
及原系数 $225,28125,-1800,-225000$；后三个 weight2 中心的秩零单位已严格校准。$S_1,S_5,S_{24},S_{120}$ 为同一形式在四组固定 cusp 路径的原积分。三个真实 torus 比为

| 实二次域 | 不定 quaternion 判别式 | 原比 |
|---|---:|---|
| $\mathbf Q(\sqrt5)$ | 15 | $\mathscr R_5=L_1L_5/(L_6L_{30})=24^{2n+1}S_1S_5/(S_{24}S_{120})$ |
| $\mathbf Q(\sqrt6)$ | 6 | $\mathscr R_6=L_1L_6/(L_5L_{30})=5^{2n+1}S_1S_{24}/(S_5S_{120})$ |
| $\mathbf Q(\sqrt{30})$ | 10 | $\mathscr R_{30}=L_1L_{30}/(L_5L_6)=S_1S_{120}/(S_5S_{24})$ |

全部旧局部符号、compact torus 和 $D=6$ 在5处真正 split Kirillov shell 均已支付。固定有理 Hecke transfer 与同一有理 signed line 给
\[
 r_D(n)\in\mathbf Q,\qquad r_D(n)^2=\lambda_D\mathscr R_D,\quad
 \lambda_D\in\mathbf Q_{>0}
\]
且 $\lambda_D$ 与权无关。这里没有任意逐素数选平方根，也没有把变化的 eigenform 固定化。

在所有充分大 ordinary $p$ 排除 $a_p=-1$ 后，$n=(p-1)p^m$ 上参考分母皆单位，
\[
 2v_pr_D(n)\ge2(m+1)+\log_p\#\Sha[p^{m+1}].
\]
固定 $p$ 时 eventual $m+O_p(1)$ 增长等价通常有限。三域在任一研究素数处有零个或两个 inert 标记；inert norm 在所有 primitive columns 上为单位，split norm 的两个零方向仍须保留。[R1556](results/R1556-the-modular-symbol-row-and-its-native-ordinary-conditions.md)

R1559 已把这里的实际首导化为权二配对。固定 tame Hecke polynomial $e$ 给真实有限有理2-chain $\partial K_D=eC_T$；将整个原norm cycle及边界按权提升后逐simplex除$T$，未知eigencocycle导数完全消去。深旧level的整ordinary控制和forward父点一并保留，得到
\[
 \mathscr H_D'(0)
 =\frac{\langle\mu_{p,0},L_{p,D}\rangle}
 {(1-\alpha^{-2})\langle F_0,C_R\rangle}.
\]
分母是已支付的单位，$L_{p,D}$ 是真正projective log cycle；模$p$在完整$p^2$方向上是原Fermat商有限配对。**全精度配对非零等价通常有限；模$p$非零则整个主部为零。**

同一四值还给 definite 判别式3模型上 $K=\mathbf Q(\sqrt{-3})$ 的两个真实CM标记：
$r_K(n)^2=(L_1/L_6)^2/6$。保留研究$p$两条轴的准确Euler因子后，其有界普通函数 $\mathscr D_p(T)$ 的常数和一阶恒零；目标二阶系数非零恰等价通常有限。两个有限Hecke算子在完整test columns逐项消去常数与模$p$一阶，故 $[T^2]\mathscr D_p\bmod p$ 已是同一固定weight2类的明确二次Fermat配对，所有父点和旧投影均在。两real标记$5,30$都inert时有同一固定有理符号的
$\mathscr D_p=c\,\mathscr H_5\mathscr H_{30}$。**下一任务是这些原配对的横向非零或全精度非零；不能把整个函数不恒零当成目标二阶已非零。** [R1559](results/R1559-fixed-boundaries-and-weight-two-readings-of-the-original-ordinary-geodesic-derivatives.md)

### 原有限域整差分与固定序列仍保留

固定3888旧极原函数 $G$ 及 $L_n=F(E[\rho^n])^{\mu_{p-1}}$ 上的真实代数数
\[
 A_n=\sum_uG([u]Q_n),\qquad \sigma Q_n=[1+p]Q_n
\]
满足有界高度、深层非零和 $\operatorname{Tr}_{n+1/n}A_{n+1}=\rho A_n$。原 Mellin 阶 $h_p\ge k$ 准确等价所有 $A_n\in(\sigma-1)^k\mathcal O_{L_n,S}$。坏主部给 $h_p\ge4$，三个 canonical 原像皆整；首两个有意义的 $p$-typical量仍是 R1550 的 $A_3,A_4$。

R1553 已付全双变量 augmentation、混合塔和两CM位的完整指数；一般指数归一后可和。固定 $I_h$、$C(h)$、整数 Manin 表和真实反射比较都有非零矩阵，却尚未将原低log矩的坏条件变成足够矛盾。任意 $\Delta^4\zeta$ 的高度例子、已证非平 tame 支撑增长与固定3889维点评价，都不能替代原平支非零。所有精确式和任务仍在 [前页](open-through-r1558-first-cartan-comparisons-20261209.md)。

## 三、固定389a1的原Heegner类与真实Cartan同源

### 原一次类已经是有限同源的连接类

R1558 对 $p^a\mid(q+1,a_q(E))$，在 $q$ 非分裂 Cartan Jacobian 的两个负号部分 $B_q$ 构造
\[
 v_{q,a}:A_{q,a}\longrightarrow B_q,\qquad
 \ker v=E[p^a],\qquad\deg v=p^{2a}.
\]
原完整有理 Heegner trace $P_F$ 的连接类与原 $\kappa_{q,a}$ 阶准确相同。任一真实非零余类，对所有充分大好研究 $p$（含 supersingular）均迫整个通常主部有限。几何映射
$\Psi:B_q[p^a]\twoheadrightarrow E[p^a]$ 已满射；**仍须证明实际 $P_F$ 不全在 $vA(\mathbf Q)$ 中。**

ordinary 且 $p$ 裂于 $F$ 时，Buium–Poonen 的原ordinary-locus reciprocity function 在CM canonical lifts上准确等算术微分character。完整 Picard/$q$-log 和非零即给上述类。其全深度仍保留同一个 $\lambda_p$；函数自身首Fourier单位不证明完整原trace非零。

### 算术指数、所有惯型块和整gluing

真实解析秩一Q-simple因子 $C\subset B_q$ 的整数 Hecke-Heegner 子群 $H_C$ 在 $C(\mathbf Q_p)$ 中开。令
\[
 \Psi(C[p^a])=E[p^{b_C}],\qquad
 i_C=v_p[C(\mathbf Q_p):\overline{H_C}].
\]
在已支付的非anomalous素数，限制同源的局部余群阶精确为 $p^{b_C}$。若所有原类为零，则 $i_C\ge b_C$；取得一个实际 $i_C<b_C$ 即为证书。必须保留 Hecke 投影分母和因子间的整格粘合。

取 $v_p(q+1)=a$，令 $B_t$ 为惯性特征精确 $p^t$ 阶的**全部**有理块，$B_S=\sum_{t\in S}B_t$。已有
\[
 \Psi(B_S[p^a])=E[p^{|S|}].
\]
对分割 $S_i$，原 Tate lattice 与分块和的有限gluing余商满射
$E[p^{a-\max_i|S_i|}]$。单个纯惯型至多读一层；深度$a$依赖共同整格。**下一具体任务：** 对真正支持此映射的 Heegner 子群取得比这些精确深度更小的算术指数，不能仅展示一个char0秩一形式。

### 固定level389筛子只在真正unramified商上使用

定义
\[
 Q_{q,a}=B_q[p^a]\Big/
  \sum_{\gamma\in G_{\mathbf Q}}\gamma(I_q-1)B_q[p^a].
\]
必须杀整个global正常闭包。$\Psi$ 通过此商。有限平坦 Serre 降层表明，其residual Hecke系统来自固定level389和Eisenstein；Sturm界65给独立于 $q,p,a$ 的整多项式 $P(T_\ell,\ell\le65)$。除固定有限素数后，其Fitting projector精确筛出原E residual块，并在原几何商各深度为恒等。

真正congruent且residual在q无分歧的 $p^t$ 惯型lift，局部系数域还满足degree至少 $\varphi(p^t)$。不能由惯性特征模$\lambda$等于1推得residual无分歧，也不能把全惯型的复平均直接当作此整商。这部分整格现已完成：固定最小 $R=T=\mathbf Z_p$ 经忠实像环的两列模型，支付 finite-flat、determinant、389最小条件及非交换nilpotent层，给整个真E块
$D\simeq T_pE\otimes X$，$X$ 为有限trivial乘数群，允许全部非自由初等因子。

不过扩大坐标没有降低原Sha障碍。对每个 $G_{\mathbf Q}$-equivariant $\mu:B_q[p^a]\to E[p^a]$，q处全部当地Kummer像准确为transverse条件；两真实辅助素的norm、descent和finite–singular关系不需$\mu$升精度。每个finite-artinian vertex的free cyclic line和stub归纳给
\[
 \operatorname{ord}(\mu_*\delta P_F)
 \mid p^{\max(0,a-\frac12\operatorname{length}\Sha(E)[p^a])}
\]
在通常主部有限时成立，无限时所有坐标都为零。充分大ordinary$p$的深q原$\Psi$达到该半长度界，因此全Hom空间仍共享原$H_p$。**当前转向独立跨$p$输入或真实Heegner指数的上界，不再把增加乘数坐标当作去掉共同因子。** [R1558](results/R1558-the-nonsplit-cartan-visibility-map-and-the-original-heegner-classes.md)

### 与既有共同Sha因子、theta及有限层判据的连接

R1554 的原单辅助素整数阶，所有固定BFH域共享同一交替MW系数。在固定389a1的所有充分大ordinary素数，
\[
 v_pL_{q,F}=\max(0,v_pJ_{q,F}-H_p),\qquad
 H_p=\tfrac12v_p\#\Sha(E/\mathbf Q)[p^\infty]
\]
（无限时取 $\infty$）。$J_{q,F}$ 的Chebotarev密度已精确，不能未经shift转给 $L_{q,F}$。放大已见研究素数或改变固定辅助域，不控制 $H_p=\infty$ 的集合。

允许 $F$ 随 $p$ 变化的真实三元coset theta，已保留原supersingular约化标签、定向Cartan log、完整类群trace和非optimal升降。每组辅助数据有Sturm有限窗；任一非零系数给原一次类并迫通常有限，不需新twist预先秩一。局部权张满augmentation不迫全局lift非零。原整数反圆分点的trace residue判据及其准确深层阶亦全部保留。[R1554](results/R1554-finite-layer-heegner-points-for-two-fixed-rank-two-curves.md)

## 四、可继续更换的独立全局输入

1. **经典反圆分类群商。** 十三个固定秩一twist的混合边界至少一行检测原严格MW线；其kernel准确是 $V_p\Sha$。完整Robert norm ideal与全部ambiguous units后，原first-augmentation商 $\mathcal H_i$ 的有理对偶正是该Sha方向。需要无穷$p$的独立零秩上界；MW高度非退化没有给此上界。
2. **同点除点域的射线类群。** R1548给 $t_n\ge1+[Y:K]+\max(b_p-1,0)$；取得某层上界 $[Y:K]+1$ 可排正偶$b_p$。有理实域版本上界 $r_2+2$ 足够。非正规单点域不能作为基域Galois pro-p子塔套用。
3. **固定秩零twist。** $E_{-1800}$ 的真正首层指定商为 $\mathrm{Cl}^{\Sigma}(F_1\mathbf Q(E[p]))/p$ 的 $E[p]$ 角色反射负部与 $(\gamma-1)^2$ 核；标量p-rational性只管平凡tame角色。
4. **固定分母与五维形式群。** R1538/R1539的原有理序列新增大分母素数给普通证书，已有对原条件的精确检测。Borel归一的ordinary半径损失在非平tame分量上仍不可和；既有几何解释不自动给原除法。
5. **高度与复二阶周期。** R1542给坏门严格高度上界斜率、R1544给 $L''(E,1)\ne0$；同角色的独立高度下界及复径向权到原非整性的联系仍缺。R1547的正primitive平均虽非零，其已见整除无条件。
6. **指定nonabelian/class/Witt商。** R1534/R1537/R1541及R1524/R1528的完整指定商和读数保留。必须控制这些原对象，不能替换为更大商或另一角色。

旧论证与每个未解决命题沿 [完整归档](open-through-r1558-first-cartan-comparisons-20261209.md) 继续。正在做的工作应增加原对象上的非零证据、独立上界或足够的同矩阵算术估计；最终仍须跨无穷不同研究素数完成通常Sha主部有限性。
