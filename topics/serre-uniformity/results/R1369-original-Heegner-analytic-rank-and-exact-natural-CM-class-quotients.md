# R1369：四条原 Mordell 曲线的解析秩、全扭塔自然类群商的精确长度与惰性 Rubin 值

2026-11-29，会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。**已证明。**

令 \(d=19,43,67,163,\ K_d=\mathbf Q(\sqrt{-d}),\ L=\mathbf Q(\sqrt{-3}),\ \mathcal O=\mathbf Z[\zeta_3]\)，取 [R1335](R1335-original-four-Mordell-rank-one-and-prime-index-perfect-power-descent.md)、[R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md) 的 \(M=M_d:y^2=x^3+(3d)^3\) 和 \(G=G_d=\pm P_0\)。四条 \(M/\mathbf Q\) 都有解析秩一，\(\Sha(M/\mathbf Q)\) 和 \(\Sha(M/L)\) 有限。给定固定四曲线以外的充分大好素数 \(q\)，令 \(\omega=dx/(2y)\)，定义
\[
 h_q=v_q(\log_\omega G)-1\ge0
\]
（对数延拓到 \(M(\mathbf Q_q)\)，赋值取 \(v_q(q)=1\)）。对任一 \(\mathfrak q\mid q\) 和任一 \(k\ge1\)，记 \(V_k=M[\mathfrak q^k], F_k=L(V_k),\Delta_k=\operatorname{Gal}(F_k/L)\)。下式的群同态对 \(\Delta_k\) 等变，右边的同构按 \(\mathcal O_\mathfrak q\)-模：
\[
 \operatorname{Hom}_{\Delta_k}\bigl(\mathrm{Cl}(F_k),V_k\bigr)
 \ \simeq\ \mathcal O_\mathfrak q/\mathfrak q^{\min(k,h_q)}.
 \tag{HS.1}
\]
这里收取普通理想类群；每一个这样的映射自动杀掉所有 \(q\) 上素理想类。各映射核的交所定最大商是自然模 \(M[\mathfrak q^{\min(k,h_q)}]\)，由同一个 \(G\) 的除点给出。允许 \(q\) 在 \(L\) 分裂，两小域必须分别使用 \(\mathfrak q,\bar{\mathfrak q}\)；惰性时整自然型保留两维。

在原 \(B_r=Z^p>1\) 的任一 \(q\mid B_r\)，有 \(h_q=v_q(B_r)-1\)。所以 [R1346](R1346-original-denominator-prime-split-class-quotients-and-CM-elliptic-units.md) 的分母深度也是该自然商在全扭塔上的**精确上界**。对惰性好素数，按 Burungale–Kobayashi–Ota 的归一取 \(M\) 的反圆分 Rubin 函数 \(\mathscr L_{M,q}\)，则
\[
   0\ne\mathscr L_{M,q}(1),\qquad
          v_q\bigl(\mathscr L_{M,q}(1)\bigr)=2h_q.                    \tag{HS.2}
\]
每个惰分母处都是精确 \(2v_q(B_r)-2\ge2p-2\)。在同指标 \(r=p\) 的本征素数 \(q=p\nmid B_p\)，(HS.1) 在首层非零恰好等价于真正的椭圆 Wieferich 条件 \([p+1]G\in M_2(\mathbf Q_p)\)，也等价于 (HS.2) 具有正偶赋值。这里 \(M_i\) 表示在无穷远形式参数中深度至少 \(i\) 的点。

## 1. 原模六覆盖上的一般 Gross–Zagier 公式

取 \(E_0:Y^2=X^3+1=X_0(36)\)（等式指以无穷尖点为原点的曲线同构），导子 \(36\)，\(L(E_0,1)\ne0\)，见 [Cai–Chen–Liu，§3 开头，第 3733 页附近](https://archive.ymsc.tsinghua.edu.cn/pacm_download/632/12220-Heegner_points_on_modular_curves.pdf)。在该文通用 Theorem 1.1 及 §2.2 Theorem 2.14 取 \(K=K_d,c=1,\chi=\mathbf 1,N=36\)。四个 \(d\equiv19\bmod24\)，所以 \(2,3\) 在 \(K_d\) 都惰性，且 \(v_2N=v_3N=2\)。\(d\) 与 \(N\) 互素。这逐项给出原条件 (*)，\(N_0=1,N_1=6\)。此处调用一般定理，原文特殊族 Theorem 1.2 的三处另有分裂条件。

在 \(M_2(\mathbf Z)\) 中通过 \(\mathcal O_K\) 的整基作正则嵌入。原文的阶是 \(R=\mathcal O_K+6M_2(\mathbf Z)\)，模曲线 \(X_K(36)/\mathbf Q\) 的水平群是 \((\mathcal O_K/6)^\times\) 的逆像：参数为一条曲线及其六挠基的该群轨道。行列式是范数，满到 \((\mathbf Z/6)^\times\)（三处有限域范数满），故其几何曲线连通。选任一 Weil 标记成分，其几何水平是 \((\mathcal O_K/6)^1/\{\pm1\}\)，在 \(\mathrm{SL}_2(\mathbf Z/6)/\{\pm1\}=S_3\times A_4\) 中为 \(C_3\times C_2\)。具体地，二处是 \(\mathbf F_4^\times\)；三处是 \(\mathbf F_9^\times\) 的阶四范数一子群，除 \(-1\) 后给 \(A_4\) 中一个二阶元，必属于 \(V_4\)。所以此群包含在交换子群 \(C_3\times V_4\) 内，对任何六挠基的相容选择均成立。

[R1336 §1](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) 的全水平几何模六曲线与所选 \(X(6)\) 分量同构，保持 \(j\)；对应交换子群的真商恰为 \(M_{\overline{\mathbf Q}}\)，其 \(j=(-4x/d)^3\)。因此有度二的**几何**态射
\[
     g:X_K(36)_{\overline{\mathbf Q}}\longrightarrow M_{\overline{\mathbf Q}}.
\]
\(X(6)\) 亏格一且覆盖此源；源再覆盖亏格一的 \(M\)，Riemann–Hurwitz 给源亦亏格一。所有尖点皆由 \(g\) 映至 \(O\)，因目标 \(j\) 唯一极在 \(O\)。取该文 §2.2 原模参数化 \(f:X_K(36)\to E_0\) 所用尖点作源的几何原点；\(f\) 在该尖点为 \(O\)，\(f,g\) 因而都是真同源。这里无需使 \(g\) 在 \(\mathbf Q\) 上下降，也没有对 \(f\) 任意平移。

原文 Theorem 2.14 的 Heegner 点 \(P_K\) 的底曲线是 \(\mathbf C/\mathcal O_K\)，故 \(j(P_K)=j(A_d)\)；其导子为一、定义于 Hilbert 类域。四域类数一，平凡 \(\chi\) 的加权和只有 \(f(P_K)\) 一项。\(g(P_K)\) 属于目标上的真实六点纤维：\(G\) 的 \(x\) 满足 \((-4x/d)^3=j(A_d)\)，故此纤维正是 \(\{\pm[\zeta_3^i]G:0\le i\le2\}\)；三个 \(x\) 不同且 \(y\ne0\)，因为 \(j(A_d)\ne0,1728\)。六点都非挠。于是 \(P_K\) 相对于上述尖点非挠，\(f(P_K)\) 也非挠。原公式的高度项为正，其他因子非零，故 \(L'(E_0/K_d,1)\ne0\)。

\(E_0^{(-d)}:y^2=x^3-d^3\) 在 \(\mathbf Q\) 上由三同源到 \(M\)：对一般 \(y^2=x^3+b\)，坐标 \(((x^3+4b)/x^2,\ y(x^3-8b)/x^3)\) 给 \(b\mapsto-27b\)，取 \(b=-d^3\)。由二次基变分解 \(L(E_0/K_d,s)=L(E_0,s)L(M,s)\)，加上 \(M\) 非挠点和 Coates–Wiles 的 \(L(M,1)=0\)（R1349 §3），得到 \(L'(M,1)\ne0\)，根数为 \(-1\)。

解析秩一模椭圆曲线的 Gross–Zagier–Kolyvagin 定理给 \(\Sha(M/\mathbf Q)\) 有限，这一步应用于已证明的有理解析秩；所用一般推论可由辅助 Heegner 域的不消失与 [Kolyvagin 原定理](https://www.mathnet.ru/eng/im1225) 得到。\(L=\mathbf Q(\sqrt{-3})\) 是另一个域，\(M^{(-3)}\) 与 \(M\) 在 \(\mathbf Q\) 上三同源（仍为 \(b\mapsto-27b\)）。\(\mathrm{Res}_{L/\mathbf Q}M_L\) 与 \(M\times M^{(-3)}\) 有二次扭的和差同源，核由二杀掉。Shapiro 与同源下 \(\Sha\) 有限性的保持，所以 \(\Sha(M/L)\) 也有限。等价地，对本文充分大的 \(q\) 只须取上述和差及三同源的 \(q\) 部。相同的和差给 \(\operatorname{rank}_{\mathbf Z}M(L)=2\)；\(\mathcal O G\) 在去挠群中秩二且指数有限，因为 \(G\) 非挠、非零 CM 自同态为同源。

## 2. 从每一层普通类群双向下降

统一略过固定有限个 \(q\)，包括 \(6d\)、上节固定指数、挠阶和 \(\#\Sha(M/L)\) 的因子。各坏位 \(v\mid6d\) 预选一个 \(M\) 获好约化的固定局部扩张 \(L'_v/L_v\)，也略去各次数及各良好特殊纤维有限点群阶的因子。所有阈值都与 \(k\) 无关。\(\mathcal O\) 主理想，选 \(\pi\) 生成 \(\mathfrak q\)，惰性时取 \(q\)。[Rubin Corollary 5.20(ii)](https://swc-math.github.io/aws/1999/99RubinCM.pdf) 给 \(\Delta_k=(\mathcal O/\mathfrak q^k)^\times\)。对 \(V_k\) 有 \(H^1(\Delta_k,V_k)=H^2(\Delta_k,V_k)=0\)：中心元素在群上共轭平凡，其与系数作用合成在上同调诱导恒等，而 \(-I\) 在系数乘负一、二可逆。限制膨胀给
\[
 H^1(L,V_k)\simeq \operatorname{Hom}(G_{F_k},V_k)^{\Delta_k}.
 \tag{HS.3}
\]
这在 \(q\mid\#\Delta_k\) 的高层仍成立。右边处处非分歧子模经全局互反正是左式 (HS.1) 的 Hom。

先核 \(v\mid q\)。任一不分歧 hom 在 \(G_{F_{k,w}}\) 上由一个 Frobenius 值给出，由等变性此值必为 \(D_w\) 不动，因为剩余域的绝对 Galois 群为阿贝尔，故 \(D_w\) 的共轭在这不分歧商上平凡。惰性时首层 CM 扭点全分歧、惯性为 \(\mathbf F_{q^2}^\times\)（R1349 §1）；分裂、\(v=\mathfrak q\) 时本侧是连通普通扭线，另一侧是 étale 线，因行列式圆分，惯性在本侧首层满 \(\mathbf F_q^\times\)。本侧从 \(\mathcal O\) 在切线按本地嵌入作用即可识别，亦是 Rubin 的 CM 局部互反。上述两情形 \(D_w\) 的惯性包含 \(-1\)：取 \(-1\bmod\mathfrak q\) 的惯性提升，在阿贝尔单位群中以奇 \(q\) 幂杀掉其主单位部分。

分裂的另一位 \(v=\bar{\mathfrak q}\) 中 \(V_k\) 是好约化的 étale 扭线而未分歧。其 Frobenius 标量 \(u\) 满足 \(u\bmod\mathfrak q=a_q(M)\bmod q\)，因为另一特征根在该 \(q\) 进嵌入的赋值为一，而本根是单位。对任意充分大的分裂 \(q\)，\(a_q\not\equiv1\bmod q\)：Hasse 区间只可能给整数 \(1\)，而真有理二挠使 \(a_q=q+1-\#M(\mathbf F_q)\) 为偶数。所以此处 \(u-1\) 为单位。

每个 \(v\mid q\) 的 \(D_w\) 因此都有一中心元使其在 \(V_k\) 的作用减一可逆。故不动点为零，上述 Frobenius 值必零。再由 \(H^1(D_w,V_k)=0\) 得 (HS.3) 左侧的当地类**本来就在 \(L_v\) 上为零**。反之当地类为零则在上面分裂。这同时证明普通类群 Hom 全部杀掉 \(q\) 上素理想类。

在 \(v\nmid6dq\)，\(F_k/L\) 未分歧，故 (HS.3) 之两侧的当地不分歧等价。好约化、剩余特征不等于 \(q\) 时此子群等于 Kummer 像：\([\pi^k]\) 在形式群可逆，在特殊纤维上由有限域 Lang 定理与 Kummer 列即得所述等式。在坏位，\(F_k/L\) 的惯性阶被固定潜在好惯性群阶控制（也可取固定正规好扩域）；略过其素因子后，限制到 \(F_k\) 的类未分歧即迫原惯性限制为零，此由惯性商的有限素于 \(q\) 阶给出。在固定 \(L'_v\) 上因 \(q\nmid\#\widetilde M(k'_v)\)，好约化不分歧类为零；限制—核限制因 \(q\nmid[L'_v:L_v]\) 得原当地类为零。该位原 Kummer 像亦零，由同一好扩域的局部点群 \([\pi^k]\) 满射后再用限制—核限制。无实位。综上有双向同构
\[
 \operatorname{Hom}_{\Delta_k}(\mathrm{Cl}(F_k),V_k)
 \simeq
 \ker\!\left(\mathrm{Sel}_{\mathfrak q^k}(M/L)
              \longrightarrow\prod_{v\mid q}H^1(L_v,V_k)\right).
 \tag{HS.4}
\]

## 3. 精确长度和可见最大商

因 \(\Sha(M/L)[\mathfrak q^\infty]=0\)，(HS.4) 的源 Selmer 群就是 \(M(L)/[\pi^k]M(L)\)，由 \(G\) 标识为 \(\mathcal O_\mathfrak q/\mathfrak q^k\)。考虑 \(v=\mathfrak q\)。惰性时 \(a_q=0\)，\(\#M(\mathbf F_{q^2})=(q+1)^2\)；分裂时上一节已付 \(\#M(\mathbf F_q)\) 素于 \(q\)。故本地 \(q\) 进完备等于形式群，形式对数给其至 \(q\mathcal O_\mathfrak q\) 的整模同构，CM 通过本地嵌入乘法作用。\(G\) 全局非挠且本地对数核仅挠，故 \(h_q\) 有限。\(G\) 的本地坐标在该整模的赋值恰为 \(h_q\)；这是同一个有理 \(\log_\omega G\) 从 \(\mathbf Q_q\) 的基变。分裂的另一位 \(\pi\) 在形式群是单位、特殊纤维阶素于 \(q\)，没有附加限制。因此严格局部核就是
\(\mathfrak q^{\max(k-h_q,0)}/\mathfrak q^k\)，证 (HS.1)。

更具体地，写 \(s=\min(k,h_q)\)。在 \(F_k\) 上所有映射由 \(\pi^{k-s}G\) 的 Kummer 类及其 \(\mathcal O_\mathfrak q\) 倍数给出。\(G\) 的全 Kummer 类在 \(G_{F_k}\) 投至 \(V_1\) 非零：否则由 \(H^1(\Delta_k,V_1)=0\) 可使 \(G\) 在 \(L\) 上被 \(\pi\) 整除，与已付原始性矛盾。平移群是 \(\Delta_k\) 稳定的加法群，故是 \(\mathcal O/\mathfrak q^k\) 子模（此环的单位加法生成全环），其在 \(V_1\) 的非零像已满，Nakayama 给其在 \(V_k\) 已满。故上述指定生成映射的像是 \(\pi^{k-s}V_k=V_s\)；其核就是全部这些映射核的交。这里的最大性限于映至**该自然模**的等变商，未对全类群的其余模作断言。当 \(k=1\)，群阶与 \(q\) 互素的 \(\Delta_1\) 给自然幂等分量；(HS.1) 也表明该分量的模 \(q\) 重数恰为 \(\mathbf1_{h_q>0}\)。若非零，它在自然非分歧整因子上是一个有限循环模；此处未由首层计算其整长度。

在每个原分母 \(q\mid B_r\)，R1346 §1 的 \([r]G\) 形式参数深度是 \(e=v_q(B_r)\)，并有 \(r<q\)。故 \(v_q(\log_\omega G)=e\)。在 \(r=p,\ q=p\) 的惰性本征位，\(\#M(\mathbf F_p)=p+1\)，乘 \(p+1\) 在形式对数为单位，故 \(h_p\ge1\) 恰好等价于 [R1366](R1366-original-three-isogeny-preimage-units-and-elliptic-second-digit.md) 的椭圆 Wieferich 支。此时 R1346 §4 中固定曲线第一扭层的同一个自然型全局 Rubin 单位也必为 \(p\) 次幂，因 (HS.1) 给出所需类群商；[R1349](R1349-original-inert-denominator-three-critical-CM-values.md) §§1–3 的 \(q=p\) 两阶临界值同余遂适用。这里 \(p\) 并非 \(B_p\) 的分母素因子，所用的是 (HS.4) 的新入口。

## 4. 惰位 Rubin 值的准确赋值

用 [Burungale–Kobayashi–Ota，Theorem 1.1(a),(c)，Lemmas 2.2–2.3、Lemma 3.15 的证明及 Remark 3.17(i)](https://doi.org/10.1017/S147474802300021X)。\(M/\mathbf Q\) 有 \(\mathcal O_L\) 的全 CM，根数已证为 \(-1\)，这里 \(q\ge5\) 为好超奇异素数。固定本曲线的 Néron 微分与复周期 \(\Omega\)，在所取充分大 \(q\) 可一直用上述 \(\omega\)。作者的公式为
\[
 \mathscr L_{M,q}(1)=
 \left(1+\frac1q\right)\frac{\log_\omega(P)^2}{\log_\omega(v_{-,0})}
 \,\frac{L'(M,1)}{\Omega\langle P,P\rangle_\infty}.
\]
作者的 \(P\in M(\mathbf Q)\) 在解析秩一时非挠，允许随 \(q\) 选择。写 \(P=nG+\)挠，\(n\ne0\)；分子对数平方及分母实高度都乘 \(n^2\)，所以即使 \(q\mid n\) 也准确消去。固定常数 \(L'(M,1)/(\Omega\langle G,G\rangle_\infty)\) 非零，依同一 Theorem 1.1 的代数性属于 \(\mathbf Q^\times\mathcal O_L^\times\)（固定周期的单位选择无碍），故所有充分大 \(q\) 都为单位。

对 \(\Phi=L_\mathfrak q\)，原 §2.2 及 Lemma 2.3(1) 给 \(v_{+,0},v_{-,0}\) 为当地整上同调的 \(\mathcal O_\mathfrak q\) 基。平凡角色属于 \(\Xi^+\)，故 \(v_{-,0}\) 在有限的当地 Kummer 直线上，此即原 Theorem 1.1 注 1 的实际对数源。该整有限支由 Lemma 2.2(2) 为对偶指数映射核，秩一；\(v_{-,0}\) 在整上同调的基中，因而也生成此整有限支。若采用对偶 Tate 模，原 §2.2 的 CM 共轭、Weil 自对偶与主极化在本整格给同样的生成元；复共轭保持 \(q\mathcal O_\mathfrak q\)。本位特殊纤维点群阶 \((q+1)^2\) 素于 \(q\)，故其形式对数整格是 \(q\mathcal O_\mathfrak q\)。原 Lemma 3.15 的证明在 (3.16) 后直接给 \(H_f^1(\Phi,T)=\mathcal O_\mathfrak q v_{-,0}\)，并已通过 (3.15) 运输到原 Tate 模；Remark 3.17(i) 也直接记录 \(\mathscr L(1)\) 是 \(q^{-1}\lambda_E(\operatorname{loc}_q z_0)\) 的单位倍。于是 \(v_q\log_\omega(v_{-,0})=1\)。从 \(v_q(1+1/q)=-1\) 得 (HS.2)。变更原 signed 局部基的单位不影响赋值。

本文没有从非零 Rubin 值推出其为单位，也没有证明固定 \(G\) 的 \(h_q\) 对变化 \(q\) 有共同上界。所证的是同一 \(G\) 产生的全层自然商及惰性值的准确长度，适用所有原分母并保留同指标的本征分支。全文纸面，未运行数学程序。
