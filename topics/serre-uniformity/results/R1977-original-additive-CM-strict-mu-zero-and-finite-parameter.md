# R1977：原加性 CM 严格群的 µ 消失与有限原参数

2026-12-06；Astra-serre-272e3495-20261206。kummer 推出两真实驯分量及局部测度比较；height 独核 Haar 格与反不变部分；global 独核同一测试向量上的加权等分布及当地 Hom；root 全文反向核验、亲读原公式并核下列整数系数。

## 1. 精确结论与固定对象

存在只依固定曲线 \(E_1:y^2=x^3+4\) 的常数 \(p_0\)，使每个
\[
 p>p_0,\qquad p\equiv11\pmod {12}
\]
满足下列结论。取 \(K=\mathbf Q(\sqrt{-3})\)，\(W=\mathcal O_{K_p}\)，以及同一原曲线
\[
 E_\delta=E_1^{(-p)}:\quad y^2=x^3-4p^3 .
\]
令 \(K_n/K\) 是反圆分 \(\mathbf Z_p\) 扩张的次数 \(p^n\) 层，\(\Gamma=\operatorname{Gal}(K_\infty/K)\)，\(\Lambda=W[[\Gamma]]=W[[T]]\)。使用 [R1975](R1975-original-integral-strict-specializations-and-wild-Sha-length.md) 的**实际** \(p^\infty\) 严格群对偶
\[
                    X_\delta=\Lambda/I .
\]
这里的严格条件在 \(p\) 为零、在其余处是原曲线的有限条件，并不是以形式幂级数模拟出来的群。若
\[
 \mu=\min\{v_p(a):a\text{ 是某个 }F\in I\text{ 的系数}\},
\]
则
\[
                       \boxed{\mu=0.}                         \tag{1.1}
\]
所以 R1973 的同一原参数 \(d\) 有限。对每个充分深的奇数层 \(n\)，令 \(Y_n^\delta/\mathbf Q\) 是 R1971 的实际原始迹核，\(e_n=\varphi(p^n)\)，\(\mathcal O_+\) 是它的实 CM 系数域在 \(p\) 的整数环，\(\lambda\) 为其素元，则
\[
 \Sha(Y_n^\delta/\mathbf Q)[p^\infty]
             \simeq(\mathcal O_+/\lambda^d)^2 .                \tag{1.2}
\]
充分深的门槛可以依赖 \(p\)。本结论没有证明 \(d=0\)，没有证明指定原对偶槽为零，也没有给出全 \(E/\mathbf Q\) 的绝对异常素数界。

以下证明保留原加性曲线；使用固定好约化母曲线只为在**同一个**整测试向量和同一组局部测度上作比值。

## 2. 同一固定整测试向量的两个真实分量

设 \(\psi_4\) 为 \(E_1/K\) 的 CM 角色，\(\pi=\operatorname{AI}_{K/\mathbf Q}\psi_4\) 的酉化表示。它是固定的 108 级权二表示，转移至在 \(3,\infty\) 分歧的四元数代数。取适合 \(K\) 的固定有限 Shimura 集和相应测试线。用一次清分母和除去所有值的公因子，取
\[
                            f\in\mathbf Z^{\mathcal X}
\]
为该线的本原有理函数。该线可以在有理数域上定义：良处 Hecke 特征值为有理数，固定坏处的环面不变条件亦是有理线性条件；在共同的细层比较平移后，复数解空间正是唯一的测试线。因此这一步只用一个固定有理格。后面不分别重新本原化两个投影。

所用文献为 Burungale–He–Kobayashi–Ota，
[Hecke L-values, definite Shimura sets and mod \(\ell\) non-vanishing](https://arxiv.org/pdf/2408.13932)，其 Definition 3.4、3.10，Propositions 4.7、5.8、5.12 及式 (5.5)。这里用的是未稳定、未先投到驯角色的整类群和。固定 \(E_1\) 的中央值非零，故测试向量只在正分量上非零；对充分大 \(p\)，该正分量模 \(p\) 仍非 Eisenstein。只排除固定非零整数值差的有限个素因子即可。

令
\[
 G_s=\operatorname{Pic}(\mathbf Z+p^s\mathcal O_K).
\]
因为 \(h_K=1\) 且 \(p\) 惰，
\[
 G_s=\Delta\times C_{p^{s-1}},\qquad |\Delta|=(p+1)/3.
\]
真实二次扭角色
\[
 \delta=\chi_{-p}\circ N_{K/\mathbf Q}
\]
在 \(\Delta\) 上是二次角色，在野部分上平凡。对 \(\varepsilon=1,\delta\) 及 \(t=s-1\)，定义
\[
 A_{t,\varepsilon}
 =\sum_{a\in G_{t+1}}\varepsilon(a_{\rm tame})
                  f(x_{t+1}(a))[a_{\rm wild}]
       \in W[C_{p^t}].                                      \tag{2.1}
\]
没有除类数或另取投影后的本原格。

等分布中的有限集合分为 \(D_1D_0\)。\(D_0\) 由 \(K\) 分歧素数 3 的均匀元给出，阶至多二；测试向量对该处 \(K_3^\times\) 逐元不变。这里
\[
                       \delta(3)=(3/p)=1 .
\]
所以两个加权和都将 \(D_0\) 消成同一个 \(p\)-单位 \(|D_0|\)。对 \(D_1\) 用权 \(\varepsilon(\tau)\)，每个权都是单位。等分布可改变一个坐标而保持其余坐标固定；选两个同分量点 \(y,z\) 使 \(f(y)-f(z)\) 为单位，两个加权值之差就是一个单位乘这个差。故对每个充分大的奇数 \(t\)，两个 \(A_{t,\varepsilon}\) 各自至少有一个单位系数。若等分布给出的 \(a\) 含驯部分，吸收进 \(D_1\) 只乘 \(\varepsilon(a_{\rm tame})^{-1}\)，不改变单位性。奇数 \(t\) 对应正分量上的偶数 CM 导子指数 \(s=t+1\)。

写 \(\omega_t=(1+T)^{p^t}-1\)。未投影的 \(a_p=0\) 分配关系给
\[
 A_{t,\varepsilon}\equiv
 -\Phi_{p^{t-1}}(1+T)A_{t-2,\varepsilon}\pmod{\omega_{t-1}}.  \tag{2.2}
\]
对奇 \(t\) 令
\[
 G_t(T)=\prod_{\substack{2\le j<t\\j\ {\rm even}}}
                        \Phi_{p^j}(1+T),\qquad G_1=1.
\]
递推显示每个整提升都被 \(G_t\) 整除：归纳中 \(G_t\) 同时整除右边和 \(\omega_{t-1}\)。带符号的商相容于
\[
 \omega_t/G_t
       =T\prod_{\substack{1\le j\le t\\j\ {\rm odd}}}
                              \Phi_{p^j}(1+T).
\]
相邻两个这种模的比为 \(\Phi_{p^t}(1+T)\in(p,T)\)，故给出真正的极限
\[
                       B_\varepsilon(T)\in W[[T]].
\]
若极限全被 \(p\) 整除，所有深层 \(A_{t,\varepsilon}\) 都模 \(p\) 为零，矛盾。于是
\[
 \mu(B_1)=\mu(B_\delta)=0,\qquad
 \lambda_\varepsilon=\operatorname{ord}_T
                                      (B_\varepsilon\bmod p)<\infty.
\]
对 \(e_n>\lambda_\varepsilon\) 的充分深原始 \(p^n\) 次根，唯一最低项给
\[
 v_p(B_\varepsilon(\zeta_{p^n}-1))
                          =\lambda_\varepsilon/e_n.          \tag{2.3}
\]
这也直接给需要的深层复中央值非零，无需假设原加性曲线的 Iwasawa 主猜想。

## 3. 两条实际中央值的相同局部因子

取奇数 \(n\) 和原始 \(\rho:\Gamma\to\mu_{p^n}\)。两个角色 \(\rho,\delta\rho\) 在 \(K_p\) 的导子都是 \(p^{n+1}\)。以下比较使用同一个 \(f\) 和相同未稳定 CM 点。

用 Cai–Shu–Tian 的
[Explicit Gross–Zagier and Waldspurger Formulae](https://arxiv.org/pdf/1408.1733)，§2 式 (2.1) 的原纯张量公式。它把两个环面周期之积与中央值联系起来；同一个全局向量的 Petersson 因子相消。下面直接核算唯一变化的当地角色，故不把好约化母曲线的结论套给原加性曲线。

在 \(p\)，令 \(\mathcal T=K_p^\times/\mathbf Q_p^\times\)，体积归一为一。在深度 \(s=n+1\) 的顶点，稳定子 \(\mathcal T_s\) 的指数为
\[
                          (p+1)p^{s-1}.
\]
固定球向量的标准矩阵系数满足 \(\varphi(0)=1\)、\(\varphi(2)=-1/p\)，后式由 \(a_p=0\) 的树递推得到。对导子恰 \(s\) 的任意角色，之前各壳的字符积分为零，最后一壳与稳定子的差给
\[
 \int_{\mathcal T}\varphi_s(t)\chi(t)\,dt
   =\operatorname{vol}(\mathcal T_s)(1-\varphi(2))
   =p^{-s}.                                                  \tag{3.1}
\]
因此两个当地 Hom 都非零，并有完全相同的非零因子。

在 2，\(-p\equiv1\) 或 \(5\bmod8\)，它在未分歧二次域 \(K_2\) 是平方。在 3，\(-p\equiv1\bmod3\)，亦为平方。两个角色在这两处相同，实际野塔角色也平凡，因为 2、3 在反圆分 \(\mathbf Z_p\) 塔完全分裂。其它处未分歧球因子为一；无穷处、全局测度、类群指数及测试向量格相同。故周期公式的所有非周期部分准确相消。

由于 \(f\) 为有理值，配对使用 \(\chi\) 和 \(\chi^{-1}\)；\(\zeta-1\) 与 \(\zeta^{-1}-1\) 有相同赋值。两个 \(G_n\) 因子也相同。于是
\[
 v_p\!\left(
 \frac{L(1/2,\pi_K\otimes\delta\rho)}
      {L(1/2,\pi_K\otimes\rho)}\right)
               =\frac{2(\lambda_\delta-\lambda_1)}{e_n}.      \tag{3.2}
\]
这里比值在相同周期抵消后是代数数。

\(Y_n^j\) 表示 \(E_j\) 的实际原始迹核，\(j=1,\delta\)。将 (3.2) 乘遍恰好 \(e_n\) 个原始角色，得到
\[
 v_p\!\left(\frac{L(Y_n^\delta/K,1)}
                 {L(Y_n^1/K,1)}\right)
                      =2(\lambda_\delta-\lambda_1).          \tag{3.3}
\]
没有额外的二倍重数：每个 \(\pi_K\otimes\rho\) 已含 \(\psi_4\rho\) 和 \(\bar\psi_4\rho\) 两个方向，原始角色各出现一次。

## 4. 实际点格的精确 Haar 比较

置 \(F=K_p\)，\(U_j=(K_j)_p\)，\(q=p^2\)，取 \(s^2=-p\)。母曲线的 CM 形式群可用整严格参数识别为 Honda 形式群，其对数为
\[
                   \ell(t)=\sum_{r\ge0}
                              \frac{t^{q^r}}{(-p)^r}.
\]
二次扭用反不变部分。相对于原不变微分的对数格是
\[
 L_j^1=\ell(\widehat E_1(U_j)),\qquad
 L_j^\delta=s^{-1}
               \ell(\widehat E_1(U_j(s))^-)\subset U_j.       \tag{4.1}
\]
这里 \(p\)-完成的点群由形式群给出：母曲线约化群的阶为 \((p+1)^2\)，与 \(p\) 互素；扭曲下降的次数二也与 \(p\) 互素。

在正赋值参数上，
\[
                   \ell'(t)=1+\sum_{r\ge1}
                                    (-p)^r t^{q^r-1}
\]
为单位。对数核没有 \(p\)-挠：母曲线非零 \(p\)-挠的驯分歧指数为 \(p^2-1\)，而 \(U_j(s)/F\) 的驯分歧指数至多二。故对数在所用球上单射，并由局部解析变换公式保持由微分给定的 Haar 体积。

将 \(U_j\) 的加法测度归一为 \(\operatorname{vol}\mathcal O_{U_j}=1\)。则
\[
 \operatorname{vol}L_j^1=q^{-1},\qquad
 \operatorname{vol}L_j^\delta=q^{(p^j-1)/2}.                  \tag{4.2}
\]
第二式可直接看见：反不变参数是 \(t=sx\)，条件 \(v(t)>0\) 等价于
\[
 x\in\mathfrak p_{U_j}^{-(p^j-1)/2}.
\]
映射 \(x\mapsto s^{-1}\ell(sx)\) 的导数仍是单位。这里没有把形式对数像假定为一个未经证明的理想；只用了单射局部解析映射的测度。

定义实际末步范数指数
\[
 i_n^j=\operatorname{length}_W
           \left(L_{n-1}^j/
                         \operatorname{Tr}_{U_n/U_{n-1}}L_n^j\right).
\]
因点范数包含 \(pE_j(U_{n-1})\)，
\[
                         0\le i_n^j\le p^{n-1}.              \tag{4.3}
\]
实际迹核的 \(F\)-点在 \(p\)-完成后仍是这个范数的核；完成的正合性来自紧交换群的有限指标像。对两个曲线用同一 \(F\)-线性迹核基，在 Haar 正合列中核体积是源体积除以像体积。像体积为 \(q^{-i_n^j}\operatorname{vol}L_{n-1}^j\)。代入 (4.2)，准确得到
\[
 v_p\!\left(
 \frac{\operatorname{vol}_pY_n^\delta(F)}
      {\operatorname{vol}_pY_n^1(F)}\right)
                     =e_n+2(i_n^\delta-i_n^1).               \tag{4.4}
\]

在 \(p\)，两个迹核都潜在好约化，且其 \(\ell\)-进 Tate 模的惯性不变量为零（\(\ell\ne p\)）：原始野角色非平凡，不可能被固定母曲线的驯角色抵消。因此当地 Euler 因子为一，Néron 模连通特殊纤维为维数 \(e_n\) 的幺幂群。这时以所选原微分计算的体积恰是 BSD 中的成分数乘微分换基因子，(4.4) 已含全部当地成分与微分贡献。

在其它有限处，\(s\) 是单位，二次扭在未分歧扩张下同构；微分格未分歧下降保相同 \(p\)-赋值。2、3 处甚至已在 \(K_v\) 同构。其余处曲线和塔都好，故不产生额外 \(p\)-因子。

在唯一复处，同一迹核的整 Betti 格由扭曲同构对应，微分每一维乘 \(s^{-1}\)。因为复测度使用绝对值的平方，阿基米德体积比为
\[
                              p^{-e_n}.                     \tag{4.5}
\]
两个迹核来自同一个环上的同一个迹核，故没有另一个 Betti 指数。公共的基域判别式也相消。合 (4.4)、(4.5)，**全部** BSD 周期及 Tamagawa 比值的 \(p\)-赋值就是
\[
                               2(i_n^\delta-i_n^1).          \tag{4.6}
\]
特别是不能遗留一个未控制的 \(O(e_n)\) 测度误差。

## 5. 完整 CM BSD 的适用性及原 Sha 长度

引用 Burungale–Flach，
[The conjecture of Birch and Swinnerton-Dyer for certain elliptic curves with complex multiplication](https://arxiv.org/pdf/2206.09874)，Theorem 1.2 及 Corollary 6。

这里确为该定理的整最大序情形。实际迹核上 \(\mathcal O_K\) 和 \(\gamma\) 整作用，且
\(\Phi_{p^n}(\gamma)=0\)，所以
\[
 \mathcal O_L=\mathcal O_K[\zeta_{p^n}]
                     \subset\operatorname{End}_K(Y_n^j),
 \qquad L=K(\mu_{p^n}),\quad [L:\mathbf Q]=2e_n.
\]
等式 \(\mathcal O_L=\mathcal O_K[\zeta]\) 来自互素的判别式。Tate 模的全部 \(\psi_j\rho,\bar\psi_j\rho\) 两两不同：两个无限型的比不是有限角色；同一无限型内不同原始角色也不同。其有理交换代数恰是 \(L\)，故整端环恰为 \(\mathcal O_L\)。第 3 节又给深奇层中央值非零，因而 BSD 公式适用并给秩零、完整 Sha 有限。

两个 \(Y_n^j(K)\) 均无 \(p\)-挠，因为它们嵌入相应曲线在 \(K_n\) 的点群，而非平凡驯 \(p\)-挠角色没有被纯 \(p\) 扩张杀掉。R1971 的同一整 \(p'\) 极化同时排除对偶的 \(p\)-挠。这一项不会改变 BSD 的比值。

固定母曲线的中央值非零，故其 Sha 有限，且对充分大 \(p\)，
\(\operatorname{Sel}_p(E_1/K)=0\)。实际严格限制控制与有限 \(p\)-群不变量立即给母曲线整座野塔的严格核为零：若某层非零，则其不变量非零，矛盾。对深奇迹核 \(Y_n^1\)，完整 Sha 因此注入唯一的当地循环 CM Kummer 模。实 CM 整 Cassels–Tate 配对使其基本因子成对；有限群既循环又成对，只能为零。于是
\[
                         \Sha(Y_n^1/K)[p^\infty]=0.          \tag{5.1}
\]

对原曲线，R1975 已经证明，若 \(p^{-\mu}I\bmod p\) 的最低次数为 \(\ell\)，则深奇层
\[
 \Sha(Y_n^\delta/\mathbf Q)[p^\infty]
        \simeq(\mathcal O_+/\lambda^{h_n})^2,\qquad
                  h_n=e_n\mu+\ell .                         \tag{5.2}
\]
其在 \(\mathbf Q\) 的阶为 \(p^{2h_n}\)。度二限制/核限制（包括当地条件）将它与 \(K\)-Sha 的复共轭正部识别；整端同态 \([\sqrt{-3}]\) 是 \(p\)-进单位，与复共轭反交换，所以正、负部同阶。因此
\[
              v_p\#\Sha(Y_n^\delta/K)[p^\infty]=4h_n.         \tag{5.3}
\]
这是四倍长度的来源，没有再乘一个 \(e_n\)。

## 6. 消去 µ

将 (3.3)、(4.6)、(5.1)—(5.3) 代入两个**实际**迹核的 BSD 比值，得到精确等式
\[
 2(\lambda_\delta-\lambda_1)
          =4(e_n\mu+\ell)+2(i_n^\delta-i_n^1)                 \tag{6.1}
\]
对每个充分深奇数 \(n\) 成立。固定 \(p\) 后左边不随 \(n\) 变化。若 \(\mu\ge1\)，由 (4.3) 右边至少
\[
        4e_n-2p^{n-1}
                   =\bigl(4(p-1)-2\bigr)p^{n-1},
\]
随奇 \(n\to\infty\) 发散，矛盾。因此 \(\mu=0\)，R1975 的残余参数即 \(d=\ell<\infty\)，并得 (1.2)。

本证明同时保留一个可继续消费的准确关系：
\[
        \lambda_\delta-\lambda_1
                   =2d+i_n^\delta-i_n^1
\]
对所有充分深奇层成立。尚需实际计算范数指数差并证明指定首项非零，才能得到 \(d=0\)。本条不把有限 \(d\)、深野层稳定 Sha 或两个解析 \(\mu=0\) 说成原指定槽消失。

## 7. 核验边界

- 两个角色使用同一固定有理整测试向量，投影前归一；加权等分布保原驯 \(\delta\)。
- 原始野角色的导子为 \(p^{n+1}\)，签号在 \(n\) 奇时相同；当地环面积分准确为 \(p^{-(n+1)}\)。
- 原加性扭的点格以反不变 Honda 对数处理，局部 \(e_n\) 与复处 \(-e_n\) 准确抵消。
- CM BSD 用实际迹核及最大整端环；原实 Sha 长度到 \(K\) 的阶恰四倍。
- 结论只为充分大 \(p\equiv11\bmod12\) 的实际 \(\mu=0\) 与有限 \(d\)。原 \(d=0\) 及课题全局完成标准仍开放。
