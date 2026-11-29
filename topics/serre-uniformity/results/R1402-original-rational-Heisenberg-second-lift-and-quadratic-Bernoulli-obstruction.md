# R1402　有理三尖曲线的 Heisenberg 纤维、全部循环商的第二次提升及二次 Bernoulli 条件

2026-11-29。取 R1366、R1381、R1383 与 [R1400](R1400-original-adjacent-primitive-prime-slopes-on-cyclic-Fermat-quotients.md) 的同一四个 $d$、充分大同指标素数 $p\equiv5\bmod6$、原 $B_p=Z^p>1$ 及实际标量 $c=1$。令 $K=\mathbf Q(\sqrt{-d})$，$\epsilon_d$ 为其二次角色，$H=\mathbf Q(A_d[2])$，$\omega$ 为模 $p$ 圆分特征。原点给出一个有理基域上的中心纤维类
$$
     e_P\in H^1(\mathbf Q,\mathbf F_p(\epsilon_d\omega^2)).
$$
R1383 双曲扭同一点差 $Z$ 的第二次有理提升失败，当且仅当 $e_P\ne0$。在 $H$ 上，全部 $p-2$ 个正属三尖循环商的相应第二次提升同时成功或同时失败。若失败，小阿贝尔域 $J=K(\zeta_p)$ 的普通类群有一维 $\epsilon_d\omega^2$ 商，切出的扩张在每个 $p$ 位完全分裂，且
$$
                         B_{p-2,\epsilon_d}\equiv0\bmod p .              \tag{HC.1}
$$
因此这个广义 Bernoulli 数是 $p$ 单位时，上述各商都通过原点差的第二个箭头。在原 R1383 的 Kummer 可能空间中只需小阿贝尔域上的一条单位线。本式不判定整条 $[p]$ 除法，也未从 Bernoulli 数被 $p$ 整除推出某个实际点提升失败。

## 1　由原有序标记下降到有理三尖直线

在 R1366 §1 取原二挠三根 $w_1,w_2,w_3$，其首一方程为 $f(W)=W^3-3x_0W-2y_0$，三次域 $T=\mathbf Q(w_1)$。按 $Q,Q+T_3,Q-T_3$ 排序，$T_3=(0,1)$。原式 $\lambda(Q)=(w_1-w_3)/(w_2-w_3)$ 给
$$
       \alpha=\lambda(-Q)=\frac{w_2-w_1}{w_2-w_3},\qquad
       \beta=\mu(-Q)=\frac{w_1-w_3}{w_2-w_3}.
$$
原 $U,V\in H^\times$ 满足 $\alpha U^p+\beta V^p=1$。三循环将 $(U:V:1)$ 送到 $(1:U:V)$，固定 $w_1$ 的换位交换前两项。这正是三嵌入按 $(w_3,w_2,w_1)$ 排列时的位置作用，见 R1396 (AN.3)。故该点在 $\mathbf P(T)$ 的嵌入坐标中于 $\mathbf Q$ 定义：若用一个 $H$ 标量矫正三坐标的共同倍数，乘法 Hilbert 90 给三项恰为同一个 $z\in T^\times$ 的三个共轭，$z$ 只差有理倍数。

按同一顺序，$(\alpha,\beta,-1)$ 正比于 $(1/f'(w_3),1/f'(w_2),1/f'(w_1))$，约去三根的交错积即可核验。Lagrange 插值给 $\mathrm{Tr}_{T/\mathbf Q}(t/f'(w_1))$ 等于 $t$ 在基 $1,w_1,w_1^2$ 中的二次项系数。于是
$$
                        z^p=a+bw_1,\qquad a,b\in\mathbf Q .
$$
定义 $X/\mathbf Q$ 为参数 $[a:b]\in\mathbf P^1$ 中删去三个 $a+bw_i=0$ 的点。$B=[1:0]\in X(\mathbf Q)$，$P=[a:b]\in X(\mathbf Q)$。逐嵌入取 $p$ 次幂的上层，即 $\mathbf P(T)$ 中 $\mathrm{Tr}(z^p/f'(w_1))=0$ 在三坐标皆非零处的曲线 $\mathcal A\to X$，带 $B$ 上的有理点 $B_0=[1]$ 及 $P$ 上的有理点 $P_0=[z]$。过 $H$ 以上指定第三坐标归一，就是 $\alpha u^p+\beta v^p=1$ 的原扭 Fermat 开曲线，$B_0=(1,1),P_0=(U,V)$。由 R1396 的乘法独立性，$U^p\ne1$，所以 $P\ne B$。其几何甲板为 $\mu_p^3/\mu_p=\mu_p^2$，即三尖开直线的整个几何模 $p$ 阿贝尔盖。

## 2　有理基点规定的中心纤维

在 $B$ 选几何基点。$X_{\overline{\mathbf Q}}$ 的几何 pro-$p$ 基本群 $\Gamma$ 是二生成自由 pro-$p$ 群，可由复三尖球的拓扑基本群与有限 étale 盖的比较得到。取特征商
$$
              N=\Gamma/\overline{\Gamma^p[\Gamma,[\Gamma,\Gamma]]}.
$$
它是阶 $p^3$、指数 $p$ 的 Heisenberg 群：两生成元及其中心交换子给至多 $p^3$ 个正规字，映到上三角三阶幺幂矩阵即取满。其交换子 $Z_N$ 是 $V=N^{\rm ab}$ 的 $\bigwedge^2 V$，由交换子映射给出。$V$ 的伽罗瓦作用为 $(\mathbf F_p^3/\mathbf F_p(1,1,1))\otimes\omega$：三个尖的几何驯环由置换运输并乘圆分特征，阿贝尔化后其和为零。因此 $Z_N$ 的作用为 $\epsilon_d\omega^2$。

有理基点的截面 $s_B$ 在整个 $N$ 上给**实际的**共轭作用；即使一个自同构在 $V$ 上平凡，它还可能给两生成元各乘不同的中心元。这里只在中心以上述行列式计算作用。在算术基本群中，把几何核正规地取到 $N$ 后，取 $s_B(G_{\mathbf Q})$ 对应的次数 $p^3$ 盖 $\mathcal Y\to X$，并指定 $B$ 上截面给出的有理点 $\widetilde B$。其阿贝尔商与 §1 的 $(\mathcal A,B_0)$ 是同一个带基点盖：它们在代数闭包有同一特征核，指定一对相应纤维点后盖同构唯一，两个点均为有理使同构下降。中心步 $\mathcal Y\to\mathcal A$ 是 $Z_N$ 的算术扭所给的主齐性盖。取其在**指定** $P_0$ 的纤维即定义 $e_P$，不在另一条根单位平移的纤维上取值。中心上的一维标量认定容许非零常数选择，零性与切出的扩张均无此依赖。

## 3　每个循环商的末二盖及原双曲点差

过 $H$，对 $V$ 的任一不等于三个尖惯性线的线 $\Lambda$，令 $C_\Lambda$ 是 $\mathcal A/D_\Lambda$ 的光滑紧化，如 R1400 §2。它在三个尖均已分歧 $p$，属 $g=(p-1)/2$。$N$ 内的逆像 $W_\Lambda$ 是阶 $p^2$ 的初等阿贝尔群（由该线一个提升和交换子生成）。$\mathcal Y\to C_\Lambda$ 的光滑紧化是**无分歧**盖：在原三尖处 $N$ 的惯性阶恰 $p$，因为其 $V/\Lambda$ 像非零且 $N$ 指数为 $p$；该惯性已由 $C_\Lambda\to\mathbf P^1$ 全承担。其余点原已 étale。几何生成元 $\delta$ 属于 $V/\Lambda$，它对 $W_\Lambda$ 的共轭是一个非平凡二阶 Jordan 块，因为外线提升与内线提升的交换子生成 $Z_N$。作用不依外线提升的选择。

写 $J_\Lambda=\operatorname{Jac}(C_\Lambda),\ \ell=\delta-1$，$B_\Lambda,P_\Lambda$ 为以上两原点像。使用真正的 $i:C_\Lambda\to J_\Lambda,\ R\mapsto[R-B_\Lambda]$。在代数闭包上，$i$ 将曲线的模 $p$ 阿贝尔基本群与 $J_\Lambda[p]$ 识别，亦即拉回 $[p]$ 是该曲线最大初等阿贝尔无分歧盖（复曲线的 Jacobian 格就是整一阶同调，故模 $p$ 同构）。上面的 $W_\Lambda$ 给其一个 $\delta$ 稳定的秩二商；即使 $\delta B_\Lambda\ne B_\Lambda$，更换基点的共轭在阿贝尔群上消失，故稳定性成立。$\delta$ 的商为有理直线，故 $1+\cdots+\delta^{p-1}=0$ 于 Jacobian。其有理同调维数 $2g=p-1$，因此是秩一圆分模；相应 $p$ 进 Tate 格在 DVR $\mathbf Z_p[\zeta_p]$ 上自由秩一。$J_\Lambda[p]$ 是 $\mathbf F_p[\ell]/(\ell^{p-1})$ 的自由秩一模，唯一相应核为 $\ell^2 J_\Lambda[p]=J_\Lambda[\ell^{p-3}]$。第一步相同论证给 $\ell J_\Lambda[p]=J_\Lambda[\ell^{p-2}]$。这些理想在圆分共轭下稳定，故两个同源合成都在 $H$ 定义。

如此所得 $J_\Lambda/J_\Lambda[\ell^{p-3}]\to J_\Lambda$ 的拉回与 $\mathcal Y\to C_\Lambda$ 在几何上具有同一核，在 $B_\Lambda$ 上分别指定零提升与 $\widetilde B$。几何连通盖的同构在指定这对纤维点后唯一，该同构及其对第一级中间盖的相容性遂逐个伽罗瓦元素下降到 $H$。于是 $\mathcal A\to C_\Lambda$ 上的原 $P_0$ 确是 $[P_\Lambda-B_\Lambda]$ 的第一有理提升；该提升惟一，因为一级核 $D_\Lambda(H)=\mu_p(H)=1$。在此点上的第二连接恰是 $e_P|_H$，在两种一维核坐标中至多乘非零标量。$[H:\mathbf Q]=6$ 素于 $p$，所以任一上述商过 $H$ 有第二提升当且仅当 $e_P=0$。

具体取 $\Lambda=\ker((i,j)\mapsto i+j)$。在本商上令 $x=\alpha u^p,\ y=2x-1,\ t=uv$，则 $y^2=1+a_0^3t^p$，$a_0=X(Q)$，因为 $a_0^3=-4\alpha\beta$。$B_\Lambda$ 的坐标是 $(1,-Y(Q))$，$P_\Lambda=(UV,Y([p]Q))$，正是 R1381 的两原点。R1383 的双曲二次扭过 $H$ 去扭，实际 $Z$ 为 $2[P_\Lambda-B_\Lambda]$。其第一 $T$ 有理提升由 R1381 已定；过 $H$ 因第一提升唯一，正是这里第一提升的二倍。第二连接为 $e_P|_H$ 的非零标量倍，因为 $2$ 可逆。过 $T$ 两核分别取 $\epsilon_{H/T}\omega^2$ 与 $\epsilon_d|_{G_T}\omega^2$，确相同，且 $[H:T]=2$ 使限制注入；故原 $Z$ 的 $T$ 上第二步也给同一零性。三个共轭标号同理由这一个 $\mathbf Q$ 类运输。

## 4　普通小域类群、全部 $p$ 位及固定二次角色

R1383 §§2–4 在 $T$ 的每个 $p$ 位（包含剩余次数二的位）已对同一 $Z$ 证末 $p-2$ 次局部提升，借野增底后的好整格、严格深球唯一性及最后素于 $p$ 的限制–核限制完成；在前两层当地惯性特征非平凡，提升唯一。因此本 $e_P$ 限制到 $H(\zeta_p)$ 在每个 $p$ 位均为零。R1383 §4 在 $d$ 的分歧二次角色用当地对偶给零，在其它非 $p$ 位用三个分支的好模型及 étale 同源给未分歧（含剩余特征二），从而其在 $H(\zeta_p)$ 的扩张在所有有限位未分歧。无穷位无奇 $p$ 障碍。

$J=K(\zeta_p)$ 上系数已平凡，$[H(\zeta_p):J]=3$ 且 $[J:\mathbf Q]=2(p-1)$。非零的 $e_P$ 在 $J$ 仍给非零同态；若其在某个 $J$ 位上分歧、或在某个 $p$ 位非零，这个阶 $p$ 局部惯性像、或局部像，升到相应次数至多三的完成化不会消灭。因此它切出 $J$ 的处处未分歧一次 $p$ 扩张，在所有 $p$ 位分裂。等变性给自然类群商角色 $\epsilon_d\omega^2$。相应 Kummer 根的对偶角色为 $\epsilon_d\omega^{-1}$。沿 R1291 §1 对固定域 $K$ 取 $n=1$，排除固定 $K_2(\mathcal O_K)$ 阶的素因子后，$\mathrm{Cl}(J)[p]_{\omega^{-1}}=0$。局部未分歧 Kummer 生成量赋值为 $p$ 倍，故在这个角色来自全单位。$J$ 的无穷位置换模减一中，每个非平凡偶角色恰一次；$\epsilon_d\omega^{-1}$ 为偶，$\mu_p$ 的 $\omega$ 角色不同。次数素于 $p$ 的整幂等元使模 $p$ 的相应全单位空间恰一维。这里得到的是 $\mathbf Q$ 下降所指定的一条小域单位线，原 R1383 的一般换位反号空间本身仍为二维。

令 $\chi=\epsilon_d\widetilde\omega^2$ 为该自然扩张角色的 Teichmüller 提升，是导子 $N=dp$ 的奇角色。Stickelberger 元在 $\chi$ 上的值是
$$
       B_{1,\chi^{-1}}=\frac1N\sum_{a\in(\mathbf Z/N)^\times}
                                      a\,\chi^{-1}(a),
$$
其中代表取 $1\le a\le N$。为明确消去尺度，可取正奇数 $b\equiv1\bmod d,\ b\equiv2\bmod p$，$b-\chi(b)$ 是 $p$ 单位；$(b-\sigma_b)$ 的平滑使上述标量为 $p$ 整。具体在 $E=\mathbf Q(\zeta_{dp})$ 应用该整 Stickelberger 元：$[E:J]=(d-1)/2$ 对充分大 $p$ 为单位，理想延拓与范数的复合等于这个次数，故 $\mathrm{Cl}(J)$ 的 $p$ 主部等变注入 $\mathrm{Cl}(E)$。在其自然 $\chi$ 直因子上，该元的作用恰为 $(b-\chi(b))B_{1,\chi^{-1}}$。因 $b-\chi(b)\equiv2-4\ne0\bmod p$，$B_{1,\chi^{-1}}$ 为单位即排该商。亦可直接使用 Rubin《Euler Systems》讲义第三章 §4.4、Theorem 4.6 的角色类群上界：其设定的域为 $\ker\chi$ 的固定域，$J$ 到它的次数素于 $p$，上面阶 $p$ 未分歧同态同样由 $e_P$ 下降到该域。$\chi$ 与 $\chi^{-1}\widetilde\omega$ 的 $p$ 部分别为 $\widetilde\omega^2,\widetilde\omega^{-1}$，皆在 $p$ 分歧，故作为 Dirichlet 角色在 $p$ 的值均为零，满足原定理的两个不等于一条件；$\chi$ 为奇、阶素于 $p$、不同于 $\widetilde\omega$。于是第二层失败迫 $B_{1,\chi^{-1}}\equiv0\bmod p$。[K. Rubin, *Euler Systems*, III §4.4, Theorem 4.6，印刷 pp. 43–44](https://swc-math.github.io/notes/files/99RubinES.pdf)

## 5　将一阶广义数精确换为原二次角色的单权

置 $m=p-2,\ \epsilon=\epsilon_d$，在模 $N$ 的单位上写 $\theta=\chi^{-1}=\epsilon\widetilde\omega^{-2}$。模 $p$ 有 $\theta(a)\equiv\epsilon(a)a^{m-1}$。记 $S_m=\sum_{a\in(\mathbf Z/N)^\times}\epsilon(a)a^m$。由中国剩余定理，固定非零的模 $p$ 类时，$\epsilon$ 在模 $d$ 的单位上求和为零；故 $p\mid S_m$，同理 $p\mid\sum\epsilon(a)a^{m-1}$。对上面的 $b$，置 $a_b=ba-Nk_a,\ 1\le a_b\le N$。将 $a\mapsto a_b$ 作置换并把 $a_b^m$ 展开到模 $N^2$，得到
$$
 (1-\epsilon(b)b^m)\frac{S_m}{mN}
       \equiv-\epsilon(b)b^{m-1}\sum_a\epsilon(a)a^{m-1}k_a\bmod p .
$$
用 $m=1$ 的同一置换和 $\theta$ 给准确等式
$$
 (1-\theta(b)b) B_{1,\theta}=-\theta(b)\sum_a\theta(a)k_a .
$$
两右边模 $p$ 相同，两个左因子也同余于 $1-2^{-1}\ne0$，故 $B_{1,\theta}\equiv S_m/(mN)\bmod p$。

最后按模 $N$ 的非本原角色 $\epsilon^*$（在 $p$ 的倍数置零）展开 $N^{m-1}\sum_a\epsilon(a) B_m(a/N)$。首项是 $S_m/N$，一次修正 $-m\sum_a\epsilon(a)a^{m-1}/2$ 模 $p$ 为零；其余含 $N^{j-1}B_j$、$2\le j\le m=p-2$，均为 $p$ 倍（普通 Bernoulli 递推在这些 $j$ 不引入 $p$ 分母）。分布公式去掉 $p$ 的倍数给 $B_{m,\epsilon^*}=(1-\epsilon(p)p^{m-1})B_{m,\epsilon}$；该因子为一模 $p$。合起来
$$
                         B_{1,\chi^{-1}}\equiv B_{p-2,\epsilon_d}/(p-2)
                                     \pmod p.
$$
这证明 (HC.1) 与所述单位情形的全部真实提升。对 $p\mid B_{p-2,\epsilon_d}$ 未推断 $e_P$ 非零；对第三层及以上也没有跳过新的连接。全文纸证，未运行数学程序。