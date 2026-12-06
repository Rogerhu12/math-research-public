# 有理立方与两个 Cartan 二号在 5 的真迹

设 \(p>37,\ p\equiv5\bmod12\)，原非 CM \(E/\mathbf Q\) 模 \(p\) 非满，其真实非裂 Cartan 正规化子商域为 \(K=\mathbf Q(\sqrt{-3})\)。则 \(J=j(E)\) 不可能是有理立方。此结论对 \(v_p(J)>0\) 和非整 \(J\) 同样成立。

假定 \(J=t^3\)。令 \(k\) 为实际二挠符号域，\(\varepsilon=\chi_K,\delta_2=\chi_k\)，并置
\[
   B=t^2+12t+144=(t-12\zeta_3)(t-12\zeta_3^2)=(t+6)^2+108.
\]
下述三处证据分别涉及真实模三像、原全局二号及 \(5\) 的同一整数迹。

**三挠的两个二号。** R1320 §1 的模三群论不需其后各节的 \(p\equiv1\bmod3\) 条件。具体地，\(c_4/t\) 的立方是真判别式 \(\Delta\)，四条三线的分拆三次方程 \((y+4a/3)^3=-\Delta/27\) 有唯一有理根。故射影三像包含于一分拆的稳定群 \(D_8\)。固定一条三线或一对三线分别违 Lemos 的有理同源及分裂 Cartan 正规化子定理。四点传递且真正复共轭固定两个点并非正则作用，所以三像恰为 \(D_8\)。它的 Cartan 商号是四点置换号（即模三行列式 \(\chi_{-3}\)）乘两块交换号，而两块交换号的平方类是 \(B\)。故
\[
                  K_3=\mathbf Q(\sqrt{-3B}),\qquad B\notin\mathbf Q^{\times2}.
\]
后一句由 \(D_8\) 传递交换两块得出。[R1320 §1](../results/R1320-original-three-Cartan-quotient-and-entangled-discriminant.md)；[Lemos, Thms. 1.3、1.4](https://doi.org/10.1007/s00209-018-2189-8)。

**全局平方类。** 由于 \(p\equiv1\bmod4\)，R1927 对原 \(J\) 给 \(\varepsilon\delta_2=\chi_{er}\)，其中 \(e=-\operatorname{sgn}(J-1728)\)，\(r\) 是分母的正平方自由核（原分母为 \(p\) 次幂，取 \(p\) 次根不改平方类）。对任何素数 \(q\ge5\)，如果 \(v_q(t)<0\)，则 \(v_q(B)=2v_q(t)\) 偶。如果 \(t\) 在 \(q\) 整且 \(v_q(B)\) 为奇，\(q\nmid t-12\)，因为 \(B(12)=432\)。于是 \(q\nmid r\) 且
\(v_q(J-1728)=v_q((t-12)B)\) 为奇。二挠符号为 \(J-1728\) 的平方类，故 \(\delta_2\) 在 \(q\) 分歧；而 \(\varepsilon=\chi_{-3}\) 与 \(\chi_{er}\) 均在 \(q\) 未歧，矛盾。因此 \(v_q(B)\) 对一切 \(q\ge5\) 都偶，包括原 \(q=p\)。2 在 \(K\) 惰，上式真实 Eisenstein 范数又给 \(v_2(B)\) 偶。因 \(B>0\) 且不是平方，只能
\[
                         B=3w^2,\qquad K_3=\mathbf Q(i).
\]
[R1927](../results/R1927-original-denominator-squareclass-law-and-integral-entanglement.md)

**固定素数 5。** 在 5，\(K\) 惰而 \(K_3\) 分裂。取同一个算术 Frobenius 提升 \(g\)，其模 \(p\) 在非裂 Cartan 外陪集故迹零。其模 3 却在非裂 Cartan 内，且行列式 \(5\equiv-1\bmod3\)。\(\mathbf F_9\) 内迹零非零元 \(z\) 的范数为 \(-z^2=1\)，所以该模三迹非零。若潜乘，三进 Tate 模给提升的迹 \(\pm(1+5)=\pm6\)，与模三不合。故原曲线在 5 潜好。可直接引用 R1312 §3 及 R1320 §2 的同剩余域 Frobenius 剖分，取得在 \(\mathbf F_5\) 上的真好模型及同一个两塔兼容整数迹 \(a\)。也可直接说明局部二扭：5 处潜好惯性是阶 \(e'=12/\gcd(12,v_5\Delta_{\min})\) 的驯循环群；因 \(J=t^3\)，\(3\mid v_5\Delta_{\min}\)，故 \(e'\mid4\)。\(K\) 在 5 未歧，模 \(p\) 惯性在 \(C_p\cap{\rm SL}_2(\mathbf F_p)\) 中，其阶 \(p+1\) 非四倍。惯性有限阶素于 \(p\)，降模 \(p\) 忠实，故 \(e'\le2\) 而作用只可能是标量 \(\pm1\)。取相应二扭得到 \(\mathbf Q_5\) 上好约化模型，两个迹的零与非零同受标量保留。故 \(3\nmid a,\ p\mid a,\ |a|\le2\sqrt5\)，矛盾。[R1320 §2 的真实整数迹](../results/R1320-original-three-Cartan-quotient-and-entangled-discriminant.md)

两个 Gaussian 锚已在 \(p\)-单位的原 \(J\) 上给独立证明。上面的二号比较真正增加 \(p\mid J\) 的原点，且无需辨别原点在 \(p\) 的局部惯性指数。R21 只识别同源表示的一项有限阶差，R116 的固定类数一导子界排去 \(K=\mathbf Q(\sqrt{-3})\)，R1766 的七域及素数进程均不同。R1320 登记的定理原取 \(p\equiv1\bmod3\)，其通用 §1 群论与 R1927 在此合用，迫 \(K_3=i\)，从而固定 5 即可付清全部迹比较。
