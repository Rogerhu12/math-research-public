# 原曲线通常主部的无穷素数问题

## 完成目标与当前状态

进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）。须证明一条固定的有理秩至少二曲线，对无穷多个不同研究素数 $p$ 有整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。固定有限族中每次至少一条通过亦足够。**目标尚未完成。** 当前主对象是 $E:y^2=x^3+225$；原有限族还含 $E_{-648},E_{-200}$，并新增固定非CM秩二曲线 $389a1$ 的 Heegner 入口。各自秩二已证；$E_{225}$ 解析秩准确二（R1544），$\Sha(E_{225})[89^\infty]=0$（R1516），均不能替代无穷素数结论。

截至本轮更新前的完整问题页已逐字保存到 [截至R1551的归档](open-through-r1551-20261209.md)，沿其中链接保留全部更早问题。下列按真正剩余的数学命题重排，不撤销任何尚未解决的旧入口。独立的缺口表见 [GAPS](GAPS.md)。各结论完整证明见 [结果索引](results.md)。

## 一、同一原惯性期间的两个显式角

固定截面为 $S(z)=\sigma(z)^{90}P_{225}(x(z)^3)$，$u_j=S^{(j)}(0)$。多项式及全部旧标记在 R1549 中已显式给出，$u_6=35\cdot6!$。inert 研究素数的真实 restricted interpolation $N_p(X)$ 满足
$$
\Sha(E)[p^\infty]\text{有限}\quad\Longleftrightarrow\quad N_p(0)\ne0.
$$
全精度判据、Euler 因子及原七参考已由 R1545 支付。这里要求非零，不要求单位。$N_p$ 的非常数系数在 $p\mathcal O\langle X\rangle$；若原主部无限，完整端点和指定各层读数均为零。

### 单 theta 角与整 Jacobi 双覆盖

设 $p\equiv5\pmod6$，$j=(p+1)/2$，$M=(p-5)/6$，$m=\lfloor p/12\rfloor$，$v=-4t^3/27$。两个真周期为
$$
A={}_2F_1(1/12,7/12;2/3;v),\quad
B={}_2F_1(5/12,11/12;4/3;v),\quad Z=tB/A.
$$
$Z$ 是周期比，不能当作代数坐标。固定半权旧标记函数 $f(v)$ 满足 $f(0)=1$，原热方程准确给
$$
u_{2j}=4200\,1080^{j-3}j!\,[Z^j]\sqrt A\,t^3f(v).
$$
阶乘是 $j!$，不是 $(2j)!/j!$。

令 $J_m={}_2F_1(-m,m+4/3;4/3;v)$，$b$ 为其已经支付的一阶 Jacobi 参数变分，$a$ 为同一方程的真实补解。原两位校正 $Q$ 包含不可丢的 $\frac p2\log(a/J_m)$。在 $v=w^6,\ Y^2=b(w^6)$ 上，原判据的一位是一个明确单位乘
$$
-\frac1p[w^{p-1}]\Omega_p,\qquad
\Omega_p=\frac{w^4f(w^6)Q(w^6)}{(1-w^6)Y^3}\,dw .
$$
分子无条件被 $p$ 整除；其第一 Cartier 在原点的零不能用作坏素数专属条件。

R1549 已给**整** Hermite 减法
$$
\Omega_p=d\!\left(\frac{w^5fU}{Y}\right)
 +\frac{w^4}{Y}\big(fL_m+f'M_m\big)\,dw,
$$
$U,L_m,M_m$ 均由真实 $b,Q$ 明确给出，所有移动 Jacobi 极都消去；固定旧极、$v=1$ 和无穷远仍保留。除以 $p$ 后第一项有真实边界贡献，不能将其视作零。[单角和整约化原稿](notes/2026-12-09-the-single-marked-theta-angle-and-an-integral-reduction-on-its-jacobi-double-cover.md)

### 原第一 Bockstein 已消去未知 Frobenius 量

在固定正密度的 Frobenius 为复共轭的惯性射线上，完整 unary theta trace 给全局 Cartier 恒等式；其在原中心准确有 $6p$ 阶零。canonical $p$-isogeny 的真实 trace、节点 $xy=p$ 的极界与 Riccati 方程已确定第一位框架和坐标变分。原除 $p$ 读数因此化为两个有限域系数：
$
\frac{[w^{p-1}]\Omega_p}{p}
 =\frac12[v^M]R_0\log V_*
 -\frac{[v^{K_0}]R_0V_\flat}
 {2d_p^2(-27/4)^{(p+1)/3}}\pmod p,\qquad K_0=(p-1)/2.
$
这里 $R_0=f/((1-v)J_m^{3/2})$，$V_*=a/J_m=P/J_m-v\gamma^{-2}\sum_{i\ge0}v^i/(3i+2)$；$V_\flat$ 是其到 $K_0$ 的展开，在约化前删去唯一 $3i+2=p$ 的项。第一项仅需到 $M$ 的真短对数。所有旧标记仍在同一 $f$ 中；整导数边界、全纯部分和相应 $p$ 次幂歧义均已处理。此差乘一个明确非零标量就是 $N_p(0)\bmod p$。[完整 Cartier 与第一位源稿](notes/2026-12-09-the-full-cartier-image-of-the-marked-unary-theta-form-and-its-canonical-isogeny-through-the-first-divided-coefficient.md)

**当前任务：** 证明这个具体差在无穷研究素数上非零，或证明全精度 $N_p(0)\ne0$。前述整个第一 Cartier 柱的多个零均无条件，尚未给这个除 $p$ 后的差额外零约束。

### 平方角、固定 Cauchy 矩与有限矩阵路线

同一原平方角已精确化为 $[Z^n]AF_2$，$F_2$ 是固定代数函数，且有六个真正旧标记 Eisenstein 项。原 $[t^{p+1}]$ 判据中的两个周期可通过
$$
b_j(\beta)=(-1/3-\beta)_j/(2/3)_j,\qquad b_j(0)=1/(1-3j)
$$
及其一阶参数导数的固定 Cauchy 子式给出，大小 $m=\lfloor p/12\rfloor$。补周期真正包含固定 cusp 对数，二阶余项在所需窗确实属于 $p^2$。原六项必须先求和再截断，不能逐项删去旧标记。[R1549](results/R1549-the-explicit-degree-fourteen-input-for-the-full-inert-primary-criterion.md)

新读 Bachmann, arXiv:2612.09531 的具体 Matsusaka 矩阵：其自身区间和给 $2m$ 阶固定矩阵，在坏 $p\in(6m,24m)$ 上秩至多 $p/12+1$，实际清分母后的 determinant 上界 $13m^2+o(m^2)$ 与下界 $13.5m^2+o(m^2)$ 冲突。这一具体构造尚未移植到原加权 Cauchy 子式。**须建立对应原判据、仅在坏素数成立的矩阵恒等式。** R1524 的首位残数恒等式及当前首 Cartier 零对所有研究素数都成立，不能充当此处假设。

### 全惯性固定系数、可控非零子式与保原槽的半径4坐标

R1552 已把旧标记 Frobenius 比较扩到所有充分大惯性研究素数。设 $n=(p-2)/3$，则 $N_p(0)\bmod p$ 是一个已给出的单位乘
$
[v^n]\mathcal H(v),\qquad \mathcal H=f(1-v)^{-1}\sqrt A/B^2 .
$
平方角保留完整六项及唯一共振系数的删除和短对数校正；不能用未校正的 $\mathcal J=f_2(1-v)^{-1}A^2/B^3$ 单个系数替代。

两个固定核的 monodromy span 均无限维。清周期分母并对旧代数因子取真实 field norm 后，固定 ordinary 微分系统的零点重数界给有理逼近接触阶 $O(N)$。因此它们的前 $r$ 个 Hankel 列在前 $O(r)$ 行内满秩，已有任意阶**实际非零**子式和线性行号界。

完整旧 theta 的复延拓又给
$
q(w)=\frac{w}{(1+w/4)^2},\quad
\mathcal K(w)=(1-w/4)(1+w/4)^{-7/3}\mathcal H(q(w)).
$
$\mathcal K$ 在 $|w|<4$ 全纯，且 $[w^n]\mathcal K\equiv[v^n]\mathcal H\bmod p$。变换后仍有线性行号的非零子式，任意 $R<4$ 给真实 Hadamard 上界 $r^{r/2}M_R^rR^{-\sum i_\alpha-r(r-1)/2}$。**还需把原坏条件传为这些同一矩阵的充分秩下降，并付其分母成本。** [线性行号](notes/2026-12-09-linear-row-bounds-for-the-nonzero-hankel-minors-of-the-fixed-inert-kernels.md)；[保原槽坐标](notes/2026-12-09-the-slit-continuation-of-the-marked-theta-kernels-and-a-radius-four-transform-preserving-the-inert-test.md)。

实际迭代字母 $\alpha=dZ/Z^2,\ \beta=Y\,dZ/Z$ 的长度至6首位残数归为五个计数。首新 $\alpha\beta\beta$ 准确为固定 $D(X)=\sum([z^i]S)^2X^i$ 的 $[X^{p+1}]D^2$ 单位倍，等于原两theta积在 $\mu_{p+1}$ 上的完整配对trace。其各项均来自非平 $\eta\otimes\eta^{-1}$；先分别取两个平凡投影会全部丢掉。当前继续直接计算单输入的整段 Frobenius 系数与固定 Gram 边界，不把这个额外残数假设为已被原坏条件消去。[真实两输入](notes/2026-12-09-the-first-two-input-iterated-period-and-the-tame-trace-of-the-original-unary-theta-section.md)

### 当前完整原核：一个整数权 Euler 积分

R1555 已把平方角的共振删除与全部短对数合成同一固定核
$
\mathfrak P=\frac{W}{AB}(3\theta+5)^{-1}\!\left(\frac{f_2WA}{B^2}\right),
\quad \theta=v\,d/dv,\quad n=(p-5)/3.
$
其 $[v^n]$ 在每个充分大惯性 $p$ 都整，且模 $p$ 是原 $N_p(0)^2$ 的明确单位倍。唯一 Euler 分母 $3n+5=p$ 在约化前由原 Cartier 校准支付。**证明此系数在无穷 $p$ 为单位是足够但更强的目标；模 $p$ 为零不等于全精度端点为零。**

完整 $\mathfrak P$ 已证非代数。它的实跳跃含两个实际 primitive；两次 Rolle 消元证明有限变号，因而对每个 $m$，原有理 Hankel 矩阵在前 $m+d$ 行内有非零子式，$d$ 固定。双变量 unit 变基给原行列式 $-\log4\,m^2+o(m^2)$ 上界。保原系数的第一chart修正权为 $(1-w/4)(1+w/4)^{-13/3}$；其矩阵同法有 $-\log8\,m^2+o(m^2)$ 上界，第二次变基不添 dyadic 分母。

算术方面须分清实际对象。$J=f_2WA^2/B^3$ 的同det Bézout 核已给外固定坏素集的保守 $15m^2+o(m^2)$ 分母预算，尚不足，且不能直接用于 $\mathfrak P$。原 $T=(3\theta+5)^{-1}(f_2WA/B^2)$ 与 $\mathfrak P$ 的前缀共同分母实为 $\frac32N\log N+O(N)$、$3N\log N+O(N)$；行列式可有额外抵消，不能由前缀成本直接判断。

惯性侧设 $h=(p+1)/3,M=ph$，第一 $A$ 层给 $h$ 个真简单极；第一 $B$ 层才有非零 logarithmic 留数。全横带给
$
p^{pL}\mathfrak P_{n+phL}\equiv(-c)^{pL}\tau_pN_p(0)^2\pmod p,
\quad c=-[v^h](W/B^2),\quad L\ge0.
$
同时其另一行 $p^j\mathfrak P_{jh}\equiv(-c)^j/30$ 无条件非零，不能说坏条件杀掉整个极向量。完整 $M$ 根的加权 field trace 已准确读原系数，保留 double-pole 权的导数、全部648旧标记和外环的一位 Cartier cancellation。**继续将该 wild trace/p 的真实降阶与原固定矩阵结合；直接用 $M\asymp p^2$ 个节点仍不足。** [R1555](results/R1555-the-single-original-primitive-and-its-arithmetic-determinants.md)


R1555–R1557 已把第一 $B$ 圈几何识别为真实 cyclic $p^2$ quotient，其每个 degree-$p$ parent 的完整物理 residue trace 等于负的原中心热系数。真实父子坐标首修正是 $(3p/c)v^{2h-1}U$。归一 $\operatorname{Tr}/p$ 的整格 Smith 因子精确为 $1^{h+1},b_1^{2h-2}$，原截断权 $Q_p=v^2[T/U]_{\le h-2}$ 则为 $1^{h-1},b_1^{2h}$；corner 零不增加这些指数。

完整 $h$ 个 parent 位已降到 $m=\lfloor p/12\rfloor$ 个实际 Jacobi 根：低多项式的全迹像恰为 $J^{-1}\mathbf F_p[v]_{\le m+1}$。原端点是 $Q_p(1)/J(1)^2$ 减去保留确切权的 $Q_p'(\alpha)$ 之和。全迹零另需 $Q_p(1)=0$ 且 $J\mid Q_p'$；原坏首位只给一条和为零。两次完整 Cartier 在整个 $d<h-2$ 窗返回同一 $R_d$，边界 $p^3+1$ 的 $B_< $ 末块 $A_{<h}$ 尾项也已保留。[R1557](results/R1557-the-full-parent-trace-and-successive-cartier-returns-of-the-original-kernel.md)

## 二、原普通门的两个系数与真正整差分塔

取完全裂于固定旧射线的 ordinary $p=\pi\rho$。固定原函数 $G$ 保留全部 3888 个旧极及字符，$G(O)=0$。原平 tame Mellin 的特征零阶记为 $h_p$；无条件 $h_p\ge2$，原通常主部无限迫 $h_p\ge4$。所以证明无穷 $h_p<4$ 足够，不声称它是通常有限性的必要条件。

### 原 mod p 的两项

R1550 已证明真正首物理分支 $\mu=0$，四个原参考在临界 tame 槽的精确赋值把一个充分条件化为约化阶 $d_{\omega^{-1},p}<4$。设 $k=(p-1)/6$，$g(t)=-t\sum_A H_A/(1-S_A t)$ 是原固定有理函数，$H$ 为普通 Hasse 单位，$V^\circ$ 为删去唯一 $p$ 分母项后的整对数窗。真正整 $p$-typical 参数给
$$
Z=V^\circ-Ht^k\log Z,\qquad
A_j=(jk)^{-1}[t^{jk-1}]g'(t)Z^j,\quad 1\le j\le4.
$$
$A_1=A_2=0$ 已支付；$A_3\ne0$ 或 $A_4\ne0$ 即给整个通常主部有限。**须证明同一固定 $g$ 的这两个量在无穷 $p$ 上不同时为零。**

五个真正移动 jet 在非平 split-7 角色上有明确线性独立界，但完整无权 sphere 在原坏条件下全零。$U_1=G^p-HG$ 的恒等式亦已保留。需要保持固定225因子和全部旧标记的比较，才能由某个非平投影返回原平支，不能互换二者。[R1550](results/R1550-the-primitive-inverse-and-the-two-ordinary-coefficients-of-the-original-function.md)

### 一个固定椭圆函数的全局 Galois 原像

固定旧域 $F$ 与有限旧素集 $S$。令
$$
L_n=F(E[\rho^n])^{\mu_{p-1}},\quad
\sigma Q_n=[1+p]Q_n,\quad
A_n=\sum_{u\in\mu_{p-1}}G([u]Q_n),\quad\Delta=\sigma-1.
$$
这些是**实际有限域中的原代数数**，是 $S$ 整数，固定 $p$ 时高度有界，深层非零，并满足 $\operatorname{Tr}_{n+1/n}A_{n+1}=\rho A_n$、总迹零。R1550 新补证给每个固定 $k$：
$$
h_p\ge k\quad\Longleftrightarrow\quad
A_n\in\Delta^k\mathcal O_{L_n,S}\quad\text{对所有 }n.
$$
唯一总迹零的有理原像 $\Delta^k B_{k,n}=A_n$ 自动满足
$$
\operatorname{Tr}_{n+1/n}B_{k,n+1}=\rho B_{k,n},\qquad
h_p\ge k+1\ \Longrightarrow\ B_{k,n}\in\mathcal O_{L_n,S}.
$$
若 $h_p=k$，在 étale 位准确有
$$
v_\pi B_{k,n}=v_\pi([(X-1)^k]\Theta_\pi)-(n-1)
$$
对充分深 $n$ 成立，而 connected 位仍整。两位的整原像已下降到真正有限域，未假设 Igusa 形式系数本身为代数数。

若原主部无限，三个规范原像 $B_{1,n},B_{2,n},B_{3,n}$ 全部整，原前三个有限矩也由它们的明确整数多项式组合给出。**需要同一 $G$、同一旧极与原 norm 相容性上的独立限制，迫这种整塔在无穷 $p$ 失败。** 任意 $\Delta^4\zeta$ 的高度与整性说明一般差分像没有所需矛盾。[全局整差分源稿](notes/2026-12-09-higher-integral-galois-differences-of-a-fixed-elliptic-function-in-the-opposite-division-tower.md)

### 固定3889维原迹空间

每个真正 finite-log 标签 $s$ 有整椭圆插值 $K_s$，$\operatorname{Tr}_{[\rho^n]}(GK_s)$ 落在固定3889维旧 Riemann–Roch 空间，其 $O$ 值准确为原有限矩。底 section 等于 $(\rho^n-\rho^{n-1})G$，原旧留数皆为单位；其非零并不迫 $O$ 值非零。相反 connected 位全部系数有无条件 $n-1-O_p(1)$ 界，规范化后的 logarithm wrap 含原边界，不能由系数有界直接传到连续 log cocycle。[固定迹源稿](notes/2026-12-09-the-integral-trace-of-the-original-ordinary-moments-in-a-fixed-space-of-old-elliptic-functions.md)

### 真正两变量及同一有理序列

R1550 的 $W(P,R)=G(P+R)-G(P)$ 在全除点域上去掉 tame 分母，原门等价实际全网格的整 augmentation 像。R1553 已准确算出两 CM 位的格指数：次数 $s$ 时分别为 $(s-1)(n-1)$ 与 $s(n-1)$。除以全 orbit 度后，对全部 $p,n$ 以及混合素数塔的成本均可和；depth2 的所有第二参数矩也有明确冗余恒等式。单靠这些一般指数不能产生横向矛盾。

另一方面，原 $G$ 的 connected Fourier 与 étale 平移给全双变量 Katz 测度 $\mathcal B$。真实 CM 分支的 square Selmer presentation 给
$
\mathcal B\in (X-1,Y-1)^{r_p},\qquad
r_p=2+\dim V_p\Sha(E/\mathbf Q).
$
所以坏主部迫所有总次数小于4的混合项消失。真有限点数组为
$
pG(S)-\pi G([\pi]S)-\rho G([\rho]S)+G([p]S),
$
两 Euler 操作和全部 tame 标记都已保留。

原固定 $I_h\in\mathbf Z[1/30]$ 同时读惯性与普通素数。普通旧射线上，$h>0,\ p-1\mid h$ 时
$
v_p(I_h)\ge r_p(1+v_p(h)).
$
若 $h_j=(p-1)p^j$，其固定有理比值满足
$
\lim_j\frac{I_{2h_j}^2}{I_{h_j}I_{3h_j}}=(4/3)^{d_p},
\qquad
d_p=2\ \Longleftrightarrow\ \#\Sha(E)[p^\infty]<\infty .
$
固定 ordinary 期间和所有缩放在比值中消去；特化不恒零已有证明。**须证明无穷 $p$ 的 $d_p=2$，或用真实两指标矩阵找出总次数4坏条件的独立障碍。** 不把复非零或某非平角色的非零当作此结论。[R1553](results/R1553-the-full-augmentation-index-and-the-two-variable-native-condition.md)

### 两个非中央临界值的原整矩阵

固定表 $J_{a,b}\in\mathbf Z[1/30]$ 已有原 $O(m)$ 索引矩阵真满秩；Fricke 对称将同一level24300形式的临界值接回中央：
$
C(h)=4M^hJ_{4h,2h}-J_{5h,h}
 \equiv3M^{2h}I_{3h}\pmod {p^{4(1+v_ph)}}\quad(p-1\mid h).
$
未剥阶乘的 $C(6k)$ 有线性窗正定Hankel块。对应物理双推测度的实际tame支撑，在每个大 $p$ 增长，并在相对密度1的旧射线上有近线性下界；Frobenius轨也已保留。原principal stride的二阶极限矩阵rank3恰等价通常有限，坏时rank0。**许多非零tame格仍不保证原低log矩之和非零。** 当前继续比较完整同一形式的反射period polynomial与原两变量总次数，保留整数Manin格和退化基变的成本。[R1553](results/R1553-the-full-augmentation-index-and-the-two-variable-native-condition.md)


### 同一普通 weight 行的完整积分模符号

R1556 不再要求研究 $p$ 完全裂于旧射线，已覆盖所有充分大的好 ordinary $p$。令 $d=(p-1)p^m$，同一形式 $f_d=\operatorname{AI}(\bar\psi^{d+1})$ 的 $p$ 个 norm twists 由同一 cusp polynomial 给出。完整 Gauss 因子、两个 trivial endpoints 和 scaled Fricke 都已校准。原 CM 周期下 ordinary modular-symbol 测度准确是
$
\mu_d=v_d(g y/x)_*(x^d\beta),\qquad v_d\in W^\times,
$
其中 $\beta$ 是原双变量 Katz 测度；全部有限角色及两个 Euler 因子给此相等和真正整性，不需猜测 CM 周期与积分 Manin 格的关系。

第一行 $d=p-1$ 的全部系数被 $p^4$ 整除，准确等价两个原量
$
W_0\in p^4W,\qquad W_2\in p^2W.
$
所有高偶项已整且自动贡献 $p^4$，所有奇项由 Fricke 恒等为零。取原 principal 对数坐标 $A,B$，则 $W_2\bmod p$ 以一个单位读 $\int(A-B)^2d\beta$；同一单位框架下
$
W_0/p^2-(d/2)W_2\bmod p
$
读原反圆分 $\int(A+B)^2d\beta$。前一个更可回到固定 weight-two 曲线的真正 $p^2$-cusp 和
$
\sum_{r\in(\mathbf Z/p^2)^\times}q_p(r)^2\,m_E(r/p^2)\pmod p.
$
这是 cyclotomic 量；不能用它冒充后一个 anti 量。更深 $m$ 时，有限侧至少 $p-2$ 个原临界项有 $2m+O_p(1)$ 赋值，坏侧全部至少 $4(m+1)$。**仍须对无穷不同研究 $p$ 排除两个原低量的共同消失，或在全精度深行取得二阶增长。** [R1556](results/R1556-the-modular-symbol-row-and-its-native-ordinary-conditions.md)


同一普通原中央读数又有固定实二次入口：$F=\mathbf Q(\sqrt5)$ 的两个真正旧型位于不定判别式15的 quaternion algebra。三条秩零参考校准后，所有普通射线 $n=(p-1)p^m$ 上的正有理比
$
\mathscr R_n=24^{2n+1}S_1(n)S_5(n)/(S_{24}(n)S_{120}(n))
$
使用同一形式的四组固定 cusp 路径，且 $v_p\mathscr R_n\ge2(m+1)+\log_p\#\Sha[p^{m+1}]$。普通整行现已付完整有限指数 Sha 的 Smith 界；仍须证明上述原比在无穷 $p$ 有二阶增长，不能仅由固定 geodesic 或范数多项式为单位推导。

## 三、固定十三个秩一扭曲与完整 Sha 类群商

固定十三个虚二次域 $F_i$，使 $E_i=E^{\epsilon_i}$ 解析秩一，并选非挠反不变点 $S_i$。其存在由带局部条件的 Bump–Friedberg–Hoffstein 非消给出；有限族在研究 $p$ 之前固定。两原点 $P=(-6,3),Q=(6,21)$ 的 Poincaré 扩张给三维半阿贝尔群 $G$，十三个提升 $\gamma_i$ 在所有有限位紧，Waldschmidt 定理迫其局部对数张成三维。

令 $M_p=H_c^1(\mathbf Z[\Sigma^{-1}],V_pE)$，
$$
y_0=(\log_E Q)\kappa(P)-(\log_E P)\kappa(Q),\qquad
0\to\mathbf Q_p y_0\to M_p\to V_p\Sha(E/\mathbf Q)\to0.
$$
$x_i$ 是真正经典反圆分 $\mathbf Z_p$ 扩张的反不变坐标。每个充分大好 $p$，包括 supersingular，至少一个
$$
\partial_i=x_i\smile-:M_p\longrightarrow H_c^2(V_pE\otimes\epsilon_i)
$$
在 $y_0$ 上非零，目标为一维。因而原 Kummer 商诱导
$$
\ker\partial_i\ \simeq\ V_p\Sha(E/\mathbf Q).
$$
ordinary 情形由真正反圆分高度给出；一般好素数由局部 Tate 模的唯一分裂与形式群函子性给出。**这检测了已知 MW 线，尚未证明核为零。** 无穷素数中可固定一个 $i$，但不能仅凭此有限鸽笼推出核消失。[十三扭曲](notes/2026-12-09-thirteen-fixed-rank-one-twists-detect-the-strict-mordell-weil-line-by-anticyclotomic-heights.md)；[精确核](notes/2026-12-09-a-classical-anticyclotomic-boundary-whose-kernel-is-the-rational-tate-module-of-the-original-tate-shafarevich-group.md)

### 同一个真实 first-augmentation 类群

ordinary 侧令 $V_n=K(E[\pi^n])$、$M_n=F_iV_n$、$D_n=F_{i,n}V_n$，$I_n=(\sigma_n-1)$。直接加权 corestriction 的真正 Robert 单位已由共轭 Katz 值和秩一公式证明非零，等于 $c_i\kappa_{\bar\pi}(S_i)$，只知 $c_i\ne0$，不假为单位。取共同 tame $h$，$h(u_n)/u_n$ 是真实循环全局 norm，解范数并取理想给相容 $d_{i,n}$。原严格 $y_0$ 的 Frobenius 评价有准确阶 $p^{\max(0,n-k_p)}$。

保留**所有** ambiguous norm units，并取真正 $\alpha_n$ 特化，令
$$
\mathcal H_i=\varprojlim_n
\left(e_{\omega,-}I_nA_{D_n}/I_n^2A_{D_n}\right)_{\alpha_n}/p^n .
$$
已有
$$
\operatorname{Hom}_{\mathbf Z_p,\mathrm{cont}}(\mathcal H_i,\mathbf Q_p)
 \simeq V_p\Sha(E/\mathbf Q).
$$
单一 Robert ideal 在原有理 class 模中张成完整的一条核线；剩余商是整个 Sha 方向。**继续求这一实际商在无穷 $p$ 的独立秩上界。** 伴随基底消失、单位是 norm、一个已知 MW 评价非零，均未给此上界。[完整理想商](notes/2026-12-09-a-rank-one-robert-norm-ideal-and-the-full-graded-class-group-dual-to-the-original-rational-sha.md)；[R1551](results/R1551-the-fixed-rank-zero-twist-in-the-anticyclotomic-ring-class-tower.md)

### 同时高度与实际 Heegner 点的另一入口

R1551 已证明三个原 cyclotomic 高度与任意固定多个辅助 anti 高度模代数对数的代数线性独立。固定37个秩一辅助域中，每个充分大好 $p$ 至少一域有完整 rank3 MW 混合高度非退化；这没有消去上面的 Sha 类群商。

R1554 改用已发表 BCS Theorem 1.2.2(a) 的**有理** Heegner 主猜想，包含当前 CM 曲线；另可取固定非CM秩二曲线 $389a1:y^2+y=x^3+x^2-2x$。每条曲线各固定13个满足全部局部条件的秩一 Heegner 域 $F_i$。在共同正密度 ordinary 射线上，令 $Y_{i,n}$ 为未稳定 modular Heegner 点的真有限域 trace、$\gamma_i$ 为原反圆分塔生成元。已有整数 MW 格中的真点 $Q_{i,n}$：
$
Y_{i,n}=(\gamma_i-1)Q_{i,n}\pmod{\mathrm{torsion}}.
$
其 trace residue
$
\operatorname{Tr}_{F_{i,n}/F_i}Q_{i,n}\bmod p^n
             \quad\text{属于 }E(\mathbf Q)/p^n
$
良定，而且原通常主部有限当且仅当至少一项非零。非零时从充分深层起其准确阶为 $p^{n-d_i}$，$d_i$ 是固定 $p,i$ 的常数。坏主部时，凡高度行非零的 $i$，所有 $Y_{i,n}$ 还在 $(\gamma_i-1)^2$ 的整数像中。

更灵活的充分入口允许辅助 $F$ 随 $p$ 改变：任一满足原局部条件的 Heegner 域若有一个 first-derivative 点在其真 $p^n$ 商中非零，已迫原 $V_p\Sha=0$；不必先使新 twist 的 Sha 有限。**当前需要对无穷 $p$ 构造这样的真点证据，或独立排除这些整数二阶像。** Chebotarev 只确保检验合法，不确保检验通过。[R1554](results/R1554-finite-layer-heegner-points-for-two-fixed-rank-two-curves.md)

### 单辅助素整数阶与同一交替 MW 系数

固定一个原 $F$，用真单素 Heegner 点定义 $L_q$。若 $y_q$ 的整数循环轨道格为 $B_q$、其在实际MW群中的饱和为 $\overline B_q$，有准确指数 $f_q(1)/\#(\overline B_q/B_q)[\sigma-1]$，并按 $\gcd(q+1,a_q)$ 作真实gcd修正。BCGS 的 vanishing-order 定理给：研究 $p$ 的原通常主部有限当且仅当某 $L_q$ 被 $p$ 整除。已见的有限多个研究素数可同步放大到同一个新辅助素数，但这不产生新的研究素数。

进一步，所有原单素类均有同一个 $\lambda_p\in\mathbf Z_p$ 的交替MW公式。令 $U_q$ 为固定反点 $S$ 的约化像阶，$V_q$ 为两固定有理基点 $P,Q$ 的像指数，模数为 $d_q=\gcd(q+1,a_q)$；设 $J_q=U_qV_q/\gcd(d_q,U_qV_q)$。则
$
v_p L_q=\max(0,v_pJ_q-h_p),\quad h_p=v_p\lambda_p,
\qquad h_p<\infty\Longleftrightarrow\text{原通常主部有限}.
$
$h_p$ 由原系统的最小缺陷定义，不是已独立控制的常数。对CM曲线在双惯性辅助 $q$ 上，$\Pr(p^j\mid J_q)=p^{-j}/(1-p^{-3})$，任意有限组研究素数的事件独立，故 $J_q$ 的不同合格素因子数无条件在密度上趋于无穷；对原 $L_q$ 必须把 $j$ 改成 $j+h_p$。**尚需控制 $\lambda_p=0$ 的研究素数，而不能把 $J_q$ 的密度转给 $L_q$。** [R1554](results/R1554-finite-layer-heegner-points-for-two-fixed-rank-two-curves.md)


### 相同通常 Sha 因子与变化辅助域的真实 theta 窗

对固定非CM曲线 $389a1$，Zhang 的原 ordinary 定理不要求研究 $p$ 在辅助域分裂；固定乘法坏素389的 residual ramification 仅排除有限 $p$。完整两符号积分结构与 $\mathcal M_\infty=0$ 给所有充分大 ordinary $p$、所有固定 BFH 域共同的精确偏移
$
v_pL_{q,F}=\max(0,v_pJ_{q,F}-H_p),\qquad
H_p=\tfrac12v_p\#\Sha(E/\mathbf Q)[p^\infty]
$
（通常主部无限时 $H_p=\infty$）。这是密度一的**适用范围**，没有证明其中任一密度比例的有限性。

另允许 $F$ 随 $p$ 变化。固定真辅助 $q,\ell$ 和 $p^a\mid(q+1,a_q,\ell+1,a_\ell)$，原模参数化在 $\ell$ 的 supersingular 点上的约化标签、$q$ 的定向 nonsplit Cartan 离散对数权，已构成实际 weight $3/2$ 三元格 coset theta。每个系数正是原 first Heegner derivative 的约化；起始线选择、全部旧类群 trace、非optimal conductor 的整数升降均已付清，无需除以 $q+1$。Sturm 给每组 $(p^a,q,\ell)$ 的有限判定窗。任一系数非零即迫通常主部有限，无须新 $F$ 的 twist 预先秩一。反向也已有原有限 Sha 的实际非零类证据。

**现在要证明无穷研究 $p$ 至少一个这样的完整 theta 窗非零。** 局部所有 Cartan 权张满 augmentation，仍不等于全局 theta lift 非零；纯 $p$ 阶非平 toric character 的复非零也不控制其圆分参数的一阶。必须把 rank2 输入用进全局系数论证。[R1554](results/R1554-finite-layer-heegner-points-for-two-fixed-rank-two-curves.md)


R1558 已把原一次类实现为真正有理有限同源的连接类：在 $q$ 的非分裂 Cartan Jacobian 的两个负号部分 $B_q$ 上，存在 $v_{q,a}:A_{q,a}\to B_q$，$\ker v=E[p^a]$，$\deg v=p^{2a}$。原有理 Heegner trace $P_F$ 的余类与 $\kappa_{q,a}$ 阶准确相同。其几何 torsion 映射已证满射；**必须证明实际 $P_F$ 不全落在 $vA(\mathbf Q)$ 中。** 任一这样的非零余类对所有充分大好研究 $p$（含 supersingular）都迫整个通常主部有限，充分方向不再需 ordinary 假设。[R1558](results/R1558-the-nonsplit-cartan-visibility-map-and-the-original-heegner-classes.md)

## 四、其余仍保留的独立入口

1. **同点除点域的射线类群。** R1548 对真实模 $\mathfrak m=p^{n+1}\mathcal O_Y$ 给
   $t_n(\mathrm{Cl}_{\mathfrak m})\ge1+[Y:K]+\max(b_p-1,0)$。
   若无穷 $p$ 各有一层 $t_n\le[Y:K]+1$，正偶数 $b_p$ 被排除。Q 的实除点域版本为 $t_n\ge1+r_2(J_n)+b_p$，上界 $r_2(J_n)+2$ 足够。尚无独立上界；非正规单点域不是基域 Galois pro-p 子塔。
2. **固定秩零扭曲。** $E_{-1800}$ 与 $F=\mathbf Q(\sqrt{-2})$ 给原 $b_p$ 个严格方向进入反圆分实层。真正首层目标是 $\mathrm{Cl}^{\Sigma}(F_1\mathbf Q(E[p]))/p$ 的指定 $E[p]$ 角色、反射负部及 $(\gamma-1)^2$ 核。标量 p-rational 性仅管平凡 tame 角色。
3. **原固定分母序列。** R1538 的 $D(N)$ 超多项式增长等价无穷原普通四阶门证书。真实 Hankel factorial 主项已抵消，仅多出的 $O(m^{3/2})$ 内容不足。R1539 五维形式群已去掉所有非目标坏分母，但其普通半径损失不可求和；不能直接套 Bost。
4. **原代数 Fourier 系数高度。** R1542 给坏 $h_p\ge4$ 的严格上界斜率 $2-2\Delta$ 与好门的下界2；同角色的独立高度下界仍缺。相反位分母、一般 trace 与六旋不足，已有实际不同旧字符的低高度校准。
5. **原复二阶周期。** R1544 的 $L''(E,1)\ne0$ 与精确 torsion trace 已证明；径向复对数权尚未接到原代数非整性。R1547 的正平方 primitive 平均是同一原系数，但其 $p^{2n}$ 整除对所有素数已自动成立，不能排除坏门。
6. **原 Heisenberg、水平符号和固定有理映射。** R1534/R1537 的实际 class quotient、R1541 的指定 nonabelian relative quotient，以及 R1524/R1528 的完整 Witt 读数均保留。须对指定商或完整原读数取得上界/非零，不得用更大商或别的角色替换。

这些入口的精确公式和已排除推理完整保存在 [旧问题页](open-through-r1551-20261209.md) 与 [旧缺口页](gaps-through-r1551-20261209.md)。当前新增工作是在同一原对象上补齐全局整原像、canonical Frobenius 第一变分与 rank-one 边界的几何解释；完成标准仍是通常 Sha 主部对无穷不同研究素数的有限性。
