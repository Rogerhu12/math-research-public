# R1257：原最高纯模型的完整 Hecke 输入、有效有限生成与同盘可达空间

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；global_route。

**已证明的是实际来源、有效有限生成和有限判据。** 本篇把 R1063 已有的 Hecke–偶次 $Q$ 消去族，接到 R1218–1224 的同一个最高 one-$p$ 模型和 R1233 的同一个混合 CM 旗标。新增内容包括原两种 Kodaira–Spencer 规范、完整 norm 与六层回返、一个显式 good-Hecke 生成界，以及把 $Q$ 的剩余域矩阵确实放回该有限 Hecke 像的证明。没有假设模 $p$ 半单，也没有证明所需最后 CM jet 对所有 $p$ 可达。

全文为纸面证明；未运行数学程序，未重跑已有 $59,71,83$ 探针。

## 1. 同一个实际空间与系数约定

固定原行
$$
p=12g-1=6n+5>37,
\qquad n=2g-1,\qquad m=3n+2=(p-1)/2.
\tag{1257.1}
$$
仍写
$$
B=b^3,\quad r=1-B,\quad A(b)=bQ(B),
\quad u^m=r^{n+1}A(b),
$$
$$
\mathscr T=\mathscr T_+\oplus\mathscr T_-,\qquad
\mathscr T_+=k[B]_{\le n},\quad
\mathscr T_-=b^2k[B]_{\le n-1}.
\tag{1257.2}
$$
这里 $Q(B)$ 始终是原 Jacobi 多项式；实际 Lie 算子另写为 $Q_{\mathcal H}$。剩余域 $k$ 含原六层相位及所需未分歧常数。原 high-PS 微分和实际纯 Lie 输入为
$$
\beta_T=\frac{uT}{rA}\,db,
\qquad h_T=\mathcal D^{-1}\Omega_T,
\qquad v_T=\Pi_{\mathcal H}^{-1}\bar h_T.
\tag{1257.3}
$$
R1214、R1223 的实际箭头是
$$
\Omega_T=\pi_0^{-p}U_m\Psi_T,
\qquad i^*\Psi_T=\pi_0h_T,
\qquad
v_T=-m\sum_{A(s)=0}\frac{T(s)}{r_sA'_s}e_{s^p}.
\tag{1257.4}
$$
这些公式包括正返回中的 $A(b)$ 项，不能只用 supersingular 值替代完整返回。特别，$T\mapsto v_T$ 是 $k$-线性同构，$\dim_k\mathscr T=2n+1$。全文保持 R1220 的实际主拟极化、$\mathscr B$、$\Pi$、算术 $\alpha$，以及 R1233 的系数 Frobenius 约定。

## 2. 两种 KS 规范以及实际高权来源

原椭圆族及微分是 R1028 的
$$
E_b:y^2=x^3+3brx+r(1-2b^3),\qquad \omega=dx/(2y).
$$
同一几何 Kodaira–Spencer 身份为
$$
\operatorname{KS}(\omega^2)=\frac{db}{2r}.
\tag{1257.5}
$$
置 $w=p-1=2m$。按原 canonical Igusa 根 $u=\mathfrak a^2$，不作尖点归一的几何映射是
$$
\Phi_w^{\rm geom}(F)=F\,u^{1-w/2}\frac{db}{2r}.
$$
由 $u^m=r^{n+1}A$，逐项准确得到
$$
\boxed{\quad
\beta_T=\Phi_w^{\rm geom}(2r^{n+1}T).
\quad}
\tag{1257.6}
$$
R913、R932、R952 使用原 full-six 尖点变量 $q_6$，满足标准 Tate 变量 $q=q_6^6$。因此其 Fourier 归一为
$$
\Phi_w^{\rm cusp}=\frac16\Phi_w^{\rm geom},
\qquad \Phi_w^{\rm cusp}(F)=F(q_6)\frac{dq_6}{q_6},
$$
以及
$$
\boxed{\quad
\beta_T=\Phi_w^{\rm cusp}(\mathcal F(T)),
\qquad \mathcal F(T)=12r^{n+1}T.
\quad}
\tag{1257.7}
$$
右边是同一 Hodge frame 中的 weight-$w$ section，不把其写成函数后忘记权。由 R913 §3 的全空间 Igusa 对应，或者其同一 supersingular 阶数除法证明，$\mathcal F$ 识别 $\mathscr T$ 与原 graph 子群的整个 new weight-$p-1$ cusp 空间，记为 $S$。自然 deck 的两个非平凡角色均保留。

以下 Hecke 矩阵也可用 (1257.6) 定义。把两边同乘 $6$ 后，(1257.7) 的逆映射再除 $6$，故两种规范所得矩阵完全相同。这里没有添一个 $6$、$6^{w/2}$ 或不明的 Hodge 单位。

## 3. 完整 norm、六层回返和实际 one-$p$ 运输

### 3.1 高 PS 角色的完整 norm

令 full tame 根为 $\eta\in\mu_{p^2-1}$，$\xi=\eta^2$ 为 $\pi_0$ 的角色。原 $u$ 的角色是 $\xi^{1-m^2}$；$b,db$ 在该惯性作用下不变。因为
$$
1-m^2=-(m-1)(m+1),\qquad
\operatorname N(\eta)=\eta^{p+1}=\xi^{m+1},
$$
整个 $\beta_T$ 的 norm 角色准确为
$$
\chi(\eta)=\operatorname N(\eta)^{1-m}
            =\operatorname N(\eta)^{m+1}.
\tag{1257.8}
$$
这核的是完整 norm，不只标量平方子群；$m+1$ 为偶数，原 nonsquare-norm 回返的符号也在式中。

对素数 $\ell\nmid6p$，R913 (913.36)–(913.39) 的原同源先给
$$
T_\ell^{\rm orig}
=\chi(\ell)^{-1}\ell^{-(w-2)}T_\ell^{\rm Gross}.
$$
在 $k^\times$ 中，指数 $-(m+1)-(2m-2)$ 等于 $m+1$ 模 $p-1$。因此所得准确高权因子为 $\ell^{m+1}$。

### 3.2 六层组件不能删除

使用 R970 (970.18a)–(970.18g) 的原有限群与回返。令
$$
G=\{(\vartheta(g),g):g\in\mathrm{SL}_2(\mathbf F_3)\},
\qquad
G'=\{(\vartheta(g)^{-1},g):g\in\mathrm{SL}_2(\mathbf F_3)\},
$$
$$
d=(1,\operatorname{diag}(1,-1)),\quad
h_0=(\vartheta(\operatorname{diag}(1,-1)),
                  \operatorname{diag}(1,-1)),\quad
r_0=h_0d.
\tag{1257.9}
$$
$r_0$ 是真实纯 mod-two reflection，不属于可随意删去的 graph 平均。记 $C_N$ 为固定 full-six 组件上的标准 weight-$w$ Hecke 对应，$\epsilon_N=0,1$ 依 $N\equiv1,-1\pmod6$。对每个正整数 $(N,6p)=1$，实际剩余域矩阵 $\mathsf H_N$ 定义为
$$
\boxed{\quad
\mathcal F(\mathsf H_NT)
=N^{m+1}r_0^{\epsilon_N}C_N\mathcal F(T).
\quad}
\tag{1257.10}
$$
素数时这正是原同源、norm、full-six 三步合成。一般 $N$ 由实际 Hecke 的互素乘法与素数幂关系得到；归一亦吻合，因为
$$
2(m+1)+(w-1)=4m+1\equiv1\pmod{p-1},
$$
故标准高权递推中的 $\ell^{w-1}$ 在 (1257.10) 中成为原 Jacobian Hecke 递推的 $\ell$。不能把 $C_\ell$ 对 inert $\ell$ 独自称为原 graph 空间的端同态：它先到 $G'$，随后 $r_0$ 返回。

上述有限群与对应等式在每个 $p>3$ 都成立。本篇只消费 R970 的这些逐矩阵来源，不把该篇另有 $p\bmod9$ 限制的 CM packet 定理外推。

### 3.3 与实际 Lie 的矩阵相同

原 canonical 全组件的 Hecke 对应可经同一个
$\sqrt[3]4\in\mathbf Q_p$ 的 cubic 同构运输到原 $X_1/\mathbf Q_p$。这是 R1063 §9.1 的实际本地来源。对 inert 素数，本篇不称其为 $X_1$ 上的 $\mathbf Q$ 对应。

这些本地对应与原 finite-$p$ 角、$E_m,q,U_m$ 及两条实际 image 映射相容。R1218 的 Néron 延伸和同一 coefficient slot 保留它们；R1220 的 $\mu/p$ 保留原 Rosati adjoint。原同源的 transpose 与自身相同，因为和 dual isogeny 的复合标量已在 full Cartan 及六层 $\pm I$ 中识别。故这些真实整算子彼此交换且对 $\mathscr B$ 自伴。

按同一第二 PD 评价写 Hecke 的两个 tame 块。它们保持实际 Fil graph，故交织 $T_{\mathcal H}$；对应在 $\mathbf Q_p$ 上定义，亦与实际 $F,\alpha$ 相容，故交织 $\Pi$。因此全部原本地 good-Hecke 均满足
$$
[T_N^{\rm orig},Q_{\mathcal H}]=0,\qquad
T_N^{\rm orig}D_\delta
=\chi_{-3}(N)D_\delta T_N^{\rm orig}.
\tag{1257.11}
$$
在 (1257.4) 的同一 first-PD 图中使用自然性，准确有
$$
T_N^{\rm orig}h_T=h_{\mathsf H_NT},
\qquad T_N^{\rm orig}v_T=v_{\mathsf H_NT}.
\tag{1257.12}
$$
这是实际 source 的相等，不是按特征值或维数选一个相似矩阵。协变 Lie 约定原为 $(u^\dagger)^*$；此处对应自伴，所以没有额外转置。也不在 (1257.10) 的外部系数上再施 Frobenius。

## 4. 固定尖点的实际首系数

记 $a_j(F)=[q_6^j]F$，$\mathsf t=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$。在 mod-two 群中令 $t_2$ 为其像，在 mod-three 群中令 $u_3$ 为其像，$\rho=\vartheta(u_3)$；$\rho$ 为三循环。令 $\tau$ 为 $r_0$ 的 mod-two transposition。

三个奇数 $j\in\{1,3,5\}$ 中有唯一 $j_0$ 使
$$
t_2\tau=\rho^{-j_0}.
$$
等价地，
$$
\mathsf t^{j_0}r_0^{-1}\in G'.
\tag{1257.13}
$$
这确定了原标记中的相位，不另选任意单位。对任意 $G'$-invariant form $F'$，right-slash 的实际关系是
$$
F'|r_0=F'|\mathsf t^{j_0}.
$$
可在 $\mathrm{SL}_2(\mathbf Z)$ 任取原有限矩阵的 lift；两 lift 的差在 $\Gamma(6)$，不影响此式。平移保持 Tate 微分，故其 Fourier 作用正是
$q_6\mapsto\zeta_6^{j_0}q_6$，没有 Hodge-frame 因子。

标准 $C_N$ 的第一个系数是 $a_N(F)$。由 (1257.10)–(1257.13)，在整个 $S$ 上得到
$$
\boxed{\quad
a_1\bigl(\mathcal F(\mathsf H_NT)\bigr)
=N^{m+1}\zeta_6^{j_0\epsilon_N}
  a_N\bigl(\mathcal F(T)\bigr),
\qquad (N,6p)=1.
\quad}
\tag{1257.14}
$$
右侧显示系数始终是单位。这一步保留了 inert 返回；并非直接把古典 $a_1C_N=a_N$ 搬到未返回的错误标记。

## 5. 有界 good-index 系数检测

定义
$$
K=(p-1)+(p+1)=2p,
\qquad M=6K=12p.
\tag{1257.15}
$$
则
$$
\boxed{\quad
F\in S,\quad a_N(F)=0\quad
(1\le N\le M,\ (N,6p)=1)
\quad\Longrightarrow\quad F=0.
\quad}
\tag{1257.16}
$$

证明分三步，全部在完整 fine $\Gamma(6)$ 曲线上进行。

**去二的投影不丢 new 信息。** 令 $g=\mathsf t^3$。它在 mod-three 为一，在 mod-two 为 transposition，且 $F|g$ 的展开为 $F(-q_6)$。置
$$
P_{\rm odd}F=(F-F|g)/2.
$$
若它为零，$F$ 同时在 $G$ 和 $g$ 下不变。用 $G$ 的 mod-two 三循环共轭 $g$，得到三个纯 mod-two transposition；它们生成 $\mathrm{GL}_2(\mathbf F_2)$。再与 $G$ 合成，得到整个
$\mathrm{GL}_2(\mathbf F_2)\times\mathrm{SL}_2(\mathbf F_3)$。特别原自然三次 deck 对 $F$ 平凡。由于 $S$ 只含两个非平凡 deck 角色，$F=0$。故 $P_{\rm odd}$ 在 $S$ 上单射，尽管其像不必仍在 $G$-invariant 空间中。

**用一次 Katz 导数去 $p$，仍单射。** 对完整 fine-level weight-$p-1$ cusp form $H$，R952 (952.8) 的 Katz 公式在每个 supersingular 点为
$$
(\mathcal TH)|_\Sigma=6(p-1)\mathcal B H|_\Sigma.
$$
Hasse 的零均简单，$\mathcal B$ 在其上为单位。因此 $\mathcal TH=0$ 迫 Hasse 整除 $H$；商为完整 fine-level weight-zero cusp form，只能为零。这证明 $\mathcal T$ 在该权 cusp 空间上单射。其 Fourier 展开为 $\sum j a_j(H)q_6^j$；当 $p\nmid j$ 时所乘的 $j$ 是单位，所以只需这一阶导数，不需迭代至 $p-1$ 次。

**三的支撑及次数界。** R942 §2 的原 translation
$q_6\mapsto\zeta q_6$ 规范化 $G$、$G'$。其两个非平凡角色的系数都满足 $a_{3j}=0$；这正是 $S$ 的 new 条件。奇数投影不改变此支撑。于是
$$
\mathcal TP_{\rm odd}F
=\sum_{(j,6p)=1}j\,a_j(F)q_6^j.
\tag{1257.17}
$$
左边为 weight-$K$ 的完整 fine-level cusp form。R918 已给该光滑 genus-one 曲线上 $\deg\omega=6$。若 (1257.16) 的有限系数为零，左边在所选尖点的零阶至少 $6K+1$，超过其作为 $\omega^K$ 截面的总零次数 $6K$，故为零。两次单射推出 $F=0$，证毕。

该证明没有 theta cycle、residual eigenform、一般权过滤或任何半单性假设。范围是整个原 new 空间，并同时包括两个 deck。

## 6. 实际 good-Hecke 代数的有效线性生成

令
$$
\mathbb A=k[\mathsf H_N:(N,6p)=1]
              \subset\operatorname{End}_k(\mathscr T),
\qquad \ell(T)=a_1(\mathcal F(T)).
\tag{1257.18}
$$
这是实际矩阵的像，不是一个先行饱和或半单化的 Hecke order。它交换。考虑
$$
\Psi:\mathbb A\longrightarrow\mathscr T^*,
\qquad a\longmapsto\ell\circ a.
$$
由 (1257.14) 与 (1257.16)，有限多个行
$\ell\mathsf H_N$，$N\le M,(N,6p)=1$，张成 $\mathscr T^*$，所以 $\Psi$ 满射。

另一方面，若 $\ell a=0$，任意 $T\in\mathscr T$ 与任意 good $N$ 满足
$$
\ell(\mathsf H_NaT)=\ell(a\mathsf H_NT)=0.
$$
用 (1257.14) 后，$aT$ 的全部 good-index 系数为零；(1257.16) 给 $aT=0$。故 $a=0$。于是
$$
\boxed{\quad
\Psi:\mathbb A\xrightarrow{\sim}\mathscr T^*,\qquad
\dim_k\mathbb A=2n+1,
\quad
\mathbb A=\sum_{\substack{1\le N\le M\\(N,6p)=1}}
                  k\mathsf H_N.
\quad}
\tag{1257.19}
$$
这是线性生成而不只是生成子存在；没有用 residual multiplicity one。

还可准确确定 commutant。若 $Z\in\operatorname{End}_k\mathscr T$ 与 $\mathbb A$ 交换，(1257.19) 给唯一 $a\in\mathbb A$ 使 $\ell Z=\ell a$。$Z-a$ 仍与 $\mathbb A$ 交换。对任意 good $N$ 重复上段，得 $Z-a=0$。因此
$$
\boxed{\quad
\operatorname{End}_{\mathbb A}(\mathscr T)=\mathbb A.
\quad}
\tag{1257.20}
$$
等价地，$\mathscr T^*$ 是由 $\ell$ 生成的忠实正则 $\mathbb A$ 模；这只是交换代数与有限系数检测的结论，不要求 $\mathbb A$ reduced。

## 7. $Q$ 确在同一有限像中，及偶部的范围

由实际 (1257.11)，R1223 的 $Q_{\mathcal H}$ 剩余域矩阵与 $\mathbb A$ 交换。故 (1257.20) 给
$$
\overline Q_{\mathcal H}\in\mathbb A.
\tag{1257.21}
$$
这里只是同一实际模 $p$ realization 的有限 Hecke 身份；不称 $Q$ 本身为整 BT 端同态或全局 Hecke 对应。

在 new 空间上 $D_\delta^2=-3$，故共轭
$a\mapsto D_\delta aD_\delta^{-1}$ 为 $\mathbb A$ 的 involution。记其偶、奇部为 $\mathbb A^{\rm ev}$、$\mathbb A^{\rm odd}$。由 (1257.11)，$\mathsf H_N$ 的奇偶性正是 $\chi_{-3}(N)$。对 (1257.19) 用 $(1\pm\operatorname{Ad}D_\delta)/2$，得到
$$
\boxed{\quad
\mathbb A^{\rm ev}=
\sum_{\substack{N\le M,(N,6p)=1\\N\equiv1\pmod3}}
k\mathsf H_N,
\qquad
\mathbb A^{\rm odd}=
\sum_{\substack{N\le M,(N,6p)=1\\N\equiv-1\pmod3}}
k\mathsf H_N.
\quad}
\tag{1257.22}
$$
因为 $Q$ 反交换 $D_\delta$，(1257.21) 可取为有限 odd-Hecke 的线性组合，尤其
$$
\overline Q_{\mathcal H}^{\,2}\in\mathbb A^{\rm ev}.
\tag{1257.23}
$$
这里 even 部包含真实 inert 对应的偶数次乘积；不把它偷换成未经证明相等的 split-prime 整代数。其元素是原本地整对应之有限线性组合的剩余域像。所需系数可以在同一未分歧 $W(k)$ 中整提升；不反除某个整 Hecke order 的指数。

## 8. 同一 whole-MW 泛函和混合 CM 旗标

保留 R1224 的原完整对数 $v_{\mathcal H}$。对任意实际 even-Hecke 多项式 $a$，原对应自伴、与 $Q,D_\delta$ 交换，且与全部 split-Hecke 交换。因此
$$
\lambda_a(x)=\mathscr B(D_\delta Q_{\mathcal H}a v_{\mathcal H},x)
\tag{1257.24}
$$
仍为整交替型的同一第一槽。R1224 的证明逐块适用：non-CM 非挠块的全部 MW 是同一个 $F_0\beta$，split-Hecke 平衡扩张到 $F_0$；原点投影挠性的块第一槽为零；CM 由 $Q$ 杀、old 由 $D_\delta$ 杀，异块由 split-Hecke 分离。故 (1257.24) 消去原全部 MW 和其整饱和。

本段不称 $av_{\mathcal H}$ 是一个有理点的对数，也不要求本地 inert 对应在原三次 twist 上全局定义。使用的是原完整 $v_{\mathcal H}$、实际本地算子及既已支付的 $F_0$ 平衡。抽象消去族本身已在 R1063 登记；这里新增的是 §§2–7 的实际最高模型有限运输。

R1233 的两个 period 行和 Gram/Cartier 矩阵给固定 seed
$$
T_0=b^2t_-(B)-t_+(B),\qquad
t_+=G_+^{-1}A_C^{\mathsf t}\ell_-,\quad
t_-=G_-^{-1}B_C^{\mathsf t}\ell_+.
\tag{1257.25}
$$
实际 $T_\lambda$ 是其同一个已知单位 $d\kappa/\gamma^2$ 倍。由自伴性及 (1257.12)，(1257.24) 的输入准确为
$\mathsf H_aT_\lambda$，不是将两 deck 分别选不同系数。

令
$$
\mathcal I=\{N:1\le N\le M,\ (N,6p)=1,
                         \ N\equiv1\pmod3\}.
$$
全部 even-good-Hecke 与 odd-$Q$ 族的同一剩余域输入空间恰为
$$
\boxed{\quad
\mathcal W=\mathbb A^{\rm ev}T_0
=\operatorname{span}_k\{\mathsf H_NT_0:N\in\mathcal I\}.
\quad}
\tag{1257.26}
$$
(1257.23) 表明再添 $Q^{2j}$ 不会扩大此空间。定义同一 CM 标记 $b=1$ 的有限矩阵
$$
\mathcal J_{h,N}
=\left.\partial_b^h\mathscr D(\mathsf H_NT_0)\right|_{b=1},
\qquad 0\le h<n,\quad N\in\mathcal I.
\tag{1257.27}
$$
则 R1233 的混合全 normal 旗标和整尾给准确充分条件
$$
\boxed{\quad
e_{n-1}\in\operatorname{im}\mathcal J
\quad\Longrightarrow\quad
\text{原 }p^3\text{ CM 圆盘中只有原 CM 点。}
\quad}
\tag{1257.28}
$$
证明仍是同一个整数线性组合：前 $n-1$ 个 jets 为零、最后 jet 为单位，推出原完整 Coleman 原函数为 $w$ 乘一个整 restricted-series 单位。所有 SS、CM 与 static node 修正已经在原 $T_0$ 的完整 period 行中；本篇不重新选择 primitive 或忽略两分量抵消。

如果只指定一组较小的实际 even-Hecke 输入，可从 $kT_0$ 起反复加入各矩阵及 $Q^2$ 的像；每次严格增长都增加维数，而所有向量仍在 $\operatorname{im}Q$ 的 $2n$ 维空间。因此至多 $2n$ 轮即可稳定。这给该有限选定集合的准确闭包。式 (1257.26) 更给整个原 even-good-Hecke 像的显式有限来源；两种有限化均不预报 (1257.28) 成立。

## 9. 矩阵可以从固定有限 Fourier 数据恢复

实际 $\mathcal F$ 基已由 (1257.7) 固定。在 fine 曲线上，weight-$w$ section 的头 $6w$ 个系数已单射，因此可取完整矩形系数矩阵
$$
E_{j,T}=a_j(\mathcal F(T)),\qquad 1\le j\le6w
$$
恢复任何输出，不需猜一个有单位 determinant 的小子矩阵。对 $N\in\mathcal I$，$\epsilon_N=0$，标准公式直接给输出第 $j$ 个系数
$$
N^{m+1}\sum_{d\mid(N,j)}d^{w-1}
            a_{Nj/d^2}(\mathcal F(T)).
\tag{1257.29}
$$
对 odd $N$ 保留 (1257.13) 的相位 $\zeta_6^{j_0j}$。故原基的 Fourier 数据到次数 $6wM$ 即足以恢复所有 (1257.22) 的矩阵，再与原有限 period、Cartier 和 CM jets 合成。该方法只要求解一个已知单射的有限线性系统；不使用任意特征向量规范，也不借未付的 residual 半单性。

本篇未执行该有限计算，也未证明其最后目标列条件对一般 $p$ 成立。真正剩余任务是 (1257.28) 的一般 $p$ 同源可达性，或者一个确实更大的实际整消去族；不能以有限生成、某个非零 Hecke 本征值或 CM 自配对单位的猜测替代。

## 来源与范围

- R1028 (1028.3)–(1028.9)：原 $E_b$、$\omega$、$u$ 与几何 KS 规范。
- R913 §§3、7，R932 §2，R952 (952.8)、(952.12)：实际 full norm、Igusa/六层尖点的 $1/6$、Hecke 两个尺度和完整 fine-level Katz 公式。
- R918 §§2–3：原 graph、单 cusp、fine $\Gamma(6)$ genus one、$\deg\omega=6$ 和 integral base change。
- R942 §2，R970 §§2、3.2：原 $G,G'$、$r_0$ 回返及完整古典系数公式；本篇重证所需有限群和尖点相位，不消费 R970 另有范围的 CM packet 单位结论。
- R1063 §§2–4、7、9.1：已经登记的 Hecke–$Q$ whole-MW 方法、真实本地 inert 对应及其算术下降范围。本篇不重复宣称这个抽象族为新发现。
- R1218–1224：同一个 one-$p$ image、Néron/PD/主拟极化、实际 $i^*\Psi_T=\pi h_T$ 及完整 MW 来源。
- R1233 §§2–7：同一原 period、两个 Gram/Cartier 块、seed、共同混合 CM 旗标和 whole-disc 充分条件。

以上新证明不使用数学程序。O2 已窄核有限系数检测所需的两处范围及 $a\mapsto a_1a$ 的双向线性代数；原 Hecke/KS 来源在正文逐项保留。最后 CM-jet 可达性仍开放。
