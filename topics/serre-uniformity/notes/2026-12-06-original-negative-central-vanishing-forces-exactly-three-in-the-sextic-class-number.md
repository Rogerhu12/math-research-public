# 从第二圆分层退回原六次普通类数

沿[第二圆分层稿](2026-12-06-the-second-cyclotomic-layer-of-the-original-negative-weight-four-class.md)，设 $p>37,\ p\equiv11\bmod24,\ 3\nmid h(D),\ k=1,\ e_3\ne0$。置 $C=\mathbf Q(c),\ c^3=2,\ D=\mathbf Q(\sqrt{-p}),\ M=CD,\ R_1=\mathbf Q(\zeta_9)^+,\ M_1=MR_1$，$d$ 在 $M/C$ 作二次反转。$S$ 表示倒置二、三处，$B_i=\mathrm{Cl}(\mathcal O_{M_i}[1/6])_3^{d-}$，$M_0=M$。则
$$
 L(f_-\chi_{-p},2)=0\ \Longrightarrow\
             \mathrm{Cl}(M)_3\simeq\mathbf Z/3.                    \tag{1}
$$
这里用 $M$ 的普通类群。特别 $9\mid h(M)$ 已排原负中央零。对于确属 R1912 的原浅三次点，遇此排除则剩原 $v_*(J_{p,1})\ge2$。若原未经饱和的 MW 格还满足 R1915 (1915.3)，则 R1915 (1915.4)、R1967 (10) 给正标签 $r_+\ge2$，并在真正的 $e_\alpha\Sha(E_0/H_{3p})[p]$、$e_{\chi^{-a-1}}\Sha(E_4/H_{3p})[p]$ 两槽各得至少二维 $\mathbf F_{p^2}$。此处不对实现这些类群型的素数作密度断言。

## 1. 六次域本身的非平凡分裂三类

按 R1997 对 $k=1$ 的定义，在 $D$ 有非零 $d-$ 的模二射线三字符 $\theta$，且两个三素的完整分解群均平凡。$M/D$ 三次非 Galois：若为 Galois，$M$ 已含 $C$ 的 Galois 闭包 $KC$，从次数相等得 $D=K=\mathbf Q(\mu_3)$，矛盾。所以 $\theta$ 限制到 $M$ 仍非零。$D_2=\mathbf Q_2(\mu_3)$，$M_w/D_2=D_2(\sqrt[3]2)/D_2$ 全歧温三。原射线三字符限制到这里未歧，因为它杀野惯性，而较小惯性的温生成元是原温生成元的三次方。$M$ 仅有一个二上素，$d$ 固定该素，故 $d-$ 未歧字符的当地 Frobenius 也为零。其余地方的限制保持原未歧或全裂条件。这就给 $B_0$ 一个非零三商。

$M_1/M$ 在三全歧。每个三位的底域为 $\mathbf Q_3(c)$；它与 $R_{1,3}$ 不交，而两域合成的 Galois 闭包为 $S_3\times C_3$，其中唯一的二次和循环三次子域均分歧，故合成全歧。因此 $M_1$ 与 $M$ 的 $S$-分裂 Hilbert 类域线性无交，普通 $S$-类群的范数满射（也可对常系数 $S$-分裂字符用限制单射对偶）。在三部分取 $d-$ 幂等仍满。因此 $(B_1)_{\mathrm{Gal}(M_1/M)}\twoheadrightarrow B_0$。若负中央为零，第二圆分层稿已证 $(B_1,t)=(\mathbf Z/9,-2)$，其余不变量仅为 $\mathbf Z/3$。结合前段，$B_0=\mathbf Z/3$。

## 2. 唯一可能被倒置丢掉的三类

$C$ 的判别式为 $-108$，Minkowski 界小于三，唯一二素为主理想 $(c)$，故 $h(C)=1$。二次范数及延拓使 $\mathrm{Cl}(M)_3$ 全在 $d-$。唯一二上素的三部为零。记 $\mathfrak P,d\mathfrak P$ 为 $M$ 的三上素。$C$ 中 $1+c$ 的范数为三，故 $\mathfrak P\,d\mathfrak P=(1+c)$。并且 $\mathfrak P^3=\mathfrak q_3\mathcal O_M$，而 $3\nmid h(D)$。因此 $[\mathfrak P]_3$ 至多阶三；它生成倒置 $S$ 所可能丢失的全部三类。

写 $U_S=\mathcal O_M[1/6]^\times,\ J=\mathrm{Gal}(M_1/M)$。若 $\nu$ 是 $R_{1,3}/\mathbf Q_3$ 的非零三字符，置
$$
 e(U_S)=\{\nu(N_{M_{\mathfrak P}/\mathbf Q_3}(v/dv)):v\in U_S\}\subset\mathbf F_3.
$$
有完整大小式
$$
                   |(B_1)_J|=|B_0|\,\frac{3}{|e(U_S)|}.            \tag{2}
$$
事实上每个 $J$-不变、$d-$ 的 $\mathbf Q_3/\mathbf Z_3$ 值普通 $S$-分裂字符唯一按 $d-$ 下降到 $M$。五项的通胀与障碍 $H^1,H^2(J,\mathbf Q_3/\mathbf Z_3)$ 都为 $d+$。所得字符在 $S$ 外未歧；在二位因扩张未歧及原字符分裂而未歧，再由 $d$ 固定唯一素，Frobenius 值必零。在两三位，局部须因子化经 $M_{1,\mathfrak P}/M_{\mathfrak P}$ 及其共轭，故是一对互逆字符，皆由唯一选择 $a\in\mathbf F_3$ 乘以 $\nu\circ N$ 给出。$\nu$ 杀 $3$；可取均匀元 $1+c$，其当地范数为 $3$。局部取值映射之核（即 $a=0$ 的下降字符）就是 $B_0^\vee$。允许值恰为 $\{a:a\,e(U_S)=0\}$，充分性由下段给出的 idèle 延拓，因此得 (2)。

假设 $[\mathfrak P]_3\ne0$。在 $M$ 的两个三位指定互逆的非零三次局部字符：在 $\mathfrak P$ 取 $\nu\circ N_{\mathbf Q_3(c)/\mathbf Q_3}$，在 $d\mathfrak P$ 取负，其中 $\nu$ 是 $R_{1,3}/\mathbf Q_3$ 的一个非平凡三字符；在二处指定全零。三位上的字符非零，因为 $R_{1,3}$ 与 $\mathbf Q_3(c)$ 不交。这对局部字符的和杀尽全局 $S$-单位。确实对任一 $S$-单位 $v$，令 $v'=v/dv$。因二素唯一且固定，其理想为 $(\mathfrak P/d\mathfrak P)^m$，而 $[\mathfrak P]_3$ 阶三，故 $3\mid m$。范数 $N_{M/D}(v')$ 的理想是 $(\mathfrak q_3/d\mathfrak q_3)^m$；因 $D$ 单位为 $\pm1$，有
$$
 N_{M/D}(v')^{h(D)}=\pm\beta_3^m,\qquad
 (\alpha_3)=\mathfrak q_3^{h(D)},\quad \beta_3=\alpha_3/d\alpha_3 .
$$
$3\nmid h(D)$，$\nu$ 遂杀当地 $N(v')$。这恰是上述两局部字符在对角 $v$ 的取值。

由 idèle 类群正合，所指定的局部字符延拓到 $M$ 一个常系数 $\mathbf Q_3/\mathbf Z_3$ 字符 $\xi$，在 $S$ 外未歧。具体将 $S$ 外所有局部单位除去；两三位及二位的乘积映入所得 idèle 类群的核为整体 $S$-单位。该乘积的像为开子群，其余商是有限 $S$-类群。用 $\mathbf Q_3/\mathbf Z_3$ 可除性延拓，仍连续且有限像。取 $d-$ 幂等，保持原局部取值。$\xi$ 拉回 $M_1$ 后成为真正 $S$-分裂、处处未歧、$J$-不变、$d-$ 的字符。在三处圆分局部字符经范数到 $R_{1,3}$ 的基变换全灭。

这一个不变字符不可能来自 $B_0^\vee$：若是，则减去底层相应分裂字符后的 $\xi$ 仅通胀自 $J$ 的常系数字符，后者在 $d$ 下为正，而差为负，必零。这与原 $\xi$ 在三处非零矛盾。故 $(B_1)_J$ 严格大于 $B_0$，和两者皆三矛盾。由此 $[\mathfrak P]_3=0$，证明 (1)。

## 3. Kummer 反射在最高位的边界

在本分支 $3\nmid h(F)$，所以 R1997 的非零 $U_F$ 根可取 $w\in\mathcal O_F[1/6]^\times$。若第 $n=1,2$ 层指定的满 $3^{n+1}$ 字符已存在，拉到 $L_n=KCDR_n$ 后取 $\mu_{3^{n+1}}$ Kummer 根 $\omega$。在模三坐标其为 $[w]$ 的某个非零倍，调生成元可写 $\omega=w z^3$。在 $S$ 外，未歧性给 $\mathrm{div}_S(\omega)=3^{n+1} I$，由 $w$ 是 $S$-单位随即有 $3^n I=\mathrm{div}_S(z)$。所以相伴的镜像 $S$-理想类至多阶 $3^n$。满阶字符本身不能强制这一镜像类满 $3^{n+1}$ 阶，也就不能仅从这项反射把最高一位的相对圆分倍率认作自动。此边界并不证明存在实现任何特定失败群型的素数。
