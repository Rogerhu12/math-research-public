# R1185 — 双惰性导子的第二个统一元系数等于一个原生有理剩余混合离散对数矩

沿用 [R1183](R1183-pure-ring-class-neighbours-with-a-unique-coefficient-prime.md) 与 [R1184](R1184-many-inert-conductors-at-one-prime-and-the-rank-zero-neighbour.md)，$E=E_{17}:y^2=x^3+17,\ K=\mathbf Q(\sqrt{-3})$，$\psi((a))=e(a)a$，$e(a)\in\mu_6$，导子 $\mathfrak f=(2\sqrt{-3}\,17)$。取充分大的好素数 $p$，令 $q_1,q_2$ 为不同的好惰素，$v_p(q_i+1)=1$，在两个唯一的阶 $p$ 环类商各固定一个加法对数 $\ell_i:\mathrm{Pic}(\mathcal O_{q_i})\twoheadrightarrow\mathbf F_p$。写 $Q=q_1q_2,\ u,v\in\mathbf F_p^\times,\ \vartheta_{u,v}(a)=\zeta_p^{u\ell_1(a)+v\ell_2(a)}$，$\varpi=\zeta_p-1$，给 $v_\varpi(p)=p-1$。取最小实微分和其正实周期 $\Omega_R$。有一个由两处指定对数确定的实际数 $M(q_1,q_2)\in\mathbf F_p$，满足
$$
   \frac{L(\bar\psi\vartheta_{u,v},1)}{\varpi^2\Omega_R}
       \equiv uv\,M(q_1,q_2)\pmod\varpi .                       \tag{1}
$$
这是同一旧曲线和同一导子的完整特化；两个阶 $p$ 角色都真分歧。以下给出 $M$ 的有限公式。若此数非零，则全部 $(u,v)$ 对应的中心皆非零，且 $\Sha(E/\mathbf Q)[p^\infty]=0$。在R1184的同 $p$ 候选集合中，每对 $q_1,q_2$ 至少有一个非零中心。对此类对，
$$
 M(q_1,q_2)\ne0
 \quad\Longleftrightarrow\quad
 \Sha(E/\mathbf Q)[p]=0
 \ \hbox{且两个固定独立有理点在两处的局部读数矩阵满秩}.        \tag{2}
$$
这里排除该两点的固定 Mordell–Weil 指数的素因子；它们可取 [R294](R294-jzero-exact-rank-two-by-rational-three-isogeny.md) 的 $(-2,3),(-1,4)$。矩阵满秩单独不能代替 (2) 的两项。

## 真实复周期及所有局部 $p$ 因子

先任取精确非零中心的一个方向。记 $H/K$ 为 $\vartheta$ 截的循环 $p$ 次域；$H/\mathbf Q$ 为二面体扩张。取一复共轭 $c,\ J=H^{\langle c\rangle}$，并置
$$
 R=\operatorname{Res}_{J/\mathbf Q}E,\qquad
 A=\ker(\operatorname{Tr}:R\longrightarrow E).
$$
迹核几何连通，因分裂后是 $E^p$ 上的求和。$A_K$ 的 Gal 作用给 $E$ 与增广理想 $I=(\sigma-1)\mathbf Z[C_p]$ 的张量；$I$ 是 $\mathbf Z[\zeta_p]$ 的秩一模。$O_K$ 与 $\mathbf Z[\zeta_p]$ 的判别式互素，所以 $O_{K(\mu_p)}$ 真作用于 $A_K$，复共轭同时共轭两因子，故 $O_{(K\mu_p)^+}$ 作用于 $A/\mathbf Q$。$L(A/\mathbf Q,s)$ 的因子为 $\theta(\bar\psi\vartheta^a),\ 1\le a\le p-1$，它们组成前稿的一整个轨；由 $\ell$-进表示或 Weil restriction 的 Artin 形式主义，$A$ 是该 CM 模商的有理同源模型。Burungale–Flach 的 Corollary 8（印刷页 7）对秩零 CM 权二新形式的模商证明全 BSD，含这些可变的系数分歧素数及 $p$ 在 $K$ 惰性的情形；在 $\mathbf Q$ 上同源不变。[原文 Theorem 1.2, Corollaries 7–8](https://arxiv.org/pdf/2206.09874#page=7)

令 $F=(K\mu_p)^+$，$\lambda$ 为其唯一上方素位。$A,A^\vee$ 的有理 $p$-挠均为零，这是绝对不可约 $A[\lambda]\simeq E[p]$ 及对偶格同质的结论。好处局部 Tamagawa 为一。在固定旧坏处，$p$ 充分大时剩余无惯性不变量，故连离散 $p$-初级惯性不变量亦无，Tamagawa 无 $p$ 部分。每个 $q_i$ 的实际离散群 $D^{G_{q_i}}$ 阶为 $p$：添至多二次非分歧 CM 系数后的两条惯性特征为 $\zeta,\zeta^{-1}$，惯性不变量恰等于 $D[\varpi]$，残余有理 Frobenius 特征值 $1,-1$，再按平坦延拓降回 $\mathbf F_p$。因为有理 Tate 模没有惯性不变量，连通 Néron 特殊纤维的 torus 和 abelian 部都为零（否则其素于 $q_i$ Tate 模产生惯性不变量）。连通群遂为幺幂群，约化核为 pro-$q_i$。因此 $v_p c_{q_i}(A)=1$。于是若 $\Omega_{A/\mathbf Q}$ 是通常实 Néron 周期（含实分支），
$$
 v_p\left(\frac{\prod_a L(\bar\psi\vartheta^a,1)}{\Omega_{A/\mathbf Q}}\right)
     =2+\operatorname{length}_{O_{F,\lambda}}\Sha(A/\mathbf Q)[p^\infty].  \tag{3}
$$

核对 $A$ 的实周期中的纯 $p$ 项。设 $\sim_p$ 表示商在 $\mathbf Q^\times$ 且 $p$ 赋值零。$\Phi:E\times A\to R,\ (x,y)\mapsto\operatorname{diag}(x)+y$ 的核是对角的 $E[p]$。$J$ 在 $p$ 未分歧。对三个良好 Néron 模型在 $p$ 作非分歧平坦分裂，$\Phi$ 的 Lie 矩阵有一列全 1、其余列为 $e_i-e_p$；故对 Néron 整顶微分的乘子 $c_\Phi\in\mathbf Q^\times$ 有 $v_p(c_\Phi)=1$。实点核阶 $p$，实点余核是 2-群（实点连通分支的同源诱导满射）。实积分变量变换给 $\Omega_A\sim_p\Omega_R^{\rm res}/\Omega_E$，因实核所付的 $p$ 被 $c_\Phi$ 的同一 $p$ 抵消，$\Omega_R^{\rm res}$ 指 Weil restriction 的实 Néron 周期。

$J$ 的签名是 $(1,(p-1)/2)$，因为一个反射在 $p$ 个正多边形顶点上固定一顶点。绝对判别式为 $3^{(p-1)/2}Q^{p-1}$：在 $3$ 惯性为反射（$H/K$ 未分歧），在 $q_i$ 惯性为一个全 $p$-循环，其余处未分歧。三处均驯。取 $\omega_E$ 固定 Néron 微分，写其复格为 $\Omega_0 O_K$（类数一）。Weil restriction 的实积分为
$$
 \Omega_R^{\rm res}
 \sim_p \frac{\Omega_E\,(\sqrt3\,|\Omega_0|^2)^{(p-1)/2}}
                   {\sqrt{|D_J|}}.
$$
具体地，以 $O_J$ 的整基展开 Lie 变量，系数顶微分相对于各嵌入微分的外积的乘子是嵌入矩阵行列式之逆，其绝对值为 $1/\sqrt{|D_J|}$，复处换实坐标仅添 2 因子。该顶微分在 $p$ 已是 Néron 生成元，因为这里有限 étale 的整数环 Weil restriction 与 Néron 模型相同。其余素位导致有理 $p$-单位。实处给 $\Omega_E$；每个复处给平行四边形的两倍面积 $\sqrt3|\Omega_0|^2$。这也可与 Burungale–Flach §1, Remark 2 的 different 行列式对照。因而
$$
 \Omega_{A/\mathbf Q}\sim_p |\Omega_0|^{p-1}Q^{-(p-1)/2}
                      \sim_p\Omega_R^{p-1}Q^{-(p-1)/2}.          \tag{4}
$$
最后的 $\Omega_R$ 指固定原椭圆曲线的正实周期；$\Omega_R/\Omega_0\in K^\times$，$(|\Omega_0|/\Omega_R)^{p-1}\in\mathbf Q^\times$ 且除固定有限集外为 $p$-单位。$Q^{(p-1)/2}$ 在 $p$ 是单位，但若做复绝对值或分母预算，这个判别式因子仍在。

## 统一元平方系数的有限公式

取实有理整数 $n=2\cdot3\cdot17Q$，它的主理想被 $\mathfrak f (q_1q_2)$ 整除且具有完全相同的素理想支撑。取 $T=\Omega_0/n\bmod\Lambda,\ \Lambda=\Omega_0O_K$。对 $a\in (O_K/nO_K)^\times$，定义
$$
 C_a=\frac{\Omega_0}{6n\Omega_R} e(a)^{-1}
       E_1^*(aT,\Lambda),\qquad
 M(q_1,q_2)=\sum_a \overline {C_a}\ \ell_1(a)\ell_2(a).         \tag{5}
$$
这里 $E_1^*(z,\Lambda)$ 是标准的完成 Weierstrass zeta，主部为 $1/z$；横线表示模 $p$ 的未分歧约化。对各理想按六个单位的生成元计数，固定余类的 lattice Eisenstein–Kronecker 在 $s=1$ 正则延拓，给精确
$$
       \alpha_{u,v}:=\frac{L(\bar\psi\vartheta_{u,v},1)}{\Omega_R}
              =\sum_a C_a\zeta_p^{u\ell_1(a)+v\ell_2(a)} .       \tag{6}
$$
未省略 primitive Euler 因子。也可先在收敛域把 $\sum \bar\psi(\mathfrak a)\vartheta(\mathfrak a)/N\mathfrak a^s$ 写为各 $a+nO_K$ 的平移格和，再逐项续至 $s=1$；此时 $\bar a/|a|^2=1/a$，把格换到 $\Lambda$ 得 $\Omega_0/n$ 的乘子。$u=0$ 或 $v=0$ 时 (6) 右端是同一固定 $n$ 的删 Euler 值。只有一个真新导子时根数负，故此删因子值为零；两个皆无时，$E(\mathbf Q)$ 秩二排除 $L(E,1)\ne0$（秩零 CM 定理），删因子值也为零。

每个 $C_a$ 在 $p$ 为未分歧整数，它的非固定坐标在 $K(E[n])$。确实 $E_1^*(z+w)-E_1^*(z)-E_1^*(w)$ 就是 Weierstrass zeta 加法中的割线有理函数。对阶 $n$ 的 $aT$ 从 $aT$ 依次加至 $(n-1)aT=-aT$；第一次取切线，其后第 $2,\ldots,n-2$ 倍都不是 $\pm aT$，所以所有割线分母、第一次的 $2y$ 在好 $p\nmid 6n$ 处为单位，因为素于 $p$ 的挠点阶在约化保持。从终项的奇性得 $-nE_1^*(aT)$ 是这些整割线项之和。$n^{-1}$ 与固定 $\Omega_0/\Omega_R\in K^\times$ 在大 $p$ 处是单位。$K(E[n])$ 于 $p$ 未分歧。所以 $K(\mu_p)/K$ 的全惯性将 (6) 的非零阶 $p$ 方向换为所有共同幂同时固定全部系数。在任一指定素位归一化 $v_\varpi(\varpi)=1$，任一非零中心即有
$$
 v_\varpi(\alpha_{u,v})
   =v_p\left(\prod_{a=1}^{p-1} L(\bar\psi\vartheta_{u,v}^a,1)/
                                       \Omega_R^{p-1}\right)
   =2+\operatorname{length}_{O_{F,\lambda}}\Sha(A/\mathbf Q)[p^\infty].
 \tag{7}
$$
第一等号是 $p-1$ 个等赋值因子和 $e=p-1$，第二等号由 (3)–(4)，不需要在有 $p$ 阶分歧的角色间另选周期。

两条完整坐标轴在所有阶 $p$ 特化上准确为零，因此 (6) 也等于
$$
 \sum_a C_a(\zeta_p^{u\ell_1(a)}-1)(\zeta_p^{v\ell_2(a)}-1).
$$
把两因子各除一次 $\varpi$ 即得 (1)，不需要提取任何未知高阶项。改变整数对数提升不影响 (5)，改两个生成元只乘两个已知非零标量的积。

$M$ 确实在 $\mathbf F_p$。模 $p$ 的常数和及两个一次和都消失，后两者由各轴的 $(\zeta_p^{\ell_i}-1)/\varpi$ 得到。对 $K(E[n])/K$ 的 Galois 元在 $n$-挠上写为 $[\gamma]$。有 $e(\gamma)=1$：对素于 $n$ 的良好理想 Frobenius，其 $\gamma=\psi((b))=e(b)b\bmod n$，而 $e(ub)=u^{-1}e(b)$ 对任一全局单位 $u$；Chebotarev 给全群。故 $C_a\mapsto C_{\gamma a}$，对数平移仅在 (5) 加入已消失的低次和。整个模 $p$ 整数环中的 (5) 是 Galois 不变量；有限 étale Galois 整数环下降给它属于 $O_K/p$，即使未分歧剩余次数被 $p$ 整除也成立。每个 (6) 的复值为实数：共轭理想与 $\vartheta^c=\vartheta^{-1}$ 给 $L(\bar\psi\vartheta,s)=\overline{L(\bar\psi\vartheta,\bar s)}$，所用 $\Omega_R$ 为实。复共轭将 $\varpi$ 换成 $-\varpi$ 乘一个模 $\varpi$ 为一的单位。因此它固定 (1) 的平方项；若全部中心为零则 $M=0$ 已明。故 $M\in(O_K/p)^{c=1}=\mathbf F_p$。

若 $M\ne0$，(7) 对所有分支给零 $\lambda$-Selmer。在两个新处外的原条件相同，各新处残余线横切原线；原严格核维数至少 $\dim\operatorname{Sel}_p(E)-2=\dim\Sha(E)[p]$，包含于零群，故原 $\Sha(E)[p]=0$，且原局部化满秩。反之若原 $\Sha(E)[p]=0$ 且指定两点的局部矩阵满秩，则按R1184的双处全局对偶，任一方向的残余通常新 Selmer 都为零。在已知至少一个非零中心的对上，对该方向用 (7) 得其准确统一元阶为二，遂 $M\ne0$。上述证明只用邻近秩零曲面的已证 BSD；没有以原秩二曲线的整精细 BSD 代替剩余非零输入。

## 选定研究素数上的偶性

在R1183的同一 $p$ 取一个真实秩一邻曲面 $A_1$。其 usual $\Sha(A_1/\mathbf Q)$ 有限且 $\dim\Sha(A_1)[\lambda]=\dim\Sha(E)[p]$。对它用相同的 $J,R$ 迹零模型；$R$ 的乘积主极化限制为 $h:A_1\to A_1^\vee$，核正是对角 $E[p]$。Rosati 在 $K(\mu_p)$ 同时共轭两因子，故固定 $F$。在唯一 $\lambda$ 处，绝对不可约剩余给 $h$ 所比较的两个 $O_{F,\lambda}$ 格同质，且指数 $p^2$ 恰给两个方向同乘一颗统一元。取全正的 $a\in F^\times$，$v_\lambda(a)=-1$，并乘素于 $p$ 的正整数以清其余分母，$ha$ 为 $p$ 处完美的有理极化；全正性保持极化锥。有限的 $\Sha(A_1)_p$ 上因而有非退化交替、关于 $O_{F,\lambda}$ 平衡的 Cassels–Tate 型。用迹对偶写成取值于 $F_\lambda/\mathfrak D^{-1}$ 的交替型（因 $2$ 可逆，平衡给 $\langle x,ax\rangle=0$）。逐选最大阶元及配对达到同阶的伴元分裂双曲块，每种统一元长度出现偶数次。故原 $r=\dim\Sha(E)[p]$ 偶，含惰性研究 $p$。如果原 $p$-初级通常群无限，则 $r\ge2$，(7) 和双处严格核下界遂给每个上述两导子方向 $\alpha_{u,v}\equiv0\bmod\varpi^4$，包含中心本来为零的方向。首矩的解析非零没有排掉这个四阶整除。