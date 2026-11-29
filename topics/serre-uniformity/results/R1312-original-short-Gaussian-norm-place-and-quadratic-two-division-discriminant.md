# R1312：二挠判别式域添 i 后的短素位、整 j 的二次下界与负一分母

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 非 CM，$p>37$ 为异常素数且 $p\equiv1\bmod3$。记 $H=\mathbf Q(E[2])$，$k=H^{A_3}=\mathbf Q(\sqrt s)$，其中 $s$ 是有符号平方自由整数。令 $D=|\operatorname{disc}(k)|$，$K=k_N$ 为模 $p$ 非分裂正规化子的二次商域，$M=k(i)$。取 $C=2^{20}$。若 $K\not\subset M$，有一个由原曲线检测的素数
$$
             3<\ell\le CD,\qquad \ell\ne p,\qquad \ell\equiv1\bmod4            \tag{GS.1}
$$
满足下列两种情形之一：

* $E$ 在 $\ell$ 潜在好，在一个剩余域仍为 $\mathbf F_\ell$ 的好模型上，整数迹 $a$ 是非零的 $p$ 倍数，因此 $\ell\ge p^2/4$。若 $\ell\mid D$，还有 $\ell\ge p^2$。
* $\ell$ 是实际 $j(E)$ 的分母素数，且 $\ell\equiv-1\bmod p$。

因此对于整 $j$，以及一切没有上述同余分母的 $j$，有 $D\ge p^2/2^{22}$。对任意 $j$，均有 $D\ge (2p-1)/2^{20}$；若 $D<p^2/2^{22}$，原曲线必有 (GS.1) 所述的负一分母。结合 R40 的独立 Gaussian 商域结论，整 $j$ 的二次下界覆盖所有虚二次 $k\ne K$，也覆盖实二次 $k$ 中 $K\ne\mathbf Q(\sqrt{-s})$ 的全部情形。该下界允许 $k$ 与 $K$ 同时变化。

## 1. 原二次特征及奇处分歧

[R1271 §§1–2](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md) 给 $\operatorname{Gal}(H/\mathbf Q)=S_3$ 且 $H/k$ 在每个奇素位未分歧。其导子/类群条件排除 $k=\mathbf Q(i)$：二分歧而普通类数一。因此 $M$ 是全虚双二次域。写 $\chi$ 为 $K/\mathbf Q$ 的二次特征，$\psi=\chi|_{G_M}$ 在 $K\not\subset M$ 时非平凡。[R1277 §1首段](R1277-original-odd-two-division-discriminant-and-dyadic-inducing-field.md) 的奇处论证不要求 $D$ 奇：若在 $q\nmid 2pD$ 的有限好惯性有阶四元，其模二像为换位，与二挠未分歧矛盾；其余允许的好惯性以及潜在乘法处的模 $p$ 惯性皆为标量。故 $K$ 的所有奇分歧素数都整除 $D$，且 [R5](R5-quadratic-self-twist-and-inertness.md)、[R15](R15-ramification-splitting-and-cube-numerator.md) 保证 $p$、三不在 $K$ 分歧。对奇 $q\mid D$，若 $K$ 在 $q$ 也分歧，两条分歧二次特征在温和惯性上的限制相同，它们的积未分歧。因此 $\chi|_{G_{k_w}}$ 对每个奇位 $w$ 都未分歧，扩底后的 $\psi$ 也如此。下文只在普通类群实际适用时使用普通 Minkowski 界。

## 2. 范数至多 CD 的负二次符号素理想

若 $\psi$ 在每个二进**完整分解群**上平凡，$MK/M$ 在全部有限位未分歧。全虚域 $M$ 的普通类群有 $\psi$ 值为负的理想类。双二次导子判别式公式给 $|\Delta_M|=4D|\operatorname{disc}(\mathbf Q(\sqrt{-s}))|\le16D^2$。普通 Minkowski 界使该类有范数至多 $(4!/4^4)(4/\pi)^2\sqrt{|\Delta_M|}<4D$ 的整理想；分解它，至少有一处 $\mathfrak l$ 的 Frobenius 取负值。完整二进符号全正，故 $\mathfrak l$ 是奇素位。见 [Milne，Algebraic Number Theory，Theorem 4.3](https://www.jmilne.org/math/CourseNotes/ANT.pdf)。

否则在一个有非平凡局部特征的二进位取整数 $\beta_w$ 使局部乘法特征取负：有分歧时取一个单位，未分歧时取一个一致化元。其他二进位取 $\beta_w=1$。绝对赋值 $v_2(2)=1$ 下，各 $v_2(\beta_w)\le1$。局部整数同余 $\gamma\equiv\beta_w\bmod16$ 即给 $\gamma/\beta_w\in1+8\mathcal O_{M_w}$；Hensel 引理用于 $X^2-\gamma/\beta_w$ 在 $1$ 处，说明比值为平方。故任何满足这些同余的整数，其二进符号乘积均为负。由中国剩余定理取一个满足同余的 $\gamma_0\in\mathcal O_M$。

对任一 $\gamma_0$，在 $1,i,\sqrt s,i\sqrt s$ 四个有理特征线上作投影。四倍投影分别是整共轭的带号和，仍为代数整数。对有符号平方自由 $t$，$u\in\mathbf Q$ 且 $u\sqrt t$ 整蕴含 $tu^2\in\mathbf Z$，故 $u\in\mathbf Z$。于是
$$
               4\gamma_0=a_0+b_0\sqrt s,\qquad a_0,b_0\in\mathbf Z[i].
$$
固定复嵌入。先在 $b_0+64\mathbf Z[i]$ 中选 $|b|\le64$，再在 $a_0+64\mathbf Z[i]$ 中选 $|a+b\sqrt s|\le64$；边长 $64$ 的方格覆盖半径小于 $64$。所得 $\gamma=(a+b\sqrt s)/4\in\gamma_0+16\mathcal O_M$，且由二进同余它非零。用 $|a-b\sqrt s|\le64+128\sqrt{|s|}\le192\sqrt D$ 得
$$
    |N_{M/\mathbf Q}\gamma|
       =\frac{|a+b\sqrt s|^2|a-b\sqrt s|^2}{4^4}
       \le 9\cdot 2^{16}D < CD .                                \tag{GS.2}
$$
主元素的全局互反律、全虚无穷位及奇处未分歧，给某个奇 $\mathfrak l\mid(\gamma)$，其 $\psi(\mathrm{Fr}_{\mathfrak l})=-1$，且其范数至多 (GS.2)。这里对二进条件所用的范数界来自同一个 Gaussian 方格中的两次取整，允许非平凡的二进未分歧局部特征。

## 3. 素位的剩余域及两条真实表示

记 $\ell$ 为 $\mathfrak l$ 下方的有理素数。若 $\ell\nmid D$，则 $M,K$ 都在 $\ell$ 未分歧，$\psi(\mathrm{Fr}_{\mathfrak l})=\chi(\ell)^f$，其中 $f\in\{1,2\}$，因 $M/\mathbf Q$ 为双二次。负号迫 $f=1$，于是 $\ell$ 在 $k$ 与 $\mathbf Q(i)$ 都分裂。若 $\ell\mid D$ 且 $\ell\equiv3\bmod4$，则 $k_w/\mathbf Q_\ell$ 为全分歧二次，添 $i$ 是 $k_w$ 的未分歧二次。§1 已证 $\chi|_{G_{k_w}}$ 未分歧；其在 $M_{\mathfrak l}$ 的 Frobenius 值是平方，从而为正。故 $\ell\mid D$ 时也必有 $\ell\equiv1\bmod4$，$M_{\mathfrak l}=k_w$，剩余域仍为 $\mathbf F_\ell$。三因此自动排除。

在这同一 $G_{M_{\mathfrak l}}$ 中选出算术 Frobenius 提升 $g$。有 $\chi(g)=-1$，而 $g$ 在 $E[2]$ 上为恒等或三轮换，因为该局部群落在 $G_k$ 内。若 $\ell\mid D$，实际二挠惯性恰为换位群：它映满二次惯性，且 $H/k$ 在该处未分歧。其正规化子在 $S_3$ 中就是该换位群，故此时 $g$ 在 $E[2]$ 上必恒等。

这里说明后文使用的同一 Frobenius 及真整数迹。若 $E/M_{\mathfrak l}$ 潜在好，令 $I_0$ 为惯性在 $T_2E$ 上的核。$G_{M_{\mathfrak l}}/I_0$ 到 $\widehat{\mathbf Z}$ 的核为有限群。所选 $g$ 的像拓扑生成的闭子群同构于 $\widehat{\mathbf Z}$：从自由单生成 profinite 群 $\widehat{\mathbf Z}$ 发出 $1\mapsto g\bmod I_0$，与剩余域商复合恒等。此子群的原像是开子群（指数为有限惯性像的阶），相应有限扩张剩余次数一，惯性在 $T_2 E$ 上平凡。Néron–Ogg–Shafarevich 判别准则给其上真正好约化，并且 $g$ 正是此域的 Frobenius 提升。该构造允许原惯性非平凡，也不要求先在 $\mathbf Q_\ell$ 上选择一个好二次扭。

若 $\ell=p$，[R15 §6](R15-ramification-splitting-and-cube-numerator.md) 给潜在超奇异。刚构造的好特殊纤维在 $\mathbf F_p$ 上，$p>37$ 使其整数迹为零。三轮换在模二的迹为一，所以 $g$ 必在 $E[2]$ 上恒等，进而 $4\mid \#E_{\rm red}(\mathbf F_p)=p+1$。这与刚证的 $p\equiv1\bmod4$ 不合，排去 $\ell=p$。

## 4. 好迹或真分母，及域依赖的范围

此后 $\ell\ne p$。若潜在好，§3 的好模型给 $g$ 的实际整数迹 $a$。外陪集 $N_{\rm ns}\setminus C_{\rm ns}$ 的元素迹均零，故 $p\mid a$。若 $g$ 在 $E[2]$ 上为三轮换，则 $a$ 奇；若是恒等，则全二挠有理，$a\equiv\ell+1\equiv2\bmod4$。于是 $a\ne0$，Hasse 界给 $p\le |a|\le2\sqrt\ell$。在 $\ell\mid D$ 的恒等情形，$a$ 又为偶数，遂 $2p\le |a|$。

若潜在乘法，$\ell$ 就是 $j$ 的实际分母。Tate 模型的模 $p$ 半单特征在 $g$ 上是共同二次符号乘 $1,\ell$，因为剩余次数为一。与同一外陪集的迹零合并即得 $\ell\equiv-1\bmod p$，包括潜在乘法的二次扭。此时 $\ell$、$p$ 都奇，故 $\ell\ge2p-1$；潜在好时 $p^2/4>2p-1$。结合 §2 完成 (GS.1) 及各个数值界。

最后 $K$ 为虚二次。若 $k$ 虚，$M$ 的虚二次子域恰为 $k,\mathbf Q(i)$；若 $k$ 实，它们恰为 $\mathbf Q(i),\mathbf Q(\sqrt{-s})$。当 $K=\mathbf Q(i)$ 时，$p$ 惰性给 $p\equiv7\bmod12$。[R21 §§6–7](R21-twelfth-power-signature-and-cm-twists.md)、[R24 §1](R24-quartic-parameter-and-discriminant-rigidity.md) 给原曲线的同一二次扭与可变参数 $A_t:y^2=x^3-tx$ 的实际模 $p$ 同余；二次扭保留给定的二挠域。于是 [R40 (40.7)、(40.12)](R40-variable-quartic-cubic-class-fields.md) 分别给普通分支 $D\gg p^4$、射线分支 $|\operatorname{disc}(k)-1|\ge p^2/4$，实虚都允许，且适用于任意 $j$。故 Gaussian 商域确可另行计入所述二次下界。对 $k=K$ 及实 $k$ 的剩余镜像域，本文的限制特征平凡；对 $K\not\subset M$ 的非整 $j$，(GS.1) 的负一分母仍可能存在。本文未运行数学程序。
