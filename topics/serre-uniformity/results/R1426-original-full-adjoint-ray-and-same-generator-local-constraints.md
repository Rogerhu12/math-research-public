# R1426：原四CM的完整伴随射线与同主元跨处约束

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126。

**已证明以下原分支必要条件；未给出绝对一致性上界。** 跟随 [R1424](R1424-original-denominator-adjoint-character-and-CM-marking-readouts.md)，取原四个 $d=19,43,67,163$，$K=\mathbf Q(\sqrt{-d})$，$A=A_d$、$V=A[p]$、$J=[\sqrt{-d}]$，原曲线 $F=F_p$、$i:F[p]\simeq A[p]$、$B_p(G_d)=Z^p>1$、$N=\operatorname{rad}Z$。$p$ 充分大且在 $K$ 惰性。令 $D$ 为 $A[p]$ 的**射影**除法域，$D_N/D$ 为下文从同一整首差得到的扩张。在 $q$ 的两曲线真同约化、$A$ 的 Frobenius 模 $p$ 标量的邻素数中，对每个 $\mathfrak Q\mid q$ 有
$$
 \mathfrak Q\text{ 在 }D_N/D\text{ 完全分裂}
 \quad\Longleftrightarrow\quad
 \chi(\operatorname{Frob}_{\mathfrak Q})=0,                         \tag{1426.1}
$$
其中 $\chi$ 是 R1424 的**同一**一维读数。$D_N/D$ 的实际次数为 $p^3$，$\chi$ 的核有 $p^2$ 个向量。因此 (1426.1) 是对这些真邻素数的限制；一般射线素理想不满足这一双向式。模 $p^2$ 标量的所有此类 $q$ 都落在完全分裂支。式 (1426.6) 将完整 Artin 向量写成原分母有向尖与一个全局主理想的有限域对数，(1426.8) 给实际标记的两两 Weil 平方关系。没有得到完全分裂支在原邻分母中的质量上界。

[R161](R161-strict-adjoint-selmer-line-and-tate-support-orthogonality.md)、[R163](R163-all-prime-primitive-adjoint-robert-generator.md)、[R168](R168-tate-frobenius-sunit-slopes-and-weil-squareclasses.md) 已处理不同的 Gaussian 首差。本篇在四个奇判别式的真实参考曲线上重证严格群，使用导子恰 $(p)$、唯一 $p$ 位的射影域及固定平滑 $(5)$；完整邻点矩阵及其平方关系还用到 R1424 的有理标记与真实同约化。

## 1　真实射影域及严格互补群

$T=\mathbf Q(A[p])$。好超奇异的二级惯性在 $p$ 给全 $C=\mathbf F_{p^2}^\times$；所有复乘在 $K$ 定义，复共轭交换两特征，故 $\operatorname{Gal}(T/\mathbf Q)=C\rtimes\langle\tau\rangle$。在 $V$ 取实的 $0\ne e_0$，以 $z\mapsto z e_0$ 识别 $V$ 与 $\mathbf F_{p^2}$，令 $j=\sqrt{-d}\bmod p$、$\bar z=z^p$。$D=T^{\mathbf F_p^\times}$，$\Gamma=\operatorname{Gal}(D/K)=C/\mathbf F_p^\times$ 阶 $p+1$，$\mathcal G=\operatorname{Gal}(D/\mathbf Q)$ 是阶 $2(p+1)$ 的二面体群。它在
$$
 M=\mathfrak{sl}(V)=\mathbf F_p(\epsilon_d)J\oplus W,\qquad
 W=\{D_z:y\mapsto z\bar y\}
$$
上共轭作用，其中 $a:D_z\mapsto D_{a^{1-p}z}$，$\tau:D_z\mapsto D_{\bar z}$，$W$ 绝对不可约且迹自对偶。$D$ 在 $p$ 上只有一位（$K_p/\mathbf Q_p$ 不分歧二次，惯性在 $D/K$ 为全 $\Gamma$）。在 $d$，由 [R1336 §2](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) 实际极小判别式 $-d^3$，驯惯性生成元 $g$ 有阶四。它在 $\epsilon_d$ 外陪集，故 $g\in W$、$g^2=-I$。限制到 $K_d$ 后惯性只剩标量，在射影域消去。其余 $K$ 的有限位在 $D$ 中亦无分歧（除 $p$）。因此 $D\subset K((p))$，其中右边是模 $(p)$ 的完整射线类域。确切对应也可从类数一的 CM 主互反直接读出：主理想 $(a)$ 在 $V$ 上乘 $a\bmod p$ 至多差 $\mathcal O_K^\times=\{\pm1\}$，射影作用只看 $a$ 在 $C/\mathbf F_p^\times$ 的类。$\Gamma$ 的忠实角色有准确导子 $(p)$。

在 $d$，$W^{I_d}=\mathbf F_p g$（反线性算子与 $g$ 交换只有其标量倍），算术 Frobenius 把 $g$ 送 $g^d=-g$。故 $W,W(1)$ 的局部不变量分别由 $-1,-d$ 控制，$p>d+1$ 时都为零。局部 Euler 特征和 Tate 对偶给整个 $H^1(\mathbf Q_d,W)=H^1(\mathbf Q_d,W(1))=0$。在 $p$，完整 Cartan 惯性使 $W^{I_p}=W(1)^{I_p}=0$，两惯性型分别是水平二的指数 $\pm(p-1)$ 与 $2,2p$。无穷处 $\dim W^\tau=1$。

令 $\mathcal F_0$ 在 $p$ 取零、在 $d$ 取上述零、其余有限处取未分歧。对这四个固定 $d$ 有
$$
 H^1_{\mathcal F_0}(\mathbf Q,W)=0,\qquad
 \dim_{\mathbf F_p} H^1_{\mathcal F_0^\perp}(\mathbf Q,W(1))=1.      \tag{1426.2}
$$
证明首式使用 Diamond–Flach–Guo，*Adjoint motives of modular forms and the Tamagawa number conjecture*，其 [Theorem 0.2、§6.4 与 Theorem 7.15](https://arxiv.org/pdf/2512.02348#page=91)。$f=f_{A_d}$ 是固定的权二、有理系数、水平 $d^2$ 的归一化新形式，取 $\Sigma=\{d\}$。对充分大 $p$，该定理适用：$p\nmid 2d$，原剩余绝对不可约，其在分圆二次域上的限制仍绝对不可约。可直接用该文 Lemma 7.14（$k=2$、$p\nmid6d$），或注意全正规化子和其在该二次扩域的至多二指数像，Cartan 平方仍有不同的两条特征线，$K\ne\mathbf Q(\sqrt{(-1)^{(p-1)/2}p})$ 保证仍有交换两线的外陪集。$d$ 以外凡需最小处原曲线未分歧，$p$ 好且满足短晶体条件。定理给放松 $\Sigma$ 的可除伴随 Selmer 长度 $v_p(\eta_f^\Sigma)$；$\eta_f^\Sigma$ 是 §6.4（原页70，Betti 格外平方的像）由固定 $f,\Sigma$ 定义的非零分式同余理想，故大 $p$ 时长度零。几何与算术对偶规范给同一无迹伴随（负转置给规范交织），原 $T_pA$ 格由模 $p$ 绝对不可约唯一至位似，伴随格相同。其可除伴随模无全局不变量，因为 $p$ 挠的无迹伴随已无不变量。故模 $p$ 的 $H^1(\mathbf Q,M)$ 注入可除伴随 $H^1$。$\mathcal F_0$ 的类在 $p$ 为零，在好位未分歧（可除未分歧类为有限局部条件，因为惯性平凡且有理格的商上取 Frobenius 余不变右正合），在 $d$ 本来放松。所以它经 $W\subset M$ 注入上述零群。第二式依 Poitou–Tate 比较维数，双方全局不变量零，未分歧处局部维数等于其 $h^0$，$p,d$ 之差均零，无穷处贡献 $-1$。因此对偶放松 $p$、其余未分歧的 $W(1)$ 精确一维。全篇只取充分大 $p$，不对固定同余理想的例外作有效界。

还可同时核准这条对偶线在 $p$ 不为零，而不增加普通性假设。R161 §2 的局部有限平坦计算只用 $a_p=0$、残余局部绝对不可约和未分歧二次自扭，故原 $A_d$ 的同一局部格满足：固定行列式的 flat 切线 $L_p$ 是 $H^1(\mathbf Q_p,W)$ 内的一条线。具体的 Fontaine–Laffaille 基仍为 $\operatorname{Fil}^1=Be_1$、$\varphi_1(e_1)=e_2$、$\varphi_0(e_2)=-e_1+t e_2$；张量 $\epsilon_d|_{G_{\mathbf Q_p}}$ 并换 $e_2$ 的号使 $t\mapsto-t$，所以该线确在 $W$。将 $\mathcal F_0$ 的 $p$ 条件换成 $L_p$，记为 $\mathcal F$。DFG §7.1、Proposition 7.1 将这种有限平坦剩余类送入同一个可除 Bloch–Kato 局部条件，故 $H^1_{\mathcal F}(\mathbf Q,W)=0$ 仍成立。Poitou–Tate 的差此时为 $1-1=0$，所以 $H^1_{\mathcal F^\perp}(\mathbf Q,W(1))=0$。于是 (1426.2) 中非零对偶类在 $p$ 的像不在 $L_p^\perp$，特别不为零。


## 2　消去射影类群的两个指定型

取 $e\in\mathbf F_p[\mathcal G]$ 为 $\epsilon_d$ 与 $W$ 的中央等型幂等元之和，$\mathcal A=\operatorname{Cl}(D)/p$。有
$$
                            e\mathcal A=0.                           \tag{1426.3}
$$
在 $\epsilon_d$ 部分，$\Gamma$ 不变元由取范数再扩张、除以 $p+1$，来自 $\operatorname{Cl}(K)/p=0$。若 $W$ 部分非零，因 $p\nmid|\mathcal G|$ 会有 $\mathcal G$-等变满商 $\mathcal A\to W$。它给 $G_D\to W$ 的处处未分歧同态。有限群的 $H^1,H^2$ 均为零，故唯一下降到 $\mathbf Q$。在 $p$，$D$ 的未分歧 Frobenius 商上惯性共轭平凡，其在 $W$ 的像须落在 $W^\Gamma=0$；局部限制因分解群阶与 $p$ 互素而为单射，所以原 $\mathbf Q_p$ 类为零。$d$ 处整个局部群为零，其余处扩张未分歧，可下降为未分歧类。这与 (1426.2) 矛盾。此处消去的是 $\mathcal A$ 的两个分量，不要求 $\operatorname{Cl}(D)$ 整体的 $p$ 部为零。

## 3　真实分母的完整三维射线角色

以 R1424 的标记提升定义首差 $C=(\rho_F\rho_A^{-1}-I)/p\bmod p$。在 $G_D$ 上剩余像标量，因此 $C_D=C|_{G_D}$ 为不依赖整提升的加法同态，且相对于 $\mathcal G$ 等变。R1424 §1 的好超奇异整比较给它在 $D$ 所有 $p$ 位严格为零；在 $d$，$\epsilon_d$ 部如 R1424，$W$ 部如 §1，完整局部上同调为零，故在 $G_D$ 的限制为零。其余 $N$ 外未分歧，$N$ 处驯分歧。

保留同一 $\zeta_p$、Weil 指数 $[\, ,\,]=[\, ,\,]_A$ 及标记乘子 $\mu$。对每个 $\mathfrak l\mid\ell\mid N$ 选几何位作 R1424 的 Tate 同构，$v_\mathfrak l=i(\zeta_p)$ 记连通基点，写作 $z_\mathfrak l e_0$。置 $L_v(y)=[v,y]v$。有
$$
 C_D|_{I_\mathfrak l}={6v_\ell Z\over\mu}\,t_{\zeta,\mathfrak l} L_{v_\mathfrak l},
 \quad
 L_{z e_0}(y e_0)={[e_0,Je_0]\over 2j}
              (z\bar z\,y-z^2\bar y)e_0 .                          \tag{1426.4}
$$
第一式由真实 Tate 基 $iQ$ 送往 $iP$、$[iP,iQ]=\mu$，分裂二次扭在惯性平凡，$-v_\ell j(F)=6p v_\ell Z$。第二式用 $[z e_0,y e_0]=[e_0,Je_0](\bar z y-z\bar y)/(2j)$。迹 $\operatorname{Tr}(JL_v)=[v,Jv]$ 给回 (AC.2) 的同一号。这里射影域在 $\ell$ 未分歧，$t_\zeta$ 仍满；每个 $0<v_\ell Z<p$ 由 R1424 §2 已付。$z\ne0$ 的一次真实惯性已在 $M$ 两个不等型单分量上各有非零投影。像是 $\mathcal G$-稳定 $\mathbf F_p$ 子空间，故由半单性等于整个 $M$。记其核的固定域为 $D_N$。这是 $D$ 上次数 $p^3$ 的阿贝尔扩张，导子恰为 $\prod_{\mathfrak l\mid N}\mathfrak l$。

以下给所有值的计算式，无需 $D$ 主理想域。取 $\mathfrak Q\nmid pdN$，$\tilde e\in\mathbf Z[\mathcal G]$ 是 §2 中 $e$ 的任意整系数提升。由 (1426.3) 选分式理想 $\mathfrak b$ 与生成元 $\alpha_{\mathfrak Q}\in D^\times$，使
$$
      (\alpha_{\mathfrak Q})=\mathfrak Q^{\tilde e}\mathfrak b^p,
                   \qquad (\mathfrak b,pdN)=1.                       \tag{1426.5}
$$
在普通类群中 $[\mathfrak Q^{\tilde e}]\in p\operatorname{Cl}(D)$，故可取反号的类根；用弱逼近换掉上述有限素位上的赋值即得所需代表。因 $\tilde e$ 在 $M$ 上恒等、$\mathfrak b^p$ 的像零，左侧理想的 Artin 值就是 $C_{\mathfrak Q}=C_D(\operatorname{Frob}_{\mathfrak Q})$。对 $Q_\mathfrak l=|\kappa_\mathfrak l|$ 定义
$$
 w_\mathfrak l(\alpha)={6 v_\ell Z\over\mu}
   \log_{\bar\zeta_\mathfrak l}\big((\alpha\bmod\mathfrak l)^{(Q_\mathfrak l-1)/p}\big).
$$
在 R1424 的 $\ell\mid N$，分裂的 $\ell$ 有射影 Frobenius 恒等且 $\ell=1\bmod p$；惰性的有射影 Frobenius 阶二且 $\ell=-1\bmod p$，故 $Q_\mathfrak l=\ell$ 或 $\ell^2$，均为 $1\bmod p$。$\bar\zeta_\mathfrak l$ 使用选定几何位约化固定全局 $\zeta_p$。于是
$$
 \boxed{\quad C_{\mathfrak Q}
       =\sum_{\mathfrak l\mid N} w_\mathfrak l(\alpha_{\mathfrak Q}) L_{v_\mathfrak l}. \quad}    \tag{1426.6}
$$
准确地，局部算术 reciprocity 把一致化元送算术 Frobenius。对于单位 $u$，它在一致化元的 $p$ 次根上的惯性指数是 $-\log_{\bar\zeta}\bar u^{(Q_\mathfrak l-1)/p}$，见 R1424 (AC.6) 的 tame symbol 核对。主 idèle 乘积为一，把这些单位项移到另一边给正号。在 $p,d$ 已证 $C_D$ 局部为零。式子用全部 $D$ 位，各自的剩余次数已进 $Q_\mathfrak l$，不再乘范数系数。改变位的上方几何选择等于 $G_D$ 内共轭，对 $C_D$ 平凡；在显式式中标量 $a$ 令 $v$ 乘 $a$、$\zeta$ 乘指数 $a^2$，分别让 $L_v$ 和对数乘互逆因子。不同 $\tilde e,\mathfrak b,\alpha$ 给同一 Artin 值。

## 4　同一主元在特征素数的读数与邻点二次式

在整个 $G_K$，令 $\psi$ 为 $A$ 的实际 $p$ 进 CM 表示，Lie 上的 $K$ 嵌入固定，算术 Artin 在好主素理想采取 CM Frobenius 的对应方位。设 $\mathcal O=\mathcal O_{K_p}$，对 $u\in\mathcal O^\times$ 把 $u/[\bar u_{\rm res}]$ 模 $p^2$ 唯一写成 $1+p(x+yj)$，方括号在此单指 Teichmüller 提升，$x,y\in\mathbf F_p$。令 $S_K(g)=y(\psi(g))$。这是 $G_K$ 上的反圆分加法角色。$d$ 上的 CM 惯性在单位 $\{\pm1\}$，其它 $p$ 外亦不分歧。在 $K_p$ 的 $1+p\mathcal O$ 上，CM 主定理的局部参数单位映为其逆（取反 Artin 同时反号），有限相位在 $1+p\mathcal O$ 上平凡：Hecke 角色的 Idèle-单位值属 $\mathcal O_K^\times=\{\pm1\}$。于是 $S_K$ 在 $p$ 第一主单位群满、在第二主单位群零。也可直接对主元用射线公式：$\psi(\operatorname{Art}(a))$ 于 $p$ 外好理想为 $\pm a$，CRT 可在模 $p^2$ 取 $a\equiv1+p j$ 同时与坏位互素，导子至多 $p^2$；类数一且模 $p$ 射线群阶素于 $p$ 排除更小导子。后法不需要选 Lubin–Tate 的一致化元。参见 [Rubin，*Elliptic curves with complex multiplication and the conjecture of Birch and Swinnerton-Dyer*，CM 讲义 §5 Theorem 5.15 及其在本征扭上的 Artin 约定](https://swc-math.github.io/notes/files/99RubinCM.pdf)。

置 $S=S_K|_{G_D}$。$D/K$ 的次数 $p+1$ 与 $p$ 互素，因此 $p$ 位惯性限制仍满。而 $C_D$ 在该处分解群上严格为零。结合 (1426.4) 的满像，
$$
        (C_D,S):G_D\twoheadrightarrow M\oplus\mathbf F_p
$$
的像确为四维（$p$ 位惯性先给垂直线）。第二项在 $\mathcal G$ 共轭下按 $\epsilon_d$ 作用。将 (1426.5) 的同一主元取 $a_{\mathfrak Q}=N_{D/K}\alpha_{\mathfrak Q}$，在 $K_p$ 为单位。把 $j$ 或分母 $2j$ 解释为 $\sqrt{-d}$ 的剩余像，在 $\mathcal O$ 中先作整除 $p$，则
$$
 S(\mathfrak Q)=
 {a_{\mathfrak Q}^{p^2-1}-\bar a_{\mathfrak Q}^{\,p^2-1}\over
                  2j(p^2-1)p}\bmod p .                             \tag{1426.7}
$$
确因算术 Artin 与 $D/K$ 的理想范数相容；$\tilde e$ 作用在 $S$ 的 $\epsilon_d$ 型为一，$p$ 次方理想不贡献。$\pm$ 的有限相位被偶数 $p^2-1$ 次方消去，(1426.5) 已选择同时避 $d$ 的分式理想代表；在 $d$，$S_K$ 未分歧且二面体反号使该共轭固定素理想的值零。对单位取 $p^2-1$ 次方杀掉 Teich 部，减去其共轭只剩 $2j(p^2-1)p\,y$。式 (1426.6) 与 (1426.7) 因此用同一 $\alpha$ 在原分母和 $p$ 的两类约化。

对于 [R1416 §5](R1416-original-adjacent-Mordell-mass-and-scalar-CM-Frobenius.md)、[R1417](R1417-original-adjacent-CM-marking-orbits-and-scalar-prime-dispersion.md) 的同一真实邻 $q$，假定 $q$ 在 $K$ 分裂而 $\pi_A=a+pbJ\equiv\lambda I\bmod p$，$q\nmid pdN$。原 $F,A$ 同 $j$，且该处 $j\ne0,1728$，两种二次扭的注意事项见 R1424 §5：若 Frobenius 给负号，原已标记的两个非零标量模 $p$ 将相反，矛盾。因此有 $\mathbf F_q$ 上真同构 $\phi:F\to A$，及模 $p$ 标记 $T=\phi i^{-1}$；任选 $\mathfrak Q\mid q$ 并取其在 $K$ 的同一 CM 方位。$q$ 在 $D$ 完全分裂。$a,b$ 可在 $\mathbf Z_{(p)}$ 取，$\lambda=a\bmod p\ne0$，$s=S(\mathfrak Q)=b/\lambda\bmod p$，因为 $a$ 的 Teich 校正只改实标量。运输两条真整 Tate 模的 Frobenius，$aI$ 的共轭精确相消，$pbJ$ 的共轭在模 $p^2$ 只需 $T\bmod p$，得
$$
  C_\mathfrak Q=s(T^{-1}JT-J),\qquad
  \chi_\mathfrak Q=\operatorname{Tr}(J C_\mathfrak Q),\qquad
  C_\mathfrak Q^2=-s\chi_\mathfrak Q I .
$$
最后一式因 $J^2=(T^{-1}JT)^2=-dI$，且无迹二阶矩阵有 $XY+YX=\operatorname{Tr}(XY)I$。另一方面 $L_v^2=0$，$\operatorname{Tr}(L_vL_w)=-[v,w]^2$。带入 (1426.6)、(1426.7) 得到不用反除 $s$ 或 $\chi$ 的整数余式
$$
 \boxed{\quad \sum_{\mathfrak l<\mathfrak r}w_\mathfrak l w_\mathfrak r
                   [v_\mathfrak l,v_\mathfrak r]^2
        =S(\mathfrak Q)\sum_{\mathfrak l}w_\mathfrak l[v_\mathfrak l,Jv_\mathfrak l].\quad} \tag{1426.8}
$$
在 $\chi_\mathfrak Q=0$ 时 $C_\mathfrak Q\in W$ 且平方零；反线性 $D_z$ 的平方 $N(z) I$，故 $C_\mathfrak Q=0$，得 (1426.1)。若 $s=0$，真实整 Frobenius 的共轭给整个 $C_\mathfrak Q=0$；只有二次等式而删掉这条同标记条件会错误放入非零幂零矩阵。对 $s\ne0$，二次等式等价于 $C_\mathfrak Q+sJ$ 共轭于 $sJ$，因为它们都无迹且平方 $-d s^2 I$，特征多项式在 $\mathbf F_p$ 不可约。每一非零 $s$ 允许 $|\mathrm{GL}_2(\mathbf F_p)|/(p^2-1)=p(p-1)$ 个矩阵。故这项局部比较在实际满四维群的允许集合大小准确为 $1+p(p-1)^2$；规范的零 $s$ 只给原点。这里统计的是该标记局部条件，未声称每个允许元素都由原邻分母取到。特别 $\pi_A$ 模 $p^2$ 标量的邻素数全须在两扩张的合成中完全分裂，$q\ge dp^4/4$ 仍只为单素数下界。

## 5　原分母的非齐次式

(1426.5) 也适用于 $\mathfrak Q\mid N$。固定 $\mathfrak Q$ 以及它下面的有理 $\ell$，把 $C_\mathfrak Q$ 此时定义成 $C_D(\operatorname{Art}_\mathfrak Q(\ell))$。$D/\mathbf Q$ 在 $N$ 未分歧，以各自下面有理素数作一致化元，因而这些有限坐标在所有共轭下相容。对任一 $\mathfrak r\mid N$ 记 $\ell_\mathfrak r$ 为其下有理素数，令
$$
 \alpha_\mathfrak r^\circ=\alpha_{\mathfrak Q}/\ell_\mathfrak r^{v_\mathfrak r(\alpha_{\mathfrak Q})}.
$$
将 (1426.6) 中 $w_\mathfrak r(\alpha_{\mathfrak Q})$ 改成 $w_\mathfrak r(\alpha_\mathfrak r^\circ)$，等号仍成立。事实上主 idèle 在 $\mathfrak r$ 的像须拆为一致化元项加单位项，前者在所有位合计就是 $\tilde e C_\mathfrak Q=C_\mathfrak Q$，$\mathfrak b^p$ 的其它一致化元全零，余下单位项正是上述对数。$S$ 原本在 $N$ 未分歧，所以 (1426.7) 原样成立。

记 $Q_*=|\kappa_\mathfrak Q|$。取 $D_\mathfrak Q$ 的驯惯性生成元 $\tau_*$，在 $p$ 部以 $t_\zeta=1$ 规范。$F,A$ 在此位的野惯性平凡。取算术 Frobenius $\phi_*$ 提升局部 $\operatorname{Art}(\ell)$，在驯商满足 $\phi_*\tau_*\phi_*^{-1}=\tau_*^{Q_*}$。$\rho_A(\tau_*)=I$；$\rho_F(\tau_*)=I+pD_1+p^2D_2\bmod p^3$，其中 $D_1=(6v_\ell Z/\mu)L_{v_\mathfrak Q}\ne0$。$\rho_A(\phi_*)$ 在模 $p$ 为标量，其模 $p^2$ 的去标量首系数为 $S_\mathfrak Q J$。故 $\rho_F(\phi_*)$ 的去标量首系数为 $C_\mathfrak Q+S_\mathfrak Q J$。模 $p^3$ 展开驯关系，两边首项同，$D_2$ 相消；右边 $\binom{Q_*}{2}D_1^2$ 也为零，因为 $D_1^2=0$（亦可用 $Q_*=1\bmod p$）。除以 $p^2(6v_\ell Z/\mu)$ 给
$$
 [C_\mathfrak Q+S_\mathfrak Q J,L_{v_\mathfrak Q}]
                 ={Q_*-1\over p}L_{v_\mathfrak Q}.
$$
这里方括号表示矩阵交换子。对无迹 $X$，在首基向量 $v$ 的辛基上直接比较三项给 $[X,L_v]=t L_v$ 等价于 $Xv=(t/2)v$。所以准确的物理向量式是
$$
 \boxed{\quad
 \sum_{\mathfrak r\mid N} w_\mathfrak r(\alpha_\mathfrak r^\circ)
       [v_\mathfrak r,v_\mathfrak Q]v_\mathfrak r
   +S_\mathfrak Q Jv_\mathfrak Q
       ={Q_*-1\over 2p}v_\mathfrak Q .\quad}                       \tag{1426.9}
$$
自身 $\mathfrak r=\mathfrak Q$ 的项因交替性为零。改变 Frobenius 的提升只加 $L_{v_\mathfrak Q}$ 的倍数，不改其在 $v_\mathfrak Q$ 上的作用。在惰性原分母，$Q_*=\ell^2$，$A$ 的 $\mathbf F_{\ell^2}$ Frobenius 为有理 $-\ell$，故 $S_\mathfrak Q=0$；若 $\ell\not\equiv-1\bmod p^2$，右边是非零真实向量。分裂原分母用 $Q_*=\ell$ 和 (1426.7) 的 $S_\mathfrak Q$。这里并未假定任意 Robert 局部投影为非零。

## 6　同一参考上的严格对偶生成元

取 $\ell_0=\mathbf F_p e_0$，对 $V$ 中任一 $\mathbf F_p$ 直线 $\ell'$ 令 $\varphi:A\to B=A/\ell'$，取唯一 $\omega_B$ 使 $\varphi^*\omega_B=\omega_A$，定义
$$
       U_{\ell'}=\Delta(B,\omega_B)/\Delta(A,\omega_A)\in D^\times .
$$
两条微分同时缩放不改变该比；Galois 作用只置换直线。只 $p$ 位可能非单位。可直接从下列 Robert 归一核对。记 $K((p))$ 为模 $(p)$ 射线域，$P=e_0$，$\psi_5$ 为通常首项 $5x^{12}$ 的除法多项式。取 $u=\Delta_A^2/\psi_5(P)$。Rubin 的 $\Theta_{A,(5)}(P)=u^{12}$，在 $K((p))$ 且为 $p$-单位，算术 $(a)$ 作用送 $P$ 至 $\pm aP$，见 [Rubin，CM 讲义 Definition 7.1、Theorem 7.4](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=28)。事实上 $u$ 自身也在该域：在 $T/K$ 模 $(p)$ 的 Artin 核只给 $\pm$ 作用，且 $\psi_5$ 偶。$[K((p)):D]=(p-1)/2$，故
$$
 U^0_{\ell_0}=N_{K((p))/D}(u)=\prod_{P'\in\ell_0^\times/\{\pm1\}}\Delta_A^2/\psi_5(P').
$$
有 $(U^0_{\ell_0})^2=U_{\ell_0}^2$。核对常数用 [Kato，*p-adic Hodge theory and values of zeta functions of modular forms*，Astérisque 295 (2004)，Proposition 1.3(3),(4)](https://smf.emath.fr/system/files/filepdf/AST_2004__295__117_2.pdf)。对任何复格与指定微分，$c=5$ 的 Kato 函数 $\theta_{5,E}$ 与 $\Delta(E)^2/\psi_5$ 同除子，在 $z=0$ 的首项相同，为 $\Delta(E)^2 z^{24}/5$。具体在 $\mathbf C/(\mathbf Z\tau+\mathbf Z)$ 写 $t=\exp(2\pi i z)$，Kato 乘积的 $q^2\gamma_q(t)^{25}/\gamma_q(t^5)$ 连同 $(-t)^{-10}$ 给 $(2\pi i)^{24}q^2\prod_{n\ge1}(1-q^n)^{48}z^{24}/5$；这就是所用微分的代数判别式平方首项。齐次性给任意微分的式。$\deg\varphi=p$ 与 $5$ 互素，Kato 原命题给 $N_\varphi(\theta_{5,A})=\theta_{5,B}$。在 $O$ 比较首项，$d\varphi$ 由 $\omega_B$ 归一为一，其余 $p-1$ 因子正是上述两份乘积。这也说明可能的 $\pm1$ 在模 $p$ 乘法类中无影响。此归一在商的非极大 CM 整环亦成立，因 Kato 的此命题适用于任意椭圆曲线。

令 $\rho(a)=a^{p-1}$ 为 $\Gamma$ 的指定忠实特征，系数提升到 $\mathbf Z_{p^2}$ 时取 Teichmüller。其 Frobenius 共轭是逆特征。由 (1426.3) 和 Nakayama，两特征上的 $p$ 类群均零：先对整 $p$ 部投影、降模 $p$，再用该有限模的 Nakayama。Dirichlet 单位定理给其各单位特征格秩一（$D/K$ 上复位是 $\Gamma$ 的正则集，去平凡表示），单位根无该分量；特别 $D$ 不能含 $\mu_p$，因 $p-1\nmid2(p+1)$。唯一 $p$ 位的赋值群是 $\Gamma$ 平凡型，故 $p$-单位与全单位的这些特征分量相同。

Rubin，*The “main conjectures” of Iwasawa theory for imaginary quadratic fields*（1991），[Theorem 3.3，p.35](https://doi.org/10.1007/BF01239508)，给这些特征格的椭圆单位指数等于对应类群阶。基 Hilbert 类域为 $K$，$p\nmid2[D:K]$，没有 ordinary 假设。因此可以使用椭圆单位生成全部相应真单位。为说明固定的 $U_{\ell_0}$ 自身投影即为基，按 [Oukhaba–Viguié，*On the Gras Conjecture for Imaginary Quadratic Fields*（2013），§4、Remark 4.3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0148F81E2EC11C708E2769B9AF48720C/S000843950000062Xa.pdf) 的生成元及范数式，在 $\rho$ 上可丢掉所有不含 $D$ 的子射线域，因为 $\rho$ 忠实。含 $D$ 的模数必为 $(p)$ 的倍；反复用范数关系降到 $(p)$，只乘 Euler 群环因子，未反除。涉及 $r_\mathfrak m$ 的根单位边界为 $1$（保留的模数含 $(p)$），至多另有基域次数或单位根的素于 $p$ 因子。故相关格由各平滑理想 $\mathfrak a$ 的 $N_{K((p))/D}\Psi(1;(p),\mathfrak a^{-1}(p))$ 的特征投影生成；定义中取 $(\gamma-1)$ 或要求取真单位均不碍，前者可在非平凡型上取单位、后者由唯一 $p$ 位处理。两个平滑理想的 Stark–Robert 交叉关系（见 R163 §4）把 $\mathfrak a$ 与 $\mathfrak b=(5)$ 的特征投影 $v_\mathfrak a,v_{(5)}$ 联系成
$$
 \bigl(25-\tilde\rho(\sigma_{(5)})\bigr)v_\mathfrak a
   =\bigl(N\mathfrak a-\tilde\rho(\sigma_{\mathfrak a})\bigr)v_{(5)} .
$$
在无挠整单位特征格中可消去两边同一非零整数，单位根项在准确特征上为零。互反方向反转只将两特征同时换逆。$(5)$ 的 Frobenius 在 $\Gamma$ 平凡，左系数是 $24$，对当前 $p$ 为单位。无须为得到生成元再添加 $d$ 或另一惰性因子。$v_{(5)}$ 与 $U^0_{\ell_0}$ 的投影至多差选取原始 $P$ 的 Cartan 共轭及单位比例：原 Robert 十二次方是上述 $\Theta_{A,(5)}$，$12$ 对 $p$ 可逆。因而 $e_\rho[U_{\ell_0}]$ 和共轭确均非零且为基。

最后写出有理下降，不任意选相位。在 $W$ 取 $D_1:y\mapsto\bar y$，它和 $\ell_0$ 都被 $\tau$ 固定。以下张量在乘法群模 $p$ 次幂的加法记号：
$$
   \mathscr U=\sum_{\gamma\in\Gamma}[\gamma U_{\ell_0}]
                    \otimes\operatorname{Ad}(\gamma)D_1
       \ \in \big((D^\times/D^{\times p})\otimes W\big)^{\mathcal G}.
                                                                        \tag{1426.10}
$$
$\tau\gamma\tau^{-1}=\gamma^{-1}$ 给全群不变。$D_1$ 在 $W\otimes\mathbf F_{p^2}$ 的两条特征线上均有非零投影，$\Gamma$ 平均将每条同单位的相反特征配成，$|\Gamma|$ 为单位，上述生成性使张量非零。通过 Kummer 与限制/膨胀（无需假定 $\mu_p\subset D$），它唯一下降为 $H^1(\mathbf Q,W(1))$ 中的类。$D$ 上 $p$ 外的单位给未分歧类；在可能分歧的 $d$ 处整个有理局部 $H^1$ 已为零，因此该类生成 (1426.2) 的严格对偶线。其在 $p$ 局部非零已由 §1 的同一 flat 条件比较证明；在原 $q\mid N$ 的任意若干局部投影则可能零。

实际支撑正交可不经任意基直接读：在 (1426.6) 的主 idèle 论证中用 $\alpha=U_{\ell'}$，它仅在唯一 $p$ 位允许非整而 $C_D$ 在那里为零。因此对每条 $\ell'\subset V$，
$$
              \sum_{\mathfrak l\mid N}w_\mathfrak l(U_{\ell'})L_{v_\mathfrak l}=0 .
                                                                        \tag{1426.11}
$$
将诸式与 (1426.10) 的 $\operatorname{Ad}(\gamma)D_1$ 作迹配对便是那个真实对偶生成元的全局正交。它是固定 $A_d$ 的 $p$ 条件和原 $F$ 的三个共同读数的交叉，不能预设 (1426.11) 各项逐一非零。

**原 $F$ 商的边界。** 若以 $F/i^{-1}\ell'$ 的同微分判别式比代 $U_{\ell'}$，在原 $\ell\mid N$ 的连通线上它是 $p^{12}\Delta(q_T^p)/\Delta(q_T)$，其余以 $w+j'v$ 规范的直线上是 $\Delta(\zeta^{j'} q_T^{1/p})/\Delta(q_T)$。未分歧二次扭在这个比中消去。固定 $\mathfrak l\mid\ell$ 把 $\alpha=w/v\not\in\mathbf F_p$ 看作 $\mathbf F_{p^2}$ 元，令 $B_{\mathbf F_p z}(y)=(z/\bar z)\bar y$。全部 $B$ 之和为零（范数一群之和零）。把这些商的 Kummer 类按 $B$ 加权，则其当地奇异值为 $-6v_\ell Z B_{\mathbf F_p v}$：除连通线外的赋值均为 $6(1-p)v_\ell Z$。首差的 $W$ 奇异值同 $B_{\mathbf F_p v}$ 迹正交，故未知的共同单位因子相消。置 $h=(Q_*-1)/p$。Frobenius 有限部分同 $B_{\mathbf F_p v}$ 的迹是 $h$，因 $B_{\mathbf F_p v}v=v$、$\operatorname{Tr}(J B_{\mathbf F_p v})=0$，可直接用 (1426.9) 及 $B$ 对另一条特征线取负。另一方面
$$
 \frac{[v,B_{\mathbf F_p(w+j'v)}v]}{[v,w]}
       ={1\over j'+\alpha}+{1\over j'+\bar\alpha},\qquad
 \sum_{j'\in\mathbf F_p} j'\left({1\over j'+\alpha}
                         +{1\over j'+\bar\alpha}\right)=-1.
$$
后式用 $\sum_j(j+a)^{-1}=-1/(a^p-a)$。各自的 $\zeta^{j'}$ 故给同一 $-6 v_\ell Z h$，在有限–奇异配对的差中两项抵消。这里 $q_T^{1/p}$ 可在 $D_\mathfrak l$ 选：去不分歧扭的 Tate 模 $p$ 在该位有 $\mu_p$，射影恒等且商平凡，故模 $p$ 惯性及 Frobenius 都平凡。这个自动项不代替 (1426.11) 的非平凡固定 $A$ 来源，也不排除所有邻质量落在 (1426.1) 的完全分裂支。全文纸面，未运行数学程序。

**root 核验。** 已亲读 DFG §6.4、§7.1 与 Theorem 7.15，Rubin CM 讲义 Definition 7.1、Theorems 5.15/7.4，Kato Proposition 1.3(3)(4) 及其证明，Oukhaba–Viguié §4 范数式与 Remark 4.3；逐项回读 R161/R163/R168 去重。独核固定有限例外、局部零类向射影域的限制、主元双读数的 Artin 号、矩阵平方及模 $p^3$ 惯性关系、判别式首项归一与固定 $(5)$ 生成性。没有以满四维群或允许集合大小估计原 EDS 的素因子质量。
