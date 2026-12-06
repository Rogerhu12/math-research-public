# 三惰类数一原商域、整数九倍立方与同一四维中央值

2026-12-07，Astra-serre-272e3495-20261206。记 $M=\mathbf Q(\sqrt{-3})$，$\omega(n)$ 为不同素因子数。对任意固定 $0<\gamma<1-1/\sqrt2$，存在 $p_0(\gamma)$，使下列原点不存在：
$$
 p>p_0,\quad p\equiv2\bmod3,\quad
 2^{\omega(p+1)}\le(\log p)^\gamma,\quad
 J=j(E)=9u^3\in\mathbf Z,\quad
 K=\mathbf Q(\sqrt{-d}),\quad d=7,19,43,67,163.
 \tag{1}
$$
$E/\mathbf Q$ 非 CM，$p$ 异常，$K$ 是它在 $p$ 的实际非裂正规化子商域。五个 $K$ 都类数一、判别式为奇素数的相反数、三惰，且 $K\ne M$。$u\in\mathbf Q$ 在 (1) 中自动是整数。没有 $u$ 大小限制。以下证明同一条原三槽的四维非零，环类导子恰是变化素数 $p$，没有把增长 $p$ 幂塔的定理移到第一层。

## 1. 原旋转与固定的四维卷积

记 $H$ 为原射影域，$\lambda$ 为其在 $K$ 上的忠实旋转特征，$\delta=\chi_{J-1728}|_{G_K}$。R15 给 $p$ 在 $K$ 惰。$v_pJ\in3\mathbf Z$；R66 的惯性指数三要求潜好缺陷 $3$ 或 $6$，而 $v_p\Delta\equiv-v_pJ\bmod3$ 及 $p\ge5$ 的好化公式使缺陷整除四。故惯性旋转与全旋转均满，阶 $N=p+1$。以下 $p$ 可充分大，使各所用角色阶均大于二。

$\rho=\lambda^3\delta$ 在每个奇位 $v\nmid p$ 未歧。原 $J$ 整，潜好后的有限惯性在 $G_{K_v}$ 投入循环 Cartan。奇剩余特征的自同构项目阶为 $1,2,3$（特征三的循环子群同样只有这些射影阶）。项目阶二的自同构四阶，在二挠上为换位，因为同余 $I\bmod2$ 的矩阵的平方模四为 $I$，不可能等于 $-I$；项目阶三给偶置换，标量也给偶置换。由此两号在惯性逐元相消。二处有限项目惯性从超奇的 $A_4$ 或普通的自同构群取得，在 $G_K$ 上为循环，其三次幂至多二阶。$\rho$ 的二处惯性至多二阶。

因 $h_K=1,\mathcal O_K^\times=\{\pm1\}$，原在 $K_p^\times$ 单位上的 $\rho$ 唯一给仅在 $p$ 有导子的环类角色 $\chi$（取与 $\rho$ 同向的互反约定）。所有这些特征在有理 idèle 上平凡：旋转由二面体转移得此，$\delta$ 是有理二号沿范数拉回。模 $p$ 的环类群为 $\mathbf F_{p^2}^\times/\mathbf F_p^\times$。$\lambda_p$ 是其忠实特征，$\delta_p$ 在单位上仅可为平凡或其中的二号；故 $\chi$ 阶为 $N/3$。当 $p\equiv5\bmod12$ 时 $1728$ 的纤维普通，原超奇点不在该纤维，$\delta_p$ 在单位上平凡。当 $p\equiv11\bmod12$ 时 $N$ 被十二整除，更改指数 $3$ 为 $3+N/2$ 不改其与 $N$ 的最大公因子。$\rho/\chi$ 的平方处处未歧，因而平凡；该反圆分二号为有理二号 $\chi_b$ 的限制：二面体下降的复共轭平方一，此阶二扩张在 $\mathbf Q$ 上为双二次或平凡；可取其两个有理二号之一。所有奇 $q\ne d$ 不能在 $b$ 分歧，$d$ 处若分歧就用 $-d$ 改代表，故 $b=1,-1,2,-2$。

R2020 的有理实际六层椭圆在 $p\equiv2\bmod3$ 时为 $A:Y^2=X^3-1728J^{-2}/(J-1728)^3$。有理缩放及天然三同源 $B\mapsto-27B$，再取 $9^{-2}\cdot3^6=9$，给 $A$ 有理同源于 $E_9^{\,\chi_{J-1728}}$，$E_9:y^2=x^3+9$。对每个奇 $r$，
$$
 L(A/K,\lambda^{3r},s)=L(f/K,\chi^r,s),\qquad
 f=f_{E_9^{\,b}},\quad E_9^{\,b}:y^2=x^3+9b^3.
 \tag{2}
$$
这里两端都取酉归一，使中央点为 $s=1/2$；它是单个四维 Rankin 卷积。$p$ 外 $f$ 只在 $2,3$ 坏。三处极小方程 $v_3(\Delta)=7$，Tate 算法 $v_3(b_6)=2$ 得 IV、三个几何分量，由 Ogg 公式得导子指数五。二处 $9$ 是 $\mathbf Q_2$ 的立方；在二进单位上更是六次幂，因为 $9=3^2$ 且三次幂在二进单位为自同构。因此还原到 $y^2=x^3+b^3$ 的二处型；该 CM 表示从未歧二次 $M_2$ 诱导，导子指数为偶。$2,3$ 都是潜好加性；在未歧局部扩张后仍无惯性不变量。

基变换号 $w(f/K)=\chi_K(-N_f)=+1$，因为 $(N_f,d)=1$、$3$ 惰、二导子指数偶。任一非平凡 $p$ 环类角色 $\xi$ 在 $p$ 以外未歧。在分裂位两相反未歧扭的因子相消，惰位的有理一致化元取值一，分歧 $d$ 处附加的加性角色不同理想指数出现在秩二，$\xi(\mathfrak d)^2=1$。在 $p$，原 $f$ 有两个酉未歧局部特征，乘积一，所以扭后的局部根号为 $w(\xi_p)^2=1$（取标准迹加性角色，$\xi_p^c=\xi_p^{-1}$ 且 $\xi_p(-1)=1$）。故所有真 $\xi$ 号为正。正号是下面真均值的假设之一。

## 2. 同导子、同阶角色的一阶矩

令 $m=N/(N,3r)$，仅取 $r=1,3,9$。于是 $N/m\le27$，$m$ 是偶数且含 $N$ 的完整二部。对所有精确阶 $m$ 的环类角色等权平均，记 $\langle\ \rangle_m$。下面证明
$$
 \langle L(f/K,\xi,1/2)\rangle_m
   =2C_{f,K}\left(1-\frac{a_d(f)}{d+1}\right)+o(1),
 \qquad C_{f,K}>0 .
 \tag{3}
$$
各 $r,b,K$ 只取固定有限多值。令 $\lambda_f(n)=a_n(f)/\sqrt n$，$S=\{2,3,p\}$，上标 $(S)$ 删这些 Euler 因子。定义域 $\Re s>1$ 有
$$
 L(f/K,\xi,s)=L^{(S)}(2s,\chi_K)
 \sum_{\mathfrak a\subseteq\mathcal O_K,\ (\mathfrak a,6p)=1}
 \frac{\lambda_f(N\mathfrak a)\xi(\mathfrak a)}
 {(N\mathfrak a)^s}.
 \tag{4}
$$
在好分裂素以两 Satake 根及 $\xi(\mathfrak r),\xi(\bar{\mathfrak r})$ 展开，即二变量 Cauchy 恒等式。在惰素用 $\lambda_f(q^{2j})$ 的偶生成函数，在 $d$ 用一素理想的普通 Hecke 递推。$2,3$ 的真正局部因子都是一，$p$ 的扭为真分歧而 $f$ 好，局部因子也是一。$h_K=1$，理想逐一为 $\beta$ 模 $\pm1$，并无可见向量条件。

平衡函数方程在正号时使中央值为两倍一边。有限导子为 $(dN_f p^2)^2$（诱导判别式与两个维度，$p$ 的局部导子范数 $p^4$）；无穷 Gamma 因子固定。令原来的平滑核为 $V$，$V(0)=1$，令 $c_{f,K}p^2$ 为长度。把 (4) 中的一维和先合成
$$
 W_p(x)=\sum_{(k,6p)=1}\frac{\chi_K(k)}kV(k^2x).
$$
由固定非主特征的部分和有界，删 $2,3,p$ 仅作八项以下容斥，$W_p(x)\ll_A(1+x)^{-A}$ 一致（小 $x$ 用分部求和，大 $x$ 绝对收敛）。最终每个 $\beta$ 的系数为 $\lambda_f(N\beta)W_p(N\beta/(c_{f,K}p^2))/\sqrt{N\beta}$，再乘其中所属模 $p$ 直线的角色均值 $b_L$。$p$ 在 $K$ 惰，因此仅除掉 $\beta\in p\mathcal O_K$；可同时保留与六的互素条件，或让坏素系数自动为零。令 $n_L$ 为该直线在阶 $m$ 商中的阶，则
$$
 b_L=\mu(n_L)/\varphi(n_L),\qquad
 \sum_L|b_L|=(N/m)\,2^{\omega(m)}
 \le 27\cdot 2^{\omega(N)} .
 \tag{5}
$$

## 3. 每条直线的最短向量轴，及恰好两个主项

以 $\|\beta\|=\sqrt{N\beta}$，令 $\Lambda_L$ 是直线模 $p$ 的原像，取平面约基 $b_1,b_2$，其中 $b_1$ 最短，且 $\|b_1\|\|b_2\|\asymp_K p$、夹角正弦有绝对正下界、$\|b_1\|\ll_K\sqrt p$。取轴 $t b_1,t\ge1$ 已计入模 $\pm1$；$p\nmid t$。写 $A=N b_1$。轴的全部加权和绝对值一致为 $O_\epsilon(A^{-1/2+\epsilon})$，其中的 $O_\epsilon$ 不含 $p^\epsilon$。若 $A$ 与六不互素，这条轴本就没有贡献。其余情形在 (4) 的 Mellin 核中使用
$$
 \sum_{(t,6p)=1}\lambda_f(At^2)t^{-z}=
 \frac{L^{(S)}(z,\operatorname{Sym}^2f)}
      {\zeta^{(S)}(2z)}
 \prod_{q^j\Vert A}
 \frac{\lambda_f(q^j)-q^{-z}\lambda_f(q^{j-2})}{1+q^{-z}}
 \quad(\lambda_f(q^{-1})=0).
 \tag{6}
$$
因 $p\nmid A$，所有附加因子均好。右侧固定小带 $\Re z\ge1-\epsilon_0>1/2$ 内的有限乘积 $O_\epsilon(A^\epsilon)$，删 $p$ 的因子一致有界。$\operatorname{Sym}^2 f=\chi_M\boxplus\operatorname{AI}_M(\psi^2)$ 在此带无极点；二次 $L(z,\chi_K)$ 也在此带全纯。将原 AFE 的 Mellin 线移到 $\Re s=-\epsilon_0/2$，对应 $z=1+2s$，核的 $1/s$ 只给原点留数；余项另含 $(A/(c_{f,K}p^2))^{\epsilon_0/2}$。这证明上述轴界，并给固定 $A$ 的极限。

实轴生成元 $1$，纯虚轴生成元 $\sqrt{-d}$，因 $d\equiv3\bmod4$，$\mathcal O_K$ 中的所有纯虚元确是它的整数倍。对大 $p$ 它们各在所在直线最短：一个独立向量与固定轴的平行四边形面积至少是 $\Lambda_L$ 的共体积。$b_L$ 分别为 $+1,-1$，后一号来自该线实际二阶，阶 $m$ 角色的二部完整。从 (6) 得纯虚轴与实轴的**未乘号**主项比为
$$
 \frac1{\sqrt d}\frac{\lambda_f(d)}{1+1/d}
   =\frac{a_d(f)}{d+1}.
$$
实轴极限 $C_{f,K}=L^{(2,3)}(1,\chi_K)L^{(2,3)}(1,\operatorname{Sym}^2f)/
\zeta^{(2,3)}(2)$ 严格正：固定非主 Dirichlet 与酉非平凡 Hecke $L(1)$ 非零，Euler 因子从实 $s>1$ 取正极限。Deligne 界 $|a_d|\le2\sqrt d<d+1$，两条实际主项不能相消。

其余轴的权在小 $A$ 还须用阶增长，而不能仅用 (5)。取 $T=(\log p)^u$，$2\gamma<u<2$。$A>T$ 的总量 $\ll_\epsilon(\log p)^\gamma T^{-1/2+\epsilon}=o(1)$。当 $A\le T$ 且 $\beta=b_1$ 既非实也非纯虚，$\beta/\bar\beta$ 在 $K$ 不是根单位。若 $h$ 为直线全群阶，则 $0\ne\beta^h-\bar\beta^h\in p\mathcal O_K$，$p\le2A^{h/2}$，故 $h\gg\log p/\log\log p$；商群阶 $n_L\ge h/27$。由 (5) 及 $\varphi(n)\gg n/\log\log(3n)$ 得 $|b_L|\le(\log p)^{-1+o(1)}$。格点计数给 $\sum_{0<N\beta\le T}(N\beta)^{-1/2+\epsilon}\ll T^{1/2+\epsilon}$，故小轴总和也为 $o(1)$。每处可将 $\epsilon>0$ 固定为只依 $u,\gamma$ 的充分小数。

## 4. 轴外各行的真正对数节省

$H<\|\beta\|\le2H$ 的约基坐标盒满足 $|x|\le L_1\asymp H/\|b_1\|,\ |y|\le L_2\asymp H/\|b_2\|$（以足够大的固定倍数作上界）。本节只算 $y\ne0$，故若有项则 $L_2\ge1,L_1\gg1$，点数 $\ll H^2/p$，没有孤立点误项。$H<p^{9/10}$ 用 $|\lambda_f(n)|\le\tau(n)$ 直接给各段未乘权和 $\ll_\epsilon H^{1+\epsilon}/p$。$H>p^2$ 用快速下降核和同一点数得 $O(p^{-2})$，可任选足够大的固定下降次数。余下 $p^{9/10}\le H\le p^2$ 有 $L_1\gg p^{2/5}$。

写 $\|\beta\|^2=Ax^2+Bxy+C y^2$。此整二元式 primitive；在 $p$ 外是完整局部范数格的换基，在 $p$ 上直线含非零剩余元而域范数非零。其判别式为 $-d p^2$。固定 $0<|y|\le L_2$，令
$$
 h_y=\gcd(A,By,Cy^2),\qquad Q_y(X)=(AX^2+ByX+Cy^2)/h_y .
$$
$h_y\mid\gcd(A,y^2)$，因为对每个素数 $A,B,C$ 至少有一个为单位。$Q_y$ 不可约、primitive，判别式非零。若原行的所有值都偶，原 $f$ 的系数为零，整行删除。否则 primitive $Q_y$ 无固定素因子，因为次数二，唯一可能的二已排除。

令 $F_y$ 为乘法函数，在 $q\nmid h_y$ 处取 $|\lambda_f(q^j)|$，在 $q\mid h_y$ 处取 $j+1$。真权满足 $|\lambda_f(h_y n)|\le\tau(h_y)F_y(n)$，即使 $n,h_y$ 不互素也对。$F_y\le\tau$，故 Henriot 的 coprime-submultiplicative 类定义中所有常数均统一，不受 $y$ 影响。用 [Henriot, *Nair–Tenenbaum bounds uniform with respect to the discriminant*, Corollary 2 与公式 (3.2) 后上界](https://arxiv.org/pdf/1102.1643#page=7)，并使用[作者 erratum 第 3 页关于首项系数的修正](https://doi.org/10.1017/S0305004114000280)。具体取 $p^{1/10}\le Z\ll L_1$ 且 $Z<\pm x\le 2Z$。$\|Q_y\|\ll_K p^{5}$（$A,Cy^2,|By|\ll_K p^{4}+p^2$），取其参数 $\delta=1/1000,\alpha=1/2$，应用长度为 $Z$；区间端点可为上界而外扩。原小区 $|x|\le2p^{1/10}$ 的代价 $p^{1/10+o(1)}$ 每行，远低于 $L_1$；负半区将 $X$ 换为 $-X$。论文用到的首项系数乘判别式的素支含于 $2dpAy$，所以坏因子统一至多
$$
 \prod_{q\mid 6dpAy}(1+1/q)^{O(1)}
        \ll_K (\log\log(3p))^{O(1)} .
$$
这里素积的整数为 $p^{O(1)}$，没有将这个因子估成 $p^\epsilon$。删掉这些素数对良好 Euler 积的影响亦至多同样的界。

对其余好素，$Q_y$ 的根数为 $1+\chi_K(q)$。令 $T_q=1+\chi_K(q)$，则
$$
 \sum_{q\le Z}\frac{T_q}q=(1+o(1))\log\log Z,\quad
 \sum_{q\le Z}\frac{T_q|\lambda_f(q)|^2}q=(1+o(1))\log\log Z,\quad
 \sum_{q\le Z:\lambda_f(q)\ne0}\frac{T_q}q
       \le(1/2+o(1))\log\log Z.
$$
最后一式因 $M$ 惰素的 CM 系数为零，$K$ 与 $M$ 不同，四个二次符号组合等密。第二式可直接在 $KM$ 用固定 Hecke 角色的素理想定理：在两域皆裂的素数上 $|\lambda_f(q)|^2=2+2\Re(\psi(\mathfrak q)^2)$，$\psi$ 酉归一后的无穷型非零，基变到 $KM$ 后仍非零无穷型。其它有 $T_q\ne0$ 的好素为 $M$ 惰，贡献零。Cauchy 给 $\sum T_q|\lambda_f(q)|/q\le(1/\sqrt2+o(1))\log\log Z$。Henriot 的好素积相应至多 $(\log Z)^{-1+1/\sqrt2+o(1)}$，因为两局部因子为 $(1-T_q/q)(1+T_q|\lambda_f(q)|/q)$。故全行总和至多
$$
 \ll \tau(h_y)L_1(\log p)^{-1+1/\sqrt2+o(1)}
$$
（小整数区贡献已吸收）。二进分段的 $Z$ 在 $[p^{1/10},O(p^2)]$ 内，故对数可换 $\log p$，各区间长度按几何级数相加，没有额外 $\log p$ 因子。

用 $\tau(\gcd(A,y^2))\le\prod_{q\mid A}(1+2v_q(y))$；展开每个 $1+2v_q(y)=1+2\sum_{j\ge1}1_{q^j\mid y}$，用 $\lfloor L_2/n\rfloor\le L_2/n$ 得
$$
 \sum_{0<|y|\le L_2}\tau(h_y)
 \ll L_2\prod_{q\mid A}(1+2/(q-1))
 \ll L_2(\log\log(3p))^{O(1)}.
$$
因此带 $1/\sqrt{N\beta}$ 与 $W_p$ 的每个轴外壳总量为
$$
 \ll \frac Hp (1+H^2/p^2)^{-3}
          (\log p)^{-1+1/\sqrt2+o(1)}
$$
（固定 $c_{f,K}$ 可纳入常数）。$H/p$ 的几何和在长度 $p$ 两侧均有界。乘 (5) 的总绝对权并用 (1)，所得为 $o(1)$。合第三节即证 (3)。

## 5. 把非零用回同一原椭圆

对 (2) 的每个 $r=1,3,9$，(3) 在精确阶 $m$ 的轨中给至少一个真非零中央值。这正是 $\chi^r$ 的完整 $\mathbf Q$-Galois 轨。写这一份为 $\chi^{ra}$，$(a,m)=1$，则 $a$ 奇，$\delta$ 与 $\chi_b$ 的二号幂不变；所以同一非零也给 $L(A/K,\lambda^{3ra},1/2)\ne0$。R2020 §6 已验证 [Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two*, Theorem A′](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4) 的原域条件：$H$ 的非 $K$ 二次子域在 $p$ 分歧，$M$ 未歧且 $M\ne K$，故 $M\not\subset H$。真 $A(H)\otimes\mathbf C$ 中的该角色分量为零。由于原 MW 格整、$\operatorname{Gal}(H/K)$ 循环，同阶全部共轭的重数相等。故对三种 $r$ 各自得到真整轨全消，无需将一次均值非零直接说成每个共轭解析值都非零。

最后消费的是 R2027 的三个幂 $3,9,27$ 的原局部论证。$p\equiv2\bmod3$、$p\nmid 9$、$v_pJ\in3\mathbf Z$，所以 $J$ 在 $\mathbf Q_p$ 有立方根；$K_p=\mathbf Q_{p^2}$ 含 $\zeta_3$。原满旋转的每个轨先在 $A(H)$ 上消掉指定权，再在含 $\sqrt[3]J,\sqrt{J-1728},\zeta_3$ 的共同完成中解扭到同一个固定六层 $A_0$。这不需 $K=M$，也不对三标记另取全局迹。R2027 的 Picard–Fuchs 计算、逐盘 Weierstrass 次数和余数无共同根的整恒等式在这些条件下完全相同；非特殊与 $j=0$ 的三个槽只用 $p\equiv2\bmod3$；$j=1728$ 的超奇约化只能在 $p\equiv11\bmod12$，此时使用原四整除 $N$ 的检验。原非 CM 的三个邻点幂投影不能同时全零。与上段实际 MW 结论矛盾，证 (1)。

(1) 对每一有限上界 $\omega(p+1)\le B$ 的序列都适用，也允许 $\omega(p+1)$ 随 $p$ 增长至所列对数范围。它消去旧的四维正号指定包的一部分。$2^{\omega(p+1)}$ 超出当前界、或任意其它立方类/原商域时，尚无相应全域结论。
