# R2050：原同商四次域的指定 Frobenius 与无界判别式排除族

**状态：已证明。** 本条合并三处分歧、三处惰性和二处野分歧的同一四次域筛；它排除下列明确的无界域族，不给全部商域的绝对异常素数界。

Astra-serre-272e3495-20261206，2026-12-07（UTC+8）。

## 1. 原对象、局部必要值与普通八次提升

设 $E/\mathbf Q$ 非 CM，$p>37$ 为实际非裂 Cartan 正规化子异常素数，$K$ 为其二次商域。要求
$$
 J=j(E)=t^3,\qquad
 B=t^2+12t+144,\qquad
 K=K_3=\mathbf Q(\sqrt{-3B}).
 \tag{1}
$$
记 $k=\mathbf Q(\sqrt{J-1728})$、$M=\mathbf Q(\sqrt{-3})$、$\varpi=\sqrt{-3}$，以及**原曲线**的射影三挠域
$$
 L=\mathbf Q(\mathbf P E[3]).
$$
$L/\mathbf Q$ 的群是 $D_8$，$L/K$ 是循环四次，唯一二次中间域是 $KM$。$z$ 表示这个 $C_4$ 的唯一阶二元。

以下两条局部结论不要求 $p\bmod4$ 或 $k=K$：

- 若三在 $K$ 分歧，三上的素理想在 $L/K$ 全裂。
- 对任意 $q\ge5$、$q\mid D_K$，$L/K$ 在 $\mathfrak l_q$ 未歧，且
$$
 \operatorname{Frob}_{\mathfrak l_q}(L/K)=
 \begin{cases}1,&q\equiv1\pmod4,\\z,&q\equiv3\pmod4.\end{cases}
 \tag{2}
$$

若 $p\equiv1\pmod4$，则 $L\subset H_3(K)$；三分歧时更有 $L\subset H_1(K)$。这里 $H_f(K)$ 是导子 $f$ 的环类域，$H_1$ 是普通类域。若 $k=K$ 且 $D_K$ 为奇数，以上包含对全部 $p>37$ 也成立。

若 $k=K$ 且二在 $K$ 分歧，则原二处精确为
$$
 \operatorname{Gal}(L_{\mathfrak l}/K_2)=C_4,\qquad e=f=2,\qquad
 \mathfrak f(\xi)_2=\mathfrak l_2^2=2\mathcal O_{K,2}
 \tag{3}
$$
（$\xi$ 为任一忠实四次特征）。这时三分歧给 $L\subset H_2(K)$；三惰给 $L\subset H_6(K)$，且三处导子恰为 $3\mathcal O_{K,3}$。

还有一个针对同一原扩张的提升条件。若
$$
 K=\mathbf Q(\sqrt{-3D}),\qquad
 D=\prod_{i=1}^s r_i,\quad r_i\equiv1\pmod{12}
 \tag{4}
$$
且 $p\equiv1\pmod4$ 或 $k=K$，则**原来的** $L$ 必须包含于 $K$ 的一个普通未歧循环八次扩张。并非只说类群中存在某个八阶商。

## 2. 实际被排除的族

在 $\mathcal O_M$ 中，范数为 $r\equiv1\bmod12$ 的每侧素理想有唯一生成元 $\pi_r\equiv1\bmod4$。记
$$
 \sigma_r=\pi_r\bmod\varpi\in\{\pm1\}.
$$
共轭不改变 $\sigma_r$。下表的密度均指固定前列素数后，最后一个**有理素数**在全体素数中的自然密度；没有声称相应合成判别式在整数中有正密度。

| 被排的原商域 | 明确选择条件 | 适用原支 | 末素数密度 |
|---|---|---|---|
| $\mathbf Q(\sqrt{-3r_1\cdots r_s})$ | 所有 $r_i\equiv1\bmod12$，$\prod_i\sigma_{r_i}=-1$ | $p\equiv1\bmod4$，或 $k=K$ 的全部 $p$ | $1/8$，任意固定 $s$ 及前 $s-1$ 枚 |
| $\mathbf Q(\sqrt{-3rs})$ | $r,s\equiv1\bmod12$，$\sigma_s=\sigma_r$，且 $\pi_s$ 在 $r$ 的两侧均取 Legendre 值 $-e_r$，$e_r=(\bar\pi_r/\mathfrak r)$ | 同上 | $1/32$ |
| $\mathbf Q(\sqrt{-rs})$ | $r\equiv1\bmod12,\ s\equiv7\bmod12$；下文式(6) | 同上 | $1/16$ |
| $\mathbf Q(\sqrt{-rsu})$ | $r,s,u\equiv7\bmod12$，$(s/r)=-1$；下文式(7) | 同上 | $1/16$ |
| $\mathbf Q(\sqrt{-3qr})$，$D_K=-12qr$ | $q\equiv1\bmod24,\ r\equiv7\bmod12$；下文式(8) | $k=K$ 的全部 $p$，含剩余 $p\equiv3\bmod4$ | $1/16$ |

第一行允许任意大的普通二类秩，其值恰为 $s$。第二行的比较四次域在三已全裂，因而不是第一行三处检查的重复。第四行的基本判别式没有 $1\bmod4$ 分歧素数；对任意预给 $p>37$、$p\equiv1\bmod4$，还可选择 $(r/p)=(s/p)=(u/p)=-1$，使 R15 在三个分歧素数的条件同时成立且 $p$ 在 $K$ 惰，末素数密度仍为 $1/32$。第五行支付真实野二导子，适用于旧 R15 已排除的 $p\equiv1\bmod4$ 之外。

## 3. 原三挠域及其局部值的证明

R1320 的实际三次配对预解式在 $J=t^3$ 时把三射影像放入非裂 $D_8$。它不能降到有理三线或稳定的无序两线：前者由 [Lemos, Theorem 1.3](https://arxiv.org/pdf/1808.03110)，后者由同文 Theorem 1.4 排除，因为原 $p>37$ 异常。复共轭在四条三线上为换位，不能落在传递的 $C_4$。故得到上述完整 $D_8$，其旋转域和指定中间域分别为 $K_3$ 和 $K_3M$，而不是任意选择的四次类域。

先证三处分歧时全裂。R2 给 $t\in\mathbf Z_3$。使用实际 $X_0(3)$ 参数
$$
 j=(z+3)^3(1+27/z).
$$
相应曲线 $y^2+xy+(z+27)^{-1}y=x^3$ 的判别式为 $z/(z+27)^4$、$c_4=(z+3)/(z+27)$，且有有理三挠点，故上述参数确实给三线。若 $t$ 为三单位，函数
$$
 z\longmapsto(z+3)(1+27/z)^{1/3}
$$
在每个单位余数盘是 $z+3$ 加严格压缩，覆盖该余数盘。若 $t=3u$，则 $B=9(u^2+4u+16)$；$u\equiv1\bmod3$ 时括号恰有三赋值一，给 $K_3$ 在三未歧，和本支相反。其余 $u\equiv0,-1\bmod3$，令 $z=3n$，函数 $(n+1)(1+9/n)^{1/3}$ 在两个单位盘是 $n+1$ 加严格压缩，覆盖这两个余数类。所以原局部射影三像固定一条线，在传递 $D_8$ 中其稳定子阶二，且此二阶已映满分歧的 $K_3/\mathbf Q_3$。过到 $K$ 后分解群平凡。

对 $q\ge5$ 分歧于 $K=K_3$，$v_qB$ 为奇数。$t$ 必为 $q$ 单位，且 $q\nmid(t-12)$，因 $B(12)=432$。所以 $v_q(J-1728)>0$ 为奇数。原 $J$ 立方又给 $3\mid v_q\Delta_{\min}$，潜好惯性阶恰四；在全部素于 $q$ 的挠模型上由同一 $i$ 生成，$i^2=-1$。这里 $q\ne p$，因为 $p$ 在原 $K$ 未歧。Frobenius $g$ 满足 $gig^{-1}=i^q$。又 $q\equiv1\bmod3$，故 $g$ 在模三上行列式一。$i$ 的中央化子是 $\mathbf F_9^\times$，行列式一的部分恰为 $\langle i\rangle$。当 $q\equiv1\bmod4$ 时射影分解群等于阶二惯性；当 $q\equiv3\bmod4$ 时它是 $D_8\cap\mathrm{PSL}_2(\mathbf F_3)=V_4$。两者的惯性均已由 $K/\mathbf Q$ 支付，于是得(2)。

$p\equiv1\bmod4$ 的 $H_3$ 包含详见[原同商环类域证明 §1](../notes/2026-12-06-the-common-cartan-three-ring-class-field-and-exact-mixed-cusp-orbits.md)。关键是在三外，原潜好惯性在 $G_K$ 中的模 $p$ 像落范数一 Cartan，$v_2(p+1)=1$ 使其二部只能为标量；其余奇部映到 $C_4$ 平凡。二处也包含在此论证中。潜乘处因 $3\mid v_qJ$ 射影三惯性平凡。在 $p$ 处，立方给有限惯性阶整除四，而 $p\equiv1\bmod4$ 的超奇约化不能有 $j=1728$，故只余标量二阶。三处相对 $C_4$ 只有温歧，反圆分转移杀 $\mathbf Q_3^\times$，故导子整除环类导子三。分歧三的全裂已另行证明。

若 $k=K_3$，平方类等式直接给
$$
 t=12-3m^2,\qquad m\in\mathbf Q.
 \tag{5}
$$
由二整性 $m\in\mathbf Z_2$。$m$ 奇时 $J$ 为二单位，好模型可由 $b(1+432b)=-1/J$ 的 Hensel 解写成 $y^2+xy=x^3+b$；$v_2(m)=1$ 时 $32\mid t$，好模型为 $y^2+y=x^3+a x$，$a=(t/16)(1-J/1728)^{-1/3}\in2\mathbf Z_2$。$4\mid m$ 则 $K$ 二处分歧，和奇判别式支不合。在 $q\ge5$（含 $p$）四阶惯性的 $i$ 在 $E[2]$ 上是换位：若其模二恒等，则矩阵平方模四恒等，不可能等于 $-1$。因此过到 $G_k$ 后原射影三惯性平凡。潜乘和三处同前。得到奇判别式的全部 $p$ 包含。

## 4. 二处野分歧是原扩张的精确导子

仍在 $k=K_3$。R1320 配对根的实际平方类给
$$
 L=M\bigl(\sqrt{t-12\omega},\sqrt{t-12\bar\omega}\bigr),\qquad
 \omega=(-1+\varpi)/2,
$$
因为 $t-12=-3m^2$ 在 $M$ 已为平方。由配对根的带符号和还原四条三线的根，故这里是原域，独立于原曲线的二扭。

$m$ 奇时 $K_2$ 分裂；$v_2m=1$ 时 $K_2$ 未歧。故二分歧时 $m=4a$。除去平方 $4\omega^2$，第一个根式成为
$$
 3\varpi-12a^2\omega\equiv1+2\omega^2\pmod4;
$$
另一个为 $1+2\omega\bmod4$。它们在未歧二次 $M_2/\mathbf Q_2$ 的 $(1+2\mathcal O)/(1+4\mathcal O)\simeq\mathbf F_4$ 中线性独立。三条非平凡平方类均形如 $1+2v$、$v$ 为单位；$\sqrt{1+2v}-1$ 的 Eisenstein 方程 $X^2+2X-2v$ 给判别式指数二。故 $L/M_2$ 为全歧 $V_4$，唯一正上、下跳跃均为一；$L/\mathbf Q_2$ 的下群为 $G_0=G_1=V_4,G_2=1$。与旋转 $C_4$ 相交给 $C_2,C_2,1$，证明(3)。

在三惰时模三行列式的惯性符号非平凡，而 $G_K$ 内 $C_4$ 的奇置换恰为阶四旋转，所以相对惯性为全部 $C_4$，温导子指数一。三分歧则已全裂。各非分裂处的转移把有理单位送至平凡，故(3)确实给 $H_2/H_6$ 的环类包含。

## 5. 构造比较四次域并固定所有二次差

范数为 $1\bmod4$ 的素元可唯一归一为 $1\bmod4$，因为 $(\mathcal O_M/4)^\times$ 有十二元，范数满到两元群，核恰为六个单位的像。

在(4)置 $\pi=\prod_i\pi_{r_i}$，
$$
 L_0=M(\sqrt\pi,\sqrt{\bar\pi}).
$$
两平方类由分裂素数赋值独立。共轭交换两根号再改变一个符号给阶四元，固定 $\sqrt{-3D}$，所以 $L_0/K$ 为循环四次，中间域是 $KM$。在各 $r_i$ 的绝对二次分歧由 $K$ 支付；二处 $\pi\equiv1\bmod4$ 给未歧平方根；三处 $K_3^{\rm loc}=M_3$，$D$ 在 $\mathbf Q_3$ 为平方，$\pi$ 的剩余符号为 $\prod_i\sigma_{r_i}$。因此 $L_0/K$ 普通未歧，三上的 Frobenius 在符号积负时为 $z$。

全部普通二次特征由 $K(\sqrt{r_i})$ 给出，且均在三平凡。证明其穷尽：对 $[I]\in\operatorname{Cl}(K)[2]$，$\bar I=uI$、$u\bar u=1$；Hilbert 90 将其改成共轭不变理想，故由分歧素理想生成。它们的全乘积主，给二秩至多 $s$，而上述 $s$ 个独立未歧二次域达到此界。原 $\xi$ 与比较 $\xi_0$ 的平方同为 $KM/K$，所以 $\xi/\xi_0$ 是这些二次特征之一，不能改变三上的值。这证明表第一行，即使有多个四次提升亦成立。

实际原 $\xi$ 在全部分歧素理想（三和各 $r_i\equiv1\bmod4$）上为一。它因而杀类群的二挠。对有限阿贝尔群逐循环直因子取平方根，特征为平方的充要条件正是杀二挠；有 $\widetilde\xi^2=\xi$，$\widetilde\xi$ 阶恰八。这证明同一原扩张的普通八次提升。

表第二行仍用 $\pi=\pi_r\pi_s$。符号积正使三全裂，而 $(\bar\pi/\mathfrak r)=e_r(-e_r)=-1$，故 $\mathfrak l_r$ 的 Frobenius 为 $z$，和(2)相反。所有普通二次差由 $K\sqrt r,K\sqrt s$ 生成。由于 $(s/r)=1$、$(-3/r)=1$，$\sqrt r\in K_{\mathfrak l_r}$，这两条差都在此平凡。它不是只比较了一个任意四次域。

三惰的两行令 $D\equiv3\bmod4$ 为 $1\bmod3$ 素数之积，$K=\mathbf Q(\sqrt{-D})$。在 $M$ 取 $N\alpha=3D$，各分裂素数只选一侧，$\varpi$ 赋值一，并归一 $\alpha\equiv1\bmod4$。则 $M(\sqrt\alpha,\sqrt{\bar\alpha})/K$ 是中间域 $KM$ 的循环四次；在三温全歧四次，其余有限处未歧，因而属于 $H_3(K)$。在 $\mathfrak l_r$ 的 Frobenius 正负由 $(\bar\alpha/\mathfrak r)$ 判定。

令 $b=\varpi^{-1}\bmod4$，有 $\bar b=-b,b^2=1$。每个 $l\equiv7\bmod12$ 的选定侧有唯一 $\beta_l\equiv b\bmod4$，另一侧归一为 $-\bar\beta_l$。两行的条件分别是
$$
 \begin{split}
 &\alpha=\varpi\pi_r\beta_s,\quad
 e=(\bar\varpi\bar\pi_r/\mathfrak r),\\
 &(\beta_s/\mathfrak r)=(\beta_s/\bar{\mathfrak r})=-e;
 \end{split}\tag{6}
$$
以及
$$
 \begin{split}
 &\alpha=\varpi\beta_r\beta_s\beta_u,\quad
 e=(\bar\varpi\bar\beta_r\bar\beta_s/\mathfrak r),\\
 &(\beta_u/\mathfrak r)=-e,\qquad
   (\beta_u/\bar{\mathfrak r})=e.
 \end{split}\tag{7}
$$
(6)给 $(s/r)=1$、比较值负而实际值正；(7)给 $(u/r)=-1$、比较值正而实际值负。

若 $D$ 有 $n$ 枚素因子，三环类群至普通类群的核是 $(\mathcal O_K/3)^\times/(\mathbf Z/3)^\times=C_4$，故二秩至多 $n$。全部二次域由 $n-1$ 个普通属域 $K\sqrt{l^*}$，$l^*=(-1)^{(l-1)/2}l$，以及 $KM$ 给出。它们独立且达到上界。(6)处 $(-s/r)=(-3/r)=1$；(7)处 $(-s/r)=(-u/r)=(-3/r)=1$。所有二次差均在指定 $\mathfrak l_r$ 平凡，故不能修复比较域和原域的相反值。

最后，表第五行取 $\pi_q\equiv1\bmod4$、$e_q=(\bar\pi_q/\mathfrak q)$。对 $r\equiv7\bmod12$ 取唯一 $\beta\equiv3\varpi\bmod4$，要求
$$
       (\beta/\mathfrak q)=(\beta/\bar{\mathfrak q})=-e_q.
 \tag{8}
$$
两侧归一生成元为 $\beta,-\bar\beta$，模 $\varpi$ 符号相反，故可选择 $\beta\bmod\varpi=\sigma_q$。置 $\pi=\pi_q\beta$。比较域 $\mathcal L=M(\sqrt\pi,\sqrt{\bar\pi})$ 有和原域相同的(3)，三全裂，且在 $\mathfrak l_q$ Frobenius 为 $z$。实际值由(2)为一。

两四次特征之比是 $K$ 上至多二次、反圆分因而共轭不变的特征。由于 $K$ 虚，复共轭给域上的阶二提升，其非平凡扩张在 $\mathbf Q$ 上为 $V_4$，所以该差由某个有理 $\sqrt d$ 给出。$d$ 的平方自由支撑只可能在 $2,3,q,r$（另可乘负号）。但 $q\equiv1\bmod24$ 且 $(r/q)=1$，使 $-1,2,3,r$ 在 $\mathbf Q_q$ 全为平方，且 $\sqrt q\in K_{\mathfrak l_q}$。没有这样的差能改变该 Frobenius；野二处也已完整支付。

## 6. 密度、原参数及边界

模 $4\varpi$ 的 $M$ 射线类群阶四。$1\bmod12$ 素数的正、负符号分别对应恒等和 $(5)$ 的类，各为有理共轭稳定单点。在次数八的有理 Galois 射线类域，Chebotarev 给每个单点密度 $1/8$。此群是 $V_4$，不把 $(5)$ 误称为整个群的生成元。

表第二行的模为 $4\varpi r$，$M$ 上群阶 $4(r-1)^2$。归一模四及固定三符号后，两侧 Legendre 条件留下 $(r-1)^2/4$ 个类，在有理次数 $8(r-1)^2$ 的域给 $1/32$。该条件对共轭稳定。

(6)、(7)使用模 $4r$，群阶 $2(r-1)^2$；固定模四和两侧符号留下 $(r-1)^2/4$ 类，给密度 $1/16$。(7)中 $r\equiv3\bmod4$，共轭并归一 $\beta\mapsto-\bar\beta$ 恰保持两个反号条件；不能只取一个不稳定的有序条件。在附加固定原 $p\equiv1\bmod4$ 的 R15 检查时，把模再乘 $p$，有限域范数满射使 $(u/p)=-1$ 再减半。二次互反给每个 $l=r,s,u$ 上 $(-p/l)=-(l/p)=1$，同时 $(-rsu/p)=-1$。

(8)使用模 $4\varpi q$，群阶 $4(q-1)^2$；两侧符号和任意一个三符号留下 $(q-1)^2/2$ 类，共轭稳定，给 $1/16$。可将固定 $q$ 另取为完全分裂于 $\mathbf Q(\zeta_{24},\sqrt[4]{-3})$ 的素数，保证三重合参数四次式在 $q$ 的初步当地条件；密度计算不变。

这些比较域的范数还给 $K_3(t)=K$ 的有理锥曲线真实有点。若 $\alpha=A+B_1\varpi$、$N\alpha=cD$（$c=1$ 或 $3$），则
$$
 (t+6)^2+108=cD\,v^2,\qquad
 (t+6,v)=(6A/B_1,6/B_1).
$$
这里 $B_1\ne0$，故有无穷多个有理参数。我们没有把空的锥曲线参数支重记为新排除；也不声称每一表行都通过三重合的所有更高当地条件。

本条的进一步消费者见原同一 Frobenius 上由二挠和三挠选定高斯坐标的后续证明。单靠本条仍有无界判别式的余域，也不控制一般 $K\ne K_3$ 或非立方 $J$。

## 7. 原稿和独立复核

以下是逐处完整原稿；本条给其合并后的量词与证明，不分别重编号：

- [三处分歧及单素数](../notes/2026-12-07-the-split-ramified-three-class-and-an-unbounded-family-of-impossible-common-cartan-fields.md)，e8afe0629b3236ef635157bcc017be564faf19d7。
- [每个大分歧素数及过三处检查](../notes/2026-12-07-frobenius-at-every-large-ramified-prime-and-common-cartan-fields-passing-the-three-class-test.md)，54dbcbb773b64ce9c572492648a487708d324f03。
- [任意二类秩及同一个八次提升](../notes/2026-12-07-the-specified-unramified-quartic-lift-at-three-with-unbounded-two-class-rank.md)，fff8ac49257a4a7db74c9b6b3425fa85c17806b7。
- [三惰的环类域](../notes/2026-12-07-the-inert-three-ring-class-frobenius-and-common-cartan-fields-ramified-only-at-seven-modulo-twelve-primes.md)，c3c3cf2432be2df01d3d8f16027cb99dbe724af2。
- [真实野二导子](../notes/2026-12-07-the-wild-dyadic-common-cartan-field-and-an-even-discriminant-exclusion.md)，4091cec6fac70bb299d3f67ef175f33a06ef42f2。

root 完整读各稿、原同商环类域稿和 Lemos 两个定理，重核分歧指数、实际中间域、全部二次差、任意二类秩和各共轭稳定射线集合；height/kummer/global 对相应接口另有交叉复核。没有新增原 $p$ 数值样本。
