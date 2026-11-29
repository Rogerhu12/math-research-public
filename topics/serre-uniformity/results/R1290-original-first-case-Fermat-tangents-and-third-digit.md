# R1290：零标量的第二次全局单位下降、原第三位及所有正分母的新固定筛

日期：2026-11-29。**已证明。** 会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

保持 R1285、R1287 的固定 $d,p,H,A$ 和严格辛标记，专取 R1287 的**全局**标量 $c=0$。此时实际 $x_F$、$1-x_F$ 各为 $H$ 中的 $p$ 次幂。Fermat 方程的三个有理 cusp 切线给第二个独立定义的全局标量 $c_1$。它在大多数剩余值处将原有序 $x_F\bmod p^3$ 唯一固定，在 Gaussian 中给二阶 Wieferich 等式。它还在所有正分母处给 R1288 于 $c=0$ 时所失去的固定扩张筛，其中 $c_1=0$ 的情形也有实质限制。这些陈述均无需假定存在小辅助素数。

## 1. 三个线性因子与实际 S3 运输

取唯一 $U,V\in H$ 使 $U^p=x_F,V^p=1-x_F$，唯一性来自 $\mu_p(H)=1$。用 $(A_0,B_0,C_0)=(U,V,-1)$ 表示齐次 Fermat 点；本节下标零的三个字母只是坐标。它们均非零且 $A_0^p+B_0^p+C_0^p=0$。换位使 $(U,V)\mapsto(V,U)$，三循环可取
$$
        \rho:(U,V)\longmapsto(1/V,-U/V).
$$
这是原 anharmonic 作用再取唯一 $p$ 次根，$p$ 奇使负号准确。齐次即是三个坐标作置换、再乘统一标量。三个互补线性因子为
$$
 D_A=B_0+C_0,\quad D_B=A_0+C_0,\quad D_C=A_0+B_0 .
$$
均非零，因为任意两个相消会迫第三个为零。定义
$$
 X'=-D_A/D_C=(1-V)/(U+V),\qquad
 Y'=-D_B/D_C=(1-U)/(U+V).                                  \tag{FD.1}
$$
换位交换 $X',Y'$；直接代入 $\rho$ 得 $(X',Y')\mapsto(1/Y',-X'/Y')$。所以两个乘法类的实际 $S_3$ 标号恰与 R1287 的 $[x_A],[1-x_A]$ 相同。准确的加法式是 $X'+Y'=(2-U-V)/(U+V)$。

对 $H$ 任一有限位，允许在**当地**同乘一标量使三坐标的最小赋值为零；(FD.1) 不受影响。Fermat 方程迫至少两坐标为单位。若剩余特征非 $p$ 且某 $D_C$ 有正赋值，则 $A_0,B_0$ 为单位且约化相反，$C_0$ 的赋值为正。此时
$$
 \frac{A_0^p+B_0^p}{A_0+B_0}\equiv p B_0^{p-1}\ne0
$$
于剩余域，故 $v(D_C)=p v(C_0)$。若 $D_C$ 为单位则赋值本为零，轮换给另两个线性因子。对 $p$ 位，按 $U,V,-1$ 已全部单位；约化 Fermat 等式给 $\bar U+\bar V=1$，故三个线性因子亦全部单位。于是 $[X'],[Y']$ 均为 R1287 §1 的真正全局虚拟 $p$ 单位。该篇已证全部五个 $H$ 都无 $p$ 类，且 CM 标记把标准表示等变同构至 $\mathcal O_H^\times/(\mathcal O_H^\times)^p$。由 (FD.1) 的同一作用，存在唯一 $c_1\in\mathbf F_p$ 使
$$
              [X']=c_1[x_A],\qquad [Y']=c_1[1-x_A].           \tag{FD.2}
$$
它可为零，且在所有上方位及所有排序中是同一个标量。

## 2. 从第二个标量得到原有序第三位

仍取 R1287 的唯一换位 $p$ 位，$k=\mathbf F_{p^2}$、$\sigma$ 为算术 Frobenius，$z=\bar x_F$、$a=\bar U=z^p=1-z$，$b=l(x_A)$。真实 $\sigma U=V$。取任一提升 $U_0$ 使 $\bar U_0=a,\ U_0+\sigma U_0=1$，置
$$
 V_0=\sigma U_0,\qquad u_0=l(U_0),\qquad
 k_0=(U_0^p+V_0^p-1)/p^2\bmod p .                            \tag{FD.3}
$$
因为 $U,\sigma U$ 与 $U_0,V_0$ 分别模 $p$ 相同，两者的 $p$ 次幂分别模 $p^2$ 相同，实际 Fermat 等式保证 $k_0$ 整。此处 $k_0\in\mathbf F_p$。

写 $U=U_0+p t\bmod p^2$，$V=V_0+p t^p\bmod p^2$，$t\in k$。由二项展开与 (FD.1)，
$$
 \operatorname{Tr}_{k/\mathbf F_p}((z/a)t)=-k_0,
 \qquad
 D(t):=t^p+(1+1/z)t=c_1 b-u_0 .                              \tag{FD.4}
$$
首式来自 $a^{p-1}=z/a$ 的 $p^2$ 项。后式的分子变化为 $-t^p$、分母变化为 $t+t^p$，故 $\delta X'/p=-t^p-a(t+t^p)$。R1287 的 $l$ 变化为减去此量的 $p$ 次幂再除 $a^p=z$，正给 $D$。$l(Y')$ 是同一式的共轭，未丢掉一个可另选的自由标量。

$N(1+1/z)-1=2/(az)\ne0$，所以 $D$ 可逆，其逆为
$$
 D^{-1}(w)=(az/2)((1+1/a)w-w^p).
$$
取 $\operatorname{Tr}((z/a)D^{-1}(w))$ 并将 $w^p$ 的系数作 Frobenius，得到 $\operatorname{Tr}(L(a)w)$，其中
$$
 L(a)=\tfrac12\{z^2(1+a)/a-a^2\}
     =\tfrac12(a^{-1}-1-a).
$$
因此所有实际原候选必须满足
$$
 c_1\operatorname{Tr}(L(a)b)=\operatorname{Tr}(L(a)u_0)-k_0,
 \qquad
 x_F\equiv U_0^p+p^2(z/a)D^{-1}(c_1 b-u_0)\pmod {p^3}.       \tag{FD.5}
$$
第二式的 $k$ 系数可任取整提升。若将 $U_0$ 改为另一个同迹提升，$t$ 按实际差商平移；(FD.4) 由同一 $U,V$ 的两条等式逐阶得到，所以 (FD.5) 的 $x_F$ 值不依赖这种选择。具体地，$U_0\mapsto U_0+p e$、$e^p=-e$ 使 $t\mapsto t-e$、$u_0\mapsto u_0+D(e)$、$k_0\mapsto k_0+\operatorname{Tr}((z/a)e)$；两式的右侧常数相容。

若 $\operatorname{Tr}(L(a)b)\ne0$，则 $c_1,t,x_F\bmod p^3$ 都唯一。若此斜率为零而右侧不为零，整盘在 $c=0$ 支上排除；若二者都为零且 $b\ne0$，每个 $c_1$ 各有一个 $t$。对 $b\ne0$，乘 $2az$ 后斜率零的判据是
$$
     z(1-a-a^2)b+a(1-z-z^2)b^p=0,\qquad z=1-a.
$$
其次数至多三，常数项 $b\ne0$，故全体剩余标号中至多三个退化。若 $b=0$，仍有唯一 $t=D^{-1}(-u_0)$，再检 (FD.4) 的迹式；此位不决定 $c_1$。这些是对 (FD.4) 的准确层数，并不把满足条件的剩余类全称为全局点。

对 $j\ne0,1728$ 的超奇异分量，$j(x)$ 在相应 Legendre 点导数为单位，故指定 $x_F\bmod p^3$ 即指定原 $j(F)\bmod p^3$。R1066、R1071、R1288 已用同一 $x_F\bmod p^2$ 读出实际原 Cartan 粗剩余盘；此处在那个盘内再固定一位。包括造成 $c=0$ 的首层 $h(z)=0$，不能只取 (FD.5) 的形式解。

## 3. Gaussian 支的二阶 Wieferich 与真实盘深

此支有 $p\equiv7\bmod12$、$a=z=1/2$。R1288 (GD.2) 在本支的 $c=0$ 下已给 $q_2=(2^{p-1}-1)/p\equiv0\bmod p$ 及 $x_F\equiv1/2\bmod p^2$。令 $Q_2=(2^{p-1}-1)/p^2\bmod p$。取 $U_0=1/2$；则 $u_0=0$、$k_0=-Q_2$、$L(a)=1/4$。故
$$
                           c_1\operatorname{Tr}b=4Q_2.         \tag{FD.6}
$$
若 $\operatorname{Tr}b=0$ 且 $p^3\nmid2^{p-1}-1$，则整个 $c=0$ Gaussian 支排除；这也涵盖 $b=0$。若 $\operatorname{Tr}b\ne0$，(FD.6) 和 (FD.5) 固定唯一 $c_1$ 和原第三位。若 $b\ne0$ 且 $\operatorname{Tr}b=Q_2=0$，每一 $c_1$ 仍只给一个第三位；若 $b=Q_2=0$，$t=0$，此处不决定全局 $c_1$。

具体地在 $x_F=1/2+p^2 t_2\bmod p^3$ 写 $t_2^p=-t_2$。因为 $(1/2)^p=(1/2)(2^{p-1})^{-1}\equiv1/2-p^2Q_2/2\bmod p^3$，(FD.5) 给 $t_2=t-Q_2/2$。R1288 的准确 $j(x)$ 恒等式于是给
$$
     v_p(j(F)-1728)\ge4,\qquad
     (j(F)-1728)/p^4\bmod p=144^2 t_2^2 .                      \tag{FD.7}
$$
若 $t_2=0$ 则 $v_p(j(F)-1728)\ge6$；一般并未排除同一更深盘内的非 CM 有理点。

## 4. 零标量时的全部正分母

取 $M=H\mathbf Q(A[p])$ 及 $L=M(x_A^{1/p},(1-x_A)^{1/p})$ 如 R1288，固定真实 Weil 根 $\zeta$。再取完全固定的扩张
$$
 C=M\big(\zeta_{p^2},p^{1/p},(1-\zeta^i)^{1/p}:1\le i<p\big).
$$
各组根的选择不改扩张。$C/M$ 是初等阿贝尔 $p$ 扩张，其 radical 由 $[\zeta],[p],[1-\zeta^i]$ 生成；不假设这些 cyclotomic 单位独立。$C/\mathbf Q$ 正规，因为有全部共轭及 $\mu_p$。R1271 (TC.5) 或 R1285 的真实 $p$ 处完整 Cartan 惯性给 $H\cap\mathbf Q(A[p])=K$：$H$ 在 $p$ 未分歧，而该惯性在 $\mathbf Q(A[p])$ 的固定域为 $K$。故 $\operatorname{Gal}(M/\mathbf Q(A[p]))=\operatorname{Gal}(H/K)=C_3$。它固定 $C$ 的全部上述 radical 类，而在 $L$ 的二维 CM radical 上无不变量（R1287 的标准型）。所以两个 radical 在 $M^\times/M^{\times p}$ 零交，$L\cap C=M$。所有下面的分母不除 $2dp$；各 CM 单位、$1-\zeta^i$ 及 $p$ 在那些素位全是单位，故这些 Kummer 扩张在该处未分歧。

令 $\ell$ 为任一正分母，即 $\ell\equiv1\bmod p$。$H$ 在 $\ell$ 全分裂，$A[p]$ 的真实 Frobenius 为 $sI$、$s=\pm1$，故 $M$ 的该位伴随剩余度 $f=1$ 或 $2$，$f$ 可逆模 $p$。取该处的真实 cusp，按原六种标号把它移成 $C_0$ 小、$B_0$ 单位，局部同乘标量归一。$A_0/B_0$ 有剩余 $-\xi$，其中 $\xi\in\mu_p(\mathbf F_\ell)$，由 Fermat 方程得出。以下在当地单位模 $p$ 次幂中写乘法为加法；剩余一的主单位皆可开 $p$ 次幂。

* 若 $\xi\ne1$，$D_C$ 也是单位，故 $([X'],[Y'])$ 准确为 $(-[1-\xi],[\xi]-[1-\xi])$，符号 $-1$ 是 $p$ 次幂。
* 若 $\xi=1$，则 $D_C=-C_0^p/(pB_0^{p-1})$ 乘剩余一单位，因 $((A_0^p+B_0^p)/(A_0+B_0))/(pB_0^{p-1})$ 的剩余为一。$D_A/B_0$ 及 $-D_B/B_0$ 的剩余均为一。两比的共同非单位尺度是 $(B_0/C_0)^p$，故两类准确同为 $[p]$。

这些类经固定 Frobenius 的 $p$ 次剩余符号读取。在 $M$ 的剩余度为二时，原 $\mathbf F_\ell$ 的单位类进入 $\mathbf F_{\ell^2}$ 后仅乘可逆的二（$\ell\equiv1\bmod p$），没有损失信息。

若 $c_1\ne0$，在固定 $C$ 的有理 Frobenius 元素后，(FD.2) 因上述两个分支对 $L/M$ 的二维剩余符号至多给 $p$ 个候选向量；三个 cusp 合计至多 $3p$ 个。改变把同一 cusp 移到 $C_0$ 的两种排序只交换 $A_0,B_0$，即 $\xi\mapsto\xi^{-1}$ 并交换两行，已在这 $p$ 种内。由 $L\cap C=M$，延拓固定 Frobenius 至 $LC$ 时全部 $p^2$ 个向量等可能；在对应 $M$ 位取 $f$ 次幂，因 $sI$ 在 $\operatorname{Gal}(L/M)$ 作用平凡，改变向量 $w$ 使读数变为原读数加 $fw$，仍给全体。故对每个给定的真实非零 $c_1$，必要筛在固定 $C$-Frobenius 上的比例至多 $3/p$。若在同一个 $d,p$ 下比较不同曲线，其 $c_1$ 仍须分别由 (FD.2) 决定。

若 $c_1=0$，两类都须为零。$\xi\ne1$ 时两类之差使 $\xi$ 成为 $\mathbf F_\ell$ 中 $p$ 次幂，故 $p^2\mid\ell-1$。$\xi=1$ 时第二分支使 $[p]=0$。所以每个原正分母都满足
$$
     \ell\equiv1\pmod {p^2}\qquad\text{或}\qquad
                 p\in(\mathbf F_\ell^\times)^p.                  \tag{FD.8}
$$
在固定 $M$ 的正分母 Frobenius 片上，这个必要并集的相对密度准确为 $2/p-1/p^2$。理由是 $[\zeta],[p]$ 在 $M$ 中独立：$M/\mathbf Q$ 阶素于 $p$，不能含 $\mu_{p^2}$；在 $p$ 位的正规化赋值 $v(p)$ 为素于 $p$ 的分歧指数，故任何含非零 $[p]$ 系数的组合也不能成为 $p$ 次幂。两维 Kummer 核上 $sI$ 平凡，取 $f$ 次幂仍满，(FD.8) 分别给两条不同的零坐标线。实际满足全部条件的分母还可能更少。上述密度计算只对固定已说明的 Frobenius 片使用 Chebotarev；未从密度推出无分母。

原 $c\ne0$ 的正、负分母由 R1288 处理。本篇在 $c=0$ 时对每个 $c_1$ 都给原正分母约束和原 $p^3$ 位读数，尚未由它们排除所有非 CM 曲线，也没有将正分母的筛自动迁至所有负分母。

来源为 [R1066](R1066-original-p-local-disks-and-bounded-CM-representatives.md)、[R1071](R1071-original-p-local-cuspidal-label-polynomials.md)、[R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md)、[R1285](R1285-original-fixed-Heegner-full-symplectic-two-p-model-and-Tate-norm.md)、[R1287](R1287-original-fixed-Legendre-unit-line-and-first-lift.md) 与 [R1288](R1288-original-fixed-Heegner-Gaussian-disks-and-denominator-Kummer.md)。本文未运行数学程序。
