# R1724：原全曲线的首个整 Cartan 退出、精确 Tate 支撑与射影类群商

日期：2026-12-01。会话：serre-uniformity。

**状态：已证明的全曲线必要条件及一个准确的局部—全局接口；主要目标未解决。** 本文从同一条非 CM 椭圆曲线的完整 $p$ 进 Tate 模构造首个偏离非分裂 Cartan 正规化子的实际二维上同调类。没有引入固定 CM 参照曲线，没有把任意矩阵的首位当作 cocycle，也没有借用固定 CM 包的 Selmer 消失。

在 $p$ 处至多二次扭后好超奇异的范围，该类在整个 $G_{\mathbb Q_p}$ 上为零。若 $j$ 为整数，它给出原射影 $p$ 除法域的一个指定二维 $p$ 类群商，因而迫两个不同反射固定域的类数都被 $p$ 整除。非整 $j$ 时仍有精确的射线版本：分歧支撑恰为 Tate 判别式的 $p$ 深度等于首个退出层的位置。特别是 $p\equiv1\pmod {12}$ 时，这个射线结论覆盖全部假想异常的非 CM 曲线，而不要求四个固定 CM 域之一。

## 1. 原对象和结论

设 $E/\mathbb Q$ 非 CM，$p>37$，并且
$$
\operatorname{Im}\bar\rho_{E,p}=N_{\rm ns}(\mathbb F_p).
\tag{1724.1}
$$
这是 R1 中一般异常素数的原剩余像。记 $\rho=\rho_{E,p^\infty}$。令 $K$ 为正规化子商二次域，$M$ 为 $\bar\rho$ 的**射影**除法域。R5 给出 $K$ 虚二次、$p$ 在 $K$ 中惰性且不分歧。于是
$$
\Delta=\operatorname{Gal}(M/\mathbb Q)
 =C_{p+1}\rtimes\langle s\rangle,\qquad srs=r^{-1}.
\tag{1724.2}
$$
这里只用原射影域 $M$，不以完整线性除法域替代它。

把 $\mathbb F_p^2$ 识别为 $\mathbb F_{p^2}$。在 $\operatorname{ad}^0(\bar\rho)$ 中定义
$$
W=\{\,x\longmapsto b x^p:b\in\mathbb F_{p^2}\,\}.
\tag{1724.3}
$$
Cartan 的 $a$ 对 $b$ 的作用为 $b\mapsto a^{1-p}b$，反射作用为 $b\mapsto b^p$。故 $W$ 是 $\Delta$ 的忠实、绝对不可约二维 $\mathbb F_p$ 模。特别地，$W$ 不是商域的二次符号角色。对每个反射 $s$，
$$
\dim_{\mathbb F_p}W^s=1,\qquad W^\Delta=0.
\tag{1724.4}
$$

固定一个标准未分歧二次整 Cartan 及其正规化子 $N_\infty\subset\operatorname{GL}_2(\mathbb Z_p)$，令 $N_n$ 为其模 $p^n$ 像。定义
$$
n=n(E,p)=
\max\{a\ge1:\rho\bmod p^a
       \text{ 经整共轭后包含于 }N_a\}.
\tag{1724.5}
$$
第 2 节证明这个最大值有限。

对每个潜在乘法素数 $q\ne p$，置
$$
m_q=-v_q(j(E))>0,\qquad
S_n=\{q\ne p:v_q(j(E))<0,\ v_p(m_q)=n\}.
\tag{1724.6}
$$

**定理。**

1. 对任取一个实现 (1724.5) 的整共轭，存在由该实际表示构造的
   $$
   0\ne[c]\in H^1(\mathbb Q,W).
   \tag{1724.7}
   $$
   在 $q\ne p$ 的潜在好约化处，其惯性限制为零。在潜在乘法处必有 $v_p(m_q)\ge n$，且其惯性限制非零当且仅当 $q\in S_n$。

2. 若 $E/\mathbb Q_p$ 至多经二次扭曲即有好超奇异约化，则
   $$
   [c]|_{G_{\mathbb Q_p}}=0.
   \tag{1724.8}
   $$
   令 $\mathfrak m_n$ 为 $M$ 中所有 $S_n$ 上方素理想的平方自由乘积。原类给出实际满射
   $$
   \operatorname{Cl}_{\mathfrak m_n}(M)/p
       \twoheadrightarrow W
   \tag{1724.9}
   $$
   及一个 $\mathbb Q$ 上 Galois 的扩张 $L/M$，满足
   $\operatorname{Gal}(L/M)\simeq W$。$p$ 上方的素数在 $L/M$ 中完全分裂；每个 $\mathfrak Q\mid\mathfrak m_n$ 的惯性像恰有阶 $p$。特别地，这个模数不含为了方便而添加的坏位。

3. 在第 2 项的范围内，若 $S_n=\varnothing$，则
   $$
   \operatorname{Cl}(M)/p\twoheadrightarrow W,\qquad p^2\mid h_M.
   \tag{1724.10}
   $$
   因而 $j(E)\in\mathbb Z$ 时必有 (1724.10)。若 $F_0,F_1$ 是 $\Delta$ 两个反射共轭类各取一个代表所得的固定域，则
   $$
   [F_i:\mathbb Q]=p+1,\qquad
   p\mid h_{F_0},\quad p\mid h_{F_1}.
   \tag{1724.11}
   $$
   这些是两个不同的域；没有宣称它们都全实。

4. 若第 2 项范围内
   $\operatorname{Hom}_{\mathbb F_p[\Delta]}(\operatorname{Cl}(M)/p,W)=0$，
   则至少存在一个潜在乘法素数，而且
   $$
   n(E,p)=\min_{q:\,v_q(j(E))<0}v_p(-v_q(j(E))).
   \tag{1724.12}
   $$
   当 $p\equiv1\pmod {12}$ 时，第 2 项的局部假设由原剩余像自动满足。因此 (1724.9)、(1724.12) 是这个剩余类中对所有非 CM 曲线的结论。其他素数剩余类中的二次好约化分支同样适用。

下面证明全部量词，特别是 (1724.8) 的整对齐和 (1724.9) 的实际域。

## 2. 先取整共轭的最大层，再构造主轴表示

令
$$
\mathcal C_a=
\{B\in\operatorname{GL}_2(\mathbb Z_p):
 B\rho B^{-1}\bmod p^a\subset N_a\}.
$$
这些集合闭且递减，$\mathcal C_1\ne\varnothing$。若全部非空，由
$\operatorname{GL}_2(\mathbb Z_p)$ 的紧性，其交非空，故 $\rho$ 整共轭后完全落在 $N_\infty$。这与非 CM 曲线的 Serre 开像定理矛盾：$N_\infty$ 不包含 $\operatorname{GL}_2(\mathbb Z_p)$ 的开子群。因此 (1724.5) 有有限最大值。

现在固定一个 $B\in\mathcal C_n$，将 $\rho$ 换成这个**同一次**整共轭。在未分歧二次标量扩张
$\mathcal O=\mathbb Z_{p^2}$ 上把标准 Cartan 对角化。按 $\bar\rho(g)$ 是对角轴还是反对角轴，在 $\rho(g)\bmod p^{n+1}$ 中保留相应主轴的两个条目，把另两个条目置零，所得矩阵记为 $d(g)$。

这是实际矩阵的唯一指定截取，不是任取的特征提升。被删掉的条目均属于 $p^n\mathcal O$。两矩阵相乘时，所有对主轴的新增误差都包含两个被删条目，因而属于
$p^{2n}\mathcal O\subset p^{n+1}\mathcal O$。故
$$
d(gh)=d(g)d(h)\pmod {p^{n+1}}.
\tag{1724.13}
$$
置
$$
c(g)=
\overline{\frac{\rho(g)d(g)^{-1}-1}{p^n}}.
\tag{1724.14}
$$
未分歧二次标量的非平凡作用同时交换两轴，所以 (1724.13)–(1724.14) 降回 $\mathbb F_p$。而 (1724.14) 只有反 Cartan 条目，正是 (1724.3) 中的 $W$。由 (1724.13)，
$$
c(gh)=c(g)+\bar\rho(g)c(h)\bar\rho(g)^{-1}.
\tag{1724.15}
$$
它因此是连续的真正 cocycle。

若 $[c]=0$，取其在 $W$ 中的一个 coboundary 原像并整提升，用形如
$1+p^nX$ 的整变基即可消掉全部反轴条目，使 $\rho\bmod p^{n+1}$ 落入同一个 $N_{n+1}$，与 $n$ 的最大性矛盾。这证明 (1724.7)。

$c$ 的具体坐标依赖所选最优整共轭；本定理不要求它是无选择的一个矩阵函数。对任一这样的选择，得到的非零类及后面的实际类群满商都成立。没有在尚未对齐的模 $p^2$ 表示中读取一个孤立非对角条目。

## 3. 好超奇异处的整未分歧二次自扭曲

这里给出不需要虚构 CM 参照的局部证明。

先设 $E/\mathbb Q_p$ 好超奇异。采用 Volkov 的反变晶体约定，$V_pE$ 的 Hodge–Tate 类型为 $(0,1)$，$a_p=0$，其滤过晶体为
$$
D=\mathbb Q_pe_1\oplus\mathbb Q_pe_2,\qquad
\varphi e_1=e_2,\quad \varphi e_2=-pe_1,\qquad
\operatorname{Fil}^1D=\mathbb Q_pe_1.
\tag{1724.16}
$$
这是 Volkov §2.2.1 的 $D_c^*(1;0)$。也可以直接看到唯一性：
$\varphi^2=-p$，$\mathbb Q_p[\varphi]^\times$ 对 $\mathbb Q_p$ 滤过直线传递。未分歧二次扭曲把 $\varphi$ 换成 $-\varphi$；矩阵
$\operatorname{diag}(1,-1)$ 给保持滤过的同构。因此原有理表示本身满足
$$
V_pE\simeq V_pE\otimes\varepsilon_{\rm ur}.
\tag{1724.17}
$$
该等式也在 Volkov §2.2.2 明列；这里 $\varepsilon_{\rm ur}$ 的非平凡 Frobenius 值为 $-1$，没有额外选取 Lubin–Tate 未分歧号。

令 $J$ 是 (1724.17) 的实际交织算子：
$$
\rho(g)J\rho(g)^{-1}=\varepsilon_{\rm ur}(g)J.
\tag{1724.18}
$$
把 $J$ 乘一个 $p$ 的整数幂，使其保持实际 $T_pE$ 且模 $p$ 非零。剩余表示的绝对不可约性使 $\bar J$ 可逆，故 $J$ 整可逆。这也给通常的唯一稳定格论证：两个稳定格先相对缩放至包含且不落在 $p$ 倍中，模 $p$ 的非零像由不可约性为满，继以 Nakayama。

超奇异基本惯性特征给出完整的 $\mathbb F_{p^2}^\times$ 惯性像。由 (1724.18)，$\bar J$ 在这个 Cartan 的中心化子中，并被 Frobenius 反号。故
$\operatorname{Tr}J=0$，且 $\bar J$ 是 $\mathbb F_{p^2}\setminus\mathbb F_p$ 中的非零迹零元。因此
$$
J^2=u\in\mathbb Z_p^\times,\qquad
\bar u\notin(\mathbb F_p^\times)^2,\qquad
\mathbb Z_p[J]\simeq\mathbb Z_{p^2}.
\tag{1724.19}
$$
(1724.18) 于是表明整个实际 $T_pE$ 的表示正规化这个秩二 étale 整代数。它在未分歧二次扩张上是一维 $\mathbb Z_{p^2}$ 模的特征，整个表示是该实际特征的诱导；这只是 (1724.18) 的推论，不另改权或符号。

若 $E$ 至多二次扭后好超奇异，就先对该扭曲作上述证明。二次扭曲只乘标量，故同一个整代数仍被原表示正规化。二次潜好到二次好扭的步骤也可逐型验证：在 $p>3$ 的坏潜好、缺陷为 $2$ 的情形，极小短式为 $I_0^*$，有
$v_p(a)\ge2,\ v_p(b)\ge3,\ v_p(\Delta)=6$；除出 $p^2,p^3$ 后得到好约化短式，原式是其二次扭曲。等价地，在辅助 $\ell\ne p$ 的 Tate 模上消去惯性 $[-1]$，用 Néron–Ogg–Shafarevich 判据。

## 4. 局部整 Cartan 与原全局 Cartan必须在 $1+p^n$ 内对齐

第 3 节所得局部 Cartan 先记为 $C'$；它不能直接与第 2 节的全局标准 Cartan $C$ 相认。

取实际局部惯性元 $\sigma$，使其剩余射影阶大于 $2$。由完整二级惯性可如此选取；二次标量扭曲不改变射影阶。令 $u=\rho(\sigma)$。它属于局部真 Cartan $C'$，而模 $p^n$ 属于全局 $C$，且剩余特征多项式不可约且可分。

在全局整代数 $C$ 中，Hensel 提升给一个具有与 $u$ 相同特征多项式的
$u_0$，并满足 $u_0\equiv u\pmod {p^n}$。两张 étale 秩二代数分别由 $u$、$u_0$ 生成。选取一个向量 $v$ 使 $\bar v,\bar u\bar v$ 为基；不可约性保证任一 $\bar v\ne0$ 都可。以
$(v,uv)$ 与 $(v,u_0v)$ 两个整基比较，得到一个
$$
B_p\equiv1\pmod {p^n}
$$
的整共轭，将整个 $C'$ 送到 $C$。由于 $\rho(G_{\mathbb Q_p})$ 正规化 $C'$，这个共轭将其完整 $p$ 进像送入 $N_\infty(C)$。

所以第 2 节的首个 cocycle 在 $G_{\mathbb Q_p}$ 上是一个 coboundary，这正是 (1724.8)。特别地，在
$G_M\cap G_{\mathbb Q_p}$ 上 $W$ 的作用平凡，故 cocycle 的限制作为函数严格为零。后面使用的是这个严格零结论。

这个论证同时说明，原射影域 $M$ 在 $p$ 的分解群就是整个 $\Delta$：其惯性包含阶 $p+1$ 的完整旋转群，Frobenius 在其上按反演作用。因此 $M$ 中 $p$ 上方只有一个素数，分歧指数 $p+1$、剩余次数 $2$。

## 5. 全部 $q\ne p$ 的精确局部限制

### 5.1 潜在好约化

若 $E$ 在 $q\ne p$ 潜在好约化，实际 $p$ 进惯性像有限，阶整除 $24$，与 $p$ 互素。此处包括 $q=2,3$。第 2 节的 $d$ 和 $c$ 都由实际矩阵得到，故它们在惯性上经过同一个有限 $p'$ 商。记此实际有限像为 $\Gamma_q$。有限群平均给
$H^1(\Gamma_q,W)=0$，所以经过该商的 $c|_{I_q}$ 是 coboundary。因此 $[c]|_{I_q}=0$，并在 $I_q\cap G_M$ 上严格为零。这里不宣称完整惯性群的 $H^1(I_q,W)$ 为零。

### 5.2 潜在乘法约化及真正 Tate 深度

设 $q\ne p$ 且 $v_q(j(E))<0$。二次扭曲后的 Tate 整基给出
$$
\rho|_{I_q}
 =\tau_q
 \left(1+m_q\,t_q\,N_q\right),
\qquad N_q^2=0,\quad \bar N_q\ne0,
\tag{1724.20}
$$
其中 $m_q=v_q(q_{\rm Tate})=-v_q(j(E))$，
$t_q:I_q\to\mathbb Z_p(1)$ 为满的 $p$ 部分温和特征，$\tau_q$ 为二次标量。即使在 $q=2,3$ 二次特征可能野分歧，限制到其核也只有素于 $p$ 的指数，不改变 $t_q$ 的满性。

在全局 Cartan 分解
$\operatorname{ad}^0=\operatorname{diag}_0\oplus W$ 中，
$$
\operatorname{pr}_W(\bar N_q)\ne0.
\tag{1724.21}
$$
否则一个非零 nilpotent 会属于非分裂二次域的迹零线，这是不可能的。

若 $v_p(m_q)<n$，在 (1724.20) 的第一个非零 $p$ 位读取 (1724.21)，便与模 $p^n$ 落入全局 $N_n$ 矛盾。因此
$v_p(m_q)\ge n$。在第 $n$ 位，(1724.14) 的惯性行恰为
$$
c|_{I_q}=
\overline{m_q/p^n}\ \bar t_q\
       \operatorname{pr}_W(\bar N_q).
\tag{1724.22}
$$
这里 Tate 基到全局基的实际变换已含在 $N_q$ 中；不同 compatible roots 只同时改变一个非零单位，不改该行是否为零。

模 $p$ 的惯性在此处是标量，因此射影域 $M$ 在 $q$ 不分歧，$I_q$ 本身已在 $G_M$ 内。(1724.22) 非零当且仅当
$v_p(m_q)=n$。若非零，像是一个 $\mathbb F_p$ 直线，因 $q\ne p$ 只可能是温和分歧，所以导子指数恰为 $1$。Tate 参数的单位部分仍保留在完整局部表示和其未分歧行中；没有从本节推出任意 Frobenius 首位为零。

这证明定理第 1 项的全部非 $p$ 局部断言，并与 R35 的原素数幂 Tate 判据相容。

## 6. 从实际 cocycle 到原射影域的射线类群

因为 $p\nmid|\Delta|=2(p+1)$，有限群平均给
$$
H^1(\Delta,W)=H^2(\Delta,W)=0.
$$
Inflation–restriction 因此给
$$
H^1(\mathbb Q,W)
 \simeq
\operatorname{Hom}_{\Delta}(G_M^{\rm ab}/p,W).
\tag{1724.23}
$$
第 2 节的非零类限制到 $G_M$ 后仍非零；其像是 $W$ 的非零 $\Delta$ 子模，故由不可约性恰为全部 $W$。

其核在 $G_\mathbb Q$ 下正规，切出一个 $\mathbb Q$ 上 Galois 的扩张 $L$，且
$\operatorname{Gal}(L/M)=W$。第 4、5 节分别给出：

- $p$ 上方的整个分解群在 $L/M$ 中平凡；
- 潜在好处不分歧；
- 潜在乘法处仅在 $S_n$ 上分歧，每个上方素理想惯性阶为 $p$、导子指数为 $1$。

由全局类域论，这个**同一实际扩张**经过 (1724.9) 的射线类群。因 $M$ 全虚且 $p$ 奇，不存在额外实位模数。也可把 $p$ 处完全分裂直接写成
$$
\frac{\operatorname{Cl}_{\mathfrak m_n}(M)}
 {p\operatorname{Cl}_{\mathfrak m_n}(M)+
       \langle[\mathfrak p]\rangle}
 \twoheadrightarrow W.
\tag{1724.24}
$$
事实上原唯一 $\mathfrak p\mid p$ 的射线理想类是 $\Delta$ 固定的，而 $W^\Delta=0$，所以它在任一这样的等变商中都为零。

射线正合列还给一个真实的全局单位约束。对每个
$\mathfrak Q\mid\mathfrak m_n$，由同一 $c$ 和同一 Artin 约定定义
$$
\ell_{\mathfrak Q}:
\kappa(\mathfrak Q)^\times/
       \kappa(\mathfrak Q)^{\times p}\longrightarrow W.
$$
它非零，其惯性行就是 (1724.22) 的局部互反版本。则所有
$u\in\mathcal O_M^\times$ 满足
$$
\sum_{\mathfrak Q\mid\mathfrak m_n}
          \ell_{\mathfrak Q}(\bar u)=0.
\tag{1724.25}
$$
这里各行已沿实际 $\Delta$ 运输，不能分别任选非零线或根单位来改造和式。这是可继续消费的全曲线接口，尚未证明 (1724.25) 对所需原单位必失败。

若 $S_n=\varnothing$，(1724.9) 成为普通类群满射 (1724.10)。如果普通类群没有 $W$ 商，$S_n$ 就不可能为空；结合第 5 节所有 $v_p(m_q)\ge n$，得 (1724.12)。

## 7. 两个反射域的整 $p$ 类群

设 $s$ 是任一反射，$F=M^{\langle s\rangle}$，并记 $A_M$、$A_F$ 为普通理想类群的 $p$ 主部。扩张与范数满足
$$
N_{M/F}\circ j=2,\qquad
j\circ N_{M/F}=1+s.
\tag{1724.26}
$$
因为 $2$ 在这些有限 $p$ 群上可逆，
$$
j:A_F\xrightarrow{\sim}A_M^{s}.
\tag{1724.27}
$$
这一论证不要求 $M/F$ 无分歧，也不遗漏 ambiguous units：对任一固定类 $a$，
$j(\tfrac12N a)=a$；反向单射由第一式直接得出。

对 (1724.10) 取 $\langle s\rangle$ 不变量是正合函子，因为 $2$ 可逆。由
$\dim W^s=1$，得到 $A_M^s/p\ne0$，继以 (1724.27) 得 $p\mid h_F$。

由于 $p+1$ 为偶数，$\Delta$ 有两个反射共轭类。相应固定域不共轭，且各自正规闭包都是 $M$，故它们并不同构。若把含原复共轭的共轭类记为第一类，则两个域的 signature 分别为
$$
(2,(p-1)/2),\qquad (0,(p+1)/2).
\tag{1724.28}
$$
第一个仅有两个实嵌入，不能称为全实域。signature 可从复共轭在 $\Delta/\langle s\rangle$ 上的固定点数直接读取：同类时恰有 $2$ 个，异类时为 $0$。这证明 (1724.11)。

## 8. 全曲线范围、旧结果去重与明确下一门

1. 若 $j(E)\in\mathbb Z$，所有有限位都潜在好约化。因此只要 $p$ 处在第 3 节范围内，就无条件得到 (1724.10)–(1724.11)，不要求固定 $K$ 或类数一。

2. $p\equiv1\pmod {12}$ 时，R27 §4 已逐型证明原 $p$ 位至多二次好扭：潜在超奇异特殊纤维不可能有 $j=0,1728$，所以其保原点自同构只剩 $\{\pm1\}$。故本篇的射线定理在此剩余类确实针对所有非 CM 异常曲线。对其中的整 $j$ 分支，还可同时代入 R58 的实际环类域关系
   $$
   H_p=H_KM,\qquad H_K\cap M=K,
   \qquad\operatorname{Pic}(\mathbb Z+p\mathcal O_K)
           \simeq C_{p+1}\times\operatorname{Cl}(K).
   \tag{1724.29}
   $$
   (1724.10) 要求的是这个实际 $M$ 的指定 $W$ 商，不能以 $p\mid h_K$ 或环类群本身的某一因子替代。

3. 对 $p$ 位缺陷为 $3,4,6$ 的一般分支，第 2、5 节的首类和精确 Tate 支撑仍成立，但没有得到 (1724.8)。其 $p$ 局部行必须保留。不能从只在 $e\le2$ 成立的未分歧二次自扭曲外推到全部 potentially crystalline 参数。

4. 本篇没有把 $p^2\mid h_M$ 判为不可能，也没有给变化 $K,M$ 的类群消失。R58/R63 的判别式增长、固定 CM 的 R161 严格 Selmer 零群，以及小辅助素数的 Chebotarev 检测，都不支付这个变化射影域的 $W$ 分量。下一门已经具体化：普通分支是排除
   $\operatorname{Cl}(M)/p\twoheadrightarrow W$；Tate 分支是对 (1724.22)、(1724.25) 的实际局部行作全局单位比较。任何固定 CM 子问题的结论都需另付映射才能进入这些原对象。

## 9. 原始来源和核验

- [R1](R1-exact-remaining-image.md)、[R5](R5-quadratic-self-twist-and-inertness.md)：实际完整剩余像、原商域及惰性。
- [R27 §4](R27-fixed-quotient-field-at-one-mod-twelve.md)、[R35](R35-prime-power-tate-criterion.md)、[R58](R58-ring-class-splitting-and-small-split-primes.md)：二次好扭的逐型入口、真正 Tate 参数及原射影环类域；本文没有改这些原对象。
- J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Invent. Math. **15** (1972), 259–331，[原文](https://www.college-de-france.fr/media/jean-pierre-serre/UPL5874918517843398173_Serre_proprie_te_s_galoisiennes_des_courbes_elliptiques.pdf)。第 2 节只用每条固定非 CM 曲线的开像结论；没有将其常数当成对全部曲线一致。
- M. Volkov, *Les représentations $\ell$-adiques associées aux courbes elliptiques sur $\mathbb Q_p$*, J. Reine Angew. Math. **535** (2001), 65–101；[作者原稿](https://arxiv.org/pdf/math/0007208)，§2.2.1–2、Proposition 2.7。本篇亲读并使用 $D_c^*(1;0)$ 的准确矩阵、二次未分歧自扭曲和 Hodge–Tate 约定。另亲读 [1998 学位论文](https://www.numdam.org/item/BJHTUP11_1998__0534__P0_0.pdf) Appendix B.2.2，印刷页117–118，核实际稳定格与完整二级惯性。第 3 节已把所需整性证明写出。
- S. V. Deo and G. Wiese, *Dihedral Universal Deformations*, Research in Number Theory **6** (2020)；[作者全文](https://arxiv.org/pdf/1805.05438)，Theorem 1.5、Proposition 3.17。其类群—非二面体变形方法提供本篇文献背景。原文的特定 split-ordinary 局部定理没有在这里被当成 inert-supersingular 结论；本篇第 2–6 节对原 $E$、原最大层和原 $p$ 位另作了完整证明。
- 本篇只作纸面推导；没有运行新数学探针。首主轴乘法、局部 $1+p^n$ 对齐、完整 Tate 深度以及两个反射域的范数/扩张论证已由 O2 全文独审及 root 逐式终核；root 另亲读 Volkov §2.2.1–2、论文 Appendix B.2.2、Deo–Wiese Theorem 1.5/Proposition 3.17，并回查 R27 §4、R58 §§1–4 的原范围。
