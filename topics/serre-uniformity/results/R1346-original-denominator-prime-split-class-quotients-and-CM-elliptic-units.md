# R1346：每个原素指标分母的整塔分裂类群商与 CM 椭圆单位的实际幂类

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

取 [R1335](R1335-original-four-Mordell-rank-one-and-prime-index-perfect-power-descent.md)、[R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md)、[R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md) 的四个真实模六分支。令 \(M=M_d:y^2=x^3+(3d)^3,\ d=19,43,67,163\)，并取已付的整自由生成元 \(G=\pm P_0\)。设原最大素指标的 \(B_r=Z^p>1\)，或取 R1336 在充分大 \(r,p\) 从这同一素指标完幂重建的分支。对每个 \(q\mid B_r\)，均有 \(q>r,\ q\ge2p-1,\ q\nmid6d,\ e=v_q(B_r)\in p\mathbf Z_{>0}\)。以下 \(1\le k\le e-1\)，可对全部分母同时取 \(k=p-1\)。

令 \(T_k=\mathbf Q(M[q^k])\)，\(\mathrm{Cl}_{(q)}(T_k)\) 表示普通理想类群除以全部 \(w\mid q\) 的素理想类生成的子群。逐个 \(q,k\) 有真满射
\[
             \mathrm{Cl}_{(q)}(T_k)\ \twoheadrightarrow\ M[q^k]
                    \qquad(\operatorname{Gal}(T_k/\mathbf Q)\text{-等变}).       \tag{DU.1}
\]
右侧即自然二维扭点模，所得扩张由固定原生成元 \(G\) 的一个实际 \(q^k\) 除点给出。这给 \(q^{2k}\mid \#\mathrm{Cl}_{(q)}(T_k)\)。当 \(q=\pi\bar\pi\) 在 \(L=\mathbf Q(\sqrt{-3})\) 分裂，两侧各自在度数仅 \(\varphi(q^k)\) 的 \(L(M[\pi^k])/L,\ L(M[\bar\pi^k])/L\) 中给出一个循环 \(q^k\) 阶、所有 \(q\) 上素位全分裂的类群商。对惰性 \(q\) 则在度数 \(q^{2k-2}(q^2-1)\) 的 \(T_k/L\) 中保留全自然型。

在每个 \(\mathfrak q\mid q\) 的第一层 \(F=L(M[\mathfrak q])\)，相应的全部 Rubin 导子范数椭圆单位的自然型投影在全局单位群模 \(q\) 次幂中消失，见 (DU.3)。这些域、单位、表示都由 \(d,q,\mathfrak q\) 指定，与未知指标 \(r\) 的取值无关。正、负 Tate 相位与 \(r\bmod3\) 均在结论范围内。

## 1. 原点在每个分母的精确整可除范围

在 \(q\) 处所写 \(M\) 模型真好，\([r]G\) 约化为原点。写 \(x([r]G)=A/B_r^2\)、\(y([r]G)=C/B_r^3\)，则 \(A,C\) 在 \(q\) 为单位。形式参数 \(z=-x/y\) 的赋值为 \(e\)。对 \(q>3\)，好整形式群的对数把 \(q^i\mathbf Z_q\) 所对应的形式群同构到加法群 \(q^i\mathbf Z_q\)（\(i\ge1\)）。例如对数的一次系数为一，次数 \(j\) 的系数在 \(j^{-1}\mathbf Z_q\)，非线性项在每个这些盘上严格提高距离，逐次逆收敛。于是 \(\log([r]G)/q^k\in q\mathbf Z_q\)，给 \(V\in M_1(\mathbf Q_q)\) 满足 \([q^k]V=[r]G\)。取 \(a r+bq^k=1\) 得
\[
                        G=[q^k]\bigl([a]V+[b]G\bigr)
                              \quad\text{于 }M(\mathbf Q_q).                      \tag{DU.2}
\]
这里使用 \(q>r\)。一般复合指标若本身被 \(q\) 整除，不能用其未经扣除的分母深度替换上述 \(e\)。

## 2. 全扭层上同一除点的平移群

全部 \(M\) 自同态在 \(L\) 上定义，\(\mathcal O=\mathbf Z[\zeta_3]\)。记 \(\psi\) 为 \(M/L\) 的 CM Hecke 角色、\(\mathfrak f\) 为其导子。\(q\nmid6\mathfrak f\)，因 \(M\) 在 \(q\nmid6d\) 好。Rubin 的 Corollary 5.20(ii) 给每个 \(\mathfrak a\) 素于 \(6\mathfrak f\) 时
\(\operatorname{Gal}(L(M[\mathfrak a])/L)=(\mathcal O/\mathfrak a)^\times\)。且 \(T_k\supset L\)：固定所有 \(q^k\)-扭点的元素在其上共轭 \([\zeta_3]\) 仍为 \([\zeta_3]\)，而 \(\zeta_3-\zeta_3^2\) 在 \(q\) 为单位。故 \(\operatorname{Gal}(T_k/L)\) 是完整 Cartan，\(-I\in\operatorname{Gal}(T_k/\mathbf Q)\) 是中心元。模 \(q\) 在 \(G_{\mathbf Q}\) 上不可约，惰性时 Cartan 的 \(\mathbf F_{q^2}^{\times}\) 已不可约，分裂时两条唯一 Cartan 特征线被复共轭互换。这里用的是 Mordell 曲线 \(M\) 的扭表示。

取 \([q^k]Q_k=G\)，\(S_k=T_k(Q_k)\)。Galois 对除点的所有共轭相差 \(M[q^k]\)，故 \(S_k/\mathbf Q\) 正规，而 \(\operatorname{Gal}(S_k/T_k)\) 由 \(\sigma\mapsto\sigma Q_k-Q_k\) 给出 \(M[q^k]\) 的一个加法子群 \(D_k\)。\(G\) 有理使此映射对共轭等变，\(D_k\) 为稳定子模。以 \([q^{k-1}]\) 作 \(M[q^k]/qM[q^k]\simeq M[q]\) 的自然识别。若 \(D_k\) 的像为零，则 \([q^{k-1}]Q_k\) 在 \(T_k\) 上有理，故 \(G\) 的模 \(q\) Kummer 类限制至 \(T_k\) 为零。Sah 中心元论证给
\(H^1(\operatorname{Gal}(T_k/\mathbf Q),M[q])=0\)：在交叉同态中比较 \((-I)g=g(-I)\)，中心元减一乘于上同调为零，而它在系数上为单位 \(-2\)。由限制膨胀与 Kummer 正合列遂有 \(G\in[q]M(\mathbf Q)\)，违背已确定的自由生成元性质。这一步直接在 \(T_k\) 上使用首层系数。因不可约，\(D_k\) 的像为整个 \(M[q]\)，在有限环 \(\mathbf Z/q^k\) 上由 Nakayama 得 \(D_k=M[q^k]\)。

对 \(w\mid q\)，把 (DU.2) 的有理当地除点移以 \(M[q^k]\subset T_{k,w}\)，得到每个除点都在 \(T_{k,w}\)，故 \(w\) 全分裂。对 \(w\nmid q\)，\(M\) 潜在好，惯性在 \(q\)-Tate 模上的像有限；在 \(T_{k,w}\) 上它属于 \(1+qM_2(\mathbf Z_q)\)，此群无挠，故由 Néron–Ogg–Shafarevich 得到好约化。在当地好阿贝尔概形上 \([q^k]\) 有限 étale，\(G\) 是整截面，其全部除点只需非分歧扩张。无实位因 \(T_k\supset L\)。Artin 互反遂给 (DU.1)，并保留 Galois 等变性。Dainobu 的 [Theorems 4.1、4.6 及其证明](https://arxiv.org/pdf/2304.05035#page=13) 给一般 everywhere-unramified 点与除点域类群的比较；上面逐项取得有界深度的全平移、\(q\) 上全分裂和带作用的实际商。

## 3. 分裂分母的两个较小域

设 \(q=\pi\bar\pi\)，取任一生成元，令 \(F_{\pi,k}=L(M[\pi^k])\)，令 \(R_{\pi,k}=[\bar\pi^k]Q_k\)。则 \([\pi^k]R_{\pi,k}=G\)。\(F_{\pi,k}(R_{\pi,k})/F_{\pi,k}\) 的平移嵌入 \(M[\pi^k]\)，而上节整个 \(M[q^k]\) 作用经 \([\bar\pi^k]\) 已满到该群，故所得群恰是 \(M[\pi^k]\simeq\mathbf Z/q^k\)，带自然 \((\mathcal O/\pi^k)^\times\) 作用。实际上这给从 \(\mathrm{Cl}_{(q)}(F_{\pi,k})\) 到此群的商：在 \(q\) 两边都可将 (DU.2) 的除点乘以 \([\bar\pi^k]\)，得到本来就定义在 \(L_{\mathfrak l}\) 的除点（\(\mathfrak l\mid q\)）；在 \(w\nmid q\)，[Rubin Theorem 5.7(ii)](https://swc-math.github.io/aws/1999/99RubinCM.pdf) 给 \(M\) 在 \(F_{\pi,k,w}\) 好，因为 \(1+\pi^k\mathcal O_\pi\) 无挠，然后 \([\pi^k]\) 是有限 étale。同理交换两素理想。两域的度数由 Corollary 5.20(ii) 各为 \(\varphi(q^k)\)，取 \(q\) 惰性时完整 Cartan 的阶则如开首所列。这里直接支付了较小底域上的局部非分歧，未从大底域向下推非分歧。

## 4. 第一层明确的 Rubin 单位条件

固定 \(\mathfrak q\mid q\)，\(\Delta=\operatorname{Gal}(F/L)=(\mathcal O/\mathfrak q)^\times\)。令 \(\chi\) 表示 \(\Delta\) 作用于 \(M[\mathfrak q]\) 的不可约 \(\mathbf F_q\)-表示，用同一符号表示 \(\mathbf Z_q[\Delta]\) 相应的非分歧整直因子，令 \(e_\chi\) 为其幂等元。分裂时这是自然一维 Teichmüller 提升；惰性时是 \(\lambda,\lambda^q\) 两个特征的整轨道，因子环为 \(\mathbf Z_{q^2}\)。上节与 (DU.1) 限制至 \(L\) 给 \(\mathrm{Cl}(F)^{\chi}\ne0\)，商上作用为平移的自然角色。

取复格子 \(\Omega\mathcal O\) 及均匀化 \(\xi\)，选定 \(\mathfrak f\) 的生成元 \(f\)，\(S=\xi(\Omega/f)\)，\(Q=\xi(\Omega/\psi(\mathfrak q))\)。对每个非平凡 \( \mathfrak a=(\alpha)\) 素于 \(6q\mathfrak f\)，定义
\[
 \Theta_{\mathfrak a}(P)=\alpha^{-12}\Delta(M)^{N\mathfrak a-1}
       \prod_{W\in M[\mathfrak a]\setminus\{O\}}
                        (x(P)-x(W))^{-6},\qquad
 \eta_{\mathfrak a}=\prod_{\mathfrak b}\Theta_{\mathfrak a}
                    \bigl([\psi(\mathfrak b)]S+Q\bigr).
\]
这里 \(\mathfrak b\) 取素于 \(6q\mathfrak a\mathfrak f\) 的理想，使其在 Artin 映射下给 \(\mathfrak f\) 射线群的一整组代表，\(\Delta(M)\) 是选用模型的判别式。按 Rubin 的 Definitions 7.1、7.16、8.1 与 Proposition 8.2(i)，这是 \(F\) 的全局单位，且 \(\Theta\) 与微分模型的缩放相容。令 \(U_F=\mathcal O_F^\times\otimes\mathbf Z_q\)，幂用乘法记。Rubin Corollary 9.8 的逆否命题给 \(e_\chi\eta_{\mathfrak a}\in\mu_F^\chi (e_\chi U_F)^q\)。这里 \(\mu_F^\chi=0\)（加法模写法）。事实上 \([F:L]\) 与 \(q\) 互素，不含 \(\mu_{q^2}\)。分裂时在 \(L(M[q])\) 上，\(\mu_q\) 的作用是两个独立 Cartan 因子的积，不能通过单一投影；惰性时 \(\mu_q\) 的特征是 \(a\mapsto a^{q+1}\)，与 \(a,a^q\) 均异。故实际有
\[
              e_\chi[\eta_{\mathfrak a}]=0
                \quad\text{于 }\mathcal O_F^\times/\mathcal O_F^{\times q},
                          \qquad\hbox{对所有这样的 }\mathfrak a.                  \tag{DU.3}
\]
式中模 \(q\) 的幂等元在有限群环中作用，所以这是由显式单位及其共轭给出的全局幂类条件。使用的是同一侧的自然 \(\chi\)，不替换为逆角色。Rubin 的 [Corollaries 5.20、9.6、9.8 与 §10](https://swc-math.github.io/aws/1999/99RubinCM.pdf) 分别给出 CM 满像和固定角色的 Euler 系统单位结论。\(G\in M(L)\) 为非挠，故由 Theorem 10.1 有 \(L(\bar\psi,1)=0\)，其 Proposition 10.6 的首个当地指标在指定辅助理想上已自动消失。原限制 (DU.3) 要求全局单位幂类消失。本文没有满足所有 \(q\) 的独立非消失定理，故保留孤立素指标分支。