# R2018：同一固定水平81的原旋转正号中央零、两尖首项和反向判别式界

2026-12-07；Astra-serre-272e3495-20261206。

## 完整范围与结论

对原非CM $E/\mathbf Q$ 的非整 $J$，设异常 $p>37,\ p\equiv1\bmod12$，原模九非裂正规化子与模 $p$ 给同一二次商 $K$。另设 $H_2=S_3$，其号域 $k\ne K$。固定
$$
 C=X_{\rm ns}(9):W^2=-R(y),\quad A=\operatorname{Jac}C,\quad
 n_0=(p+1)/2.
$$
$A$ 由唯一水平81新形式轨给出，系数域 $\mathbf Q(\sqrt3)$，非CM；有原 $\chi$-旋转及真二邻标准表示 $B$ 的实际 $Y_\chi$。

- 若 $p\not\equiv\pm1\bmod9$，每个 $N>1,\ N\mid n_0$ 的每个精确阶 $N$ 原 $\chi$ 都给 $Y_\chi$ 非挠，且两系数嵌入均满足 $\operatorname{ord}_{s=1}L(g\otimes D_\chi\otimes B,s)\ge2$。
- 不限制 $p\bmod9$ 时，真实非挠旋转支撑生成整个 $\widehat C_{n_0}$；这些角色阶的最小公倍数是 $n_0$。$n_0$ 为素幂时全部精确阶 $n_0$ 角色出现，复合阶时不凭这一结论宣称单一满阶角色。
- 如果缺少一个指定原角色（特别任一对应中央值非零），同一原点满足
$$
 \log\operatorname{den}J\le18p(p-1)\log p,\qquad
 \log|D_K|\le(12+\eta)p(p-1)\log p+C_\eta.
$$
第二式的固定常数使用Roth，可不有效。这个二择没有给无条件的判别式上界。

以下保留两源稿的完整证明，末附 root 实际执行的固定有限域证书；这些计算不选取或扩大原异常 $p$ 样本。

## 第一部分：所有旋转在固定水平81的正号消失

2026-12-06，Astra-serre-272e3495-20261206。

设 $E/\mathbf Q$ 非 CM，$J=j(E)$ 非整，$p>37$ 为非裂 Cartan 正规化子异常素。设原模 $9$ 像也在非裂 Cartan 正规化子里，两个正规化子给同一二次商域 $K$。本篇先取
$$
 p\equiv1\pmod {12},\qquad p\not\equiv\pm1\pmod9.
 \tag{1}
$$
令 $C=X_{\rm ns}(9)$ 为有取向的固定曲线，$A=\operatorname{Jac} C$。$A$ 对应于水平 $81$、平凡特征的唯一新形式共轭轨 $g$，系数域为 $\mathbf Q(\sqrt3)$。$B$ 为 $E[2]$ 三条线的二维标准表示。设 $H_2=\mathbf Q(E[2])$ 的群为 $S_3$，它的二次域 $k$ 满足 $k\ne K$。令 $N>1$ 为 $p+1$ 的任一素于 $6$ 的因子，$\chi$ 是原射影旋转的任一精确阶 $N$ 角色，$D_\chi=\operatorname{Ind}_K^{\mathbf Q}\chi$。对所有 $p>37$ 和**每个**这样的 $\chi$ 和 $g$ 的**两个**复嵌入均有
$$
 (A(\overline{\mathbf Q})\otimes\overline{\mathbf Q})[g,D_\chi\otimes B]\ne0,\qquad
 \operatorname{ord}_{s=1}L(g\otimes D_\chi\otimes B,s)\ge2 .
 \tag{2}
$$
实际点定义在同一原射影 $p$ 域与 $H_2$ 的复合域；取指定 $N$ 投影后仅需 $\operatorname{cut}(\chi)/K$ 的相应二面体域与 $H_2$。去掉二邻层仍给固定 $A$ 每个非平凡旋转的实际非挠点，此单旋转中央值的符号通常为负。下文用二邻把原点送入正号的不可约四维表示。主结论覆盖 (1) 的非整同商九层分支，未给所有异常素数界。

## 1. 两处的同一带标记点

先在 $K$ 上选原 $9$ 取向，即一个 $\mathcal O_{9}^{\times}$ 陪集，其中 $\mathcal O_{9}$ 是未分歧二次代数模 $9$。对每条 $p$ 线 $L_t$ 和每条 $2$ 线 $M_i$ 取同一个带向点
$$
 P_{t,i}=\big(E/(L_t+M_i),\ \text{用这个等源搬运的原 }9\text{ 取向}\big)\in C(\overline{\mathbf Q}).
$$
由 (1)，$0,1728$ 在 $p$ 都普通；原特殊纤维潜好超奇，故 $J\bmod p$ 非这两个值，并有同 $J$ 的好超奇二扭。好超奇二扭的惯性射影给整个 $\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$（[Zywina Lemma 8.2](https://arxiv.org/pdf/1508.07660)；亦见原 R15）。该旋转群在 $\mathbf P^1(\mathbf F_p)$ 上单传递，固定首线后写 $t\in C_{p+1}$。在 $p$ 处作共同有限扩张取得所有标记与好模型。超奇椭圆曲线的 $p$ 挠只有一个秩 $p$ 的几何子群 $\alpha_p$。于是固定 $i$ 时全部 $P_{t,i}$ 在该处有相同的约化，包括相同的素于 $p$ 的 $9$ 取向。二扭在带向陪集上没有作用。

取分母的一个素 $q$。原 R2 给 $q\equiv\pm1\bmod p$；特别 $q\ge p-1$ 且 $q\nmid 18p$。在一个共同充分大地方域用 Tate 模型与同一个 $9$ 标记。$C$ 的六个几何尖用原始模 $9$ 矢量的范数 $u\in(\mathbf Z/9)^\times$ 标记：在一个辛配对分量，几何 Cartan 是范数一群，而原始矢量都是 $\mathcal O_9$ 的单位；同范数恰一轨，$\pm1$ 不改范数。正规化子翻向 $w_9$ 把 $u$ 送到 $-u$，因为二次代数共轭的行列式为 $-1$，恢复同一辛配对时乘范数 $-1$ 的单位。其商 $C/w_9=X_{\rm ns}^+(9)$ 为有理曲线（Baran），故 $w_9$ 是亏格二曲线的双曲翻转。

更具体，对素于 $9q$ 的次数 $n=2$ 或 $p$，写 $v=\alpha^{-1}(\zeta_9)$ 表示原 Tate 标记 $\alpha$ 的第一矢量。校正同一辛配对用同一个范数 $n^{-1}$ 的 $c\in\mathcal O_9^\times$。唯一乘法线 $\mu_n$ 的商由 $z\mapsto z^n$ 给出，所取矢量是 $c^{-1}n^{-1}v$；其它线的商由 Tate 参数的 $n$ 次根给出，所取矢量为 $c^{-1}v$。根单位的选择只改变互补 Tate 坐标。两尖范数比为 $n^{-2}$。这对 $2,p$ 同时相容，二等源不改原唯一乘法 $p$ 线的下标。以 $s_n$ 表示尖标乘 $n^{-2}$；取 $i$ 为乘法 $2$ 线，$j$ 为任一其余 $2$ 线，而 $c_0$ 为两层都非乘法时的尖。

## 2. 同一完整旋转与二邻标准部

在 $A(H)\otimes\mathbf Z[\zeta_N]$ 中取
$$
 Y_\chi=\sum_t [P_{t,i}-P_{t,j}]\otimes\chi(t),
 \tag{3}
$$
$H$ 为原全射影 $p$ 域与 $H_2$ 的复合。此式不选尖作基点。第一节直接给
$$
 \overline Y_{\chi,p}=0,\qquad
 \overline Y_{\chi,q}=(1-s_2)(1-s_p)[c_0]\otimes\chi(t_{\mu_p}).
 \tag{4}
$$
在右式中第一因子是度零尖除子类的约化。因 $2^2=4\bmod9$ 且 $p^2\ne1\bmod9$，两者都是三阶平方子群的非恒等元素。写 $c_0,c_1,c_2$ 为其轨；三尖互异，而且双曲共轭尖均落在负轨。双差是 $\pm(2c_a-c_b-c_c)$，三下标互异。它在特征零不主：两不同有效度二除子若线性等价，在亏格二曲线上必属双曲束，而 $c_a$ 不是分歧点，$c_b,c_c$ 也非共轭对。模 $q$ 的结论也成立，因 $q\nmid18$ 时模曲线有好约化、六尖互异且双曲商仍是 $\mathbf P^1$。Manin–Drinfeld 给这些在 $\mathbf Q(\zeta_9)$ 上定义的特征零尖差有限阶。$19\equiv1\bmod9$ 在尖域全裂，固定好约化 $A(\mathbf F_{19})$ 的阶为 $324=18^2$（第三节复算）。故所有尖差挠阶的素因子都在 $\{2,3,19\}$，对 $p>37$ 和 $q\ge p-1$ 自动均为单位。

$\mathbf Z[\zeta_N]$ 是自由整数模，乘 $\chi(t_{\mu_p})$ 为整自同构，故 (4) 在张量后仍有固定非平凡、素于 $p$ 的挠阶。若 (3) 为挠，其在 $p$ 好约化的核中只可能是 $p$ 主挠，可按整基逐坐标看。再在 $q$ 约化不可能产生上述素于 $p$ 的非零挠阶，因而 (3) 非挠。相同论证不取 $M_i$ 与 $M_j$ 而使用总系数为零的加权 $p$ 邻除子时，在 $q$ 得单差 $(s_p-1)c_0$。

三条 $2$ 线的差生成 $B$。旋转对 (3) 按 $\chi^{\pm1}$ 作用，反射交换这两个角色；原 $9$ 取向改变的作用是 $w_9$，在度零 Jacobian 上等于 $-1$。这至多给 $D_\chi$ 带上商号 $\varepsilon_K$，而 $D_\chi\otimes\varepsilon_K\simeq D_\chi$。由于 $(N,6)=1$ 且 $k\ne K$，阶 $2N$ 二面体域与 $H_2$ 在 $\mathbf Q$ 上不交：任何公共商阶至多二，唯一候选二次域不同。故 $V_\chi=D_\chi\otimes B$ 绝对不可约。标记点的等变映射把其实际旋转与标准部送到非零的 (3)，严格给出原 $V_\chi$ 的 MW 分量。全旋转核 $\ker\chi$ 固定此和，故可降到所述实际二面体域。

## 3. 识别固定的两个嵌入

非裂 Cartan 的 Jacobian 分解给 $A\sim J_0(81)^{\rm new}$：$1,9$ 的新部分均零，水平 $27$ 的退化部分不在这里。[Dose–Lido–Mercuri–Stirpe，Theorem 2.2](https://arxiv.org/abs/2504.18894)。$g(X_0(81))=4$，$g(X_0(27))=1$ 且 $g(X_0(9))=0$，故维二。二次角色 $\eta=\chi_{-3}$ 扭保住精确水平 $81$，因在 $3$ 处 $4>2a(\eta)=2$。没有 $\eta$ 自扭新形式。否则来源于 $M=\mathbf Q(\sqrt{-3})$ 的 Hecke 角色，导子公式给当地导子 $\mathfrak p^3$，$\mathfrak p=(\sqrt{-3})$。然而 $1+3\mathbf Z_3$ 已满射到 $(1+\mathfrak p^2\mathcal O_M)/(1+\mathfrak p^3\mathcal O_M)$；平凡中心要求 Hecke 角色在 $\mathbf Q_3^\times$ 限为 $\eta_3$，它于 $1+3\mathbf Z_3$ 平凡，矛盾。其余虚二次自扭均因 $81$ 的素支撑排除。因此两个复新形式互为 $\eta$ 扭，均无 CM。

为了确定它们构成一个有理共轭轨，可在 $5$ 用固定模型（见原九层同商稿）
$$
 W^2=-R(y),\quad R=7y^6+12y^5-36y^4-10y^3+84y^2-72y+19 .
$$
模 $5$，$R$ 与 $R'$ 的 Euclid 算法末个非零余数为常数 $2$。在 $\mathbf F_{25}=\mathbf F_5[u]/(u^2-2)$，遍历 $y=a+bu,\ 0\le a,b<5$，$-R(y)$ 为非零平方、非平方、零的次数依次为 $19,6,0$（用 $(a+bu)(c+du)=(ac+2bd)+(ad+bc)u$ 和 Horner 求值即可复算）。另有两个无穷点，故 $\#C(\mathbf F_{25})=40$。在 $5$ 处两 Hecke 迹相反，Eichler–Shimura 给 $40=26+20-2a_5(g)^2$，即 $a_5(g)^2=3$。于是 $K_g=\mathbf Q(\sqrt3)$、其共轭是 $\eta$ 扭。模 $19$ 的 $R,R'$ 的末非零余数为 $13$，且 $-R(x)$ 在 $x\in\mathbf F_{19}$ 上非零方、非方、零的次数为 $7,10,2$，无有理无穷点；故 $\#C(\mathbf F_{19})=16$。$\eta(19)=1$ 使两特征的 $a_{19}$ 相等，$16=20-2a_{19}$ 给 $a_{19}=2$，遂 $\#A(\mathbf F_{19})=(20-2)^2=324$。这个内扭没有使 $g$ 成为 CM 形式。因为 $(N,6)=1$，$K_g\cap\mathbf Q(\zeta_N)=\mathbf Q$。对点格的有理系数作 Galois 共轭，非零的 $V_\chi$ 分量遂在两个 $g$ 嵌入上都非零，且每个同阶的 $\chi^a$ 也如此。

## 4. 固定水平正号与严格局部化

$K$ 在 $3$ 未歧且惰（原九层 $K_3$ 的明确式，$R(-1+3z)/9\equiv7\bmod9$，其余整/非整球直接得同一平方类）。由 R2，$3$ 处势好；在 $K$ 未歧的条件下，原有限惯性在模 $p$ 非裂 Cartan 的行列式一部里。后者射影阶 $(p+1)/2$ 与 $6$ 互素，而势好惯性的阶只含 $2,3$，故射影惯性平凡、实际惯性为标量 $\pm1$；原 $E[2]$ 在 $3$ 未歧。这里使用 $p>3$ 时有限惯性在模 $p$ 上忠实，且 $3$ 处的二进 Tate 模是异剩余特征。原 $D_\chi$ 在 $3$ 亦未歧。故 $V_\chi$ 在唯一的坏 $g$ 处未歧，并且是正交、行列式一的四维表示。该处的局部符号为 $w(g_3)^4=+1$。其它有限处 $g$ 未歧，局部符号是 $w(V_v)^2=\det V_v(-1)=1$（取酉正规化，两个未歧参数的积一）。实处每个符号扭不改权二离散系，四份也正。因此每个有限处及无穷处的三重积号皆正。

以下处理内扭，不调用平方自由水平的几何绝对单性。依 R1999 第一部分的四维正交分解，
$$
 \wedge^2 V_\chi=
 (\varepsilon_K\oplus D_{\chi^2}\varepsilon_k)
 \ \oplus\ 
 (\varepsilon_k\oplus B\varepsilon_K).
$$
两个三维表示均为 $SO_3$ 值、复共轭迹 $-1$，其射影二面体像非循环。在 $3$ 两者均未歧。由 Tate 指定当地提升先取第二个射影表示的有限像二维提升在 $3$ 未歧，另一个由原 $SO_4$ 张量分解确定；两者皆奇，给两个尖权一 theta 系 $\rho_1,\rho_2$，$\rho_1\otimes\rho_2=V_\chi,\ \det\rho_1\det\rho_2=1$。$g$ 的水平只含 $3$，所以三水平公因数一。[R1999 的 Tate、Spin 和 BSV 详证](../results/R1999-original-standard-Artin-positive-central-zeros-and-integral-Hecke-packets.md)。

假设一个 $(g,\chi)$ 嵌入的中央值非零。其所有系数共轭的中央值亦非零。这里可直接沿已核完整三重积判据证明：Harris–Kudla 的全局非零定理与各处的正号给分裂四元数代数上的非零 period。实处权 $2,1,1$ 取两个全纯最低权向量及其乘积，唯一性给正确的非零局部线；在有限处展开有限个平移并可把 $g$ 的平移搬到两个搭档。于是有真的代数权一平移乘积，在共同水平取迹后 $g$ 投影非零。各有限平移/行列式分量、迹、特征零 Hecke 特征投影及全纯乘积都有代数定义；Galois 共轭所得测试在相应共轭 $g$ 上仍非零。由同一 period 公式反向给这些中央值非零。此处只用特征零，毋须迹后模素整性。[Harris–Kudla 全局定理](https://arxiv.org/abs/math/0111238)。

可在同一个辅助素 $r>4$ 上对这些共轭使用 BSV。先要求 $r$ 在两份权一有限像给复共轭的 Frobenius 类，并避开所有水平、所有系数域的分歧及有限个坏素。非 CM 的 $g$ 在每一开子群上仍绝对不可约，Burnside 的迹配对及 Chebotarev 在指定陪集上给 $a_r(g)\ne0$ 的此类 $r$。两份权一多项式有相异根。由于 $a_r(g)'=\eta(r)a_r(g)$，两个嵌入处的迹相差至多一个号；$a_r(g)\in\mathbf Z$ 或 $\sqrt3\,\mathbf Z$。若 $r$ 上任何一素整除它，则 $r$ 整除相应整数，违背 $0<|a_r(g)|\le2\sqrt r$。于是所有所需系数素都普通。BSV 的 Assumption 1.3 对每个系数共轭均成立，其 Theorem B 给相应 Bloch–Kato 群在此辅助位的局部化全零。[Bertolini–Seveso–Venerucci，Theorem B](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf#page=4)。

为说明这与 (3) 矛盾，取 $H$ 的相应有限商域，$e$ 为 $V_\chi$ 的全部有理共轭之和的有理表示幂等元。前两节给 $e(A(H)\otimes\mathbf Q)\ne0$。选其中非零有理点类并乘整数。$K_g$ 与 $\mathbf Q(\zeta_N)$ 不交，故上述 $(g^\tau,V_\chi^\tau)$ 真遍及两系数嵌入与全部必要的 $V_\chi$ 共轭的笛卡尔积。在 $r$ 进系数闭包上，每个 $G_\mathbf Q$ 等变的重数向量用 Kummer 嵌进对应的 Bloch–Kato 群。BSV 严格性使每个这样的向量定位零；限制至固定的 $H_w$ 后 $V_\chi$ 平凡，故每个向量的全部 Artin 坐标在 $A(H_w)\otimes\mathbf Q_r$ 中都零。把全部共轭和两个系数嵌入加回，上述实际有理点类也在 $A(H_w)\otimes\mathbf Q_r$ 零。这不可能：一个真非挠点在域嵌入 $H\hookrightarrow H_w$ 后仍非挠，有限扩域本地的 abelian variety 点群是有限群加一个有限秩 $\mathbf Z_r$ 模，故该有理点的局部 Kummer 非零。我们只对这个真有理点使用注入，未假设全体点格张量 $\mathbf Q_r$ 的局部注入。中央值遂为零，正号给 (2)。

## 5. 全局量词

若固定 $K$（特别 $h_K=1$），有理的原带翻转取向本已落在固定亏格二双曲扭上，Faltings 与固定非 CM $J$ 的开像给该固定域的有限性。(2) 的新处是允许任意变化 $K$、任意大分母，仍迫**同一固定水平**的两嵌入对每个指定原旋转同时正号消失。R2009 的 $p\ll |D_K|^{2786}$ 与该结果相容。要由此排除 (1)，可证明这一个固定 $g$ 的原角色族有一个中央值非零；本稿没有取得对任意变化 $k,K$ 的这一步。$p\equiv\pm1\bmod9$ 时两尖相同；$k=K$ 时张量可分解，也不以本稿的不可约正号消费者覆盖。

## 第二部分：两尖的首项及原判别式的反向界

2026-12-06，Astra-serre-272e3495-20261206。

沿用[固定水平 $81$ 原稿](../notes/2026-12-06-fixed-level-81-positive-central-zeros-for-every-original-cartan-rotation.md)的**非整**原 $J$、同商 $K$、$p>37,\ p\equiv1\bmod12$，原 $H_2$ 为 $S_3$ 且其二次域 $k\ne K$。记 $n_0=(p+1)/2$，是素于 $6$ 的奇数。$g$ 是同一固定的 $81.2.a.a$ 的任一嵌入；$Y_\chi$ 是原稿 (3) 的真实二邻与 $p$ 旋转点差。本篇允许 $p\equiv\pm1\bmod9$。定义 $\mathcal S$ 为 $C_{n_0}$ 的非平凡复角色中，同一四维表示 $D_\chi\otimes B$ 在原 $A=\operatorname{Jac}X_{\rm ns}(9)$ 的真实 MW 中出现者。

1. $\mathcal S$ 生成整个 $\widehat C_{n_0}$。等价地其角色阶的最小公倍数恰为 $n_0$。对 $\chi\in\mathcal S$ 两个复嵌入都有 $\operatorname{ord}_{s=1} L(g\otimes D_\chi\otimes B,s)\ge2$。若 $n_0$ 是素幂，则全部精确阶 $n_0$ 的角色在 $\mathcal S$ 中；若 $p\not\equiv\pm1\bmod9$ 则原稿已证明 $\mathcal S$ 含全部非平凡角色。
2. 如果有一个精确阶 $N>1,\ N\mid n_0$ 的角色不在 $\mathcal S$ 中（特别地，若任一相应的固定 $g$ 中央值非零），便有
$$
 \log\operatorname{den}(J)\le18p(p-1)\log p,\qquad
 \log |D_K|\le (12+\eta)p(p-1)\log p+C_\eta\quad (\eta>0).
 \tag{1}
$$
第一式显式。第二式中 $C_\eta$ 只来自一个固定三次形及固定六次形，使用 Roth 的版本不要求其有效。反过来，超出 (1) 任一上界就恢复**每个**非平凡原角色均有真非挠点且在固定 $g$ 的两个嵌入有正偶数阶中央零。这是秩/非消失与同一原 $D_K$ 之间的二择，本身不声称无条件的 $D_K$ 上界。

## 1. 模 $q$ 可用的微分与真实 Tate 参数

仅需处理 $p\equiv\pm1\bmod9$。取 $q\mid\operatorname{den}J$；原 R2 给 $q\ge p-1$，且 $p\mid v_q(\operatorname{den}J)$。记 $Q$ 为原 Tate 参数，$v_q(q)=1$，故 $v_q(Q)=v_q(\operatorname{den}J)$。仿原稿选乘法原 $2$ 线 $i$ 以及一个非乘法 $2$ 线 $j$，给 $Y_\chi=\sum_t(P_{t,i}-P_{t,j})\otimes\chi(t)$。在这两个固定 $2$ 方向各自的全部 $p$ 邻点均约化到同一尖（两个 $2$ 方向的尖彼此不同），因 $p^2=1\bmod9$。故 $\overline Y_{\chi,q}=0$。又 $\overline Y_{\chi,p}=0$，若为挠则同时属于 $p$ 主和 $q$ 主，必为零。这些结论在 $\mathbf Z[\zeta_N]$ 的整基上逐坐标成立。

在非乘法 $2$ 方向的尖 $c$ 选真的宽度 $9$ Tate 尖参数 $T$（根单位归一固定）。在共同地方扩张中，非乘法的 $p$ 个 $p$ 邻点的参数为
$$
 T_r=T_0\zeta_p^r,\qquad r\in\mathbf F_p,\qquad
 h=v_q(T_0)=\frac{v_q(\operatorname{den}J)}{18p}\ge\frac1{18}.
 \tag{2}
$$
确切地，先取该 $2$ 线后以 $Q'$ 表示其 Tate 参数，$v_q(Q')=v_q(Q)/2$。随后非乘法 $p$ 商的参数是 $(Q')^{1/p}$ 的 $p$ 个根单位倍。取带原九标记的九次根时，乘 $\zeta_p^{r/9}$（在 $\mathbf F_p$ 解释 $1/9$）使其 $p$ 次幂对所有 $r$ 相同，从而保持原互补九标记。这个线性重编号和首根选择都只是仿射坐标变化。作为原射影线的指标，$r$ 正是惯常的 $\mathbf P^1(\mathbf F_p)$ 仿射坐标，唯一乘法线记为 $\infty$。在该线处参数赋值为 $p^2h$；在乘法 $2$ 方向的所有 $p$ 邻点，参数赋值至少 $4h$。这用的是原 $2p$ 商与原标记的真正输运。

对每个 $q>37$，六个有向尖在几何特殊纤维不合并。事实上在 $\mathbf Z[1/6,\zeta_9]$ 的光滑模曲线，一条尖的范数标及其负标总为不交尖截面；范数分类来自有限平展的九挠标记。$w_9$ 交换这两标，商是亏格零的 Baran 曲线；在奇特征 $q\nmid9$ 上仍给二次商。因此 $c$ 非双曲 Weierstrass 点。在此光滑整模型的几何纤维上
$$
 H^0(C,\Omega^1)\longrightarrow H^0(C,\Omega^1|_{2c})
$$
为同维二空间的同构：核 $H^0(C,\Omega^1(-2c))=0$，否则 $2c$ 是双曲纤维。微分的整基变换和 Nakayama 引理给在幅数环上的两份正则微分，分别以 $dT$ 与 $T\,dT$ 起始，首系数是单位，其余系数整。故可选各自的局部原函数起始为 $T$ 与 $T^2$（第二份乘 $2$）。在另一尖展开这两份微分也整。这里不需另删任何大素数。

如果 $m=1,2$，$j>m$，则
$$
 jh-v_q(j)>mh .
$$
对 $j<q$ 显然；$j\ge q$ 用 $q>37,h\ge1/18$，$q^a-2>18a$ 对一切 $a\ge1$ 成立。因而对这些积分项，含 $1/j$ 的系数无法污染前述首项。对于 $m=1$ 还得到全部 $j\ge2$ 的赋值至少 $2h$。点相减的对数可以逐个先减所约化的尖并用局部积分计算；$\sum_t\chi(t)=0$ 使两份尖常数各自消失。设 $a_\infty=0,\ a_r=\overline{\zeta_p^r}$。于是若 $Y_\chi$ 为挠，分别除以 $T_0^m$ 再约化，得到必要的两个**剩余域 Fourier 系数**
$$
 \sum_{t\in C_{p+1}}\overline{\chi(t)}\,a_{r(t)}^m=0,\qquad m=1,2 .
 \tag{3}
$$
这里横线只指地方约化。正负、微分首项单位和全体仿射标号选择均不改变所用非零判定。

## 2. 原谱的指数

把 $p+1$ 个原指标按旋转的中心二阶元配为 $n_0$ 对。角色 $\chi$ 经过 $C_{n_0}$；所以 (3) 是这个商循环群上两份函数的 Fourier 系数。每一对 $\{t,u\}$ 上的函数值为
$$
 f_1=a_{r(t)}+a_{r(u)},\qquad f_2=a_{r(t)}^2+a_{r(u)}^2 .
$$
$q$ 为奇，二值确定这对数的乘积 $(f_1^2-f_2)/2$，从而恢复无序二点。$\{a_r\}=\{0\}\cup\mu_p$ 在剩余域中全都不同；故这两个函数联合在 $n_0$ 对上为单射。它们的共同平移稳定子平凡。因为 $q\nmid n_0$，几何剩余域上的 Fourier 反演成立，两函数 Fourier 支撑的角色必生成整个对偶群（否则有非平凡的共同稳定子）。把每个剩余域角色提升为原 $\chi$，(3) 的逆否说明这些非平凡支撑都有真实非挠点。原稿 §4 给同一固定 $g$ 的正号中央零。该支撑在原点有理格上取系数共轭后仍是真非挠支撑，故同阶角色同时出现。一般多素因子 $n_0$ 未由此取得单一精确阶 $n_0$ 的角色。

## 3. 缺失一个原角色时的分母上界

假设某个阶 $N>1$ 的 $\chi$ 的原分量缺失。于是 (3) 对这个角色的全部 $\chi^a,\ a\in(\mathbf Z/N)^\times$ 来自真正的 $Y_{\chi^a}=0$。使用第一份微分及上一节 $j\ge2$ 的整性界，比仅剩余域零更有
$$
 v_q\left(\sum_{r\in\mathbf F_p}\chi^a(t(r))\zeta_p^r\right)\ge h
     =v_q(\operatorname{den}J)/(18p)\quad\text{对全部 }a.
 \tag{4}
$$
固定抽象非裂旋转群、其陪集起点及一个 $\mathbf P^1(\mathbf F_p)$ 上的仿射坐标，定义全局代数整数
$$
 S=\sum_{r\in\mathbf F_p}\chi(t(r))\zeta_p^r
       \in L=\mathbf Q(\zeta_N,\zeta_p).
$$
$\Phi_p$ 在 $\mathbf Q(\zeta_N)$ 上不可约，且非平凡 $\chi$ 在除去一个指标的 $p$ 个指标上不恒定，故 $S\ne0$。各复嵌入都有 $|S^\tau|\le p$。

每个 $q$ 的真实坐标给相同的绝对范数。确实，设 $B_p$ 为 $\mathbf P^1(\mathbf F_p)$ 上的仿射群，$C_p$ 为射影非裂 Cartan。$C_p$ 单传递于 $\mathbf P^1$，所以 $B_p\cap C_p=1$ 且 $\operatorname{PGL}_2(\mathbf F_p)=B_p C_p$。所有地方坐标与固定坐标相差其中一个矩阵；左仿射变换只对 $\zeta_p$ 作 Galois 共轭并乘根单位，右 Cartan 旋转将所有权同乘 $\chi$ 单位。若重新择 $\chi$ 的生成元，仅作 $\zeta_N$ 共轭。因而 (4) 可使用同一个整数 $|\operatorname N_{L/\mathbf Q} S|$。固定 $q$ 的同一 $\zeta_p$ 嵌入，$\varphi(N)$ 个 $\zeta_N$ 嵌入上的估值均至少 $h$；$\zeta_N,\zeta_p$ 两圆分域不交。其余嵌入上的估值非负，遂
$$
 \varphi(N)\, v_q(\operatorname{den}J)
      \le18p\,v_q(|\operatorname N_{L/\mathbf Q} S|).
$$
乘 $\log q$ 对原分母素数求和，使用
$|\operatorname N S|\le p^{(p-1)\varphi(N)}$，给 (1) 的第一界。

## 4. 同一 $K$ 的判别式

在同一原 Baran 坐标 $m/n$（$\gcd(m,n)=1$，$n=0$ 是固定一值）写 $G(m,n)=m^3-3mn^2+n^3$。$t=\sqrt[3]J=-3P_h/G_h^3$，分子分母的齐次结果式非零；共同因子只整除一个固定常数。因此
$$
             9\log|G(m,n)|=\log\operatorname{den}J+O(1).
$$
$G(y,1)$ 是一个固定不可约、无重根的实三次式。对任意 $\delta>0$，Roth 对每个固定实根给
$$
 \log\max(1,|m|,|n|)\le(1+\delta)\log|G(m,n)|+C_\delta .
$$
事实上接近一根时另两因子有固定下界，$|m/n-\alpha|\gg_\epsilon |n|^{-2-\epsilon}$ 给 $|G|\gg_\epsilon |n|^{1-\epsilon}$；远离全部根或 $|m|\gg|n|$ 时直接由三次项。$K=\mathbf Q(\sqrt{-R_h(m,n)})$，固定六次式给 $|D_K|\ll\max(1,|m|,|n|)^6$。结合第一界及任意 $\delta$ 即得 (1) 的第二界。这个反向界与 R2009 的无条件 $p\ll |D_K|^{2786}$ 可以在同一原点使用；两式尚不矛盾。



## 固定模型的独立精确证书与原文适用范围

root 在2026-12-07（UTC+8）于functions JavaScript运行下列固定有限运算。采用逐个$(x,y)$检验方程，而非只从特征和倒推点数；参数仅为固定模型在5、19的约化。真实输出为
```json
{
  "gcd_degree_5": 0,
  "gcd_degree_19": 0,
  "F25": {
    "zero": 0,
    "square": 19,
    "nonsquare": 6,
    "affine": 38,
    "infinity": 2,
    "points": 40
  },
  "F19": {
    "zero": 2,
    "square": 7,
    "nonsquare": 10,
    "affine": 16,
    "infinity": 0,
    "points": 16
  }
}
```

源码如下：

```javascript
function fixed81Certificate() {
 const coeff=[19,-72,84,-10,-36,12,7],out={};
 const mod=(a,p)=>((a%p)+p)%p;
 const pow=(a,n,p)=>{let r=1;for(;n;n>>=1,a=a*a%p)if(n&1)r=r*a%p;return r;};
 for(const p of [5,19]){
  const trim=a=>{while(a.length&&a[a.length-1]===0)a.pop();return a;};
  const rem=(aa,b)=>{const a=aa.slice();while(a.length>=b.length){let d=a.length-b.length,c=a[a.length-1]*pow(b[b.length-1],p-2,p)%p;for(let i=0;i<b.length;i++)a[i+d]=mod(a[i+d]-c*b[i],p);trim(a);}return a;};
  let a=trim(coeff.map(x=>mod(x,p))),b=trim(coeff.slice(1).map((x,i)=>mod((i+1)*x,p)));
  while(b.length){const c=rem(a,b);a=b;b=c;}out["gcd_degree_"+p]=a.length-1;
 }
 for(const pair of [[5,2],[19,1]]){
  const [p,degree]=pair;
  const add=(x,y)=>[mod(x[0]+y[0],p),mod(x[1]+y[1],p)];
  const mul=(x,y)=>[mod(x[0]*y[0]+2*x[1]*y[1],p),mod(x[0]*y[1]+x[1]*y[0],p)];
  const elements=[];for(let b=0;b<(degree===2?p:1);b++)for(let a=0;a<p;a++)elements.push([a,b]);
  let zero=0,square=0,nonsquare=0,affine=0;
  for(const x of elements){let value=[0,0];for(let i=coeff.length-1;i>=0;i--)value=add(mul(value,x),[coeff[i],0]);value=value.map(a=>mod(-a,p));let roots=0;for(const y of elements){const yy=mul(y,y);if(yy[0]===value[0]&&yy[1]===value[1])roots++;}affine+=roots;if(roots===1)zero++;else if(roots===2)square++;else if(roots===0)nonsquare++;else throw Error("root count");}
  const lc=[mod(-7,p),0];let infinity=0;for(const y of elements){const yy=mul(y,y);if(yy[0]===lc[0]&&yy[1]===0)infinity++;}
  out["F"+(degree===2?p*p:p)]={zero,square,nonsquare,affine,infinity,points:affine+infinity};
 }
 return out;
}
text(fixed81Certificate());

```

两素的多项式gcd均为常数，故所用超椭圆模型光滑。由这些真实点数，得到 $a_5^2=3,a_{19}=2,\#A(\mathbf F_{19})=324$，正是第一部分所需的系数域、内扭与尖差挠素支撑。

root亲读 Dose–Lido–Mercuri–Stirpe [Theorem2.2及其分解](https://arxiv.org/pdf/2504.18894#page=4)，在$n_0=1,n_{\rm ns}=9$只出现水平1、9、81，前两无权二尖形式，81新部分维二。亦亲读 Bertolini–Seveso–Venerucci [Assumption1.3与TheoremB](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf#page=4)及§5证明：只要求角色积一、三个水平共同gcd一、辅助素好且权一根分离、权二普通；没有平方自由水平假设。本稿在唯一坏素3使两权一搭档均未歧，并为所有必要系数共轭选同一个普通辅助素，最后只对同一个真实有理点使用本地非挠性，没有调用错误的全MW格张量局部单射。

源稿[固定81](../notes/2026-12-06-fixed-level-81-positive-central-zeros-for-every-original-cartan-rotation.md)，b7f3cbd779a9c95c5e308637e0be47a2c47fe81b；[两尖与反向界](../notes/2026-12-06-two-cusp-jets-and-a-reverse-bound-for-the-original-cartan-discriminant.md)，db741682cc52d66ebade3f4cdc36847557a8c26e。全文及首项、全系数共轭、共同范数、Roth常数由root核定。

固定目标消去随原$p$变化的模形式空间，仍未证明对任意变化$K,k$存在所需非零中央值；R2009的$p\ll D^{2786}$与上述反向二择尚不矛盾。全部原非整点以外的覆盖及主题完成量词继续保留。
