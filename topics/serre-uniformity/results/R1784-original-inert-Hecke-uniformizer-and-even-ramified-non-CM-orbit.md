# R1784　坏 Gaussian 的同余轨、偶次全歧系数域与原 $F$ 全部惰迹的联合首位

沿 R1783。取其中实际得到非零最小 Selmer 类 $z$ 的任一权 $h$：$s>M$ 时可取 $h_-$，且 $M<\nu$ 时也可取 $h_+$。令 $\eta=\eta_h^\emptyset$、$f=f_h$。新条件 $v_p(\eta)=1$ 下，$f$ 在其原权、平凡特征和精确水平 $N$ 上的最小剩余包，除 $f$ 外恰有**一个 $p$ 进 Galois 共轭轨**，全是非 CM 新型。该轨的任一新型 $g$ 的系数完备域对 $\mathbf Q_p$ 全歧、次数为正偶数 $2d$。以下由同一条原曲线选出该域的一致化元，并识别所有好惰素的首位。

## 1　实际标量扭与惰迹导数

在 $K$ 上写 $\gamma_D$ 为 $A_D[p]$ 的切向角色、$\gamma$ 为 $B[p]$ 的同轴角色。R1783.(2) 正轴时取 $S=1$、负轴时取 $S:z_0\mapsto z_0^p$（$z_0\in\mathbf F_{p^2}$）；分别令 $\delta_0=\gamma_D,\gamma_D^p$。有
$$ \bar\rho_f=\xi_h S\bar\rho_A S^{-1},\qquad
     \xi_h|_{G_K}=\gamma^h/\delta_0 .                                  \tag{1784.1}$$
确因两轴的比值相同，$\gamma^h/\delta_0$ 的 $p$ 次方等于自身，是 $\mathbf F_p^\times$ 角色，而且在实共轭下不变；将其延拓到 $G_{\mathbf Q}$、在实共轭取一。两块都取实共轭固定的 $O_{K_p}$ 基（未歧二次的半线性下降或 Hilbert 90），故在同一个反射处 (1) 也成立。这里用算术 Frobenius 及迹 $a_q$ 的 Deligne 表示；若对偶实现，则对整变形同时取对偶再采用相同的迹约定。

以 $I=\ker(T\to\mathbf Z_p)$ 记原最小剩余 Hecke 环在 $f$ 的增广。$T$ 对应固定行列式，晶体短权，所有异 $p$ 位最小。R1783 §4 已证其泛纤维由确切水平 $N$ 的互异新型构成，且唯一 CM 型为 $f$。这里按剩余 $\mathbf F_p$、有理 $f$ 取原整数环：DFG 构造中用于分裂有限特征的系数扩张可先对通用变形及迹环同时作忠实平坦基变，再下降；更具体，环由全部 Galois 迹生成，泛纤维中 $p$ 进共轭各分量随标记置换，在有理包中取这些迹的 $\mathbf Z_p$ 闭子代数。通用环对系数的基变由其可表性得到，满到该迹代数，在 DFG 的系数扩张后是同构，故原来已是同构。[DFG，§3.1 (70)–(72)、印 pp. 720–721 的 $R^\emptyset=T^\emptyset$ 与 §3.2](https://www.numdam.org/article/ASENS_2004_4_37_5_663_0.pdf)。

R1783 的 $z$ 经 $\operatorname{Ad} S$ 给 $\operatorname{Hom}(I/I^2,\mathbf F_p)$ 的非零元素，写作 $d_z$。为精确核定迹，取 $(1+\varepsilon\,\operatorname{Ad}S(z(g)))\bar\rho_f(g)$，$\varepsilon^2=0$。这是 (70) 的模 $p$ 切向在实际剩余迹上的读数：对角误差先用 R1783 §2 同一全局调基消去，边界在迹中零。对在 $A,F,f$ 都好且 $\ell\ne p$ 的素数，有
$$
 d_z(T_\ell-a_\ell(f))=
 \begin{cases}
 0,&\ell\text{ 在 }K\text{ 分裂},\\
 \xi_h(\mathrm{Fr}_\ell)\,\overline{a_\ell(F)/p^M},&
                           \ell\text{ 在 }K\text{ 惰}.
 \end{cases}                                                        \tag{2}
$$
因为分裂位的参考矩阵属 Cartan 而反线性矩阵迹零；惰位 $a_\ell(A)=a_\ell(f)=0$，用完整 $E_g=\rho_F\rho_A^{-1}-1$ 的首位乘 $\bar\rho_A(g)$ 即得 $a_\ell(F)/p^M$。即使不先消去对角边界，该位对角项乘反射仍属迹零反线性模。

通用环由迹生成，且好 Frobenius 的共轭类由 Chebotarev 稠密；一个非零切向必在其中某个迹上非零。因此存在好惰 $\ell_0$ 使 $v_p(a_{\ell_0}(F))=M$，并可避任意给定有限集。随后可取**任何**满足此条件的好惰 $\ell_0$，令 $x=T_{\ell_0}\in I$。若两个权皆适用，同一 $\ell_0$ 可共用，(2) 的 $\xi_h$ 按各权保留。

## 2　二次扭的全部分支与长度一

扭 $\epsilon_K$ 固定 $f$ 并保持整个最小变形问题。确在残余上有来自 CM 的自扭整标记（取整 $i$ 乘法，其在反射下变号），在 $p$ 为未歧二次扭、保持短晶体权和行列式；在每一异 $p$ 位，原最小惯性是有限 $p'$ 群，扭后也有限 $p'$（它是原惯性和二次有限像直积的一个商），到共同剩余的惯性仍单射，故仍最小。得到原有理局部代数的对合 $\iota$，在好素的 $T_\ell$ 上乘 $\epsilon_K(\ell)$，特别 $\iota x=-x$。其几何泛纤维中，$g=g\otimes\epsilon_K$ 的点皆有 $K$-CM：对不可约二维表示，一个自扭的非标量交织子在特征零代数闭包上分成两条线；在 $G_K$ 上两线稳定，外陪集交换，故为诱导，亦即有这个 CM 自扭的新型。R1783 最后已证明这种点只有 $f$。故其余几何点全部两两配对。

$T$ 为有限平坦局部 $\mathbf Z_p$ 代数，剩余域 $\mathbf F_p$。若 $v_p(\eta)=1$，DFG (70) 和 Th.3.7 给 $I/I^2\simeq\mathbf Z/p$。(2) 使 $x$ 在 $I/(I^2+pI)$ 生成。若 $\mathfrak m=(p,I)$，Nakayama 给 $I=xT$，从 $T=\mathbf Z_p+I$ 逐次代入（$x\in\mathfrak m$、$T$ 完备）得 $T=\mathbf Z_p[x]$：右端含全部有限断项，而 $x$ 在有限代数上整，所以右端亦有限且闭。模 $p$ 后 $x$ 幂零。对 $\mathbf Z_p$ 自由模 $T$ 的乘 $x$ 特征多项式首一，度等于迹环的秩，产生满射 $\mathbf Z_p[X]/(\mathrm{char}_x)\twoheadrightarrow T$，两侧同自由秩故同构。泛纤维约化，$x$ 已分离全部几何点，故 $0$ 是单根且对应 $f$。其余根由 $\iota$ 成互异的正负对，所以
$$
 T=\mathbf Z_p[X]/(X P(X^2)),\qquad P(Y)\equiv Y^d\bmod p,\qquad
                         v_p(P(0))=1 .                               \tag{3}
$$
最后一式来自 $I/I^2=(X)/(X^2,XP(X^2))$。$d\ge1$ 因 $I/I^2\ne0$。$P(X^2)$ 是 Eisenstein 多项式，故给唯一另一个 $p$ 进 Galois 轨，$\mathbf Q_p(a_{\ell_0}(g))$ 正是每个该轨 $g$ 的系数完备域（整个迹代数由 $x$ 生成）。其次数 $2d$，一致化元 $\varpi=a_{\ell_0}(g)$。$\iota$ 在这个域内是 $\varpi\mapsto-\varpi$ 的自同构。这不要求不同正规化新型各自有理。

## 3　原 $F$ 所有惰迹与这个均匀元

对任一 $\ell\nmid pN N(F)$ 在 $K$ 惰，$T_\ell$ 在 (3) 下为奇多项式：从一个整多项式代表减去其 $X\mapsto-X$ 像再除以 $2$ 即得。它的一次系数 $c_\ell$ 模 $p$ 不受代表选择影响，由 (2) 与 $d_z(x)\ne0$ 得
$$
 \overline{\frac{a_\ell(g)}{\varpi}}=
 \bar c_\ell=
 \frac{\xi_h(\mathrm{Fr}_\ell)\,\overline{a_\ell(F)/p^M}}
      {\xi_h(\mathrm{Fr}_{\ell_0})\,\overline{a_{\ell_0}(F)/p^M}}
                    \quad\in\mathbf F_p .                            \tag{4}
$$
若右端为零，奇多项式的线性项属于 $p\varpi\,\mathcal O_g\subset\varpi^3\mathcal O_g$，其它项本来就被 $\varpi^3$ 整除。因此同一张非 CM 新型给
$$ v_p(a_\ell(F))=M\ \Longleftrightarrow\ v_\varpi(a_\ell(g))=1,\qquad
 v_p(a_\ell(F))>M\ \Longleftrightarrow\ v_\varpi(a_\ell(g))\ge3 .    \tag{5}$$
允许 $v(0)=\infty$。分裂好位的 $T_\ell$ 则为偶多项式，$a_\ell(g)\equiv a_\ell(f)\bmod\varpi^2$。由此若相应实际非 CM 剩余包在 $p$ 的系数完备域都没有上述偶次全歧轨，给定原见证就迫 $v_p(\eta)\ge2$。$v_p(\eta)>1$ 时本文没有由长度单独推单生成或全歧性；$s=M$ 亦没有这里的原未歧首退作输入。
