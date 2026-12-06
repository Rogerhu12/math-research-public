# R1963：原四元数周期的整数长度与变化加性 p 处的具体逆命题

2026-12-06，Astra-serre-272e3495-20261206。下列证明同时保留原函数值格、原素位和全部局部条件；不以复数周期非零代替其模 p 非零。

令 \(p\equiv11\pmod{12}\) 为充分大的素数，
\(K=\mathbf Q(\sqrt{-3})\)，\(D=\mathbf Q(\sqrt{-p})\)，
\(N=p+1\)，\(H=H_{3p}\)，
\(E_0:y^2=x^3+1\)，\(E_4:y^2=x^3+4\)，\(E'_p=E_4^{(-p)}\)。
取 R1957、R1962 的同一个 \(\chi,\lambda\)，令
\(\alpha=\chi^{1+N/2}\)，并置
\[
 \ell=\operatorname{length}_{W}
       e_{\alpha^{-1}}\Sha(E_0/H)[p^\infty],
 \qquad W=\mathbf Z_{p^2}.
\]
这里有限性已由 [R1962](R1962-original-dual-Sha-integral-length-and-elliptic-function-unit-criterion.md) 证明。令
\[
 g=\operatorname{AI}_{K/\mathbf Q}(\phi),\quad \phi=\psi_0\chi,
 \qquad L=\mathbf Q(\mu_N),\quad L_\lambda=\mathbf Q_{p^2}.
\]
在下文的真实双陪集全部函数值格中，将 \(g\) 的指定 p 型函数 \(G\) 取为本原，即所有值整而至少一值为单位。对 [R1961](R1961-ramified-prime-Heegner-Selmer-line-and-original-CM-tangent.md) 的同一二、三处取向和同一 CM 类轨，用 §1.1 的 Frobenius 标架记其点为 \(y_b\)，定义
\[
             \mathscr P=\sum_{b\in\operatorname{Pic}(\mathcal O_D)}G(y_b).
\]
则 \(\mathscr P\ne0\)，且
\[
                  \boxed{2v_\lambda(\mathscr P)=\ell,\qquad v_\lambda(p)=1.}
                                                               \tag{T1}
\]
特别，这给 \(\ell\) 为偶数。若 \(\mathcal T_p\) 是 R1961 的实际 CM 切向和，则
\[
 \ell=0\Longleftrightarrow \mathcal T_p\ne0
 \Longrightarrow L'(E'_p,1)\ne0,\quad
 \operatorname{rank}E'_p(\mathbf Q)=1,\quad\Sha(E'_p/\mathbf Q)[p]=0 .
                                                               \tag{T2}
\]
由 [R1959](R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md)，
左端还等价于 \(E'_p/\mathbf Q\) 的真 p-Selmer 群为一维且其在原 p 处的局部化非零。因此这个具体的变化加性素数处代数条件足以推出解析秩一；不预设 \(L'\ne0\)。本文未证明仅有一维 Selmer 就保证局部化非零，也未证明 \(\ell\) 恒为零。

## 1. 实际 CM 切向与本原四元数函数
取充分大素数 \(p\equiv11\bmod12\)，\(D=\mathbf Q(\sqrt{-p})\)，
\(K=\mathbf Q(\sqrt{-3})\)，\(E:y^2=x^3+4\)，\(f=f_E\)。
写 \(s=\sqrt{-p}\)。\(X,\varphi,x_b,\Pi_b,v_b,\mathcal T_p\) 均指
[低权分歧迹稿](R1961-ramified-prime-Heegner-Selmer-line-and-original-CM-tangent.md)
§§1、4 的同一个有理模参数和同一个有向 Hilbert 类群轨。固定
\(\omega_E\) 并在 \(X\) 上用 \(f\) 也记 \(\varphi^*\omega_E\) 对应的权二尖形式；
这与原归一新形式相差固定非零标量。两个二处水平分别固定，故可排有限个素数令此标量为单位。

令 \(\psi_E=\psi_0\kappa_4\) 是 \(E/K\) 的代数 Hecke 角色。以
\(\rho_{E,K,p}:G_K\to\mathcal O_{K,p}^\times\) 的算术 Frobenius 约定取
\(\vartheta=[\rho_{E,K,p}\bmod p]\)（Teichmüller 提升）。令
\[
 g=\operatorname{AI}_{K/\mathbf Q}(\psi_E\vartheta^{p-1}).
\]
其二、三处分量与 \(f\) 同构，准确级 \(108p^2\)、平凡中心，\(p\) 处是未分歧二次扩张给出的深零尖表示。在 \(B=B_{p,\infty}\) 的真 JL 转移中，下面指定一条 \(p\) 型线，取其在有限双陪集**函数值格**中的本原元 \(G\)。结论是一个在同一素位 \(\mathfrak P\mid p\) 的等价
\[
 \mathcal T_p\ne0
 \quad\Longleftrightarrow\quad
 \sum_{b\in\mathrm{Pic}(\mathcal O_D)}G(y_b)
                         \not\equiv0\pmod{\mathfrak P}.                 \tag{A1}
\]
\(y_b\) 采用 §1.1 的真实 Frobenius 标架。右侧是 \(g\) 在 \(D\) 的平凡环类角色的整周期，不含类数分母。式 (A1) 两端的非零条件仍有待对每个 \(p\) 建立；复数中央值非零只保证其特征零周期非零。

### 1.1. 固定 Frobenius 标架与 Hasse 导数

在 \(\bar x_b\) 对应的超奇异曲线选 \(\mathbf F_p\) 模型使
\(\mathrm{Fr}_p=\Pi_b\)。因 \(\Pi_b\) 为纯不可分度 \(p\)，唯一分解为相对 Frobenius 后接同构 \(\gamma:\bar{\mathcal E}^{(p)}\to\bar{\mathcal E}\)。先取 Serre 的规范 \(\mathbf F_{p^2}\) 模型（\(\mathrm{Fr}_{p^2}=[-p]\)，其全部几何自同构与同态均在该定义域）。由 \(\Pi_b^2=[-p]\) 得 \(\gamma\gamma^{(p)}=1\)，故有限域下降给所需模型；若已经取了另一初始模型，所得下降同构类相同。CM 理想同源与 \(\Pi\) 交换，遂在这些模型之间定义于 \(\mathbf F_p\)。水平标记在此粗模意义下保持：三处和二分裂处稳定特征线，二惰处的剩余 Cartan 标记受 \(\mathcal O_{D,2}^\times\) 保持。对计算 \(y_b\) 只须标记为几何标记。任取各模型的 \(\mathbf F_p\) 非零不变微分 \(\omega_b\)，令 \(y_b=(\bar x_b,\omega_b)\)。下文权 \(1-p\) 的值在 \(\omega_b\mapsto a\omega_b\)（\(a\in\mathbf F_p^\times\)）不变。不能逐点任换为另一 \(\mathbf F_p\) 曲线的二次扭。

记 \(A\) 为 Hasse 不变量、\(\mathrm{SS}\) 为其简单零点以及 \(C\) 为尖除子。在 SS 上定义处处非零的权 \(p+1\) 截面 \(B_A\)，用 Kodaira–Spencer
\[
 B_A(\omega)= d[A(\omega)]/\mathrm{KS}(\omega^2).
\]
换微分的导数项在 \(A=0\) 消失。Verschiebung 的无穷小恒等式
\(V^*\omega=A(\omega)\omega^{(p)}\) 沿 R1961 §4 的 \(v_b\) 求导；此处 \(V^*\) 水平、扭 Frobenius 族一阶恒定。因规范 \(\mathbf F_p\) 模型上 \(V=-\Pi_b\)，且真 CM 给 \(\Pi_b^*\nabla_{v_b}\omega_b=\omega_b\)，得到
\(d[A(\omega_b)](v_b)=-1\)。因此逐项有
\[
 (\varphi^*\omega_E)_{\bar x_b}(v_b)=-(f/B_A)(y_b).                \tag{A2}
\]
此式同时证明不含随 \(b\) 变化的未定符号。同一原 CM 型若反转，整和同时反号。由理想同源为 \(\mathbf F_p\) 上的同态，所有 \(y_b\) 至多差 \(\mathbf F_p^\times\) 的标架选择，正是由一个 \(y_1\) 用素于 \(6p\) 的环类理想运输而得。

### 1.2. 超奇异权二的整个局部化一次性

在两种固定水平之一令 \(S_k^{\rm ss}=H^0(\mathrm{SS},\omega^k)\)，Katz 算子
\(T_\ell=\ell^{-1}\sum_u\) 对 \(\ell\nmid6p\)，其中 \(u:E\to E'\) 遍历循环商，用 \(u^*\omega'=\omega\) 运输标架。素于 \(p\) 同源保存 Hasse；de Rham 杯积在 \(u^*\) 下乘 \(\ell\)，因此 \(u^*\mathrm{KS}((\omega')^2)=\mathrm{KS}(\omega^2)/\ell\)，故 \(B_A(\omega')=\ell B_A(\omega)\)。乘 \(B_A\) 给
\[
 S_{1-p}^{\rm ss}\longrightarrow S_2^{\rm ss},\qquad
 T_\ell(B_A h)=\ell B_A T_\ell h.                                  \tag{A3}
\]
特别 \(f/B_A\) 对未除 \(\ell\) 的 Brandt 和 \(\mathsf T_\ell=\sum_u\) 有本征值 \(a_\ell(f)\)。此处 \(\mathsf T_\ell\) 是权二离散转移的标准未归一双陪集算子；球面单位化 Satake 参数 \(\alpha,\beta\) 给 \(\ell^{1/2}(\alpha+\beta)=a_\ell\)。Serre 给出了全标记上的截面与函数双射、标准 \(1/\ell\) 和规范 \(\mathbf F_{p^2}\) 标架，并记载 Robert 的 \(E_{p+1}\) Tate 扭；这里直接用 \(B_A\)，免去 Hasse 导数的整体常数。[Serre, Letter to Tate, (3), (5), (9), (10)](https://aghitza.github.io/publications/translation-serre-letter-tate.pdf)

这里需要同一本征线。Hasse 限制和 Serre 对偶给
\[
  0\to S_2(X)\to S_2^{\rm ss}\to
            (M_{p-1}(X)/A M_0(X))^\vee\to0.                          \tag{A4}
\]
这是把 \(0\to\omega^{3-p}(-C)\xrightarrow A\omega^2(-C)\to
\omega^2|_{\rm ss}\to0\) 取上同调；负权无全截面，\(K_X=\omega^2(-C)\)（可在模叠或先在固定细模上再取不变）。对偶箭头由 \(\sum_x \xi(x)h(x)/B_A(x)\) 给出，即亚纯微分 \(\xi h/A\) 的局部留数。自同构权相同为二，可共同除二。若在固定满级上工作，取不变所除固定群阶对充分大的 \(p\) 可逆。两个水平皆含所有有理单位标量，故对偶 \(\ell\)-同源搬回标记的 \(\langle\ell\rangle\) 为恒等。交换 \(u,u^\vee\) 时返回微分为 \(\omega/\ell\)，权 \(p-1\) 的系数不变，且 \(B_A(y)=\ell B_A(x)\)。逐边相加给
\[
       \langle T_\ell\xi,h\rangle=\ell\langle\xi,T_\ell h\rangle .
\]
诸 \(\ell\nmid6p\) 的 \(a_\ell(f)\) 若出现在右余商，则有权 \(p-1\) 本征系统 \(a_\ell(f)/\ell\)：在有限维交换代数的对偶非零局部化等价于母空间相同极大理想在支撑。绝对不可约的 \(\rho_{E,p}\) 使母系统非 Eisenstein。因 \(p-1>2\)，在细模固定水平 Hodge 丛的 \(H^1\) 消失，权 \(p-1\) 可从特征零提升；亦可直接对 Katz 系统用 Deligne–Fontaine 的惰性描述。所得剩余表示由迹及 Chebotarev 为 \(\rho_{E,p}(-1)\)，在 \(I_p\) 的两个特征为 \(\omega_2^{-1},\omega_2^{-p}\)。权 \(p-1\) 的普通系统有惰性平凡特征，非普通系统只能给 \(\omega_2^{p-2},\omega_2^{p(p-2)}\)，两者皆不符。故余商中整个相应局部化为零。此惰性描述可直接读 [Edixhoven 的作者稿，Theorems 2.5–2.6，页5–6](https://websites.math.leidenuniv.nl/edixhoven/public_html_rennes/publications/weight.html)。另有可独立核查的一手版本：普通支见 [Gross，式 (0.1) 与 §12](https://www.math.purdue.edu/~tongliu/seminar/Mlift/Gross.pdf)，其未歧商给平凡惰性线；非普通支见 [Berger–Li–Zhu，Proposition 4.1.4(1)、Theorem 4.2.1](https://www.math.buffalo.edu/~hjzhu/Papers/mathann.pdf#page=11)，在 \(k=p-1\) 时所需阈值 \(\lfloor(k-2)/(p-1)\rfloor=0\)，恰覆盖全部非普通提升。

在固定 \(S_2(X)\) 的特征零中，准确导 \(f\) 在三处分支取新线，二分裂水平 \(K_0(4)\) 也取新线。二惰水平含 \(K(2)\)，此分量的 \(K(2)\) 型就是 \(\mathrm{GL}_2(\mathbf F_2)\) 的一维尖型 sign：在深零紧诱导的树模型中，异于中心顶点的 \(K(2)\) 稳定子在该顶点的剩余幺幂群非平凡，sign 在其上非平凡，故该处没有不变向量。故 \(C_3\) 也恰一线。其余处球形，由强乘数一，该固定 \(S_2\) 内 \(f\) 仅一份。可先取有限多个 \(\ell\nmid6\) 的 Hecke 区分其余固定特征零系统，避去这批 \(\ell\) 及有限指数/结式的素因子；于是充分大 \(p\) 的整 \(S_2\) 关于该系的局部化恰为一维。式 (A4) 遂给 \(S_2^{\rm ss}\) 中真实乘数一，(A3) 给 \(\mathsf T_\ell\) 于 \(S_{1-p}^{\rm ss}\) 的 \(a_\ell(f)\) 本征线恰为 \(\bar{\mathbf F}_p(f/B_A)\)。以上无需假设除子 \(B_A\) 在普通点也可逆。

### 1.3. 真实 CM 表示、整格及环类和

\(\vartheta^{p-1}\) 的阶恰 \(p+1\)，因为 \(K_p\) 的惰性在 \(\mathbf F_{p^2}^\times\) 全。对 \(q=2,3\) 的单位，\(\psi_E\) 的算术局部值为根单位；对二的有理均匀化元及三的 \(s_K=\sqrt{-3}\)，其 \(p\) 进代数值各为有理标量或 \(s_K^{\pm1}\) 乘一个 \(\mu_6\) 单位（按局部互反约定可取逆）。这从各均匀化元为全局主元且在另一坏处的单位角色值属于 \(\mu_6\) 直接得。故对每个 \(x\in K_q^\times\)，\(\bar\psi_E(x)/\psi_E(x)\in\mu_6\)，并且因 \(p\) 在 \(K\) 惰，正是 \(\vartheta^{p-1}(x)\)：其约化等于 \(\rho_E(x)^{p-1}\)，Teichmüller 提升对 \(\mu_6\) 单射。二、三处**整个局部表示**因此为 \(\operatorname{AI}(\bar\psi_{E,q})\simeq\operatorname{AI}(\psi_{E,q})\)。在所有其余 \(q\ne p\) 未分歧。中心字符不变，因为有理有穷 idèle 端的 \(\vartheta^{p-1}\) 平凡：惰性及互反也可用反循环性 \(\vartheta^{p-1,c}=\vartheta^{1-p}\) 和有理局部标量检查（\(p\) 处为 \(\mathbf F_p^\times\)，二三处为上述共轭商，一般有理主素取值为有理数）。故 \(g\) 中心平凡，\(p\) 的诱导角色在剩余域为 \(z\mapsto[z]^{\pm(p-1)}\)，准确深零尖型，导子幂二。该 \(g\) 是准确权二新形式，有限特征零 Hecke 值在 \(\mathfrak P\) 的模 \(p\) 约化为
\[
   a_\ell(g)\equiv a_\ell(f)\qquad(\ell\nmid 6p).
\]
这由 \(\rho_{E,K,p}\vartheta^{p-1}\bmod p=\bar\rho_{E,K,p}^{\,p}\) 在同一素位，再取 CM 诱导的迹而得。这里上横线指剩余约化。二、三两处原 \(U\) 新特征值都是零（二惰水平则取有限型 sign 的 \(C_3\)-固定线），没有藉改坏素水平产生额外复本。

\(g\) 的确定四元数转移在 \(\infty\) 平凡；在 \(p\) 是 \(K_p^\times(1+\mathfrak P_B)\) 的指数二诱导，\(\mathcal O_{B,p}^\times/(1+\mathfrak P_B)=\mathbf F_{p^2}^\times\) 上两条各一次的特征正是 \([z]^{p-1},[z]^{1-p}\)（深零局部对应中的未分歧整正只改均匀化元）。按 \(G(x,a\omega)= [a]^{p-1}G(x,\omega)\) 取其中一条，正是 Serre 权 \(1-p\) 的函数。二三处和 §1.2 取同一条线，余处球形。真实双陪集是在 \(p\) 取 \(1+\mathfrak P_B\)、在其余处取前述固定紧子群，\(\infty\) 取 \(B_\infty^\times\)。所有 \(\mathsf T_\ell\) 是整数矩阵，精确 \(p\) 型由有限循环群的 \(p'\) 幂等子给，每处新线皆唯一。把系数域添所需根单位和函数值，选一 \(\mathfrak P\) 使上述 Hecke 同余成立。在该双陪集的全体整数值函数格上，用局部均匀化元将相应特征零线缩为**至少有一项值是单位**的 \(G\)。这样 \(\bar G\) 全局非零。只在值格缩放，未按某一类群轨预先定标。因此由 §1.2 有一个全局标量 \(c\ne0\) 满足
\[
                 \bar G=c(f/B_A)\quad\hbox{逐个标记点成立}.             \tag{A5}
\]
\(\mathfrak P\) 上可再乘任一剩余值为 \(c^{-1}\) 的单位使 \(c=1\)，但 (A1) 无需。此处只证明同一值格上的模 p 比较；它的 Petersson 范数将在 §3 单独作整数核验。

对 §1.1 的嵌入 \(D\hookrightarrow B\)，\(\mathcal O_{D,p}^\times\) 的剩余在 \(\mathbf F_p^\times\)，故真 \(G\) 在这局部单位上不变。其它处的 \(\widehat{\mathcal O}_D^\times\) 由原水平保持；在二惰处取的确实是 Cartan。乘算术类群上一组素于 \(6p\) 的理想后，所得双陪集点即 \(y_b\)：其沿 \(\mathbf F_p\) 运输的标架与 (A2) 相差 \(\mathbf F_p^\times\)，而 Teichmüller 权也在其上平凡。故 \(\sum G(y_b)\) 就是未除类数的普通 toric 和，(A2),(A5) 给 (A1)。在分歧 \(p\) 处，\(D_p^\times/\mathbf Q_p^\times\mathcal O_{D,p}^\times\) 的非平凡元 \(s\) 交换两不同 \(p\) 型，投向不变线的矩阵元平均为 \(1/2\)，故没有在该处用错向量。分裂二、三处的新线及惰二处 sign 线的 test 性同低权稿 §1，其余球形未歧所得 test 性是标准未歧 toric 积分，故 Waldspurger 还给复周期非零当且仅当 \(L(g,1)L(g\chi_{-p},1)\ne0\)。除二及三外，此处并未通过某个未证明的模 \(p\) 特殊值公式改变函数值格。

原符号中 \(\tau=[\rho_{E_0,K,p}]^{p-1}\)，由 \(E\) 三次扭得到
\(\psi_E\vartheta^{p-1}=\psi_0\tau\kappa_4^{-1}\)（\(p\equiv-1\bmod3\)）。
\(N=p+1\) 整除的角色中 \(\tau^{N/2}=\chi_{-p}|_{G_K}\)，因为剩余左右均为范数的二次特征且为 Teichmüller 提升。\(u=1+N/2\) 与 \(N\) 互素又 \(u\equiv1\bmod3\)，故固定 \(K\) 的圆分共轭 \(\zeta_N\mapsto\zeta_N^u\) 将 \(g\) 送到 \(g\chi_{-p}\)。这是 \(k\equiv1\bmod 3\) 的包；R1954 的原窗口取 \(k\equiv-1\bmod3\)，不能直接用它断言当前复值非零。任一复非零结论仍需进一步控制 (A1) 所用同一个函数值整格上的 \(\mathfrak P\)-整除性，才能判定原移动素数的低权局部线。



这里 \(\chi=\tau\kappa_4^{-1}\)，所以 \(g=\operatorname{AI}(\psi_0\chi)\)。两个中央值的非零已经由 R1962 §1 的最低整系数与完整 \(K\)-共轭支付；对 \(g^D=g\otimes\chi_{-p}\) 对应 \(k=1+(p+1)/2\)。下文始终保持原 \(\lambda\)，不以该特征零共轭变换证明单位性。

## 2. 真实伴随因子的精确单位

本节均沿 R1962 的同一嵌入与六挠标记。取
\(E_0(\mathbf C)=\mathbf C/\Omega_0\mathcal O_K\)，微分 \(dx/(2y)=dz\)，
以及 \(\phi=\psi_0\chi\)。所求赋值是有限 L-函数的赋值，坏因子逐个保留。

### 2.1. 真实的平方 Hecke 角色

在素于 \(6p\) 的主元上有
\[
       \phi((a))=a\,w(a)[a]^{p-1},\qquad
       w(a)=\mu(a)u_2(a)
\]
如R1962 §2。取 \(\xi=\phi^2\)。在 \(2\) 处 \(w^2\) 对剩余三阶单位非平凡，在 \(3\) 处对 \(1+\sqrt{-3}\mathcal O_{K,3}\) 的三阶商非平凡，在 \(p\) 处有限相位有阶 \(N/2>1\)。因此原 \((6p)\) 的所有坏局部 \(L\)-因子在 \(\xi\) 中均为一，有限导子的理想不变。未酉化的中心外临界点为 \(s=2\)，确切伴随自守因子是
\[
 L(\operatorname{Ad} g,1)=L(\chi_{-3},1)\,L_K(\xi,2).
\]
这由 \(\phi^c=\bar\phi=\operatorname{Nm}/\phi\) 及
\({\rm Ad}^0(\mathrm{Ind}\,\phi)=\chi_{-3}\oplus\mathrm{Ind}(\phi/\phi^c)\)
得到，含分歧处全 Euler 因子。\(L(\chi_{-3},1)=\pi/(3\sqrt3)\)；在比较完成因子的公式中应保留该实常数。

定义 \(P=\Omega_0/p,\ T_b=\Omega_0 b/6\pmod\Lambda,\ b\in(\mathcal O_K/6)^\times\)。可同时换全部 \(T_b\) 的原始生成元，仅使以下首系数乘一个根单位。置
\[
 R_2(z)=\sum_b\bar w(b)^2\wp_\Lambda(z+T_b).
\]
则实际 Eisenstein–Kronecker 续值给
\[
 \frac{L_K(\bar\xi,2)}{\Omega_0^2}=
 \frac{\bar w(p)^2}{216p^2}
 \sum_{a\in\mathbf F_{p^2}^{\times}}[a]^{-2(p-1)}R_2([a]P).       \tag{B1}
\]
证法是在 \(\Re(s)>2\) 对所有非零生成元求和后除单位数六，按类 \(6a+pb\) 分组并续到 \(s=2\)。此时复数核 \(\bar v^2/|v|^4=v^{-2}\)，格缩放给 \((\Omega_0/(6p))^2\)。第二 Eisenstein–Kronecker 续值与 \(\wp_\Lambda\) 只差同格常数；\(\sum\bar w^2=0\) 消去了该项。\(6\) 在 \(p\) 槽的 \(2(p-1)\) 次 Teich 幂为一。对所有理想取共轭置换又给 \(L_K(\xi,2)=L_K(\bar\xi,2)\)。见 [Goldstein–Schappacher, §1](https://irma.math.unistra.fr/~schappa/NSch/Publications_files/1981_CGNSchCrelle.pdf)。

### 2.2. 首项的精确单位

令
\[
 H_1(z)=\sum_b\bar w(b)^2 E_1^*(z+T_b),\qquad
 H_2(z)=\sum_b w(b)^2 E_1^*(z+T_b).
\]
坏相位和为零，故实线性修正与拟周期消去，\(H_i\) 为椭圆有理函数。\(b\mapsto-b\) 与 \(w(-1)^2=1\) 又给 \(H_i\) 为奇函数、\(H_i(0)=0\)。以 Weierstrass 加法写为固定六挠斜率的有限和，\(p>3\) 时全部在好特殊纤维整，极点均在不同 \(-T_b\)，且为简单极点。写 \(\omega=dz=dx/(2y)\)，则 \(R_2=-dH_1/\omega\)；对导数的可能常数也由权和为零消失。

在完美剩余域上的绝对 Cartier 算子满足
\[
          \mathcal C(H_1\omega)=H_2\omega.                          \tag{B2}
\]
确实其每个简单极点 \(-T_b\) 的留数取 \(p\) 次根，且 \((\bar w(b)^2)^{1/p}=w(b)^2\)；其它位置正则。故差为全局正则微分。在 \([-1]^*\) 下左右皆偶，而全局正则微分由奇的 \(\omega\) 张成；\(p\ne2\) 给差为零。

用R1962 §3 的严格 Teich 参数 \(X\) 于实际 \(p\) 挠处，\(z/X=1+O(X^M)\)。因此一切 \(<p^2\) 的项系数同于严格整 \(X\) 展开。若需在 (B2) 中用真正的剩余参数，取 \(z(t)\) 的任何整截断至 \(3p\) 次，其微分和换参至 \(2p\) 次足够。按 Cartier 取 \(z^{2p-1}\) 的系数即得
\[
 ([z^{2p-2}]R_2)^{1/p}=[z]H_2=-\sum_b w(b)^2x(T_b) \pmod{\mathfrak P}. \tag{B3}
\]
此处 \( -(2p-1)=1\) 于剩余域。用R1962 的 \(T_2=(-1,0), T_3=(-d,\delta),\ d^3=4,\delta^2=-3,\ T_6=T_2+T_3\) 取生成元。将 \(\pm b\) 配成对后写 \(z,r\in\mu_3\)，\(u=dz/r\)，则 \(w^2=zr\)，且 \(x(T_b)=r(2+u)/(1-u)\)。故
\[
 \sum_b w(b)^2x(T_b)=\frac6d\sum_{u^3=4}\frac{u(2+u)}{1-u}
 =-\frac{72}{d}.
\]
末步用 \(u(2+u)/(1-u)=-u-3+3/(1-u)\)，以及 \(\sum(1-u)^{-1}=3/(1-4)=-1\)。故 (B3) 是实际单位。

将 (B1) 在 \(X(P)\) 中展开，傅里叶平均只保留 \(2(p-1)+jM\)。\(v(X(P))=1/M\)，\(j\ge1\) 的相对项均被 \(p\) 整除。因 (B3) 给首项非零，
\[
        \boxed{ v\!\left(L_K(\phi^2,2)/\Omega_0^2\right)
                         =-2+\frac2{p+1}. }                        \tag{B4}
\]
这未以复数非零替代整单位；原谱和的坏 \(2,3,p\) 局部因子均已支付。


## 3. 四元数函数值格的本原配对和质量

沿本条 §1 的 \(B_{p,\infty}\)、真实二三标记和 \(p\)-型 \([x]^{p-1}\)。令 \(L=\mathbf Q(\mu_N)\)，在其原 \(\mathfrak P\) 将函数值整数格局部化。特征零本征线有 \(L\)-系数，因为指定型的值和全部 Hecke 本征值在 \(L\)，且该线唯一。可选 \(L\)-值 \(G\) 在 \(\mathfrak P\) 本原，即至少一个函数值为单位。\(p\equiv-1\bmod N\) 使复共轭固定此 \(\mathfrak P\)，故 \(\bar G\) 属互逆型且于同一位本原。核心结论为
\[
              \sum_x\frac{G(x)\bar G(x)}{|\Gamma_x|}
                         \in\mathcal O_{L,\mathfrak P}^{\times},     \tag{C1}
\]
这里 \(x\) 取中心已商去的实际双陪集，微分标架模 \(\mathbf F_p^\times\)；真型在这群上平凡，\(\Gamma_x\) 是其有限射影稳定子。对 \(p>37\)，\(\Gamma_x\) 无 \(p\) 元素：若有，则四元数有理代表的特征根商为本原 \(p\) 单位，迫 \(2\cos(2\pi r/p)\in\mathbf Q\)，与 \(p>3\) 矛盾。因而加权计数配对在全函数格完美。作用于标架的有限环面阶 \(p^2-1\) 为单位，配对在一对互逆型的投影间仍完美。Brandt 未归一双陪集 \(\sum_u\) 自伴，因为 \(u\) 和对偶同源互换；有理 \(\ell\) 标量作用平凡（在 \(p\) 真型其值亦为一）。

这里需要定位后**整个**模 \(p\) 空间一维。不同于只数特征线，它已由 §1.2 的 Hasse 正合列证明。以 \(S_j^Z=H^0(Z,\omega^j)\) 记固定素于 \(p\) 水平的超奇异除子截面。乘 \(B_A\) 把原型的 \(\sum_u\) 系送到 \(S_2^Z\) 的 \(T_\ell\) 系。正合列
\[
 0\to S_2(X)\to S_2^Z\to (M_{p-1}(X)/A M_0(X))^\vee\to0
\]
右箭头用 Hasse 留数对偶。反向同源将标架 \(\omega\) 送回 \(\omega/\ell\)，且沿边 \(B_A(y)=\ell B_A(x)\)，故在对偶配对中 \(\langle T_\ell u,b\rangle=\ell\langle u,T_\ell b\rangle\)。如右**广义局部化**非零，则其母空间有真实权 \(p-1\) 系 \(a_\ell(E_4)/\ell\)，因为有限维交换代数的非零局部块必含本征向量。此系统的剩余表示只能是绝对不可约的 \(\rho_{E_4,p}(-1)\)，在 \(I_p\) 有 \(\{\omega_2^{-1},\omega_2^{-p}\}\)。§1.2 已核的普通/晶体惯性描述对权 \(p-1\) 惰性要么包含平凡角色，要么为 \(\{\omega_2^{p-2},\omega_2^{p(p-2)}\}\)；两者不可能，故整个右块为零。若先在细满级提升到特征零，\(p-1>2\) 保障所需 \(H^1\) 消失，固定级的下降群阶排掉有限多个素数即可。左项 \(S_2(X)\) 是固定曲线的正则微分格，有好整数基变。\(E_4\) 在二分裂水平和三处取确切新线，二惰的 \(C_3\) 水平取深零 \(\mathrm{GL}_2(\mathbf F_2)\) 的一次 sign 线；因而在复空间只一次。选有限个素于 \(6\) 的好 Hecke 算子区分固定空间其它有限多个本征系，排有限多个结式/格指数素数后，模 \(p\) 的原广义局部块也恰为一维。

在完备局部系数环上，全 Hecke 像为有限代数，其模极大理想分块幂等可 Hensel 提升；自伴 Hecke 将上述完美配对分到互逆型的同一块。整函数格为自由格，各块为直因子，故上述一维块中的两个本原向量 \(G,\bar G\) 均生成其整线，配对必为单位。这证明 (C1)，也排除在只数本征线时可能漏掉的自同余指数。在把 (C1) 改写为 Tamagawa 测度的内积时必须另乘该水平的体积；(C1) 本身不吞并该因子。


CST Tamagawa 体积总量二，故
\(\langle G,\bar G\rangle_{\rm Pet}=2\langle G,\bar G\rangle_U/
\mathrm{mass}(X_U)\)。按中心除去的最大序质量为
\((p-1)/12\)，缩到 \(U\) 在 \(p\) 乘 \(p+1\) 而二、三处乘固定指数
（仅有两套小水平）。[Voight，最大序的质量公式 Theorems 25.1.1、25.3.15；有限水平按指数改变质量](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_25)
故 Petersson 范数在所指定的素位也是单位。

## 4. 分歧环面的测度、全部 Euler 因子及长度


由 R1962 式 (2)，\(k=1\) 的 Sha 槽为零，而 \(k=1+N/2\) 的长度为 \(\ell\)。因此同一复周期和同一素位给
\[
 v_\lambda\!\left(\frac{L(g,1)L(g\chi_{-p},1)}{\Omega_0^2}\right)
          =-\frac32+\frac2N+\ell .                              \tag{D1}
\]
两个中央值均非零。下文的伴随因子赋值是式 (B4)，并未把它当成未确定的同余理想。


原 \(y_b\) 上 \(D_p^\times\) 的哑变量嵌入使 \(s_D=\sqrt{-p}\)
换两不等的右单位权。两权分别为
\(a\mapsto[a]^{\pm(p-1)}\)。选一条权线，\(D_p\) 的单位模 \(\mathfrak P_B\)
落在 \(\mathbf F_p^\times\)，作用平凡；而 \(\pi(s_D)\) 把它送至另一权线，
与原向量正交。CST §2 (2.1) 的测度在 \(q\ne p\) 的
\(\mathcal O_{D,q}^\times/\mathbf Z_q^\times\) 上量一；
在 \(p\) 此量为 \(p^{-1/2}\)，因整格对 trace 自对偶的余因子是
\(|d_D|_p^{1/2}\)，乘法 Euler 测度消去单位比例；
在实处量二（同文 Lemma 3.14 的证明）。
故原局部未归一矩阵系数积分为 \(p^{-1/2}\)。此处
\[
 L_p(1,\chi_D)=1,\quad L_p(1,\operatorname{Ad}g)=(1+p^{-1})^{-1},
 \quad L_p(1/2,\pi_D)=1,\quad
 \beta_p=(1-p^{-1})p^{-1/2}.
\]
中间第一项来自 \(\operatorname{Ad}\pi=\chi_K\boxplus
\operatorname{AI}(\phi^2/\mathrm N)\) 的未歧二次直和项。
扭 \(\chi_D\) 在 \(K_p\) 剩余单位上为二次角色，将原 \(N\) 阶权换为
同样非平凡的 \(1+N/2\) 次权，所以基变的两项均无有限 Euler 因子。

每个 \(q\nmid6p\) 的归一 \(\beta_q=1\)，沿标准最优极大格及球面向量。
在三处 \(D\) 分裂，取沿给定三同源线的 \(K_0(27)\) 新向量；
在二分裂时沿同样选定的 \(K_0(4)\) 新向量。两处固定的超尖表示在
Kirillov 模型中均有新向量 \(W(\operatorname{diag}(y,1))=
\mathbf1_{\mathbf Z_q^\times}(y)\)（取 \(W(1)=1\)），故 split torus
泛函非零，该归一新向量真实出现。二惰时原水平为 \(C_3\) 的逆像；
\(\pi_2\) 深零符号在该 \(C_3=\mathbf F_4^\times\) 上平凡，且
\(D_2^\times/\mathbf Q_2^\times\) 全为单位商，积分非零。
§1.3 已付 \(\phi\) 在这两个坏素的实际局部分量固定。
所以 \(\beta_2,\beta_3\) 均为固定有限集合中的非零代数数，排一固定
有限素集即在此处为单位。可直接由上述 Kirillov 特征函数的积分和
不分歧二次的紧单位体积看其代数性。

\(D\) 无额外全局单位，故 \(\mathcal O_D^\times=\{\pm1\}\)，上述局部测度
给绝对 toric period \(P_{\rm ad}=(2/\sqrt p)\mathscr P\)。尤其没有类数
分母。CST 原式的完成 \(\zeta(2)\)、\(L(1,\operatorname{Ad}\pi)\)
和 \(L(1/2,\pi_D)\) 与 \(\beta_\infty\) 合并后，剩余的无穷因子为
\(L_\infty(1,\chi_D)\operatorname{vol}(\mathbf C^\times/\mathbf R^\times)
=2/\pi\)，因无穷 JL 向量为常数。又
\[
 L_{\rm fin}(1,\operatorname{Ad}g)=
            L(1,\chi_K)L_K(\phi^2,2)
          =\frac{\pi}{3\sqrt3}L_K(\phi^2,2).
\]
从 \(\zeta_{\rm fin}(2)=\pi^2/6\)，代入 CST 全局
\(\zeta(2)/(2L(1,\operatorname{Ad}\pi))\) 常数，得到
\[
 \mathscr P\,\overline{\mathscr P}=
 \frac{\sqrt3}{8}\frac{p-1}{\sqrt p}
 \langle G,\bar G\rangle_{\rm Pet}\,\beta_2\beta_3
       \frac{L(g,1)L(g^D,1)}{L_K(\phi^2,2)}.                         \tag{D2}
\]
这是一条特征零等式。所需 global (2.1)、\(\beta_v\) 及各测度均见
[Cai–Shu–Tian，第 13–14 页及 Lemma 3.14](https://arxiv.org/pdf/1408.1733#page=13)。
有限三个 \(L\) 的商是代数数，因 式 (D1)、(B4) 用同一周期。
式 (D1) 减 (B4) 得 \(1/2+\ell\)；(D2) 的 \((p-1)/\sqrt p\) 再减 \(1/2\)。
\(\lambda\) 被复共轭固定，故左边赋值为 \(2v_\lambda(\mathscr P)\)，完成式 (T1)。

§1 的整数本原比较给 \(\mathscr P\ne0\bmod\lambda\)
当且仅当 \(\mathcal T_p\ne0\)；全空间一次性保证比较标量是同一单位。
后者是实际低曲线 Heegner 迹在 \(p\) 处的第一切向非零，给真点当地非
\(p\) 倍及全局非挠。R1961 的 Gross–Zagier 公式及两次 Euler 互反遂给
式 (T2)；此处没有利用事先的解析秩一。最后令 \(t\) 为低曲线真
\(p\)-Selmer 的 \(\mathbf F_p\) 维数，\(z\) 为严格子空间维数。
[两条真局部线的 Poitou–Tate 比较](R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md)
给 \(s=\dim_{\mathbf F_{p^2}}e_{\alpha^{-1}}\operatorname{Sel}_p(E_0/H)
=2z+1-t\)，且 \(t-z\in\{0,1\}\)，\(t\) 为奇数。因此 \(s=0\)
恰当且仅当 \(z=0,t=1\)。同分量的 Mordell–Weil 秩及 \(p\) 挠均为零，
所以 \(s=0\) 等价于 \(\ell=0\)。这给出开头的代数到解析推论。


## 5. 剩余的原始问题

证明中三种单位各有独立来源：R1962 支付真 Néron–Betti 格，§2 支付伴随值的首项，§3 支付整个 Hecke 局部块上的完美配对。每一项都在同一个 \(\lambda\) 下比较；§4 的 \(\sqrt p\) 测度因子则准确消去两个中央值与伴随值之商的半整数赋值。

尚未证明的是 \(\mathscr P\) 总为 \(\lambda\)-单位，等价地 \(\mathcal T_p\) 总非零。这里的类轨和保留各点的取向与标架，不能改成无权的全部超奇异 j 之和；全局本原 \(G\) 也没有先按这个轨道总和定标。上述精确长度和逆命题不关闭全部非 CM 原曲线的 Serre 一致性量词。继续处理这个真单位问题及全域覆盖。
