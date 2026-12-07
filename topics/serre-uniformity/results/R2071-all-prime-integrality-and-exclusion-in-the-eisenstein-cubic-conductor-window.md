# R2071：Eisenstein 原三次导子四分之三窗的全素数、全分母排除

日期：2026-12-07（台北）。会话：Astra-serre-272e3495-20261206。

设 $E/\mathbf Q$ 非 CM，$p>37$ 是同一原曲线的异常素数，真实 Cartan 二次商为 $K=M=\mathbf Q(\sqrt{-3})$，$J=j(E)\in\mathbf Q$。取以下一个实际非平角色：裸三次角 $M(\sqrt[3]J)/M$，或原旋转三角与裸三角在固定取向下的相对三次角。要求该角在三处平凡，以 $f$ 记其真实去 $3p$ 环类导子。

**定理。** 对每个固定 $\epsilon>0$，有绝对阈值 $P_\epsilon$，使
\[
       f\le p^{3/4-\epsilon},\quad p>P_\epsilon
       \quad\Longrightarrow\quad\text{这样的原异常点不存在}.      \tag{A}
\]
这里涵盖所有原有理分母和所有允许的原 $p$。$K=M$ 自然使 $p\equiv2\pmod3$，不再限制 $p\bmod4$ 或 $p\bmod8$，不假定 $p-1$ 的某个素因子够大，也不把密度一素数代替全部素数。平凡相对角与有理立方分别按 R2054、R2055 已有全分支结果剔除；本证保留非平角前提。

证明先在一枚假设存在的原分母素数 $q$ 上取得矛盾，给 $J\in\mathbf Z$，再以 R2070 的同一原角高度上界对比 R2061 的 $p^2$ 下界。本条新增的是单个 $p$ 的整性与原点排除，而非第二异常素数、最高深度或分母下界。

## 两个需要保持的同一性

**有向图。** 高处 Cartan 定向在原 $M$ 上；去掉同时反射后，真实点仍定义在原三次域 $H/M$，而不是无界的额外域。低处 deck $u$ 与 $\sigma\in\operatorname{Gal}(H/M)$ 在该点上的作用一致。$M$ 上同态将 $(1-u)(P-c)$ 送入同一 $A_g(H)$ 的非平三次部分；秩零只用于此部分，不要求 $A_g(M)$ 的全部秩为零。原有向图同时保留两种 $\alpha(-1)$，故可消去全部好主系列的首槽。

**有限处。** 对全部这些主系列，使用同一 $q$ 位点、同一 Tate 尖标架、同一三频与同一个有限函数
\[
 F(v)=\sum_{x^2=d+v}\kappa([x+\tau])\,\zeta_p^{a x},\qquad
 d=\tau^2\text{ 非平方},\quad a\ne0 .
\]
裸角的 $\kappa=1$；相对角为固定三次物理角。$q>p+1$，局部有限群阶及规范 Gauss 因子均为 $q$ 单位。在剩余域中每个实际秩零系统的 $a_1=1$ 给其 Mellin 首槽为零，不对 Tate 参数施以不保持该位点的自同构。

R2070 的真实整轴表示数及同一群代数元 Plancherel 对全部奇偶角色给
\[
 s=|\operatorname{supp}\widehat F|
        \ll p^{o(1)}(1+f^2/p).                                  \tag{B}
\]
另一方面，任取非平方 $\lambda$，令 $T(u)=1+\lambda u$、
$U=\{u:\eta(u)=\eta(T(u))=1\}$，有 $4|U|=p-2+\eta(-1)$。两矩阵
\[
 A_{uv}=F(-du/v),\qquad B_{uv}=F(-dT(u)/T(v))
\]
各由 $s$ 个秩一 Mellin 外积组成。若 $u\ne v$，两纤维的平方根参数之比为非平方，故恰一纤维为空；若 $u=v$，两者均等于非零的 $F(-d)=\kappa([\tau])$。于是
\[
 A\circ B=F(-d)^2 I,\qquad
       s^2\ge |U|=\frac{p-2+\eta(-1)}4.                           \tag{C}
\]
这是同一剩余域中的矩阵秩，不依赖复数范数正性。$f\le p^{3/4-\epsilon}$ 时 (B) 为 $o(\sqrt p)$，与 (C) 矛盾。

## 完整证明

以下全文含有向模图的算术下降、真实相对秩零、原尖整性与全素数仿射矩阵证明。其第三节的互逆纤维是 $p\equiv3\pmod4$ 的中间证明，第四节去掉该限制。冻结源 f5d94db2bcbdd23461bc0baad4031de917063c95，blob ed4f3f38eaaa391d80c31701e6dc18e7b78813f2；root 已全文核，并独算 (C) 的两纤维、角色约化及矩阵秩。height、kummer、global 分别核过有向图及有限谱接口。原文链接见[研究稿](../notes/2026-12-07-the-oriented-cartan-mark-and-reciprocal-square-fibres-at-a-single-prime.md)。

### 原对象与整性定理

设 $E/\mathbf Q$ 非 CM，$p>37$ 为原非裂 Cartan 正规化子异常素数，$J=j(E)$，原 Cartan 二次域 $K=M=\mathbf Q(\sqrt{-3})$，故 $p$ 在 $M$ 惰，即 $p\equiv2\bmod3$。取以下一项实际非平三次角色 $\theta$：裸角色来自 $H=M(\sqrt[3]J)$；相对角色是 R2057 中原旋转三角和裸三角的一个固定有向商，$H/M$ 为它切出的扩张。假设 $\theta_3=1$，令 $f$ 为去 $3p$ 的实际环类导子。对每个固定 $\epsilon>0$，对所有充分大 $p$ 有
$$
                        f\le p^{3/4-\epsilon}\quad\Longrightarrow\quad J\in\mathbf Z.  \tag{1}
$$
再用原整点的高度下界和同一角的近线性导子窗，(1) 中的原例全被排除。这项整性对单个 $p$ 成立，不要求 $p-1$ 有某一尺寸的素因子，也不要求 $p$ 属于密度一的素数集。$f\le p^{1/2-\epsilon}$ 的原整性已经在 R2057。$\theta$ 平凡的相对分支及 $K=M$ 的有理立方分支分别见 R2054、R2055，本证明不使用平凡 $\theta$ 的相对秩零。全文中 $q$ 表任一假设的实际分母素数。第三节保留 $p\equiv3\bmod4$ 的直接证明；第四节统一证明所有原惰素，包含 $p\equiv5,17\bmod24$，对非平三次角 $\kappa$ 同样成立。所用近线性高度定理已正式登记为 R2070（提交 23dfb98b）。

## 一、只数完全消失的真实环面周期

在[原 Hecke 环类整轴及其有限群 Plancherel 证明](../notes/2026-12-07-the-second-moment-of-the-toric-gram-matrix-and-the-two-thirds-cubic-conductor-window.md)第七、八节，取未作 Hecke 放大的母列 $w_f^\alpha$。即令两列导子均为 $f$，取 $r=s=1$。若 $f\le p^{1/2-\epsilon'}$ 可直接用 R2057，故为证明 (1) 可假设 $f>1$，且 $12 f^2<p^2$。真整环类有向单位模中心平凡。同轴项在每个固定奇偶上合并后，对于单位长度归一的母列 $W^\alpha$，贡献一个有绝对正常数下界的 $c_{\rm par}$。若 $\theta_p$ 的单位角非平，反向两线正交。若该角平凡，$\theta$ 在 $\operatorname{Pic}(\mathcal O_f)$ 上非平，至少三分之二的类使 $\theta(b)^2/\theta(b_0)$ 为非实三次根；再乘原三处四次根及 $\alpha(-1)$ 仍给前文的统一下界。

对每种奇偶，平均范围现在取该奇偶的**全部** $\alpha:\mathbf F_p^\times\to\mathbf C^\times$ 且 $\alpha^2\ne1$。该范围有 $\asymp p$ 个元素。异轴的群代数元和局部单位角幂等仍是同一个 $eXe$，Plancherel 不要求所平均的表示属于同一共轭轨。因此前文 (13)、(16) 给
$$
 \#\{\alpha:\alpha^2\ne1,\ w_f^\alpha=0\}
                \ll p^{o(1)}(1+f^2/p).                                \tag{2}
$$
这里将两种奇偶所得的界相加。这个集合按特征零的真实环面周期定义。任一 $w_f^\alpha\ne0$ 的类型均有一个实际权二系统 $g$，其 $H/M$ 的非平有理三次部分在 $A_g(H)$ 中秩零；这是引用文第一、四节及 [R2057](R2057-integrality-windows-for-the-original-cubic-conductor-and-relative-exclusion.md) 的 Waldspurger 及 Nekovář 步。$p$ 在 $M$ 惰，原主系列和三处真实超尖类型不受改变。这里不要求一个 $g$ 同时承载不同的 $\alpha$。

## 二、两种奇偶在同一 $H$ 上及同一分母尖可见

原 $p$ 投影正规化子的 Cartan 定向定义在 $K=M$。在原裸图中用 $X_{\rm ns}(p)$ 替换 $X_{\rm ns}^+(p)$，仍以真实三标记 $t^3=J$ 作纤维积；提升点 $P$ 定义在原 $H$。在相对图中，同样取旋转图群，即低处三循环同高处 Cartan 的三阶商作规定的同号或反号匹配，去掉同时反射。在 $G_H$ 上原两角严格匹配，高处 Cartan 和低处有向三标记的比值给同一个 $H$ 点。取 $\sigma\in\operatorname{Gal}(H/M)$ 为生成元，标定低处 deck $u$ 使 $\sigma P=uP$。$u$ 在 $M$ 上定义，为三阶。所用有向曲线可由全 $3p$ 层作对应商，若几何连通分量须选一个，取含 $P$ 的 $M$ 分量；固定行列式在 $3$ 的值后，$G_M$ 在 $p$ 的 Weil 行列式仍满。其 Galois 描述不要求 $\sigma$ 改变 $p$ 定向。

取 $M$ 上、在 $u$ 下不变的尖因子 $D$，例如 $j$ 的极因子。则
$$
   (1-u)[\deg(D)P-D]=(1-\sigma)[\deg(D)P-D].
$$
把左边映至上一节任一好系统，得到挠点。同一断言适用于原全层的有序循环线对应给出的所有 $M$ 上同态：一对横截的循环 $3p$ 核给由对偶和复合构成的循环 $(3p)^2$ 同源，继之以 $X_0((3p)^2)$ 的新商。在包括全部 Weil 配对分量的全层上使用这些对应和换标记，取图群迹后给所需表示中的同态。限制至有向分量仍为 $M$ 上同态；因而使用在 $H$ 上的真实三次等型部分。尖差的像亦为挠。原 Tate 分母素数有 $q\equiv\pm1\pmod p$，故 $q>p+1$。这里 $q>f$，故 $H/M$ 在 $q$ 未歧；真实 $p$ 及三标记给 $3p\mid v_q(\operatorname{den}J)$。在这样的实际 Tate 尖，所有这些 $q$ 进积分在 $P$ 与其同约化尖之间为零。可在特征零同态空间张量系数域后取局部类型，不需挠数为 $q$ 单位。

固定该 $q$ 的一个延拓及这个真实尖的一个全标架。与 R2057 的有限处证明完全相同，在三处选正一个首频，$1-u$ 在它上给因子 $1-\zeta_3^{\pm1}$。裸图在 $p$ 取 Cartan 平角，相对图取由这个三处 mark 和原图关系唯一确定的 Cartan 三次角 $\kappa$，二者有相同的物理公式。完整 Cartan 在 $\mathbf P^1(\mathbf F_p)$ 自由传递，所以每个主系列 $\pi_\alpha$ 在此固定 $\kappa$ 上有一条线，**两种** $\alpha(-1)$ 均有。保留取向便无需在两条反射线间再施不变投影。有限群标量分母仅含 $|{\rm GL}_2(\mathbf F_3)|,|{\rm GL}_2(\mathbf F_p)|$ 的素因子，都是 $q$ 单位；从标准 split-fixed 新向量换到 Whittaker 线所用的本原 Gauss 和在 $q\ne p$ 亦是单位。首一规范的 $a_1(g)=1$ 适用于每个好系统。

于是对所有 $w_f^\alpha\ne0$ 的 $\alpha$，在刚才固定的**同一剩余域**都有
$$
  \widehat F(\bar\alpha)=\sum_{v\in\mathbf F_p^\times}\bar\alpha(v)^{-1}F(v)=0,\qquad
  F(v)=\sum_{x^2=d+v}\kappa([x+\tau])\,\zeta_p^{a x}.                \tag{3}
$$
记号 $\bar\alpha$ 是固定嵌入经模 $q$ 约化；$d=\tau^2$ 是非平方，$a\in\mathbf F_p^\times$ 固定。某个统一的取逆及常数根单位不影响结论。式 (3) 用 $a_1=1$：若首槽为 $q$ 单位，真实尖参数的正赋值使该项严格领先积分余项（$q>p+1$，$v_q(n)$ 的损失按 R2057 计），与零积分矛盾。没有对 $\zeta_p$ 作不保持该 $q$ 位点的自同构。$q>p+1$ 保证特征约化把 $\mathbf F_p^\times$ 的全部复乘法角色一一送至剩余代数闭包内的全部乘法角色。由 (2) 与至多两个删去的低阶角色，
$$
              |\operatorname{supp}\widehat F|
                   \ll p^{o(1)}(1+f^2/p).                            \tag{4}
$$

## 三、$p\equiv3\bmod4$ 的互逆二纤维

本节暂设 $p\equiv3\bmod4$。在乘法群的平方子群 $C_0=(\mathbf F_p^\times)^2$ 上定义 $A(z)=F(-dz)$。当 $z\ne1$ 时，$d(1-z)$ 与 $d(1-z^{-1})$ 都非零，二者的比为 $-z$。因为 $p\equiv3\bmod4$ 且 $z$ 是平方，此比非平方，故两个求和纤维中恰有一个是空的。在 $z=1$ 两者各只含 $x=0$，给 $A(1)=\kappa([\tau])\ne0$。从而在同一剩余域严格有
$$
                       A(z)A(z^{-1})=A(1)^2\,\mathbf1_{z=1}.          \tag{5}
$$
不需要知道非空的双点纤维在模 $q$ 是否抵消。右边在 $C_0$ 的每一个乘法角色都有非零 Fourier 系数。左边的 Fourier 支撑包含在 $\operatorname{supp}\widehat A\cdot(\operatorname{supp}\widehat A)^{-1}$，因为 $q\nmid |C_0|$。乘 $-d$ 只改变 Fourier 系数的相位，限制至子群只会合并角色，由此
$$
          |\operatorname{supp}\widehat F|
                   \ \ge\ |\operatorname{supp}\widehat A|
                   \ \ge\ \sqrt{|C_0|}
                   \ =\ \sqrt{(p-1)/2}.                               \tag{6}
$$
当 $f\le p^{3/4-\epsilon}$，(4) 与 (6) 对充分大 $p$ 不相容。这已排除 $p\equiv3\bmod4$ 时的实际分母。以下换一个仿射标架，去掉这项同余限制。


## 四、两个仿射标架给全部 $p$ 的原点排除

仍在第二节固定的同一 $q$ 剩余代数闭包中。写 $\eta$ 为 $\mathbf F_p$ 上的二次角色，$\eta(0)=0$。任取 $\lambda\in\mathbf F_p^\times$ 非平方，令 $T(u)=1+\lambda u$ 及
$$
                   U=\{u\in\mathbf F_p:\eta(u)=\eta(Tu)=1\}.
$$
二次多项式 $u(1+\lambda u)$ 有两个不同根，故其二次角和为 $-\eta(\lambda)=1$。展开 $(1+\eta(u))(1+\eta(Tu))$ 并扣去 $u=0,-1/\lambda$ 两个端点的贡献，得到
$$
                       4|U|=p-2+\eta(-1).
$$
在同一个 $U\times U$ 上取两矩阵
$$
               A_{uv}=F(-du/v),\qquad B_{uv}=F(-d\,T(u)/T(v)).
$$
设 $s=|\operatorname{supp}\widehat F|$。因 $q\nmid p-1$，式 (3) 在剩余代数闭包有 Fourier 反演。对每个活跃的乘法角色，矩阵 $A$ 的相应项是关于 $u$ 和 $v$ 的两个向量的外积。$B$ 也一样，仅将变量换成 $T(u),T(v)$。故两矩阵的秩各至多 $s$。这里 $u,v,T(u),T(v)$ 都非零。

若 $u\ne v$，两个实际纤维给出的平方根参数为
$$
          d(v-u)/v,\qquad d\lambda(v-u)/T(v).
$$
二者之比的二次符号是 $\eta(\lambda v/T(v))=-1$，所以恰有一个纤维为空。这不限制非空双点在剩余域的相位。若 $u=v$，两参数均为零，每个纤维只有 $x=0$，矩阵值同为 $F(-d)=\kappa([\tau])\ne0$。两矩阵的逐项积因此等于 $F(-d)^2 I_{|U|}$。逐项乘两个秩一外积仍为秩一外积，得到
$$
       s^2\ \ge\ \operatorname{rank}(A\circ B)
                  =|U|=\frac{p-2+\eta(-1)}4.                          \tag{7}
$$
这一比较针对一枚已指定的 $q$，只用同一份 $F$ 及同一 $p$ 标记；没有对特征零系数作模 $q$ 后的任意重标记。

对每个固定 $\epsilon>0$，(4) 在 $f\le p^{3/4-\epsilon}$ 时给 $s=o(\sqrt p)$，与 (7) 矛盾。故 $J$ 整。此时 R2061 给 $h(J)\gg p^2$，因 $K=M$ 类数一；R2070 的全素数近线性导子窗给 $h(J)=o(p^2)$。这证明在定理所列两种非平实际三次角色和所有允许的 $p$ 上，都不存在充分大的原异常素数。若 $f$ 介于 $p^{3/4}$ 与 $p$ 之间，(7) 和当前 (2) 尚不能排除单个分母。上述证明没有使用密度估计或新增原素数扫描。


## 完成边界

相对/裸角的 $\theta_3$ 非平分支仍按 R2067 的真实野局部型区分；本证明没有更改该前提。真实导子超出 $p^{3/4-\epsilon}$ 的孤立大分母首层，也没有仅由 (B)、(C) 排除。任意变化原 $K\ne M$ 时，高处有向点未必在同一 $H$ 上，奇主系列的非平部分还可能带原 $K$ 的二次扭，不能直接套本条。其余完整全域量词继续列在 open.md/GAPS.md；总课题未完成。
