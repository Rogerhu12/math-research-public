# R1391　完全定义在全实域上的负二同源、固定降层模型及惰性位的单侧平方

**状态：已证明的原模型整化与固定目标必要条件；大指标排除及绝对统一性仍 OPEN。**

2026-11-29。取 R1388–1390 的同一四域、真奇指标完幂及两有向参数 $T_\pm$。在 $F=\mathbf Q(\sqrt d), L=F(\sqrt3)$ 中令 $\sigma$ 翻 $\sqrt3$，$h$ 同时翻 $\sqrt3,\sqrt d$。可在原有限降层问题内同时取两列的全局二次扭，使每一列的二同源到其 $\sigma$-共轭完全定义于 $L$，而且 $\mu^\sigma\mu=[-2]$，两列也由 $h$ 精确交换。相应的固定椭圆目标经奇次 $L$-同源到标记中心后也有上述定义域和同一负号。对 $L/F$ 惰性的任一好位，原列及固定目标的迹均形如 $2Q-2b^2$，$Q$ 为底位范数。这还把模 $p$ 同余强迫二者整迹完全相等的范围从 $Q$ 一次扩大到 $Q<p^2/8$。这些条件包括原 $r=1$ 的真实标记参考。

## 1　由底域 F 同时给出半稳定的真模型

$T^\sigma=1/T,\ T_+^h=T_-$ 见 R1390 §1 及 R1388 §1。记 $z=T/(1+T)$，于是 $z^\sigma=1-z$。取 $\gamma_\pm=1\pm\sqrt3$，$N_{L/F}\gamma=-2,\ \gamma_+^h=\gamma_-$。这两个元素全在 $2$ 外为单位。对一列先设
$$
 {\cal E}(T,f):y^2=x^3+2\gamma f\,x^2+\gamma^2 f^2 z\,x,\qquad
 c_4=16\gamma^2 f^2(4-3z),\quad
 \Delta=64\gamma^6 f^6 z^2(1-z),                                     \tag{DC.1}
$$
其中 $f\in F^\times$ 待选。在 $F/\mathbf Q$，只有 $2,d$ 分歧，且无实变复处；$-1$ 不是全局范数，因为 $d\equiv3\bmod4$ 时，在 $\mathbf Q_d(\sqrt d)/\mathbf Q_d$ 全分歧二次扩张中，范数单位的剩余类必为平方，$-1$ 非平方。普通歧义类数公式遂给 $|\mathrm{Cl}(F)^{\operatorname{Gal}(F/\mathbf Q)}|=2/2=1$。共轭在理想类群上是取逆，故 $\mathrm{Cl}(F)[2]=0$，亦有 $\mathrm{Cl}(F)/2=0$。

对 $F$ 的 $v\nmid6$，$L/F$ 未分歧，规范整数赋值在增底时不变。若任何 $w|v$ 有 $w(T)\ne0$，指定 $v(f)$ 为偶。这时约去 $f$ 的平方因子，可视其为当地单位；当 $w(T)>0$，$w(z)=w(T)>0$ 且 $1-z$ 为单位；当 $w(T)<0$，$z$ 为单位且 $w(1-z)=-w(T)>0$。两种情形 $c_4$ 均为单位，得到真乘性和 R1388 的两个最小判别式赋值 $2w(T)$、$-w(T)$。它们在 $w\mid p$ 也为 $p$ 倍。

若 $w(T)=0$，置 $e=w(1+T)\ge0$。它是偶数，因为 $1+T=\kappa s^2$ 且 R1388 选 $\kappa$ 为 $S=\{w\mid6\}$ 外单位。$e$ 在所有 $w|v$ 相同：分裂时 $\sigma$ 交换两位且 $1+1/T=(1+T)/T$，惰性时只有一位。指定 $v(f)\equiv e/2\bmod2$。以平方调整到当地 $v(f)=e/2$ 后，(DC.1) 的 $a_2,a_4$ 均整，而 $\Delta$ 为单位：$e>0$ 时 $w(z)=w(1-z)=-e$，$3e-3e=0$；$e=0$ 时两因子皆为单位。故此处好。所有奇赋值指定只有有限个，乘理想平方取主理想，靠上述 $\mathrm{Cl}(F)/2=0$ 同时实现。先为正列取 $f_+$，然后令 $f_-=h(f_+)\in F$；因 $h$ 交换两列、保持 $S$，所有指定奇偶自然交换，(DC.1) 给 $\mathcal E_-=\mathcal E_+^h$ 为同一系数模型的等式。

精确比较 R1388 的模型。以该篇原共同扭 $D$、固定 $\kappa$ 和 (DF.1) 的 $s$，(DC.1) 由 (DF.2) 的已扭模型再扭 $\xi=\gamma f/(D\kappa s)$ 得到。对 $w\nmid6$，在 $w(T)>0$ 时 $w(s)=0,\ w(D)$ 偶、$w(f)$ 偶；在 $w(T)=-2a<0$ 时 $w(s)=-a,\ w(D)\equiv a\bmod2,\ w(f)$ 偶；在 $w(T)=0$ 时 $w(s)=e/2,\ w(D)$ 偶、$w(f)\equiv e/2\bmod2$。故 $w(\xi)$ 全偶。固定数域中这类平方类构成有限集：由 $S$-单位模平方及 $S$-理想类群二挠的标准短正合列，或直接用 R1388 的奇 $S$-类数。因而每一原固定目标只需施以该有限集内的二次扭，即覆盖 (DC.1) 的真实模 $p$ 目标；扭在 $S$ 外不分歧，仍好于 $S$ 外。两列的 $\xi$ 不要求相等，真正等式 $\mathcal E_-=\mathcal E_+^h$ 来自它们共用上述 $f_+,f_+^h$ 和实际 $T_+,T_+^h$，没有假定 R1388 的 $D$ 是 $h$-不变。原平方类、局部 $3$ 的混合型和联合项目不等均保持，必要时将原阈值对这些有限扭取最大。

## 2　全局微分给确切负号

在 (DC.1) 上对 $(0,0)$ 作标准规范化二商 $\phi:{\cal E}\to{\cal E}'$，目标为
$$
 (y')^2=(x')^3-4\gamma f(x')^2+4\gamma^2 f^2(1-z)x'.
$$
$\phi$ 对标准不变微分的拉回为恒等。令 $\lambda:{\cal E}^\sigma\to{\cal E}'$ 作用为 $(x,y)\mapsto(\gamma^2x,\gamma^3y)$。由于 $f^\sigma=f,\ \gamma\gamma^\sigma=-2,\ z^\sigma=1-z$，两项系数逐一相等，$\lambda$ 在 $L$ 定义，$\lambda^*\omega_{{\cal E}'}=\gamma^{-1}\omega_{{\cal E}^\sigma}$。因此
$$
 \mu=\lambda^{-1}\phi:{\cal E}\to{\cal E}^\sigma,\qquad
 \mu^*\omega_{{\cal E}^\sigma}=\gamma\omega_{\cal E},\qquad
 \mu^\sigma\mu=[-2].                                                   \tag{DC.2}
$$
最后等式由微分乘 $\gamma^\sigma\gamma=-2$ 且特征零微分在椭圆端同态上忠实得到。因为 $\mu$ 定义于 $L$，对每个外陪集 $g\in G_F\setminus G_L$ 真有 $g\mu=\mu^\sigma$，不再有随惯性或位变化的符号。

对底域 $F$ 素位 $\mathfrak q\nmid6d$ 在 $L$ 惰性，记 $Q=N\mathfrak q$、$w|\mathfrak q$。原曲线一概在此好，R1390 §1 的证明可取 $\mu^\sigma\circ\mathrm{Fr}_Q$，平方为 $[-2]\mathrm{Fr}_{Q^2}$。其整数迹 $t$ 给 $t^2=2(2Q-a_w)$，因此 $2\mid t$，得
$$
               a_w({\cal E})=2Q-2b^2,\qquad b=t/2\in\mathbf Z,
                     \quad |b|\le\sqrt{2Q}.                             \tag{DC.3}
$$
此有号平方同样包括特殊约化 $j$；用同一几何好纤维和全局 (DC.2) 专化。

## 3　固定候选在 L 上的中心边及整平方迹的同步范围

R1389 的真固定椭圆实现加 §1 的有限扭，给固定有限条 $E/L$，每个充分大 $p$ 的 (DC.1) 在其一有 $\mathcal E[p]\simeq E[p]$。对一列在一个固定 $w\nmid6d$ 若原曲线乘性，$\pm(Nw+1)$ 与目标真 Hasse 迹不同，对充分大 $p$ 已排；在所需的 $w,\sigma w$ 可同时做。因此由原曲线的 $L$-有理 (DC.2) 得 $a_w(E)=a_{\sigma w}(E)$ 于全部上述好位。量词与 R1390 相同：对每个违反者选一个固定位作见证，再在有限候选取阈值，不在变化 $w$ 上强提模 $p$ 同余。Chebotarev、Brauer–Nesbitt 及 Faltings 同源定理遂给 $E$ 和 $E^\sigma$ 的 **$L$-有理**同源。同时所有上述惰性位都给 (DC.3) 的固定目标版本，也是各违反者选一个固定位。两列间因 $\mathcal E_-=\mathcal E_+^h$，同样对任何不匹配的固定目标对选一固定位，排除后 $E_-$ 与 $E_+^h$ 在 $L$ 上同源。故可取负列为正列的 $h$-共轭；有限目标间同源度的素因子可加入阈值。

取原始 $\alpha:E\to E^\sigma$；非零 $L$-有理同源存在且非 CM，故 $\operatorname{Hom}_{\bar L}(E,E^\sigma)$ 的整个秩一格在 $L$ 定义。由 R1390 §§2–3（对本有限扭，同一平方论证适用），其度数 $n=2m^2,\ m$ 奇。现在 $\alpha^\sigma\alpha$ 的符号在全局固定。若为 $[+n]$，取大辅助素 $\ell\nmid 2n$，令 $E[\ell]$ 在 $G_L$ 满 $\mathrm{GL}_2$。R1390 的外陪集矩阵取 $\alpha^\sigma\circ g$，平方为 $n\rho_\ell(g^2)$。令其迹零、行列式 $nu$，其中 $u\ne0$ 且 $2u$ 非平方，满像确保此选择存在。于是在相应惰性 Frobenius 的有限商代表上 $a_w\equiv-2u,\ Q\equiv u\bmod\ell$，$Q-a_w/2\equiv2u$ 非平方。由 R1390 的正规扩张及 Chebotarev 取一固定 $\mathfrak q$，违反 (DC.3)。故 $\alpha^\sigma\alpha=[-n]$。

取 R1390 的奇度商 $\phi_0:E\to E_*=E/H_m$。原始同源分解为 $\widehat{\phi_0^\sigma}\,\mu_*\,\phi_0$，其中 $\mu_*:E_*\to E_*^\sigma$ 是标记的度二同源：$\ker\alpha$ 循环且 $\alpha^\sigma=\pm\hat\alpha$，故末段对偶核为 $\sigma H_m$；两端商和中箭头因 $\alpha,\phi_0,\phi_0^\sigma$ 全在 $L$ 定义，亦在 $L$ 定义（也可在 $\mathrm{Hom}^0$ 中以 $\phi_0^\sigma\,\alpha\,\hat\phi_0/m^2$ 表示，再用上述核分解验证其真整性）。复合该分解给 $\mu_*^\sigma\mu_*=[-2]$。任选负列为这条中心曲线的 $h$-共轭，正负定向相容，因为 $h(\kappa_+)=\kappa_-$ 在平方类中，奇同源保整个二挠模；若先需要换到二邻作 R1389 的原定向，采用其 $\sigma$-共轭仍有 (DC.2) 式复合。两中心的 (DC.3) 因此在每个惰性好位都由实际几何端同态给出。

特别对 $\mathfrak q\nmid6dp$ 惰性、$Q<p^2/8$，由两真模 $p$ 表示同构，(DC.3) 给 $b_{\cal E}^2\equiv b_{E_*}^2\bmod p$。两整数的绝对值均小于 $p/2$，故它们仅差符号，从而
$$
                       a_w({\cal E})=a_w(E_*) .                          \tag{DC.4}
$$
在这个随 $p$ 增大的范围得到精确整迹，用到了已实现于两个真模型的同侧根，有别于单用 $|a_w|\le2Q$ 提升同余。

最后，$A=\operatorname{Res}_{L/F}\mathcal E$ 是真 $F$ 上阿贝尔曲面。过 $L$ 分解为 $\mathcal E\times\mathcal E^\sigma$；两因子非 CM 且由 (DC.2) 在 $L$ 同源，故其全有理端代数为 $M_2(\mathbf Q)$。交换两个因子及其 $\sigma$-同源的下降作用，在用 $\mu$ 识别两个有理同源因子后，是由交换算子（平方 $-2$）共轭给出。逐矩阵亦可看出不变元恰为两个相同对角有理数及由 $\mu,\mu^\sigma$ 组成的一个共同非对角有理倍，所以
$$
                        \operatorname{End}_F^0 A=\mathbf Q(\sqrt{-2}).
$$
固定中心也同样成立。原 $r=1$ 的两曲线本身已经符合这些完全定义的结论；(DC.4) 是高指标同余的必要条件。全文纸面，未运行数学程序。

## 来源

- [R1388](R1388-original-quartic-Hilbert-double-Frey-and-independent-large-images.md) §§1–5：原两列、同一全局整扭、全部局部最小判别式及有限 Hilbert 目标；[R1389](R1389-original-Hilbert-target-elliptic-realization-and-oriented-two-torsion.md)：真实椭圆实现和两条指定二挠特征。
- [R1390](R1390-original-inert-prime-square-traces-and-two-isogeny-center.md) §§1–3：原惰性素位的真实端同态、辅助素数与外陪集矩阵、实际循环核的中心；该篇列明本篇所用 Serre (1972) 开像与 Faltings (1983；1984 勘误) 同源定理的准确范围。
- Franz Lemmermeyer, *The ambiguous class number formula revisited* (2013), [Theorem 1](https://arxiv.org/pdf/1309.1071#page=1)：普通二次歧义类数式。本篇 §1 已逐一给出两有限分歧位、无无穷分歧和单位范数指数。
