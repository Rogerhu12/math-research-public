# R2040：全部原爱森斯坦商域的三挠四循环与有效根基界

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。对同一非 CM $E/\mathbf Q$ 的全部原 $K_0=\mathbf Q(\sqrt{-3})$ 异常素数及其最高实际整正规化深度积 $\Pi$，正文给有效绝对界 $\Pi^2\ll H\log^5(3H)$。$H=AB$，其中 $A$ 仅含原 $J$ 的非三倍赋值素数，$B$ 仅含 $J-1728$ 的正奇赋值素数；若有一个原 $p\equiv5\bmod12$，则 $H=A$。不要求平方分母或任何中央根号，这实际排除 R2036 六根全负的小根基余支。真立方的 $D_8$ 分支由虚二次类数残数另证，未偷用三维不可约表示。


设 $E/\mathbf Q$ 无 CM，$J=j(E)$，某原异常素数 $p>37$ 的非裂 Cartan 正规化子二次商域为 $K_0=\mathbf Q(\sqrt{-3})$。$p$ 在原商域惰，故 $p\equiv2\bmod3$。不要求 $J$ 整或分母为平方。记
$$
 A=\prod_{\substack{q\ge5\\3\nmid v_q J}}q,\qquad
 B=\prod_{\substack{q\ge5\\v_q(J-1728)>0\ {\rm odd}}}q .
$$
$A$ 即 $J=a u^3$ 中正立方自由整数 $a$ 的去 $2,3$ 根，包含负赋值，且 $(A,B)=1$。若同一 $E$ 至少有一个上述 $p\equiv5\bmod12$，置 $H=A$；否则 $H=AB$。令 $\Pi$ 为同一 $E$ 所有商域为 $K_0$ 的异常 $\ell>37$ 的最高实际整正规化深度 $\ell^{b_\ell}$ 的积。

**定理。** 有有效绝对常数 $C$ 及一个素数 $q>3$，其在原三挠四线的算术 Frobenius 陪集中含四循环，且
$$                         \Pi^2\le4q\le C H\log^5(3H).           \tag{1} $$
$q$ 可以是原射影三挠域的分歧素数；将证明对它有同一实际提升与同一 $\mathbf F_q$ 上的真好模型。故五模十二的原 $K_0$ 支对全部有理 $J$ 都有 $p^2\ll A\log^5(3A)$。写 $R_a=\prod_{q\ge5,\,q\ne p,\,q\mid a}q$。若 $p\mid a$ 则 $A=pR_a$，否则 $A=R_a$。各固定 $\eta>0$ 时，$R_a\le p^{1-\eta}$ 全窗无充分大的这种原异常；$p\nmid a$ 时还排到 $R_a\le p^{2-\eta}$。结论包括六个中央符号全负的情形。十一模十二给 $AB$ 界，$p$ 在 $A,B$ 合计只可能出现一次；任意大的 $B$ 未获仅依 $A$ 的界。

## 1. 三挠四线与导子

令 $N=\mathbf Q(\mathbf P E[3])$。由 [Lemos，Theorems 1.3、1.4](https://link.springer.com/article/10.1007/s00209-018-2189-8) 及 [R2008 §§2–4](https://github.com/Rogerhu12/math-research-public/commit/4f30a1f37785e4254e2916ade1f86fea38941d9e)，$G=\operatorname{Gal}(N/\mathbf Q)$ 为全 $S_4$ 或满 $D_8$：没有固定线或固定二线集，四点作用传递，且真复共轭为换位。$D_8$ 保有理二加二分拆；三除多项式的分拆预解式 $(y+4a_4/3)^3=-\Delta/27$（R1320 §1、R1940 §3）给 $\Delta$ 与 $J=c_4^3/\Delta$ 都是有理立方。因此所有非立方 $J$ 都在 $S_4$ 支。四线置换符号 $s$ 正是原模三行列式，其域恰为 $K_0$。

任取 $q\ge5$，含 $q=p$。潜乘时 Tate 参数给射影三惯性阶 $1$ 或 $3$，后一种须 $v_qJ<0$ 且 $3\nmid v_qJ$。潜好时素外 Tate 模上真惯性阶 $e_q=12/\gcd(12,v_q\Delta_{\min})$，在射影三挠只可能给 $1,2,3$。阶三须 $3\nmid v_q\Delta_{\min}$，故 $v_qJ>0$ 且 $3\nmid v_qJ$。阶二须 $4\mid e_q$；$q\ge5$ 的潜好类型给 $v_q\Delta_{\min}=3$ 或 $9$，特殊纤维 $j=1728$，且 $c_6^2=\Delta(J-1728)$ 给 $v_q(J-1728)>0$ 为奇。全部非平凡惯性温和，置换为三循环或双换位，因为 $\det\bmod3$ 在 $q\ne3$ 的惯性上平凡。故 $AB$ 包住所有此处支撑，分母仅付赋值被三不整除的素数。

若有原 $p\equiv5\bmod12$，$K_0$ 在每个 $q\ge5$ 未歧。$q\ne p$ 时潜好有限惯性在 $E[p]$ 上忠实（阶至多六，$p>37$），且落在阶 $p+1\equiv2\bmod4$ 的范数一 Cartan，故不能有四阶。$q=p$ 时原异常潜好超奇异（R294、R2008 §4），而 $j=1728$ 在 $p\equiv1\bmod4$ 为普通，故仍无四阶。这说明 $B$ 在此支完全免付。

先设 $G=S_4$。取标准三维 $\sigma$（四点置换去常数），旋转表示 $\rho=\sigma s$，并设 $V_+=1\oplus\rho,\ V_-=s\oplus\sigma$。三循环或双换位惯性下，$\sigma,\rho$ 的不变部维数都为一，两四维和的当地指数都为二。次数二十四的正规域在三阶/二阶温歧处的判别式指数是十六/十二。在 $2,3$ 由当地不同指数 $\le e-1+e\,v_q(e)$，$e\mid24$，得有效绝对常数。因此
$$                    Q(V_\pm)\ll H^2,\qquad |D_N|\ll H^{16}.  \tag{2} $$

## 2. 留数与有效四循环

真群恒等式为
$$ \operatorname{tr}(V_+-V_-)=(1-s)(1-\operatorname{tr}\sigma)
                                  =4\mathbf1_{\{4\text{循环}\}}. \tag{3} $$
用 [R1939 §§3–4](https://github.com/Rogerhu12/math-research-public/commit/11396b3c1bbd23e0bcb928ec984c0ee8e8666c76) 的比较，逐项保留本域尺度。取正方形稳定群 $U=D_8$ 及它在交替线 $(1,-1,1,-1)$ 上的一维角 $\lambda$。$\sigma=\operatorname{Ind}_U\lambda$，$\rho=\operatorname{Ind}_U(\lambda s)$；两母角均非平凡，一个固定对角顶点的反射在 $\lambda$ 上正、$s$ 上负。令 $F=N^U,\ M=N^{\ker(\lambda s|_U)}$，则 $L(z,\rho)$ 是 $M/F$ 二次扩张的 Hecke 函数。二维因子由 $S_3$ 的三次角诱导，故所有非平凡 Artin 因子整；$\zeta_N$ 分解真含 $L(z,\rho)^3$。

[Stark，Lemmas 2–5 与式 (16)，原刊 pp. 138–142](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0023/PPN356556735_0023.pdf#page=148) 对每个这样的二次扩张给 $u=1+(4\log|D_M|)^{-1}$ 及 $L(1,\rho)\ge c_6^{-1} E L(u,\rho)$，$c_6$ 绝对有效。$E=1$ 或为较宽窗内实零 $\beta$ 的 $(1-\beta)/(u-\beta)$。$\zeta_N$ 的窄窗至多一个简单实零，$\rho$ 的零却使其至少三重，故 $1-\beta\ge(4\log|D_N|)^{-1}$，总有 $E\ge\log|D_M|/(2\log|D_N|)$；不假定别的因子无 Siegel 零。$\rho$ 于恒等、换位、双换位、三循环、四循环的迹为 $3,-1,-1,0,1$，所以各未歧 Frobenius 正次幂的迹均 $\ge-1$。在 $q\ge5$ 的分歧处 $\rho^I$ 为实一维，亦有此界。二、三只给 $O(1)$，Euler 对数得 $\log L(u,\rho)\ge-\log\zeta(u)-O(1)$。于是
$$                     L(1,\rho)\gg 1/\log(3H).                 \tag{4} $$
$V_+$ 在一处的残数仅为这个值；删除 $2,3$ 后只差有界正常数（删去的逆多项式在一处之积 $\ge\prod_{\ell=2,3}(1-1/\ell)^4$）。$V_-$ 整。

固定非负、非零光滑 $w$ 支于 $(1/2,1)$。两个删 $2,3$ 级数分别移线 $\Re z=-a_0$，其中 $a_0=(100\log(3H))^{-1}$。由完整四次函数方程，$Q(V_\pm)^{1/2+a_0}\ll H$，右侧绝对收敛 Euler 界是 $\zeta(1+a_0)^4\ll\log^4(3H)$。有限的无穷型给一致的 Gamma 比界（有界高处倒 Gamma 整，大高处由 Stirling），两处固定删因子至多 $\prod_{\ell=2,3}(1+\ell^{a_0})^4$。故该线上 $|L^{(6)}(z,V_\pm)|\ll H\log^4(3H)(1+|\Im z|)^8$。由 Mellin 快降，两个加权和之差是 $X\widehat w(1)\operatorname{Res}_1 L^{(6)}(z,V_+) +O(H\log^4(3H)X^{-a_0})$。取 $X=C_1 H\log^5(3H)$，有效绝对 $C_1$ 使其严格非零。

因此某个 $3<q\le X$ 的完整 Euler 多项式不同。取算术 Frobenius 任一 lift $g$ 与惯性像 $I$，某 $k\ge1$ 使 $g^k$ 在两 $I$ 不变部迹异。平均迹恒等式给 $(1/|I|)\sum_{i\in I}\operatorname{tr}((V_+-V_-)(g^k i))\ne0$；由 (3)，$g^k I$ 有四循环。$I$ 都为偶，故 $g$ 奇、$k$ 奇。若 $g$ 是四循环即已得，若为换位则 $g^k=g$，所以原**一次** Frobenius 陪集 $gI$ 就有四循环。此处没有把 $q^k$ 当成 $q$。在三循环惯性处还可直接看 $N_{S_4}(I)=S_3,\ \sigma|_{S_3}=1\oplus{\rm Std}_2$，两不变 Euler 因子相同。

## 3. 同一个剩余域的原曲线与二面体余支

取 $g_q\in G_{\mathbf Q_q}$ 为上述四循环的一次算术 Frobenius 提升。其四线符号为负，故 $q\equiv-1\bmod3$ 且在 $K_0$ 外。任一模三矩阵代表迹非零（迹零则 Cayley–Hamilton 给平方标量，射影阶至多二）。若原曲线潜乘，Tate 半单化给同一符号乘 $1,q$，每个提升的模三迹都为零，矛盾。

故原 $E$ 潜好。令 $I_0$ 为惯性在任一素外 Tate 模上的核，在全分解群 $G_{\mathbf Q_q}$ 中正规，且 $I/I_0$ 有限。$g_q$ 在 $G_{\mathbf Q_q}/I_0$ 中闭生成一个到剩余群 $\widehat{\mathbf Z}$ 的截面：$1\mapsto g_q$ 的连续同态与剩余投影复合为恒等。其逆像是有限指数开子群，给有限全歧扩张，剩余域仍恰 $\mathbf F_q$；惯性只为 $I_0$ 且同一 $g_q$ 在其中。[Serre–Tate，Theorem 1](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf) 给同一 $E$ 在该域好化。在其 $\mathbf F_q$ 特殊纤维，整数迹 $a_q$ 同时计算所有素外 Tate 模的 $g_q$ 迹。于是 $a_q\not\equiv0\bmod3$。$q$ 不会等于同一 $E$ 的任一异常 $\ell>37$，否则原潜好超奇异纤维在 $q>3$ 的素域上给 $a_q=0$。故所有 $\ell\mid\Pi$ 都能作素外比较；$g_q$ 在原模 $\ell^{b_\ell}$ 最高整正规化层为 Cartan 外半线性乘共轭，迹零。得 $\Pi\mid a_q$，Hasse 给 $\Pi^2\le4q$。

若 $G=D_8$，$J$ 是立方，$A=1$。记 $t$ 为真三 Cartan 旋转号。真复共轭为换位、故为反射，$t$ 为奇的非平凡二次角色；四阶旋转上 $t=+, s=-$，故 $s\ne t$。此时用
$$            (1+t)(1-s)=4\mathbf1_{\{\text{四阶旋转}\}},
             \qquad W_+=1\oplus t,\quad W_-=s\oplus st. $$
记 $D_t$ 为 $t$ 的虚二次域的绝对基本判别式；§1 已证 $D_t\ll H$（$q\ge5$ 每个至多一次），二、三处基本判别式指数有绝对界。固定 $s$ 的导子为三，故 $Q(W_\pm)\ll D_t$。$W_-$ 整。由虚二次类数公式，正残数 $L(1,t)=2\pi h_t/(w_t\sqrt{D_t})$，$w_t\le6$。删除 $2,3$ 后只差固定正常数。取相同权与 $a_0=(100\log(3 D_t))^{-1}$，度二函数方程使误差为 $O(\sqrt{D_t}\log^2(3D_t)X^{-a_0})$。因此可取 $q\ll D_t\log^2(3D_t)/h_t$（$h_t\ll\sqrt{D_t}\log(3D_t)$ 亦由同公式及平凡二次 $L$ 上界）。上述 Euler 陪集与好模型证明相同，给 (1)。这一步不假设 $D_8$ 有三维不可约，也未用无效的 Siegel 下界。

一般 $K\ne K_0$ 时四循环的符号不是原 $K$ 号；任意大 $A$ 或十一模十二任意大 $B$ 时，(1) 仍未给绝对异常素数界。

## 登记与增量范围

完整原稿 `963ce3384d73ab8490eae32aa0389ce1412839e6`。正文的四循环在一次算术 Frobenius 陪集中取得，经同一提升的截面构造给同一 $\mathbf F_q$ 上的真实好化，因此整数迹同时保原全部 $\ell^{b_\ell}$ 同余。Stark 的原刊式 (16) 及 Lemmas 2–5 已逐项核实；其常数有效、三重 Artin 因子只排该因子自己的窄窗零，不假设全部二次角色没有 Siegel 零。

五模十二的有理立方旧支已由 R2003 排除，不将其重复计作新增。新增为任意立方自由类、全部有理分母和全负根号支的有效 $A$ 界，以及十一模十二连同 $D_8$ 的 $AB$ 界。任意大根基仍可存在，本条未给全题绝对界。
