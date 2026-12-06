# R1192 — 原双环类对数在一个 Eisenstein 整数上的读数

**状态：已证明。** 这是原两个环类标记的精确范数壳公式；指定二次项在无穷研究素数上的非零仍未证明。

固定曲线为 $E:y^2=x^3+17$，$K=\mathbf Q(\sqrt{-3})$。沿用 [R1189](R1189-the-fixed-integral-brandt-source-and-many-original-nonzero-slopes.md) 已证的固定定四元数双邻周期 $P_f$、两个实际离散对数 $\ell_1,\ell_2$ 与二次系数 $M_f$。R1189 的各真实邻方向取未除重的固定旧代表和；以下给有限整字母与原两角度的显式范壳公式。$p\ge5$，$q_1,q_2$ 为不同良好惰素，$p\mid q_i+1$，$Q=q_1q_2$。

上述固定代数可取
$$
  B=K+Kj,\quad j^2=-1,\quad jz=\bar z j,\qquad
  R=O_K+O_K j .
$$
在旧处特征为一，Rankin 局部参数是 $\pi_v\oplus(\pi_v\otimes\eta_{K,v})\simeq\pi_v\oplus\pi_v$；自对偶及平凡中心特征给该局部 epsilon 的中央值为 $1$。Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger formulae*（2014）, Th.1.8 及 §2 式(2.1) 的局部号为 $\vartheta_v\eta_{K,v}(-1)\epsilon(B_v)$，故旧处所需 Hasse 不变量为 $\eta_{K,v}(-1)$。它恰在 $3,\infty$ 为 $-1$。在其余处同样成立（新处为已证必分裂的未分歧主系列），这给 $(K,-1)$。在 $R$ 的两个 Eisenstein 整数基上计算约化迹配对，绝对行列式为 $3^2$，故约化判别式 $3$ 与 $B$ 的判别式相同，$R$ 极大。范为 $N(a+bj)=a\bar a+b\bar b$。六角格的覆盖半径 $1/\sqrt3$，所以 $B\otimes\mathbf R$ 中任一点离某个 $R$ 点的差的范至多 $2/3<1$。用乘法范作右除余数，并取非零右整理想中的最小范元，证明每个右理想主；分式理想亦然。范一单位是 $O_K^\times$ 及 $O_K^\times j$，共 $12$ 个。

先把固定旧水平缩小到各旧处的 $R_v^\times$ 内，再取一个只含固定旧素数的模数 $n$，使旧水平包含对应的 $1+nR_v$ 主同余群。把同一测试向量视为该细化水平上的函数，不改其值。在旧标记上以紧单位代表 $t_s$ 阅数，固定有限旧平均由 R1189 的未除重约定吸收。$K$ 类数一允许用全局 $K^\times$ 清掉有限处的理想部分，故可用各处紧单位代表；旧分歧素的统一元若被移到新处，只改变一个固定的 torus 起点，已包含在下文的 $c_q$ 中。一个双邻对在最大序水平确定范 $Q$ 的右理想 $I=\beta R$，其中 $\beta=a+bj\in R,\ a\bar a+b\bar b=Q$，$\beta$ 恰有 $12$ 个右单位选择。反之范 $Q=q_1q_2$ 平方自由，故每个此范的右理想在两新处恰有初等因子 $(1,q_i)$，给唯一双邻对。把其 adelic 代表左乘 $\beta^{-1}$ 送回最大序单位，全部新处的余单位可在旧水平中消去；旧处只读 $\beta^{-1}t_s$。因此存在一个固定整数函数
$$
 W(\beta\bmod nR)=\sum_s f\big([(\beta^{-1}t_s)_{\rm old}]\big),
            \quad \beta\in(R/nR)^\times ,
$$
式中非旧分量可用单位元固定。它对右单位选择不变（此时残余旧元左乘全局 $R^\times$）。输入、模数、有限字母和全都独立于 $p,q_1,q_2$。

在任一新惰素 $q$ 写 $\mathbf k=O_K/qO_K$。取 $\tau\in\mathbf k^\times$ 满足 $\tau\bar\tau=-1$。把 $R/qR$ 作用在二维 $\mathbf F_q$ 空间 $\mathbf k$ 上，$z\in O_K$ 乘以 $z\bmod q$，而 $j(x)=\tau\bar x$；这给分裂代数的同构。右理想 $\beta R\bmod q$ 对应 $\beta$ 的像线。$a,b$ 在 $\mathbf k$ 都不为零，否则范方程迫二者都为零，与 $Q$ 平方自由矛盾。对这条线的任一非零生成元 $w$，比较映射 $x\mapsto ax+b\tau\bar x$ 和其 $\mathbf k$-共轭的两个系数，得
$$
       \frac{w}{\bar w}=\frac{a}{\bar b\,\bar\tau}.
$$
因此原角度满足
$$
        2\ell_q(L)=\ell_q(ab)+c_q .
$$
常数 $c_q$ 包含上述 $\tau$ 和局部起点的选择；$\ell_q(\bar b)=-\ell_q(b)$ 因其杀有理标量。两条完整轴精确为零，使在二次系数中平移任一角度不加修正。最终有同一个全局 Eisenstein 整数 $ab$ 的两个读数
$$
  M_f(q_1,q_2)=\frac1{48}
       \sum_{\substack{a,b\in O_K\\ a\bar a+b\bar b=q_1q_2}}
         W(a+bj\bmod nR)\,\ell_1(ab)\ell_2(ab)
                    \quad\text{in }\mathbf F_p .
 \tag{4}
$$
右乘单位 $u\in O_K^\times$ 使 $a,b$ 变成 $au,b\bar u$，右乘 $j$ 使它们变成 $-b,a$，所以两个原角度都不依赖四元数代表。分母 $48=12\cdot2^2$ 来自右单位重数与两个原线角度的倍数；若旧平均采用另一固定公因子，应同时乘到 $P$ 与 $W$。这个范壳公式保留每条原标记；只保存普通 Brandt 邻接重数不会恢复式中的两个 $\ell_i(ab)$。


原局部 toric 号与完整周期采用 [Cai–Shu–Tian 原文](https://arxiv.org/pdf/1408.1733)；整数向量、两条轴的精确消失和通常 Sha 判据的连接均见 R1189 与 [R1185](R1185-the-actual-rational-mixed-logarithm-and-complete-period-budget.md)。
