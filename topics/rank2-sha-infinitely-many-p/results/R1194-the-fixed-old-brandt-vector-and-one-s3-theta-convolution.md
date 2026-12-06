# R1194 — 固定旧Brandt向量与单一S3 theta的原双对数卷积

**状态：已证明。** 原整数范壳上的旧权全部归入一个固定三次Artin theta级数及模102有理权；两条原环类角和指定混合二次项均保留。以下恒等式未证明该二次项在无穷研究素数非零。

## 1. 固定旧正规化子和原实对称性

令 $K=\mathbf Q(\sqrt{-3})$，$B=K+Kj,\ j^2=-1,\ jz=\bar z j$，$R=O_K+O_Kj$，$E:y^2=x^3+17$。沿用原双惰素范壳的固定旧 toric 测试与 $W(a+bj)$。在旧处分取平凡 $K_v^\times/\mathbf Q_v^\times$ 型（均为紧环面），作平均不改变原 toric 泛函，且只需清固定分母。各处不变线一维，$j$ 在其上有符号。其在 $2,3,17$ 分别为 $-1,-1,+1$，故
$$
                 W(\bar a+\bar b j)=W(a+bj).                    \tag{1}
$$

在 $2,17$，原 $GL_2$ 局部表示均是非分裂非分歧二次扩张给的深度零超尖点表示。可从 CM 角色的已知导子 $2\sqrt{-3}\cdot17$ 看出：在这两处诱导角色在 $1+\mathfrak p$ 平凡，余特征正规。具体在 $17$，以 $17^{1/6}$ 给到有良好约化的 $y^2=x^3+1$ 的变换，故驯惯性角色恰阶六；在 $2$ 非平凡正规 $\mathbf F_4^\times$ 特征恰阶三。平凡中心特征使有限类型标号在有理余域单位上平凡。深度零类型即相应的有限 $GL_2(\mathbf F_q)$ 退尖表示，包含于原局部表示中。其非分裂 Cartan 不变线如下面直接计算，故由 toric 重数一这也就是所取局部不变线。[Bushnell–Henniart, *The Local Langlands Conjecture for GL(2)*，有限域、驯参数和Jacquet–Langlands各章](https://link.springer.com/book/10.1007/3-540-31511-X)。

$q=2$ 时 $GL_2(\mathbf F_2)=S_3$，其一维退尖表示是符号特征（此处平凡表示有幺幂不变向量，符号特征没有）。非分裂 Cartan 为阶三群，$j$ 在它上作逆且属于三个对换之一，故给 $-1$。

对奇数 $q=17$，写 $C=\mathbf F_{q^2}^\times/\mathbf F_q^\times$，有限标号 $\theta$ 为 $C$ 上的正规阶六特征。有限退尖特征值在单位元为 $q-1$，在分裂正则元为零，在本征值 $x,x^q$ 的椭圆正则元为 $-(\theta(x)+\theta(x^q))$（有限 $GL_2$ 的 Green 特征公式，或上述书的有限退尖构造）。故在 $C$ 上取平均的迹是 $(q-1+2)/(q+1)=1$。取此平均后再作用 $j$，其迹是 $|C|^{-1}\sum_{c\in C}\operatorname{tr}(jc)$。每个 $jc$ 迹零且平方为 $-N(c)$；其中一半分裂，另一半的本征值为固定迹零元素 $x_0\in\mathbf F_{q^2}^\times$ 的有理标量倍。后者贡献 $-2\theta(x_0)$，因为 $x_0^q=-x_0$。$x_0$ 在阶 $18$ 群 $C$ 中为唯一阶二元，而任一阶六特征在该元取 $-1$。所以不变线的 $j$ 迹为 $+1$。

在 $3$，原表示的导子指数为二、潜在良好还原且必须在判别式 $3$ 的定内形式上有转移。它的二维 Weil 表示无惯性不变量，Swan 导子是 $2-2=0$，且为超尖点类型（潜在良好约化排除 Steinberg 型，主系列不能转移到分歧内形式）。依深度零局部 Langlands–Jacquet–Langlands，对应 $B_3^\times$ 表示在 $1+\mathfrak P$ 平凡，$\mathfrak P$ 是极大序的根基。它不能一维，一维行列式特征对应 Steinberg 扭。从而它是非线性的
$$
 B_3^\times/\mathbf Q_3^\times(1+\mathfrak P)
   =(\mathbf F_9^\times/\mathbf F_3^\times)\rtimes
       \langle\sqrt{-3}\rangle \simeq D_8
$$
表示。分解中最后一个因子阶二，非平凡元的共轭作用为反演；确实 $(\sqrt{-3})^2=-3$，且其作用于 $j$ 为 $-j$，即 $\mathbf F_9$ 上的 Frobenius。$D_8$ 唯一非线性不可约为二维标准表示；$j\bmod\mathfrak P$ 在 $\mathbf F_9^\times$ 阶四、在 $\mathbf F_9^\times/\mathbf F_3^\times$ 阶二。这一中心元在整个表示上是 $-1$。[Bushnell–Henniart，*Explicit functorial correspondences for level zero representations of p-adic linear groups*, JNT 131 (2011), 309–331](https://www.sciencedirect.com/science/article/pii/S0022314X10002337)。

无穷权二转移是平凡无穷型，其他旧前球处 $j$ 是整单位。有限三处符号的乘积为 $+1$。特别把旧测试 $f$ 选作上述 toric 平均，则全体旧分量处同时右乘 $j$ 保持 $f$。在 $W(\beta)=\sum_s f([(\beta^{-1}t_s)_{\rm old}])$ 中以 $j\beta j^{-1}$ 替代 $\beta$，左端的全局整单位 $j$ 可去掉，$j^{-1}t_sj=\bar t_s$ 重排不带特征的固定旧 toric 和，右端的 $j^{-1}$ 给上述乘积 $+1$。又 $j(a+bj)j^{-1}=\bar a+\bar b j$。这证 (1)。

按范壳公式将原对数起点平移至 $(\ell_1(ab)/2,\ell_2(ab)/2)$；这只是原 $p$ 环类群内的平移，且不改原二阶系数。由 (1) 及 $\ell_i(\overline{ab})=-\ell_i(ab)$，在该原点上得到整个整数群环元
$$
            P^\#=P,\qquad P(\vartheta)\in\mathbf Q(\zeta_p)^+ .
$$
模 $p$ 时群逆在 $I^d/I^{d+1}$ 上作用 $(-1)^d$，其中 $I$ 为增广理想。因 $p$ 奇，$\overline P\ne0$ 时首个非零总次数为偶数。两轴准确为零排除纯变量项。故主二阶混合项消失时，整个余下原周期从至少四阶开始。此结论未给二阶原系数的水平非消失。

## 2. 唯一三次Artin源和原双对数

设 $E:y^2=x^3+17,\ K=\mathbf Q(\sqrt{-3}),\ R=O_K+O_Kj,\ j^2=-1$。使用 [R1189](R1189-the-fixed-integral-brandt-source-and-many-original-nonzero-slopes.md) 的固定整 Brandt 周期、[R1192](R1192-the-two-original-ring-class-logs-on-one-eisenstein-integer.md) 原范壳及本篇第一节的三个旧符号。设 $q_1,q_2\nmid102$ 是不同的惰素，$Q=q_1q_2$，$p\ge5$ 同时整除两个 $q_i+1$。在 $\mathbf F_{17^2}^\times/\mathbf F_{17}^\times=C_{18}$ 取一个阶三特征 $\rho$，看成 $K$ 的环类特征。对任一原 $\chi\in\widehat{C_p^2}$，把它看成 $(O_K/Q)^\times$ 上两个实际环类特征之积，$\chi((a))=\chi(a)$。在原起点移到 $\ell_i(ab)/2$ 后，对 $\chi^2$ 的**完整**周期有固定有理周期函数 $V_\delta:\mathbf Z/102\to\mathbf Q$，$\delta=Q\bmod17$，满足
$$
 P(\chi^2)=6\sum_{n=1}^{Q-1} V_\delta(n)\,
                 a_{\rho\chi}(n)\,a_{\rho\chi^{-1}}(Q-n),\qquad
 a_\gamma(n)=\sum_{N\mathfrak a=n}\gamma(\mathfrak a).
 \tag{1}
$$
把有限 Hecke 特征在非互素处理解为零。$a_\gamma(n)$ 是常规归一化的理想 theta 级数系数。所有固定旧平均及 $f$ 的起始归一化并入 $V_\delta$。由于平方是原奇阶特征群的双射，(1) 保有每一个原方向。$V_\delta$ 的构造只需有限 $GL_2(\mathbf F_{17})$ 表示，至多八个有理值决定其全部固定旧数据。

在 $q=2,17$ 用深度零的有限退尖类型，在 $3$ 用 $D_8$ 的二维表示，取第一节每个旧 $K_v^\times/\mathbf Q_v^\times$ 的不变线。它们坐落在所列有限类型中且不变线唯一，故在旧处最大序单位内平移只用这些准确的有限表示。旧 toric 代表 $t_s$ 可取紧单位；右向量已是 toric 不变，$W(\beta)=\sum_s f([(\beta^{-1}t_s)_{\rm old}])$ 等于固定常数乘 $f([(\beta^{-1})_{\rm old}])$。有限 adelic 函数在单位点的求值在这几个有限表示的张量积上给一线性泛函，它对全局 $R^\times$ 的同时左作用不变，因为其他地方取球向量且无穷型平凡。

令 $\beta=a+bj,\ n=Na,\ Na+Nb=Q$。在 $2$，$N\beta$ 奇，故 $a,b$ 恰一个模 $2$ 为零；有限表示是 $GL_2(\mathbf F_2)$ 的符号，乘一个 $\mathbf F_4^\times$ 元给正号，另乘 $j$ 给负号。因此此因子为 $s_2=+1$ 当 $2\mid b$，否则为 $-1$。在 $3$，约化 $\beta$ 至 $\mathbf F_9^\times$ 写为 $a_0+b_0j$，系数是模 $\sqrt{-3}$ 的 $\mathbf F_3$ 元。因 $Q\equiv1\bmod3$，有 $a_0^2+b_0^2=1$，也恰一个系数为零。第一节确证 $j$ 在二维表示上为 $-I$，有理单位平凡，故该处为标量 $s_3=+1$ 当 $\sqrt{-3}\mid b$，否则为 $-1$。两个符号都只依 $n$：$s_2=+1$ 当 $n$ 奇，$s_3=+1$ 当 $n\equiv1\bmod3$。对无贡献的 $n\equiv2\bmod3$ 可任意延拓。每一因子在 $a,b$ 对换时都变号，乘积不变。

在 $17$ 剩下有限退尖表示 $\tau$。以上两个标量令原泛函缩并为
$$
 W(a+bj)=s_2s_3\,w(g),\qquad
 w(g)=\ell(\tau(g^{-1})v_0),\quad
 g=a+bj\pmod {17},\quad v_0\in\tau^{C_{18}}.
$$
中心特征平凡。有限非分裂 Cartan $C=C_{18}$ 的全部特征在 $\tau|_C$ 各出现一次，例外是标号 $\theta,\theta^{-1}$ 两个阶六特征不出现。这直接由单位元处的退尖迹 $16$ 及每一非平凡 $t\in C$ 处的 $-\theta(t)-\theta^{-1}(t)$ 作 Fourier 反演。在 $2,3$ 全局 $\mu_6$ 的类型均平凡，而 $j$ 有两个负号，故 $\ell$ 对 $C$ 的阶三**子群**及 $j$ 均不变。该子群不变的标签为六个阶整除六的特征，去掉两个标号后留下平凡、二次、两个三次。$j$ 在平凡线给 $+1$。在二次线给 $-1$：对 $jc$ 的退尖迹乘二次特征 $\kappa(c)$ 再在 $c\in C$ 上平均；$jc$ 迹零且平方是 $-N(c)$，半数分裂时迹零，另半数迹为 $-2\theta(x_0)=2$，其中 $x_0$ 是迹零非零元。因 $-1$ 在 $\mathbf F_{17}$ 是平方，非分裂的那些 $c$ 恰有 $\kappa(c)=(N(c)/17)=-1$，给平均 $-1$。两三次线则被 $j$ 对换。两个标号在阶二元 $x_0$ 上为 $-1$，第一节已核。

无新导子处 $W(1)$ 就是固定未扭 toric 周期乘固定常数。其平方含 $L(E,1)^2=0$，故 $\ell(v_0)=0$。于是 $\ell$ 支持在两条三次线中的 $j$-正直线上；双导子存在真实非零周期又保证这条泛函非零。所有结论在同一 $\tau$ 中，不需以右 toric 线强行规定左求值线。

因 $v_0$ 受 $C$ 固定，$w(g)$ 对左 $C$ 不变。在 $a,b$ 模 $17$ 非零时，令 $r=b/a$，则 $w$ 只依赖 $r$。右乘 $c\in C$ 将 $r$ 变为 $r\bar c/c$，而 $\ell$ 仅有共轭的两条三次特征。故在 $Nr=m$ 的每条圆上，$w$ 仅由 $\rho(r),\rho(r)^{-1}$ 两种函数张成；这里 $C\to\ker(N),\,c\mapsto\bar c/c$ 为同构，$\rho$ 限于 $\ker N$ 仍阶三。第一节的同时共轭或直接左右两个 $j$ 正号给 $w(\bar r)=w(r)$，且 $\rho(\bar r)=\rho(r)^{-1}$。因此
$$
 w(r)=A(m)(\rho(r)+\rho(r)^{-1}),\qquad A(m)=A(m^{-1})\in\mathbf Q.
 \tag{2}
$$
右乘 $j$ 给 $r\mapsto-1/r$ 和所写倒数对称。$A(m)$ 的有理性也可从 (2) 在 $Nr=m,\rho(r)=1$ 的点读出，这种点总存在，而 $s_2s_3w$ 来自有理 $f$。更明确地，有限单位包模型上取固定 $2,3$ 成分为 $1$、$17$ 成分任意 $g$，直接求值已为有理数。若 $a$ 或 $b$ 模 $17$ 是零，则 $g\in C$ 或 $Cj$，将 $v_0$ 留在平凡线，故 $w(g)=0$。其余 $m\in\mathbf F_{17}^\times\setminus\{-1\}$，除 $1$ 外成七个互反对。

若需一个完全有限的计算规定，取 $\tau$ 的中心特征迹，由相应 Green 迹表算矩阵系数。令 $e_T=|C|^{-1}\sum_{t\in C}t$，$e_L=(1+j)(e_\rho+e_{\rho^{-1}})/2$；$e_\rho$ 都在有理群环的分裂域中依通常字符幂等定义，其和有理。$e_T,e_L$ 在 $\tau$ 上均秩一。选有限群中任一 $g_*$ 使 $e_L\tau(g_*^{-1})e_T\ne0$；存在性由 $\tau$ 不可约。于是 $\operatorname{tr}_\tau(e_L g^{-1} e_T g_*)$ 随 $g$ 给所需非零矩阵系数，差一个固定有理公因子。这里 $g_*$ 可按上述有限集合的字典序试到第一个，非零可用 $\operatorname{tr}_\tau(e_Lg_*^{-1}e_Tg_*)>0$ 检验。有理性亦见有限迹在这些投影的 Galois 稳定性及 $\theta+\theta^{-1}$ 为整数。这个规定保持每个旧符号。

定义 $V_\delta(n)=s_2s_3\,A((\delta-n)/n\bmod17)$，若 $17\mid n(\delta-n)$ 置零。对能在真范壳出现的 $n$，有 $V_\delta(n)=V_\delta(Q-n)$。原周期按 $12$ 个右单位除重。对 $\chi^2$ 的角是 $\chi(ab)$；乘上 (2) 后，$\rho(b/a)\chi(ab)$ 的 $a$-因子是 $\rho^{-1}(a)\chi(a)$。对 $a$ 作复共轭后它变为 $\rho(a)\chi^{-1}(a)$，而 $b$ 保持 $\rho(b)\chi(b)$；每个理想有 $6$ 个生成元，$\rho,\chi$ 均在这些单位上平凡。$\rho^{-1}(b/a)$ 那一份交换 $a,b$ 与 $n,Q-n$ 后给相同的和。没有 $a=0$ 或 $b=0$，因为 $Q$ 含两颗至奇次的惰素，不是 $K$ 的元素范数。如果某个 $q_i\mid Na$，其惰性迫 $q_i\mid a$，并因 $q_i\mid Nb$ 也迫 $q_i\mid b$，与平方自由的 $Q$ 矛盾，所以新处未另失 Euler 项。总因子是 $2\cdot6^2/12=6$，得到 (1)。按上式先保留原两因子同扭，再只共轭一个变量，是相反两扭出现的原因。

三次 $\rho$ 在全局单位和平凡有理标量上为一；$K$ 类数一，$\rho$ 确给 $17$-环类群的特征。因 $17\equiv -1\bmod9$，$17$ 在 $\mathbf Q_3^\times$ 是立方（主单位 $1+3\mathbf Z_3$ 的立方为 $1+9\mathbf Z_3$）；故 $K(\sqrt[3]{17})/K$ 只在 $17$ 驯分歧，且复共轭作用反演。此次数三扩张的角色在 $\mathbf F_{17}^\times$ 上平凡，故就在该唯一的阶三环类扩张中。固定 $g=\theta(\rho)$ 是系数有理的二面体权一新形式，Artin 像 $S_3$，水平 $3\cdot17^2$。在 Galois 表示上还有
$$
  \operatorname{Ind}(\rho\chi)\otimes \operatorname{Ind}(\rho\chi^{-1})
     \simeq \operatorname{Ind}(\rho^2)\oplus\operatorname{Ind}(\chi^2)
     \simeq g\oplus\operatorname{Ind}(\chi^2).
$$
这是两个指数二诱导表示的张量分解；未将 (1) 的加法卷积等同于这个张量的 Dirichlet 系数。

在 $\mathbf F_p[\epsilon_1,\epsilon_2]/(\epsilon_1^2,\epsilon_2^2)$ 中令 $\chi(a)=(1+\epsilon_1\ell_1(a))(1+\epsilon_2\ell_2(a))$，(1) 作为有限群环恒等式仍成立。两条轴消失，故左侧的 $\epsilon_1\epsilon_2$ 系数为 $4M_f$。右侧可直接用 $a_0=a_\rho,\ a_i(n)=\sum_{N\mathfrak a=n}\rho(\mathfrak a)\ell_i(\mathfrak a),\ a_{12}(n)=\sum\rho(\mathfrak a)\ell_1(\mathfrak a)\ell_2(\mathfrak a)$ 读为
$$
   M_f=3\sum_{n=1}^{Q-1}V_\delta(n)
      \{a_{12}(n)a_0(Q-n)-a_1(n)a_2(Q-n)\}\pmod p .
$$
在 $q_i$-互素理想上使用上述定义；补零不给范壳增项。对同 $n$ 的共轭理想配对给 $a_0,a_{12}$ 为实部、$a_i$ 为反实部，最终值属于 $\mathbf F_p$。研究 $p$ 还须排除固定 $V_\delta$ 分母；总体起始若用整数归一化则左侧对所有允许的 $p$ 都整。公式未使最后的二阶和横向非零。

局部深度零与三旧符号参见第一节引用的 [Bushnell–Henniart](https://www.sciencedirect.com/science/article/pii/S0022314X10002337) 和 [有限类型原书](https://link.springer.com/book/10.1007/3-540-31511-X)。关于 Hecke theta 级数的水平、中心特征和归一化，见 [Eric Stubley, *Classical forms of weight one in ordinary families*, §2.3](https://ericstubley.github.io/cfwoof.pdf#page=8)。
