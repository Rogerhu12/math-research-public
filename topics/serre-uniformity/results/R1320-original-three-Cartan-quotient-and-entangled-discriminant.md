# R1320：模三 Cartan 商与行列式给出有理立方 j 的纠缠及实镜像二次界

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 非 CM，异常素数 $p>37$ 且 $p\equiv1\bmod3$。记 $K$ 为模 $p$ 的非分裂 Cartan 商二次域，$k$ 为三个非零二挠点的符号域，$D=|\operatorname{disc}(k)|$。R15 给 $K$ 在三未分歧；R1271 给 $k$ 是真正的二次域。若 $j(E)=t^3$，$t\in\mathbf Q$，令
$$
           B(t)=t^2+12t+144,\qquad K_3=\mathbf Q(\sqrt{-3B(t)}).
$$
则实际模三射影像为八阶二面体群，其模三非分裂 Cartan 商域恰为 $K_3$。若 $K_3\ne K$，存在素数
$$
            \ell\le128D,\qquad \ell\equiv-1\bmod3,\quad \ell>3,      \tag{TD.1}
$$
，其在一个剩余域仍为 $\mathbf F_\ell$ 的好模型上有非零的 $p$ 倍整数迹。因此 $\ell\ge p^2/4$，对全部有理立方 $j(E)$ 且 $K_3\ne K$ 有
$$
                                D\ge p^2/512 .                       \tag{TD.2}
$$
整 $j$ 所需的有理立方性在此 $p$ 同余类由 R15 (1.2) 自动满足。该判别允许 $k=K$，也允许 $k=\mathbf Q(\sqrt s)$ 实而 $K=\mathbf Q(\sqrt{-s})$；这是 R1312、R1317 的限制特征平凡的两种情形。余下 $K_3=K$ 时，在上述两支分别强制
$$
        t=12-3m^2\quad(k=K),\qquad
        t=12+3m^2\quad(K=\mathbf Q(\sqrt{-s}),\ k=\mathbf Q(\sqrt s)).
                                                                    \tag{TD.3}
$$
$m\in\mathbf Q$，若 $t$ 整则 $m\in3\mathbf Z$。

## 1. 三除法四条线、分拆和真实二次号

写 $E:y^2=x^3+ax+b$，$\Delta=-16(4a^3+27b^2)$，$c_4=-48a$，$\delta=c_4/t$，有 $\delta^3=\Delta$。因非 CM，$t\ne0,12$。四条模三循环子群的 $x$ 坐标 $x_i$ 恰为以下无重根四次式的根：
$$
                 X^4+2aX^2+4bX-a^2/3 .
$$
根的总和为零。三个二加二分拆的坐标是 $y=(x_i+x_j)^2$，同一块的补块给相同平方。用四根的对称式，或将多项式写为 $(X^2-vX+c)(X^2+vX+d)$ 并消去 $c,d$，得
$$
    y^3+4ay^2+\tfrac{16a^2}{3}y-16b^2=0,\qquad
              (y+4a/3)^3=-\Delta/27.
$$
三个值互异，唯一有理根为 $y_0=(-4a-\delta)/3=\delta(t-12)/36\ne0$。所以射影像含于保持这个分拆的 $D_8\subset S_4=\operatorname{PGL}_2(\mathbf F_3)$。

Lemos 的两条定理分别给出实际排除：一个固定模三线给有理三同源；一对稳定的不同线给分裂 Cartan 正规化子（取这两线作坐标）。非 CM 且 $p>37$ 异常时两者均不可能，后者确实需要分裂 Cartan 定理。故四条线上的作用传递。如果其阶为四，则传递作用必正则；然而真正的复共轭在模三有两个不同特征值 $1,-1$，在四条线中固定两条且交换其余两条。因此群阶必为八。见 [Lemos, Some cases of Serre’s uniformity problem, Theorems 1.3、1.4](https://link.springer.com/article/10.1007/s00209-018-2189-8)（[作者论文的公开PDF](https://d-nb.info/1175768359/34)，第2页）。。

在 $D_8$ 的四边形标号下，被保留的两个块是两对对顶点；阶四旋转生成射影非分裂 Cartan（$\mathbf F_9^\times/\mathbf F_3^\times$）。整个逆像即模三非分裂 Cartan 正规化子。这个 Cartan 商号是“四顶点的置换符号”乘“两块的交换号”：在四循环旋转上两号同为负，在固定另两个顶点的反射换位上前负后正，二者生成 $D_8$。四顶点置换符号恰为模三行列式：$\operatorname{PSL}_2(\mathbf F_3)=A_4$，亦可用初等幺幂在四点上作三轮换来检查。其域为 $J=\mathbf Q(\sqrt{-3})$。两块交换号的域为 $\mathbf Q(\sqrt{y_0})$，因互补两块的两根之和正好相反。于是 Cartan 商平方类为 $-3\delta(t-12)$。又 $\delta$ 与 $\Delta$ 同平方类，由 $j-1728=c_6^2/\Delta$，其平方类也为 $(t-12)B(t)$。相乘即得声称的 $-3B(t)$。完整 $D_8$ 使 $K_3\ne J$：块交换号非平凡。$B(t)=(t+6)^2+108>0$，$K_3$ 为虚二次。

## 2. 一条处处未分歧的实际限制特征

写 $\chi,\chi_3,\chi_J$ 分别为 $K,K_3,J$ 的二次特征。$K$ 虚，且由于 $p$ 在 $K$ 惰性、在 $J$ 分裂，有 $K\ne J$。取实二次域 $K*J$ 对应乘积 $\chi\chi_J$，令
$$
                            L=K_3(K*J).
$$
若 $K_3\ne K$，$L$ 是全虚双二次，其两个虚二次子域是 $K_3$、$K_3*K*J$。因 $K_3\ne J,K$，没有一个是 $K$。所以 $\psi=\chi|_{G_L}=\chi_J|_{G_L}$ 为非平凡二次特征，且 $\chi_3|_{G_L}=1$。$\chi_J$ 在三以外未分歧，$\chi$ 在三未分歧，故 $\psi$ 在**全部**有限位未分歧，全虚域也无实无穷导子。

还需排三进的非平凡未分歧 Frobenius。若 $v_3(t)\le0$，$B(t)/t^2\equiv1\bmod3$ 为当地平方，所以 $(K_3)_3=J_3$。若 $t=3u$，$u\in\mathbf Z_3$，则 $B(t)=9(u^2+4u+16)$；当 $u\not\equiv1\bmod3$，括号是 $1\bmod3$ 的单位，仍有 $(K_3)_3=J_3$。若 $u\equiv1\bmod3$，则 $(u+2)^2+12=3b_0$，$b_0\equiv1\bmod3$，故 $-3B(t)=-81b_0$ 给非分歧二次域。若 $K$ 在三分裂，$\psi$ 自然在当地平凡；若惰性，则 $(K_3)_3$ 在后一情形已是 $K$ 的当地域，在前一情形 $L$ 同时含当地的 $J$ 与 $K*J$，亦含当地 $K$。因此 $\psi$ 在三上各完整分解群皆平凡。

对任一 $\ell\ge5$，若 $K_3$ 在 $\ell$ 分歧，则 $v_\ell(B(t))$ 奇。$v_\ell(t)<0$ 时此赋值等于 $2v_\ell(t)$ 偶；否则 $t$ 当地整且 $B(t)$ 与 $t-12$ 不能同时消失模 $\ell$，因为 $B(12)=432$。由 $k$ 的平方类 $(t-12)B(t)$，此 $\ell\mid D$。R1318 §1 给 $K$ 的全部奇分歧亦支于 $D$。因此 $L/\mathbf Q$ 在三以上以外的奇分歧皆除 $D$。双二次判别式为三条二次基本判别式之积；奇处凡分歧，三条中恰有两条的温和惯性非平凡，故指数二。二处每条基本判别式指数至多三。于是
$$
              \sqrt{|\Delta_L|}\le 2^{9/2}\,3D<128D .              \tag{TD.4}
$$
对普通类群中的一个 $\psi$ 值负的类应用四次全虚 Minkowski 界，取范数至多 $(4!/4^4)(4/\pi)^2\sqrt{|\Delta_L|}<128D$ 的整理想。分解之，有 $\mathfrak l$ 使 $\psi(\operatorname{Fr}_{\mathfrak l})=-1$，且 $N\mathfrak l\le128D$。本步不需要指定射线理想类。

## 3. 同一个 Frobenius 的模三和模 p 迹

上面的 $\mathfrak l$ 不在三上。设 $\ell$ 为其下方素数，$f$ 为剩余次数。由 $\psi=\chi_J$，$-1=\chi_J(\ell)^f$，故 $\ell\equiv-1\bmod3$ 且 $f$ 奇。在双二次域即使该处有分歧，剩余域 Galois 群也是指数二群的循环商，故 $f=1$。特别 $\ell\ne p$。在 $G_{L_{\mathfrak l}}$ 取算术 Frobenius 提升 $g$，则 $\chi(g)=-1$ 使模 $p$ 迹为零。另一方面 $\chi_3(g)=1$ 使其模三位于非分裂 Cartan，$\det\bar\rho_3(g)=-1$。该矩阵的迹必非零模三，否则其特征多项式 $X^2-1$ 有两条不同的 $\mathbf F_3$ 特征线，非分裂 Cartan 不含这类元素。

若 $E$ 潜在好，用 $T_3 E$（$\ell\ne3$）实施 R1312 §3 的 Frobenius 剖分及 Néron–Ogg–Shafarevich 论证；在某有限全分歧扩张上取得好约化，仍由 $g$ 在 $\mathbf F_\ell$ 上读到实际整数迹 $a$。模三保证 $a\ne0$，模 $p$ 保证 $p\mid a$。Hasse 界给 $\ell\ge p^2/4$。潜在乘法时，同一个 $g$ 在模三 Tate 表示的半单化上有特征值 $s,s\ell$，其中 $s\in\{\pm1\}$ 是共同的二次扭号；此处 $\ell\ne3$。于是模三迹为 $s(1+\ell)=0$，与已经证明的模三迹非零矛盾。这直接排去全部潜在乘法见证，包括可能有非平凡 Tate 幺幂部分的情形，因为半单化保迹。因此见证必为上述潜在好素数，且 $2\sqrt2<p$ 排二。合 (TD.4) 得 (TD.1)、(TD.2)，无须 $j$ 整。

## 4. 重合商域的确切参数

如 $K_3=K$ 且 $k=K$，则平方类 $(t-12)B(t)$ 与 $-3B(t)$ 相同，故 $t-12=-3m^2$。如 $k=\mathbf Q(\sqrt s)$ 实，$K=\mathbf Q(\sqrt{-s})$ 的平方类是 $-(t-12)B(t)$，与 $-3B(t)$ 相同给 $t-12=+3m^2$。实镜像处的负号来自实际 $\mathbf Q(i)$ 乘积，已在这一平方类中计入。若 $t\in\mathbf Z$，由 $3m^2\in\mathbf Z$ 得 $m\in\mathbf Z$。若 $3\nmid m$，则 $t/3=4\pm m^2\not\equiv1\bmod3$，由 §2 $K_3$ 在三的当地域为分歧的 $J_3$，与 $K$ 在三未分歧矛盾。故 $3\mid m$。这些实际重合商域时 $\psi$ 平凡，(TD.3) 仍允许参数变化。

内部输入见 [R15](R15-ramification-splitting-and-cube-numerator.md)、[R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md)、[R1312](R1312-original-short-Gaussian-norm-place-and-quadratic-two-division-discriminant.md) 和 [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md)。本文未运行数学程序。
