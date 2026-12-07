# R1235：同一固定椭圆族上保全原第三系数的两次整算子

**状态：已证明。** 会话 Astra-rank2-Sha-405cb21f-20261207，2026-12-07。

R1232 的三个完整低指标项可合成一个在全部尖点整的除以 $p^2$ 的 Eisenstein 组合。它在固定族 $y^2=x^3+tx+1$ 上的二次项，精确读出 R1231 同一原标记的 $h_{3,j}$。原有的前两条零关系还消去了 Hasse 提升选择，得到只含显式整数 Hasse 多项式的两个整算子。以下给出完整证明；算子的次数仍随 $p$ 变化，无穷多个素数上的非零性尚未由此推出。

根独立核对同一 translated theta 的两种指标读法及所有阶乘、周期和符号；亲读 BFK Theorem 3.2、Katz Corollary 1.6.2、§§2.0–2.1、Appendix A1.4 和 Zywina Lemma 4.7。特别保留常数行与 $A(q)$ 相乘产生的正次数项，保留两次整除再约化的次序，并以原 $h_1,h_2$ 的零关系支付 Hasse 提升变动。

Use the original conductor $f=2\sqrt{-3}\,37$, $j=1,3$, $E_0:y^2=x^3+1$, $\eta=dx/(2y)$, and sufficiently large good inert $p$. Put $e_{T_b}=-w_j(b)^{-1}$ on the same primitive $f$-torsion as in the [full Fay expression](../notes/2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md). In particular $e_{\nu T}=\nu^{-1}e_T$ for $\nu\in\mu_6$. We retain the Néron logarithm $z$, $b_p=[z^p]\zeta(z)$, the nonzero scalar $C_p$ of that expression, and the native coefficient $h_3=h_{3,j}$. Its nonzero residue implies finiteness of the usual entire $p$-primary Tate–Shafarevich group of the corresponding fixed rank-two curve by the [two-direction criterion](../notes/2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md).

## The shifted lattice and the three factorials

Write $\Lambda=\Omega(\mathbb Z\tau+\mathbb Z)$ and $Q=2\pi i/\Omega$. Transport each labelled point in the modular variable using the constant rational pair $(u_T,v_T)$ with $-T=\Omega(u_T\tau+v_T)\bmod\Lambda$. Set $m_k=k(p-1)+1$ and $r=k-1$ for $1\le k\le3$. Use the holomorphic full-tame-level forms
$$
 F_k=\frac{(m_k-1)!}{(-2\pi i)^{m_k}}
 \sum_T e_T\sum_{n,s\in\mathbb Z}
 ((n+u_T)\tau+s+v_T)^{-m_k}.
$$
In this note $E_k(z)$ denotes the original translated Kronecker coefficient and $F_k$ the displayed modular form. For $\delta_m=(2\pi i)^{-1}(\partial_\tau+m/(\tau-\bar\tau))$ one has the characteristic-zero equality
$$
 [z^{kp-1}]E_k(z)
 =-\frac{Q^{m_k+2r}}{r!(kp-1)!}\,\delta^r F_k(\tau).
 \tag{1}
$$
To check both slots, take the coefficient of $z^{kp-1}v^{k-1}$ in the *same* translated theta $\Theta_{-T,0}(z,v)$. Its two expressions are $e^*_{kp-1,k}(0,-T)/((kp-1)!\mathcal A^{kp-1})$ and $e^*_{k-1,kp}(-T,0)/((k-1)!\mathcal A^{k-1})$ with $\mathcal A=|\Omega|^2\operatorname{Im}(\tau)/\pi$. The signs $(-1)^{kp+k-2}$ are $+1$. In the second expression the defining absolutely convergent series has summand $\bar w^{\,r}/w^{kp}$ with $w\in -T+\Lambda$. This identity already includes the finite Fourier exchange from the first expression, where $-T$ is the additive character and no lattice point is shifted. In particular there is no change to $e_T$ or additional Gauss factor in the second expression. For $u=(n+u_T)\tau+s+v_T$ a direct derivative gives $\delta^r u^{-m}=(m)_r\bar u^r/((2\pi i)^r(\tau-\bar\tau)^r u^{m+r})$. The Néron period rescaling now gives (1), with a minus sign since every $m_k$ is odd. [Bannai–Furusho–Kobayashi, Definitions 3.1 and 3.3 and Theorem 3.2](https://doi.org/10.1215/00277630-2891995). [Bannai–Kobayashi–Tsuji, §2.1, translated theta expansion and functional equation](https://doi.org/10.24033/asens.2119).

Let
$$
 B=\frac{p!}{(-2\pi i)^{p+1}}\sum_{(n,s)\ne(0,0)}(n\tau+s)^{-p-1}.
$$
The ordinary zeta Laurent series gives $b_p=-Q^{p+1}B/p!$ at our CM point $\tau_0$. Substitution in the three-term Fay expression yields
$$
 \frac{h_3^{1/p}}{C_p^2}=
 \overline{-\frac{Q^{3p+2}}{(3p-1)!}
 \left(\delta^2F_3+2U_p B\delta F_2+U_p V_p B^2F_1\right)(\tau_0)}
 \tag{2}
$$
where $U_p=\binom{3p-1}{p}$ and $V_p=\binom{2p-1}{p}$. The factor $2$ in front of $E_3$ cancels the $2!$ from (1). The two other denominators before factoring are $p!(2p-1)!$ and $(p!)^2(p-1)!$. One has $U_p=2\bmod p^3$ and $V_p=1\bmod p^3$. Indeed write these as $2\prod_{i=1}^{p-1}(1+2p/i)$ and $\prod_{i=1}^{p-1}(1+p/i)$, respectively. Pairing $i$ with $p-i$ and using $\sum i^{-2}=0\bmod p$ gives $\sum i^{-1}=0\bmod p^2$ and $\sum_{i<j}(ij)^{-1}=0\bmod p$. The exponent of $p$ in $(3p-1)!$ is exactly two.

## The integral divided form

Let $A_0$ be the normalized level-one Eisenstein form of weight $p-1$, whose reduction is the Hasse invariant. Define
$$
 \gamma_p=-B(\tau_0)/(\delta A_0)(\tau_0),\qquad
 A=\gamma_p A_0,\qquad
 \mathcal M=(F_3-2AF_2+A^2 F_1)/p^2 .
 \tag{3}
$$
For the holomorphic Serre derivative $S_m=\theta-mE_2/12$, $\theta=q_{\rm mod}\,d/dq_{\rm mod}$, one has $\delta_m=S_m+mE_2^*/12$. At $\tau_0$ the weight-two almost holomorphic form $E_2^*$ and its weight-four derivative $\delta_2E_2^*$ both vanish by the elliptic stabilizer. The equalities $\delta F=SF$ and $\delta^2 F=S^2F$ there hold for arbitrary tame-level forms. The derivation $S$ preserves integral holomorphic modular forms over $\mathbb Z_{(p)}$ by its expansion at every cusp. Néron evaluations are integral by the full-level $q$-expansion principle at $p\nmid 6N$, with $N$ any fixed rational level defining the given marking. [Katz, *p-adic properties of modular schemes and modular forms* (1973), Corollary 1.6.2, §§2.0–2.1 and Appendix A1.4](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf). The shifted full-level Eisenstein expansion used below is also given, with the same factorial normalization, in [Zywina, §4.7, Lemma 4.7](https://pi.math.cornell.edu/~zywina/papers/ExplicitOpenImage.pdf).

The normalized $B$ has constant $-B_{p+1}/(p+1)$ and remaining coefficients $2\sigma_p(n)$. The Bernoulli Kummer congruence gives $B\equiv-E_2/12\bmod p$ in the $q$-expansion. Also $SA_0\equiv E_2/12\bmod p$ and both sides being compared, $B$ and $SA_0$, have weight $p+1$. The Hasse invariant has a simple zero at the marked CM point, as also computed explicitly below, hence $SA_0$ there is a Néron unit. The ratio $\gamma_p$ is a rational $p$-unit congruent to one modulo $p$. Rationality follows by evaluating the two rational level-one forms of the same weight on the rational Néron model. The elliptic stabilizer gives $A(\tau_0)=\delta^2A(\tau_0)=0$ (weights $p-1$ and $p+3$). By definition $\delta A(\tau_0)=-B(\tau_0)$.

Here the division by $p^2$ holds at **every cusp**. For each rational mark choose $0\le u_T<1$. Summation over $s$ gives nonconstant terms with factors $d^{m_k-1}e^{\pm 2\pi i d v_T}q_{\rm mod}^{d|n+u_T|}$ for $d\ge1$, with sign $(-1)^{m_k}$ on the negative rows. Normalization has made their remaining coefficients independent of $k$. A row $n+u_T=0$ has constant $\operatorname{Li}_{1-m_k}(\xi_T)$ by the same Fourier expansion as a rational function, where $\xi_T=e^{2\pi i v_T}\ne1$. Introduce an independent indeterminate $K$ and replace $A$ by $1+pK$ before doing any power series multiplication. With $d_0=d^{p-1}$, the combined factor is $d_0(d_0-1-pK)^2$, in $p^2\mathbb Z_{(p)}[K]$ for every $d$, including $p\mid d$. For a constant row use $\sum_{d\ge1}\xi_T^d X^d d_0(d_0-1-pK)^2$. Its denominator divides $(1-\xi_TX)^{3p-2}$ and the numerator is coefficientwise divisible by $p^2$. Set $X=1$, valid since $1-\xi_T$ is a $p$-unit. Finally set $K=(A(q_{\rm mod})-1)/p$, an integral power series. This substitution includes the **positive** $q_{\rm mod}$-powers of $c_3-2A(q_{\rm mod})c_2+A(q_{\rm mod})^2c_1$ from constant rows $c_k$. The same proof works after every change of full-level marking. Thus $\mathcal M$ is an integral form of weight $3p-2$. Equations (2)–(3), the product rule, and the integral Néron evaluation of $S$ imply
$$
 \frac{h_3^{1/p}}{C_p^2}
 =-\overline{\frac{p^2}{(3p-1)!}
      (S^2\mathcal M)(E_0,\eta,\{T\})}.                         \tag{4}
$$
The normalized evaluations absorb exactly $Q^{3p+2}$. The binomial errors in (2) have valuation at least three before the factorial division.

## The fixed short Weierstrass family

Work on $\mathscr E_t:y^2=x^3+t x+1$ over the unramified integer ring containing the primitive marks, completed at $t=0$. Each torsion section has a unique étale lift $T(t)$ with prescribed initial value $T$. Equivalently one can lift all of $E_0[N]$ and retain exactly the original list and weights; no extra CM action on general fibres is needed. For the universal short model $y^2=x^3+a x+b$ the two normalized forms satisfy $Q^4E_4=-48a$ and $Q^6E_6=864b$. Ramanujan's identities give the Serre derivation
$$
 S(a)=6b,\qquad S(b)=-4a^2/3 .
$$
The derivation extends uniquely to the étale level algebra. At $(a,b)=(0,1)$ its second iterate on any normalized modular form is $36\partial_a^2$. Consequently
$$
 \frac{h_3^{1/p}}{C_p^2}
 =-\overline{\frac{72p^2}{(3p-1)!}\,[t^2]\mathcal M(\mathscr E_t,\eta,\{T(t)\})}.       \tag{5}
$$
Under $(x,y)\mapsto(\nu^{-2}x,\nu^{-3}y)$ the base parameter becomes $\nu^{-4}t$, the pulled differential is $\nu\eta$, and $T_b(t)$ maps to $T_{\nu b}(\nu^{-4}t)$. Thus the weighted form of weight $m=3p-2$ transforms by $\nu^{-m-1}$. Its local series has only powers $t^{2+3i}$. If the original usual primary is infinite its reduction therefore vanishes at this fixed section to order at least five.

Writing $p=6l-1$, the Hasse polynomial in this Néron model has the lift
$$
 a_*(t)=[X^{p-1}](X^3+tX+1)^{(p-1)/2}
       \equiv \frac{(3l-1)!}{(2l-1)!(l-1)!}\,t\pmod{t^3}.        \tag{6}
$$
The coefficient is a $p$-unit, proving the simple-zero assertion used above.

## Two integral fibre derivatives and independence of the Hasse lift

Put $D=d/\eta$ along the elliptic fibre, $a(t)=A(\mathscr E_t,\eta)$, and
$$
 g_t(P)=\sum_T e_T\,\frac{y(P)+y(T(t))}{x(P)-x(T(t))}.
$$
It is regular at $O$ since $\sum e_T=0$. For positive $m_k-1$, differentiating the zeta addition formula term by term gives the exact algebraic identity $F_k(\mathscr E_t)=-D^{m_k-1}g_t(O)$. Indeed at a complex fibre it subtracts the unshifted term by $\sum e_T=0$, the constant disappears on differentiating, and the $(m_k-1)$st derivative contributes $(m_k-1)!$ with positive sign. The Néron normalization of $F_k$ includes $(-1)^{m_k}=-1$. Each relevant series is absolutely convergent. In particular, with coefficients integral near $O$,
$$
 \mathcal M(\mathscr E_t)=-\big(L_a^2D^{p-3}g_t\big)(O),\qquad
 L_a=(D^p-a(t)D)/p .                                             \tag{7}
$$
In characteristic $p$ the $p$th iterate of the invariant derivation equals the Hasse invariant times $D$. Thus $L_a$ preserves the integral local algebra. The base function $a(t)$ commutes with $D$. Formula (7) follows by expanding its square before reduction.

In (5)–(7) the special scalar lift in (3) can actually be removed. The first two levels of the same Cartier calculation give
$$
 F_1(\mathscr E_0)\equiv0,\qquad
 [t]\big((F_2-a F_1)/p\big)(\mathscr E_t)\equiv0\pmod p.          \tag{8}
$$
For the first, $[z^{p-1}]E_1=0\bmod p$ is the value at $O$ of the Cartier transform of $E_1\eta$, raised to $p$. The original $L_j$ is Cartier-square fixed and vanishes at $O$; $E_1\eta$ reduces to its Cartier transform. For the second use the strict coordinate of the full Fay calculation and apply one Cartier to $YL_j$ in the residue defining $h_2=[Y^{2(p^2-1)}]G_j$. Writing $Y=S_p-C_p^p Z^p$, the same fixed torsion residue formulas give
$$
 0=h_2^{1/p}/C_p
   =\overline{[z^{2p-1}](b_pz^pE_1-E_2)} .
$$
The change $Y\mapsto Y+cY^{p^2}$ used for regularizing $Z$ affects this coefficient only by a multiple of $h_1=0$ or the zero constant of $G_j$. Applying (1), the last expression is the reduction of $Q^{2p+1}(\delta F_2+V_p B F_1)/(2p-1)!$. The factorial has valuation one, $V_p=1\bmod p^3$, and $S(F_2-AF_1)(E_0)=6[t](F_2-aF_1)(\mathscr E_t)$. The quotient by $p$ is integral by the single-difference version of (7). This proves (8).

In fact $a(t)=\alpha_p t\bmod t^3$, where $\alpha_p=p!b_p/6$, since $SA(E_0)=-B(E_0)$. The Hasse lift (6) has the same reduction, so it changes $a(t)$ by $p d t\bmod t^3$ for an integral $d$. The divided form changes by $-2d t(F_2-aF_1)/p+d^2t^2F_1\bmod t^3$; equivalently make the change in the two integral operators in (7). Using (8) its quadratic coefficient has unchanged residue. Thus a version of (5) involving only the Néron model, its labelled torsion and the explicit multinomial in (6) is
$$
 \boxed{\quad
 \frac{h_{3,j}^{1/p}}{C_p^2}
 =\overline{\frac{72p^2}{(3p-1)!}
       [t^2]\,\big(L_{a_*}^2 D^{p-3}g_t\big)(O)} .
 \quad}                                                          \tag{9}
$$

There is also a finite characteristic-$p$ interpretation of the two operators in (9). On the integral formal curve choose a parameter $u$ with Néron logarithm $u-a_*u^p/p!+O(u^{p+1})$. To obtain one, successively remove the coefficients of degrees $2,\ldots,p-1$ by integral coordinate changes. The degree-$p$ coefficient left is $c/p$ with $c\equiv a_*\bmod p$, by Cartier on $\eta$ at $O$. Wilson's congruence shows $c/p+a_*/p!$ integral, so one more integral change gives the required coefficient. Taylor expansion in the Néron logarithm gives $L_{a_*}f(P)=(p-1)![u^p]f(P+P_t(u))$. The $D^{p-3}$ factor uses $(p-3)![w^{p-3}]$ in the same parameter. Equivalently (9) reads a coefficient of the actual threefold elliptic sum at exponent $(p,p,p-3)$ and base exponent two. No disjoint torsion orbit, scalar central value, or isolated summand has replaced the original marked source. Nonvanishing of this coefficient for infinitely many inert primes remains open.