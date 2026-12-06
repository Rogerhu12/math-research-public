# R1973：原低曲线整座反圆分塔的普通 Selmer、单一严格参数及有限 Sha 双循环

2026-12-06；Astra-serre-272e3495-20261206。kummer 构造，height 独核全塔控制与自伴配对，root 逐项复核。

沿用 [R1965](R1965-original-low-weight-Fricke-orbit-and-all-prime-Heegner-rank-one.md) 与 [R1971](R1971-original-Sha-and-exact-anticyclotomic-wild-layer-Selmer-alternation.md) 的假设。\(K=\mathbf Q(\sqrt{-3})\)，\(p\equiv11\bmod12\) 充分大，\(E=E_4^{(-p)}\)，\(k=\mathbf F_{p^2}, W=\mathbf Z_{p^2}\)。\(K_n/K\) 为反圆分 \(\mathbf Z_p\) 塔 \(K_\infty\) 的 \(p^n\) 层，\(F_n=K_n^{\langle c\rangle}\)，其中 \(c\) 是指定复共轭。写 \(S_n=\operatorname{Sel}_p(E/K_n)\)，\(R_n,B_n\) 分别是只在 \(p\) 处将 Kummer 条件换为零或全 \(H^1\) 而得的严格或放宽群。设 \(z=\dim_{\mathbf F_p}\ker(\operatorname{Sel}_p(E/\mathbf Q)\to H^1(\mathbf Q_p,E[p]))\)，则 \(z\in\{0,1\}\)。[R1959](R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md)、R1965 给原指定对偶 \(\Sha\) 槽模 \(p\) 的 \(k\)-维为 \(2z\)。

**结论。** 在每个 \(n\ge1\)，普通原椭圆曲线群 \(\operatorname{Sel}_p(E/F_n)\) 对下面定义的自伴算子 \(U\) 准确有 \(1+z\) 个模 \(p\) Jordan 块。若 \(z=0\)，则
\[
 \dim_{\mathbf F_p}\operatorname{Sel}_p(E/F_n)
     =1+\sum_{\substack{1\le j\le n\\2\mid j}}\varphi(p^j),\qquad
 \Sha(E/F_n)[p^\infty]/\Sha(E/F_n)[p^\infty]_{\rm div}=0 .
\]
对任意 \(z\)，若该有限商非零，它在 \(\mathbf Z_p[U]\) 上为两个同构循环模之和 \((\mathbf Z_p[U]/I_n)^2\)，这里 \(I_n\) 是该实际有限模的湮灭理想，且此时 \(z=1\)。第一层上准确有
\[
 z=0\quad\Longleftrightarrow\quad
 \dim_{\mathbf F_p}\operatorname{Sel}_p(E/F_1)=1
 \quad\Longleftrightarrow\quad
 \operatorname{rank}E(F_1)=1,\quad \Sha(E/F_1)[p^\infty]=0 .
\]
若 \(z=1\)，该维数至少为三。另有单个 \(d\in\mathbf Z_{\ge0}\cup\{\infty\}\)，\(d=0\) 恰当且仅当 \(z=0\)，使所有 \(n\ge0\) 有 \(\dim_k R_n=\min(d,p^n)\)，\(\dim_k B_n=p^n+\min(d,p^n)\)。这些是原椭圆曲线在域上的群，不需要其分解因子的整同源分裂。

## 1. 各层限制及准确的不变数

记 \(\Gamma_n=\operatorname{Gal}(K_\infty/K_n)\)，\(V=E[p]\)。\(V\) 在 \(K_p\) 上有非平凡素于 \(p\) 的驯惯性特征：原 CM 角色的一级基本特征乘二扭的二阶特征仍有阶大于二。其在所有全歧 \(p\)-次幂层的限制仍非平凡。因此对全部 \(n\) 的当地及全球都有 \(V^{G_{K_n}}=V^{G_{(K_n)_p}}=0\)，对无限层亦然。膨胀限制给全 \(H^1\) 从底层向任一上层不变部分的同构，局部 \(p\) 亦如此。\(q\nmid6p\) 时塔未歧，良约化的未歧有限条件用惯性检验，限制的逆像相同。\(2,3\) 在此塔全分裂，因为其在 \(K\) 的唯一素位由 \(c\) 固定而在奇反圆分群的 Frobenius 等于自己的逆；当地条件无变动。故严格群和放宽群满足整塔精确限制控制，\(R_m=R_n^{\operatorname{Gal}(K_n/K_m)}\)，同样 \(B_m=B_n^{\operatorname{Gal}(K_n/K_m)}\)，也可取 \(n=\infty\)。

\(c\) 在 \(k\) 上为非平凡域自同构。次数二限制余限制、两处真实局部 Kummer 在取不变后下降、及有限域半线性下降给 \(\dim_k R_0=z,\ \dim_k B_0=1+z\)。第二式也可从 PT 的局部全像是自己正交补得出；在 \(K_p\) 的 \(H^1\) 为 \(k\)-二维。以上张量结构用 \(k\otimes_{\mathbf F_p}H^1(\mathbf Q,V)\to H^1(K,V)\) 的半线性下降，在 \(\mathbf Q\) 上没有增添非有理 CM 作用。

对通常有限 Kummer，由局部 Tate 对偶，若总点范数 \(N_{(K_n)_p/K_p} E((K_n)_p)\subset pE(K_p)\) 在完成后成立，则 \(H^1(K_p,V)\) 的**全部**类限制到上方都为有限类：其与上方任一 Kummer 类的配对等于底下与该点范数的配对。上方有限类是自己的正交补。R1971 §3 用 \([-p]\) 的 Honda 对数及首层不同指数  \(2(p-1)\) 给首层范数恰 \(pE(K_p)^\wedge_p\)。每个 \(n\ge1\) 的到基域总范数都经该首层范数分解。所以
\[
 S_n^{\operatorname{Gal}(K_n/K)}=B_0 .
\]
这里所用总范数只为第一层当地计算的复合，不以整塔上的未证局部控制代替范数。由此 \(S_n\) 作为 \(k[T]/(T^{p^n})\)-模准确有 \(1+z\) 个 Jordan 块；\(T=\gamma-1\)，\(\gamma\) 是该循环群生成元。全局模的限制及局部点的范数系两个相反方向的操作，所用对偶以原 Weil 配对给出。

## 2. 真实域上的自伴作用与有限商

取 \(\xi=\sqrt{-3}\in\mathrm{End}_K(E)\)，置 \(U=\xi(\gamma-\gamma^{-1})\)。\(\xi^c=-\xi,\ c\gamma c=\gamma^{-1}\)，所以 \(U\) 保持 \(c\)-不变部。对 \(E\) 的主极化，\(\xi^\dagger=-\xi\)，群作用保持 Cassels–Tate 配对，\(\gamma^\dagger=\gamma^{-1}\)；又 \(\xi\) 和 \(\gamma\) 交换，故 \(U^\dagger=U\)。这个算子在 \(E(K_n)\)、Kummer 正合列、\(\Sha(E/K_n)[p^\infty]\) 及其可除部上真整。经次数二限制余限制，其在 \(c\)-不变部上的作用定义在 \(F_n\) 的相应群；当地亦如此。Cassels–Tate 在限制后乘二，故 \(U\) 对 \(F_n\) 的原配对亦自伴。此处不要求 \(F_n/\mathbf Q\) 正规。

在 \(k[T]/T^{p^n}\) 中 \(U=\bar\xi T(2+T)/(1+T)\)，与 \(T\) 差一单位，且生成同一个截断代数（形式幂级数换元的线性系数 \(2\bar\xi\ne0\)）。半线性下降给 \(k\otimes_{\mathbf F_p}\operatorname{Sel}_p(E/F_n)=S_n\)，并同 \(U\) 交换。因此 \(F_n\) 上真实 Selmer 群对 \(U\) 的 Jordan 块数亦为 \(1+z\)。

写 \(A_n=\Sha(E/F_n)[p^\infty],\ D_n=(A_n)_{\rm div},\ C_n=A_n/D_n\)。有限群 \(C_n\) 上有完美交替 Cassels–Tate 配对，\(U\) 自伴。因为 \(pD_n=D_n\)，\(C_n[p]\) 是 \(A_n[p]\) 的商，后者又是 \(\operatorname{Sel}_p(E/F_n)\) 的商。故 \(C_n[p]\) 至多有 \(1+z\) 个 \(\mathbf F_p[U]\) 生成元。完美性将 \(C_n/pC_n\) 与 \(C_n[p]\) 的对偶识别，而两者对自伴 \(U\) 的 Jordan 块尺寸相同，故以同样多的元提升即可在 \(\mathbf Z_p[U]\) 上生成 \(C_n\)：对有限 \(p\)-群反复乘 \(p\) 即得此 Nakayama 结论。任意 \(x\in C_n\)，\(\mathbf Z_p[U]x\) 为各向同性模，因为对每个自伴 \(a\) 有 \(\langle ax,x\rangle=-\langle ax,x\rangle=0\)，\(p\) 奇。若 \(z=0\) 则整个 \(C_n\) 循环，完美性迫它为零。若 \(z=1\) 且 \(C_n\ne0\)，取两个生成元 \(x,y\)，其两循环子模相交在配对根，故直和。若 \(ax=0\)，则 \(\langle ay,bx\rangle=\langle y,bax\rangle=0\) 对所有 \(b\) 成立，同时 \(ay\) 与整个 \(\mathbf Z_p[U]y\) 正交，故 \(ay=0\)。反向同理，于是两循环模同构。这里给的是实际有限商的结构，允许某些浅层有未知的可除 Sha 部。

R1971 §2.5 给全部 \(j\) 上的真实 \(\boldsymbol\lambda_j\) 余秩：若 \(z=0\)，偶 \(j\) 恰一，奇 \(j\) 为零。由 \(\mathrm{Res}_{F_n/\mathbf Q}E\) 在有理同源范畴分解为 \(E,\ Y_1,\ldots,Y_n\)，可加总**有理** Bloch–Kato 维数，每个 \(j\ge1\) 的系数次数为 \(\varphi(p^j)\)，底曲线维一。故当 \(z=0\) 时 \(F_n\) 上整 \(p^\infty\)-Selmer 的 \(\mathbf Z_p\)-余秩是所列 \(1+\sum_{2\mid j}\varphi(p^j)\)。由于 \(C_n=0\) 且无有理 \(p\) 挠，该数也就是普通 \(\operatorname{Sel}_p(E/F_n)\) 的维数。尤其 \(n=1\) 维一，已知底曲线有无限阶有理点，故 \(F_1\) 秩恰一、\(A_1=0\)。反之 \(z=1\) 时 \(n=1\) 至少两块；整数维实际上为奇，因为第一个 \(Y_1\) 的贡献为偶数 \(\varphi(p)\) 倍、底为一，有限商的 \(p\) 核由其完美交替型也为偶维。所以至少三，得到上述真等价。


## 3. 整座塔上的一个严格群参数

令 \(R_\infty=\varinjlim R_n,\ B_\infty=\varinjlim B_n\)，限制映射均单射。取 \(k\)-线性 Pontryagin 对偶（定一个 \(k\to\mathbf F_p\) 的非零迹泛函即可）及 \(\Lambda=k[[T]],\ T=\gamma-1\)。控制同构 \(R_\infty^{\Gamma_n}=R_n\) 给 \(R_\infty^\vee\) 的最小生成元数恰 \(z\)。拓扑 Nakayama 适用，因为它是有限维离散空间的逆极限、余不变有限：例如提升模 \(T\) 的基，余商若非零便有不变元非零的有限离散对偶，矛盾。因此 \(R_\infty^\vee\simeq \Lambda/(T^d)\)，记 \(d=0\) 时右端零，\(d=\infty\) 时为自由 \(\Lambda\)。在特征 \(p\) 有 \(\gamma^{p^n}-1=T^{p^n}\)，从而
\[
 \dim_k R_n=\min(d,p^n).
\]
\(K_n\) 在 \(p\) 的单一局部域的 \(H^1(-,V)\) 的 \(k\)-维为 \(2p^n\)：当地 \(H^0\) 及其 Weil 对偶不变部皆为零，由局地 Euler 特征即得。全局放宽群在该处的像是自己的正交补（别处均取自对偶有限条件），故 \(B_n/R_n\) 的 \(k\)-维为 \(p^n\)。由于 \(B_\infty^\vee\) 最小生成元数 \(1+z\)，在这个 DVR 上
\[
 B_\infty^\vee \simeq \Lambda\oplus\Lambda/(T^d).
\]
可直接由每个 \(T^{p^n}\) 商维数确认：当 \(d<\infty\)，极限斜率为一，若 \(z=1\) 剩一循环挠模且其最终长度为 \(d\)；当 \(d=\infty\)，斜率二等于生成元数。

普通 Kummer 群的直接极限亦为 \(B_\infty\)。所需的是对每个固定底层 \(m\)，足深以后 \(N_{(K_n)_p/(K_m)_p} E((K_n)_p)^\wedge_p\subset pE((K_m)_p)^\wedge_p\)。下面把深度付清。记 \(U_n=(K_n)_p,\ v(p)=1,\ s^2=-p,\ Q=p^2\)。在 \(U_n(s)\) 上的扭反部只涉及好超奇异形式群（约化群阶 \((p+1)^2\)）。取 R1971 §3 的严格 Honda 参，任意该盘的 \(t\) 有 \(v(t)\ge1/(2p^n)\)，故
\[
 v\!\left(\ell(t)\right)
 \ \ge\ \min_{j\ge0}\{p^{2j}/(2p^n)-j\}
 \ \ge\ -n/2-1 .
\]
最后估计里 \(j\le n/2+1\) 直接成立，余下 \(j\) 用指数增长。二次反号使 \(x=\ell(t)/s\in U_n\)。因各原始 \(p^j\) 阶角色准确导子 \(j+1\)，\(U_n/U_0\) 的不同指数
\[
 D(n)=\sum_{j=1}^n (j+1)(p^j-p^{j-1})
 =(n+1)p^n-1-\frac{p^n-1}{p-1}.
\]
而 \(D(n)-p^{n-m}D(m)\) 是 \(U_n/U_m\) 的不同指数。由迹理想公式，对每个 \(x\in U_n\)
\[
 v(\mathrm{Tr}_{U_n/U_m}x)
 \ \ge\ v(x)+D(n)/p^n-D(m)/p^m-p^{-m}.
\]
对上述 \(x\) 右端至少 \(n/2-O_{p,m}(1)\)。所以形式范数的对数落在固定前层 \(s\mathcal O_{U_m}\) 的任意给定深度。该固定层反部无 \(p\)-幂挠，故对数在 \(p\)-完成上单射，其像是全秩开格（深盘上的指数与对数互逆）。因此足深范数确实已落在 \(pE(U_m)^\wedge_p\)。局部 Tate 对偶随即给任何 \(B_m\) 的类限制到足深 \(K_n\) 后属于普通 \(S_n\)，严格与放宽群的控制已由第一节独立证明；此处才用深范数判定普通群的直接极限，两个步骤不循环。于是两直接极限相等。综上
\[
 \left(\varinjlim_n\operatorname{Sel}_p(E/K_n)\right)^\vee
       \simeq k[[T]]\oplus k[[T]]/(T^d).
\]
本式让原位单位等价于这个**普通原曲线**模恰为秩一自由模；若 \(0<d<\infty\)，非零原槽只产生一个有限剩余块。并无已知输入从平均或 \(\mu=0\) 独自推出 \(d=0\)。

本文使用的局部范数、\(Y_j\) 实模型以及 Li–Xu 根号与 Nekovář 的有理奇偶，见[R1971](R1971-original-Sha-and-exact-anticyclotomic-wild-layer-Selmer-alternation.md)。两条 Tate 对偶均使用原曲线极化；全部整结论在原 \(F_n,K_n\) 上取得，无须为 \(\mathrm{Res}\) 的有理分解指定 \(p'\)-同源。


## 4. 量词、来源及保留的原问题

所有层、系数嵌入、\(p\)-局部条件都从同一原 \(p\)、同一 \(E_4^{(-p)}\) 和同一反圆分塔取得。\(F_n\) 是指定复共轭的固定域，一般并非全实；本证明在该实际域上用椭圆曲线的 Cassels–Tate 配对，所需的全实域奇偶定理只用于定义在 \(\mathbf Q\) 上的真因子 \(Y_j\)，依 R1971 已付。

原 \(p\)-首项为单位，等价于 R1959/R1963 中指定原对偶 Sha 槽为零，也等价于 \(z=0\)，现在进一步等价于这里的整个普通剩余塔对偶是自由秩一 \(k[[T]]\)-模。若 \(0<d<\infty\)，允许一个真正有限的剩余块；其存在不和深奇层残余 Sha 的恒为二维冲突。\(d=\infty\) 则给两个自由分量。本文没有选择任意反例模替代真实群，只列出已经证明的真实群可能结构；尚无输入从中排除所有正 \(d\)。

局部 Tate 对偶和双 Selmer 条件的比较使用 [Mazur–Rubin, Theorem 1.4、Propositions 4.4、5.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf)。准确每层真核、\(p'\) 极化、野角色根号、全局奇偶、可除 Sha 与有理 Bloch–Kato 的关系及首层 Honda 格均已在 R1971 给出完整证明和原文出处。不同理想的迹公式在本文按导子逐层计算，未借助“好约化 CM 曲线”的 Iwasawa 定理把本条原加性二扭偷换为另一驯字符分支。仍须支付同一个原素位的 \(d=0\)，以及本题全部非 CM \(E/\mathbf Q\) 的覆盖。

