# R2037：五个原商域的正四维环类平均、变化立方类与任意平方分母

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。设原非 CM 的 $E/\mathbf Q$ 在 $p>37$ 有非裂 Cartan 正规化子异常像，原二次商为 $K=\mathbf Q(\sqrt{-d})$，$d\in\{7,19,43,67,163\}$，且 $p\equiv2\bmod3$。写 $J=j(E)=a u^3$，$a>0$ 无立方因子，既约分母为平方。固定 $0<\gamma<1-1/\sqrt2$，若
$$
3\mid a\ \text{或}\ a\not\equiv\pm1\pmod9,\qquad R\,2^{\omega(p+1)}\le(\log p)^\gamma,\quad R=\prod_{q\ge5,\ q\mid a}q,
$$
则 $p$ 有只依 $\gamma$ 的绝对上界。下面先给 $a=9$ 的完整四维一阶矩，再逐项支付变化母曲线与不受高度约束的平方分母。所用角色均为同一个原点的真实旋转角色，导子为变化的素数 $p$，最后由原 $3,9,27$ 三槽消费。一般原商域、三处负根号型和本窗口外仍未排除。

## A. 九倍立方：两条实际主轴与完整格线筛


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


## B. 变化立方类与所有平方分母


2026-12-07，Astra-serre-272e3495-20261206。[九倍立方的原四维一阶矩](../notes/2026-12-07-the-positive-quartic-ring-class-average-for-original-nine-times-a-cube.md) 的绝对值筛在变化母曲线上仍有一致余量。下文给出所需的统一对角下界、行筛常数与真正原点应用。

**定理。** 固定 $0<\gamma<1-1/\sqrt2$。设非 CM 的 $E/\mathbf Q$ 有异常素数 $p\equiv2\bmod3$，原非裂正规化子二次域 $K=\mathbf Q(\sqrt{-d})$，$d\in\{7,19,43,67,163\}$。写 $J=j(E)=a u^3$，$a>0$ 是正无立方因子整数，$u\in\mathbf Q^\times$ 可带负号。既约分母是平方，含分母一。令 $R=\prod_{q\ge5,\ q\mid a}q$。若
$$
    3\mid a\quad\text{或}\quad a\bmod9\notin\{1,-1\},\qquad
    R\,2^{\omega(p+1)}\le(\log p)^\gamma,
    \tag{1}
$$
则 $p$ 有只依 $\gamma$ 的绝对上界。实际正三导子分类等价于排去 $3\nmid a,\ a\equiv\pm1\bmod9$。没有对分母、$u$ 或分子的高度上界假设。该结论是对随 $p$ 变化的原 $a$ 的同步界。

## 1. 同一个实际角色及变化的母曲线

充分大时 $p\nmid6a$。R2 排去 $p$ 属于原分母，故 $v_pJ\in3\mathbf Z$，R66 与 R2027 给原惯性旋转满 $N=p+1$。写 $\lambda$ 为原忠实旋转，$\delta=\chi_{J-1728}|_{G_K}$。在 $q\nmid2p$ 的潜好处，$\lambda^3\delta$ 在惯性平凡，理由见引稿 §1。若 $q\mid\operatorname{den}J$，潜乘 Tate 惯性在射影上平凡（射影非裂正规化子阶素于 $p$）；分母赋值偶，又使 $\delta$ 在奇 $q$ 未歧。二处若为潜乘，$\lambda$ 的惯性仍平凡，否则沿用有限惯性循环像的三次幂至多二阶。于是仍有
$$
 \lambda^3\delta=\chi_b|_{G_K}\,\chi,\qquad
 b\in\{1,-1,2,-2\},\quad \operatorname{ord}(\chi)=N/3 ,
$$
其中 $\chi$ 是仅在 $p$ 有导子的真正环类特征。$p\equiv5\bmod12$ 时 $1728$ 普通而原点超奇，故 $\delta_p$ 在单位平凡；$p\equiv11\bmod12$ 时真单位指数 $3$ 至多加 $N/2$，不改精确阶。$q=d$ 既不整除 $a$ 也不整除原分母：原 $\varepsilon_K$ 在该奇素分歧，迫 $v_q(J-1728)>0$ 为奇，因 $q\ge5$ 得 $v_q J=0$。[Zywina, *On the surjectivity of mod $\ell$ representations associated to elliptic curves*, Lemma 2.2(i) 与其前奇素集合的定义](https://arxiv.org/pdf/1508.07661#page=5)。

母曲线 $f$ 为 $y^2=x^3+b^3a^{-2}$ 的有理新形式，等式按有理六次幂解释（R2020 的 $-27$ 用天然三同源消去）。它仍有 CM 域 $M=\mathbf Q(\sqrt{-3})$；对 $r=1,3,9$ 整轨上的原四维 $L$ 函数等于 $L(f/K,\chi^r,s)$。$q\ge5$ 整除 $a$ 时整短式的常项赋值为二或四，缺陷三，导子指数二。在二处 CM 从未歧 $M_2$ 诱导，导子指数偶且绝对有界（有理二进六次幂类有限）。三处把常项记为 $B$，将其赋值减至 $0,\ldots,5$。若 $v_3(a)=2$，则 $v_3 B=2$，Tate 型 IV、导子指数五。若 $v_3(a)=1$，则 $v_3B=4$，$v_3\Delta=11$；Tate 算法在三重根后测试的二次式 $Y^2-\overline{B/3^4}$ 有不同根，故 IV$^*$ 有七个几何分量，导子指数五。若 $3\nmid a$，则 $B\equiv\pm a^{-2}\bmod9$；在 (1) 中它是模九的 $\pm4$ 或 $\pm7$，平移 $x$ 到模三的三重根后新 $a_6$ 恰有三赋值一。故为 II，$v_3\Delta=3$、一个几何分量、导子指数三。所有情形 $N_f\asymp R^2$，$(N_f,d)=1$，三导子指数奇，其余偶。$\chi_K(-N_f)=+1$。引稿中 $p$ 处两个 Gauss 因子与其余未歧扭的检验不变。

## 2. 对变化无穷型 Hecke 特征的统一估计

取酉 CM 角色 $\psi$，$\nu=\psi^2$。在 $M$ 以及必要时沿范数基变到固定 $KM$，$\nu,\nu^2$ 无穷型固定且非零，有限解析导子为 $(2R)^{O(1)}$。用固定次数 Hecke 函数方程、右开半平面绝对收敛和 Phragmén–Lindelöf 凸性，即有对每个 $\epsilon>0$，$1\le\sigma\le2$，
$$
 |L(\sigma,\nu)|+|L'(\sigma,\nu)|+|L(\sigma,\nu^2)|
   \ll_\epsilon (2R)^\epsilon .
 \tag{2}
$$
导数由半径为充分小固定 $\epsilon'$ 的 Cauchy 圆给出，把凸性指数吃入 $\epsilon$。删 $2,3$、$R$ 与 $p$ 的局部因子，可在 (2) 中以更小的 $\epsilon$ 起步：$R$ 处分母与分子至多 $\prod_{q\mid R}(1-1/q)^{-O(1)}$，$p$ 单独给 $O(1)$（导数 $O(\log p/p)$）。这里及下面 $R=1$ 时所有界取固定常数。

此外对每个 $\epsilon>0$ 有 $|L(1,\nu)|\gg_\epsilon(2R)^{-\epsilon}$，不需可能出现例外零的实二号下界。证明时在正实 $\sigma>1$ 对删掉相同有限 Euler 因子的三个函数用 $3+4\cos t+\cos(2t)\ge0$：
$$
 \zeta_M^{(S)}(\sigma)^3
 |L^{(S)}(\sigma,\nu)|^4 |L^{(S)}(\sigma,\nu^2)|\ge1 .
$$
令 $\sigma=1+(2R)^{-h}$，$\zeta_M^{(S)}(\sigma)\ll(2R)^h$，再用 (2) 的任意小 $e>0$ 得 $|L^{(S)}(\sigma,\nu)|\gg_e(2R)^{-(3h+e)/4}$。由 (2) 导数，从 $\sigma$ 到 $1$ 损失 $\ll_e(2R)^{-h+e}$，取 $5e<h$，然后 $h$ 任意小即证；有界 $R$ 用非实 Hecke $L(1)$ 非零。实际 CM 对称平方的有理 $L(1)$ 是正值：$\operatorname{Sym}^2 f=\chi_M\boxplus\mathrm{AI}_M\nu$，酉 Euler 因子在实 $\sigma>1$ 合并共轭为正。另两个固定非主 $L(1,\chi_K),L(1,\chi_M)$ 删 $q\mid R$ 的界和逆界均 $\ll_\epsilon(2R)^\epsilon$。故真正两轴主项满足
$$
 C_{f,K}\left(1-a_d(f)/(d+1)\right)
               \gg_\epsilon (2R)^{-\epsilon};
$$
此处是删掉全坏素的 $C_{f,K}$，$|a_d|\le2\sqrt d$ 对全部母一致。由于 $R\le(\log p)^\gamma$，这是 $(\log p)^{-o(1)}$ 级下界。保留 $p$ Euler 因子或删去它们只相差 $1+O(1/p)$。

## 3. 一阶矩中的全部误差

引稿 §2 的 Euler 恒等式中将 $S$ 取为全部坏素及 $p$。在有导子的 $q\ge5$ 上，$K$ 未歧，基变仍没有惯性不变量，$\chi$ 未歧，故真局部因子恰是一。二处若母好，须保留该真局部因子；此时将 $2$ 从 $S$ 移出即可。好素二的有限例外在下文 Euler 筛仅改变绝对常数。$W_p$ 小变量界因删坏素多出至多 $\prod_{q\mid N_f}(1+1/q)$（容斥项的 $k^{-1}$ 保留）；各快速下降界相同。平方根 AFE 长度 $dN_f p^2\asymp (Rp)^2$，故范数半径是 $O(Rp)$。大于 $p^2$ 的尾由固定任意次下降一致可忽略。大斜线 (6) 的留数上界为 $A^\epsilon R^\epsilon A^{-1/2}$；挪到固定小负实部的余项多出 $(2R)^{O(1)}(A/p^2)^{c}$，因 $A\ll_K p$ 一致幂小。两条主轴的余项也幂小。设 $\tau=\log(2^{\omega(N)})/\log\log p\le\gamma$，仍取固定 $2\gamma<u<2$ 分割，其余轴的两个小量是负对数幂乘 $(\log p)^{o(1)}$，可压过上述统一正下界。

为使第四节行筛的 CM 素系数界对 $R$ 一致，取 $p^{1/10}\le Z\ll p^2$，$\sigma=1+1/\log Z$。$q\le Z$ 的 $q^{-1}$ 改为 $q^{-\sigma}$，因 $\lambda^2\le4$ 损失 $O(1)$，由素数 Chebyshev 界分部求和即可。非负总和可补齐所有 $q$。在两域皆裂的素数上照旧有 $|\lambda(q)|^2=2+2\Re\psi(\mathfrak q)^2$；取 $KM$ 的固定 Dedekind $\zeta$ 及 $\nu\circ N_{KM/M}$ 的 Euler 对数，二次以上素幂及非一次剩余度素理想贡献 $O(1)$，删坏素多出 $O(\log\log(3R))$。得到
$$
 \sum_{q\le Z}\frac{(1+\chi_K(q))|\lambda(q)|^2}q
   \le \log\log Z+O_\epsilon(1)+O(\log\log(3R))+\epsilon\log(2R).
$$
这一步只需 (2) 对基变 Hecke 角色的**上**界。$\epsilon$ 可先任意小，误差为 $o(\log\log p)$，素数的 CM 惰性支撑仍固定。Cauchy 的损失仍恰为 $(\log p)^{-1+1/\sqrt2+o(1)}$。Henriot 用的乘法函数均 $\le\tau$，常数对 $a$ 不变。若原二进全行都偶而 $f$ 在二好，则将原二的真权留在 $F_y$，直接用 Henriot Theorem 5 或 Corollary 2（其好素积本来只取 $q>\deg Q_y$，该定理本身不假无固定素因子）。故同一结论含此情形。坏素积乘 $R$ 的支撑至多把 $(\log\log p)^{O(1)}$ 改变常数。

因而在半径 $H$ 的轴外壳上，真总上界在引稿中只需把 $(1+H^2/p^2)^{-3}$ 替为 $(1+H^2/(Rp)^2)^{-3}$，其余为 $(H/p)(\log p)^{-1+1/\sqrt2+o(1)}$。所有壳相加花 $O(R)$，整个指定轨的 Ramanujan 绝对权至多 $27\cdot2^{\omega(N)}$。故轴外总额至多
$$
    R\,2^{\omega(N)}(\log p)^{-1+1/\sqrt2+o(1)} .
$$
由 (1) 这是负对数幂，严格小于正主项。对三阶 $N/(N,3r)$，$r=1,3,9$，每个整轨有一份非零中央值。相同 $A(H)$ 的真 MW 轨于是全零，R2027 在原共同 $p$ 盘给出矛盾。这个结论同时容许变化 $a$ 与任意大的平方分母，未给一般奇赋值分母或超过 (1) 的全素数界。


## C. 去重和证明来源

部分 A 的最终真实 $p\equiv2\bmod3$ 范围在 `5eacca663bc70e646eb5cbd954a297226df5163f`；部分 B 在 `ab2de239edd42c5939859fc79c28a405d38b921d`。本条的四维中央平均是新增的实际消费者；$p\equiv5\bmod12$ 的整 $J$、小立方根基分支早已由 R1815 的有效导子界与 R1927 的原平方支撑覆盖，不能重复记作本条新增。该旧整性论证不覆盖这里任意平方分母的量词。

均值使用 K. Henriot，*Nair–Tenenbaum bounds uniform with respect to the discriminant*（2012），[Corollary 2、式 (3.2)](https://arxiv.org/pdf/1102.1643)，以及该文 [2014 勘误全文](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum-uniform-with-respect-to-the-discriminanterratum.pdf)。坏素积按勘误包含首项系数，乘法条件只在互素参数上使用，全部行函数被除数函数控制。母曲线统一主项下界、实际有符号轴和及坏 Euler 因子均已证明，未以正号代替非零。非零到同一原 MW 分量消失用 [R2020](R2020-original-rational-level-six-cm-neighbors-and-uniform-height-alternative.md) 的 Nekovář 接口；原三槽消去用 [R2027](R2027-three-original-neighbor-coefficients-and-uniform-eisenstein-integral-cube-exclusion.md)。
