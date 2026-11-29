# R1385　原椭圆原函数的几何单值群、原标记三挠线与属四物理覆盖的完整提升

2026-11-29，Astra-serre-24b8836b-20261126。**已证明；root 与 O2 全文独立复核。** 取 [R1382](R1382-original-off-diagonal-zeta-cover-and-marked-weighted-trace.md) 的 $p=6k-1>37,\ m=(p-1)/2,\ E:V^2=U^3+v^2,\ v^2=-108,\ v^p=-v,\ Q=(0,v)$，以及原 $\omega=dU/(2V),\ d\Psi=\delta\omega,\ \delta\in\mathbf F_p^\times$。取几何底域 $K=\overline{\mathbf F}_p$。函数 $\Psi$ 在 $O$ 以外正则，在 $O$ 恰有 $p$ 阶极。记 $x=\Psi$，$X$ 为 $E\to\mathbf P^1_x$ 的几何正规闭包的光滑模型，$\tau_i:X\to E$ 为 $p$ 个标号，$P_i$ 为相应的泛点。下面分别确定这张原盖与实际源 $h^6=(V+v)/(V-v)$ 的完整几何群。后一源正是 R1376、R1380 的 $h=\eta^{-1}$；本文用 $h$ 表示函数，不用它表示微分。

## 1. 在原函数无穷处求惯性，并排除小群

$E\to\mathbf P^1$ 在有限点 étale，在 $O$ 处的不同指数为 $2p$。确实，局部目标参数 $1/x$ 的微分为 $-\delta\omega/x^2$，阶数恰 $2p$。取闭包中一个无穷，几何惯性为 $I$。其野群是一个 $p$ 循环 $P$：它非平凡，而 $S_p$ 中的 Sylow $p$ 群阶恰为 $p$。它在各标号上正则，$I\subset N_{S_p}(P)=\operatorname{AGL}_1(p)$，$I=P\rtimes C_c$，$c\mid p-1$。用所有野惯性的正规闭包取商，得到只有一个可能支点的 tame Galois 盖，Riemann–Hurwitz 在次数 $>1$ 时给 $2g-2<-2$，故此商平凡。$p$ 循环是偶置换，所以几何群 $G\subset A_p$；特别 $c\mid m$，因为 $\operatorname{AGL}_1(p)$ 的乘法生成元在非零剩余上是一个奇置换的 $(p-1)$ 循环。

设 $j$ 为惟一下跳，$I_1=\cdots=I_j=P$。完全局部塔中顶层对原 $E$ 的扩张是 $c$ 次 tame，因 $I$ 的点稳定子阶为 $c$。对整个塔计算不同的两种方式给
\[
 pc-1+j(p-1)=(c-1)+2pc,\qquad j/c=(p+1)/(p-1).
\]
分数约分后的分母为 $m$。合 $c\mid m$，得到 $c=m,\ j=m+1$。一般一点覆盖同一上跳及其存在性在 I. Bouw 的 *Covers of the affine line in positive characteristic with prescribed ramification*, [Proposition 3.3，作者原文](https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.100/mitarbeiter/bouw/jumps.pdf) 已经讨论；这里直接在指定 $\Psi$ 上求得整个惯性并用于所选标记线。

使用 G. A. Jones, *Primitive permutation groups containing a cycle*, Bull. Aust. Math. Soc. 89 (2014), Theorem 1.2(1)，印刷 159–160 页，[原文及 DOI](https://doi.org/10.1017/S000497271300049X)。其无不动点全循环情形对不含 $A_p$ 的本原群列出仿射、自然射影半线性子群及度 $11,23$ 的三例。本 $G$ 含 $p$ 循环且二重传递（R1382 §1 的整张非对角等值盖），故本原。仿射偶子群的点稳定子至多阶 $m$，不在其余 $p-1$ 点上传递；零星度数亦排除。

在射影支，$p=(q^d-1)/(q-1)$，$q=l^f,d\ge2$，且 $G\subset\operatorname P\Gamma L_d(q)$ 取自然点作用。由 $q^{d-1}<p$ 得 $df\le2(d-1)f<2\log_2p<m$（末式对 $p>37$ 成立）。因 $f<p$，全循环 $P$ 落在 $\operatorname{PGL}_d(q)$。取生成元的线性提升 $A$，可以乘一个标量使 $A^p=1$，因 $p$ 与 $q-1$ 互素。它不可约，否则真线性子空间的点集给出非平凡不变集。乘法代数 $\mathbf F_q[A]=\mathbf F_{q^d}$；规范化 $P$ 的线性提升必规范化此代数，制约为 $\mathbf F_{q^d}^{\times}\rtimes C_d$。模标量后其阶至多 $pd$，再加底域自同构至多 $pdf$。这与 $|I|=pm$ 矛盾。于是
\[
 \operatorname{Gal}(K(X)/K(x))=A_p.                                      \tag{1385.1}
\]
这里使用了 Jones 含有限单群分类的定理，未假定任一抽象一点覆盖的群自动为 $A_p$。

## 2. 所有标号上同一椭圆三挠格的关系

对每个 $i$，$\tau_i^*:E[3]=\operatorname{Pic}^0(E)[3]\to\operatorname{Pic}^0(X)[3]$ 单射。任一阶三类 $T$ 可用次数零除子 $D_T$ 及 $\operatorname{div}a_T=3D_T$ 表示。$K(E)(\sqrt[3]{a_T})/K(E)$ 是非平凡无分歧循环三扩张；若 $\tau_i^*T=0$，则 $\tau_i^*a_T$ 在 $K(X)$ 是立方（常数可开立方），迫这条三扩张包含在以 $A_{p-1}$ 为群的 $K(X)/\tau_i^*K(E)$ 中。但 $A_{p-1}$ 完美，无此商。

在 $E(K(X))$ 中 $\sum_i P_i=O$，因 $\Psi-x$ 的泛纤维除子与 $p[O]$ 线性等价。对 $\operatorname{Pic}^0(E)$，和映射的拉回为各拉回之和，故 $\sum_i\tau_i^*T=0$ 对全部 $T$ 成立。反过来若 $\sum_i\tau_i^*T_i=0$ 而 $T_a\ne T_b$，余下 $p-2$ 个系数只有 $9$ 种值，能取不同 $c,d$ 且 $T_c=T_d$。对此关系减去偶置换 $(ab)(cd)$ 的像，得 $\tau_a^*(T_a-T_b)=\tau_b^*(T_a-T_b)$。二重传递使全部标号的同一拉回相等，和为零而 $3\nmid p$，故它们皆零，与前述单射矛盾。由此确定无遗漏的实际关系
\[
 \ker\!\left(E[3]^p\longrightarrow\operatorname{Pic}^0(X)[3],
              \ (T_i)\mapsto\sum_i\tau_i^*T_i\right)=\operatorname{diag}E[3].
                                                                         \tag{1385.2}
\]

在 R1382 的有序二点盖 $\mathcal D$ 上写 $\pi:\mathcal D\to E_W,\ f=P_2,\ P_1=f+F\pi$，$F$ 为原坐标 $p$ 次 Frobenius，$V_F=F^\vee$。对合 $\iota:y\mapsto-y$ 满足 $f+f\iota=-F\pi$。取 Jacobian 的直像与 $\pi^*$ 合成得 $2 f_*\pi^*=-2F$，因为 $\iota_*\pi^*=\pi^*$。其对偶给
\[
 f_*\pi^*=-F,\qquad \pi_*f^*=-V_F .
\]
这里两个下推均使用曲线的主极化。$g=P_1+P_2=2f+F\pi$ 满足 $g_*g^*=[2(p-2)]$，展开用 $f_*f^*=[p-1]$、$\pi_*\pi^*=[2]$、$F V_F=[p]$。R1382 的 $j:(W,y)\mapsto(-W,y)$ 与 $\iota$ 均把 $g$ 送为 $-g$，所以它穿过 $j\iota$ 商 $C:s^2=(U^3+v^2)\Lambda(U)$，$s=V(W)y$；这张二商之后的 $C\to E$ 次数 $p-2$，不变微分拉回恰为 $-\delta\,dU/s$，由 R1382.3 两份微分相加即得。

取物理标记 $T=[(-Q)-(Q)]=Q$。$V_F=-F$，故 $V_FT=T$。在原 $\mathcal D$ 上有
\[
 \pi^*T=P_1^*T-P_2^*T,\qquad g^*T=P_1^*T+P_2^*T=\pi^*T-f^*T .
\]
由 (1385.2) 拉到 $X$，$P_1^*T,P_2^*T$ 已独立，故 $\pi^*T,f^*T$ 也独立，$g^*T$ 非零。这个结论处理了 $3\mid(p-2)$ 的情形；从两映射极化矩阵的行列式为 $p$ 单位并不能推出它。

## 3. 原属四覆盖的几何群、惯性与 Cartier 输入

置 $z_i=z(P_i),\ z=(V+v)/(V-v)$。$\operatorname{div}z=3((-Q)-(Q))$。正规闭包上 $\prod_i z_i=1$：这是 $\Psi$ 上的范数，其源零极都在 $\Psi=0$ 而阶相抵，故常数；在 $\infty$ 所有支 $V\to\infty,\ z\to1$，把常数锁为一。模立方，$\prod_i z_i^{c_i}$ 是立方当且仅当 $\sum_i c_i\tau_i^*T=0$，由 (1385.2) 等价于全部 $c_i\bmod3$ 相同。模平方，在 $x=0$ 任选一组有序标号 $P_a=Q,P_b=-Q$；$\Psi$ 在有限部分 étale，故这两个 $z$ 的阶为 $-3,3$，其余为零。二重传递使每组有序 $a\ne b$ 均出现，所以平方关系迫 $c_a+c_b=0\bmod2$ 对所有点对成立，即全部 $c_i\bmod2$ 相同；常值确由整体范数给出。中国剩余定理和 Kummer 理论遂给，取 $h_i^6=z_i$ 时
\[
 [K(X)(h_1,\ldots,h_p):K(X)]=6^{p-1}.                              \tag{1385.3}
\]

选各根使 $\prod_i h_i=1$（乘积原为六次单位根）。$K(X)(h_i)$ 是所有共轭物理覆盖的合成，在 $K(x)$ 上正规；它确是 $K(E)(h)/K(x)$ 的正规闭包，因为包含各共轭的 $K(E)$，且包括全部六次根。每个群元以置换标号、再乘六次相位作用，相位总积一。由 (1385.1)、(1385.3) 比阶，所嵌入的群就是整个
\[
  \left\{(\epsilon_i)\in\mu_6^p:\prod_i\epsilon_i=1\right\}\rtimes A_p .   \tag{1385.4}
\]
这里分裂来自在这个明确的置换相位模型中比阶；没有从抽象扩张径直假定分裂。唯一有限支值为零，在标号 $a,b$ 的上述点局部单位可用 Hensel 开六次根，两个有非零阶的根只添同一二次 tame 惯性。其生成元对 $h_a,h_b$ 变号、其余固定。在 $\infty$ 每个 $z_i$ 是剩余一的单位，六次根全在严格局部域；惯性保持 §1 的实群及其跳。在 $E$ 上 $h^6=z$ 是连通六盖（非立方由 $T\ne0$，非平方由阶三），只在 $\pm Q$ 各有三个二分歧点。因此该中间源属四。它与 R1376 的实际源一致，因 $V=v(1+\eta^6)/(1-\eta^6)$ 及其 $U,y$ 方程使 $h=\eta^{-1}$、$h^6=z$；反向给定 $U,\eta$ 唯一恢复原 $y$，从 $y^2=4\eta^2/U$ 与 $y^3=(-4/v)(1-\eta^6)$ 的比即可。

尤其 $h_i^{p+1}=F_Q(P_i)$，不是任选的角色函数。在 (1385.4) 上 $h_i$ 的 $K$ 线性张成是 $p$ 维不可约的单项表示：对相位核各标号取不同特征，因其阶素于 $p$ 可分别投影，而 $A_p$ 传递地置换这些特征线。$x$ 固定，$dx=\delta\tau_i^*\omega$。以撇表示 twist，R1380.4 的 $\beta_j=\mathcal C_{\mathrm{rel}}(F_Q\Psi^j\omega)/\omega'$ 准确给
\[
  \mathcal C_{\mathrm{rel}}(h_i x^j dx)=h_i'^{-1}\,\beta_j(P_i')\,dx',
  \qquad
  \beta_1=e,\quad \beta_4=4((v-V')e+\delta^2K_4).                    \tag{1385.5}
\]
因为 $h_i x^j dx=h_i^{-p}F_Q(P_i)x^jdx$，全部曲线拉回可分。故原首、第四端的同时消失等价于 (1385.5) 在整个实际表示空间上这两行均为零。几何群与三挠线独立性已确定，尚未排除这两个 Cartier 读数同时为零。全文纸笔，无数学程序。
