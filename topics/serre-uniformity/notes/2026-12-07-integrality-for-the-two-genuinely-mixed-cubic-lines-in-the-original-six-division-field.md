# 原二挠与模三分拆的两个混合三商在任意分母上的整性

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。

令 $M=\mathbf Q(\sqrt{-3})$，$E/\mathbf Q$ 非 CM，$p>37$ 为原非裂正规化子异常素数，$J=j(E)$。记 $H_2=\mathbf Q(E[2])$，$H_J=M(\sqrt[3]J)$。设这两域是不同的 $S_3$ 分裂域，公共二次域均为 $M$。设原模 $p$ 正规化子的二次商域也是 $M$，原旋转的三商连同反射给出第三个 $S_3$ 域 $H_R$，满足
$$H_R\subset H_2H_J,\qquad H_R\ne H_2,\quad H_R\ne H_J.$$
则对全部 $p>500$，原 $J$ 是整数。所有域都是同一条 $E$ 的实际表示所切出的域，本定理允许任意原三进分歧、任意有理分母和任意大的非立方支撑。不把三个独立的三商包含在假设内。

在 $G_M$ 上择定三个三阶角色 $\theta_2,\theta_J,\Gamma$。由于 $H_2H_J/M$ 的群为 $C_3^2$，假设恰给
$$\Gamma=\theta_2^a\theta_J^b,\qquad a,b\in\{1,-1\}.$$
选同一复共轭作三处二面体表示的反射，可将此关系看作两个共同反射陪集的旋转坐标也满足同一线性式。$M$ 在 $p$ 惰，故 $p\equiv2\bmod3$。三处有理结构分别为模二的 $S_3$、四条三线的三种二二分拆所给的 $\mathrm{GL}_2(\mathbf F_3)\to S_3$，以及模 $p$ 非裂正规化子的真实 $S_3$ 商。中间分拆域的公式见 [R2003](../results/R2003-fixed-five-adic-trace-excludes-the-entire-original-Eisenstein-cubic-five-mod-twelve-branch.md) §2；只需要其中的群与模曲线公式。令 $G$ 为三处商具有同一反射号、且旋转坐标满足上式的满逆像。它包含中心标量，行列式满（已包含原曲线的实际像，其 Weil 行列式满）。于是水平 $6p$ 的 $X_G$ 几何连通，上有原有理点 $P$。

## 一、为每个分裂主系取得同一形状的秩零因子

取 Hamilton 四元数代数 $B$（分歧于 $2,\infty$）、Hurwitz 极大序 $\mathcal O$，以及辅助域 $M'=\mathbf Q(\sqrt{-11})$。用 $i^2=j^2=-1,\ k=ij$ 取 $\sqrt{-11}=i+j+3k$；$(1+i+j+3k)/2\in\mathcal O$，所以有真实极大序 $\mathcal O_{M'}\subset\mathcal O$。$\mathcal O$ 的右类数与 $M'$ 的类数皆为一。后一事实也由 Minkowski 界 $2\sqrt{11}/\pi<3$ 且 $2$ 在 $M'$ 惰直接得到。有限单位群 $H=\mathcal O^\times/\{\pm1\}=A_4$。三枚对合的转轴分别为 $i,j,k$，均与 $(1,1,3)$ 既不垂直也不平行；八枚三转的转轴各有三个绝对值相等的坐标。因此 $H\cap N(M'^\times)=1$。模 $p>500$ 亦然，因这些作用是有向带号坐标置换，非零坐标差的绝对值至多 $6$。

在 $3$，$M'$ 分裂。取 $V_3$ 为 $\mathrm{GL}_2(\mathbf F_3)\to S_3$ 拉回的标准二维表示。它是平凡中心的有限群尖点型：上三角的三阶幺幂在 $S_3$ 中是三循环，在 $V_3$ 上无不变向量。分裂环面模标量阶二，其非平凡元是 $S_4$ 的换位，投到分拆 $S_3$ 后仍为换位。故可取单位向量 $w_3$，被 $\mathcal O_{M',3}^{\times}$ 固定。

在 $p$，取每个 $\alpha:\mathbf F_p^\times\to\mathbf C^\times$，$\alpha^2\ne1$，以及平凡中心主系 $V_\alpha=\operatorname{Ind}(\alpha,\alpha^{-1})$。若 $M'_p$ 不分裂，其两几何根的范数二次式记为 $Q$，在射影线基上取系数 $\alpha(Q)^{-1}$ 的环面固定向量 $w$；其平方范数为 $p+1$。若 $M'_p$ 分裂，同一公式用在除两根外的开轨，在两根处取零；平方范数为 $p-1$。各系数按同一齐次基定义，对一般线性变换附上主系共同的行列式标量。对非平凡 $h\in H$，两条无序根对不同（上面的稳定子计算）。在不分裂时不相交；在分裂时至多有一个共同点。在不匹配的两根处，比值 $(Q\circ h)/Q$ 各有单零或单极，有限阶 Kummer 特征非平凡。去掉两根对的并（共享点即便消了分歧也去掉），秩一温和几何非平凡层的 $H_c^1$ 维数是所去点数减二，至多二。Weil 界给 $|\langle h w,w\rangle|\le2\sqrt p$。乘上 $\langle h w_3,w_3\rangle$ 的绝对值不增。于是
$$12\langle P_H(w_3\otimes w),w_3\otimes w\rangle\ge p-1-22\sqrt p>0\qquad (p>500).$$

在右类数一的定四元数双陪集上取矩阵系数 $\langle P_H(w_3\otimes w),(g_3,g_p)(w_3\otimes w)\rangle$，其余位取极大紧、无穷处权零。$M'$ 类数一且所有地方的环面单位固定所选向量，故平凡角色环面周期等于正测度乘该非零值。谱分解、Jacquet–Langlands 与 Waldspurger 给某个权二真形式 $g$，$L(g,1)L(g\chi_{-11},1)\ne0$。其 $2$ 型为 Steinberg 未歧扭，$3$ 型为上述深度零尖点型，$p$ 型为不同惯性角的分裂主系，中心平凡，水平 $18p^2$。这些是全 $6p$ 标记的真实有限型；$g$ 的其余地方球形。Kato 的秩零定理给 $A_g(\mathbf Q)$ 有限。[Waldspurger](https://www.numdam.org/item/CM_1985__54_2_173_0/)；[Kato §14](https://www.numdam.org/item/AST_2004__295__117_0/)。

## 二、同一原尖只读到一条旋转角

在 $2$，Steinberg 的满二层有限型是标准 $\mathrm{St}_2$；在 $3$ 为 $V_3$。在两处三旋转下各有两个相反的一维非平凡角。在 $p$，限制至原射影非裂环面 $C$ 得正则表示。与关系 $\Gamma=\theta_2^a\theta_J^b$ 配对的两组权是一对相反三元组，外反射交换它们；两项的反射不变和给一条真实 $G$ 不变直线，故在 $J_G$ 有相应的 $A_g$ 因子。即使辅助 $M'$ 在 $p$ 分裂，原 $G$ 不变向量仍使用原非裂环面。

若 $q\mid\operatorname{den}J$，原 Tate 论证给 $q\equiv\pm1\bmod p$、$q>p+1$ 及 $p\mid v_q(\operatorname{den}J)$。原 $p$ 项目惯性平凡，故 $\Gamma$ 未歧。原二挠惯性若非平凡只可能是 Tate 换位，但其符号域 $M$ 在 $q$ 未歧，故 $\theta_2$ 也未歧，Tate 估值为偶。由真混合关系 $\theta_J$ 未歧，又 $q\ne3$，所以三整除该估值。于是 $6p\mid v_q(\operatorname{den}J)$。在同一未歧扩张取原 Tate 标架；真尖 $c$ 与 $P$ 有同一约化，取 $T=q_E^{1/(6p)}$，$v_qT\ge1$。有理尖除子及 Manin–Drinfeld 使 $[P]-[c]$ 在每个上述 $A_g$ 中为挠。未歧良约化形式核无挠，该像为零。

固定同一 $q$ 嵌入和满水平尖，首 Whittaker 泛函对应两处幺幂的真非平凡加性特征。$2$ 处两个旋转角系数各为单位（换位幺幂交换二角，非平凡泛函取其差）。在 $3$，幺幂 $U_3$ 与分拆 $S_3$ 的旋转群相同，故 $V_3|_{U_3}$ 的两特征中恰有一个符合该加性特征。另一项严格为零，符合项为单位。这点利用物理三层的有序标架而与 $p$ 处取的任一 $\alpha$ 无关，因而两共轭三元组中读到的总是同一项。

在原非裂环面基固定非平方 $d=\tau^2$、原加性频率 $a_0\ne0$、$\zeta=\zeta_p^{a_0}$；固定上述选到的三阶角 $\kappa$ 或其逆。以 $\infty$ 坐标 $1$ 归一，所选 $p$ 向量的有限坐标为 $\alpha(x^2-d)^{-1}\kappa([x+\tau])$。商图反射的相位只会整体乘一个单位。定义
$$F(v)=\sum_{x^2=d+v}\kappa([x+\tau])\zeta^x,\qquad v\in\mathbf F_p^\times.$$
在同一剩余域，零 Abel–Jacobi 积分的首项给 $\sum_v\alpha(v)^{-1}F(v)=0$，对每个 $\alpha^2\ne1$ 同时成立。整性可用 [R2056 的同一尖整格论证](2026-12-07-an-absolute-bound-for-every-original-two-division-field-equal-to-the-rotation-cubic-quotient.md) §二：$q$ 不整除三个有限群的阶，规范新向量的平移整地张满不可约有限型，$p$ 处比较 Gauss 和为单位。$3$ 处有限型的首泛函经归一化后在唯一相符的幺幂角上为单位（投影分母三为单位），在其余角为零。$n\ge2$ 的积分项除 $T$ 后有赋值至少 $(n-1)v_qT-v_q(n)>0$。

乘法 Fourier 反演使 $F(v)=b_0+b_1(\frac vp)$。每个 Legendre 符号都有 $d+v$ 非平方的非零 $v$，因展开 $(1\pm(\frac vp))(1-(\frac{d+v}p))$ 的唯一二次和绝对值一，除去 $0,-d$ 后数目至少 $(p-1)/4-2>0$。故 $b_0=b_1=0$，而 $F(-d)=\kappa([\tau])=1$，因为 $[\tau]$ 阶二。矛盾证明整性。

## 三、与原参数的对接

若 $3\parallel p+1$，在每个 $q\ge5,\ q\ne p$ 且 $3\nmid v_q(J)>0$ 处，几何有限惯性含三阶元。原 $E[2]$ 看见该三转，$\theta_J$ 由 $T^3-J$ 的估值也看到它；$q\ne p$ 的几何三阶元在原 $p$ 项目环面中仍阶三，且 $3\parallel p+1$，所以 $\Gamma$ 不将它杀掉。由于 $q$ 不分歧于 $M$，三者在惯性上的非平凡三部同为温惯性的唯一三阶商。在 $\mathbf F_3$ 中，两非零数之和仍非零只可能在两数相等时发生；故 $\Gamma\theta_J^b$ 在 $q$ 未歧。在其余 $q\ge5,\ q\ne p$，由于 $J$ 整且 $3\mid v_qJ$ 或 $v_qJ=0$，$\theta_J$ 未歧，几何惯性没有三部（若有三部，则 $e=3,6$ 且 $3\nmid v_q\Delta_{\min}$，所以 $3\nmid v_qJ$）。因此 $\Gamma\theta_J^b$ 的所有远处分歧只可能在 $2,3,p$。这是一个指定的全局方向，不允许随 $q$ 更改 $b$。

$k(E[2])=M$ 给 $J=1728-3u^2$。整性强迫 $u\in\mathbf Z$。写原短式为 $y^2=x^3+Ax+B$，则 $-4A^3-27B^2=-3w^2$，可取 $u=72B/w$。Cardano 的两立方根底数为 $-B/2\pm w/6$，乘积是 $(-A/3)^3$；故 $\theta_2$ 的有理 Kummer 类可选为 $(u+24)/(u-24)$，反向给其倒数。$\theta_J$ 的类是 $-3(u+24)(u-24)$。两条真混合线分别由 $3(u+24)^2$、$3(u-24)^2$ 生成（可整体取逆）。特别有一侧 $u\pm24$ 在 $2,3,p$ 以外的素数赋值全被三整除；这不迫另一侧亦为立方。若 $p\nmid J$，两条原三分支在 $p$ 皆无三惯性，而原 $p$ 射影惯性在非零超奇异约化处含环面的整个三部（只有 $\bar J=0$、潜在好化度含三才能出现三指数，见 [R66 §2](../results/R66-cubic-conductor-nonvanishing-and-tate-primes.md)）；所以真混合还迫 $p\mid J$。本稿未给所有这些整点的原异常素数统一上界。