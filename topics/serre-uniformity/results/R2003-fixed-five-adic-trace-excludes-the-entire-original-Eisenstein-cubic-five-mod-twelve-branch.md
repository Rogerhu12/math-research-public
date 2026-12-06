# R2003：固定五处的真实迹排除原 Eisenstein 立方的整个五模十二支

日期：2026-12-06。会话：Astra-serre-272e3495-20261206。

## 1. 全部原点上的结论

设 $E/\mathbf Q$ 非 CM，$p>37$ 是原异常素数，原非裂 Cartan 正规化子的二次商域为
\[
 K_0=\mathbf Q(\sqrt{-3}).
\]
若原 $J=j(E)$ 为有理立方，则
\[
                         \boxed{p\equiv11\pmod{12}}.
\]
即 $p\equiv5\bmod12$ 的整个原支为空。这包括 $v_p(J)>0$、任意原分母、正负 $J$ 及全部原二挠符号域。原 $p$ 在 $K_0$ 惰，故本来已有 $p\equiv2\bmod3$；只需排除五模十二。

[R2001](R2001-two-CM-mark-pairs-force-the-original-nonzero-cubic-prime-to-23-mod-24.md) 的 Gaussian 零圈已经排除五模十二的非零剩余 $J$。本条新增整个 $\bar J=0$ 支，并给一份不需要原 $p$ 剩余标记的独立证明。合用 R2001：
\[
\begin{array}{ll}
v_p(J)=0 &: p\equiv23\bmod24,\\
v_p(J)>0 &: p\equiv11\bmod12.
\end{array}
\]
仍未排除这两行的全部原点。

## 2. 有理立方给出的真实模三分拆

反设 $p\equiv5\bmod12$，写 $J=t^3$。非 CM 保证 $t\ne0,12$。取原曲线的一条有理短方程
\[
 E:y^2=x^3+ax+b,\quad
 \Delta=-16(4a^3+27b^2),\quad c_4=-48a,\quad \gamma=c_4/t.
\]
由 $j=c_4^3/\Delta$，有 $\gamma^3=\Delta$。四条模三循环子群的横坐标是
\[
 X^4+2aX^2+4bX-a^2/3
\]
的四个互异根。对一个二加二分拆，令 $y=(x_i+x_j)^2$；互补两块之和互为相反数，故给同一 $y$。三种分拆满足
\[
 y^3+4ay^2+\frac{16a^2}{3}y-16b^2=0,\qquad
 (y+4a/3)^3=-\Delta/27.
\]
唯一有理根是
\[
 y_0=(-4a-\gamma)/3=\gamma(t-12)/36\ne0.
\]
因此真实模三射影像含于保持这一分拆的 $D_8\subset S_4=\operatorname{PGL}_2(\mathbf F_3)$。

这里必须排除真子群。Lemos 的原 Theorem 1.3 说明：非 CM 有理曲线若有非平凡有理循环同源，则所有 $p>37$ 的表示满。其 Theorem 1.4 说明：若在任一素数 $q$ 的像含于分裂 Cartan 正规化子，同一结论成立，特别包含 $q=3$。所以我们的四条三线不能有一个固定点，也不能保持一对不同的线：前者给有理三同源，后者在这对线作坐标后给 split Cartan normalizer。四点作用因此传递。

$D_8$ 中真传递子群若阶四，则作用正则；但真正的复共轭模三有特征值 $1,-1$，固定两条线并交换另两条。故真实项目像恰为 $D_8$。这一步同时排除可能含复共轭的非传递 $V_4$，没有仅凭行列式满就断言 $D_8$ 满。[Lemos, *Some cases of Serre’s uniformity problem*, Theorems 1.3、1.4](https://link.springer.com/article/10.1007/s00209-018-2189-8)

## 3. 两个二次号的完整公式

令
\[
 B(t)=t^2+12t+144=(t-12\zeta_3)(t-12\zeta_3^2)=(t+6)^2+108>0.
\]
在四边形的 $D_8$ 中，射影非裂 Cartan 是阶四旋转群；其商号等于四顶点的置换号乘两个对顶块的交换号。前一号是模三行列式，因为 $\operatorname{PSL}_2(\mathbf F_3)=A_4$，对应域 $K_0$。后一号的平方类是 $y_0$，对应两块根和的符号。

$\gamma$ 与 $\Delta$ 同平方类，而
\[
 J-1728=c_6^2/\Delta=(t-12)B(t)
\]
给 $[\Delta]=[(t-12)B(t)]$。所以 $[y_0]=[B(t)]$，真实模三非裂 Cartan 商域为
\[
                       K_3=\mathbf Q(\sqrt{-3B(t)}).
\]
满 $D_8$ 的块交换号非平凡，故 $B(t)$ 不是有理平方。本段是 [R1320 §1](R1320-original-three-Cartan-quotient-and-entangled-discriminant.md) 的通用群论；其后用于另一素数进程的分歧及 Minkowski 论证没有被移用。

## 4. 原分母平方类把 K₃ 固定为 Q(i)

记 $\delta_2$ 为原二挠置换号，$\varepsilon_0=\chi_{-3}$。原 $p\equiv1\bmod4$，所以 [R1927](R1927-original-denominator-squareclass-law-and-integral-entanglement.md) 对同一曲线、同一既约分母给
\[
 \varepsilon_0\delta_2=\chi_{er},
 \qquad e=-\operatorname{sgn}(J-1728),
\]
其中 $r$ 为原分母的正平方自由核。若原分母写成 $B_0^p$，$r$ 就是 $B_0$ 的平方自由核；$p$ 奇使二者平方类相同。

取任一 $q\ge5$。若 $v_q(t)<0$，则
\[
 v_q(B(t))=2v_q(t)
\]
为偶。若 $t$ 在 $q$ 整而 $v_q(B(t))$ 奇，便有 $q\nmid t-12$，因为 $B(12)=432$。此时 $q\nmid r$，且
\[
 v_q(J-1728)=v_q((t-12)B(t))
\]
为奇。于是 $\delta_2$ 在 $q$ 分歧，而 $\varepsilon_0$ 和 $\chi_{er}$ 均未歧，矛盾。该论证同样包括 $q=p$。

二在 $K_0$ 惰且未歧，$B(t)$ 是上面显示的真实域范数，故 $v_2(B(t))$ 也为偶。$B(t)>0$ 且非平方，其平方类因此只能是三：
\[
                         B(t)=3w^2,\quad w\in\mathbf Q^\times,
                         \qquad K_3=\mathbf Q(i).
\]
这个结论没有限制 $v_p(t)$。

## 5. 同一个五处 Frobenius 的两个迹

五在原 $K_0$ 惰，却在 $K_3=\mathbf Q(i)$ 分裂。取任一 $\mathbf Q_5$ 的算术 Frobenius 提升 $g$。原模 $p$ 矩阵在非裂 Cartan 外陪集，故
\[
                   \operatorname{tr}\bar\rho_{E,p}(g)=0.
\]
原模三矩阵则在非裂 Cartan 内，其行列式为 $5\equiv-1\bmod3$，所以
\[
                   \operatorname{tr}\bar\rho_{E,3}(g)\ne0.
\]
确实，将该 Cartan 识为 $\mathbf F_9^\times$。若 $z\ne0$ 的迹为零，则 $z^3=-z$，从而 $z^2=-1$、$N(z)=z^4=1$，不可能有行列式 $-1$。

若 $E$ 在五潜在乘法，其 Tate 表示的同一 Frobenius 半单化迹为 $\pm(1+5)=\pm6$，模三为零，矛盾。所以它在五潜在好约化。

以下把两个剩余迹接到一条实际 $\mathbf F_5$ 曲线，避免只比较不相容的好化模型。五大于三，潜在好惯性是驯循环，其阶
\[
 e_5=12/\gcd(12,v_5(\Delta_{\min})).
\]
由 $J=t^3$ 与 $J=c_4^3/\Delta_{\min}$，有 $3\mid v_5(\Delta_{\min})$，故 $e_5\mid4$。原 $K_0$ 在五未歧，模 $p$ 惯性含于
\[
 C_p\cap\operatorname{SL}_2(\mathbf F_p),
\]
这是阶 $p+1$ 的循环群。$p\equiv1\bmod4$ 使 $4\nmid p+1$。有限惯性阶素于 $p$，降模 $p$ 忠实，因此 $e_5\le2$。它的非平凡作用只能是几何标量 $[-1]$。

取一个 $\mathbf Q_5$ 的二次角色消去这项惯性，所得局部二扭 $E'$ 在 $\mathbf Q_5$ 好约化。这个同一个二扭同时乘模三及模 $p$ 矩阵以标量，故保留上述迹的非零与零。令 $a_5$ 为 $E'/\mathbf F_5$ 的真实整数 Frobenius 迹，则
\[
                          3\nmid a_5,\qquad p\mid a_5,\qquad
                          |a_5|\le2\sqrt5<5.
\]
$p>37$ 强迫 $a_5=0$，与第一项矛盾，证明定理。潜在乘法及潜在好的全部情形已覆盖。一般同剩余域的真实迹剖分见 R1312 与 R1320；此处给出了更直接的单一局部二扭。

## 6. 查重、审核及继续范围

原稿 c00d38f89f3a9338871ad017919203a0a91f7e3f；root 全文核、kummer 独立核了完整的模三/模 $p$ 迹、二扭、分母及正平方类步骤。root 直接读 Lemos 官方原文的 Theorems 1.3、1.4，并逐字核 R1320 §1 和 R1927 的准确适用条件。本条没有数学程序或数值搜索。

R21 的类数一比较保留有限阶差角色；R116 明确排去本原域；R1766 的七个原商域与素数进程不同。R1320 的已登记主定理取 $p\equiv1\bmod3$，但其 §1 的模三分拆证明不使用该假设。本条把这一通用部分与 R1927 的原分母平方类关系组合，固定了第二个 Cartan 商域，再由固定五处完成实际排除。

主问题仍留下原 $K_0$ 与有理立方 $J$ 的十一模十二支、非立方 $J$ 及任意变化的原二次域。没有从这个固定原域的完整进程排除推出全部非 CM 曲线的绝对异常素数界。
