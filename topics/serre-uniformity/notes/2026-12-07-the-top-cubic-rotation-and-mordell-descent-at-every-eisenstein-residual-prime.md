# 所有原 Eisenstein 残余素数的最高三次旋转与最小层上的 Mordell 下降

设 $K=\mathbf Q(\sqrt{-3})$ 确为原 $E[p]$ 的 Cartan 二次域。$p>37$、$E/\mathbf Q$ 非 CM，$J=j(E)$ 为任意有理数，$3\mid p+1$。令
$$ a=v_3(p+1),\qquad t=3^{a-1},\qquad T=p^2-1,\qquad h=eT/3^a,\quad e=\pm1,\quad h\equiv1\bmod3. $$
$h$ 是 $p-1$ 的偶倍数且 $h\equiv4\bmod6$。取 $A_1:y^2=x^3+1$ 的 CM 线性角色 $\psi$ 与 R21 同一标记的原角色 $\lambda$，$B/K$ 为 $\ker\psi^{T/t}$ 切出的循环 $t$ 次域（$t=1$ 时 $B=K$）。令 $c$ 为复共轭，$F=B^{\langle c\rangle}$，$\,[F:\mathbf Q]=t,\ B=FK$。在 $B$ 上 $\psi^h,\lambda^h$ 都是反圆分三次角色，按前稿同一 $\mu_3$ 坐标定义
$$ c(\beta_F)=\psi^h|_{G_B},\qquad c(\Gamma_F)=\lambda^h|_{G_B},\qquad D_F=2\beta_F J\pmod {F^{\times3}}. $$
此处 $c(x)=\psi_{x^4}/\psi$ 的函数字母与场的复共轭可由其自变量区分。取 $D_F$ 的任一代表，$C:y^2=x^3+(D_F/2)^2$，$\varphi:C/\langle(0,D_F/2)\rangle\to C$ 为对偶商同源。则
$$ 1\ne\Gamma_F\in\mathrm{Sel}_{\varphi}\big(C/\langle(0,D_F/2)\rangle\ \big/F\big). $$
它在 $B$ 上切出的恰是全部原三幂旋转的最高一个三次步骤。对 $p\equiv5\bmod12$、$J>1728$、既约分母为平方，$\Gamma_F$ 与 $D_F$ 全局独立，故上述普通 Selmer 群的维数至少二，**包括 $9\mid p+1$ 的情形**。没有给 Mordell–Weil 秩下界、密度界或所有原点的排除。

## 一、域与系数

R21 给 $\lambda=\psi c(\gamma)\nu_4$，其中 $\gamma=b^2$ 为同一个有理立方类，$\nu_4$ 阶整除四。$T/t$ 被十二整除，故 $\lambda^{T/t}=\psi^{T/t}$。$B$ 确是原下 $t$ 层。$A_1$ 在 $K$ 的 $p$ 位是未歧二次上好的超奇 CM 曲线，惯性有完整的 $\mathbf F_{p^2}^\times$（R294 对 $\delta=0$ 的基本角色）；所以 $B/K$ 在 $p$ 全歧。其共轭作用为反演，$\operatorname{Gal}(B/\mathbf Q)$ 二面体。$B/K$ 外的最高三层来自真 $\lambda$ 全像，$\lambda^h|_{G_B}$ 准确三阶。

$G_B$ 上上述角色在 $F$ 的非平凡二次自同构下反演；它对 $\mu_3$ 亦反演，Kummer 立方类因而固定。二次限制与核限制给唯一的 $F^\times/F^{\times3}$ 原像。因 $h\equiv4\bmod6$，
$$ [\Gamma_F]=[\beta_F\gamma],\qquad v_p(\gamma)\equiv v_pJ\pmod3. $$
后一式是有理 $b^2$ 的赋值：R294 两个真指数 $1-\delta T/12$、$1-4v_p(b)T/12$ 的四倍同余，择 R21 的同方向；若一侧另乘 $p$，模 $T/12$ 将差 $p-1$。故 $\delta\equiv4v_p(b)$，而 $\delta\equiv-v_pJ$。这个计算对任意 $a$ 都成立。

$t>1$ 时无法把 $\beta_F$ 当作有理立方类：否则 $B(\sqrt[3]{\beta_F})/K$ 将是指数至多 $t$ 的 $B/K$ 与指数三 Kummer 域的合成，但按构造是准确 $3t$ 次循环域。相对于固定的循环三幂塔，将 $\psi^h$（$3\nmid h$）限为三次角色，本稿用的是最小一层。$t=1$ 时 $\beta_F=4p^e$，参数回到 $p^eJ$，见[任意支撑的有理下降](2026-12-07-the-original-cubic-rotation-inside-an-all-support-mordell-isogeny-selmer-group.md)。

## 二、逐处下降

$\ker\varphi=\mu_3$，Kummer 函数为 $y-D_F/2$，所以总含 $D_F$ 线。好约化且余特征不等于三时含全未歧类。见 Bhargava–Elkies–Shnidman [Prop. 18，Remark 19，Prop. 29](https://arxiv.org/pdf/1610.05759#page=9)。在任意地方可先去 $B$ 的相应分量比较，回到 $F$ 只需次数一或二的限制单射。$B/K$ 的任意自同构对 $\psi,\lambda$ 的角色取值和 $\mu_3$ 的系数作用均平凡；它把 $B$ 上一处的计算送到全部共轭处，故以下不只验证一个嵌入。

1. $q\ge5,\ q\ne p$ 在 $K$ 裂且 $v_qJ>0$。有理同 $J$ 模型 $y^2=x^3-3kx-2k,\ k=J/(J-1728)$，与 $y^2=x^3-2k$ 经同一 $(-2k)^{1/6}$ 缩放的好模型和 Galois 下降有相同的特殊纤维。限制到 $B_{w'}$，原两条本征角色之一的 $h$ 次就是 $c(\beta_F\cdot(-2k))$ 或其逆。因 $-2k\sim2J$ 当地成立，故 $\Gamma_F=D_F^{\pm1}$。这是整个当地立方类，包括单位部分。
2. $q\ge5,\ q\ne p$ 惰于 $K$。好 CM 母 $\psi$ 在 $K_q$ 的 Frobenius 为标量 $-q$（$A_1$ 在 $\mathbf F_q$ 超奇迹零），故 $B/K$ 在此完全分裂且 $\beta_F$ 在各地为立方。若 $3\nmid v_qJ>0$，R21 的有理 $\gamma$ 限于 $\mathbf Q_q$，其类总在 $J$ 线上，因为有理单位皆为立方而 $J$ 有非三倍赋值。再拉回 $F_w$ 得 $\Gamma_F\in\langle D_F\rangle$。即使 $F_w=\mathbf Q_{q^2}$，所用的仍是原有理类的取值，而非声称二次剩余域单位全是立方。所有 $q\ge5,\ q\ne p$ 的非极点中，若 $3\mid v_qJ$，原惯性无三部且 $\beta_F$ 未歧，$D_F$ 可重缩为单位，故也可直接用好约化局部条件（$B/K$ 在 $2,3,p$ 外未歧）。极点无论裂惰，$G_K$ 上原 Tate 模的上三角与非分裂 Cartan 相交只得标量；$h$ 杀标量，所以 $\Gamma_F=1$。
3. 在二，$\psi c(2)$ 是好 $E_{16}$ 的实际角色，其平方 Frobenius 标量 $-2$。$T/t$ 杀标量及三次扭，所以 $B/K$ 在二完全分裂。在所有局部分量 $\beta_F$ 由有理类 $4$ 拉回（$\psi^h=c(2)^{-1}$），$D_F\sim J$ 因 $2\cdot4$ 为立方。$3\nmid v_2J$ 时 $\Gamma_F=\beta_F\gamma$ 来自原有理二进类而 $J$ 生成它们全部。$3\mid v_2J$ 时三分拆域 $K_2(\sqrt[3]J)=K_2$ 排真三惯性，或极点由 Tate 论证。$\Gamma_F$ 是有理类拉回且未歧，故于二平凡。
4. 在三，$A_1[2]$ 在 $K$ 全有理排除了三阶惯性，其余惯性被 $h$ 杀。$\psi^{T/t}$ 在 $K_3$ 未歧且反圆分，故平凡；$B/K$ 在三完全分裂。同一理由 $\beta_F$ 在所有三位平凡，所以 $D_F\sim2J$ 且 $\Gamma_F$ 来自有理 $\gamma$。原三惯性若平，$\gamma_3=1$。若有野 $C_3$，R21 的 $\nu_4,\psi$ 的三部均在该惯性平凡，$\gamma$ 在野三部忠实。二挠上它也忠实，共轭号须与原 $K$ 相同，得 $J=1728(1-v^2)$ 于 $\mathbf Q_3$。实际 Cardano 参数给 $\langle\gamma\rangle_3=\langle(1-v)/(1+v)\rangle$：二次域上比较惯性后，未歧反圆分商平凡。令 $u=1-v,u'=1+v$，点 $(-uu',uu'v)\in C_{2uu'}(\mathbf Q_3)$ 的下降值 $-u^2u'$ 给同一直线；详式见[前稿 §三](2026-12-07-the-original-cubic-rotation-inside-an-all-support-mordell-isogeny-selmer-group.md)。拉回 $F$ 的每一三位即得。
5. 在 $p$，$B/K$ 全歧，$p$ 在 $K$ 惰，$B/\mathbf Q$ 在 $p$ 有唯一素位，复共轭是反射，在其剩余域上非平凡。因此 $F_w/\mathbf Q_p$ 全歧 $t$ 次，剩余域 $\mathbf F_p$。有理局部 $\gamma\sim J$ 已在 §一证明；$2$ 是有理 $p$ 进立方，故 $\Gamma_F=\beta_F\gamma\sim D_F$。实复位无三障碍。

对正 $p\equiv5\bmod12$、$J>1728$、平方分母的原支，R2036 A §4 的无窗口局部部分给原三惯性无三、$[2J]_3=[2]$ 或 $[4]$。$B$ 在 $K_3$ 全裂，$F$ 的三位至多二次，不会使有理非立方变成立方；因此 $D_F$ 至少在一个三位非平凡而 $\Gamma_F$ 皆平，两个全局类独立。

## 三、和原旋转 MW 结果的对象差别

R46 是固定 R19 三族的指定普通/射线类群商嵌入 $B_{cZ^e}\to D_{cZ^e}$；源二次域与参数先固定，且其 $F\ne\mathbf Q(\sqrt{-3})$。R2026 是 $p\equiv1\bmod12$、原九标记同 Cartan 商、$k_2\ne K$ 下固定 $\mathrm{Jac}\,X_{\rm ns}(9)$ 在 $K\mathbf Q(E[2])$ 的某些 $\ell\ge5$ 的旋转 MW 向量下降。R2020、R2029–30 的真六层 MW 向量位于 $J^{-2}$ 的三扭及其旋转特征成分。本稿给的是上述 $F$、$D_F$ 和该最高三次域的**指定 Kummer 类**，没有从其已知 MW 向量假设这个类属于更小曲线的有理点像。对 $t=1$ 的平方 Mordell 目标，Koymans–Smith [Proposition 1.3](https://arxiv.org/html/2405.09311v1#S1.SS1.Thmprop1) 表明该对偶方向在通常的全体正整立方扭中常有大维数；仅有维数至少二不能直接解释为稀疏结果。