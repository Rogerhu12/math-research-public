# 任意原 Cartan 二次域的三次旋转给有理 Mordell 二扭的真三同源 Selmer 类

设 $E/\mathbf Q$ 非 CM，$p>37$ 为原非分裂 Cartan 异常素数，$K$ 为实际 Cartan 商二次域，$J=j(E)$。本稿假设 $3\parallel p+1$。置 $M=\mathbf Q(\sqrt{-3})$，令 $d$ 为 $\chi_K\chi_M$ 的平方类，$L=\mathbf Q(\sqrt d)$，$B=KM$。$K=M$ 时 $d=1,L=\mathbf Q$；其余情形 $L$ 为实二次域。定义
$$ e=\pm1,\quad e(p+1)/3\equiv1\bmod3,\qquad h=e(p^2-1)/3,\qquad D=p^eJ. $$
取 $C_D:y^2=x^3+(D/2)^2$、$P=(0,D/2)$，$\varphi:C'_D=C_D/\langle P\rangle\longrightarrow C_D$ 为商同源的对偶，$\varphi^{(d)}$ 为它的有理二扭。其核为 $\mu_3\otimes\chi_d=\mathbf F_3(\chi_K)$。则原满旋转的唯一三次商，连同实际反射，给出
$$ 0\ne z_E\in\operatorname{Sel}_{\varphi^{(d)}}\big((C'_D)^{(d)}/\mathbf Q\big). \tag{1} $$
相差非零标量的两个生成元取同一直线。全部 $K$、所有有理 $J$ 及二、三、$p$ 的所有约化型均在量词内。若 $K\ne M$，(1) 的类在 $\mathrm{Sel}_3((C'_D)^{(d)}/\mathbf Q)$ 仍非零。因此算得该实际有理曲线的 $3$-Selmer 群为零便排除原例，不需要给 $|\operatorname{disc}K|$、$J$ 分子或分母设窗口。本结论没有给所有这些变化 Selmer 群的消失；$K=M$ 的真独立第二类朗见[前稿](2026-12-07-the-original-cubic-rotation-inside-an-all-support-mordell-isogeny-selmer-group.md)。

## 一、真有理类及下降方向

项目正规化子是原旋转群 $C_{p+1}$ 与反射的二面体。投影到它的 $C_3\rtimes\{\pm1\}$ 商，并借一枚反射作分裂，得到真实的 $z_E\in H^1(\mathbf Q,\mathbf F_3(\chi_K))$；改变所选反射只改余边界。R1 的全像使它在 $K$ 上有准确阶三。在 $B$ 上对原线性标架 $\lambda:G_K\to\mathbf F_{p^2}^\times$ 它就是 $\lambda^h$，$h\equiv4\bmod6$ 且 $p-1\mid h$。用 $A_1:y^2=x^3+1$ 的同一标准 CM 方向识别 $\mu_3$，令 $c(x)=\psi_{x^4}/\psi$ 为有理立方类的 Kummer 角色；这固定抽象 $\mathbf F_3$ 的一个标记。整体倒向不影响成员资格。

$z_E$ 限制到 $L$ 后是 $\Gamma\in L^\times/L^{\times3}$，$\chi_d$ 反变，限制到 $B$ 即上述角色。$[B:K]\le2$ 故仍非零。二次限制/余限制（2 是模三单位）使得只需证明 $\Gamma$ 在 $C'_D/L$ 的每个真实 $\varphi$-Kummer 像内：在每个地方限制后若在像内，预像的迹给原类的当地次数倍，次数为一或二。$C'_D$ 可取 Mordell 曲线 $y^2=x^3-27(D/2)^2$，Kummer 函数是 $y-D/2$，总含 $\langle D\rangle$。参见 Bhargava–Elkies–Shnidman [Proposition 18、Remark 19 和 Proposition 29](https://arxiv.org/pdf/1610.05759#page=9)。$d\ne1$ 时目标 $C_D^{(d)}[\widehat{\varphi^{(d)}}](\mathbf Q)=0$（字符 $\chi_d$），同源与乘三的精确列使 (1) 单射到完整三 Selmer。

## 二、三以外素数

以下 $\beta=4p^e$ 是固定辅助 $A_1$ 的真实类，$c(\beta)=\psi^h$；其 $2,3,p$ 的计算在前稿 §一，与 $K$ 无关。

对 $q\ge5$、$q\ne p$ 且 $v_qJ>0$、$3\nmid v_qJ$，真势好惯性包含三阶射影元。在特征 $q$ 的 $j=0$ 纤维，惯性三部由 $\mu_3$ 自同构给出，Frobenius 对它作用为 $q$ 次幂，惯性本身平稳中央化。其在 $E[p]$ 上忠实；正规化子对它的共轭号正是 $\chi_K$。故 $\chi_{K,q}=\chi_{M,q}$，$L$ 在 $q$ 局部开裂。若 $q\equiv2\bmod3$，$\mathbf Q_q^\times/\mathbf Q_q^{\times3}$ 已被 $D$ 的赋值生成。若 $q\equiv1\bmod3$，两域皆裂，于每个地方可直接读取原两本征值之一。用 $k=J/(J-1728)$、$b_0=-2k$，原同 $J$ 模型与 $y^2=x^3+b_0$ 经共同的 $b_0^{1/6}$ 变换有同一个好纤维 $Y^2=X^3+1$，且同一个 Galois 下降作用。二扭在 $h$ 次后消去。故在两种局部标架上有
$$ [\Gamma]_q=[\beta b_0]_q^{\pm1}=[D]_q^{\pm1}. $$
这里 $b_0\sim2J$，因为 $1728-J$ 是 $q$ 进立方。此论证没有假定不同素上的标架可同时选正。对 $q\ge5$、$q\ne p$ 且 $3\mid v_qJ\ge0$，惯性无三部（正赋值时 $\delta_{\min}\equiv-v_qJ\bmod3$；单位时特殊 $j$ 至多为 $1728$）。$\Gamma$ 未歧且 $D$ 可重缩为单位，良约化的 Kummer 像含全未歧群。

若 $q$ 是任一极点，Tate 模是上三角而原正规化子无 $p$ 幺幂；进入 $G_K$ 后更在非分裂 Cartan，故全部为标量。$\Gamma$ 在 $B$ 的每一分解群平凡，再由二次限制回到 $L$。$\infty$ 处无三立方障碍。

二处若 $3\nmid v_2J>0$，潜好缩放判别式给真射影惯性含三阶。在特征二的 $j=0$ 纤维其射影群又在 $A_4$ 内；原正规化子的三子群特征，故射影惯性在 $N_{A_4}(C_3)=C_3$ 内，恰为温 $C_3$。Frobenius 反演它，所以 $K_2=M_2$ 未歧惰，$L$ 局部裂，$D$ 生成整个有理二进立方类群。另若非极点且 $3\mid v_2J$，$J$ 为有理二进立方，原三挠四线的三分拆域是 $M_2(\sqrt[3]{J})=M_2$。真实几何三阶元在射影三挠上非平凡，故不能进四线至三分拆的四群核；因此 $\Gamma$ 未歧。如需避免对分拆公式的引述，用三除法四次式取标准划分预解式即可，见 R2034 的三分拆论证。$D$ 重缩为二单位 $u$ 后，$C_D$ 由 $y^2=x^3+16u^2$ 的模型 $Y^2+uY=X^3$ 良约化，未歧类在像内，含 $L_w/\mathbf Q_2$ 的所有情况。

在 $p$ 处，$K_p=M_p$ 皆未歧二次（R5），故 $L$ 局部开裂。R294 (294.30)–(294.33) 给两个原指数 $B_\delta=1-\delta T/12$ 及 $pB_\delta$，$T=p^2-1$，$\delta$ 为原最小判别式赋值。$\psi$ 固定的标架下，$c(x)$ 的惯性指数是 $-2v_p(x)T/3\equiv v_p(x)T/3\bmod T$。因此两个地方的
$$ v_p(\Gamma)\equiv\pm e B_\delta\equiv\pm(e-\delta)\equiv\pm(e+v_pJ)\pmod3 . $$
这里 $eT/12\equiv1\bmod3$，$\delta=3v_p(c_4)-v_pJ$，不需要全局 CM 相同。$\mathbf Q_p$ 的单位全是立方，故 $[\Gamma]_p=[D]_p^{\pm1}$。

## 三、三处的全部局部类型

原极点不能在三（Tate 的 $q\equiv\pm1\bmod p$）。设先有非平凡的野三惯性。好纤维的真野惯性有特征 $C_3$，模 $p$ 标架与 $E[2]$ 对它均忠实。其共轭符号分别为 $\chi_K$ 与 $E[2]$ 的置换号（后者判别式平方类 $J-1728$），所以它们在全 $G_{\mathbf Q_3}$ 上相等。故在 $L_w$ 有 $J-1728=-3w_0^2$。取 $v=w_0/24$，令 $a=1-v,b=1+v$，有 $J=1728ab,\ D\sim2ab$，因为 $\beta_3=1$。原二挠三次域在 $B$ 的当地 Kummer 线为 $\langle a/b\rangle$；这是模型 $x^3-3kx-2k$ 的 Cardano 计算（前稿 §三）。同一个点 $(-ab,abv)\in C_{2ab}(L_w)$ 的下降像为 $-a^2b$，所以足以证明 $\Gamma$ 是此线的任一方向。

当 $B_{w'}/L_w$ 为真二次时，原与二挠的两个 $C_3$ 角色在惯性上相同或取逆。两者对这个二次均反圆分；消掉惯性后的未歧商必平，因为当地二次共轭固定剩余 Frobenius。二次限制单射给所要的有理类。若 $B=M=L_w$ 的当地写法不适用而 $B/L$ 在 $w$ 裂，即 $K$ 在 $\mathbf Q_3$ 裂且 $L_w=M_3$（$K=M$ 情形回到前稿），须同时验证 Frobenius。此时 $G_{\mathbf Q_3}$ 全入 Cartan，故所有 Frobenius 提升在 $E[p]$ 上中央化真野三阶 $\zeta$。在势好曲线的特殊纤维上取该提升所给的真正 Frobenius 准同源 $\pi$：可在全歧好模型上将三次幂 Frobenius 与其 Galois 下降同构复合，次数三。它与 $\zeta$ 的共轭是同一有限惯性中的元，模 $p$ 忠实故实际相等。于是 $\pi$ 落 $\operatorname{End}^0$ 中 $\mathbf Q(\zeta)$ 的中央化子，即这个二次域本身。$\pi$ 整且范数为 3，必为 $u\sqrt{-3}$，$u\in\mu_6$。同一 $\sqrt{-3}=1+2\zeta$ 在二挠恒等，在 $p$ 处其 $h$ 次亦为 1，因为其 $(p-1)$ 次为 $-1$ 而 $h/(p-1)$ 偶。$\mu_6\to\mu_3$ 的 $u\mapsto u^h=u^4$ 在二挠上恰是 $u$ 的作用（取相同的 $\zeta$ 标记）。故惯性与 Frobenius 由**同一**取向识别，消除了这个分裂地方可能出现的未歧误差。得到所需的全部 Kummer 线。

最后若无三惯性，$\Gamma$ 未歧。若 $B_{w'}/L_w$ 为真二次则未歧反圆分使之平凡。余下的裂处 $L_w=M_3$ 中，因好化分歧指数素三，$3\mid\delta_{\min}$，故 $3\mid v_3J$，可重缩 $D$ 为 $M_3$ 单位。$\mu_3\subset M_3$，该同源在目标与其源的 CM 同构下就是 $[1-\zeta]$ 的单位倍，其 Kummer 像是三次 Hilbert 配对下的自正交空间（局部 Tate 对偶，复共轭的 $1-\bar\zeta$ 与 $1-\zeta$ 相伴）。所有下降值均为单位立方类：对负赋值的点 $v(y)\in3\mathbf Z$，对整点两个因子 $y\pm D/2$ 相差单位且乘积为立方，挠点本身给单位 $D$。自正交空间包含单位子群的正交补，即未歧三次线（局部互反的单位范数判据）。故这最后一行也给真实 Selmer。这完成 (1)。

## 四、一个不随原 $p$ 重选的半数消失集

固定任何虚二次 $K\ne M$，$d>0$ 如上，取 $d_0=-432d^3$。记 $\mathcal T_K$ 为所有正整数 $u$ 使曲线 $E_{d_0,u}:y^2=x^3+d_0u^2$ 的正向三同源 $E_{d_0,u}\to E_{-27d_0,u}$ 的 Selmer 群为零。则 $\mathcal T_K$ 具有自然密度 $1/2$。对每个 $u\in\mathcal T_K$，同时对**所有** $p>37$、$3\parallel p+1$ 及所有
$$ J\in p^{-e}u\,\mathbf Q^{\times3}, $$
没有以 $K$ 为 Cartan 商的原例。因此消失集由 $K$ 决定，不因检验另一个 $p$ 而重选；$J$ 的分子分母任大。

确实，$d_0$ 和 $-27d_0$ 均非平方，前者为负，后者的平方类是 $d\ne1$。用 Koymans–Smith, *Sums of rational cubes and the 3-Selmer group*, [Proposition 1.3 (1.2)–(1.3)](https://arxiv.org/html/2405.09311v1#S1.SS1.Thmprop1) 于固定的这个整数 $d_0$ 即得恰半数的正整数参数使指定**正向**三同源 Selmer 消失。若 $D=p^eJ=u z^3$，则本稿原同源源的 Mordell 系数 $-27d^3(D/2)^2$ 与 $d_0u^2$ 差有理六次幂。其同源是相同的 CM 三同源（差单位和有理同构不改 Selmer），与 (1) 矛盾。所计参数是无条件定义的全部正整数 $u$，没有对因原曲线存在才入选的稀疏子序列套用密度公式。
