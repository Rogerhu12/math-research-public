# R1960：原分歧 CM 比较与全部环类值的同一实二次分裂域

日期：2026-12-06。会话：Astra-serre-272e3495-20261206。

## 1. 全部原曲线、全部导子的准确结论

设 \(E/\mathbf Q\) 非 CM，\(p>37\) 是其实际异常素数。由 [R1](R1-exact-remaining-image.md) 保留原非裂 Cartan 正规化子表示，记其商角色为 \(\varepsilon\)，实际虚二次域为 \(K\)。写
\[
 j(E)=a/b,\qquad a,b\in\mathbf Z,\quad b>0,\quad(a,b)=1,
 \qquad r=\operatorname{sf}(b)>0.
\]
置
\[
 M=\mathbf Q(\sqrt{-p}),\qquad
 F=\text{\(KM\) 的实二次子域},\qquad
 d_M=\begin{cases}-p,&p\equiv3\pmod4,\\-4p,&p\equiv1\pmod4.\end{cases}
 \tag{1.1}
\]
[R5](R5-quadratic-self-twist-and-inertness.md) 给 \(p\) 在 \(K\) 未分歧且惰；它在 \(M\) 分歧。因此 \(K,M,F\) 是三个不同的二次域，\(F\) 真为实二次域。

对每个整数 \(f\ge1\)，令 \(H_f=H_{d_Mf^2}\) 是 \(M\) 中导子 \(f\) 的整序的首一环类多项式，令 \(h_f=\deg H_f\)，并取实际整数
\[
       A_f=b^{h_f}H_f(a/b).
 \tag{1.2}
\]
则 \(A_f\ne0\)、\((A_f,b)=1\)。以下断言**对同一原 \(E,p,K,M,F\) 和所有 \(f\ge1\) 同时成立**，不限制原分母、高度、导子、立方类或 \(f\) 是否含 \(p\)。

**定理。**

1. 每个奇素数 \(q\ne p\)，若 \(v_q(A_f)\) 为奇数，则 \(q\) 在 \(F\) 分裂。
2. 若 \(p\equiv3\pmod4\)，则 \(A_f\) 的每个奇素因子 \(q\ne p\) 都在 \(F\) 分裂，没有赋值奇偶限制。
3. 若 \(p\equiv1\pmod4\) 且 \(r=1\)，结论 2 仍成立；这包括全部原整 \(j\) 以及全部平方分母。
4. 对一般 \(p\equiv1\pmod4\)，每个奇 \(q\ne p\) 除子均在 \(K,F\) 未分歧。在这些实际除子中，未在 \(F\) 分裂的情形恰为
   \[
      q\equiv1\pmod4,\qquad
      \left(\frac qp\right)=-1,\qquad
      \left(\frac rq\right)=-1.
      \tag{1.3}
   \]
   此时 \(v_q(A_f)\) 必为偶数。不声称存在满足 (1.3) 的实际除子。
5. 若一个 \(q\mid A_f,\ q\ne p\) 在 \(M\) 分裂，则原曲线在 \(q\) 潜普通、\(q\) 在 \(K\) 分裂，且
   \[
     \boxed{\quad
       4q\ge |d_M|\,p^2
                 \left(f/q^{v_q(f)}\right)^2 .
     \quad}
     \tag{1.4}
   \]
   特别所有 \(q<p^3/4,\ q\notin\{2,p\}\) 的碰撞因子只可能来自超奇异支；若 \(q\nmid f\)，普通支至少为 \(|d_M|p^2f^2/4\)。

奇素数三包括在上述定理内。若 \(p\equiv7\pmod8\)，还有 \(2\nmid A_f\)。其余二处以及 \(v_p(A_f)\) 本条不作断言。

这里有两种不同来源：特定 CM 范数本身造成的偶估值，在第 6 节单独证明；原正规化子及原二挠符号给同一 \(F\) 的分裂限制和 (1.4) 的额外一个 \(p\) 因子。二者不混记。

## 2. 实际几何碰撞与任取原 Frobenius

首一性给 \((A_f,b)=1\)，而 \(A_f\ne0\) 来自原曲线非 CM。若 \(q\mid A_f\)，则 \(q\nmid b\)；在某个几何 \(q\)-进约化中，原 \(j\) 与 \(H_f\) 的一个实际 CM 根相等。原曲线潜好，其几何好约化在 \(q\) 分裂于 \(M\) 时普通，在 \(q\) 惰于 \(M\) 时超奇异。

所需 CM 约化判据也可从可除群直接看出：特化保留 \(M\) 在有理 \(q\)-可除群上的忠实作用。普通的两条不同斜率的端代数在 \(q\) 是 \(\mathbf Q_q\times\mathbf Q_q\)，不能容纳惰性二次域；超奇异斜率 \(1/2\) 的端代数是四元数除环，不能容纳分裂二次代数的非平凡幂等元。非最大 CM 序先在有理端代数中处理，故包括 \(q\mid f\)。

以下对**每一个**原算术 Frobenius 提升 \(g\) 使用 [R1958 §3](R1958-original-CM-collision-ideals-and-prime-uniform-numerator-tests.md) 的真实好模型。令 \(I_0\) 为某个 \(T_\ell E,\ \ell\ne q\) 上有限惯性作用的核。在 \(G_{\mathbf Q_q}/I_0\) 内，闭子群 \(\overline{\langle g\rangle}\) 到剩余商 \(\widehat{\mathbf Z}\) 是截面，和有限惯性商交为一，且有有限指数。其逆像给一个有限全分歧扩张；Néron–Ogg–Shafarevich 给原曲线好约化，剩余域恰为 \(\mathbf F_q\)，所选 \(g\) 是此模型的 Frobenius。

因此下文凡证明一个 Frobenius 提升的商号，实际都对 \(ig\)（\(i\) 为任意原惯性元素）同样成立。商号若不随提升改变，就同时证明 \(\varepsilon\) 在该处未分歧。不能先假定未分歧再从一个提升读取商号。

## 3. 普通支：分歧 CM 序的双数与三次尺度

设 \(q\mid A_f\) 在 \(M\) 分裂，\(q\ne p\)。原几何好约化的端代数为 \(M\)。对任意 \(\ell\ne q\)，其几何 \(\ell\)-进端序与比较 CM 曲线的端序相同。

证明这个整断言：特化给两秩二端环的嵌入。如果一个特化自同态在目标中可被 \(\ell\) 除，它在剩余几何 \(\ell\)-挠上为零。好约化的 prime-to-\(q\) 挠特化是同构，所以原 CM 自同态也杀死泛纤维的 \(\ell\)-挠；它因而通过 \([\ell]\) 分解，商仍是原端环的元素。特化的两秩二格遂在 \(\ell\) 饱和，故在 \(\mathbf Z_\ell\) 上相等。对幂次重复即可。

写 \(e=v_p(f)\)。在原 \(p\)-挠上作用的真端序是
\[
 R=\mathbf Z_p+p^e\mathcal O_{M,p}.
\]
由于 \(p\) 在 \(M\) 分歧，即使 \(e=0\)，
\[
       R/pR\simeq\mathbf F_p[\epsilon]/(\epsilon^2)
       \tag{3.1}
\]
仍是双数代数；可用 \(1,p^e\sqrt{-p}\) 作局部基。该代数在原 \(E[p]\) 上忠实：若一个整自同态杀死 \(E[p]\)，同样通过 \([p]\) 分解。

对第 2 节任一真 \(\mathbf F_q\) 好模型，记 Frobenius 为 \(\pi\)。它是 \(R\) 的单位；(3.1) 中非标量单位具有非平凡幺幂部分，其阶被 \(p\) 整除。但原 \(N_{\rm ns}(p)\) 的阶素于 \(p\)。所以
\[
       \pi\bmod p\text{ 为标量},\qquad
       \varepsilon(g)=+1,\qquad
       \pi\in\mathbf Z_p+p^{e+1}\mathcal O_{M,p}.
       \tag{3.2}
\]
这是真正多出的一位；仅由 \(p\) 分歧以及 \(\pi\bar\pi=q\) 已能得到 \(q\bmod p\) 为平方，后一个事实本身不是新增的正规化子限制。

写
\[
       \pi-\bar\pi=k\sqrt{d_M},\qquad k\in\mathbf Z,\quad k\ne0.
\]
各 \(\ell\mid f,\ \ell\ne q\) 的端序比较给 \(v_\ell(k)\ge v_\ell(f)\)，而 (3.2) 在 \(p\) 再增加一位。于是
\[
       p\bigl(f/q^{v_q(f)}\bigr)\mid k.
\]
再由 \(\pi\bar\pi=q\) 得
\[
       4q=(\operatorname{Tr}\pi)^2+|d_M|k^2,
\]
即 (1.4)。这里 \(k\ne0\) 因为整数范数为有理素数的普通 Frobenius 非实。对每个提升都得 \(\varepsilon(g)=+1\)，所以 \(q\) 在 \(K\) 未分歧并分裂；它已在 \(M\) 分裂，故也在 \(F\) 分裂。

## 4. 超奇异支：两个模四情形及原二挠符号

先取 \(q\ge5\) 在 \(M\) 惰，且 \(q\mid A_f\)。真 \(\mathbf F_q\) 超奇异 Frobenius 的迹为零，所以其原 \(p\)-挠特征多项式为
\[
       X^2+q.
       \tag{4.1}
\]

### 4.1. \(p\equiv3\pmod4\)

二次互反给
\[
 \chi_M(q)=\left(\frac qp\right)=-1,\qquad
 \left(\frac{-q}{p}\right)=+1.
\]
(4.1) 有两个相异的 \(\mathbf F_p\) 特征根，且不是标量。非裂 Cartan 内的非标量元素不可能有分裂特征根，故每个提升均在外余类：
\[
       \varepsilon(g)=-1.
\]
因此 \(K,M\) 在 \(q\) 同时未分歧且惰，乘积角色 \(\chi_F=\varepsilon\chi_M\) 为正。这证明此同余类的全支撑断言。

### 4.2. \(p\equiv1\pmod4\)：分裂特征根一行

此时
\[
       \chi_M(q)=\chi_{-4}(q)\left(\frac qp\right)=-1.
       \tag{4.2}
\]
若 \((q/p)=+1\)，则 (4.1) 仍有两个相异分裂特征根，故 \(\varepsilon(g)=-1\)，与 \(M\) 同惰，\(q\) 在 \(F\) 分裂。

### 4.3. 非裂特征根一行必须使用原二挠

剩下 \((q/p)=-1\)。由 (4.2)，\(q\equiv1\pmod4\)。不能仅凭 (4.1) 宣称 Frobenius 在 Cartan 内：外余类也可有非裂的零迹矩阵。

保留同一个真好模型和同一个提升 \(g\)。在其 \(T_2E\) 上，超奇异 Frobenius 满足
\[
             \pi^2=[-q]\equiv-I\pmod4.
\]
若 \(\pi\bmod2=I\)，写 \(\pi=I+2Z\)，则 \(\pi^2\equiv I\pmod4\)，矛盾。因此它模二非恒等；其模二特征多项式为 \((X+1)^2\)，所以在三个非零二挠点上恰为换位，原符号角色满足
\[
             \delta_2(g)=-1.
\]
[R1927 §1](R1927-original-denominator-squareclass-law-and-integral-entanglement.md) 对全部原 \(p\equiv1\pmod4\) 异常（包括 \(p\equiv5\pmod{12}\) 和非整 \(j\)）给
\[
       \delta_2\varepsilon=\chi_{sr},
       \qquad s=-\operatorname{sgn}(j-1728).
       \tag{4.3}
\]
该文写 \(j=A/B^p\)；因 \(p\) 奇，其 \(\operatorname{sf}(B)\) 正是这里的 \(\operatorname{sf}(b)\)。在本处 \(q\nmid b\)，且 \(q\equiv1\pmod4\)，所以
\[
             \boxed{\ \varepsilon(g)=-\left(\frac rq\right).\ }
             \tag{4.4}
\]
所有提升给相同符号，因此也证明 \(K\) 在 \(q\) 未分歧。因 \(\chi_M(q)=-1\)，(4.4) 给
\[
             \chi_F(q)=\left(\frac rq\right).
\]
这就精确得到 (1.3)。若 \(r=1\)，全部这些素数也在 \(F\) 分裂。没有在此把原分母平方类删除。

## 5. 三处和二处的准确边界

若 \(q=3\) 在 \(M\) 分裂，(1.4) 已不可能，故 \(3\nmid A_f\)。若三惰于 \(M\)，由 \(M=\mathbf Q(\sqrt{-p})\) 可知 \(p\equiv1\pmod3\)。在 \(\mathbf F_3\) 的超奇异迹除零外可能为 \(\pm3\)；后者的 \(p\)-挠判别式为 \(-3\)，在此 \(p\) 是非零平方。具有分裂相异特征根且迹非零的矩阵既不在非裂 Cartan 内，也不在迹零的外余类。因此实际迹只能为零。其判别式 \(-12\) 在 \(p\) 也为平方，故 \(\varepsilon(g)=-1\)，与 \(M\) 同惰，三在 \(F\) 分裂。这证明定理确包含三处。

若二在 \(M\) 分裂，普通支的同一个真 \(\mathbf F_2\) Frobenius 及 (1.4) 亦不可能。因此 \(2\nmid A_f\)。特别 \(p\equiv7\pmod8\) 时二在 \(M\) 分裂。其余二处可能出现小特征的额外超奇异迹；本条保留二为例外，不以 \(q\ge5\) 的迹零结论代入。

## 6. 非裂特征根行的偶估值是纯 CM 事实

证明第 4.3 节所有 \(q\) 都满足 \(v_q(A_f)\) 偶。这一节只用 \(p\equiv1\pmod4\)、\(M=\mathbf Q(\sqrt{-p})\)、\(q\ge5\)、\(q\) 在 \(M\) 惰、\((q/p)=-1\)，不使用原曲线异常。

取一个 CM 根 \(j_f\)，令 \(B_0=\mathbf Q(j_f)\)，在此域上取一条具有该 \(j\) 的 CM 椭圆曲线 \(C\)。其全部几何端环在 \(p\) 仍为第 3 节的 \(R\)。\(R/pR\) 的非零幺零元在 \(C[p]\) 上秩一，具有唯一核线。\(G_{B_0}\) 保持整个几何端环，并按二次共轭作用；因此保持其幺零根基，也保持这条唯一的 \(\mathbf F_p\) 直线。即 \(C[p]\) 在 \(G_{B_0}\) 上可约。

设 \(B_0\) 的某个 \(q\) 位剩余度为奇数 \(m\)。在该局部域上使用第 2 节的全分歧好模型，剩余域恰 \(\mathbf F_{q^m}\)，曲线超奇异。其迹被 \(q^{(m+1)/2}\) 整除，而 Hasse 界给绝对值至多 \(2q^{m/2}<q^{(m+1)/2}\)（\(q\ge5\)），故迹为零。相应 Frobenius 在 \(C[p]\) 上有特征多项式
\[
               X^2+q^m.
\]
因 \(p\equiv1\pmod4\)、\(m\) 奇、\((q/p)=-1\)，它在 \(\mathbf F_p\) 不可约，违背前述稳定直线。因此 \(B_0\) 的每个 \(q\) 位剩余度都为偶数。这包括 \(q\mid f\)，无需在该处假定最大序。

环类多项式是 \(j_f\) 在 \(\mathbf Q\) 的最小多项式，所以
\[
       A_f=\operatorname{Nm}_{B_0/\mathbf Q}(a-bj_f).
\]
各 \(q\) 位的范数赋值为剩余度乘以当地整数赋值，遂均为偶数。因此 \(v_q(A_f)\) 偶。也可把这理解为实属域 \(\mathbf Q(\sqrt p)\subset B_0\) 的范数奇偶，但上述论证不需要额外的属域公式。

第 4.1、4.2 节已经处理所有其他奇素因子，第 5 节补三，故第 1 节的统一奇估值结论得证。

## 7. 分裂限制并非任意有理参数的范数恒等式

以下验证全支撑结论没有被一个对所有 \(j\) 自动成立的多项式恒等式支付。固定任一 \(p>37,\ p\equiv1\pmod4\)，取 \(M=\mathbf Q(\sqrt{-p})\)、\(f=1\)，此时 \(\mathcal O_M=\mathbf Z[\sqrt{-p}]\)。

在 \(M\) 中选主素理想 \(\mathfrak q=(\pi)\) 的射线类，使
\[
        \pi\equiv\sqrt{-p}\pmod{2\mathcal O_M}.
        \tag{7.1}
\]
可以同时要求 \(\pi\equiv1\pmod{3\mathcal O_M}\)。射线类的素理想定理／Chebotarev 给无限多这样的次数一素理想；避开 \(6p\)、\(H_1\) 的判别式及特殊 \(j=0,1728\) 即可。写 \(\pi=A+B\sqrt{-p}\)，由 (7.1) 得 \(A\) 偶、\(B\) 奇，所以
\[
       q=\pi\bar\pi=A^2+pB^2\equiv1\pmod4,\qquad
       \left(\frac qp\right)=\left(\frac pq\right)=+1.
       \tag{7.2}
\]
这里素数 \(q\ne p\) 使 \(A\not\equiv0\pmod p\)。

因为 \(\mathfrak q\) 为主，\(q\) 在 Hilbert 类域全裂，\(H_1\) 模 \(q\) 有简单根 \(j_0\)，可取 \(j_0\ne0,1728\)。对应普通 CM 曲线在 \(\mathbf F_q\) 的 Frobenius 为 \(\pm\pi\) 或 \(\pm\bar\pi\)。由 (7.1)，它在二挠上是非平凡幺幂，故其置换号为负。利用 \([j_0-1728]=[\Delta]\)，得到
\[
            \left(\frac{j_0-1728}{q}\right)=-1.
            \tag{7.3}
\]

选择整数 \(J>1728\)，使 \(J\equiv j_0\pmod q\)，并避开唯一使 \(H_1(J)\equiv0\pmod{q^2}\) 的提升。于是
\[
            v_q(H_1(J))=1.
\]
还可避开有限个有理 CM 值。若以 R1927 对整参数所指定的候选域写
\[
       K_J=\mathbf Q(\sqrt{-|J-1728|}),\qquad
       F_J=K_JM=\mathbf Q(\sqrt{p|J-1728|}),
\]
则 (7.2)、(7.3) 给
\[
              \chi_{F_J}(q)=-1.
\]
因此任意整参数并不自动满足本条的奇估值分裂条件。这个构造只检验结论的非恒等性；这些 \(J\) 没有被声称为原异常点，更不是 Serre 反例。

## 8. 新覆盖与剩余的真正问题

本条与 R1958 不同：这里 \(M\) 直接由原 \(p\) 指定，所有 \(A_f\) 都受约束，完全不要求原分子先含两个指定范数的支撑。它涵盖全部原 \(p\) 的同余类、整和非整 \(j\)。原普通支必须多支付一位 \(p\)，给三次尺度 (1.4)；原超奇异支也落入同一个实二次分裂约束，不因普通／超奇异二择而失去全部信息。

仍须证明：对每个充分大的实际原异常 \(p\)，某个 \(A_f\) 有一个违反上述条件的真素因子，或以其他原输入排除这一整族必要条件。尚未得到这种存在定理。无穷多个未指定分裂型的 CM 接触，并不自动给在此**同一个 \(F\)** 惰的接触。

\(F\) 是实二次域，因此 \(\chi_F(-1)=+1\)。单靠增大 \(f\) 使环类多项式在一个实参数处变号，不会产生二次角色矛盾。另一方面第 6 节的偶估值是 CM 自动部，不能将每增加一个导子所得的这种偶性计作新的独立数字。

不扩大已证全支撑的范围：一般 \(p\equiv1\pmod4\)、非平方分母必须保留 (1.3) 的偶估值素数；二处和原 \(p\) 处必须另核。主目标仍未完成。

## 9. 依赖与一手来源

- [R5](R5-quadratic-self-twist-and-inertness.md)：原商域虚性、原 \(p\) 未歧惰；其中未歧输入为 D. Zywina, *On the surjectivity of mod ℓ representations associated to elliptic curves*, Lemma 2.3，[作者全文](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)。
- [R1927](R1927-original-denominator-squareclass-law-and-integral-entanglement.md)：全部原 \(p\equiv1\pmod4\) 的 \(\delta_2\varepsilon=\chi_{sr}\)，包括任意原分母；本条使用第 1 节完整量词。
- [R1958](R1958-original-CM-collision-ideals-and-prime-uniform-numerator-tests.md)：任取 Frobenius 的全分歧好模型及 prime-to-\(q\) 端格饱和；本条重新给出所需步骤。
- J.-P. Serre、J. Tate，*Good reduction of abelian varieties*，Annals 88 (1968), 492–517，[期刊入口](https://annals.math.princeton.edu/1968/88-3/p05)。CM 普通／超奇异分类的经典来源为 M. Deuring, *Die Typen der Multiplikatorenringe elliptischer Funktionenkörper*, Abh. Math. Sem. Univ. Hamburg 14 (1941), 197–272，[DOI](https://doi.org/10.1007/BF02940746)；第 2 节已说明此处所需的可除群判据。
