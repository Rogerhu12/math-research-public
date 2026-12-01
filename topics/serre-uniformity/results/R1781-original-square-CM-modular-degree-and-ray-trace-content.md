# R1781　原 CM 参考的好惰素标记以平方整除模次数及其完整 Euler 修正

令 $A=A_D$ 是 R1769 的两个有理 CM 参考之一：$K=\mathbf Q(i),\ A:y^2=x^3-Dx$，$D$ 为有符号平方自由整数，或 $K=\mathbf Q(\sqrt{-3}),\ A:y^2=x^3+D$，$|D|=D_1 D_2^2$ 无立方、$D_1,D_2$ 平方自由互素。令 $R=\operatorname{rad}|D|$，$\epsilon=\epsilon_K$，$N=N(A)=|\Delta_K|N\mathfrak f_D$。$g_D\in\mathbf Z\setminus\{0\}$ 始终是 R1769 用完整导子及实际点轨定义的整数。

对每个 $p>37$ 惰于 $K$ 且 $p\nmid D$，若有非 CM 有理椭圆曲线 $F$、$j(F)\in\mathbf Z$ 及实际全局同构 $F[p^n]\simeq A[p^n]$，$n\ge1$，则
$$
 2n\le v_p(g_D)+\sum_{q\mid R} v_p(q-\epsilon(q)).                 \tag{1781.1}
$$
其中 $q$ 遍历不同有理素数，分歧素取 $\epsilon(q)=0$。尤其 $p\parallel g_D$ 时，存在真正的 $q\mid R$ 使 $q\equiv\epsilon(q)\pmod p$，且 $q\ge 2p-1$。若所有 $q\mid R$ 都不满足这个同余，便有 $p^{2n}\mid g_D$。这里 $p\mid g_D$ 的原分支允许存在，(1) 将它与原整数 $D$ 的有理素因数相连。

## 1　原整格上的指数

R1778 已证 $F$、$F^\epsilon$、$A$ 三者同导子 $N$，且原整形式
$$h=(f_F+f_{F^\epsilon})/2$$
与 $f_A$ 的全部 Fourier 系数模 $p^{2n}$ 同余。两张非 CM 新型均与 $f_A$ Petersson 正交（此处只要各自与 $f_A$ 正交）。写 $\mathcal S=S_2(\Gamma_0(N),\mathbf Z)$，$f=f_A$，$M=\mathcal S/(\mathbf Z f+(\mathcal S\cap f^\perp))$。$x=(f-h)/p^{2n}$ 属于 $\mathcal S$。$p^{2n}x$ 的类为零，且若 $dx$ 属分母，则在 $\mathbf Q f$ 上作 Petersson 投影得 $df/p^{2n}\in\mathbf Z f$，所以 $p^{2n}\mid d$。这在同余商中给出阶恰 $p^{2n}$ 的元素。

取 $A^{\rm opt}=J_0(N)/I_f J_0(N)$ 和由无穷尖点定义的最优参数化 $\varphi:X_0(N)\to A^{\rm opt}$。Agashe–Ribet–Stein 的指数比较在 $p^2\nmid N$ 时给
$$v_p(\exp M)=v_p(\deg\varphi).                                    \tag{2}$$
他们的 modular exponent 在椭圆情形是这个曲线映射的次数，modular number 才是次数的平方。R1778 末段整 Hecke 算子 $(c_A,0)$ 的最小正第一坐标也正是此同余指数，见原文 Lemma 4.4 对 $e_1=(1,0)$ 的阶的识别；本节已有直接的格元素证明。$p>37,\ p\nmid D$ 保证 $p\nmid N$，故 (2) 可用。[Agashe–Ribet–Stein，作者稿 §2 Theorem 2.2、§3 Definition 3.3、Theorem 3.7(b)、§4 Lemma 4.4](https://www.wstein.org/papers/ars-congruence/current.pdf)。

## 2　按原水平展开模次数

记 $\omega_{\rm opt}$ 为最优曲线的全局 Néron 微分，$\Lambda_{\rm opt}$ 为它的周期格，$\varphi^*\omega_{\rm opt}=c_\varphi\,2\pi i f(z)\,dz$。令 $V_N=(\pi/3)N\prod_{q\mid N}(1+1/q)$，这是 $\Gamma_0(N)$ 基本域的双曲面积，Petersson 内积使用未除 $V_N$ 的积分。若 $\mathcal D(s)=\sum_{m\ge1}a_m(f)^2m^{-s}$，则
$$
 {\rm Res}_{s=2}\mathcal D(s)
       ={16\pi^2\over V_N}\langle f,f\rangle,\qquad
 \deg\varphi\,{\rm area}(\Lambda_{\rm opt})
       =4\pi^2 c_\varphi^2\langle f,f\rangle .
$$
第一式以宽度一的无穷尖 Eisenstein 级数展开：积分 $E_\infty(z,t)y^2|f(z)|^2\,dx\,dy/y^2$ 等于 $\Gamma(t+1)(4\pi)^{-t-1}\mathcal D(t+1)$，在 $t=1$ 的 Eisenstein 留数是 $1/V_N$。第二式为拉回复面积微分的积分。此规范亦见 [Watkins，印页 1、Shimura 卷积式及附录](https://magma.maths.usyd.edu.au/~watkins/papers/degphi.pdf)。

上标 $(N)$ 表示删去全部 $q\mid N$ 的 Euler 因子，采用有理素处 Tate 模算术权，因此对称平方临界自变量是 $s=2$。每个坏位都是加性、$a_{q^j}=0$（$j\ge1$）。好素处把两根 $\alpha_q,\beta_q$、$\alpha_q\beta_q=q$ 代入 Euler 递推即得
$$\mathcal D(s)={\zeta^{(N)}(s-1)L^{(N)}({\rm Sym}^2 A,s)
                    \over\zeta^{(N)}(2s-2)}.$$
用 $\zeta(2)=\pi^2/6$，指标中每个 $(1+q^{-1})$ 与留数的 $(1-q^{-1})/(1-q^{-2})$ 相消。故有确切公式
$$ \deg\varphi={Nc_\varphi^2\over 2\pi\,{\rm area}(\Lambda_{\rm opt})}
                          L^{(N)}({\rm Sym}^2 A,2).                  \tag{3}$$

## 3　三种角色与 $2,3$ 的完整修正

写 $\psi=\psi_D$ 为原 CM Hecke 特征。好素上的对称平方分解是两个平方角色的诱导及一维角色 $\epsilon$ 乘圆分：在 $G_K$ 对角时看三个特征值，反对角矩阵在中间乘积线上作用为行列式乘 $-1$。于是
$$
 L^{(N)}({\rm Sym}^2 A,2)
 =L(1,\epsilon)\prod_{q\mid N}(1-\epsilon(q)/q)\,
             L_{\mathfrak f_D}(\bar\psi^2,2)\,E_0,\qquad
 E_0=\prod_{\substack{\mathfrak q\mid N\\\mathfrak q\nmid\mathfrak f_D}}
   \left(1-{\bar\psi(\mathfrak q)^2\over (N\mathfrak q)^2}\right). \tag{4}
$$
对平方角色沿用 $\psi$ 的全导子删因子，包含平方后恰未歧的位。$\mathfrak f_D$ 在共轭下稳定，故分裂有理素的两支同入或同不入。由 $N=|\Delta_K|N\mathfrak f_D$，(4) 的 $E_0$ 只能来自 $K$ 本身的分歧素 $q=2$ 或 $3$；各只有一个范数为 $q$ 的素理想。若其未歧，$(\bar\psi(\mathfrak q)^2)=(q)$，所以 $\bar\psi(\mathfrak q)^2=q\eta$，$\eta\in\mathcal O_K^\times=\mu_K$。对应因子为 $(q-\eta)/q$，其中 $1\le |N_{K/\mathbf Q}(q-\eta)|\le(q+1)^2\le16$。它在每个 $p>37$ 上都是单位。若该处分歧于 $\psi$ 则 $E_0$ 无该因子。(4) 的有理角色在 $K$ 分歧素处本来取零，保留的乘数是 $1$；在 $N$ 中另一个 $2,3$ 处即使有因子，其 $q-\epsilon(q)$ 也至多 $4$。这样已包含两族一切小位和可能的原导子抵消。

取 R1769 原微分 $dx/(2y)$ 的格 $\Lambda_D=\Omega_D\mathcal O_K$ 和完整 $\mathfrak f_D=(f_D)$，用 R1769.(5) 的 $L_{\mathfrak f_D}(\bar\psi^2,2)=\Omega_D^2 B_D/f_D^2$。类数一、$w_K=|\mu_K|$ 给 $L(1,\epsilon)=2\pi/(w_K\sqrt{|\Delta_K|})$，$\operatorname{area}\Lambda_D=\sqrt{|\Delta_K|}\,|\Omega_D|^2/2$。故 (3)–(4) 的常数为
$$
 \deg\varphi={2c_\varphi^2\over w_K}
  {\operatorname{area}\Lambda_D\over\operatorname{area}\Lambda_{\rm opt}}
  {\Omega_D\over\bar\Omega_D}\,{\bar f_D\over f_D}\, B_D E_0
                   \prod_{q\mid N}(1-\epsilon(q)/q).               \tag{5}
$$
这里 $\bar f_D/f_D\in\mu_K$ 由导子稳定；真有理微分的周期格在复共轭下稳定，故 $\Omega_D/\bar\Omega_D\in\mu_K$。任何有理模型上用同一微分归一计算才有 (5)。

为取 $v_p$，先证面积比属于 $\mathbf Z_{(p)}^\times$。取 $A_D\to A^{\rm opt}$ 的最小次数有理同源 $\lambda$。若 $p$ 整除其次，核的 $p$ 挠是 $A_D[p]$ 的非零稳定子空间；原惰性剩余表示不可约（好惰 $p$ 上惯性的二级基本角色），故包含整个 $A_D[p]$，于是经有理 $[p]$ 分解而降其次。故 $p\nmid\deg\lambda$。在 $p$ 处两好曲线的 Néron 微分拉回比为 $p$ 单位，因对偶复合的比例为 $\deg\lambda$，且两拉回皆整。$dx/(2y)$ 在这个好 $p>37$ 处就是 Néron 微分。面积拉回公式得面积比是有理数，且其分子分母均素于 $p$。另由 [Česnavičius，The Manin constant in the semistable case，Theorem 1.2，印页 2](https://arxiv.org/pdf/1703.02951#page=2)，对 $J_0(N)$ 的这个 new optimal quotient 及 $p^2\nmid N$ 有 $p\nmid c_\varphi$。

R1769 定义 $g_D$ 为 $C' B_D/R$ 在固定 $\mathcal O_K$ 整基中的正整数内容，固定 $C'$ 只含 $2,3,5,7,11,13$；在此惰 $p\nmid R$ 上，$v_p(B_D)=v_p(g_D)$，其中 $K$ 的赋值取 $v_p(p)=1$。因此 (5) 给**不依赖 $F$** 的等式
$$ v_p(\deg\varphi)=v_p(g_D)+\sum_{q\mid R}v_p(q-\epsilon(q)).
                                                                    \tag{6}$$
对 $q>3$，R1769.(2) 在 $q\mid R$ 时给驯导子指数一，$q\nmid R$ 时指数零，所以各 $q$ 恰计一次；$2,3$ 已逐项处理。以 §1 的阶 $p^{2n}$ 代入 (6) 即 (1)。若 $q\equiv\epsilon(q)\pmod p$，则它非 $2,3$、非分歧。$q$ 为奇数迫 $(q-\epsilon(q))/p$ 为正偶数，故 $q\ge2p-1$。

## 4　同一个扭参数的联合整除

固定 $D$，让 $\mathcal P$ 遍历好惰素 $p>37$，对每个 $p$ 只要求存在某条可依赖 $p$ 的整 $j$ 非 CM 曲线与某层 $n_p\ge1$ 的实际标记。置 $E_D=\prod_{q\mid R}(q-\epsilon(q))$。则
$$
 \prod_{p\in\mathcal P} p^{2n_p}\mid |g_D| E_D,\qquad
 \prod_{p\in\mathcal P}p^{\max(1,\,2n_p-v_p(E_D))}\mid |g_D| .
                                                                    \tag{7}
$$
首式逐素由 (1)；次式的 $1$ 是 R1769 原“整 $j$ 非 CM 见证 $\Rightarrow p\mid g_D$”所得，不能由 (1) 单独得出。特别这些集合有限。$E_D\le R\prod_{q\mid R}(1+q^{-1})\le R(1+\log R)$，最后用平方自由 $R$ 的倒数约数和。R1769.(1) 给有效绝对常数下的联合界
$$
 \prod_{p\in\mathcal P}p^{n_p}\ll
 \begin{cases}
  R^{5/4}\log(2R)& K=\mathbf Q(i),\\
  D_1^{7/6}D_2^{4/3}\log(2R)& K=\mathbf Q(\sqrt{-3}).
 \end{cases}
$$
无 $q\equiv\epsilon(q)\pmod p$ 的那些 $p$ 可直接用 $|g_D|^{1/2}$。R1769 的更大失败集还允许类群或单位断言失败，单凭此种失败不能调用 (7)。$p\mid D$ 时 $p^2\mid N$，仍有 R1778 的同余指数整除；本篇不在这组素数套用 (2)。

## 主会话核对

root 已逐文核对，并亲读 Agashe–Ribet–Stein Theorem 2.2、3.7(b)、Lemmas 4.3–4.4 及 Česnavičius Theorem 1.2，区别椭圆 modular exponent 与平方的 modular number。原隔离整数对应投影 (1,0) 的最小整分母。另按宽一尖的 Eisenstein 留数重新逐因子核算 (3)，用 R1769 全文的完整导子、实际 B_D 和同一个内容 g_D 核 (5–6)。非最优到最优的最小有理同源次数在好惰 p 处为单位，小位补因子没有丢失。这里仅对存在整 j 非 CM 全局标记的素数使用联合平方整除；不得将它扩大到原类群或单位断言的全部失败集。全文纸证，无数学程序。
