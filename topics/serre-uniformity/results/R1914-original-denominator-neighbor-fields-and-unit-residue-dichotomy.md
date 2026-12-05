# R1914 — 原单惰分母的相邻环类域与单位剩余二分

日期：2026-12-05。Astra-serre-c19f8e22-20261205；global 推导，root 与 audit_neighbors 独立核查原余循环、类域范数和 $p$ 局部条件。

**状态：以下二分已证。** 对同一个原实际分母，某个单位剩余余维为一时，原定向域是唯一通过原二阶射线类群检验的分支；余维至少二时，所有相邻分支都通过。后者给真实的类域扩张，不给各分支上的椭圆曲线。未证明原曲线的数据必违反此二分。

## 1. 同一原数据及准确命题

沿 [R1906](R1906-original-full-type-anticyclotomic-character-and-denominator-support-test.md)、[R1911](R1911-original-oriented-denominator-inertia-and-upper-unit-residue-test.md) 的同一 $E,p,K$、首射影域 $M=P_1$ 和实际 Cartan 轴，设
$$
 p>37,\qquad h=1,\quad \nu\ge3,\qquad
 t_q=1,\quad q\text{ 在 }K\text{ 惰性},\quad p\parallel q+1.
 \tag{1914.1}
$$
$q$ 是原 $j$ 分母中唯一满足 $t_q<3$ 的素数；允许其余分母的 $t_r\ge3$。再假设
$$
 \operatorname{Cl}(K)_p=0,\qquad
 e_\chi\operatorname{Cl}(M)_p=0 .
 \tag{1914.2}
$$
$\Delta=\operatorname{Gal}(M/K)$ 为阶 $m=(p+1)/\iota_g\ge14$ 的循环群。$e_\chi$ 是 R1911 的忠实剩余角色及其共轭对应的整数幂等元；其系数整环识别为
$$
 O=\mathbf Z_{p^2},\qquad k=O/p .
$$
以下均取同一整数角色对，以此 $O$ 作用读维数，而不重复计入两个系数嵌入。对所用数域 $X$，记
$$
 A_X=e_\chi\operatorname{Cl}(X)_p,\qquad
 U_X=e_\chi(\mathcal O_X^\times\otimes\mathbf Z_p),\qquad
 R_X=e_\chi\operatorname{Cl}_{\prod_{v\mid q}v}(X)_p .
$$

令 $L_p/K$、$L_q/K$ 分别为导子 $p^2$、$q$ 的唯一反圆分 $p$ 次环类扩张，置
$$
 F_0=ML_p,\qquad D=ML_q,\qquad B=F_0D,\qquad
 P=\operatorname{Gal}(B/D),\quad Q=\operatorname{Gal}(B/F_0).
 \tag{1914.3}
$$
由于 (1914.2)，导子 $p^2q$ 的环类群 $p$ 部由本位环类正合列和中国剩余定理给出 $C_p\times C_p$。$p,q$ 均在 $K$ 惰性，各局部反圆分因子的 $p$ 部恰阶 $p$。两条纯轴各自在自己的素数处全分歧，在另一素数处完全分裂：后者的有理生成元在相应反圆分环类群的 Artin 为一。$[M:K]$ 素于 $p$；原反射 Frobenius 又使 $q$ 在 $M/K$ 全裂。

原定向域 $N=\overline K^{\ker\eta}$ 含 $M$，是 $B/M$ 的一个混合 $p$ 次中间域。原 $\eta=u/\bar u\bmod p^2$ 在 $P$、$Q$ 上的主单位坐标均非零，而且属于同一条 $\mathbf F_p$ 反圆分直线。$B/N$ 在 $q$ 完全分裂。上述每一域都在同一代数闭包中，用原 $\eta$ 和原分母标记。

定义
$$
 d=\dim_k\operatorname{coker}
 \left(U_{F_0}\longrightarrow
 e_\chi\bigoplus_{v\mid q} k(v)^\times/k(v)^{\times p}\right).
 \tag{1914.4}
$$
目标是 $k[P]$，其 $k$ 维数为 $p$。则 $1\le d\le p$，并有下表。这里 $F$ 遍历 $B/M$ 的全部 $p$ 个在 $q$ 分歧的 $p$ 次中间域，包含纯 $q$ 域 $D$。

| 余维 | 原 $N$ | 其余 $F\ne N$ |
|---|---|---|
| $d=1$ | $A_N=k,\ R_N=O/p^2$，原 $\eta$ 作用 | $A_F=R_F=k$；$U_F$ 的 $q$ 剩余映射满到 $k$ |
| $d\ge2$ | $A_N=k,\ R_N=O/p^2$ | 全部 $A_F=k,\ R_F=O/p^2$；全部 $U_F$ 的指定 $q$ 剩余为 $p$ 次幂 |

尤其 $d=1$ 时，原 $N$ 是唯一通过该二阶射线条件的分支，其他每个域都有真实普通单位在某个 $q$ 位非剩余 $p$ 次幂。$d\ge2$ 时，仅凭这个条件不能辨认原分支。

## 2. 纯 $p$ 域的整单位与各分支的普通类群

### 2.1 纯 $p$ 域

$F_0/M$ 仅在 $p$ 处全分歧。原 $M$ 的 $p$ 位至多三个；它们的稳定子在局部范数障碍上平凡，因为 $\operatorname{Gal}(F_0/K)=\Delta\times P$ 交换。故所有分歧理想项和局部单位范数障碍的 $e_\chi$ 部都为零。Dirichlet 单位定理给
$$
 U_{F_0}\otimes\mathbf Q_p\simeq\mathbf Q_{p^2}[P],
$$
故这一角色对的单位 Herbrand 商为一。循环歧义类数公式及 $A_M=0$ 给 $A_{F_0}^P=0$，有限 $p$ 群在 $p$ 群作用下若非零就有非零不变量，所以
$$
 A_{F_0}=0. \tag{1914.5}
$$

理想、主理想正合列和 Hilbert 90 还给 $H^1(P,U_{F_0})=0$。具体说，不变主理想模下层主理想映入不变理想模下层理想；该映射的核为下层投降核，而下层类群和全部分歧理想的指定部分均为零。Herbrand 商因此给 $\operatorname{Norm}U_{F_0}=U_M$，并且
$$
 U_{F_0}/(\sigma-1)U_{F_0}\xrightarrow{\ \operatorname{Norm}\ }U_M .
$$
这些广义二面体域没有 $\mu_p$：其最大有理交换商指数至多二，而 $p-1>2$。因此单位槽无 $p$ 挠，$O$ 秩分别为 $p,1$。提升下层生成元，用局部环 $O[P]$ 的 Nakayama 及相等的 $O$ 秩，得到
$$
                         U_{F_0}\simeq O[P].
 \tag{1914.6}
$$

### 2.2 所有在 $q$ 分歧的 $p$ 次域

原首退出 $\kappa_M=c\bmod p$ 限制到任意这样的 $F$ 后均处处未分歧，在 $p$ 处为零。$q$ 处的模 $p$ 驯惯性恰被 $F/M$ 的全分歧次数 $p$ 消去。原有理 Frobenius $g$ 在 $\operatorname{Gal}(F/\mathbf Q)$ 是反射，所以 $g^2\in G_F$。R1911 §4 的真实 Cayley–Hamilton 算式，在 $p\parallel q+1$ 时给
$$
                         \kappa_M(g^2)\ne0 . \tag{1914.7}
$$
这些 $q$ 素理想的 $\Delta$ 轨道映满 $k$。

原 $\kappa_M$ 的主 idèle 互反使 $U_M$ 的 $q$ 剩余均为 $p$ 次幂，因此它们是该全驯 $p$ 次扩张的局部范数。$p$ 处仍没有忠实 $\chi$ 障碍，其他位的单位在未分歧扩张中为范数。Hasse 范数定理和一轨歧义类数公式给
$$
                       \# A_F^{\operatorname{Gal}(F/M)}=p^2 .
$$
因 $A_M=0$，群环范数在 $A_F$ 上为零，$A_F$ 是离散赋值环 $O[\zeta_p]$ 的有限模。不变量阶 $p^2$ 使它为一个循环模 $O[\zeta_p]/(\varpi^s)$，$\varpi=\zeta_p-1$。若 $s>1$，其 socle 包含于 $\varpi A_F$，在任意平凡作用的 $k$ 商中为零。但不变的 $q$ 素类在 (1914.7) 的平凡 $k$ 商中非零，矛盾。因此
$$
                           A_F=k
 \tag{1914.8}
$$
对全部这 $p$ 条分支成立。

### 2.3 合成域的歧义类

$B/F_0$ 仅在 $q$ 分歧，有 $p$ 个 $\Delta$ 正则素位轨道。此处局部范数条件正好是剩余为 $p$ 次幂，故 (1914.4)、Hasse 范数和同一歧义公式给
$$
                         \# A_B^Q=p^{2d}. \tag{1914.9}
$$
$B/N$ 在 $q$ 全裂，原 $\kappa_N$ 的 $q$ Frobenius 非零读数限制到 $B$ 后保留。于是 $Q$ 固定的 $q$ 素类仍映满 $k$，迫 $d\ge1$。

若 $d=1$，由 $A_{F_0}=0$ 再用上一段的离散赋值环 socle 论证，得
$$
              A_B=k,\qquad P\times Q\text{ 在 }A_B\text{ 上平凡}.
 \tag{1914.10}
$$
原 $\kappa_M|_{G_B}$ 给出的同构同时证明第二句。

## 3. 余维一时，原定向域唯一

假设 $d=1$，记 $J=\ker(R_B\to A_B)$。因 $v_p(q^2-1)=1$，射线正合列使 $J$ 为 $k[P]$ 的循环商；$Q$ 是当地驯惯性，在剩余域上平凡。由 (1914.10)，$P,Q$ 在 $R_B/J$ 上也平凡。对 $\tau\in Q,s\in P,x\in R_B$，
$$
 (s-1)(\tau-1)x=(\tau-1)(s-1)x=0,
$$
因为 $(s-1)x\in J$ 且 $Q$ 杀 $J$。故
$$
                         (\tau-1)R_B\subset J^P .
 \tag{1914.11}
$$

原 R1911 §5 的 $\Phi_N:R_N\xrightarrow{\sim}O/p^2$ 限制到 $B$ 给满射
$$
                         \Phi_B:R_B\twoheadrightarrow O/p^2 .
 \tag{1914.12}
$$
满性需要核：其原类域扩张与 $B/N$ 不交，因为 $\Delta$ 在 $B/N$ 上平凡，而 $O/p^2$ 的每个非零 $\Delta$ 商都有非平凡忠实剩余型。基变在 $q$ 全裂，故其模数仍为 $\operatorname{rad}(q)$。并且 $J$ 映满 $pO/p^2$，这是原真实 $q$ 惯性。

$Q$ 的生成元满足 $v_p(\eta(\tau)-1)=1$，故
$$
           \Phi_B((\tau-1)R_B)=pO/p^2 .
$$
因此 $J^P$ 在一个 $P$ 平凡商中非零。写 $k[P]=k[T]/T^p$。循环商 $J=k[T]/T^s$ 若 $s>1$，则 $J^P=T^{s-1}J\subset TJ$，在任何平凡商中必零。故 $J=k$；结合 (1914.10) 得 (1914.12) 是同构，作用正是原 $\eta$。

任取另一个在 $q$ 分歧的 $F$，令 $H_F=\operatorname{Gal}(B/F)$。射线范数
$$
                              R_B\longrightarrow R_F
$$
为满射：$F$ 的指定射线类域与 $B/F$ 的交在 $\Delta$ 型上必零，其合成在 $B$ 上仍至多在 $q$ 驯分歧，所以确属 $B$ 的 $\operatorname{rad}(q)$ 射线类域。若 $F\ne N$，$\eta(H_F)$ 非平凡，故
$$
                (R_B)_{H_F}=(O/p^2)_{H_F}=k.
$$
再由 (1914.8)，必有 $R_F=A_F=k$。射线核为零而剩余目标为一份 $k$，所以 $U_F$ 的剩余映射满。整数幂等的模 $p$ 系数可用真正整群环代表，因此非零像有实际普通单位代表，不只是有理单位向量。

## 4. 余维至少二时，真实余循环可改动全部 $p$ 方向

假设 $d\ge2$。由 (1914.5) 和射线正合列，
$$
                R_{F_0}=k[T]/T^d,\qquad T=\sigma-1 .
$$
取其规范商 $V=k[T]/T^2$，令 $\mathcal L/F_0$ 为对应的真实射线类域。它在 $p$ 完全分裂：$F_0$ 的 $p$ 素位至多三个，素理想的 $\Delta$ 置换模没有忠实 $\chi$ 部，其射线 Artin 在该商为零。

$\mathcal L/K$ 正规，扩张
$$
 1\longrightarrow V\longrightarrow
 \operatorname{Gal}(\mathcal L/K)\longrightarrow\Delta\times P
 \longrightarrow1
$$
分裂。确实以正规 $p'$ 子群 $\Delta$ 用 Hochschild–Serre，
$$
 H^2(\Delta\times P,V)=H^2(P,V^\Delta)=0,
$$
因为 $V^\Delta=0$。固定 $\ell_p:G_K\to P=\mathbf F_p$、$\ell_p(\sigma)=1$。选择分裂截面后得到真全局交叉同态
$$
 z(g)=a(g)+Tb(g),\qquad
 g\text{ 在 }V\text{ 上作用为 }
 \chi_0(g)(1+T\ell_p(g)),
 \quad \chi_0=\eta\bmod p .
$$
令 $c=c_2$ 为原 R1911 的 $O/p^2(\eta)$ 余循环，$\kappa=c\bmod p$。

$a$ 与 $\kappa$ 在 $G_{F_0}$ 都给 $R_{F_0}$ 的非零 $P$ 平凡 $k$ 商，非零性可在原 $q$ 惯性看出。该商唯一至 $k^\times$ 标量，先缩放 $z$ 使二者相同。其差随后从 $G_M$ 经 $P$ 分解，但 $\Delta$ 在 $P$ 平凡而在 $k$ 无不动元，因此在 $G_M$ 已相同。全 $G_K$ 上的差经 $\Delta$ 分解；$H^1(\Delta,k(\chi_0))=0$，可给 $z$ 加一个常量提升的余边，使
$$
 a=\kappa\quad\text{在全 }G_K\text{ 逐元素成立}.
$$
这个余边在 $G_{F_0}$ 为零。于是
$$
 b(gg')=b(g)+\chi_0(g)b(g')
          +\chi_0(g)\ell_p(g)\kappa(g').
 \tag{1914.13}
$$

令 $\alpha$ 遍历 $(\eta(Q)-1)/p$ 所确定的 $\mathbf F_p$ 直线，置
$$
       \eta_\alpha=\eta(1+p\alpha\ell_p),\qquad
       c_\alpha=c+p\alpha b .
 \tag{1914.14}
$$
式中的 $p\,k$ 按 $k\simeq pO/p^2$ 读取，不依赖模 $p$ 数字的提升。直接代入 (1914.13) 得
$$
 c_\alpha(gg')=c_\alpha(g)+\eta_\alpha(g)c_\alpha(g').
 \tag{1914.15}
$$
这里新增的交叉项恰为 $p\alpha\chi_0(g)\ell_p(g)\kappa(g')$，没有遗漏旧 $c$ 的主单位作用。

$\eta_\alpha$ 的 $Q$ 坐标固定为原非零值，$P$ 坐标则遍历同一主单位直线，因此其核域恰遍历全部 $p$ 个在 $q$ 分歧的 $F/M$。在各 $G_F$ 上，$c_\alpha$ 为真同态；其模 $p$ 是 (1914.7) 的满 $\kappa|_{G_F}$，由 $O$ 模 Nakayama 得满到 $O/p^2$。

逐处核其导子与 $p$ 条件：

- 在 $p,q$ 以外，取相容嵌入后 $F_0,N,F$ 在 $M$ 上均未分歧，故 $I_F=I_M\subset G_{F_0}\cap G_N$。原 $c|_{G_N}$ 是 R1911 的射线同态，潜好位的有限 $p'$ 惯性被杀，其余真分母的 $t_r\ge3$ 由准确惯性公式消去；$z|_{G_{F_0}}$ 的射线源也在这些位未分歧。因此 $c_\alpha|_{I_F}=0$。这里不声称未经扩底的 $c|_{I_K}$ 恒为零。
- 在 $q$，其 $p$ 初级像只有驯分歧，故 $\operatorname{rad}(q)$ 模数足够。
- 在 $G_{F_0,v}$、$v\mid p$，$z=0$，因为 $\mathcal L/F_0$ 在 $p$ 全裂，余边调整在此为零。原 $c=0$，因为 $F_0$ 与 $N$ 的 $p$ 完成相同，而原 $\Phi_N$ 在 $p$ 全裂。每个混合 $F$ 与 $F_0$ 在 $p$ 有相同完成，故这些 $c_\alpha$ 的 $p$ 局部值为零。
- 纯 $q$ 域 $F=D$ 的 $p$ 完成等于 $M$ 的完成。此时 $c_\alpha$ 的局部同态只能经 $P=\operatorname{Gal}(B/D)$，且其像包含于 $pO/p^2$。局部分解群的 $\Delta$ 投影指数至多三；它在 $P$ 上共轭平凡，而忠实 $\chi_0$ 在此子群非平凡。全 $G_K$ 余循环在 $\ker\eta_\alpha$ 上的共轭等变性遂迫该像为零。

所以每个 $F$ 都有真实射线满商
$$
                      R_F\twoheadrightarrow O/p^2 ,
 \tag{1914.16}
$$
而且全部 $p$ 位完全分裂。由 (1914.8)，普通类群为 $k$；$q$ 剩余核至多一份 $k$，所以 $\#R_F\le p^4$。式 (1914.16) 必为同构。射线核因此恰为全部剩余 $k$，所有指定单位剩余均为 $p$ 次幂。这证明第二支。

## 5. 固定底域时，自由辅助素数的余维一可实现

**仅本节令 $q$ 自由变化。** 固定 $K,p,M,F_0$ 及 (1914.2) 的底域类群条件，则满足 $q$ 在 $K$ 惰性、$p\parallel q+1$、$d=1$ 的有理素数有正密度，并且这些 $q$ 上的 $U_M$ 剩余全为 $p$ 次幂。此句不将辅助 $q$ 实现为原曲线的分母。

令 $C$ 为复共轭。由 (1914.6)，$U_{F_0}/p=k[P]$ 自由秩一；$C$ 在系数作 $a\mapsto a^p$，在 $P$ 作 $\sigma\mapsto\sigma^{-1}$。可以取 $C$ 固定生成元：先在模 $(\sigma-1)$ 的一维半线性 $k$ 空间用有限域 Hilbert 90 取固定非零向量，提升后作 $(1+C)/2$ 平均，最后用 Nakayama。

所需剩余模为 $e_\chi\mathbf F_p[\Delta\times P]\simeq k[P]$，其 $C$ 对合比源多一个负号，因为惰性 $q$ 的 Frobenius 在 $\mu_p$ 上作反演。乘法
$$
               f: k[P]\longrightarrow k[P],\qquad
               f(u)=(\sigma-\sigma^{-1})u
 \tag{1914.17}
$$
是 $\Delta\times P,C$ 等变映射。其像恰为增广理想，余维一；它杀 $P$ 不变量，特别杀下层 $U_M$ 的像。

置 $F'_0=F_0(\mu_p)$，添 $U_{F_0}/p$ 所有 $p$ 根。$[F'_0:F_0]$ 素于 $p$，单位模 $p$ 嵌入根式群，Kummer 群为
$$
                 \operatorname{Hom}_{\mathbf F_p}
                    (U_{F_0}/p,\mu_p).
$$
把 (1914.17) 的值按整数幂等嵌回完整 $\mathbf F_p[\Delta\times P]$，取恒等元系数，得到一个真正 $\mathbf F_p$ 值函数 $v$，再以固定 $\mu_p$ 基识别其值。等价地可以用相容的 $k/\mathbf F_p$ 迹；不能直接把任意 $k$ 值坐标当作 $\mu_p$ 值。其满足 $v(Cu)=-v(u)$，故 $v$ 在 Kummer 对偶的 $C$ 作用下固定。取实际复共轭的阶二提升，指定有理 Frobenius 为
$$
                              C(v/2).
$$
其平方为 $v$。Kummer 剩余公式在一个 $q$ 位给所指定的函数，所有其他位由 $\Delta\times P$ 等变性确定，故所得剩余映射就是 (1914.17)，余维一。

还可同时指定 $q\equiv-1+p\pmod{p^2}$。首先 $F'_0$ 不含 $\mu_{p^2}$：其反圆分 $p$ 商被 $C$ 反演，不能映到复共轭在其中交换的圆分 $p$ 商。其次 $\mu_p$ 在 $F_0'{}^\times/F_0'{}^{\times p}$ 的类与上述单位根式模独立。$\operatorname{Gal}(F'_0/K(\mu_p))$ 在 $\Delta$ 的投影指数至多二；其 $p'$ 部在 $\mu_p$ 上平凡，而忠实 $\chi$ 限制于此仍无平凡因子，因为 $m\ge14$。所以所需圆分 $p$ 层与指定单位根式层无交，Frobenius 条件相容。Chebotarev 给正密度。

## 6. 去重、来源及实际未解输入

[R619](R619-ordinary-anti-p-class-group-and-actual-artin-nine.md) 的 (619.6)–(619.9) 已在固定 $K=\mathbf Q(i),p=43$ 及 R171 的一个辅助 $q$ 上计算同类的 $d=1$ 和 $A_B=k$。那个 $q$ 又已被 [R171](R171-principal-norm-selflocal-tate-slope.md) §7 的另一必要条件排作原真实单支撑。本文不把该固定例子重新登记为排除，也不声称解决旧文的未定标量。新增结论是一般原实际数据上的**射线唯一性**，以及 $d\ge2$ 时通过原二阶余循环改动 $p$ 方向、构造**全部**真实射线分支。

普通类群与原 $q$ Frobenius输入分别来自 R1911 §§4–5；原环类域、完整 $p$ 分解群及分母惯性来自 R1906、R1750。本文对所用单位、理想及类群的循环上同调、射线范数和 Kummer 构造已给逐项证明；没有另用数值计算。

要排除原实际曲线，尚须证明其标记分支不满足上表，或给来自实际曲线的独立条件。自由辅助素数的正密度既不能代替原分母，也不缩小所有异常曲线的素数投影。整 $j$、更多分母、其他深度和变化 $K$ 的全局覆盖均继续保留在 open.md。
