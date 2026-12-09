# 固定曲线通常主部的未证命题

截至 R1548 及已写完的补证，目标仍未完成。须证明同一条有理秩至少二的椭圆曲线，对无穷多个不同素数 $p$ 有整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。固定有限族每次至少一条通过也足够。

此前全部缺口、准确归一及已排除的推理逐字保存在 [截至R1537的完整缺口页](gaps-through-r1537-20261209.md)，并沿其链接读取更早归档；当前所有未决命题都保留。原曲线 $D=E_{-648}$、$D'=E_{-200}$、$C=E_{225}$ 的有限个已证主部见 [open](open.md)，不能代替无穷不同研究素数。

## R1538–R1541：原分母序列、完整普通迹与相对类群

### 原普通系数的准确分母问题

对原 $G(z)=\sum a_nz^n$、$6\mid n$，固定清分母后令
$$
 A_n=D^{n+1}n!a_n/\delta,\qquad
 d_n=\prod_{\substack{p\ {\rm large\ ordinary}\\p-1\mid n}}
                 p^{1+v_p(n)},\qquad b_n=A_n/d_n^4.
$$
R1538 证明所有其他素数处全列整；在每个研究 ordinary $p$，全列 $b_n$ 整当且仅当原 $C_p$ 的特征零阶 $h_p$ 至少四。无条件 $h_p\ge2$，故 $d_n^2\mid A_n$。若 $h_p<4$，写 $s_p$ 为其首系数赋值，则前 $N$ 项公分母在该 $p$ 的最终指数恰为
$$
 (4-h_p)\left(1+\left\lfloor\log_p\frac{N}{p-1}\right\rfloor\right)-s_p.
$$
因此原公分母 $D(N)$ 满足 $\log D(N)/\log N\to\infty$，恰等价于检测出无穷不同的研究素数；每个检测素数都给整个通常主部有限。**尚须证明这条固定序列的公分母确实超多项式增长。通常主部有限的素数也可能不被这个四阶门检测，未声称反向等价。**

真实 Hankel 路线已经给出两项不同信息。$(n!a_n)$ 的移位 Hankel 在足够大的线性 shift 下非零；$(a_n)$ 的完整理想格行列式具有 $-3m(s+m)\log m$ 的复主项，恰抵 ordinary 半密度阶乘分母。所有 factorial carries 算入后，逐项四阶内容相较二阶只改进 $O(m^{3/2})$；在 $m=kp,s=Cp$ 的真矩阵中，还得到以两个固定小 Hankel 为对角块的模 $p$ 公式及准确阶乘界。**不能把同一原平支四阶零用来删掉其他角分量；继续寻找实际剩余块的相消或独立分母下界。**[R1538及补证](results/R1538-the-exact-denominator-growth-threshold-for-the-original-ordinary-moments.md)

### 五维形式群中的同一原除法

R1539 使用 $J=-y/x$ 的椭圆 Hurwitz 数 $H_n$ 和固定 Hecke 形式群对数 $l_5$，构成
$$
 \mathcal H(T)=
 \left.D_z\sum_n a_n(H_n/n)^4z^n\right|_{z=l_5(T)} .
$$
这是一条固定有理级数，在所有充分大 inert 素数处无条件整，在每个充分大 ordinary $p$ 处整当且仅当原 $C_p\in X^4I[[X]]$。因此它每个新增的大分母素数均是原曲线整个通常主部有限的证书，已去掉移动参数与非目标素数造成的分母。

显式双覆盖 $Y\to(\mathbf P^1)^5$ 的顶乘法形式上同调实际给出
$$
 L_Y(T)=\sum_{m\ge1}d_m^5T^m/m,\qquad
 d_{6j+1}=\binom{3j}{j}225^j,
$$
其余 $d_m=0$；在两种约化型，它都与 $l_5$ 严格整同参。五个原椭圆因子的算子 $D_1\cdots D_5$ 给出的线性形式群作用在好位整，精确生成四重平滑后的原级数。它不是环导子，参数对数的秩五超几何方程也不是 $\mathcal H$ 的方程。有限部对应的固定函数是 $-675/(xy)$，平支 augmentation 已证非零，但其逆在全部分支的整性尚未付清。

四次 Borel 后，每个大 ordinary $p$ 的 $T^{p+4}$ 系数仍有准确赋值 $-5$；其普通半径为 $p^{-5/(p-1)}$，不能用只剩可求和的 inert 损失套代数性准则。复侧的格上极点可由 sigma 函数清除，但该参数还含未代数化的五次周期。**当前须证明 $\mathcal H$ 使用无穷不同分母素数，或为原四次除法给出新的全局约束。**[R1539及补证](results/R1539-a-fixed-elliptic-hurwitz-series-detecting-only-original-ordinary-certificates.md)

### 原普通门已经归到两个完整有限迹

R1540 从完整旧导子和真实 connected–étale Fourier 得到所有层的原质量
$$
 \mu(a+p^h\mathbf Z_p)=\bar\pi^{-h}
               F([90]^{-1}[a]Q_h),
$$
这里 $F$ 是同一固定有理函数。除每个 dyadic 区间 $O(\sqrt X)$ 个 ordinary 素数外，全部层的每个非零质量都是单位，有限平坦加法张量只有一个零 Smith 因子；第一层有 $\gg p^{1/3}$ 个非零 tame 分支。**这些陈述未排除目标完整 Teich 轨的抵消。**

在原秩 $p-1$ 的 étale 代数 $A=\mathcal O(E[\bar\pi]\setminus\{O\})$ 中，令
$$
 K_p=J_{p+1},\qquad W_p=(K_p^{p-1}/a_p-1)/p.
$$
前者是单位，后者真整。同一旧除子上存在四个固定函数 $F_s$，其留数为 $r_BZ(B)^s$。原二、三系数由
$$
 T_j=\operatorname{Tr}_{(A/p)/(I/p)}
       \sum_{s=0}^j\binom js(-\bar W_p)^{j-s}
                   \bar F_s/\bar K_p^s,\qquad j=2,3,
$$
准确读取：$T_2=T_3=0$ 当且仅当 $C_p\in(p,X^4)$。这是模 $p$ 判据，未将其零值误认为特征零四阶消失。所有 Teich 代表和原 Fermat 商均已吸收到这一个完整迹中的 $W_p$。

进一步取 $k=90$ 或 $180$、$\alpha=1+k\bar\pi$ 为单位，$N\alpha=O(p)$。函数 $H=\bar\pi J_\alpha/(k\alpha)$ 在整个目标核及全部旧点上等于 $-pZ$；四个固定函数满足准确的特征零低阶迹递推。原两迹可写成同一 $E[\alpha]$ 上的完整留数，旧极点贡献真模 $p$ 消失。$\Phi_\pi=J_\pi/p$ 在原仿射模型上整，其约化是 $x\nu$ 的唯一奇 primitive，已有有限式。下一 Witt 位已付清：在固定标准模型 $Y^2=X^3+1/4$ 上显式算出 Frobenius lift 模 $p^2$，并用有限 sigma 展开求出全部 étale 核多项式模 $p^2$。原高幂完整留数的 origin 贡献已给准确整除；其有限差分收缩回原角系数，没有产生新的横向非零。

现已进一步去掉所有随 $p$ 变化的除点和商多项式。令 $u=X^{-1/2}$、$z=uV(u^6)$、$d(t)=(1+t/4)^{-1/2}$，$f(P)=G^\circ([90]^{-1}P)$。对 $j=2,3$，固定多变量 germ
$$
 \mathcal N_j=d(u_0^6)V(u_0^6)^j
       \prod_{i=1}^j\frac{d(u_i^6)}{V(u_i^6)}
       \left(\prod_{i=1}^j\mathcal Q_i\right)
          f(P(u_0)+\cdots+P(u_j)),\quad
 \mathcal Q_iH=H-u_i[u_i^1]H
$$
给出两个真整系数
$$
 n_j(p)=[u_0^{p-1-j}u_1^p\cdots u_j^p]\mathcal N_j,\qquad
 C_p\in(p,X^4)\ \Longleftrightarrow\ n_2(p)=n_3(p)=0\bmod p .
$$
这里删除线性行后才除 Abel 对数，真实低两零消去共标量三角项。**当前缺的是这两个固定 germ 在无穷 ordinary study primes 上至少一个指定系数非零；未证明其倒 Abel 对数为有理、D-finite 或满足可套用的代数化条件。**[R1540及全部补证](results/R1540-one-fixed-elliptic-function-for-all-original-ordinary-residue-masses.md)

### 原 Heisenberg 层与尚缺的独立上界

R1541 在每个大 inert $p$ 用固定伴随模的 Diamond–Flach–Guo 消失，杀掉基底 $V_n=K(E[p^n])$ 的 $\alpha^2$ 类群商。原严格 Mordell–Weil 线 $x$ 切出的 $X_n/V_n$ 保持不变。若整个通常 Sha 的余秩 $b>0$，则 $b\ge2$，且真实 strict lifts 给出兼容的、处处未分歧并在 $p$ 及旧位全裂的 Heisenberg 扩张，其中心强制
$$
 S_n\otimes_{\mathbf Z[G_n],\alpha_n^2}
            I_x\operatorname{Cl}(X_n)\twoheadrightarrow S_n^{b-1}.
$$
基域随层数增长，中心满足的是非齐次方程；基底伴随 Selmer 消失不排除这些扩张。

已写成的后续补证进一步用固定权四形式 $\eta(3z)^8$ 的正中央值和 Kato 的整离散 Selmer 消失，排除 $\bar\alpha$ 配对到 $\alpha^2/\bar\alpha$ 的分量。余下同型交替行是 $x\wedge y$；其 wild 变形由一个真正的字符 $c:G_n\to S_n$ 读取。纯反圆周 $c$ 的阶由原 Mordell–Weil 高度给出层数无关的界，但真实 Heisenberg 方向位于 $c=0$，不受这条界排除。**继续求原相对类群在无穷研究素数处的独立上界；高阶 lift 的阻碍或较小 Mordell–Weil 空间上的非退化不能代替此上界。**[R1541](results/R1541-the-marked-heisenberg-layer-forced-by-an-infinite-usual-primary-group.md)；[权四与字符变形补证](notes/2026-12-09-the-weight-four-summand-and-the-character-deformation-in-the-first-relative-class-group-of-the-strict-mordell-weil-field.md)


零位移部分现已准确识别。残余伴随与权四消失经 wild Nakayama 延至全部层；紧支撑 Hochschild–Serre 与局部 strict 条件给
$$
 \ker c\simeq
 \ker\!\left(\partial_x:M_n\longrightarrow S_n\right)/S_nx .
$$
因此高阶相对类群中剩余的不是未注明的 lift 障碍，而是这一条完整 cup 行的核。它仍允许至少 $b_p-1$ 个 Sha 方向；不能把同一条行重写后当作独立上界。[准确 cup 补证](notes/2026-12-09-the-exact-compact-support-cup-equation-for-the-first-relative-class-group-characters-with-zero-displacement.md)

## R1542–R1544：同一原代数系数、固定有理点与解析秩二

### 原五重 Fourier 系数及严格高度间隔

R1542 对 $N=p^m$ 的原五因子乘法卷积 $R_m(u)$ 保留全部原频率、标记与平滑逆。其一个原 tame 投影 $r_m(0)$ 已够检测特征零四阶门：若 $h_p<4$，connected 处赋值最终为 $1-m+O_p(1)$；若 $h_p\ge4$，所有原 $R_m(u)$ 均在该处整。这个“一个系数”结论用 Frobenius 在极点常数项和线性项上的非平凡平移，排除了只取零阶矩漏掉纯二重极点的可能。

同一代数数在相反普通位的赋值也已完整求出。原固定核的两个 formal measures 及所有 Kloosterman 频率块给
$$
 v_{\mathrm{opp}}r_m(0)=-3m+\mu_p+
                  \frac{\ell_p}{\varphi(p^m)}
$$
最终成立，$\mu_p,\ell_p$ 有限；包括 $5\mid p-1$ 的情形。原复共轭平均的第四矩以及 Wu 的 Hecke subconvexity 给严格高度间隔。取 $u_1,\ldots,u_g$ 为 $U/U^5$ 的代表、$g\le5$，令
$$
 P_{p,m}=[1:R_m(u_1):\cdots:R_m(u_g)] .
$$
存在无条件的固定 $\Delta>0$，使
$$
 h_p\ge4\ \Longrightarrow\
 \limsup_m\frac{h_{\rm abs}(P_{p,m})}{m\log p}\le2-2\Delta,\qquad
 h_p<4\ \Longrightarrow\
 \liminf_m\frac{h_{\rm abs}(P_{p,m})}{m\log p}\ge2 .
$$
**仍需同一原系数在无穷 study primes 上的独立高度下界。** 相反位的分母本身不能强迫 connected 位的分母；已在同一曲线和旧导子上用不同旧字符 $D^2G_4$ 构造同 trace、同第五幂 Galois 作用、同六旋而高度仅 $3m\log p/2+O(1)$ 的实际校准。[R1542完整证明及补证](results/R1542-one-global-algebraic-coefficient-for-the-original-fourth-order-ordinary-test.md)

### 同一固定有理点的除点塔

R1543 固定 $R=(-6,3)$，在每个充分大 inert $p$ 上令 $Y_{p,n}=K(p^{-n}R)$。原严格 Selmer 的一条紧支撑 cup 行为零时，经其真实二阶扩张提升，限制到 $Y_{p,n}$ 并投到 $\alpha^2$，得到指定严格伴随类。投影的核恰为 $M_n\cap S_n[r_R]$，即使 $r_R$ 本身不 strict 也成立。若 $b_p$ 是通常 Sha 主部余秩、$e_p(R)$ 是该固定点有限的局部 Kummer 深度，则
$$
 \operatorname{length}_{\mathcal O}\operatorname{Image}(F_{R,n})
       \ge b_p n-\min(n,e_p(R)).
$$
第一层至少 $b_p-1$，渐近斜率至少 $b_p$；第一层指定像为零即足以给通常有限性，因为正 $b_p$ 为偶数。**继续求这个固定 1-motive 所给指定像在无穷 study primes 上的独立上界。** 不能把基底 $K(E[p^n])$ 的伴随消失直接搬到非阿贝尔原像域。[R1543](results/R1543-strict-adjoint-classes-over-the-division-field-of-one-fixed-rational-point.md)

### 原曲线的二阶复周期确实非零

R1544 已证明 $E_{225}$ 的解析秩准确为二。原导子、CM 支持及 Hasse 界给独立的纯手正性证明；整数区间 Actions 另给
$$
 352385849/10^6\le\Lambda_E''(1)\le353008874/10^6.
$$
符号和已知非挠点另行保证前两零，没有用代数秩二直接断言解析秩二。原相反普通位 Fourier 核的完整残数 Mellin 和恰为固定非零倍的 $L(E,s)$，其二阶径向周期在每个 primitive CM 除点层均有准确非零迹：
$$
 \sum_{P\in E[\pi^m]\setminus E[\pi^{m-1}]}
       \partial_w^2\mathcal Z(1,P)
   =6\alpha^{m-1}(\alpha-1)L''(E,1),
 \qquad \alpha=\chi(\pi)^{-1}\pi .
$$
**尚须把这个原角色的复径向二阶周期接到原代数系数高度或非整性。** 径向指数微分包含复对数权，不能直接当作代数值或 $p$ 进单位。[R1544](results/R1544-analytic-rank-two-and-the-second-radial-period-of-the-original-fourier-kernel.md)

## R1534–R1537：原类群、固定整性与真实有理操作

### 同一原导数的类群读取

R1534 把原完整 Robert 单位真正 norm 到 $F_n=K(E[p^n])D_n$，保持旧位区分和原 $\chi,j$。原两个权在单位饱和商中给出 $\mathcal O/p^n\oplus\mathcal O/p^{h_n}$，$h_n=\min(n,v_p(d_p))$。对同一 wild 群只作 $p'$ tame Möbius 组合，真实本原类数满足 $k_n\ge2(n+h_n)$。更精确的实际评价理想在双数环上是
$$
\operatorname{Fitt}_0\!\left(A_n\otimes_\Theta
  (\mathcal O/p^n)[\varepsilon]/\varepsilon^2\right)
       =(p^{h_n}\varepsilon).
$$
这里用原 Robert/Rubin–Stark 系统的 Fitting 等号，未将单位总指数擅换成类群逐因子。

在较小的 $V_n=K(E[p^n])$ 上，物理商
$$
C_n=(\mathcal O/p^n)\otimes_{\mathbf Z[\operatorname{Gal}(V_n/K)],\psi_n}
                 \operatorname{Cl}(V_n)
 \simeq(\mathcal O/p^n)^{1+b_p}\oplus D_p[p^n]
$$
对偶于实际严格 Selmer；$b_p$ 是通常 Sha 的余秩，正时为偶数。因此存在一层的 $\operatorname{Fitt}^1(C_n)\ne0$、$\operatorname{Fitt}^2(C_n)\ne0$、或 $\operatorname{length}C_n<3n$ 均等价于整个通常主部有限。有限时稳定的一阶 Fitting 理想是 $(p^{m_p+\log_p\#\Sha})$。**继续求无穷研究素数上的实际长度或理想上界。**[R1534](results/R1534-the-original-robert-derivative-in-the-global-unit-lattice-and-the-primitive-class-group.md)

R1537 已把这些类群商与同一原辅助素数接上。对完整原条件且 Weil 配对 $b_q$ 为单位的 $q=\mathfrak l\bar{\mathfrak l}$，删去一轨恰剥去 $C_n$ 的最长自由因子；充分深层
$$
\operatorname{Fitt}_0 C_n(\mathfrak l)
 =\operatorname{Fitt}_1 C_n=(p^{m_p}d_q^2).
$$
反向尺度来自 R1452 原 Robert 系统的 Fitting 等号，未使用 R1521 必要下界代替。设 $a_1\ge a_2\ge\cdots$ 为原 elementary-divisor 长度，则保留全部旧位、Weil 标记后，两轨的实际最小剩余长度为 $\sum_{i\ge3}a_i$，且每个固定 $p,n$ 都有正密度 $q$ 达成。**尚须无穷研究 $p$ 使某层该最小值小于 $n$；辅助 $q$ 的正密度没有证明这件事。**[R1537](results/R1537-the-original-horizontal-symbol-and-the-largest-division-field-class-group-factors.md)

### 去掉生成假设的固定方程

R1535 用同一原 $G$ 建立固定的两变量 Gauss 方程，特征值为
$$
\tau_n(Z,W)=\sum_{a\ge1,b\ge0} Z^aW^b
 ((a+b\delta)^n-1)^4((a+1+b\delta)^n-1)^4.
$$
在每个充分大的 ordinary $p$，其原 Néron 解整当且仅当 $C_p(X)\in X^4I[[X]]$；不需 Artin 生成或非 Wieferich 假设。inert 位的半径损失为 $O(p^{-2})$，可求和。固定参数邻域中，复加法解是 $1/8$ 阶整函数。另一个固定 Bernoulli 标量解也有同一原整性等价，但为四阶 Gevrey，复半径为零。

真实水平分母已经量化：$W=0$ 后本原分子的 Mahler 高度是 $8n\log n+O(n)$；有理特化后至少 $7n\log n$ 不能被原系数分子吸收。在 $Z=1/2$ 的同一原 Néron 解中，确已证明无穷不同的非整素数，但未限定 ordinary 或原 tame 指数，仍不能算作 Sha 的无穷证书。泛参数竖直整性加复低阶增长本身不足：$\sum z^n/\prod_{j=1}^n(Z-j)^8$ 是明确反例。**继续去除移动水平分母、保留原 ordinary 四阶零，并证明原检测的非整素数无穷。**[R1535及补证](results/R1535-two-fixed-tests-for-the-fourth-order-zero-of-the-original-ordinary-mellin-transform.md)

### 固定三曲线操作的完整边界

R1536 在 $\pi_{1296}$ 上保留 $(-648,-2592)$、$(2500,225)$、$(-200,-180000)$ 的实际三条线，取 $q=(1+j(4+\delta))\delta$，$q^2=-60$。两条原投影平方权分别 $1/240,1/720$。所有 $2,3,5$ 位互补角色及正规化子的 $19$ 位真轴均已保留；六维算子空间满足 $W^\dagger W=I-T^2$，加正规化子后是十二维。某些固定 old 射线上移动质量和未中心化一阶对数确实非零，但其中心化右端为零；任意三条互补读数仍能延拓到这套完整关系。**该有理对合与正规化子不强制三条 native 导数之一非零；继续换全局输入，勿再次删去参考项重复此路线。**[R1536](results/R1536-a-rational-involution-and-its-full-centered-system-on-three-native-toric-lines.md)

## 此前仍可继续的原输入

此前所有入口、精确公式与未证处逐字保存在 [截至R1533的完整问题页](open-through-r1533-20261209.md)，并沿其归档链读取更早记录。当前还可直接推进：

- R1532 的同一四次 CM 表示及超奇异完整角系数恒等式：已支付全部 Euler、旧位和换坐标项；非零移动质量之外的混合项尚未控制。
- R1524、R1528 的三个固定四次有理映射和六种固定有理函数，读取原 $T_p\bmod p^4$；截断 Abel 对数的三层边界仍待无穷 $p$ 非消。
- R1531 的原完整角权 Fourier 自对偶与固定 Kronecker 加法矩阵：低层修正已精确消去，不能把其首层常数亏直接当作原深层导数非零。
- R1527、R1529 的两个固定 Mordell–Weil 端点与完整原 Robert 数组：联合除点域及真高阶 Kummer 商已构造，非挠端点的额外 ramification 尚须接回原纯挠判据。
- R1518、R1521 的深层原有限符号：任何有限非零估值足够，但须在无穷不同 study primes 上找到实际违反强迫整除的读数。
- R1494 的真实全局 Robert 导数及原严格 Mordell–Weil 线，其系数仍待跨 $p$ 非零。R1484 已证每个充分大 ordinary $p$ 的原 Mordell–Weil 混合高度非退化；这没有排除整个 compact Selmer 中额外的 Sha 方向，勿重复证明该较小高度结论。

所有结论以整个通常主部为准；固定有限个已证素数、固定 $p$ 的辅助素数无穷、别的端点或别的角色非零，均未满足主题完成标准。原结果及全部证明见 [结果索引](results.md)；更细的未证命题见 [GAPS](GAPS.md)。


## R1545–R1548：固定 unary 期间及原除点域的两种新接口

### 固定全局序列的横向非零

R1545 已把同一个固定 unary theta 截面的导数 \(u_k\) 与两种约化型的原判据逐层接好。ordinary 侧是真整两个 unary 测度及全部七参考；原 logarithmic moment \(A_p^{\rm ord}\ne0\) 等价整个通常主部有限。在无限的情形，每个正 \(k\equiv0\pmod{p-1}\) 被迫 \(v_p(u_k)\ge2(1+v_p k)\)。曲率给 \(u_{n+p}=a_pu_{n+1}\pmod p\)，但无条件非零的 \(u_{p+5}\) 不在此指定角，不能代替它。

inert 侧从完整有限平坦壳得到唯一整差分解 \(F_*\)，其常数
\[
 J_p^{\rm in}=F_*(0)=-2N_p^U(0)/b
\]
精确是原期间；所有非零 torsion 轨平均因原 theta 稳定子相位自动为零。全层原截面满足
\[
 \mathcal H_m\equiv(-1)^{m+1}24p^mJ_p^{\rm in}[p^m]^*V^{(6)}
                 \pmod {p^{2m}},
\quad
 \min(2m,\operatorname{cont}_p\mathcal H_m)
          =\min(2m,m+v_pJ_p^{\rm in}).
\]
\(N_p^U(0)\ne0\) 与整个通常主部有限双向等价。真实 restricted interpolation 的端点为
\[
 N_p^U(0)=\lim_{a\to\infty}
  \frac{p^{p^a-1}(p^a-1)!}
       {b^{p^a-1}((p+1)p^a)!}\,u_{(p+1)p^a}.
\]
通常无限还迫 \(N_p^U(X)\in pX\mathcal O\langle X\rangle\)，包含已付第二位系数同余。**当前须证明一个原期间对无穷不同的研究素数非零。上述完整等价虽已消去额外分支和轨条件，仍未给跨素数结论。**[R1545](results/R1545-the-full-seven-adic-ordinary-theta-family-and-its-two-exact-annuli.md)。

### 仿射临界值的双边界与实际导子同余

R1543 原有理正 \(A_n(1),A_n(2)\) 的函数方程、实际仿射 Kummer 角色和两个真实矩阵均已写全；不是任意 resolvent 的值。R1546 使用 integral Eisenstein–Kronecker class、forward Poincare isogeny、完整 norm polynomial 和两个 \(K\) 的整 Hodge 投影，取得
\[
 v_p Z_{Y_n}\ge-d_{Y_n}/2,\quad v_p Z_{V_n}\ge-d_{V_n}/2-2n.
\]
相关 lattice determinant、\(d!\)、auxiliary smoothing、原 Euler 全已支付。线性矩阵的复平方和及全局整性给下分母界；真实 \(Y_n\) old-prime 线性成本、函数方程凸性及二次代数性另给分子界。余下误差的规模仍随 \(p^{2n}\) 增长，尚不能排除 \(b_p n\) 的原严格像。

线性 CM 扭曲还有与层数无关、随 \(p\) 趋零的单值标记上界。原加法 Kummer 角色则满足另一条径向同余：对真实导子 \(P^a\) 的
\(w_h=p^{D_j/2+a}Z^{[P^a]}(\chi_h)\)，有 \(w_h-w_{h+1}\in p^{2(j-h)}\)；e=0 的具体双 smoothing 给 \(v_pw_h\ge\min(j-1,2(j-h+1))\)。**继续在同一原仿射角色上取得有效上界；线性角色的小估值不自动成为仿射角色的小估值。**[R1543](results/R1543-strict-adjoint-classes-over-the-division-field-of-one-fixed-rational-point.md)；[R1546](results/R1546-one-sided-ramification-and-integral-critical-values-in-the-ordinary-division-tower.md)。

### 真 Fourier 边界、平滑与实际辅助成本

完整两方向理想层表已经证明原 fourth-pole 情形的 étale slope \(-3n\)（\(n=1\) 为 \(-5\)），包括所有非单位和零输出。固定域低频测试也已给出真正代数逼近，而 R1547 的未平均 native 值等于五个 Hecke 因子在 \(w=0\) 的精确边界。其 \(1/\log N\) 宽谱平均只保留小乘积项并收敛到非零的同 \(\chi\) CM 分布；未平均值仍可能含大乘积 alias。

四个已推真代数参考保留每个有限层的原 residue \(1/d\)，在 \(d\gg N^3\) 时确给未平均非零复极限。整个固定域数的极限可识别为 \(\overline{\mathbf Q}^{\times}/\pi_{\mathbf R}^2\)。不过四个参考的新固定辅助位成本达 \(4(b+1)\log d\)，还可能有 \(v_\ell\varphi_\lambda\)；没有足够净高度不等式。**继续用真正有限的 CM/Fay trace 消去该成本并保原 source pole。** 把 \(1/d\) 设为零会丢原极；反分圆正性也不适用，因原角色在 \(-1\) 的奇偶相反。[R1547](results/R1547-the-native-fourier-boundary-and-the-common-cm-spectral-distribution.md)。

### 在原单点域中控制乘法 Kummer 像

R1548 的 projective Kummer 子模已保持全阶注入。原严格类也已经是全非循环仿射 translation 扩张的真正 norm，并能使原像在所有 \(\Sigma\) 处为 \(p^n\) 次方。剩余是 \(\Sigma\) 外的除子整倍；全局 norm 存在没有证明这一点。inflated Bockstein 障碍只余一位、下半线性塔的 decomposable 项全部消去；任意上层项还需处理。

新增原稿用**共轭首列**把原 \(M_n\) 映到 cyclotomic 中心，紧支 cup 只占两行，核在同一单点域 \(Y_n\) 的严格普通乘法 Kummer 群中单射，给自由秩至少 \(b_p-1\)，没有 \(e_p(R)\) 损失。ordinary 素数全裂于固定 \(K(E[2])\) 时，单侧伴随构造已在 degree \(p^n\) 的 \(Y_{\pi,n}\) 上保留 \(b_pn-\min(e_\pi(R),n)\)；共轭首列又在每一个 \(Y_{\pi,n}\)、\(Y_{\bar\pi,n}\) 本身给 \(b_p-1\) 个全 \(p^n\) 乘法方向。**当前须独立控制这些真实域的局部可开根单位与理想类的合并 Kummer 群。** 可用同一域的 p-ramified torsion/Leopoldt 信息；不得把大自由单位秩或基底 adjoint vanishing 当上界。[R1548](results/R1548-the-projective-kummer-classes-and-global-norms-on-the-affine-division-tower.md)；[共轭首列源稿](notes/2026-12-09-the-conjugate-first-column-and-two-local-unit-pairings-on-the-field-of-a-single-division-point.md)。


## R1548–R1551 的准确剩余任务

### 同一 norm 理想商的上界

普通侧已有一个来自真正 Robert 单位的范数理想 \(\mathfrak d_{R,n}\)，其全 \(\Gamma_n\) 轨准确生成完整 first-augmentation presentation 中的单位关系；惯性侧已有两个实际循环 norm 理想准确读取同一二维 CM cup。继续需约束这些**指定**商在无穷研究 \(p\) 上的大小。单位是全局 norm、伴随基底类群消失和单位格自由秩一，均不控制剩余的原 \(\omega\)-类群分量。

对同一个实际有限模 \(\mathfrak m=p^{n+1}\mathcal O_Y\)，已证
\[
 t_n(\mathrm{Cl}_{\mathfrak m})\ge1+[Y:K]+\max(b_p-1,0).
\]
若取得某层 \(t_n\le[Y:K]+1\)，则正偶数 \(b_p\) 被排除。实除点域的 Q 版本对 rank two 给门槛 \(t_n\ge1+r_2(J_n)+b_p\)，所以 \(t_n\le r_2(J_n)+2\) 同样足够。尚无这样的独立上界。不能将非正规 \(p^n\) 单点域当成基域的 Galois pro-p 子塔而直接套 p-rational 上升。

### 原两个 Hermite 角与固定 Cauchy 矩的联系

已证原平方矩准确读取 \(A(t)F_2(t)\) 在 \(Z=tB/A\) 坐标中的指定系数。\(F_2\) 是固定代数函数，已有六个真实旧标记 Eisenstein 项；\(A,tB\) 满足同一二阶方程。**Z 仍是周期比，不能当作代数坐标而直接套固定有限维 Frobenius 非零。**

原惯性首位已化为完整的
\[
 [t^{p+1}]F_2W A_*^{p+1}(K_*/t)^{-p-2}\pmod{p^2},
\]
其中两位 \(A_*,K_*\) 可由同一固定双边矩
\[
 b_j(\beta)=(-1/3-\beta)_j/(2/3)_j,\qquad b_j(0)=1/(1-3j)
\]
及其一阶导数的有限子式给出。Jacobi 大小为 \(m=\lfloor p/12\rfloor\)，所有所需参数变分余项真在 \(p^2\)。原 \(F_2\) 的高极和所取系数仍随 \(p\) 变化。需要一个对**此完整加权对象**的实际非零、秩亏或估值结果；固定三 cusp 对数的出现本身未给这一结果。

新读 Bachmann, arXiv:2612.09531 的具体有限矩阵法：在该文自己的 interval sums 上，\(2m\) 阶矩阵于 \(6m<p<24m\) 有 rank \(\le p/12+1\)，清分母后的真实 determinant 上下界是 \(13m^2\) 与 \(13.5m^2\)。此前一般 Hankel 估计未用过这个具体构造。继续检验原固定 Cauchy 子式是否能建立相应矩阵恒等式；不能直接引用其非-Wolstenholme 或非-Wieferich结论代替原 Sha 判据。

首位零时仍可回到完整 restricted interpolation \(N_p(0)\)。有限性只要求这个原端点非零，不要求它为单位；已证的全精度原判据继续保留。

### 普通两个系数的跨 p 同零问题

原首槽 \(\mu=0\) 已证明；原四参考在临界 tame 槽的确切赋值给 \(d_{\omega^{-1},p}<4\) 这个充分门。整 p-typical 参数已把此门化为
\[
 A_3\ne0\quad\hbox{或}\quad A_4\ne0,\qquad
 A_j=(jk)^{-1}[t^{jk-1}]g'(t)Z(t)^j,\quad Z=V^\circ-Ht^k\log Z.
\]
现在需证明原固定 \(g\) 的这两项在无穷 ordinary \(p\) 上至少一个非零，或直接证明原特征零 logarithmic moment 非零。只证明约化阶有限，仍未证明它小于四。

五个真正移动 jet 在 split-7 深层的原非平单边角色上有明确 Fp 线性独立界，首两行满足 \(U_1=G^p-HG\)。完整无权 sphere 在原坏条件下却全零。需要一个保持固定225因子和全部旧标记的比较式，才能把这些非平投影接回原门。不得互换完整迹与某个非平角色。

外部逆的分母素数必须随深度逃逸，且满足 \(m\ll_p1+v_p(\ell^{D_p}-1)\)。这里固定的是研究 \(p\)，逃逸的是其他 \(\ell\)。外部素数的原 \(p\)-除点读数非零并不自动成为该 \(\ell\) 自身的通常主部证书。

### 固定 rank-zero 扭曲的严格二层

令 \(F=\mathbf Q(\sqrt{-2})\)、\(E'=E_{-1800}\)。反圆周首列给原 \(b_p\) 个自由方向到 degree \(p^n\) 实子域 \(J_n\) 上的 strict \(E'[p^n]\) 群，并有全塔精确二层等式。剩下的真实上界位于
\[
 \mathrm{Hom}_{\mathbf F_p[C]}
  \big(\mathrm{Cl}^{\Sigma}(F_1\mathbf Q(E[p]))/p,\ E[p]\big)
\]
之反射负部、\((\gamma-1)^2\) 核。其维数若在无穷研究 \(p\) 上至多一，则通常余秩为零。标量 p-rational 性仅管这个 tame cover 的平凡角色；fixed-p 的 \(\mu=0\)、cotorsion 或层间增长公式也未控制此指定二层的跨 \(p\) 上界。

完整证明见 [R1548](results/R1548-the-projective-kummer-classes-and-global-norms-on-the-affine-division-tower.md)、[R1549](results/R1549-the-explicit-degree-fourteen-input-for-the-full-inert-primary-criterion.md)、[R1550](results/R1550-the-primitive-inverse-and-the-two-ordinary-coefficients-of-the-original-function.md)、[R1551](results/R1551-the-fixed-rank-zero-twist-in-the-anticyclotomic-ring-class-tower.md)。最新两个源稿及其 formal 登记见 open 和 log。
