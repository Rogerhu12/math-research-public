# 原曲线通常主部的无穷素数问题

设 $D:y^2=x^3-648,\ D':y^2=x^3-200,\ C:y^2=x^3+225$。三条曲线的有理秩均为二。目标是证明一条固定曲线对无穷多个不同素数 $p$ 有整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。固定有限族中每次至少一条通过检验也足够。目前已证 $D$ 在 $5,7,11,13$ 处、$D'$ 在 $7,11,13$ 处满足通常有限性；另有 $C$ 在 $89$ 处的整个通常主部为零；这些仍只是有限个研究素数。[小素数证明](results/R1387-a-four-zero-bound-for-the-full-cubic-packet-and-the-usual-primary-groups-at-five-and-seven.md)

完整历史已保存于 [截至R1533的原问题页](open-through-r1533-20261209.md)。下列只列当前原构造与其尚缺的横向输入；历史中的未决命题均保留。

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


## R1543–R1548 的当前推进入口

### 原 Artin 值的真实整估计

R1543 现已在同一固定点的仿射除点塔上定义真正的有理正 Artin 商
\(A_n(s)=L_{Y_n}(\bar\psi^2,s)/(L_K(\bar\psi^2,s)\prod_{j\le n}L_{V_j}(\bar\psi^2,s))\)，其临界值满足 \(A_n(1)=p^{2c_m}A_n(2)\)。完整虚拟判别式、原 old Euler、实际加法 Kummer 角色及原点 resolvent 都已支付。两份补证分别给原有理商的分母和分子界；R1546 的未拆分整 norm 张量给 \(v_p Z_{Y_n}\ge-d_{Y_n}/2\)、\(v_p Z_{V_n}\ge-d_{V_n}/2-2n\)，没有除 \(d!\) 或倒置全部判别式。其余增长项仍随域度变大，未给严格像所需上界。

单个线性反分圆 torsion resolvent 已有与深度无关的标记上界 \(\log(C\log(2p))/\log p\)；这不是原仿射分子。对原仿射 Kummer 角色则另在完整整加法群环内得相邻径向值的 \(p^{2(j-h)}\) 同余，包含真实 p 导子和 e=0 双 smoothing。继续将这两种实际信息接到同一严格像，不能互换角色。[R1543](results/R1543-strict-adjoint-classes-over-the-division-field-of-one-fixed-rational-point.md)；[R1546](results/R1546-one-sided-ramification-and-integral-critical-values-in-the-ordinary-division-tower.md)。

### 同一个固定 unary 截面的两种原期间

R1545 的普通侧已给两个真正整 unary 测度及完整七分支单位参考。原通常主部无限恰为首槽 logarithmic moment 为零；固定 reduced frame 的导数 \(u_k\) 给它所有原角矩。普通坏素数迫每个正 \(k\equiv0\pmod{p-1}\) 有 \(v_p(u_k)\ge2(1+v_p k)\)。邻近非原角的曲率递推非零不能代替这个条件。

惰性侧已完成全层闭合。用同一 \(u_k\) 构造的整 restricted interpolation \(N_p(X)\) 满足
\[
 J_p^{\mathrm{in}}=-2N_p(0)/b,\qquad
 \min(2m,\operatorname{cont}_p\mathcal H_m)
       =\min(2m,m+v_p J_p^{\mathrm{in}}).
\]
这里 \(J_p^{\mathrm{in}}\) 是原 signed 期间，保留原七 cutoff；\(N_p(0)\ne0\) 当且仅当整个通常主部有限。证明无条件在不变 formal line 上反演 \(T-1\)，再用真实稳定子相位消去所有非零 torsion 的轨均值，只剩 origin 项。当前直接问题是证明此固定截面的端点期间对无穷 inert \(p\) 非零，或普通 logarithmic moment 对无穷 ordinary \(p\) 非零。[R1545](results/R1545-the-full-seven-adic-ordinary-theta-family-and-its-two-exact-annuli.md)。

### 原 Fourier 表的未平均值与真正平滑参考

R1544 已将全部旧因子原样放入同一完整理想层表，允许两个普通方向同时存在及任意辅助理想。第四极条件成立时，任意 connected 深度下，对另一方向深度 \(n\ge2\) 的所有输出都有准确下界 \(-3n\)，首层为 \(-5\)。低加性频率的统一对数界和固定域 Kronecker 测试亦已构造，不能由平均界指定某个频率非零。

R1547 把原始 \(w=0\) 系数写成准确的五个 Hecke 因子边界值。宽度 \(1/\log N\) 的谱平均在完整共尾层上收敛到非零且同原 \(\chi\) 的 CM 分布；原单位平均会迫五个频率具有相等的每个局部赋值，故这个谱不是此前径向不等赋值和。纯反分圆角色在 \(-1\) 为偶，而原四槽要求奇，不能据此套正四次矩。

已经推送的后续真代数参考证明保持每个有限参考的原 simple pole，给真正未作谱平均的非零复极限，并将整份代数读数降到固定数域；其极限是非零代数数乘 \(\pi_{\mathbf R}^{-2}\)。新增辅助分母仍须逐项支付，现有成本尚不足以强迫 study-prime 单位。继续以完整 Fay/CM trace 压分母并保留原极，不可把平滑极限本身当作原判据的非零证书。[R1547](results/R1547-the-native-fourier-boundary-and-the-common-cm-spectral-distribution.md)；[真代数参考源稿](notes/2026-12-09-four-algebraic-references-preserving-the-native-ordinary-pole-and-a-nonzero-unaveraged-complex-limit.md)。

### 单除点域中的真正乘法 Kummer 与 norm 障碍

R1548 已将原严格像整地放入 projective compositum 上的 \(\theta^{-1}\) Kummer 子模，保留全部 \(p^n\) 层。对原严格输入在完整仿射 translation 扩张上，标量反演使全非循环 Hasse norm 和 weak-approximation 障碍都成为偶部，故每个奇 Kummer 类有实际全局 norm 代表，原像还可在 \(\Sigma\) 全为 \(p^n\) 次方。尚缺的是其余素位原像除子为 \(p^n\) 整倍。

已推的 inflation 补证把全部 Bockstein 障碍压为至多一位，并消去下半线性塔降下来的全部 decomposable mixed tests。继续处理真正新 mixed 项。另普通侧在固定正密度集合 \(p\) 全裂于 \(K(E[2])\) 上，已经证明同一 \(R\) 的单侧 \(Y_{\pi,n}\) 仅 degree \(p^n\)，而原严格伴随像仍至少 \(b_pn-\min(e_\pi(R),n)\)；它与 R1546 的 \(v_\pi Z_Y\ge0\) 使用完全同一域。**仍须独立上界，基底伴随消失与全局 norm 存在都未排除新域中的严格像。**[R1548](results/R1548-the-projective-kummer-classes-and-global-norms-on-the-affine-division-tower.md)；[单侧普通源稿](notes/2026-12-09-the-strict-adjoint-image-on-the-one-sided-ordinary-division-tower.md)。


## R1548–R1551：当前可直接接续的精确对象

**原主目标仍未完成。** 下列入口都保持同一固定曲线及整个通常主部，尚需对无穷研究素数的独立非零或上界。

### 一个真实 norm 理想和一个有限射线类群

R1548 在普通单侧塔上选定同一真正 Robert 函数的规范相容单位 \(u_n\)。它在 \(\omega^2\) 分量生成整个 \(\mathbf Z_p[\Gamma_n]\) 单位格。解实际循环 norm 方程 \(N\gamma=u_n\)、\((\gamma)=B^{1-\sigma}\)，则 \(\mathfrak d_{R,n}=NB\) 的 Artin 评价准确读取原 cup 行，且完整 augmentation 商是
\[
 e_{\omega^2}(IA_{X_n}/I^2A_{X_n})
 \simeq\big(e_\omega(NA_{X_n}/p^nA_{V_n})/
       (\mathbf Z/p^n)[\Gamma_n]e_\omega[\mathfrak d_{R,n}]\big)\otimes\alpha_n .
\]
惯性位用两个实际循环子域分别构造两个 norm 理想，再按原 CM 基组合；没有使用非循环 Hasse norm 断言。真正余项已落在这些具体理想所生的商中。

另令 \(t_n(B)\) 为有限 \(p\)-群 \(B\) 中阶至少 \(p^n\) 的循环因子数。在原单点域 \(Y\) 中，潜在 \(b_p>0\) 强迫
\[
 t_n(\mathrm{Cl}_{p^{n+1}\mathcal O_Y})\ge
 1+[Y:K]+\max(b_p-1,0).
\]
这是一个实际有限模，不需先取无限射线类群极限。其超额准确为 Leopoldt 缺陷加最大 \(p\)-分歧阿贝尔群的 torsion 长因子数。Q 上的有理 Weil 首列又给实除点域 \(J_n=\mathbf Q(R_n)\) 的门槛 \(1+r_2(J_n)+r-2+b_p\)。**仍缺这些同一域上的独立上界。**[完整证明与全部补证](results/R1548-the-projective-kummer-classes-and-global-norms-on-the-affine-division-tower.md)

### 原惯性平方期间的固定代数截面及两位周期

R1549 的 Mehler 恒等式保留两个各为 \(n\) 的独立 Hermite 阶：
\[
 u_n^2=35^2\,6!\,(-540)^{n-6}n!\,[Z^n](A(t)F_2(t)),\qquad
 Z=tB/A,\quad (4t^3+27)A''+12t^2A'+7tA/4=0.
\]
\(F_2\in t^6\mathbf Q[[t^3]]\) 是固定代数函数。它已由原648旧标记与指定Vélu三同源的六个 Eisenstein 读数显式构成；旧3分量由90δ原像运输。准确首项为 \(F_2=t^6-29t^9/162+\cdots\)。

对惯性 \(p\)，四个真实 Hasse 系数给整 \(J\equiv A\)、\(K/t\equiv B\pmod{p^2}\)，原首联合位是
\[
 \operatorname{Res}_0 F_2 W\,J^{p+1}K^{-p-2}\,dt \pmod{p^2}.
\]
它除以 \(p\) 后若非零模 \(p\)，即给原通常有限性。最新补证把两位周期完整化为 degree \(d<p/4\) 的 Jacobi 多项式、固定三 cusp 的两条对数与一条迭代积分；全部多项式及参数变分由固定 Cauchy 矩 \(1/(3i+3j+4)\) 和其一阶对数矩的子式读取，\(m=\lfloor p/12\rfloor\)。**原 \(F_2\) 加权后的高极仍须处理；无移动对数不等于这些高极消失。**[R1549](results/R1549-the-explicit-degree-fourteen-input-for-the-full-inert-primary-criterion.md)；[Jacobi与固定矩源稿](notes/2026-12-09-a-jacobi-polynomial-and-fixed-cauchy-moments-for-both-periods-of-the-joint-hermite-test-through-two-digits.md)

### 原普通首槽的两个可直接读取的系数

R1550 证明原首槽每个兼容 tame 分支的 \(\mu=0\)，且每个固定外部好素数在足够深本原层均为单位；任何移动外部分母素数必须满足 \(m\ll_p1+v_p(\ell^{D_p}-1)\)。四个原参考的极赋值精确相加为 \(-4/\varphi(p^{m-1})\)，故原首槽约化阶 \(d_{\omega^{-1},p}<4\) 足够推出通常有限。

最新补证在同一固定函数 \(G=g(w^6)\) 上去掉 Igusa 周期。令 \(k=(p-1)/6\)、\(H=[t^k](1+225t)^{-1/2}\)，删去 Abel 对数的唯一 \(p\)-分母项后取 \(V^\circ\)，递推 \(Z=V^\circ-Ht^k\log Z\)。则
\[
 A_j=(jk)^{-1}[t^{jk-1}]g'(t)Z^j,\quad 1\le j\le4.
\]
前两项为零；后两项任一非零给原有限性。原648标记完整保留。split-7 深层的五条移动系数有明确线性独立证明，但完整无权 sphere 在原坏条件下全零，**尚不能将单边非平角色 donor 换成固定225的原因子。**[R1550](results/R1550-the-primitive-inverse-and-the-two-ordinary-coefficients-of-the-original-function.md)；[两个普通系数源稿](notes/2026-12-09-two-ordinary-characteristic-p-coefficients-of-the-original-marked-rational-function-and-the-primitive-inverse.md)

### 固定秩零扭曲的经典反圆周塔

R1551 使用固定 \(F=\mathbf Q(\sqrt{-2})\) 及已证 rank zero 的 \(E'=E_{-1800}\)。其反圆周 \(p^n\) 层的实反射子域 \(J_n\) 有真正注入
\[
 (\mathbf Z/p^n)^{b_p}\hookrightarrow\mathrm{Sel}_{\rm str}(J_n,E'[p^n]).
\]
全塔的 \((\gamma-1)^2\)-torsion 负部恰等于原紧支 cup 核，正部恰原 strict 群；第一层已经定位到 \(F_1\mathbf Q(E[p])\) 的实际类群之 \(E[p]\) 同型商。F 及其 p 塔的标量 p-rational 性只管平凡残余角色，尚未控制这个指定非平分量。继续求这里的真正上界，或其与原 Robert norm 理想的关系。[R1551](results/R1551-the-fixed-rank-zero-twist-in-the-anticyclotomic-ring-class-tower.md)
