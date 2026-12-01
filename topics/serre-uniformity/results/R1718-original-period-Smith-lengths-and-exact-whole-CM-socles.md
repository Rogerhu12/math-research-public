# R1718　完整周期理想的两个 Smith 指数及各精度真正可用的 CM 两端

沿 R1268、R1269、R1672、R1674、R1713–15 的原权二整格。固定 $p=6k-1\equiv11\bmod12$，$n=k-1$，$W$ 为原未分歧系数环，剩余域记 $\mathbf k$。设 $t=v_p(\eta)=v_p(S_p)\ge1$，取完整 $\bar\chi$ 直因子。下文允许 $t=l$、原周期理想在部分特征零因子为零。给定 $1\le s\le t$，本篇确定哪些原 CM 母与原负前驱的组合在模 $p^s$ 来自真实 whole；尤其在新覆盖的等深分支，何时能以两个无首位补偿的输入施行 R1699 的总读数。全篇纸证。

## 1. 真实余切对偶与末端的单位

写 $e'=e_{\rm loc}e,\ g=a_{\rm CM} e,\ w=L g,\ qw=g-\eta e$；$w_\chi=e_{\rm loc}w$。R1714 §5、R1715 §1 的单生成和分次论证对任意 $t\ge1$ 给
$$
 \mathbb A_\chi=W[q]/(qH(q^2)),\qquad
 R=e_{\rm loc}\mathcal R=W[z]/H(z),\quad z=q^2,\quad
 H\equiv z^h\bmod p,\quad v_pH(0)=t,\quad h\ge1 .
$$
$\gamma=\eta/H(0)\in W^\times$，$H$ 首一。$t>1$ 时下文不用 $H$ 不可约。在 $\Phi(r,s')=(q^2re'+qs'e')$ 的原本原嵌入中，取
$$
 r_h=\gamma\,\frac{H(z)-H(0)}z\in R,\qquad
 \Phi(r_h,0)=g-\eta e',\qquad \Phi(0,r_h)=w_\chi .                 \tag{1}
$$
多项式的分子先在 $W[z]$ 整除再取余。由 $qw=g-\eta e$ 以及 $q$ 在其它 Fitting 因子整可逆，$(1-e_{\rm loc})w=-\eta q^{-1}(1-e_{\rm loc})e$，故模 $p^s$ 真有 $w_\chi=w$；当 $s>t$ 不作这个替换。R1268.21–22 在 $R$ 的原完美关联型为 $\vartheta(uv)=\mathscr B(qu e',q v e')$。对于 $c\in R$、任一 even 提升 $\widetilde c$，由自伴与 $\mathscr B(g,ae)=\chi(a)$ 得
$$
 \vartheta(r_h c)
 =\mathscr B(g-\eta e',\widetilde c e')
 \equiv c(0)\pmod {p^s}.                                         \tag{2}
$$
这里 $\chi(\widetilde c)\bmod p^s$ 确是 $c(0)$，因 $\chi(q)=0$、$H(0)\in p^sW$。所以原 $\vartheta$ 与 $r_h$ 配合时在剩余标记上常数恰为一。$g,w_\chi$ 约化各为本原且在相反的 deck：$g$ 本原，$\bar q\bar w_\chi=\bar g$。

取原 $v=xe+qye$，$X_0=e_{\rm loc}(x\bmod Wa_{\rm CM})$，$Y_0=e_{\rm loc}y$，$I_\chi=(X_0,Y_0)\subset R$。置
$$
 M=R(Y_0,-X_0),\qquad M^{\rm sat}=(M\otimes_W E)\cap R^2,\qquad
 E=\operatorname{Frac} W .
$$
$\Phi(M^{\rm sat})$ 乘原 $-d_\zeta\iota$ 即真实 $\mathcal M$ 的该直因子。R1268.25–32 的对偶是
$$
 (M^{\rm sat})^\vee=I_\chi,\qquad
 R^2\longrightarrow I_\chi,\quad(c,d)\longmapsto cY_0-dX_0.       \tag{3}
$$
更明确，$R^2$ 经 $\vartheta$ 的两个配对识别为自身对偶。$(c,d)$ 限制到 $\mu(u)=u(Y_0,-X_0)$ 时读数为 $\vartheta(u(cY_0-dX_0))$，而饱和子格的每个 $W$ 线性泛函都可延到 $R^2$。这给 (3)，保持 $R$ 作用及嵌入，无须 $I_\chi/pI_\chi\hookrightarrow R/pR$。

## 2. 每一 $s\le t$ 的两个实际可达方向

置 $W_s=W/p^sW$，$C=I_\chi/zI_\chi$。$z$ 在 $R_E$ 可逆，因为 $H(0)\ne0$；所以 $C$ 是有限 $W$ 模，且 $H(0)C=0$。把 (3) 与 $W_s$ 对偶后取被 $z$ 杀的部分，得到
$$
 (M^{\rm sat}/p^sM^{\rm sat})[z]
       =\operatorname{Hom}_W(C,W_s).                              \tag{4}
$$
此处 $[z]$ 表示乘 $z$ 为零的核；这在模 $p$ 时就是 $\mathbf k[z]/(z^h)$ 作用的 socle。$M^{\rm sat}$ 的原本原性使左边嵌入 $(R/p^sR)^2$，整 $\Phi$ 的本原性使下一步仍是原 Lie 格中的嵌入。对 $\lambda\in\operatorname{Hom}_W(C,W_s)$，把它与 (3) 复合后实际读数为
$$
 c(0)\lambda([Y_0])-d(0)\lambda([X_0]).
$$
式 (2) 和 $\vartheta$ 的完美性严格反演到 $(r_h\lambda([Y_0]),-r_h\lambda([X_0]))$。故在原 $\Lambda/p^s$ 中
$$
 \boxed{\quad
 \Phi\bigl((M^{\rm sat}/p^sM^{\rm sat})[z]\bigr)
  =\{\lambda([Y_0])g-\lambda([X_0])w:
                         \lambda\in\operatorname{Hom}_W(C,W_s)\}.
 \quad}                                                            \tag{5}
$$
换为原余切后整体乘 $-d_\zeta\iota$。反过来，若某个 $\alpha g+\beta w\bmod p^s$ 是真实 whole 的约化，它由 $q^2$ 杀（$q^2w=-\eta qe$）、在其它直因子为零，故确须属于 (5)。这是纯两端**不另加** $p$ 倍其它方向的准确充要条件。并未把某个整 $g,w$ 直接称作 whole。计算 $C$ 时应取完整 $X_0,Y_0$，不能以它们在 $R/zR$ 的两个像替换 $C$。

记
$$
 C\simeq W/p^{a_1}W\oplus W/p^{a_2}W,\qquad t\ge a_1\ge a_2\ge0 .
$$
至多两项因 $[X_0],[Y_0]$ 生成 $C$。$C=0$ 等价 $I_\chi=0$，由 $R$ 局部、$z$ 属极大理想、Nakayama 即得。$C$ 的抽象分解只用来计数；(5) 中的两系数始终由原 generator 评价确定。将 (5) 模 $p$ 的像取在实际两端平面中，其维数准确为 $\#\{i:a_i\ge s\}$：在 $W/p^{a_i}$ 上向 $W_s$ 的同态值恰为 $p^{\max(0,s-a_i)}W_s$，$[X_0],[Y_0]$ 生成使模 $p$ 的评价仍可检出每个剩余同态。特别：

* $a_2\ge1$ 时整个 $\mathbf k\bar g\oplus\mathbf k\bar w$ 都可从真实 whole 模 $p$ 读取。
* $s\le t$ 时两个端点分别能无附加项地从 whole 模 $p^s$ 读取，当且仅当 $a_2\ge s$。充分性还须一小步：此时 (5) 的模 $p$ 评价像全，故在 $W_s^2$ 内由 Nakayama 已满。必要性由上一维数。仅有一条非零可升线时，其方向仍按 (5) 而非任选一端。
* 当 $t\ge2,\ a_2\ge2$，可对两个经 (5) 取得的真 whole 模 $p^2$ 提升施 R1693、R1699 的同一 $\Theta_g/u_g,\Theta_w/a_{\ell_0}$、同一标记 $y_0$ 的完整 $J_\pm,G_{\star,\pm}$ 及公共 Hensel 数字。其本位 $L_{\hat y}$ 仍须先在原模内合计后除 $p$。若 $a_2=1$，则不能用无补的两个端点作同一推论；相应的一条或两条真实提升必须保 $pP$ 差给的 $R_0$ 行。这不妨碍任何已由其它整关系另外付出补偿的测试。

## 3. 全部活跃因子的长度预算

把 $H$ 在 $E[z]$ 上分解为不同首一不可约多项式 $H_i$（原泛纤维约化见 R1269 §1，首一因子属于 $W[z]$）。定义 $A$ 为在 $E[z]/H_i$ 中 $X_0,Y_0$ 至少一项非零的指标集。则
$$
 t_A=\sum_{i\in A}v_p(H_i(0)),\qquad t_{\rm in}=t-t_A,\qquad
 \boxed{\ a_1+a_2=t_A\ }.                                        \tag{6}
$$
证明是将 $z$ 作用于本身自由 $W$ 格 $I_\chi$。其泛纤维恰为上述 $A$ 的满域之积，行列式赋值为右边，余核即 $C$；没有引入各因子的整投影。每个 $H_i\bmod p$ 是 $z$ 的正幂，所以每个非空遗漏因子严格消费至少一单位长度。

令 R1672 的 $l=\min(t,v b_0,v b_1)$。原 (1269.2–4) 给 $R/zR=W/\eta W$，$C\to R/zR$ 的像为 $(p^l)/(p^t)$。因此 $a_1\ge t-l$，连同 (6) 得
$$
             a_2\le l-t_{\rm in}.                                  \tag{7}
$$
例如 $l=1<t$ 且 $a_2>0$ 时，(7) 迫 $t_{\rm in}=0,\ a_2=1,\ a_1=t-1$；全部泛分支确都活跃。在 $t=2$ 两条可用的 $\bar g,\bar w$ 都不能无补升到 $p^2$ 的非零剩余方向；$t\ge3$ 则其所有无补可升向量的剩余像恰一条线。这是同原周期短因子的限制，不能用 $R/(I_\chi,z)$ 的长度 $l$ 单独作为所有 $p^2$ 提升的阶。$t=l=1$ 且活跃时自动 $(a_1,a_2)=(1,0)$，(5) 与 R1715 的一维实际顶行一致。若 $I_\chi=0$，两阶皆零，全部结论读为空行。

上述两个长度可不先分出各特征零根：在 $1,z,\ldots,z^{h-1}$ 中以乘 $X_0$、$Y_0$ 两矩阵的列生成整个 $I_\chi$，在它的实际 $W$ 基上取乘 $z$ 的 Smith 形即可。若要真系数，则在这个商中保 $[X_0],[Y_0]$ 后按 (5) 求值，不能只留两个指数。

## 4. 原 $r$、两条 Abel 多项式及根数

现在只取 $s=1$。$t\ge1$ 给 R1672 §2 的真实物理首中心 $\ell_A S_g=A,\ \ell_A S_w=-D_*(1-b^3)$（同 (1674.5) 规范）。若原 P3 成立，$D(r)=\chi D_*$，$\chi\in\mathbf F_p^\times$，$r$ 保同一 $H^{-3}$ 增长前缀和两个真实尾；若还施 P2，它仍是 $[X^{2k}]r(1-X)^{2k-1}H=0$。照 R1672/74 定
$$
 U=A_1f^5/h_0,\qquad V=f^5D(r)(X(T))/h_0^2,\qquad
 \mathfrak F_y(J)=\sum_{i=1}^n\binom{3/2}{3i}y^i[T^{n-i}]J .
$$
这里 $T=X(G/F)^3$，$f=F(X(T)),\ h_0=G(X(T))$；$h_0$ 与 §1 的整链长 $h$ 无关。两个端的真首层轮廓是 $\mathfrak F_y(U),\mathfrak F_y(V)$ 各乘原 R1672.(3–4)/1674.(5) 的非零尺度（负端含 $-\chi^{-1}$），且 $y=-3A_1^6 w_{\rm disc}$。

对所有充分大 $p$，这**两个多项式线性独立**。若一个非平凡组合的负系数为零，正母 $U(0)=A_1\ne0$ 及 $i=n$ 的二项单位已排。否则各 $i=1,\ldots,n$ 的二项系数都是单位，全部低于 $T^n$ 的组合系数为零，$X\leftrightarrow T$ 切向一且 $f,h_0$ 为单位，逼出 $D(r)(X)\equiv cG(X)\bmod X^n$。R1672.(5–9) 由 $r_0,\ldots,r_7$ 的真实固定低前缀及有理六次差分在辅助模 $31$ 为 $18$，排除了所有 $c$，包括 $c=0$。这里排除那一固定有理证书的有限个素因子，不借有限数学窗口外推。

所以 $I_\chi$ 只要活跃，(5) 的每个非零剩余端组合都给一个非恒零的真 whole 多项式。其次数 $\le n$ 且在零处消失，几何非零共同首根至多 $n-1$ 个；这一说法不要求 $t>l$。若 $a_2>0$，两端各自可用，须同时消掉上述两个独立多项式，几何非零共同首根至多 $n-2$ 个：它们的公因式若有次数 $n$，则两个次数 $\le n$ 的多项式成比例；零已是一个共同根。这些界按真实 P3 假设给出，无需先假所有 whole 根都给 P3。$a_2>0$ 本身没有排除某个指定 $y_0$，$a_2\ge2$ 也没有单独付出 R1699 的指定深轴非零。原其它整因子的测试与共同 Hensel 数字仍全保留。

来源：R1268.(20–32)、R1269.(1–5) 的整关联型、周期理想和正规负前驱；R1672.(1–9)、R1674.(4–8) 的原两端及有限有理证书；R1693/1699 的真整总读数；R1713–15 的满同余理想及首次分歧分支。
