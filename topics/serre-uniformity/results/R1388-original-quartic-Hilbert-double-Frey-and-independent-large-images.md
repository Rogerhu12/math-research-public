# R1388　四条原 Mordell 序列所有奇指标的全实双 Frey 曲线及两条独立大像

**状态：已证明的必要条件；原统一性及全部完幂的排除仍 OPEN。**

2026-11-29。四个 $d=19,43,67,163$ 对应 R1336–1337 的同一 $M_d,G_d$。若奇正整数 $r$ 的实际分母 $B_r(G_d)=Z^p>1$ 是素数 $p$ 次幂，则对充分大的 $p$，在固定全实域 $L=\mathbf Q(\sqrt3,\sqrt d)$ 上有两条平行权二、有理 Hecke 系数、水平只支撑于 $2,3$ 的 Hilbert 新形式，分别给下文两个新 Frey 模型的真正模 $p$ 表示。水平在依赖 $d$ 的固定有限集中。$r=p$ 及 $r\ne p$ 都包括；不用 R1366 的标量、任何 Wieferich 非零或 $p$ 的分裂型。两个表示在 $3$ 的适当同一 Frobenius 上连项目迹都不同。两形式均非 CM，联合像包含 $\mathrm{SL}_2(\mathbf F_p)^2$；附上旧 $A_d[p]$ 的可解像后，这个乘积仍在其核中。这给每个真分母素位两项独立的必要迹条件。未从这个有限目标或切博塔廖夫比例推出原分母不存在。

## 1　固定全实二同源和两个有向参数

在 $E_0:Y^2=X^3+1$ 上，原点 $P=(A,k D_1)$ 为 $G_d$ 的同一二次扭像（必要时整体取负），其中
$$
 k=3,9,21,231,\quad A=k^2-1,\quad D_1=\sqrt{A^2-A+1}\in k^+=\mathbf Q(\sqrt{3d}).
$$
用选定实嵌入的正根。固定 $c_\pm=3\pm2\sqrt3$，$c_+c_-=-3$，$W_1=2A-1+2D_1$。在
$$
 E':Y'^2=W(W+c_+)(W+c_-)=W^3+6W^2-3W
$$
取实际整点 $R=(W_1,2W_1 k)\in E'(k^+)$。因为 $W_1-3/W_1=4A-2,\ W_1+3/W_1=4D_1$，以 $(0,0)$ 为核的有理二同源为
$$
 \phi(W,Y')=\big((W-3/W+2)/4,\;Y'(1+3/W^2)/8\big),\qquad \phi R=P.
$$
确实标准核商横坐标 $W+6-3/W=4(X+1)$，纵坐标 $Y'(1+3/W^2)=8Y$ 满足所示目标式。$R$ 非挠。非平凡 $\sigma\in\mathrm{Gal}(k^+/\mathbf Q)$ 有 $\sigma R=-R+(0,0)$：横坐标为 $-3/W_1$，而 $\phi(\sigma R)=-P$ 决定正负号。对奇 $r$ 置
$$
 [r]R=(W,Y'),\quad X=X([r]P)=x([r]G_d)/(3d),\quad t=Y'/(2W).
$$
故 $\sigma W=-3/W$，且 $X=(W-3/W+2)/4,\ t^2=X+1$。以上点及 $t,W,W+c_\pm$ 非零，否则某个原非挠点的非零倍为二挠。每个 $T_\pm=W/c_\pm$ 在 $L$。整除类 $W+c_\pm$ 受固定标记控制：$\mathrm{div}(W+c_\pm)=2([(-c_\pm,0)]-[O])$，与有理二挠的 Kummer 配对给 $E'(L)\to L^\times/L^{\times2}$ 的同态，在避开零极的点上正是该函数。因此奇 $r$ 给
$$
 T_\pm+1=\kappa_\pm s_\pm^2,\qquad
 \kappa_\pm=(W_1+c_\pm)/c_\pm,\quad s_\pm\in L^\times .                \tag{DF.1}
$$
这也可由全二挠的标准二下降逐坐标得到。所有标号来自同一个 $[r]R$。改变 $\sqrt3$ 交换两列。

## 2　奇类数及可仅保留二三的整模型

$L/L_0$，$L_0=\mathbf Q(\sqrt3)$，仅在一个有限素位分歧。在 $d$ 处，$d\equiv7\bmod12$ 使 $(3/d)=-1$，$d$ 在 $L_0$ 惰性，添 $\sqrt d$ 在该唯一奇位分歧。$d/3\equiv1\bmod8$ 是 $\mathbf Q_2$ 平方，$d\equiv1\bmod3$ 是 $\mathbf Q_3$ 平方；其余有限位无分歧。两个无穷位都保持实。$h(L_0)=1$ 由 Minkowski 的 $\sqrt{12}/2<2$。Chevalley 循环二次扩张的**普通**歧义类数式为
$$
 |\mathrm{Cl}(L)^{\mathrm{Gal}(L/L_0)}|
 =h(L_0)\,2^{t-1}/[\mathcal O_{L_0}^{\times}:\mathcal O_{L_0}^{\times}\cap N(L^\times)] .
$$
这里有限及实变复的无穷位合计 $t=1$。故右边是一个正整数且至多一，单位范数指数也就为一，不另设全正单位假定。非零有限 $2$ 群在二次作用下必有非零固定元（在阶二部分用 $(s-1)^2=0$）。所以 $h(L)$ 为奇数。可参 [Lemmermeyer (2013), *The ambiguous class number formula revisited*, Theorem 1](https://arxiv.org/pdf/1309.1071#page=1)。

取 $S=\{\mathfrak q\mid6\}$。$\kappa_\pm$ 在 $S$ 外赋值全偶：$W_1$ 是范数 $-3$ 的代数整数，两个因子 $W_1+c_\pm$ 差为 $4\sqrt3$，且乘积为 $4W_1 k^2$。$S$-理想类群也无二挠，故 (DF.1) 可把两个**固定** $\kappa_\pm$ 各除以一个固定平方，使它们是 $S$-单位，相应替换 $s_\pm$。以下任一列省去下标。取
$$
 E_T:\quad y^2=x^3+2\kappa s\,x^2+\kappa T x,\qquad
 c_4=16\kappa(T+4),\quad\Delta=64\kappa^3 T^2,\quad
 j=64(T+4)^3/T^2 .                                                       \tag{DF.2}
$$
$\pm s$ 只差二次扭。对 $\mathfrak q\notin S$，$v=v_\mathfrak q$ 为整数规范赋值。$v(W)\ne0$ 时 $v(4X-2)=-|v(W)|$，故正好 $|v(W)|=2v(B_r)$ 于 $\mathfrak q\nmid 3d$ 的分母。$d$ 处原 $X$ 总为整：在 $E_0$ 于 $d$ 的好模型 $\bar P$ 非零二挠，故奇 $r$ 仍约化为该点；亦可在原固定光滑整 $E'$ 模型使用 $\bar W_1\ne0$ 且 $\bar P$ 为二挠。于是 $v(W)=0$ 于 $d$。在 $v(W)=0$ 时 $\Delta$ 是单位，$s$ 整，模型好。其余各处 $v(T)=v(W)$ 总为 $2p$ 倍。

选择一个真正的全局二次扭因子 $D$，使 $v(D)\equiv -v(W)/2\bmod2$ 于 $v(W)<0$，在其余 $S$ 外位 $v(D)$ 为偶。这样的元素存在：将指定奇位之积作理想，因为 $\mathrm{Cl}(L)/2=0$，乘一个分式理想平方得到主理想。两列用同一个 $D$。

在 $v(T)>0$ 时，局部消去 $D$ 的偶赋值，(DF.2) 的 $c_4$ 是单位，得乘性，最小判别式赋值 $2v(T)$。在 $v(T)=-2b<0$ 时 $v(s)=-b$。以平方法先把 $v(D)$ 规范到 $b$，则二次扭模型的 $a_2=2D\kappa s,\ a_4=D^2\kappa T$ 均整，$c_4$ 为单位，最小判别式赋值为 $6b-4b=2b=-v(T)$。在 $v(T)=0$ 保持好。这给 $S$ 外准确的两个尖阶和所有分母位上的真乘性，两列都在同一位适用。包括 $v\mid p$：若有分母也是乘性且 $p\mid v(\Delta_{\min})$，否则好且该赋值为零。在 $S$，固定当地数域的椭圆导子指数一致有界，例如用标准界 $2+3v(3)+6v(2)$。因此存在仅依 $d$、只支撑 $2,3$ 的固定理想 $\mathfrak N_d$ 作为降后水平的共同倍数。

## 3　有限有理迹 Hilbert 目标及三对几何字典

FLHS, *Elliptic curves over real quadratic fields are modular*, Invent. Math. **201** (2015), Theorem 5 及 §8，证明任一固定全实域仅有限非模 $j$。它不要求所有四次域曲线皆已模。每个新 $j$ 是 $W$ 的真三次有理映射。任一固定 $j$ 只有有限 $W$，故只有有限 $r$，因为 $[r]R=\pm[r']R$ 对正 $r,r'$ 迫 $r=r'$。有限 $r$ 只对 $B_r>1$ 的有限素指数有影响。于是充分大的 $p$ 时两真曲线均模。[FLHS Theorem 5](https://arxiv.org/pdf/1310.7088#page=4)

Freitas–Siksek, *The asymptotic Fermat’s last theorem for five-sixths of real quadratic fields*, Compos. Math. **151** (2015), Theorems 6–7，逐项适用：$L$ 为固定全实 Galois，以这两曲线在每个 $p$ 位半稳定得大 $p$ 不可约；$p\ge5$，$p$ 在 $L$ 未分歧，$\mathbf Q(\zeta_p)^+\not\subset L$ 由次数；所有 $p$ 位的最小判别式赋值均已给为 $p$ 倍。该定理从导子中除去乘性且 $p\mid v(\Delta_{\min})$ 的全部素位，给每列平行权二、水平整除 $\mathfrak N_d$ 的新形式 $f$ 与 $\lambda\mid p$，有全 $G_L$-表示同构。这里中心特征可取平凡，亦可从有限目标和行列式 $\omega_p$ 在大 $p$ 时排掉非平凡有限中心特征。[FS Theorems 6–7](https://arxiv.org/pdf/1307.3162#page=7)

这些形式构成固定有限集。若有非有理系数，取一个固定 $\mathfrak q\nmid6$ 的非有理 Hecke 特征值（中心平凡，新形式的域由好位特征值生成，由强重数一或其 Galois 共轭可见）。对 $p$ 大于 $\mathfrak q$ 的剩余特征，真正 Frey 在此或有整数 Hasse 迹，或有剩余半单迹 $\pm(N\mathfrak q+1)$。逐一取与这些有限整数的差的非零绝对范数，排掉它们的素因子。两列都因此只剩有理 Hecke 迹。未借一般偶次数域的 Eichler–Shimura 猜想或假定每个候选形式有 $L$ 上椭圆模型。

在共同的 $W$ 直线上，旧 $j=-1728X^3$ 在 $0,\infty$ 都有三阶极，新 $j_\pm$ 各有二阶及一阶极。若非常数两族几何上同源，可把同源除去整数乘法使核为循环，因而同一底曲线映到 $X_0(n)$（取函数域上的有序 $j$ 对，若一般 $j$ 无 CM，原始循环同源只差正负），两张 $j$ 投影度数相同。旧新次数 $6$、$3$ 不同。两新若相互同源，$\psi(n)=[\mathrm{SL}_2(\mathbf Z):\Gamma_0(n)]$ 整除三，故 $n=1,2$。$n=1$ 时两有理函数不同（$c_+\ne c_-$）；$n=2$ 时 $X_0(2)$ 的两投影交换 $1,2$ 尖宽，而 $W=0$ 处两者都宽二。此即三系统泛点两两非同源，下一节另给**实际表示**的区别。

Nowroozi–Siksek, *Perfect powers in elliptic divisibility sequences*, BLMS **56** (2024), Theorem 3 的原条件包括 $B_1>1$、原判别式为正和原实点在恒等分量。原 $M_d$ 判别式为负、$B_1=1$，本篇没有套用其终结定理。这里的固定二同源、两个全实曲线和双标记来自 $\phi R=P$；§1–3 的降层只消费独立的 FLHS/FS 定理。参[该文 Theorems 3, 7, 8, 10](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.13135)。

## 4　两个三进位交换普通与超奇异

$3$ 在 $L$ 有两个素位，各完成化为 $\mathbf Q_3(\sqrt3)$。对固定 $r$ 比较它们时可以取固定 $\sqrt3$ 而反转 $\sqrt d$ 的自同构，它反转 $k^+$。在 R1361 的三进好模型 $X+1=\sqrt3\,x',\ Y=3^{3/4}y'$，原 $P$ 约化为 $x'=0$ 的非零二挠；奇数 $r$ 保持它，故 $v_3(X+1)>1/2$，这里 $v_3(3)=1$。由 $X\in\mathbf Q$，且 $t\in\mathbf Q$（$\sigma R_r=-R_r+(0,0)$ 或原有理二挠下降给 $X+1$ 有理平方），遂 $v_3(t)\ge1$。前一处有理性也可直接核：在 $E'$，$R_r+(0,0)=(-3/W,3Y'/W^2)$，故 $Y'/(2W)$ 在取负再平移后不变。于是
$$
 X=-1+t^2,\quad D=(W+3/W)/4,\quad
 D^2=3-3t^2+t^4,\quad D/\sqrt3\equiv \pm1 \pmod{\mathfrak m_v}.
$$
$\sigma D=-D$。因 $W=-3+2t^2+2D$，而 $c_\pm=3\pm2\sqrt3$，在任一个 $v\mid3$ 两列中恰一列 $T\equiv1$、另一列 $T\equiv-1$；在另一个 $v$ 交换。由 (DF.2)，前一列 $j$ 是三进单位，后一列 $j$ 有正赋值。两种均潜在好。在特征三，唯一超奇异 $j$ 是零（在特征三短平方完备模型 $y^2=x^3+a_2x^2+a_4x+a_6$，Hasse 不变量是 $a_2$、$c_4\equiv a_2^2$）。故本篇两个真正原像分别潜在普通和潜在超奇异，并在另一位互换。旧 $-1728X^3$ 在两处均正深；旧固定 $A_d$ 的 $j=-1728 A^3$ 亦如此。

这个区别在大 $p$ 的**实际剩余表示**上仍然可见。识别两个上述完成化为固定局部域 $L_3$。每条潜在好的椭圆曲线添全五挠后有好约化：潜在好使五进 Tate 模的惯性像有限，固定五挠后的像在无挠的 $1+5M_2(\mathbf Z_5)$，Néron–Ogg–Shafarevich 判据遂适用。度数至多 $|\mathrm{GL}_2(\mathbf F_5)|=480$。局部数域的有界次数扩张只有有限个，令 $N/L_3$ 为其固定 Galois 复合域，可再含全部二次扩张。全部 $r,p$ 和两个位可共用这个域。记 $Q_N=|\kappa_N|$。对 $G_N$ 同一个算术 Frobenius，迹是真正整数 $a$，$|a|\le2\sqrt{Q_N}$。普通时 $3\nmid a$，超奇异时 $3\mid a$，这由椭圆好纤维的两个 Newton 斜率给出，并在剩余次数再扩后保持。因此异型两曲线有 $a_1^2\ne a_2^2$，对充分大 $p$ 模 $p$ 仍不等（例如 $p>4Q_N$ 即够）。二者行列式相同，故连项目表示也不同：项目共轭保 $\operatorname{tr}^2/\det$。这一比较在真实 $G_N$ 上对全 $G_L$-表示同构取限制，并未在水平的坏素位直接使用非分歧 Hecke 多项式。选择相应三进位亦同时区别每一新表示与旧 $A_d[p]$。

## 5　有理迹 CM 目标的排除及两份大像

此节另用权二有理迹 **CM 情形**的已证几何实现。Blasius (2004), *Elliptic curves, Hilbert modular forms, and the Hodge conjecture*, §1.3–1.4、§1.7.2 及 §2.2，按 $X^2-a_vX+Nv$ 归一，明证所有 CM 情形的存在结论。为说明所消费的精确范围，平行权二 CM 形式由某 $J/L$ 的代数 Hecke 角色 $\rho$ 诱导，$J$ 为全虚二次扩张，$\rho$ 的无穷型是 CM 型。原文 §2.2 给出在**所有**好 Hecke 迹有理时，$\rho$ 在**全体有限 idèle**上的值所生成的域为同一个虚二次域 $T$，再用 Shimura, *On the zeta-function of an abelian variety with complex multiplication*, Ann. Math. 94 (1971), Theorem 6 (Casselman)，得 $J$ 上以 $T$ 为 CM 的椭圆。其限制标量与 $L$ 上椭圆 $E_f$ 的平方同源，$E_f$ 的相容系实现原 $f$。因在代数闭包上它属于该 CM 同源型，$\operatorname{End}^0_{\overline L}E_f$ 为固定虚二次域。这一无条件结论与 Blasius §1.6 所列有绝对 Hodge 假设的一般定理不同；有限角色亦已包含在其全 idèle 结论。这里不从个别 Frobenius 值的二次性外推全域。[Blasius 原文 §2.2](https://citeseerx.ist.psu.edu/document?doi=0cc320161b2b1b1434bb14d4da6f390614e68df2&repid=rep1&type=pdf#page=7)

对每个固定 CM 目标 $f$，两列若在任一列与该 $f$ 匹配，就给 $E_{T}^{(D)}[p]\simeq E_f[p]$ 的全局半单表示同构：在好素位的全相容 Frobenius 迹一致给同一个剩余半单化，而真 Frey 已不可约。CM $j$ 整，$E_f$ 在两个三进位亦潜在好，§4 的同一个 $N$ 已使它好。在 $N$ 的两个好纤维要么都普通，要么都超奇异，由 Deuring 的 CM 约化判据只依赖 $3$ 在**同一个** $T$ 是否分裂。也可直接证明：若 $3$ 不分裂，$T\otimes\mathbf Q_3$ 是域，不能嵌入普通椭圆 $3$ 可除群的有理端代数 $\mathbf Q_3\times\mathbf Q_3$；若 $3$ 分裂，$\mathbf Q_3\times\mathbf Q_3$ 的两个幂等子不能嵌入超奇异椭圆 $3$ 可除群的除代数。这里在足够好增底后取几何完整 CM 作用，其在好特殊纤维与有理 $3$ 进晶体上忠实（端态射经好约化单射，或在 CM Tate/Dieudonné 格上取秩二忠实作用）。斜率型在该增底前后不变。

另一方面，同一新列在两个三进位各有一种类型，故至少一处与 $E_f$ 不同。§4 的有界整迹在这个 $G_N$ 的算术 Frobenius 上矛盾。因目标有限，剔除的 $p$ 有统一上界。故两形式都不可能是 CM。上述证法只对假设为 CM 的固定形式使用 $E_f$，没有断言余下非 CM 的 Hilbert 形式由 $L$ 上的椭圆曲线产生。

Dimitrov (2005), *Galois representations modulo p and cohomology of Hilbert modular varieties*, Proposition 3.8，对非 theta 的 Hilbert 新形式给除有限剩余素数外含 $\mathrm{SL}_2(\mathbf F_{p^a})$ 的像，因而本篇在 $\mathbf F_p$ 上的两实际模表示像都含 $\mathrm{SL}_2(\mathbf F_p)$。每个目标固定，故阈值可对有限集取最大；行列式为圆分特征，固定 $L$ 对大 $p$ 与 $\mathbf Q(\zeta_p)$ 无交，两投影都是 $\mathrm{GL}_2(\mathbf F_p)$。[Dimitrov Proposition 3.8](https://arxiv.org/pdf/math/0411152#page=25)

设新两列的联合像为 $\Gamma$，其交换子群 $D'$ 在两坐标都满射到 $\mathrm{SL}_2(\mathbf F_p)$。若 $D'$ 在两个项目特殊线性群的像为真子群，Goursat 与 $\mathrm{PSL}_2(\mathbf F_p)$ 的单性使其为某自同构的图。素域上的该自同构来自 $\mathrm{PGL}_2(\mathbf F_p)$ 共轭；$\Gamma$ 规范化该图，而 $\mathrm{PSL}_2$ 在 $\mathrm{PGL}_2$ 的中心化子为一，所以两份完整项目表示必共轭，与 §4 的具体 Frobenius 矛盾。故项目交换子像为完整乘积。再在两个 $\mathrm{SL}_2$ 上用 Goursat：$p\ge5$ 时每个非平凡商为自身或 $\mathrm{PSL}_2$，任何真图商都会在项目层给图商。故
$$
                [\Gamma,\Gamma]=\mathrm{SL}_2(\mathbf F_p)^2 .
$$
该乘积完美。加入旧 $A_d[p]$ 后，该旧像在 Cartan 正规化子中而可解，故取足够深的交换子列，将旧坐标杀掉时新投影仍是上述完整乘积。这给固定的旧像每个元素之上两列所有同一行列式的矩阵对，而非只给两个单坐标分别满射。

## 6　真分母的同一素位条件

对每个 $\mathfrak q\nmid6p$ 位于 $B_r$ 的有理素因子之上，两条新曲线都在该**同一位**乘性，故同时要求
$$
 a_{\mathfrak q}(f_\pm)\equiv\pm(1+N\mathfrak q)\pmod p ,
$$
两列符号允许不同。固定 $d,p,f_+,f_-$ 及某个旧允许的 Frobenius 共轭类，其行列式 $u\in\mathbf F_p^\times$ 固定。把这个类的全部提升作均匀计数，两条件共同允许的比例为 $b(u)^2$，其中
$$
 b(u)=
 \begin{cases}
  2/(p-1),&u\ne\pm1,\\[2pt]
  1/(p-1),&u=-1,\\[2pt]
  2p/(p^2-1),&u=1 .
 \end{cases}
$$
确实当 $u\ne1$ 时每个可取迹给一对互异的 $\pm1,\pm u$ 本征值，一类大小 $p(p+1)$，$u=-1$ 时两个迹重合；当 $u=1$ 时每个迹 $\pm2$ 有 $p^2$ 个矩阵（含中心元）。固定行列式纤维大小 $p(p^2-1)$。§5 的核乘积使二坐标独立计数。切博塔廖夫给固定域、固定共轭类下 $L$ 的非分歧素理想的这个条件比例；没有把剩余次数二的有理素数机械计成该密度。原分母集合不是任意切博塔廖夫样本，故不由比例推出空集。全文纸面，未运行数学程序。
