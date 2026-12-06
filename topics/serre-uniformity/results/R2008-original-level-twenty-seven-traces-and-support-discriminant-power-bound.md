# R2008：原模二十七迹与全部有理 j 的支撑判别式幂界

2026-12-06；Astra-serre-272e3495-20261206。状态：以下绝对支撑幂界证明完成；原 Serre 一致性课题未完成。

## 1. 定理与准确量词

设 $E/\mathbf Q$ 非 CM，$J=j(E)$，$p>37$ 是原异常素数，$K=\mathbf Q(\sqrt{-d})$ 是其真实非分裂 Cartan 正规化子的二次商域，$d>0$ 平方自由。令 $D_2$ 为原二挠置换符号域的绝对基本判别式；符号平凡时置 $D_2=1$。定义有限平方自由整数
$$
U=\prod_{\substack{q\ge5,\ v_q(J)>0\\3\nmid v_q(J)}}q,\qquad
V=\prod_{\substack{q\ge5,\ v_q(J)<0\\27\nmid v_q(J)}}q.
$$
则存在绝对常数 $A,C>0$，对每个这样的原对都有
$$
                         p^2\le C(6D_2UV)^A.                 \tag{2008.1}
$$
若 $p\equiv1\pmod4$，同样可取绝对常数而将 $D_2$ 改成原 $d$：
$$
                         p^2\le C(6dUV)^A.                   \tag{2008.2}
$$
在 $p\equiv1\pmod3$ 时 $U=1$。因此对 $p\equiv1\pmod{12}$、原 $J$ 的分母为二十七次幂的全部输入，有 $d\gg p^\delta$，其中 $\delta>0$ 绝对；不必假设 $J$ 或其立方根有固定幂类，也不限制原分子。

只使用 Faltings 与固定曲线开像的证明容许无效的绝对 $C$。采用 Balakrishnan–Betts–Hast–Jha–Müller 的 $X_{\rm ns}^+(27)(\mathbf Q)$ 完整计算后，固定二十七级余支为空，证明中的常数均可有效取。本文未重跑该作者计算。

$D_2,d,U,V$ 都属于原曲线，仍可随输入变化。主式没有给绝对异常素数界，也没有将“分母的全部指数被二十七整除”换成“原分母为 $p$ 次幂”：后者一般不使 $V=1$。

## 2. 原三像只有两种

此前已登记的全局分类将原 $p>37$ 异常像放进真实非分裂 Cartan 正规化子。原复共轭在 Cartan 外，故 $K$ 虚；原 $p$ 处潜好且为超奇异型。以下始终用这一个原二次角色。

考虑原射影三像 $G_3\subset\mathrm{PGL}_2(\mathbf F_3)=S_4$，其四点是四条三阶直线。Lemos 的有理循环同源定理与分裂 Cartan 正规化子定理排除固定一线和保一个无序二线集。因此四线作用传递。真实复共轭特征值为 $1,-1$，在四线中是一个换位；它排除 $C_4,V_4,A_4$。于是
$$
                         G_3=S_4\quad\hbox{或}\quad D_8.       \tag{2008.3}
$$
在 $D_8$ 情形，记原非分裂 Cartan 号域为 $K_3$。行列式号域是 $K_0=\mathbf Q(\sqrt{-3})$。复共轭的这两个号均负，所以第三个二次子域为实域；原 $K_3$ 和 $K_0$ 均虚。一个本原四阶 Cartan 转动在两个号上为 $(+,-)$，并且模三矩阵迹非零。

若 $G_3=S_4$，取一个四循环。它在行列式号上负、矩阵迹模三非零；若 $K$ 已在三项目域内，唯一可能的非平凡二次商就是该号，否则两个扩张独立。因此有原总域的真元素在 $K$ 上为负并投到该四循环。

若 $G_3=D_8$ 而 $K\ne K_3$，同取四阶 Cartan 转动。若 $K$ 在三项目域内，其号是另两个非平凡二号之一，均在该转动上负；否则独立。仍得到同一个原总域的真元素，满足
$$
       \varepsilon_K=-1,\qquad \det\bmod3=-1,\qquad
                         \operatorname{tr}\bmod3\ne0.         \tag{2008.4}
$$
这一步不把两独立表示的任意矩阵拼接成一个未经证明存在的 Galois 元素。

## 3. 重合商的真实二十七迹

设 $G_3=D_8,\ K=K_3$。在原模二十七像选一个提升本原四阶转动的 $u$，令
$$
 R=\mathbf Z/27,\qquad g=u^2,\qquad B=R[g]\subset M_2(R).
$$
$g\bmod3$ 的特征多项式不可约且可分，因此 $B$ 为未分歧二次 étale 代数，其中心化子恰为 $B$。由标准二次代数模型
$$
 M_2(R)=B\oplus B\sigma,
$$
其中 $\sigma$ 实现非平凡共轭。矩阵迹配对在 $B$ 上完美，而 $B^\perp=B\sigma$。

假设原像中每个 $\varepsilon_K=-1,\det\bmod3=+1$ 的 $h$ 都有 $\operatorname{tr}h=0\bmod27$。$hg$ 仍属同一陪集，故 $\operatorname{tr}(hg)=0$。$1,g$ 是 $B$ 的基，这两条真实迹式给 $h\in B\sigma$；$h$ 可逆，所以 $h\in B^\times\sigma$。该陪集在模三已非空，固定一个真 $h_0$。任意两个号均正的 $v$ 使 $h_0v$ 仍属同一陪集，遂有 $v\in B^\times$。另 $u$ 与 $g$ 交换，在 $B^\times$ 且两个号为 $(+,-)$。$u,h_0$ 和共同正核覆盖四个号陪集。因此整个原模二十七射影像包含在 $N_{\rm ns}(27)$。

反过来，若原像不在该正规化子内，就有一个真实 $h$ 满足
$$
 \varepsilon_K(h)=-1,\qquad\det(h)\bmod3=+1,\qquad
 \operatorname{tr}(h)\bmod3=0,\qquad
 \operatorname{tr}(h)\bmod27\ne0.                              \tag{2008.5}
$$
在射影群中改选标量代表不会改变这些零与非零条件。这些条件也在整个共轭类上保持。全部原点因此分成 (2008.4)、(2008.5) 与固定 $N_{\rm ns}(27)$ 余支。

## 4. 精确保留分歧支撑

以下取 $W=D_2$；若 $p\equiv1\pmod4$，也允许取 $W=d$。置
$$
 H=K\,\mathbf Q(\mathbf P E[27]),\qquad
                 [H:\mathbf Q]\le2|\mathrm{PGL}_2(\mathbf Z/27)|=34992.
$$
先说明 $H$ 只可能在 $6WUV$ 处分歧，除去可直接支付主式的 $p\mid WU$ 情形。

对 $q\ge5,\ q\ne p$，原 $K$ 若歧，则原有限惯性必须有 Cartan 外的行列式一元素，其平方为 $-I$，阶为四；潜乘惯性在原模 $p$ 只有标量像，不能给该号。潜好阶四惯性在模二的作用非平凡：若其整二进矩阵为 $I+2A$，平方模四为 $I$，与平方为 $-I$ 矛盾。这个阶二模二像在三非零二挠点上为换位，故 $q\mid D_2$。所以 $W=D_2$ 时也控制原 $K$ 的全部这些分歧；$W=d$ 时直接如此。

现设 $q\ge5,\ q\nmid pWUV$。若潜乘，Tate 参数的赋值为 $-v_q(J)$，被二十七除。当地的二次扭因子为标量，模二十七的非标量幂零惯性因此为零，射影二十七表示未分歧。

若潜好，最小判别式赋值 $\delta_q$ 满足
$$
v_q(J)=3v_q(c_4)-\delta_q,\qquad
e_q=\frac{12}{\gcd(12,\delta_q)}.
$$
$3\mid e_q$ 会使 $v_q(J)>0$ 且 $3\nmid v_q(J)$，故迫 $q\mid U$。$W=D_2$ 时，上述真实二进惯性 argument 排除 $4\mid e_q$。$W=d$ 时，原 $K$ 未分歧把有限惯性放进非分裂 Cartan 的范数一群，其阶 $p+1\equiv2\pmod4$，同样排除四阶。于是 $e_q\le2$，原同 $j$ 曲线有真正的当地良好二次扭，射影二十七表示未分歧。这里的二次扭在两个模表示上是同一个标量扭，后文可比较同一个整数迹。

原 $p$ 处潜好超奇异，$J$ 在该处整。若 $p\mid WU$，则 $p^2\le(6WUV)^2$，主式已经成立。否则三阶有限惯性由 $p\nmid U$ 排除。$W=D_2$ 时同一二进论证排除四阶；$W=d$ 时 $p\equiv1\pmod4$，阶四要求特殊纤维 $j=1728$，该纤维在此 $p$ 是普通，和原超奇异型不符。因此也有良好二次扭，原射影二十七表示在 $p$ 未分歧。原 Cartan 号在 $p$ 未分歧已属原分类。故
$$
                              \operatorname{Ram}(H)\subset\{q:q\mid6WUV\}.
                                                                    \tag{2008.6}
$$

固定次数扩张的当地不同指数满足 $d_{\rm loc}\le e-1+e\,v_q(e)$。可从 Eisenstein 多项式的导数直接读出：各导数项赋值模 $e$ 不同，最小项不抵消，而首项给上述上界。乘剩余次数及各地数目，得
$$
 v_q(|D_H|)\le[H:\mathbf Q](1+\log_q[H:\mathbf Q]).
$$
于是有绝对 $A_0$ 使 $|D_H|\le(6WUV)^{A_0}$。

## 5. 同一个真实小素数与整数迹

为使所选素数明确避开整个已列支撑，令 $m=\operatorname{rad}(6WUV)$，扩张到
$$
                     \widetilde H=H\,\mathbf Q(\sqrt m,i,\sqrt{-3}).
$$
这些附加域的次数至多八；所有 $q\mid6WUV$ 在其中某个子域分歧。总次数仍有绝对界，判别式仍被 $(6WUV)^{A_1}$ 控制。将 §2 或 §3 的真实见证任选延拓到 $\mathrm{Gal}(\widetilde H/\mathbf Q)$。

Lagarias–Montgomery–Odlyzko 的无条件最小 Chebotarev 素数定理给一个在 $\widetilde H$ 未分歧、Frobenius 属于此见证共轭类的有理素数
$$
                                  q\le2|D_{\widetilde H}|^{A_2}.
                                                                    \tag{2008.7}
$$
因此 $q\ge5$ 且 $q\nmid6WUV$。若 $q=p$，式 (2008.7) 已直接给 $p^2\le4(6WUV)^{2A_1A_2}$，无需在坏的同特征表示中比较 Frobenius。以下取 $q\ne p$。

若原 $E$ 在 $q$ 潜乘，Tate 半单化的两特征值为同一符号乘以 $1,q$。在 (2008.4) 情形，$q\equiv-1\pmod3$，其迹模三必须为零，与真实见证矛盾；在 (2008.5) 情形，$q\equiv1\pmod3$，其迹模三必须非零，同样矛盾。故原 $E$ 在 $q$ 潜好。由 §4 它有同一个真正的当地良好二次扭 $E'/\mathbf Q_q$。其真实 Frobenius 整数迹 $a_q$ 满足
$$
            p\mid a_q,\qquad a_q\ne0,\qquad |a_q|\le2\sqrt q.
$$
第一式来自原 $K$ 号为负，第二式来自同一 Frobenius 的模三或模二十七非零迹；二次标量扭不改变任何一式。故 $p^2\le4q$。和 (2008.7) 合并，支付除固定二十七级余支外的主式，且所得常数有效。

## 6. 固定二十七级余支与有效性

余支是固定曲线 $X_{\rm ns}^+(27)$ 的有理点。其几何指数 $243$，尖点九个，无三阶椭圆点，二阶椭圆点十九个，因此
$$
g=1+\frac{243}{12}-\frac{19}{4}-\frac92=12.
$$
这些数也可由 Baran 的非分裂正规化子公式读取。具体二阶点由三级的一个内 Cartan 标记与两个外标记提升；内标记每层唯一，外标记每层三个，给 $1+2\cdot3^2=19$。

Faltings 使该固定曲线的有理点有限。对每个非 CM 有理 $j$，Serre 开像定理使其异常素数有限；同一个非特殊非 CM $j$ 的所有有理曲线是二次扭，具有同一个射影像。故这有限个 $j$ 的所有原异常素数有一个绝对上界，可吸入主式的 $C$。这给不依赖计算表的、容许无效常数的证明。

Balakrishnan–Betts–Hast–Jha–Müller 的 2025 年作者稿 Theorem 1.3 更强：$X_{\rm ns}^+(27)(\mathbf Q)$ 恰八点，全部为 CM。采用这个完整定理，当前非 CM 余支全部消失。该论证的具体秩输入由 Gross–Zagier 与 Kolyvagin–Logachev 支付；作者给了精度与 Hensel 认证，并在最后一步用各处定义的映射补齐另一映射的不定点，没有依赖未证的 BSD 等式。这里引用作者已经给出的精确计算，不声称重新执行其 Magma 程序。

最后，若 $p\equiv1\pmod3$，在 $q\ne p$ 出现 $q\mid U$ 会使阶三惯性进入原范数一 Cartan 群，但 $3\nmid p+1$；阶三元在二次正规化子商上平凡，所以不能移至外陪集。在原 $p$ 处，正的 $j$ 赋值给 $j=0$，在 $p\equiv1\pmod3$ 时为普通，与原超奇异型矛盾。因此 $U=1$，给 §1 的推论。

## 7. 来源及与已登记结果的关系

- [原二十七级稿](../notes/2026-12-06-level-twenty-seven-traces-and-the-original-denominator-exponents.md)，8f4d17761eb8b593a61f284d3348e308031fc8f8。本文把避开全部坏支撑的有限附域及 $q=p$ 分支写成完整证明。
- [Lemos，官方全文](https://link.springer.com/article/10.1007/s00209-018-2189-8)，Theorems 1.3、1.4：分别排原有理循环同源与另一个素数的分裂 Cartan 正规化子情形。
- [Lagarias–Montgomery–Odlyzko 原文](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46605/222_2005_Article_BF01390234.pdf?sequence=1)，Theorem 1.1，原刊第272页：使用无条件、对所指定共轭类的最小素数幂界。
- [Baran，三级与九级参数原文](https://arxiv.org/abs/0801.4693)；一般级的亏格公式见 *Normalizers of non-split Cartan subgroups, modular curves, and the class number one problem*，[DOI](https://doi.org/10.1016/j.jnt.2010.06.005)。
- [Balakrishnan–Betts–Hast–Jha–Müller，2025 作者稿](https://arxiv.org/abs/2501.07833)，Theorem 1.3；具体秩 §3.2、精度 §2.7、局部解认证 §3.7、全点拉回 §3.8。

[R2006](R2006-original-level-nine-traces-genus-two-twists-and-discriminant-power-bounds.md) 保留了同商九级的属二、属七几何与更细固定幂类结论；本文不重计那些固定输入的有限性。R1837、R1325 在各自更准确分支已经有较强的原界，仍照原量词使用。本文新增的是覆盖全部原 $p$ 与任意有理分子的二十七级迹分类、准确的 $U,V$ 支撑，以及允许变化原商域的幂界。要完成课题仍须消去这些原参数，或另给覆盖全部原点的排除。
