# R1353：原纵坐标的全奇角色单位关系与横纵坐标的同一提升

2026-11-29。**已证明（原完幂分支的必要关系，未排空四点）。**

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

取 [R1351](R1351-original-equal-inert-index-two-global-unit-characters.md) 的同一 \(r=p\equiv5\bmod6\) 完幂分支、同一原生成元 \(G=G_d\) 及其一个实际符号。记
\[
     S=(3d)^3,\qquad A=x(G)/(3d),\qquad B=y(G),\qquad B^2=S(A^3+1).
\]
以下在原模型 \(M=M_d:y^2=x^3+S\) 上作奇函数，\(F=L(M[p])\)，\(L=\mathbf Q(\sqrt{-3})\)。令 \(T\in M[p]\) 为 Rubin 的导子标记，亦可将全构造同时共轭至任意非零 \(T\)。对 \(p\) 充分大，在 \(\mathfrak p\mid p\) 的当地 Kummer 群中，记 \(U\) 为主单位模 \(p\) 次幂。取
\[
      f_B(T)=\frac{y(T)-B}{y(T)+B}.
\]
令 \(\eta(T)\) 为任一允许平滑理想的真实 Rubin 单位 \(\Lambda(T)\)。取 \(\Delta=\operatorname{Gal}(F/L)\)，\(\lambda\) 为其扭标记的自然角色，\(e\) 为在 \(\mu_3\) 上平凡、在 \([-1]\) 上为负号的整幂等元。则
\[
 \begin{gathered}
   R=e\mathbf F_p[\Delta]\cong\prod_{\substack{j\equiv3\ (6)\\
       j\bmod p^2-1,\ {\rm modulo}\ j\leftrightarrow pj}}\mathbf F_{p^2},
   \qquad eU\text{ 为自由秩二 }R\text{ 模},\\
           [f_B(T)]\wedge_R e[\eta(T)]=0
                      \quad\text{于 }\bigwedge^2_R(eU).                    \tag{OC.1}
 \end{gathered}
\]
它在 \((p^2-1)/12\) 个全部成分上同时成立，包括依 \(p\) 变化的权。下文另从固定权三得同一 \(A,B\) 的两位数字条件。在原横纵坐标取任意整代表 \(a,b\)，使 \(a\equiv A,\ b\equiv B\bmod p\)。以 \(R_2(a)=D_1+2L_1+aQ_p(a)\) 记 R1351 (FC.2) 的第一行差，右边所有多项式的参数均取 \(a\)。设 \(\mathcal O_3(b)\in\mathbf F_p\) 为下文 (OC.4) 定义的固定有理函数对数系数差。则
\[
 \frac{b^2-S(a^3+1)}p-b\mathcal O_3(b)-3Sa^2R_2(a)=0
                               \quad\text{于 }\mathbf F_p .                 \tag{OC.2}
\]
左边不依赖两个整代表。它同时采用原 \(M\) 的纵坐标和 \(x/(3d)\) 的原横坐标。

## 1. 原奇函数在每个有限位的赋值

\(f_B(T)\) 的理想为 \(p\) 次幂。于 \(\ell\nmid6dp\)，好模型上 \(y=B\) 恰切出三点 \([\zeta_3]^i G\)，\(y=-B\) 则切出它们的负点。若 \(\bar T\) 与其中一点相遇，\(\bar T\) 阶为 \(p\)，所以 \(x(T)\not\equiv0\) 且 \(y(T)\not\equiv0\)（否则为三挠或二挠）。因此原水平直线在相遇处为简单零，\(y\mp B\) 是整局部参数；另一项为单位。该位未分歧，\([p]\) 在 \(\ell\) 处的形式群为整自同构；与 R1351 §1 相同，取 \(T-[\zeta_3]^i(\pm G)\) 的深度等于原 \([p]G\) 的深度 \(v_\ell(B_p)\in p\mathbf Z\)。没有相遇则赋值为零。

为算 \(2,3,d\)，运至 \(Y=y/(3d)^{3/2},X=x/(3d)\)，记 \(b'=B/(3d)^{3/2}\)，\(b'^2=A^3+1\)。在二处 \(3d\equiv1\bmod8\) 所以 \(b'\in\mathbf Z_2^\times\)。在 \(X=u^2x',Y=2y'+1,\ u^3=2\) 的好模型上，若约化 \(y'(T)\in\mathbf F_2\)，则 \(x'(T)=0\) 给三挠，与阶 \(p\) 矛盾。因此 \(v_2(Y(T)\pm b')=1\)，因 \((1\pm b')/2\) 的剩余类都在 \(\mathbf F_2\)。在三处用 \(X+1=u^2x',Y=u^3y',u^4=3\) 的好模型，\(y'(T)\) 为单位，\(v_3(Y(T))=3/4\)。而 \(9\mid A+1\) 给 \(v_3(b')\ge3/2\)，两项均深 \(3/4\)。在 \(d\) 处 \(b'\) 有正赋值，\(T\) 在好模型的阶仍为 \(p\)，\(Y(T)\) 为单位。以上各处比值均为单位。在 \(p\) 处 \(M\) 好超奇异，\(T\) 在形式群、\(y(T)\) 有负赋值，故比值为主单位。

## 2. 全部奇角色的同时关系

\(\mu_3\) 通过 \((x,y)\mapsto(\zeta_3 x,y)\) 作用，\([-1]\) 将 \(f_B(T)\) 取逆，故 \([f_B(T)]\) 全在 \(e\) 中。Rubin Corollary 5.20 给 \(\Delta=\mathbf F_{p^2}^{\times}\)，且当地 tame 全分歧。记 \(E=p^2-1\)。在全部 \(j\equiv3\bmod6\) 的 \(E/6\) 个余类中，没有 \(pj=j\bmod E\) 的元素，因为那将给 \(p+1\mid j\)。每对 \(\chi=\{\lambda^j,\lambda^{pj}\}\) 定义一个次数二的不可约表示。所有这些型均非平凡，亦异于当地根单位之范数特征 \(\lambda^{p+1}\)。其中没有局部根单位挠；对数将 \(eU_1\otimes_{\mathbf Z_p}\mathbf Q_p\)（\(U_1\) 表示取幂前的主单位）与 \(eF_{\mathfrak p}\) 识别，由深层对数同构知像为满格。由于 \(L_{(p)}=\mathbf Q_{p^2}\)，局部正规基给 \(F_{\mathfrak p}\cong\mathbf Q_{p^2}[\Delta]\) 作为线性 \(\Delta\) 模。各型的整群环分量为未分歧二次整数环，格无挠因而自由，秩二，再取模 \(p\) 得 (OC.1) 的模结构。

逐个 \(\chi\) 考虑 \(e_\chi[\eta(T)]\) 在当地 \(U\) 的值。若为零，对应外积为零。若非零，\(\eta\) 的全局 \(\chi\) 分量不是根单位乘全局 \(p\) 次幂。于是 Rubin Corollary 9.8 给 \(\mathrm{Cl}(F)[p]^\chi=0\)。由上一节及虚单位正合列可知 \(e_\chi[f_B(T)]\) 来自实际全局单位，其模 \(p\) 的 \(\chi\) 部由 Rubin Lemma 9.1 是一维 \(\mathbf F_{p^2}\) 空间，包含 \(\eta\) 的该分量。故当地两类共线。对所有成分合起来即得 (OC.1)。此论证没有对任一变化权的临界值作单位假设。[Rubin，§§5、8、9](https://swc-math.github.io/aws/1999/99RubinCM.pdf)

## 3. 原曲线上的固定有理参考

以下只取平滑 \(\mathfrak a=(5)\)，与 [R1349](R1349-original-inert-denominator-three-critical-CM-values.md) 相同。令 \(\Lambda\in L(M)^\times\) 为 Rubin 导子平移的完整乘积，\(z\) 为原微分 \(dx/(2y)\) 的形式积分。记 \(b_m=[z^m]\log(\Lambda(z)/\Lambda(0))\)。\(b_1=0\) 来自 \(G\) 非挠及 Coates–Wiles Theorem 10.1；\(b_3\ne0\) 来自 Rubin Theorem 7.17 的平滑因子 \(25-(-5)^3\) 和 \(L_{\mathfrak f}(\bar\psi^3,3)\) 的绝对收敛非零 Euler 积。所有 \(b_m\in L\)。取固定 \(\alpha\in\{1,2+\sqrt{-3}\}\) 满足 \(\mathrm{Tr}_{L/\mathbf Q}(\alpha^3 b_3)\ne0\)，因这两立方在 \(\mathbf Q\) 上线性无关。置
\[
     g(P)=\Lambda([\alpha]P)\,\bar\Lambda([\bar\alpha]P),\qquad
     g_*(P)=g(P)/g(-P),\qquad
     \kappa_m=[z^m]\log g_*(z).
\]
系数共轭交换 \(g\) 的两个因子，故 \(g_*\in\mathbf Q(M)^\times\)，\(g_*(0)=1\)（此处 \(0\) 为群单位）。\(\kappa_m=2\mathrm{Tr}(\alpha^m b_m)\) 于奇 \(m\)，偶 \(m\) 为零，特别 \(\kappa_1=0,\kappa_3\in\mathbf Q^\times\)。对于充分大 \(p\) 原函数 \(g_*\) 在形式圆盘中为整单位。因为 \(p\nmid N\alpha\)，\([\alpha]T,[\bar\alpha]T\) 均为非零 \(p\) 挠；Rubin 的单位性及 \(F/\mathbf Q\) 正规性给出 \(g_*(T)\) 为真正全局单位。此处 \(d\) 固定，所有排去的有限素数只依赖原曲线及所选的固定参考。

单独在权三上，原 \(\eta\) 的第三对数系数 \(b_3\) 为 \(p\) 单位（允许固定有限例外），用 R1351 §2 的截断至 \(t^3\) 证明得 \(\mathrm{Cl}(F)[p]^{\chi_3}=0\)。同理 \(g_*(T)\) 由 \(\kappa_3\) 在深度三非零，故生成该全局单位线且其首层读取单射。另一方面原奇函数 \([z^3]\log f_B=2B\)，因为 \(y=-z^{-3}+O(z^3)\)。设 \(k=2/\kappa_3\in\mathbf Q\)，可假其 \(p\) 整。于是
\[
       e_{\chi_3}[f_B(T)]-(kB\bmod p)e_{\chi_3}[g_*(T)]=0.               \tag{OC.3}
\]
比较时实取 \(kB\in\mathbf Z_p\) 的当地幂，可由 \(g_*(t)^{kB}\) 的整二项级数定义。这同时指定线性角色与其 Frobenius 共轭的尺度。
## 4. 权三当地整格与纵坐标的第二位

对任意 \(b\in\mathbf Z_p\)，记 \(d_m(b)=[z^m]\log((y-b)/(y+b))\)，并定义
\[
 \mathcal O_3(b)=
   \bigl(d_{E+3}(b)-kb\,\kappa_{E+3}\bigr)
              -\bigl(d_{3p}(b)-kb\,\kappa_{3p}\bigr)\pmod p .              \tag{OC.4}
\]
此处两个括号分别整。可在原模型以 \(x=s^{-2},\,y=-s^{-3}\sqrt{1+Ss^6}\) 作形式反演，\(dz=ds/\sqrt{1+Ss^6}\)，因而全部系数都由固定有理函数给出。

为证明整性及后果，采用 R1349 §1 在 \(M_d\) 上的真实 tame 参数与标记；\(t(T)=\varpi,\ \varpi^E=p,\ z(t)=ct+v t^{p^2}+\cdots,\ c\equiv1\bmod p\)，\(z(t)\) 仅含 \(1\bmod E\) 的幂。令
\[
 H(t)=\log f_b(t)-kb\log g_*(t)=\sum H_i t^i .
\]
它是整主单位形式幂级数的对数，\(H_3=0\)，且实际上到次数三均零。于是 \(iH_i\) 全整，且 \(H(t)-p^{-1}H^\sigma(t^p)\) 整，因为 \(p\) 次幂与 Frobenius 模 \(p\) 相同；此处 \(\sigma\) 为 \(L_{(p)}/\mathbf Q_p\) 的 Frobenius。特别 \(H_{3p}\) 整，\(pH_{3p^2}\) 也整。

在 \(\chi_3\) 的当地对数格，取 \((C,D^\sigma)\) 为 \(\varpi^3,\varpi^{3p}\) 的坐标（第二坐标先作 Frobenius）。R1351 §3 的生成证明在 \(j=3\) 适用：深 \(3,3p,3p+E,\ldots\) 由第一 Artin–Hasse 族及其幂给出，深 \(E+3,2E+3,\ldots\) 由第二族给出，均避开临界深 \(p+1\)。两列系数为
\[
      (a,b_0)=(1+p+O(p^2),\,p^{-1}+O(p^2)),\qquad
      (a',b_0')=(p+O(p^3),\,O(p^{p-1})).
\]
第一列的 \(p^2\) 次幂项在首坐标贡献 \(\varpi^{3p^2-3}/p^2=p\)。行列式为单位。写 \((C,D^\sigma)=x_0(a,b_0)+y_0(a',b_0')\)。若 \(D\) 整，则 \(x_0\in p\mathcal O_{L_p}\)，\(C-pD^\sigma\equiv p y_0\bmod p^2\)；因而此当地单位为 \(p\) 次幂当且仅当 \(C-pD^\sigma=0\bmod p^2\)。

实代 \(H(\varpi)\) 作投影得
\[
      C\equiv pH_{E+3}\pmod{p^2},\qquad D\equiv H_{3p}\pmod p .
\]
对于第一式，\(s=2\) 的指标 \(3+2E\) 为单位模 \(p\)，\(s=3\) 的项 \(p^3H_{3p^2}\in p^2\mathcal O_{L_p}\) 由上面的 Frobenius 整性支付。第二式所有 \(1\le s\le3\) 的指标 \(3p+sE\) 也皆为单位模 \(p\)。两和中 \(s\ge4\) 的尾界由 \(s-v_p(m)\ge2\) 支付，其中 \(m=3+sE\) 或 \(3p+sE<(s+1)p^2\)；用 \(s+1<p^{s-3}\) 即可。因此 \(D\) 整。由于 \(d_3(b)-kb\kappa_3=0\)，tame 参数给出的 \(H_{E+3}\) 及 \(H_{3p}\) 分别是 (OC.4) 的两个括号乘 \(c^{E+3},c^{3p}\)。它们均整，且这两个因子模 \(p\) 为一；两个括号都是有理系数在 \(b\in\mathbf Z_p\) 的取值，从而 \(\mathcal O_3(b)\in\mathbf F_p\)。对真正 \(b=B\)，(OC.3) 使 \(C-pD^\sigma=0\bmod p^2\)，故 \(\mathcal O_3(B)=0\)。

设 \(H_i^g=[t^i]\log g_*(t)\)。将 \(b\) 换为 \(b+pu,\ u\in\mathbf Z_p\) 时，\(\log(f_{b+pu}/f_b)\in p\mathcal O_{L_p}[[t]]\)，因为 \(1/y(t)\) 是整的零常数幂级数。故在 \(E+3\) 处 \(H_{E+3}\) 不变模 \(p\)（该指标与 \(p\) 互素，所以 \(H^g_{E+3}\) 整）。而 \(pH_{3p}^g\equiv(c^3\kappa_3)^\sigma\bmod p\) 由同一 Frobenius 整性给出。于是 \(H_{3p}\) 在剩余域中恰改变量 \(-k u\kappa_3=-2u\)。综之
\[
                         \mathcal O_3(b+pu)=\mathcal O_3(b)+2u .            \tag{OC.5}
\]
因此每个纵坐标剩余类的这项必要条件都指定惟一第二位。

## 5. 回到同一原点

由 R1351 (FC.2)，\(R_2(A)=0\) 且 \(R_2(a+pt)=R_2(a)-t\)。由 (OC.4)–(OC.5) 及原点的纵坐标，
\[
            A\equiv a+pR_2(a),\qquad
            B\equiv b-p\mathcal O_3(b)/2\pmod {p^2}.
\]
代回 \(B^2=S(A^3+1)\) 给 (OC.2)。直接换 \(a\mapsto a+pt,\ b\mapsto b+pu\)，首项改变 \(2bu-3Sa^2t\)，其余两项合计改变 \(3Sa^2t-2bu\)，故左边确为原剩余点上的量。两个局部单位的计算可采用各自曲线的真 CM 标记，其必要式都对任意非零 \(p\) 扭标记成立。这里比较的是同一有理原点的实际横纵坐标，固定因子 \(S\) 已由原扭同构支付。(OC.1) 的共线性在参考单位当地为零的角色上自动成立；(OC.2) 对四个指定点的统一非消失尚待证明。


## 核验

root 独立纸核所有有限位赋值、全部奇角色及整群环秩、Rubin Corollary 9.8 的逐角色适用条件、固定有理参考的共轭/奇化系数、权三 Artin–Hasse 格与完整尾项、两括号整性、第二位变化及原坐标方程的尺度。未运行数学程序；全奇共线性与代表无关式均保留其必要条件的范围。
