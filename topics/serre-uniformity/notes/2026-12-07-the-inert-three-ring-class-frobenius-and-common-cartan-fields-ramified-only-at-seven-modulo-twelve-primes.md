# 三惰时原模三环类域的指定 Frobenius 与仅含 $7\bmod12$ 分歧素数的同商排除

设 $E/\mathbf Q$ 非 CM，$p>37$ 为实际非裂 Cartan 正规化子异常素数，$J=j(E)=t^3$，$t\in\mathbf Q$。写 $K$ 为原模 $p$ 正规化子的二次商，$K_3=\mathbf Q(\sqrt{-3(t^2+12t+144)})$，$k=\mathbf Q(\sqrt{J-1728})$。下述排除适用于 $K=K_3$ 且 $p\equiv1\bmod4$；在 $k=K=K_3$ 时适用于所有 $p>37$。设 $M=\mathbf Q(\sqrt{-3})$，$\varpi=\sqrt{-3}$。

1. 固定素数 $r\equiv1\bmod12$。有一族 $s\equiv7\bmod12$ 的素数，在全体有理素数中自然密度 $1/16$，使 $K\ne\mathbf Q(\sqrt{-rs})$。
2. 固定任意素数 $r\equiv7\bmod12$，再固定一枚不同的 $s\equiv7\bmod12$ 使 $(s/r)=-1$。有一族 $u\equiv7\bmod12$ 的素数，在全体有理素数中自然密度 $1/16$，使 $K\ne\mathbf Q(\sqrt{-rsu})$。整个基本判别式 $-rsu$ 没有 $1\bmod4$ 的分歧素数。
3. 第二项还可预先固定任意 $p>37$，$p\equiv1\bmod4$，令三个分歧素数全部满足原分裂条件 $(-p/l)=1$。具体取 $(r/p)=(s/p)=-1$ 并避免 $r,s=p$，第三个素数再取 $(u/p)=-1$。这时末素数在全体素数中的密度为 $1/32$，$p$ 确实在所构造的 $K$ 中惰。

这些域中三均惰。它们的三环类域中都存在循环四次子扩张，且唯一二次中间域是 $KM$。排除来自原四次域在指定的 $r$ 上的值。可自由改变 $t$ 的分母；结论也不以 $t^2+12t+144$ 的平方类无有理点为前提。

## 三环类域和一个显式四次比较

综合处理 $D$ 平方自由，$D\equiv3\bmod4$，每个 $l\mid D$ 为 $1\bmod3$ 的奇素数，$K=\mathbf Q(\sqrt{-D})$。$-D$ 是基本判别式，三惰。原射影域 $L=\mathbf Q(\mathbf PE[3])$ 在 $K$ 上是循环四次，唯一二次中间域是 $KM$。$p\equiv1\bmod4$ 时有 $L\subset H_3(K)$，见[同商环类域及尖点稿 §1](2026-12-06-the-common-cartan-three-ring-class-field-and-exact-mixed-cusp-orbits.md)。

在 $k=K$ 的分支同样有此包含。确实 $t=12-3m^2$，$m\in\mathbf Z_2$。$m$ 奇时 $J$ 是二单位而有好普通二扭；$v_2(m)=1$ 时 $v_2(t)\ge5$ 而有好模型 $y^2+y=x^3+a x$，其中 $a=(t/16)(1-J/1728)^{-1/3}\in2\mathbf Z_2$。$4\mid m$ 与奇判别式不合，上述各式见[原同商四次域稿的二处计算](2026-12-07-the-split-ramified-three-class-and-an-unbounded-family-of-impossible-common-cartan-fields.md)。于 $q\ge5$（含 $p$），潜好时有限惯性阶整除四，因 $3\mid v_q\Delta_{\min}$。若阶四，自同构 $i^2=-1$ 在二挠上是换位，因模二恒等的矩阵的平方模四恒等。故过到 $k$ 其在模三上的剩余惯性标量。潜乘时 $3\mid v_qJ$ 给射影三挠惯性平凡。这样 $L/K$ 在三外未歧。三上只可能温歧，局部角色杀 $1+3\mathcal O_{K,3}$。它也杀 $\mathbf Q_3^\times$，因为三惰时有理数嵌入 $K_3^{\rm loc}$ 对应于转移到旋转子群；在二面体群里旋转与其反射共轭互逆，反射的平方为一。这给出 $L\subset H_3(K)$。

选 $\alpha\in\mathcal O_M$ 使 $N\alpha=3D$，在每个 $l\mid D$ 上选择一侧且赋值一，在 $(\varpi)$ 也赋值一，并取 $\alpha\equiv1\bmod4$。存在性用 $h_M=1$，以及范数 $3D=1\bmod4$ 与范数核 $\mu_6\subset(\mathcal O_M/4)^\times$。置
$$
 L_0=M(\sqrt\alpha,\sqrt{\bar\alpha}).
$$
$D$ 的分裂素数给两平方类的独立性。交换两根号并改变其中一个符号的共轭为阶四，固定 $\sqrt{-3}\sqrt{3D}=3\sqrt{-D}$；故 $L_0/K$ 为循环四次，中间域也是 $KM$。在二处利用 $\alpha,\bar\alpha\equiv1\bmod4$ 得未歧；在 $l\mid D$ 处绝对分歧指数二，由 $K$ 支付。在三处，$M/\mathbf Q$ 分歧二次，$v_{\varpi}(\alpha)=1$ 再给二次分歧；因 $K/\mathbf Q$ 在三未歧二次，故 $L_0/K$ 在三温全歧四次。其余有限处未歧。与 $L$ 同样的转移给 $L_0\subset H_3(K)$。

在 $r\mid D$ 所选 $\mathfrak r\mid\alpha$ 处，$M_{\mathfrak r}=\mathbf Q_r$，且 $K_{\mathfrak l_r}=\mathbf Q_r(\sqrt{3D})$，因为 $-3$ 在 $\mathbf Q_r$ 是平方。故 $L_0/K$ 在这个素点的 Frobenius 值由单位的 Legendre 符号 $(\bar\alpha/\mathfrak r)$ 给出：正为恒等，负为唯一阶二元。而 $L/K$ 的实际值在 $r=1\bmod4$ 时必须为正、$r=3\bmod4$ 时必须为负。确实 $v_r B(t)$ 奇，$t$ 是 $r$ 单位且 $r\nmid t-12$，原曲线潜好，惯性阶恰四，生成元在 $\mathrm{GL}_2(\mathbf F_3)$ 上有 $i^2=-1$。Frobenius $g$ 满足 $gig^{-1}=i^r$。它的行列式为一；中央化子中行列式一的部分恰为 $\langle i\rangle$。若反交换，则射影分解群达到 $D_8\cap\mathrm{PSL}_2(\mathbf F_3)=V_4$；若交换则只有射影惯性阶二。此惯性都映满 $K/\mathbf Q$ 的分歧群，得所称两值。

$L$ 与 $L_0$ 的四次特征之比是 $\operatorname{Pic}(\mathbf Z+3\mathcal O_K)$ 的二次特征。若 $D$ 有 $n$ 个不同素因子，普通 $\operatorname{Cl}(K)$ 二秩至多 $n-1$：共轭反演结合 Hilbert 90 使每个二挠类可取共轭不变理想，即由分歧素理想生成，它们全乘积主。三环类群至普通类群的核为
$$
 (\mathcal O_K/3)^\times/(\mathbf Z/3)^\times\simeq C_4
$$
（这里 $D>3$，单位只有 $\pm1$），故其二秩至多 $n$。独立的全部二次特征可取 $n-1$ 个普通属子域 $K(\sqrt{l^*})$，其中 $l^*=(-1)^{(l-1)/2}l$，以及 $KM$。普通属子域的未歧来自 $l^*=1\bmod4$、在 $l$ 处 $K$ 已分歧以及其余奇素处的单位平方根；唯一的平方类关系为 $\prod_{l\mid D}l^*=-D$。$KM$ 在三歧，且已在 $L_0$ 中。因而当 $(-3/r)=1$ 且 $(l^*/r)=1$ 对所有 $l\mid D$、$l\ne r$ 成立时，全部二次特征在 $\mathfrak l_r$ 为一。此时 $L$ 与 $L_0$ 在 $\mathfrak l_r$ 必须相同。

## 两种射线类的选择

记 $b=\varpi^{-1}\bmod4$，于是 $\bar b=-b$ 且 $b^2=1$。在 $M$ 中，范数为 $7\bmod12$ 素数的两侧素理想，都有唯一归一生成元 $\beta_l\equiv b\bmod4$。因范数核是六个单位，且 $N(b)=3\bmod4$。换另一侧时归一生成元为 $-\bar\beta_l$。

第一项在 $r$ 的一侧取 $\mathfrak r=(\pi_r)$，其中 $\pi_r\equiv1\bmod4$，令 $\alpha=\varpi\pi_r\beta_s$。记 $(\bar\varpi\bar\pi_r/\mathfrak r)=e$。在 $\mathfrak r,\bar{\mathfrak r}$ 两处对 $\beta_s$ 都指定符号 $-e$，使 $(s/r)=1$ 而 $(\bar\alpha/\mathfrak r)=-1$。此时 $(-s/r)=1$ 且 $(-3/r)=1$；上节所列全部二次特征都在 $\mathfrak l_r$ 平凡。与 $r\equiv1\bmod4$ 的真实正值相反。

第二项在 $r$ 处选 $\mathfrak r=(\beta_r)$，任意取 $s$ 的归一侧。令 $\alpha=\varpi\beta_r\beta_s\beta_u$；因 $b^2=1$，它仍为 $1\bmod4$。取 $e=(\bar\varpi\bar\beta_r\bar\beta_s/\mathfrak r)$，规定
$$
  (\beta_u/\mathfrak r)=-e,\qquad (\beta_u/\bar{\mathfrak r})=e .
$$
由此 $(u/r)=-1$，$(\bar\alpha/\mathfrak r)=+1$。此处 $r\equiv3\bmod4$，因而 $(-s/r)=(-u/r)=1$；同样没有二次角色能改变在 $\mathfrak l_r$ 的值。与此处真实负值相反。所有 $r,s,u$ 均为 $3\bmod4$。

两项的末素数条件对共轭稳定。在第一项因 $(-1/r)=1$，两处同号在 $\beta\mapsto-\bar\beta$ 下不变；第二项因 $(-1/r)=-1$，两处反号反而保持指定的有序符号。模 $4r$ 射线类群在 $M$ 上的阶是 $2(r-1)^2$。固定模四为 $b$ 的代表后无剩余单位可除，在 $r$ 的两处指定 Legendre 值各留一半，故有 $(r-1)^2/4$ 个类。该共轭稳定集在次数 $4(r-1)^2$ 的有理 Galois 射线类域中由 Chebotarev 给出密度 $1/16$。这些素数自动分裂于 $M$ 而范数模四为三，故正是 $7\bmod12$ 的素数。

第三项先用互素模数的 CRT 及 Dirichlet 选 $r,s$。对末素数把射线模中再添 $p$；在独立的 $(\mathcal O_M/p)^\times$ 因子上，模 $p$ 的范数满到 $\mathbf F_p^\times$（两拷贝的乘积或未歧二次有限域的范数），故指定 $(u/p)=-1$ 恰再减半。$p\equiv1\bmod4$ 与三个 $l\equiv3\bmod4$ 给 $(-p/l)=-(l/p)=1$，且 $(-rsu/p)=-1$。这是对 [R15 的每个奇分歧素数条件](../results/R15-ramification-splitting-and-cube-numerator.md)的同时检验。

最后，显式写 $\alpha=A+B_1\sqrt{-3}$，则 $A^2+3B_1^2=3D$ 且 $B_1\ne0$。原平方类的有理锥曲线 $(t+6)^2+108=3D\,v^2$ 有点 $(t+6,v)=(6A/B_1,6/B_1)$，从而有无穷多个有理参数。它不能单独排除构造的 $K$。