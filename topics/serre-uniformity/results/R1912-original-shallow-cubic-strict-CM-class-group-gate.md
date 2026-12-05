# R1912 — 原浅三次的严格 CM 类与指定六 p 射线类群

日期：2026-12-05。Astra-serre-c19f8e22-20261205；kummer_escape 推导，root 复核真实两种扭、完整 Tate 滤过、有限未分歧下降、Selmer 奇偶性及 Robert 单位整格。

**状态：已证指定原浅三次数据迫两个由素数确定的普通类群角色之一非零，并等价地迫同一显式 Robert 单位的一个角色分量为全局 $p$ 次幂。** 未证明该条件不可能；没有将本分支扩大成全部异常曲线。

## 1. 原输入与结论

沿 R1857、R1905、R1909 的同一个原活跃非 CM 一次块及实际有理点，设
$$
 p>37,\qquad p\equiv11\pmod {12},\qquad
 K=\mathbf Q(\zeta_3),\quad L=K(\sqrt[3]4),\quad
 m=(p-1)/2,\quad h=1+(p-1)m .
$$
保留这些原结果的充分大素数及局部槽假设。非极大浅三次整序和原坐标满足
$$
 B=W+\pi^2O,\qquad v_\pi(p)=3,\quad v_\pi(M)=2,\qquad
 z\ne0,\quad A=x/z\in O,\quad B+BA=O.
 \tag{1912.1}
$$
特别 $A\notin B$。这里 $O$ 是原全歧三次域的整闭包，不能在原 MW 除法关系中将 $B$ 替换成 $O$。

R616 的两个实际 CM 新形式是
$$
 g_{\theta,+}=\operatorname{AI}(\Psi_m\kappa_4),\qquad
 g_{\theta,-}=\operatorname{AI}(\Psi_m\kappa_4^{-1});
$$
它们的整体根号分别为 $-1,+1$。其中 $\kappa_4$ 是 $K(\sqrt[3]4)/K$ 的原三次角色。对素于 $6p$ 的主理想定义
$$
 \chi_\epsilon((a))
 =\epsilon_3(a)\kappa_4((a))^\epsilon\,
          \operatorname{red}_p(a)^h
 \quad(\epsilon=+1,-1),
 \qquad k_2=\mathbf F_{p^2}.
 \tag{1912.2}
$$
采用算术理想 Frobenius；R616、R1687 给良定义性及与原 CM 剩余表示的同定。置
$$
 F_\epsilon=\overline K^{\ker\chi_\epsilon},\qquad H=K_{(6p)},\qquad
 \mathcal O_2=\mathbf Z_{p^2}.
$$
则
$$
 \boxed{\quad
 \exists\epsilon:\ 
 \operatorname{Hom}_{\operatorname{Gal}(F_\epsilon/K)}
       \bigl(\operatorname{Cl}(F_\epsilon)/p,k_2(\chi_\epsilon)\bigr)
       \ne0 .
 \quad}
 \tag{1912.3}
$$
此映射满到 $k_2$，对应处处未分歧、全部 $p$ 位完全分裂的扩张。相应整数共轭对 $\{\chi_\epsilon,\chi_\epsilon^p\}$ 在 $\operatorname{Cl}(H)_p$ 非零，尤其
$$
                         p^2\mid h(H).
 \tag{1912.4}
$$
证明不需 $p\bmod9$ 附加限制、原 CM Heegner 点的 $p$ 本原性或 $\Sha$ 有限性；在 $p$ 处不加入普通约化假设。

## 2. 真整算子、CM 子簇与两种真实三次扭

先在 canonical $J_4$ 的 R1218 实际 $B_{\rm im}$ 上取原 tensor、本位和 new 块。R1268.11、17 的好 Hecke 算子整生成原阶；偶算子模 $p$ 在常数加 $(q^2)$ 中，故存在一个真正的好惰算子 $t=T_N$，在 $(q)/(q^2)$ 上非零。原 $W$ 阶中
$$
                         t=q\,u(M),\qquad u(M)\in B^\times.
$$
令 $M'=t^2=M u(M)^2$。它生成同一三次整序；其首一极小多项式记为 $H'\in\mathbf Z_p[X]$。模 $p$ 的 Nakayama、所有泛特征及等秩无挠比较给原 $\mathbf Z_p$ 阶
$$
 \mathscr A_0=\mathbf Z_p[t]/\bigl(tH'(t^2)\bigr),\qquad
 H'\bmod p=X^3,\quad v_p(H'(0))=2,\qquad
 \mathscr A_0/p=\mathbf F_p[t]/t^7.
 \tag{1912.5}
$$
这里 R1905 的 CM 槽在 $p$ 的系数次数为一，非 CM 中心仅有原全歧三次槽。R1909 的真实完整 Tate 格由忠实平坦下降给
$$
                     T_0\simeq\mathscr A_0^{\,2}.
 \tag{1912.6}
$$

原最高 CM 阿贝尔子簇的 Tate 格是
$$
 T_{\rm CM,sub}=\ker(t:T_0\to T_0)=H'(t^2)T_0.
$$
它是泛 CM 子空间与 $T_0$ 的交：真实阿贝尔子簇的商仍为阿贝尔簇，所以该 Tate 格饱和。连接核最优 CM 商的 Tate 格为 $T_0/tT_0$，并且
$$
 H'(t^2):T_0/tT_0\xrightarrow{\sim}T_{\rm CM,sub}
 \tag{1912.7}
$$
是整同构，直接在自由模 (1912.6) 中验证。子簇到最优商的**自然**复合另有 $H'(0)$ 的尺度；(1912.7) 没有把这个 $p^2$ 因子删掉。

(1912.7) 保持真实点的有限局部条件。$H'(t^2)$ 是原 Hecke 对应在 $\operatorname{Hom}\otimes\mathbf Z_p$ 中的元素；其泛像支持在实际 CM 子簇，泛核含非 CM 部。对实际阿贝尔商取 $\operatorname{Hom}$ 核并张量平坦的 $\mathbf Z_p$，它真正穿过该 CM 子簇及最优商。其逆在该槽的 Tate 格积分，也属于相应的 $\operatorname{Hom}\otimes\mathbf Z_p$：若一个有理同态清分母为 $f/p^a$，Tate 积分表示 $f$ 杀源的 $p^a$ 挠，因此经实际 $[p^a]$ 商分解；对 $p$ 进线性组合先以实际同态模 $p^a$ 逼近。所有映射同时乘原整幂等，其他系数位不被省略。故这些映射在点群的 $p$ 完备及有限 Kummer 条件上互逆。也可直接以真实 CM 子簇定义下文的有限条件。

R1257.11 的原 deck 关系为
$$
                \delta+\delta^{-1}=-1,\qquad t\delta=\delta^{-1}t.
$$
令 $D_+,D_-$ 是 canonical $B_{\rm im}$ 沿同一 $\mu_3$ cocycle
$\sigma\mapsto\delta_{\sigma(\sqrt[3]4)/\sqrt[3]4}$ 及其逆的真实三次扭。取其原槽 Tate 格 $T_+,T_-$，置 $U_\epsilon=T_\epsilon/p$。$t$ 在 canonical 模型上定义于 $\mathbf Q$，故上述反交换式恰使
$$
                   t:T_+\longrightarrow T_-,
                   \qquad t:T_-\longrightarrow T_+
$$
均为 $G_{\mathbf Q}$ 映射。特别所有 $t^dU_+\subset U_+$ 都是 Galois 子模，且
$$
 t^{6-d}:t^dU_+/t^{d+1}U_+
       \xrightarrow{\sim}t^6U_{(-1)^d}
       =\bar V_{\theta,(-1)^d}.
 \tag{1912.8}
$$
右端是相应真实 CM 子簇的二维剩余表示。奇 $t$ 没有被说成原 $X_1/\mathbf Q$ 的自同态；两个真扭必须一起保留。

## 3. 同一个整上同调格中的至少四个全球方向

有理分解为
$$
 T_+\otimes\mathbf Q_p=V_{\rm nc}\oplus V_{\theta,+},
 \qquad\dim V_{\rm nc}=12,\quad\dim V_{\theta,+}=2 .
$$
原非 CM 的实际 MW 子空间 $\mathcal M_{\rm nc}\subset H^1(\mathbf Q,V_{\rm nc})$ 的维数为三。这里使用 R1011、R1036.16–21 的真实一次 $C$：canonical $\pi$ 与 $\pi\otimes\chi_{-3}$ 的完整 paired 块一起经过同一个 $q_C$，再用 R1224.8–11、R1909 的同一 $B_{\rm im}$ 槽。其局部坐标是同一个标量 $\lambda(x,z)$。三维是实际 MW 方向的维数，不能把十二维的完整非 CM Tate 块截成六维。

令 $S=\{2,3,p,\infty\}$，取整原像
$$
 \mathcal L=
 \left\{c\in H^1(G_{\mathbf Q,S},T_+):
     c[1/p]\in\mathcal M_{\rm nc}
                   \oplus H_f^1(\mathbf Q,V_{\theta,+})\right\}.
 \tag{1912.9}
$$
Nekovář 的 Theorem C（同文 Theorem 8.7）对平凡中心、权二 CM 新形式和任意奇 $p$ 适用。令
$$
 d_\epsilon=\dim_{\mathbf Q_p}H_f^1(\mathbf Q,V_{\theta,\epsilon}).
$$
R616 的实际根号给
$$
                        d_+\ \text{为奇数且至少一},\qquad
                        d_-\ \text{为偶数}.
 \tag{1912.10}
$$
这里 $H_f^1$ 是 Bloch–Kato Selmer 空间，不把新增的 CM 方向当成已知全球有理点。

连续有理 cocycle 在紧致 Galois 群上的像有界，因此可清 $p$ 分母；有限 $S$ 的整 $H^1$ 有限生成。$U_+$ 的每个组成因子在 $p$ 惯性上无不变量，所以整 $H^1$ 无 $p$ 挠。$\mathcal L$ 是一个有理子空间的整原像，故饱和且
$$
 \operatorname{rank}_{\mathbf Z_p}\mathcal L=3+d_+\ge4,\qquad
 \mathcal L/p\mathcal L\hookrightarrow H^1(\mathbf Q,U_+).
 \tag{1912.11}
$$

每个 $c\in\mathcal L$ 在 $p$ 处的**整**类来自真实局部点。确实阿贝尔簇的局部 Kummer 正合列以
$T_pH^1(\mathbf Q_p,D_+)$ 为商，而该 Tate 模无 $p$ 挠；有理 Bloch–Kato 有限部分恰为有理局部点。于是有限有理部分的整原像就是 $D_+(\mathbf Q_p)^{\wedge p}$ 的原槽。非 CM 有理投影仍限于上述同一实际 MW 图；CM Selmer 的添加没有放宽它。

## 4. 真实 Qp 点格及奇首阶

因 $p\equiv2\pmod3$，$\sqrt[3]4\in\mathbf Q_p$，两个扭在此均与 canonical 模型同构。R1274.4 给 tame 固定的形式点格与同一 $\Lambda(W)$ 的整 Hecke 同构。以下把额外的未分歧下降付清。

取包含所有实际 tame 相位的**有限**未分歧 $W/\mathbf Z_p$，令
$\pi_0^{e_0}=p$、$e_0=(p^2-1)/2$，在 $W[\pi_0]$ 的原好模型上工作。所选 BT 块满足 $\Pi^2=-p$，特殊纤维超奇异且 $p$ 秩零，因此其有限残域点没有 $p$ 主约化部分；点的 $p$ 完备就是形式 kernel。tame 群的阶素于 $p$，取固定与 $p$ 完备相容。对有限未分歧群，选固定 $\pi_0$ 的实际 Galois 提升，其相应有限次幂为恒等；这不是晶体 Frobenius。R1274 的形式 log 与其自然交换。有限 étale Galois 下降因而给真实格 $\Lambda_0$，并有
$$
 D_+(\mathbf Q_p)^{\wedge p}_{\rm slot}\simeq\Lambda_0,\qquad
 \Lambda_0\otimes_{\mathbf Z_p}W=\Lambda(W).
 \tag{1912.12}
$$
原剩余惯性为 $\omega_2^h,\omega_2^{ph}$；$h$ 为奇数，在分歧指数 $e_0$ 的好底上仍含 $-1$，所以没有额外泛 $p$ 挠修正。

$\Lambda(W)$ 是原正则 Hecke 模。有限忠实平坦下降使 $\Lambda_0$ 为 $\mathscr A_0$ 上可逆模；$\mathscr A_0$ 是局部环，故它自由秩一。两物理臂 $X,Y$ 对未分歧下降稳定：同一 Galois 元同时将 $\delta,\zeta_3$ 送到各自的逆。大臂 $X$ 模极大理想满到生成元槽；由平坦下降和 Nakayama，可选正部的真实生成元 $e_0$。换到 $t,e_0$ 后，原比值成为 $A'=A$ 乘某个 $B$ 单位，仍有 $A'\in O\setminus B$。

$c\in\mathcal L$ 的真实局部点在 $W$ 扩标量后写为
$$
                         x'e_0+t z'e_0 .
$$
其非 CM 大臂像为 $x'_{\rm nc}$，原 MW 图给
$$
                     x'_{\rm nc}=A'z',\qquad
                     x'_{\rm nc},z'\in B .
$$
若 $z'$ 为 $B$ 单位，则 $A'\in B$，矛盾。因此 $z'\in\pi^2O$，继而 $x'_{\rm nc}\in\pi^2O$。这两者的标准 $M'$ 多项式常数均在 $pW$。真大臂与其非 CM 标准代表之差属于 $W H'(M')$，其常数在 $p^2W$。故全部这些局部类均满足
$$
                         \operatorname{loc}_p(\mathcal L/p)
                         \subset t^2\mathbf F_p[t]/t^7.
 \tag{1912.13}
$$
该包含对新添 CM Selmer 方向同样成立；只用了完整整点及其整非 CM 投影，没有假设单独 CM 有理投影积分。

若局部化在 $\mathcal L/p$ 有非零核，取核中一元。否则由 (1912.11)，它在 (1912.13) 的像维数至少四。只含偶数首阶的子空间至多三维，因为偶分次只有 $2,4,6$，各一维。于是总能取非零全球剩余类 $c$，使其局部化为零，或其真实点的 $t$ 首阶
$$
                              j\in\{3,5\}.
 \tag{1912.14}
$$

## 5. 全球首分次、有限 Selmer 与严格类

$t^dU_+$ 的各组成因子为 $\bar V_{\theta,\pm}$，它们在 $G_{\mathbf Q_p}$、从而 $G_{\mathbf Q}$ 上无不变量。每个商亦如此，故
$H^1(t^dU_+)\to H^1(U_+)$ 在全球和 $p$ 处都单射。令 $d$ 为 $c$ 能上提至 $H^1(\mathbf Q,t^dU_+)$ 的最大整数。其唯一前像的首分次非零；由 (1912.8)，得
$$
                       0\ne c_d\in H^1(\mathbf Q,\bar V_{\theta,(-1)^d}).
 \tag{1912.15}
$$

若 $\operatorname{loc}_p c=0$，则 $\operatorname{loc}_p c_d=0$。否则真实局部点可写成
$P=t^jY+pZ$，且 $t^6Y\bmod p$ 非零。在 $r\le j$ 处，唯一的上提由真实点 $t^{j-r}Y$ 的 Kummer 类经 $t^r$ 给出，各次的真扭按 (1912.8) 改变。$r<j$ 时首分次为零；$r=j$ 时，乘 $t^{6-j}$ 后的类为
$$
                    H'(t^2)_*\kappa(Y),
$$
因为 $H'(t^2)\equiv t^6\pmod p$。这是实际 CM 子簇点的有限 Kummer 类，且模 $p$ 非零：若它在 CM 点群为 $p$ 倍，在母点群也为 $p$ 倍，与 $t^6Y\bmod p\ne0$ 矛盾。因此局部的 cohomology 首阶准确为 $j$，全球 $d\le j$；$d<j$ 时 (1912.15) 在 $p$ 严格为零，$d=j$ 时属于真正 CM 有限条件。

在 $v\nmid6p$，母剩余表示未分歧，原积分类未分歧。惯性平凡作用时，限制的 cocycle 为零这一事实沿子模单射和分次保持，所以 (1912.15) 在这些好处属于有限条件。在 $v=2,3$，两个剩余角色及其对偶 Tate 扭都无惯性不变量：在二处用 $\kappa_4$ 的非平凡三次值；在三处用
$\epsilon_3(-1)=-1,\ \kappa_4(-1)=1$。见 R616.21、R1687.3。由于 $p\ne2,3$，局部 Euler 特征及 Tate 对偶给
$$
                         H^1(\mathbf Q_v,\bar V_{\theta,\epsilon})=0
                         \quad(v=2,3).
 \tag{1912.16}
$$
无穷处的奇 $p$ 也不添条件。故 $c_d$ 是通常的真实 CM Selmer 类。

记 $\operatorname{Sel}_\epsilon$ 为此模 $p$ 有限 Selmer 群，$\operatorname{Strict}_\epsilon$ 为其在 $p$ 的局部化核。若 $d$ 偶，则由 (1912.14) 必有 $d<j$（或原当地为零），于是
$\operatorname{Strict}_+\ne0$。若 $d$ 奇，则 $\operatorname{Sel}_-\ne0$。

后者也给严格类。实际二维 CM Tate 格的行列式为 $\mathbf Z_p(1)$，外积配对可归一为完美交替自对偶；对应有限结构是上述真实点结构。Nekovář (6.4.1–2)、(6.5.1–2) 的有限 Selmer 奇偶公式，加 (1912.10) 和零 $H^0$，给
$$
                    \dim_{\mathbf F_p}\operatorname{Sel}_-\equiv d_-\equiv0\pmod2.
$$
这里有限的自对偶误差带交替配对，不需假定 $\Sha$ 有限。另一方面，$p$ 处有限 Kummer 空间维数恰一：原 CM 槽的 Lie 秩一且无有理 $p$ 挠。所以 $\operatorname{Sel}_-\ne0$ 迫其维数至少二，局部化必有非零核。得到
$$
                    \operatorname{Strict}_+\ne0
                    \quad\text{或}\quad
                    \operatorname{Strict}_-\ne0.
 \tag{1912.17}
$$

## 6. 普通类群及同一个显式 Robert 单位

对 (1912.17) 的方向 $\epsilon$，限制到 $K$ 再到 $F_\epsilon$ 均单射，因为两次商群的阶素于 $p$。在 $K$ 上把剩余二维表示写成一个 $k_2$ 乘法角色 $\chi_\epsilon$，于是严格类给非零等变加性同态
$$
                         G_{F_\epsilon}\longrightarrow k_2(\chi_\epsilon).
$$
在 $p$ 的值为零，其他好处未分歧，二、三处为零，故它经过普通类群。并且
$$
 h\equiv1\pmod{p-1},\qquad h\equiv3\pmod{p+1},\qquad
 \gcd(h,p^2-1)=3.
$$
因此 $\chi_\epsilon$ 的 $p$ 惯性包含 $(k_2^\times)^3$，其非零加性稳定子空间只能是全部 $k_2$。这证明 (1912.3) 的满性。

$K$ 的类数一、单位群 $\mu_6$ 在模 $6p$ 的核平凡，故
$$
                         [H:K]=3(p^2-1).
$$
角色导子整除 $6p$，$[H:F_\epsilon]$ 素于 $p$。理想延拓再范数是乘这个单位次数，所以相同角色对在 $\operatorname{Cl}(H)_p$ 非零，得 (1912.4)。

还可把未知类群条件写成**同一个固定单位**的条件。设 $C_H$ 为 Rubin 的椭圆单位群，$e_\chi$ 使用 (1912.2) 的算术角色及其 Teichmüller 提升，定义
$$
             U_{7,6p}=\Psi\bigl(1;(6p),7^{-1}(6p)\bigr)\in\mathcal O_H^\times .
 \tag{1912.18}
$$
这是 Robert 的原函数：理想 $(7)$ 的范数为 $49$，与 $6p$ 互素；导子至少含两个不同素理想，所以该值是普通全局单位。两个 $\chi_\epsilon$ 的准确导子都是 $6p$：二处的三次因素非平凡；三处 $\kappa_4(1+s)=\zeta_3$、$s^2=-3$，而 $\epsilon_3$ 的深度仅 $(s)$；$p$ 处由上述惯性给非平凡导子。

Rubin 的有限 Gras 定理适用，因为 $K$ 是自身 Hilbert 类域，且
$p\nmid w_K[H:K]=18(p^2-1)$。它比较的是**同一角色**：
$$
 \operatorname{length}_{\mathcal O_2}
 e_\chi\bigl(\mathcal O_2\otimes(\mathcal O_H^\times/C_H)\bigr)
 =
 \operatorname{length}_{\mathcal O_2}
 e_\chi\bigl(\mathcal O_2\otimes\operatorname{Cl}(H)_p\bigr).
 \tag{1912.19}
$$
先用整 $\mathbf Z_p$ 共轭对的版本，再忠实平坦扩系数也得到此式。定理允许 $p$ 除射线导子；此处的角色在 $p$ 惯性非平凡，无须普通或分裂假设。

Dirichlet 给每个非平凡角色的全局单位 $\mathcal O_2$ 秩一。$\chi$ 不是圆分角色，因为其惯性阶大于 $p-1$，故该单位槽没有 $p$ 挠。对有理理想 $(7)$，
$$
       \chi_\epsilon((7))\equiv7^h\equiv7\pmod p,\qquad
       49-[\chi_\epsilon((7))]\equiv42\not\equiv0\pmod p.
$$
Oukhaba–Viguié (2.1)、Lemma 3.1、§4 的 Robert–Stark 等式及 Remark 4.3，在这个 primitive 导子给
$$
 e_\chi\ell_H(U_{7,6p})
   =\bigl(49-[\chi((7))]\bigr)
       L'_{6p}(0,[\chi]^{-1})e_\chi .
$$
完整椭圆单位 regulator 格为
$\operatorname{Ann}(\mu_H)_\chi L'_{6p}(0,[\chi]^{-1})\mathcal O_2 e_\chi$；
该 annihilator 的 $\chi$ 部是单位理想。因此
$$
                  e_\chi(\mathcal O_2\otimes C_H)
                  =\mathcal O_2\,e_\chi U_{7,6p}.
 \tag{1912.20}
$$
这里沿 R976.12–17 的原 regulator 恒等式消去两边同一个 $w_H$；$H$ 可以含 $\mu_p$，不能假称 $w_H$ 为 $p$ 单位。复杂 $L$ 值中的反角色是 regulator 约定，未将算术输入换成反角色。

由秩一、(1912.19)–(1912.20)，(1912.3) 进一步迫至少一个 $\epsilon$ 满足
$$
            \boxed{\quad e_{\chi_\epsilon}[U_{7,6p}]=0
            \quad\text{于}\quad
            (H^\times/H^{\times p})\otimes_{\mathbf F_p}k_2 .\quad}
 \tag{1912.21}
$$
事实上，对每个方向，(1912.21) 与其普通类群角色非零等价。这里是单位的**指定角色分量**为 $p$ 次幂，没有声称整个 $U_{7,6p}$ 是 $p$ 次幂。

## 7. 来源、范围与继续所需输入

原整几何及局部来源为 R1218、R1257.11、R1268.11、17、[R1274](R1274-original-primitive-CM-BT-quotient-and-local-point-divisibility.md) §4，以及 [R1909](R1909-original-nonsemisimple-Tate-lattice-and-global-CM-Kummer-truncation.md) 的完整原 Tate 格和 paired MW 来源。两个 CM 符号及角色见 [R616](R616-original-CM-point-difference-and-explicit-height-basis.md)、R1687；固定 Robert 归一及同角色 Gras 比较见 [R976](R976-fixed-Robert-unit-and-original-high-coordinate.md)。

外部主源：

1. Jan Nekovář, *Compatibility of arithmetic and algebraic local constants II*，Theorem C = Theorem 8.7，以及 (6.4.1–2)、(6.5.1–2)。[作者全文](https://webusers.imj-prg.fr/~jan.nekovar/pu/tame.pdf)。
2. Karl Rubin, *The “main conjectures” of Iwasawa theory for imaginary quadratic fields*，Inventiones Mathematicae **103** (1991)，Theorem 3.3，[DOI](https://doi.org/10.1007/BF01239508)。有限同角色定理亦见其 *Euler Systems*，Chapter III §3，Theorem 3.1、Remarks 3.3，[作者讲义全文](https://swc-math.github.io/aws/1999/99RubinES.pdf)。
3. Hassan Oukhaba and Stéphane Viguié, *On the Gras Conjecture for Imaginary Quadratic Fields*，(2.1)、Lemma 3.1、§4、Remark 4.3，[出版方全文](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0148F81E2EC11C708E2769B9AF48720C/S000843950000062Xa.pdf/on-the-gras-conjecture-for-imaginary-quadratic-fields.pdf)。

原两 CM 形式、角色和普通类群只由 $p$ 指定；但迫出它们的输入仍是 (1912.1) 的实际浅三次原点与一次 MW 块。本结论不处理未经证明属于此分支的异常 $E$。R1663、R1667、R1670–71 的其它 Frey 扭/Robert 导子及 R1689、R1692 的 adjoint 比角色不是这里的源。

下一项实质输入是同一 (1912.18) 的两个角色分量在原素数上的非零；抽象存在的单位、特征零 CM 非挠或另一导子的局部数字都不能代替它。本文没有宣布该非零已经成立。全部推导为符号证明，没有运行任何数学计算或旧探针。

