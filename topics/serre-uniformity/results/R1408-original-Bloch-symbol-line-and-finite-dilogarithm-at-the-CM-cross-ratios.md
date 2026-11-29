# R1408　原完幂交比的 Bloch 符号线与有限二重对数的共同零条件

2026-11-29。取 R1366 的同一四个固定 $d$、充分大同指标原完幂、固定 $S_3$ 域 $H$、$K=\mathbf Q(\sqrt{-d})$、$\epsilon=\epsilon_d$ 及原 $p\equiv5\bmod6$ 惰性条件。同一三同源标记给 $\alpha=\lambda(-Q),\,\beta=1-\alpha,\,x=\lambda([p]Q)$。取原任意标量 $c\in\mathbf F_p$、整数代表 $c_0$ 及 $U,V\in H^\times$，所以 $x=\alpha^{c_0}U^p,\ 1-x=\beta^{c_0}V^p$。令 $E=H(\zeta_d)$，$\tau=\sum_{a=1}^{d-1}\epsilon(a)\zeta_d^a$。存在一个由同一原点规定的标量 $b\in\mathbf F_p$，使对所有 $w\mid p$，在 $E_w$ 的剩余域中写 $A=\bar\alpha,\ S=A^{1/p}$，有
$$
   (c-1)L_1(S)=0,\qquad
   -(1-c^2)\frac{L_2(S)}{1-A}
     =b\,d\,\epsilon(p)\bar\tau\,
                       \frac{B_{p-2,\epsilon}}{p-2},\qquad
          L_j(T)=\sum_{h=1}^{p-1}\frac{T^h}{h^j}.                    \tag{BL.1}
$$
尤其若 $c\ne\pm1$ 且 $p\mid B_{p-2,\epsilon}$，则六个实际共轭交比的逆 Frobenius 像均为 $L_1,L_2$ 的公共零点。若 $c^2=1$ 且这个 Bernoulli 数在 $p$ 为单位，则原 $[x]-[\alpha]$ 在 $\mathcal P(H)/p$ 为零，其中 $\mathcal P$ 是五项关系的 pre-Bloch 群。证明不在尚未算出的共同调节子上作除法。

R1133 §11 与 R1155 §§1–3 已在原 full-level Weierstrass 单位方程上支付通用根代数和有限二重对数读数，R1177 支付其 syntomic / 正向 Frobenius 符号；R1147 的规范 proper 盖来自通用椭圆模空间的 $4,8,12$ 次有限矩。这里另以四个固定 $H$ 上的同指标点对 $x,\alpha$ 构成整边界为 $pW$ 的原符号差，证明 $W$ 的全部 tame symbols 消失，再比较同一全局 Bloch 格的符号线及固定二次 Gauss 和。使用的 $D(z)$ 是五项关系上的修正 Coleman 函数，也就是 R1155 (1155.7) 的 Lie 中央坐标之负；此处没有把它当 R1177 的正向 Frobenius 矩阵。

## 1　原度二边界的所有有限位

对域 $F$，$\mathcal P(F)$ 由 $[t]$、$t\notin\{0,1\}$ 按五项关系生成。此节张量 $\mathbf Z_{(p)}$，使 $2,3$ 可逆。写 $\partial[t]=t\wedge(1-t)$，$\mathcal B(F)=\ker\partial$。Suslin，*K₃ of a field and the Bloch group*，§1 (1.2)、Lemmas 1.2–1.5 给
$$
 0\longrightarrow\mathcal B(F)\longrightarrow\mathcal P(F)
   \xrightarrow{\partial}\bigwedge^2 F^\times
      \longrightarrow K_2^M(F)\longrightarrow0 .
$$
原文用反对称张量商；与外积的差由 $2$ 杀，此处已逆 $2$。倒数和 $t\mapsto1-t$ 在该群把 $[t]$ 变为 $-[t]$（原恒差被 $6$ 杀）。[Suslin 原文](https://www.maths.dur.ac.uk/users/herbert.gangl/Suslin_K3_Bloch_group.pdf)。同一外积正合列及模 $p$ 连接的逐项证明也见 [Calegari–Garoufalidis–Zagier，§6 (37)–(38)，pp. 414–415](https://math.uchicago.edu/~fcale/papers/CGZ.pdf#page=32)

令 $C=[x]-c_0^2[\alpha]$。在乘法群的双线性外积中正好有
$$
 \partial C=pW,\qquad
 W=c_0(\alpha\wedge V+U\wedge\beta)+p\,U\wedge V.                  \tag{BL.2}
$$
$W$ 的 Milnor 类为 $p$ 挠。对任一归一化有限赋值 $v$，$\alpha,\beta$ 是单位。若 $u=v(U)>0$，则 $v(V)=0$，$W$ 的 tame symbol 是 $(\beta^{c_0}V^p)^{-u}$ 的剩余，即一，因为 $1-x\equiv1$。若 $v(V)>0$ 则同一式交换两项且逆转，也为一。若两者皆单位，符号为一。当 $v(U)$ 或 $v(V)$ 为负，两者皆等于 $-e<0$，由于 $x+(1-x)=1$。乘上 $(-1)^{pe^2}$ 的实际 tame 符号后，结果是
$$
              \left(\frac{-\beta^{c_0}V^p}{\alpha^{c_0}U^p}\right)^e
                 \equiv1 .
$$
因此每个有限位都未留下 tame 类，包括 $2,3,d,p$。由 Matsumoto 及整数环的定位正合列，$W$ 的类属于固定有限群 $K_2(\mathcal O_H)[p]$，充分大 $p$ 下为零。特别可在 $\mathcal P(H)\otimes\mathbf Z_{(p)}$ 取 $E_0$ 使 $\partial E_0=W$，故 $C-pE_0\in\mathcal B(H)\otimes\mathbf Z_{(p)}$。两种选择只差 $p\mathcal B(H)$。$\bigwedge^2H^\times$ 没有 $p$ 挠：主理想群为自由理想群的子群、单位模根单位自由，而 $\mu(H)$ 的阶素于 $p$。这也给 $\mathcal B(H)/p\hookrightarrow\mathcal P(H)/p$。所以 $C$ 指定一个真正的 $\mathcal B(H)/p$ 元素；更换 $c_0$ 只改 $p$ 倍。以上没有将整个 $K_2(H)$ 当有限群。

## 2　固定显式的二次 Bloch 线

R1366 的同一三标记使 $x$ 和 $\alpha$ 受同一六交比置换。用 §1 的两个变换，在 $\mathcal P(H)/p$ 中二者均按 $S_3$ 符号变换，故 $C$ 的 Bloch 像也是符号型。过固定 Galois 域 $E=H(\zeta_d)$，仍取同一符号，也就是 $\epsilon$。在 $\mathcal B(E)$ 有固定整数元
$$
                   \mathcal G_d=d\sum_{a=1}^{d-1}\epsilon(a)[\zeta_d^a] .
$$
$d$ 杀掉每个 $\zeta_d^a$ 在乘法群的类，故边界确为零。它按 $\epsilon$ 变换。Borel 的 Bloch–Wigner 调节子将固定数域的 Bloch 群模有限挠嵌为复嵌入共轭反号实函数空间中的满格。可见 Neumann–Yang，*Rationality problems for K-theory and Chern–Simons invariants*，§2 Borel's Theorem、Proposition 2.1，以及 Suslin 原文 Theorem 5.2。[Neumann–Yang 原文](https://www.math.columbia.edu/department/neumann/preprints/cs2.pdf)。因 $\epsilon$ 为奇一维角色，反号函数中的 $\epsilon$ 重数为一。所选复嵌入上 $\mathcal G_d$ 的调节子是 $d\,\operatorname{Im}(\tau)L(2,\epsilon)$：把 $D(\zeta_d^a)$ 写成绝对收敛的正弦级数，再取二次 Gauss 和。$\tau^2=-d$，$L(2,\epsilon)$ 的绝对收敛 Euler 乘积非零，所以这给固定有限指数的线，兼顾有限挠及幂等元分母后，对充分大 $p$ 仍为基。于是有惟一 $b\in\mathbf F_p$ 使
$$
                     C=b\mathcal G_d\quad\text{于 }\mathcal P(E)/p . \tag{BL.3}
$$
这里可直接在 $E$ 中使用显式循环元，不把单个 $[\zeta_d]$ 说成 $K$ 中的符号。$\mathcal B(H)\otimes\mathbf Q$ 到 $\mathcal B(E)\otimes\mathbf Q$ 单射、两边为固定有限生成群，故除固定有限素数后模 $p$ 仍单射。因此 (BL.3) 的 $b=0$ 也使原 $C$ 在 $\mathcal P(H)/p$ 消失。

## 3　对未知 $p$ 倍修正仍可取模 $p^3$

取 $E$ 的任一 $p$ 位，$\mathscr K=E_w$ 未分歧；固定 $\log p=0$ 且在 Teichmüller 单位取零的分支，用
$$
              D(z)=\operatorname{Li}_2(z)+\tfrac12\log z\log(1-z).
$$
Coleman 的此修正五项函数在倒数及 $1-z$ 下反号，微分为 $\frac12(\log z\,d\log(1-z)-\log(1-z)\,d\log z)$。de Jeu，*Describing all multivariable functional equations of dilogarithms*，Proposition 2.10 前及其证明开头，明确了原五项关系与符号。[作者原文](https://arxiv.org/pdf/2007.11014#page=6)。Besser，*Finite and p-adic polylogarithms*，Compositio 130 (2002)，Proposition 2.1、Corollary 2.2，给非一 Teichmüller 单位 $\widehat A$：
$$
         \operatorname{Li}_2(\widehat A)\in p^2\mathcal O_{\mathscr K},
      \qquad \frac{\operatorname{Li}_2(\widehat A)}{p^2}
                 \equiv-\frac{L_2(A^{1/p})}{1-A}\pmod p .            \tag{BL.4}
$$
[原文 pp. 216–217](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D774D4C2F39AFE47B91F6A571A3E70CB/S0010437X02000076a.pdf/finite-and-p-adic-polylogarithms.pdf#page=2)。

对任一 $z\in\mathscr K\setminus\{0,1\}$，有在 $\mathcal O_{\mathscr K}/p^2$ 中的加性公式
$$
 D(z)\equiv-\nu(z\wedge(1-z)),\qquad
 \nu(r\wedge t)=v(r)\log t-v(t)\log r,\quad v(p)=1.                 \tag{BL.5}
$$
若 $z,1-z$ 均单位，右边零，左边由 (BL.4) 及在 $\widehat{\bar z}$ 的 $p$ 盘内积分上述微分属于 $p^2$。若 $v(z)>0$，则 $\operatorname{Li}_2(z)=z+O(p^2)$（$j\ge2$ 时 $jv(z)-2v_p(j)\ge2$），对数积是 $p^2$ 的倍数。右边 $-v(z)\log(1-z)\equiv v(z)z$ 模 $p^2$，而 $v(z)=1$ 或 $z\in p^2$。余两种情形由倒数或 $1-z$ 归到此例；$\nu$ 杀掉含 $-1$ 的项。故 (BL.5) 对所有参数成立，并线性延及 $p$ 整组合。

$U,V$ 在每一 $p$ 位都是单位，因为原 $x\equiv\alpha,\ 1-x\equiv\beta$，见 R1366 的 Frobenius 平方 $[-p]$；系数本身是全单位。因此 (BL.2) 的 $W$ 满足 $\nu(W)=0$。由 (BL.5)，任一 $\partial E_0=W$ 的 $E_0$ 都有 $D(E_0)\in p^2\mathcal O_{\mathscr K}$，即使其个别符号的参数不是好单位。且对任何 Bloch 类 $T$ 均有 $D(T)\in p^2\mathcal O_{\mathscr K}$。在 §2 的实际 Bloch 格中取 $b$ 的整数代表，有 $C=pE_0+b\mathcal G_d+pT$（允许 $p$ 整系数，$T$ 为 Bloch 类）。所以
$$
           D(x)-c_0^2D(\alpha)\equiv bD(\mathcal G_d)\pmod {p^3}.    \tag{BL.6}
$$
只用 $C=b\mathcal G_d\bmod p\mathcal P(E)$ 而不控修正边界，不足以作这个精度的比较。

## 4　同一标量消去第一位，显示真实二阶数

仍写 $A=\bar\alpha,\ B=1-A,\ S=A^{1/p}$。定义 $q(y)=(y/[\,\bar y\,]-1)/p\bmod p$ 于单位，$[\,\bar y\,]$ 是 Teichmüller 提升。置 $a=q(\alpha),\,a'=q(\beta),\,T=(x-\alpha)/p\bmod p$。原两个 $p$ 次幂给
$$
 T=(c-1)Aa=-(c-1)Ba',\qquad Aa+Ba'=L_1(S).
$$
后一式与 R1405 §3 相同，用 $[1-S]^p\equiv(1-[S])^p\bmod p^2$ 展开 $1=\alpha+\beta$ 即可。因此 $(c-1)L_1(S)=0$。

以 $x=\alpha+p t$ 写 Coleman 微分；模 $p^3$ 的积分中 $\log x/p=a+t/A,\ \log(1-x)/p=a'-t/B$ 取模 $p$。两个线性 $t$ 项抵消，得到
$$
   \frac{D(x)-D(\alpha)}{p^2}
                     \equiv-\frac{T(Aa+Ba')}{2AB}=0\pmod p .
$$
积分的精度可逐项看：在 $\alpha+p t$ 的两次对数或对数导数展开中，第 $j$ 次原函数除 $j$，另一个对数分母至多有 $\max_{1\le h<j}v_p(h)$ 的损失；$j\ge3,p>37$ 时 $j-v_p(j)-\max_{1\le h<j}v_p(h)\ge3$。$j=1,2$ 即以上显示项。若 $c\ne1$，在同余类 $A$ 的任意单位 $y,1-y$ 都有 $Aq(y)+Bq(1-y)=L_1(S)=0$，同一积分也给 $D(\alpha)\equiv D([A])\bmod p^3$。故 (BL.6) 左边除以 $p^2$ 模 $p$ 是 $-(1-c^2)L_2(S)/(1-A)$；$c=1$ 时两边这个表达式均为零，无需将 $D(\alpha)$ 换为 Teichmüller 值。

计算 (BL.6) 右边。所有 $d$ 次根均 Teichmüller，故由 (BL.4)，$p^{-2}D(\mathcal G_d)\equiv -dS_d$，其中
$$
 S_d=\sum_{a=1}^{d-1}\epsilon(a)
                \frac{L_2(\bar\zeta_d^{\,a/p})}{1-\bar\zeta_d^{\,a}} .
$$
这里 $a/p$ 为模 $d$ 乘 $p^{-1}$。换 $a=p b'$，并用 $(1-z)^{-1}=-d^{-1}\sum_{n=0}^{d-1}n z^n$ 于非一 $d$ 次根。Gauss 和给
$$
 S_d=-\frac{\epsilon(p)\bar\tau}{d}
        \sum_{j=1}^{p-1}j^{-2}\sum_{n=0}^{d-1} n\epsilon(j+pn).
$$
令 $\theta=\epsilon\widetilde\omega^{-2}$。将 $B_{1,\theta}$ 按 $j+pn,\ 1\le j<p,\ 0\le n<d$ 分块，其中 $\sum_n\epsilon(j+pn)=0$，每组的 Teichmüller 特征只依 $j$。准确除去 $dp$ 后模 $p$ 给
$$
  B_{1,\theta}\equiv d^{-1}\sum_{j=1}^{p-1}j^{-2}
                                          \sum_{n=0}^{d-1}n\epsilon(j+pn).
$$
R1402 §5 的平滑及 Euler 因子已付 $B_{1,\theta}\equiv B_{p-2,\epsilon}/(p-2)$。故 $p^{-2}D(\mathcal G_d)\equiv d\epsilon(p)\bar\tau B_{p-2,\epsilon}/(p-2)$，得到 (BL.1)。$\bar\tau^2=-d\ne0$，$1-A\ne0$。当 $c^2=1$ 且右端 Bernoulli 数为单位，$b=0$，由 §2 的固定域格注入给原 pre-Bloch 消失。若 $c\ne\pm1$ 且该数被 $p$ 整除，则 $L_1(S)=L_2(S)=0$，在三个 $p$ 位和实际六个交比上一致成立。两种必要式均不假定这些固定点之外的有限多项式没有公共零点，也未作 Bloch 类与 R1402 非交换路径类的无源认同。全文纸证，无数学程序。

## 5　固定整六次式处的准确重数

对 $c\ne\pm1$、$p\mid B_{p-2,\epsilon}$ 的共同零支，还能写成固定整式的整除。令
$$
       f_d(T)=256(1-T+T^2)^3-j(A_d)T^2(1-T)^2.
$$
确是原模量：若 $z=X(Q)$，则 $\alpha\beta=-z^3/4$，故 $j(\alpha)=64(z^3+4)^3/z^6$；原三同源的 $X([\sqrt{-3}]Q)=-(z^3+4)/(3z^2)$，R1337 的原 $j(A_d)=-1728 X(P)^3$。所以六个不同共轭正是 $f_d$ 的六根。$p$ 足够大时它们模 $p$ 仍不同；$H_w/\mathbf Q_p$ 的 Frobenius 是换位，$S_3$ 在六标记上为自由置换，故六个剩余值均不在 $\mathbf F_p$。逆 Frobenius 仍置换同一六个值。因
$$
 L_1'(T)=\frac{T-T^p}{T(1-T)},\qquad L_2'(T)=L_1(T)/T,
$$
六个根各在 $L_1$ 中重数恰一、在 $L_2$ 中重数恰二。因此 $f_d\mid L_1,\ f_d^2\mid L_2$；各个相应不可约因子的重数均已确定。该整除对全部原共轭同时成立，尚未证明这种整除在所有充分大素数上皆不成立。
