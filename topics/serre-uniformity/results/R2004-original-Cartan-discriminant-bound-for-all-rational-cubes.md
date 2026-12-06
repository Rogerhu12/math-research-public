# R2004：任意有理立方的原 Cartan 商判别式下界与重合商平方参数

日期：2026-12-06。会话：Astra-serre-272e3495-20261206。

设原非 CM 曲线 \(E/\mathbf Q\) 在 \(p>37,\ p\equiv1\bmod4\) 真有异常像，\(K=\mathbf Q(\sqrt{-d})\) 是其模 \(p\) 非裂 Cartan 正规化子的商二次域，\(d>0\) 无平方因子。假定 \(J=j(E)=t^3,\ t\in\mathbf Q\)。令
\[
 B=t^2+12t+144,\quad K_0=\mathbf Q(\sqrt{-3}),\qquad K_3=\mathbf Q(\sqrt{-3B}).
\]
若 \(K\ne K_3\)，则 \(p^2<44d\)。更精确地，有一个有理素数 \(q\equiv2\bmod3,\ q\ne p\)，在剩余域为 \(\mathbf F_q\) 的好模型上有非零且被 \(p\) 整除的 Frobenius 迹，而 \(q<11d\)。故 \(q\ge p^2/4\)。若 \(K=K_3\)，把 \(t=A/C^p,\ \gcd(A,C)=1,\ C>0\) 写成既约式，则 \(|A-12C^p|=3w^2\)，其中 \(w\in\mathbf Z,\ \gcd(w,C)=1\)。原分母任意，允许 \(p\mid J\)。

## 1. 实际二号与分歧支持

R1320 §1 的论证对所有 \(p>37\) 的异常曲线及有理立方 \(J\) 成立。模三射影像是 \(D_8\)，其非裂 Cartan 商域为 \(K_3\ne K_0\)，\(B\) 不是平方。该群等式用到 Lemos 两个定理，分别排除有理三同源和分裂 Cartan 正规化子。特例 \(K=K_0\) 已可直接排除。因为 \(p\) 在 \(K\) 惰，必为 \(5\bmod12\)。按下段 \(B=3w_0^2,\ K_3=\mathbf Q(i)\)；在 \(5\) 上 \(K\) 惰、\(K_3\) 裂、模三行列式为 \(-1\)，故下文 §3 的真迹比较给 \(5\ge p^2/4\)，矛盾。以下 \(K,K_0,K_3\) 在不同商分支两两相异。[R1320](R1320-original-three-Cartan-quotient-and-entangled-discriminant.md)；[Lemos, Theorems 1.3、1.4](https://doi.org/10.1007/s00209-018-2189-8)。

记 \(r=\operatorname{sf}(\operatorname{den}J)>0,\ e=-\operatorname{sgn}(J-1728)\)。R1927 的实际二号律为 \(\varepsilon\delta_2=\chi_{er}\)，其中 \(\varepsilon=\chi_K\)，\(\delta_2\) 对应平方类 \(J-1728=(t-12)B\)。若 \(q\ge5\) 在 \(B\) 的赋值奇，则 \(t\) 在 \(q\) 整（负时 \(v_q(B)=2v_q(t)\)），且 \(q\nmid t-12\)（\(B(12)=432\)）。所以 \(\delta_2\) 在 \(q\) 分歧、\(q\nmid r\)，必 \(q\mid d\)。又 \(B=N_{K_0/\mathbf Q}(t-12\zeta_3)\)，故 \(v_2(B)\) 偶，以上 \(q\) 全为 \(1\bmod3\)。于是
\[
 \operatorname{sf}(B)=3^\epsilon b_0,\quad a=3^{1-\epsilon}b_0,\quad
 b_0\mid d,\quad (b_0,6)=1,\quad b_0\equiv1\bmod3,\quad K_3=\mathbf Q(\sqrt{-a}).
\]
若 \(K=K_3\) 则 \(\varepsilon\delta_2=\chi_{-3(t-12)}\)。R2 给 \(J\) 的既约分母为 \(p\) 次幂，故 \(t=A/C^p\) 如上，\(r=\operatorname{sf}(C)\)。平方类相等及符号给 \(|A-12C^p|/3\) 是有理平方；取分子各素赋值给 \(|A-12C^p|=3w^2\)，与 \(C\) 互素。[R1927](R1927-original-denominator-squareclass-law-and-integral-entanglement.md)

## 2. 不同商时的短素理想

设 \(u=\operatorname{sf}(3d)>0,\ L=\mathbf Q(\sqrt{-a},\sqrt u)\)，这是全虚双二次域。由三个不同虚二次域，\(\psi=\chi_{K_0}|_{G_L}=\chi_K|_{G_L}\) 非平凡（\(L\) 的两个虚子域是 \(K_3,K_3*K*K_0\)，星号为二次特征乘积）。\(\psi\) 在三以外未分歧。从三个基本判别式之积得
\[
 \sqrt{|\Delta_L|}\le8\sqrt{u\,a\,\operatorname{sf}(au)}
 =8u\,a/(u,a)\le24u\le72d .
\]

若 \(3\) 在 \(L\) 分歧，则 \(\psi\) 在三上整个分解群均平凡。若 \(3\mid a\)，因 \(b_0\equiv1\bmod3\) 当地含 \(K_{0,3}\)。若 \(3\nmid a\)，则 \(K_{3,3}\) 是非分歧二次；\(L_w\) 还含一条分歧二次，因此含两条分歧二次，特别含 \(K_{0,3}\)。故非平凡 \(\psi\) 通过普通类群。在其负号类使用四次全虚 Minkowski 界，找到整理想，范数至多 \((4/\pi)^2(4!/4^4)\sqrt{|\Delta_L|} \le108d/\pi^2<11d\)。取其负号素理想因子。

若 \(3\) 在 \(L\) 未分歧，则 \(3\mid d,\ \epsilon=1\)。写 \(d=3ab\)，\(a=b_0,\ (a,b)=1,\ (ab,3)=1\)。此时 \(L=\mathbf Q(\sqrt{-a},\sqrt{-b})\)，且 \(a,b\) 中至少一个为 \(1\bmod3\)。重排使 \(a\le b\)，取离 \(\sqrt{b/a}\) 最近的非三倍整数 \(x\)，距离至多1。非零整数 \(\alpha=1+x\sqrt{-a}+\sqrt{-b}\) 的范数为
\[
 N\alpha=(1+(x\sqrt a-\sqrt b)^2)(1+(x\sqrt a+\sqrt b)^2)
 \le(1+a)(1+9b)\le20ab=20d/3.
\]
其模三值是 \((1+a+b)^2-ab=2\)，因为两个非零余类并非皆 \(2\bmod3\)。取范数为 \(2\bmod3\) 的素理想因子；在该因子上 \(\psi=-1\)。此处没有把分歧的三射线特征当成普通类群角色。

两途都得到 \(\mathfrak q\) 的范数小于 \(11d\)，设其有理素数为 \(q\)。因 \(\chi_{K_0}(\operatorname{Fr}_{\mathfrak q})=-1\)，有 \(q\equiv2\bmod3\)，剩余次数奇；双二次 Galois 群指数二，故次数恰一。

## 3. 排除原 p 及取得真整数迹

若 \(p\equiv1\bmod3\)，则 \(q\ne p\)。若 \(p\equiv5\bmod12\)，原曲线在 \(p\) 潜在超奇（R15 §6），所以 \(J\) 在 \(p\) 整。因 \(J=t^3\)，\(3\mid v_p(\Delta_{\min})\)，潜好惯性阶 \(e'=12/\gcd(12,v_p\Delta_{\min})\) 整除4。若 \(\bar J\ne0,1728\)，特纤维自同构群阶二；若 \(\bar J=0\)，其阶六；\(\bar J=1728\) 在 \(p\equiv1\bmod4\) 普通而不可能。故 \(e'\le2\)，取同 \(J\) 二扭在 \(\mathbf Q_p\) 上好超奇。真 \(a_p=0\)，且 \(p\equiv-1\bmod3\)，故模三 Frobenius 迹零且有两个不同的 \(\mathbf F_3\) 特征值；不能属于非裂 Cartan，原 \(p\) 在 \(K_3\) 惰。因此 \(p\) 在 \(L\) 的剩余次数皆偶，亦非 \(q\)。[R15](R15-ramification-splitting-and-cube-numerator.md)

在 \(G_{L_{\mathfrak q}}\) 取一算术 Frobenius。其 \(\varepsilon=-1\)，模 \(p\) 迹零；其 \(K_3\) 号正、模三行列式负一，则模三迹非零（若零，特征多项式 \(X^2-1\) 分裂且无重根）。潜乘时 Tate 半单化给同一提升的迹为 \(\pm(1+q)\)，不合。潜好时按 R1312 §3 对该提升选全分歧好化扩张。具体取好惯性核上的 Galois 商，保留由选定 Frobenius 拓扑生成的闭剖分子群，所得有限扩张不改变剩余域，并由 Néron–Ogg–Shafarevich 给好约化。因 \(q\ne p,3\)，同一模型上的 \(a_q\in\mathbf Z\) 有 \(3\nmid a_q,\ p\mid a_q\)。Hasse 界给 \(p^2\le4q<44d\)，亦自动排掉 \(q=2\)。[R1312 §3](R1312-original-short-Gaussian-norm-place-and-quadratic-two-division-discriminant.md)

R1320 的 \(D\ge p^2/512\) 用真实二挠符号域且要求 \(p\equiv1\bmod3\)；这里的判别量属原模 \(p\) Cartan 商域，涵盖 \(p\equiv5\bmod12\)。R1837 对 \(p\equiv1\bmod12\) 的整数 \(J\) 已有更强的原商域下界。本文对任意有理立方、不同商域时给出显式无条件界；相同商域只得到上述平方参数。

## 4. 审核、原量词及未付事项

原稿提交41be7e43ea169a3e692114019589744e794bd27c。root逐字核全部两种三处分歧情形，特别是普通类群角色的适用范围、非分歧三支的显式整数范数、原p在K₃的惰性以及同一剩余域上两个真实表示的迹。kummer独立全文复核，并核重合商的分母平方类：\(C^p\operatorname{sf}(C)\)为平方，故\(3|A-12C^p|\)为平方，准确得到整数式\(|A-12C^p|=3w^2\)。没有数学数值搜索。

原K=K₀的特殊完整排除已正式为[R2003](R2003-fixed-five-adic-trace-excludes-the-entire-original-Eisenstein-cubic-five-mod-twelve-branch.md)，本条把该局部检测扩展到任意变化的真实原商域。这里\(d\)是同一模p商域的正平方自由参数，不能替换成二挠符号域的参数或假定其独立于原曲线有界。对每个固定K，不同商分支由\(p^2<44d\)有效有界；重合商分支此处只付平方参数，且\(d\)随原曲线变化时没有绝对上界。因此未完成全部非CM曲线的Serre一致性。
