# R1971：原指定 Sha、每个野层的真范数交与全层 Selmer 交替

2026-12-06；Astra-serre-272e3495-20261206。kummer 给真实野核、浅层范数、极化和深层传播，height 独核并补全部野层奇偶，root 亲核原文及整格后发表。

设 \(p\equiv11\bmod12\) 充分大，\(K=\mathbf Q(\sqrt{-3}), W=\mathbf Z_{p^2}\)，\(E=E_4^{(-p)}:y^2=x^3-4p^3\)。[R1965](R1965-original-low-weight-Fricke-orbit-and-all-prime-Heegner-rank-one.md) 给 \(\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)=1\)，并由其原秩一点生成。记 \(z=\dim_{\mathbf F_p}\ker(\operatorname{Sel}_p(E/\mathbf Q)\longrightarrow H^1(\mathbf Q_p,E[p]))\)。[R1959](R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md) 与 [R1963](R1963-original-quaternionic-period-length-and-additive-prime-converse.md) 给指定 \(a=1+(p+1)/2\) 的原槽 \(e_{\chi^{-a}}\Sha(E_0/H)[p]\) 恰有 \(W/p\)-维 \(2z\)。此处 \(H=H_{3p}\)，\(\chi=\tau\kappa_4^{-1}\)，所有剩余嵌入保持不动。取 \(K_n/K\) 为反圆分 \(\mathbf Z_p\) 扩张的 \(p^n\) 层，\(F_n=K_n^{\langle c\rangle}\) 为指定复共轭的固定域，\(F_0=\mathbf Q\)。这个具体嵌入中的 \(F_n\) 是实子域，一般并非全实；下面的系数域 \(L^+\) 才是全实域。置
\[
 Y_n=\ker\big(\mathrm{Tr}:\mathrm{Res}_{F_n/\mathbf Q}E
                         \longrightarrow\mathrm{Res}_{F_{n-1}/\mathbf Q}E\big)
   \quad(n\ge1).
\]
这个核在几何上连通。\(L=K(\mu_{p^n})\)，\(L^+=L^{\langle c\rangle}\)；后者在本处的唯一素记为 \(\boldsymbol\lambda_n\)。它定义在这条具体曲线上，未换一个只存在有理同源的整模型。则

* 对每一个 \(n\ge1\)，真 \(\boldsymbol\lambda_n\)-Selmer 维数在偶 \(n\) 恰为一，在奇 \(n\) 恰为 \(2z\)。偶层的有理 Bloch–Kato 维数恰一，Sha 的有限商为零；这一步允许可除 Sha 存在。首两层另有独立的逐项 Honda 范数证明。
* 对每个固定 \(p\) 及一切充分大的 \(n\)，\(Y_n\) 的 Sha 有限。偶 \(n\) 时 \(Y_n(\mathbf Q)\) 的 \(L^+\)-秩一，\(\Sha(Y_n/\mathbf Q)[\boldsymbol\lambda_n^\infty]=0\)。奇 \(n\) 时其秩零且
\[
       \dim_{\mathbf F_p}\Sha(Y_n/\mathbf Q)[\boldsymbol\lambda_n]=2z .
\]
此外，局部末步范数的交替本身对每一个 \(p>3\)、\(p\equiv2\bmod3\) 都成立，见第六节；原指定 Sha 的结论仍使用本题的充分大 \(p\equiv11\bmod12\)。若 \(z=0\)，全部奇层的真 \(p\)-初级 Sha 为零，其 CM 中央值非零，不限于深层。

因此若指定原槽非零，所有充分深奇野层上的这一真实群均有二维；若有任意一个充分深奇层该群为零，原槽即为零。阈值容许依赖 \(p\)。这不以 \(\mu=0\) 断言 \(\lambda=0\)，也未证明 \(z\) 恒为零。

## 1. 指定原素位与真实野扭

令 \(\delta=\chi_{-p}\)。在固定的 \(p\) 进复乘嵌入，原高秩零字符与低曲线的共轭复乘字符满足
\[
 \psi_0\chi^{a}=(\bar\psi_4\delta)\cdot\nu,\qquad
 \nu=\psi_0\tau/\bar\psi_0=\langle\psi_0/\bar\psi_0\rangle .
\]
这里 \(\psi_4=\psi_0\kappa_4\)，\(\tau^{(p+1)/2}=\delta|_{G_K}\)。角括号去掉 Teichmüller 因子。在 \(2,3\) 处，\(\bar\psi_0/\psi_0=\tau\) 在全当地乘法群成立（单位值属六次根，素元可用全局主元 \(2,\sqrt{-3}\)）；其余 \(v\nmid p\) 未歧。原 \(p\) 处 Lubin–Tate 惯性在 \(\nu\) 上的像是 \(1+p\mathcal O_{K,p}\) 的范数一部分：对数给 \(u\mapsto\log u-\overline{\log u}\) 满到 \(p W^{-}\)。\(\nu^c=\nu^{-1}\)，而 \(K\) 类数一、单位有限。因此局部互反或全局射线类群给 \(\ker\nu\) 切出的正是这条反圆分 \(\mathbf Z_p\) 塔；其各阶 \(p^n\) 角色的 \(p\) 处准确导子指数 \(n+1\)。在 \(K_n\) 上上述两 \(p\) 进 CM 表示模 \(p^{n+1}\) 相同。

\(K_n/\mathbf Q\) 为二面体；在几何点上定义 \(Y_n\) 的映射为 \(p^{n-1}\) 组各 \(p\) 个坐标求和，故核连通，维数 \(e_n=\varphi(p^n)\)。在 \(K\) 上即 Mazur–Rubin 实际的 \(I_n\otimes E\)，\(I_n=\ker(\mathbf Z[C_{p^n}]\longrightarrow\mathbf Z[C_{p^{n-1}}])\) 为准确 \(p^n\) 模块，局部作为 \(\mathbf Z_p[\mu_{p^n}]\) 的秩一理想。\(K\) 上的原 CM 整数与这些群环作用交换。特别
\(\mathcal O_{K,p}\otimes\mathbf Z_p[\mu_{p^n}]=\mathcal O_{L,p}\)
真整（未歧二次与全歧扩张），\(T_pY_n\) 为其秩一自由格。复共轭在两因子同时取共轭，故 \(L^+\subset\mathrm{End}^0_{\mathbf Q}(Y_n)\)，且 \(\mathcal O_{L^+,\boldsymbol\lambda_n}\) 真整作用在 \(T_pY_n\)。因为 \(L/\mathbf Q\) 于 \(p\) 只有一处、\(c\) 在剩余 \(K_p\) 上不平凡，\(L^+_{\boldsymbol\lambda_n}/\mathbf Q_p\) 完全分歧（度 \(e_n\)），\(L_p/L^+_{\boldsymbol\lambda_n}\) 未分歧二次。局部任一 \(\boldsymbol\lambda_n\) 素元在 \(L_p\) 的赋值一，无须假设此素理想在全局主。本文的 \(\boldsymbol\lambda_n\)-Kummer 与 Selmer 指这条实际 \(p\)-可除群上完整 \(\mathcal O_{L^+,\boldsymbol\lambda_n}\) 的条件。也可选在该素估值一、在 \(p\) 处整的全局实乘元素，清素于 \(p\) 的分母后取真同源的 \(p\)-初级核；额外素于 \(p\) 的核不改变这里的群。第四节证明这种整性，没有假定 \(\boldsymbol\lambda_n\) 为全局主理想。

对角 \(E[p]\subset\mathrm{Res}_{F_n/\mathbf Q}E\) 在迹下为零；在 \(K\) 上由 [Mazur–Rubin, Proposition 4.1, Remark 4.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf) 或直接用群环知它就是野均匀元核 \(Y_n[\boldsymbol\lambda_n]\)，两者大小均为 \(p^2\)。这个对角图在 \(\mathbf Q\) 上定义，故得到原 \(G_{\mathbf Q}\) 模 \(E[p]\)，不会因选 \(\zeta_{p^n}-1\) 引进额外二号。

## 2. 原 \(\mathbf Q_p\) 平面与全部非 \(p\) 处

Mazur–Rubin Definition 4.3、Proposition 4.4 和 Appendix A Proposition A.7 明确给 \(Y_{n,K}\) 的野素元 Kummer 像在 \(H^1(K_p,E[p])\) 上对**原 Weil Tate 配对**自正交。文中采用 \(\mathbf Z_p[\mu_{p^n}]\) 的素元；它与 \(L^+_{\boldsymbol\lambda_n}\) 的素元在 \(\mathcal O_{L,p}\) 相差单位，后者在模 \(p\) 可给 \(\mathbf F_{p^2}^\times\) 标量。真实 \(K\) 层图像对 \(\mathcal O_{K,p}\) 稳定，因此仍是同一子空间。此像为 \(\mathbf F_{p^2}\) 的一条线，并在 \(c\) 下稳定。次数二限制余限制把它的 \(c\)-固定部分识别为 \(Y_n/\mathbf Q_p\) 的真实 Kummer 像：可用 \(c\)-不变的 \(L^+\) 素元表达局地 Kummer，因 \(2\) 可逆，点格取固定与取该商交换。当地 Tate 配对在限制后只乘二。故下降所得是 R1959 二维非退化分裂对称平面 \(H^1(\mathbf Q_p,E[p])\) 中的一条自正交 \(\mathbf F_p\)-线。\(c\)-固定线在 \(K_p\) 上张成原 \(\mathbf F_{p^2}\)-线，故两条不同的 \(K_p\) 线也在 \(\mathbf Q_p\) 上不同。

在 \(q\nmid6p\) 扩张未歧且基椭圆曲线好约化，\(Y_n\) 同样好约化，真实有限像等于未歧条件。在本题原剩余表示上，\(q=2,3\) 的当地 \(H^1\) 为零（R1959），故所有标记同一。更一般地，无须这个消没： \(K\) 在二惰、三歧，塔在这两处未歧，自反 prime 的 Frobenius 在反圆分奇群中自逆，故在 \(K_n/K\) 完全分裂。MR 的末步范数公式在 \(K_v\) 上遂给与原曲线相同的 Kummer 条件，再以次数至多二限制余限制下降到 \(\mathbf Q_q\)。在 \(p\) 平面中只有两条等距线。由 R1959 的 Poitou–Tate 原像是自身正交补、维数一，已知低曲线 Selmer 恰一维且共同 strict 核维 \(z\)。所以对于每个 \(n\)，新局地线若与原低线相同，\(\dim\operatorname{Sel}_{\boldsymbol\lambda_n}=1\)；若相反，则维数 \(2z\)。这里比较的是整核的真实 Selmer。


## 2.5. 所有野层的奇偶与准确范数交

这里不预设 Sha 有限。固定 \(n\)，用 §4 在上述 \(Y_n/\mathbf Q\) 上构造的真实 \(p'\) 度极化，记 \(\mathcal O=\mathcal O_{L^+,\boldsymbol\lambda_n},\ M=L^+_{\boldsymbol\lambda_n}\)，其剩余域为 \(\mathbf F_p\)。若 \(A=\Sha(Y_n/\mathbf Q)[p^\infty]\)，令 \(D=A_{\rm div},\ C=A/D\)。\(A\) 是 cofinitely generated 的 \(\mathcal O\)-模，故某个 \(d\ge0\) 有 \(D\simeq(M/\mathcal O)^d\)，且 \(C\) 有限。Cassels–Tate 在原 \(p'\) 度极化下以可除部为核，在 \(C\) 上诱导完美交替配对。§4 的逆不同理想升格给 \(C\) 的每类 elementary divisor 偶重，故 \(\dim_{\mathbf F_p} C[\boldsymbol\lambda_n]\) 偶。乘局部素元在 \(D\) 上满，取核给正合
\[
 0\to D[\boldsymbol\lambda_n]\to A[\boldsymbol\lambda_n]\to
 C[\boldsymbol\lambda_n]\to0 .
\]
由于有理点无 \(\boldsymbol\lambda_n\) 挠，置 \(r=\operatorname{rank}_{L^+}Y_n(\mathbf Q)\)，此处指张量有理数后的实乘秩。真实 Kummer 列给
\[
 \dim_{\mathbf F_p}\mathrm{Sel}_{\boldsymbol\lambda_n}
   =r+d+\dim_{\mathbf F_p}C[\boldsymbol\lambda_n],\qquad
 \dim_M H_f^1(\mathbf Q,V_{\boldsymbol\lambda_n}Y_n)=r+d .
\]
第二式可把全 \(p^\infty\) Kummer 正合列作 Tate 模后张量 \(M\) 得到，局部 Bloch–Kato 有限部分是阿贝尔簇的有理 Kummer 像，坏约化处亦成立；也是下面原文 Theorem D 所写的秩加原 Sha 余秩。这里并未用 Mordell–Weil 秩等于解析秩。

§5 识别真实表示为平凡中心特征的权二 CM 新形式的指定 \(\boldsymbol\lambda_n\) 表示，且每个 \(n\ge1\) 其根号为 \((-1)^{n+1}\)。[Nekovář, *Compatibility of arithmetic and algebraic local constants II*, Theorem C = 8.7](https://webusers.imj-prg.fr/~jan.nekovar/pu/tame.pdf) 因 \(p\) 奇遂给 \(r+d\equiv n+1\bmod2\)。在 §2 的两个候选 \(1,2z\) 中，准确值从而为
\[
 \dim_{\mathbf F_p}\mathrm{Sel}_{\boldsymbol\lambda_n}(Y_n/\mathbf Q)
 =\begin{cases}1&n\ \text{偶},\\2z&n\ \text{奇}.\end{cases}
\]
由 MR Proposition 5.2，\(F=K_p,\ U_j=(K_j)_p\) 时，\(E(F)\cap N_{U_n/U_{n-1}}E(U_n)\) 在 \(p\)-完成后对每个偶 \(n\) 恰为 \(E(F)^\wedge_p\)，对每个奇 \(n\) 恰为 \(pE(F)^\wedge_p\)。§3 对首两层给逐项独立的当地计算。对每个偶层，还有 \(r+d=1,\ C=0\)。对每个奇层，若 \(z=0\) 则 \(r=d=0,\ A=0\)；[Burungale–Tian, Theorem 3.1](https://arxiv.org/pdf/2506.03465) 在任意 \(p\) 处对偶权 CM 新形式的秩零逆定理还给所有这些原始野角色中央值非零。因此任何一个奇野层的真正中央零值便迫指定原槽非零，包括浅层。这一蕴含没有断言存在这样的奇野层。

## 3. 两个浅野层的真实范数

记 \(F=K_p,\ U_j=(K_j)_p,\ s^2=-p,\ Q=p^2\)，以下 \(v(p)=1\)；\(\mathfrak p_j\) 是 \(U_j\) 的极大理想。Mazur–Rubin Proposition 5.2 把两条 \(F\) 上局部 Kummer 线的交识别为
\[
 \big(E(F)\cap N_{U_n/U_{n-1}} E(U_n)\big)/pE(F).
\]
高层用的是最后一步的范数。\(E(U_j)^\wedge_p\) 经二扭等于 \(E_4(U_j(s))^{-,\wedge}_p\)。\(E_4\) 为好超奇异，剩余域为 \(\mathbf F_{p^2}\)，约化点群阶为 \((p+1)^2\)，素于 \(p\)，因而可全在形式群上计算。其 \(W\)-形式群的 \([-p]\) 模 \(p\) 是绝对 \(p^2\)-Frobenius（好模型在 \(\mathbf F_p\)，迹零的 Cayley–Hamilton）。Lubin–Tate 同构定理容许取定义于 \(W\) 的严格参数，使形式对数为
\[
 \ell(t)=\sum_{i\ge0}t^{Q^i}/(-p)^i .
\]
确实此 Honda 对数满足 \(\ell(t)=t+\ell(t^Q)/(-p)\)；形式群函数方程引理给整 \(W\)-模且其 \([-p]\equiv t^Q\bmod p\)，故与上述真形式群严格同构。在该参数中 \([-1]t=-t\)。\(U_j(s)\) 的绝对分歧指数是 \(2p^j\)，\(j=0,1\) 时小于 \(Q-1\)。对这些域的整个极大理想，对数是带一次项一的等距双射（各高项为严格压缩）。取反不变部分便得到 \(E(F)^\wedge_p\) 的对数格 \(s\mathcal O_F\)，以及 \(E(U_1)^\wedge_p\) 的格 \(s\mathfrak p_1^{-(p-1)/2}\)。

\(U_1/F\) 的不同指数为 \(d_1=2(p-1)\)。迹理想公式为 \(\operatorname{Tr}_{V/U}(\mathfrak p_V^b)=\mathfrak p_U^{\lfloor(b+d)/[V:U]\rfloor}\)（由逆不同的迹对偶即得）。所以第一层范数在基格上准确等于 \(p s\mathcal O_F\)。第一层两线交零；第二节给 \(\dim\mathrm{Sel}_{\boldsymbol\lambda_1}=2z\)。

第二层的绝对不同指数由各角色准确导子给
\[
 d_2=2(p-1)+3(p^2-p)=3Q-p-2,\quad
 d_{21}=d_2-pd_1=Q+p-2 .
\]
\(U_2/U_1\) 的低分歧跃点为 \(p+1\)。固定一个 \(U_2\) 素元 \(\pi\)，其在 \(F\) 的 Eisenstein 极小式为 \(X^Q+\sum_{i=0}^{Q-1}a_i X^i\)。因为 \(\mathcal O_{U_2}=\mathcal O_F[\pi]\)，导数赋值为 \(d_2\)（此一句采用 \(v_{U_2}(\pi)=1\)）。导数中非零各项的赋值 \(Qv(i a_i)+i-1\)（置 \(a_Q=1\)）模 \(Q\) 两两不同，故每项都至少 \(d_2\)。若 \(1\le i<Q-p\)，\(p\nmid i\) 时立即有 \(v(a_i)\ge2\)；\(p\mid i\) 时 \(i\le Q-2p\)，若 \(v(a_i)=1\) 总赋值至多 \(3Q-2p-1<d_2\)。因此
\[
  \pi^Q/p=c+O(v\ge1-1/p),\qquad c=-a_0/p\in\mathcal O_F^\times .
\]
取反不变参数 \(t=s\pi^{-(Q-1)/2}\)，\(v(t)=1/(2Q)\)。于是 \(t^Q/s=(-p/\pi^Q)^{(Q-1)/2}\) 与固定单位 \(c'=(-1/c)^{(Q-1)/2}\) 的差有赋值至少 \(1-1/p\)。若 \(\sigma\ne1\) 在最后分歧群，\(v(\sigma t/t-1)\ge(p+1)/Q>1/p\)，两次 \(p\) 次方的二项估计给 \(v((\sigma t/t)^Q-1)>2\)。所以 \(\operatorname{Tr}(t^Q)/p-t^Q\) 的赋值 \(>v(s)+1\)。另一方面迹理想公式给
\[
 \operatorname{Tr}(t)\in s\mathfrak p_1^{(p+1)/2},
 \qquad \left\lfloor\frac{-(Q-1)/2+d_{21}}p\right\rfloor=(p+1)/2 .
\]
\(i\ge2\) 对数项的赋值至少 \(Q/2-2\)，足够忽略。由于 \(1-1/p>(p+1)/(2p)\)，得到真实范数的准确首项
\[
 \operatorname{Tr}\ell(t)\equiv -s c'\pmod{s\mathfrak p_1^{(p+1)/2}}.
\]
右端的误差格等于 \(p\ell(E(U_1)^\wedge_p)\)，而 \(pE(U_1)\subset N E(U_2)\)。故可以校出准确基点 \(-s c'\)，再利用 \(W\) 作用得到整个基格 \(s\mathcal O_F\)。这里野层的积分同构未用深层对数的满射，只在 \(U_2(s)\) 取一个真形式点并对其作范数。第二层两线遂重合，给 \(\dim\mathrm{Sel}_{\boldsymbol\lambda_2}=1\)。


## 4. 这条整模型上的有理极化与分歧系数的交替配对

令 \(P_0:Y_n\to Y_n^\vee\) 为限制标量上的乘积主极化限制到该连通子簇所得的有理极化。群环的循环置换保持乘积极化，故 Rosati 在其循环根上为取逆，在原椭圆曲线 CM 域上为复共轭。因此在 \(L\) 上恰为同时共轭，\(L^+\) 上恒等。令 \(T=T_pY_n\)，对 \(P_0\) 的整 Tate 交替迹型取对偶 \(T^\#\)。由 \(L\) 共轭自伴、\(\mathcal O_{L,p}\) 真整及 \(T\) 秩一，\(T^\#=\mathfrak p_L^b T\)，其中 \(b\) 可为负数。因为 \(L_p/L^+_{\boldsymbol\lambda_n}\) 未歧，弱逼近可在**同一个全局子域** \(L^+\subset\mathrm{End}^0_{\mathbf Q}(Y_n)\) 选 A，使 \(v_{\boldsymbol\lambda_n}(A)=b\) 且 A 在所有实处正。Rosati 正锥给 \(P_0 A\) 为有理系数的极化，其 \(p\) 格对偶为 \(A^{-1}T^\#=T\)。这也可由实分解逐行观察：A 在每个共轭实分量将正 Hermitian 型乘正数。

清其余分母只需乘素于 \(p\) 的整数。确实先取 \(p^h d\,P_0 A\) 为整同态（\(p\nmid d\)）。因 \(P_0 A\) 的 Tate 格已自对偶，这个同态在 \(T_p\) 上可除 \(p^h\)，故杀几何 \(Y_n[p^h]\)。在特征零由商 \([p^h]\) 唯一整因子分解并下降回 \(\mathbf Q\)，得到 \(d P_0 A\) 真有理极化且度素于 \(p\)。同一论证也说明在 \(p\) 格上整的有理自同态位于 \(\mathrm{End}_{\mathbf Q}Y_n\otimes\mathbf Z_{(p)}\)；取闭包得完整系数整数环。Mazur–Rubin 的一般范数核未必有 \(p'\) 度极化；这里全局实乘和未歧二次是实际所用条件。

当 \(\Sha(Y_n/\mathbf Q)\) 有限时，由这个极化在其完整 \(p\)-初级上得到完美交替 Cassels–Tate 配对，且对 \(\mathcal O=\mathcal O_{L^+,\boldsymbol\lambda_n}\) 均衡。为支付完全分歧的不同理想，对 \(x,y\) 把 \(a\mapsto\langle ax,y\rangle\) 视为
\[
 \mathrm{Hom}_{\mathbf Z_p}(\mathcal O,\mathbf Q_p/\mathbf Z_p)
    =(L^+_{\boldsymbol\lambda_n})/\mathfrak D^{-1} .
\]
等号是局部域迹，其核正是逆不同理想。乘一个不同的生成元即识别为 \(L^+_{\boldsymbol\lambda_n}/\mathcal O\)。这样产生的 \(\mathcal O\)-双线性配对仍完美。对任意 \(a\) 都有 \(\langle ax,x\rangle=\langle x,ax\rangle=-\langle ax,x\rangle=0\)（\(p\) 奇），故真的交替。有限 DVR 模的完美交替型使各 elementary divisor 偶重：取最大阶元，以完美性取满阶配对元，劈出相同阶的两份循环模，递归取正交补。因此 \(\dim_{\mathbf F_p}\Sha(Y_n/\mathbf Q)[\boldsymbol\lambda_n]\) 偶。只知群阶为平方不足以推出这一步。

## 5. 所有充分深野层及其反馈

令 \(\rho\) 恰为 \(p^n\) 阶的野角色，\(\phi=\psi_4\delta\)。\(\mathrm{AI}_{K/\mathbf Q}(\phi\rho)\) 是权二、中心特征平凡的新形式。区分同一复乘方向的所有 \(\rho\)：若两个诱导相同，则在 \(K\) 上要么 \(\phi\rho=\phi\rho'\) 给 \(\rho=\rho'\)，要么等于另一者的复共轭 Galois 角色，后者的两个无穷型相反而不可能。固定 \(K\) 的全部系数自同构在这些原始野角色上传递。对应 \(e_n\) 个不同的诱导，其 Hecke 特征值在 \(L^+\)（在裂素为一对复共轭值之和）；所以一个包的真实系数域正是 \(L^+\)，次数 \(e_n\)。几何群环格所给 \(Y_n\) 的 \(\ell\)-进表示上，限制至 \(K\) 是全部 \(\phi\rho,\bar\phi\rho\) 之和，复共轭成对交换，两两组成以上诱导。因此 \(Y_n\) 与这个完整模新形式包的阿贝尔簇在 \(\mathbf Q\) 同源。此处同源仅用于秩与 Sha 的有限性；整剩余维数始终在前面固定 \(Y_n\) 上。

[Jia, Acta Arith. 224 (2026), 99–116](https://doi.org/10.4064/aa241210-23-10) 的中心阶定理，亦即 [Li–Xu, Theorem 1.1](https://arxiv.org/pdf/2502.12648)，给每个固定 \(p,\phi\) 的所有充分深原始 \(\rho\) 的中心阶恰等于根号所强迫的零或一。后者 Lemma 3.8 与 Theorem 3.12(ii) 于惰性 \(p\) 给根号比 \((-1)^{n-j+1-f(\phi_p)}\)（野导子大于固定导子）。这里 \(K\) 类数一故 \(j=0\)，\(\psi_4\) 在 \(p\) 处未歧，\(\delta\) 的当地导子指数一，故 \(f(\phi_p)=1\)，每个 \(n\ge1\) 的野导子 \(n+1\) 真较大。低曲线本身根号负，由 R1965。故 \(W(\phi\rho)=(-1)^{n+1}\)。[S. Zhang, Annals 153 (2001), Theorem A](https://arxiv.org/pdf/math/0101269) 对中心特征平凡权二新形式且 \([F:\mathbf Q]\) 奇的分支直接给全 \(\Sha\) 有限及 Mordell–Weil 整秩为新形式系数次数乘中心阶；这里 \(F=\mathbf Q\)。足够深时 \(Y_n(\mathbf Q)\) 的 \(L^+\)-秩 \(r_n\) 因而在偶 \(n\) 为一，奇 \(n\) 为零。

由原不可约 \(E[p]\) 得 \(Y_n(\mathbf Q)[\boldsymbol\lambda_n]=0\)，局部化的 Mordell–Weil 商维数为 \(r_n\)。配合 \(\boldsymbol\lambda_n\) Kummer 正合列和第四节，第二节得到的两个候选值 \(1,2z\) 中，真实值模二恰是 \(r_n\)。故偶深层取一，\(\Sha[\boldsymbol\lambda_n]=0\)，进而整个 \(p\)-初级为零。奇深层取 \(2z\)，全由有限 \(\Sha[\boldsymbol\lambda_n]\) 贡献。这给定理及其反推。若 \(z=0\)，第一层自身 \(\boldsymbol\lambda_1\)-Selmer 已为零，于是第一层 Mordell–Weil 秩和整个 \(p\)-初级 Sha 也为零。若 \(z=1\)，每个充分深奇层有模 \(\boldsymbol\lambda_n\) 二维 Sha；这些不同野角色在该素元下约化重合，单凭这种传播不能推出某个 Iwasawa \(\mu\) 不为零。全称 \(z=0\) 及最初 Serre 异常的全覆盖仍开放。


## 6. 不要求 \(p\equiv11\bmod12\) 的准确当地范数

这一节仅放宽当地范数命题的范围。令任何 \(p>3\) 在 \(K=\mathbf Q(\sqrt{-3})\) 惰，即 \(p\equiv2\bmod3\)，仍取 \(E:y^2=x^3-4p^3\)、\(F=K_p\)、\(U_n=(K_n)_p\)。则在完整椭圆点群中
\[
 E(F)\cap N_{U_n/U_{n-1}}E(U_n)=
 \begin{cases}
 E(F),&n\text{ 偶},\\
 pE(F),&n\text{ 奇}.
 \end{cases}                                                    \tag{6.1}
\]
不要求原低曲线的 Selmer 一维，也不要求 \(p\) 充分大。

第一、四节的真核和 \(p'\) 极化对这些 \(p\) 完全相同。\(E[p]\) 在 \(p\) 惯性的两个特征是原好超奇异的 \(\omega_2,\omega_2^p\) 乘同一二次特征。因 \(p>3\)，均非平凡，故 \(H^0(\mathbf Q_p,E[p])=0\)。当地对偶和 Euler 特征给 \(H^1(\mathbf Q_p,E[p])\) 为二维分裂对称平面；原及新 Kummer 条件是它的两条可能的等距线。原 \(\mathbf F_{p^2}\) 线上半线性下降仍给这些真 \(\mathbf F_p\) 线。

非 \(p\) 条件仍相同。特别 \(2,3\) 在 \(K_n/K\) 的分解已在第二节独立证明，适用于 \(p\equiv5\bmod12\) 时原二扭在二处分歧的情况。令 \(s\) 为原曲线的实际 Selmer 维数、\(s_n\) 为新核的实际 Selmer 维数；不预定 \(s\)。共同 relaxed 全局像在 \(p\) 平面自正交，因而是一条线。若两个有限条件相同则 \(s_n=s\)；若不同，则其中恰有一个包含该像，所以两维数恰差一。它们同奇偶当且仅当当地线相同。

对原 \(E\) 和实际 \(Y_n\) 分别用第2.5节的可除部与有限商论证，剩余 Selmer 维数同奇偶于其有理 Bloch–Kato 维数。Nekovář 的**全局** Theorem C=8.7 对两个权二平凡中心形式都适用；这里没有给野角色套用带 tame 前提的当地 Theorem A。Li–Xu 的根号比为
\[
 W(\phi\rho)/W(\phi)=(-1)^n,
\]
因为仍有 \(j=0\)、\(f(\phi_p)=1\) 和 \(f(\rho_p)=n+1\)。于是 \(s_n\equiv s\pmod2\) 恰在偶层，当地线恰在偶层相同。半线性下降保证这也判定 \(F\) 上的整 \(\mathbf F_{p^2}\) 线；MR Proposition 5.2 遂给（6.1）模 \(pE(F)\) 的版本。

最后 \(pE(F)\) 始终包含于末步范数像：把一个基点视为 \(U_{n-1}\) 点，其范数是 \(p\) 倍。点群的素于 \(p\) 部分上乘 \(p\) 为自同构，故其全部已经是范数。于是 \(p\)-完成所得的等式正是完整群的（6.1）。

## 7. 边界与下一项实际输入

原指定槽由 \(z\) 精确控制；本结论没有判定 \(z\) 恒为零。若 \(z=1\)，深奇层中二维的 \(\boldsymbol\lambda_n\)-核，其最小群阶成本是 \(p^2\)，除以整个系数轨的次数 \(\varphi(p^n)\) 后仅为 \(2/\varphi(p^n)\) 的赋值成本。因此无穷多层传播不和 R1969 的原 tame 轨平均相矛盾，也不推出 Iwasawa \(\mu>0\)。低权原点的首个当地非 \(p\) 整除仍需独立证明。

全部外部调用均按实际假设使用：MR 的原 Weil 配对和末步范数，Nekovář 的全局奇偶定理，Li–Xu 对准确导子指数的根号公式，Rohrlich–Jia 对固定 \(p\) 的充分深非消没，Zhang 在基域 \(\mathbf Q\) 的整 Sha 有限性，以及 Burungale–Tian 对 CM 偶权形式的秩零逆定理。没有把有理同源上的整 Selmer 模替换为本文固定的整核，也没有移动原剩余嵌入。全题的全部原 \(E/\mathbf Q\) 覆盖仍未完成。

