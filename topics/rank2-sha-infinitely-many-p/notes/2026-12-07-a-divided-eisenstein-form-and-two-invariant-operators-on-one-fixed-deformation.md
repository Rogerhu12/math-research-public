# A divided Eisenstein form and two integral invariant operators on one fixed deformation at thirty-seven

Use the original conductor $f=2\sqrt{-3}\,37$, $j=1,3$, $E_0:y^2=x^3+1$, $\eta=dx/(2y)$, and sufficiently large good inert $p$. Put $e_{T_b}=-w_j(b)^{-1}$ on the same primitive $f$-torsion as in the [full Fay expression](2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md). In particular $e_{\nu T}=\nu^{-1}e_T$ for $\nu\in\mu_6$. We retain the Néron logarithm $z$, $b_p=[z^p]\zeta(z)$, the nonzero scalar $C_p$ of that expression, and the native coefficient $h_3=h_{3,j}$. Its nonzero residue implies finiteness of the usual entire $p$-primary Tate–Shafarevich group of the corresponding fixed rank-two curve by the [two-direction criterion](2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md).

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
For the holomorphic Serre derivative $S_m=\theta-mE_2/12$, $\theta=q_{\rm mod}\,d/dq_{\rm mod}$, one has $\delta_m=S_m+mE_2^*/12$. At $\tau_0$ the weight-two almost holomorphic form $E_2^*$ and its weight-four derivative $\delta_2E_2^*$ both vanish by the elliptic stabilizer. The equalities $\delta F=SF$ and $\delta^2 F=S^2F$ there hold for arbitrary tame-level forms. The derivation $S$ preserves integral holomorphic modular forms over $\mathbb Z_{(p)}$ by its expansion at every cusp. Néron evaluations are integral by the full-level $q$-expansion principle at $p\nmid 6N$, with $N$ any fixed rational level defining the given marking. [Katz, Chapters I and III, modular differential operators and the full-level Eisenstein expansion](https://doi.org/10.2307/1970966). [Katz, *p-adic properties of modular schemes and modular forms*, Corollary 1.6.2 and §§2.0–2.1](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf).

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

## A relative single-pole primitive and its actual values on the moving marks

In the special-fibre family write $f_t=x^3+tx+1$, $H=[x^{p-1}]f_t^{(p-1)/2}$, $K=[x^{p-2}]f_t^{(p-1)/2}$. Let $s=-x/y$. The odd rational function
$$
 R=D^{p-2}x,\qquad dR=(Hx-K)\eta,\qquad
 \operatorname{pp}_O R=s^{-p}-Hs^{-1}                         \tag{10}
$$
is defined even on ordinary fibres. Here is a direct check of the differential. For the relative Cartier operator in a local separating parameter with derivation $D$ dual to $\eta$, the coefficient function of $F^*C_{\rm rel}(g\eta)$ in the Frobenius-twisted differential frame is $Hg-D^{p-1}g$. Indeed apply Cartier after writing $\eta=\alpha\,du$ and $D=\alpha^{-1}d/du$, or check the equality on the $p$ local basis elements over relative Frobenius pullbacks. On the Weierstrass model write $x\eta=x f_t^{(p-1)/2}dx/(2y^p)$. Only the coefficient of $x^{p-1}$ contributes, giving $K$ in that frame. This proves (10). For its principal part $x\sim s^{-2}$ and $D s(O)=1$ give the coefficient $1$ of $s^{-p}$ by Wilson's congruence. Equation (10) excludes all remaining terms except $-Hs^{-1}$. There are no other poles. An odd primitive in this pole bound is unique, since any difference comes by relative Frobenius from a function with at most one simple pole on a proper genus-one curve. Thus $-R$ is the unique odd primitive of $(K-Hx)\eta$ with this bound. At $t=0$ it equals $K(0)S_p$, with $K(0)C_p=-1$.

Write $m(P,Q)=(y(P)-y(Q))/(x(P)-x(Q))$. The exact addition law is
$$
 R(P+Q)-R(P)-R(Q)=m(P,Q)^p-Hm(P,Q).
$$
For fixed general $Q$ both sides have the same polar parts at $P=O,-Q$ by (10) and the addition law for the short model. In the translated $s$-coordinate the respective residues of $m$ as a function are the coefficients $-1,+1$ of $s^{-1}$. The difference is constant in $P$ and then in $Q$ by symmetry. Simultaneous inversion kills the constant. Hence $(P,u)\mapsto u^p-Hu-R(P)$ gives an additive homomorphism on the vector extension with affine addition cocycle $m$. On each fixed prime-to-$p$ torsion section $T(t)$ let $a_T(t)$ denote its canonical vector-extension torsion lift in this frame. At $t=0$ this specializes to the $a_T$ of the Fay formula. Since the additive group has no nonzero prime-to-$p$ torsion,
$$
 R(T(t))=a_T(t)^p-H(t)a_T(t).                                 \tag{11}
$$
In particular its coefficient through base order two uses just $a_T(0)^p$ and $-H'(0)t(a_T(0)+ta_T'(0))$.

There is a short formula for the deformation with $x$ fixed. All following derivatives are in the special fibre. Put $J=(2/3)tH'+H/6$, where primes denote $d/dt$. Then
$$
 \left.\partial_tR\right|_x=\frac{H'x^2+K'x+J}{y},\qquad
 3H'+2tK'=K/2,\qquad 3K'=tJ.                                 \tag{12}
$$
Indeed the fixed-$x$ derivative has at most a simple pole at each nonzero two-torsion point. There $y$ is a local parameter and $R$ is an odd polynomial of $x$ times $y$. At $O$ it has at most a simple pole by (10), since $(s^{-p})'=0$ and $\partial_t s=-sx/(2y^2)$ is regular and vanishes to order five. Thus this odd function has the form $(A x^2+B x+C)/y$. Differentiating $DR=Hx-K$ at fixed $x$ gives $D(\partial_tR)=H'x-K'-x(Hx-K)/(2f_t)$. On multiplying by $f_t$, comparing successively powers $x^4,x^3,x^2,x,1$ proves (12). In particular $K(0)=6H'(0)$, and at fixed $x$, with $y_0^2=x^3+1$,
$$
 [t]R=\frac{H'(0)x^2}{y_0},\qquad
 [t^2]R=H'(0)\left(\frac{5}{12y_0}-\frac{x^3}{4y_0^3}\right).
$$
This uses $H=H'(0)t+O(t^4)$ and $K=K(0)+O(t^3)$ from their binomial definitions. For a primitive mark with $y_T\ne0$, differentiating (11) at zero and using $DR|_{t=0}=-K(0)$ now yields
$$
 \left.\frac{d x(T(t))}{dt}\right|_{0}=(x_T^2+y_Ta_T)/3.
 \tag{13}
$$
All quantities in (13) are reductions of fixed algebraic numbers attached to the étale torsion lift over the characteristic-zero family. The equality at infinitely many inert primes therefore also proves (13) in characteristic zero. This computes the motion of the marks. The horizontal target (9) still requires the two further fibre primitives in $D^{p-4}x$ and the complete action of $L_{a_*}^2$.

## The entire second derivative returns to one fixed function on the vector extension

Use universal short coefficients $a,b$ and, in characteristic zero, let $u$ denote the affine coordinate of the vector extension with the slope addition cocycle above. Extend the invariant derivation by $Du=-x$, and put $V=\partial_u$. There is a lift of the Serre derivation to this group with
$$
 \begin{aligned}
 Sa&=6b,& Sb&=-4a^2/3,\\
 Sx&=2x^2+2yu+4a/3,& Sy&=3xy+(3x^2+a)u,& Su&=-xu-y.
 \end{aligned}                                                    \tag{14}
$$
Here $S$ computes the derivative on the actual moving prime-to-$p$ torsion lifts. One way to check this directly is to define (14) as a derivation: it preserves $y^2=x^3+ax+b$. At $O$ use $s=-x/y$ and $v=u-s^{-1}$ as regular coordinates. Then $x=s^{-2}+O(s^2)$, $y=-s^{-3}+O(s)$, $Ds=1+O(s^4)$. The expressions for $Ss,Sv$ are regular: the coefficient of $u$ in $Ss$ is $Ds$, and its remaining term is $-s^{-1}+O(s^3)$. Hence $Ss=v+O(s^3)+O(vs^4)$ and $Sv=O(s)+O(vs^2)$. The lifted field is tangent to the zero section. Directly on the generators
$$
 [S,D]=-aV/3,\qquad [S,V]=-D,\qquad [D,V]=0.                    \tag{15}
$$
The two fibre fields $D,V$ are invariant. For $D$ this is the zeta addition law, or its derivative $D_P m=x(P)-x(P+Q)$. The difference between the pushforward under addition of the diagonal lift of $S$ and $S$ on the sum is vertical. By (15) its coefficients in the invariant basis are constant in both fibre variables: differentiating in either factor with $D,V$ gives zero because the bracket coefficients come from the base. Evaluating at the two zero sections makes this constant zero. Thus $S$ respects addition and multiplication by integers. Its tangent on a prime-to-$p$ torsion section is the derivative of that section, by étaleness in characteristic zero. This also gives $a_T'(0)=-(x_T a_T+y_T)/6$ and $x_T''(0)=(y_T+x_Ta_T)^2/6$ independently of cohomological splitting.

Take the integral homogeneous lift $H=[X^{p-1}](X^3+aX+b)^{(p-1)/2}$ and put $J=SH$. On the affine group in characteristic $p$ one has
$$
 D^p=H D+K V,\qquad SH=K,\qquad SK=aH/3,\qquad
 K=[X^{p-2}](X^3+aX+b)^{(p-1)/2}.
$$
The first identity follows on $x,y$ from the Hasse identity and on $u$ from (10). Commuting it with $S$ using (15) proves the other two. Thus the following characteristic-zero operator preserves the integral algebra:
$$
 \widehat L=(D^p-HD-JV)/p.
$$
It restricts to $L_H$ on elliptic functions independent of $u$. Its full commutator is
$$
 [S,\widehat L]=-\frac a3 D^{p-1}V-\frac{S^2H-aH/3}{p}V.        \tag{16}
$$
The second multiplier is integral by the characteristic-$p$ identities. It has weight $p+3$, hence vanishes **in characteristic zero** at the level-one locus $a=0$. Both coefficients in (16) vanish identically on that fibre. The derivative by $S$ of (16) there has a factor $V$ in every surviving term. These observations also hold for $[S,D]$ and its derivative. Consequently, for $U=\widehat L^2 D^{p-4}$, $[S,U]$ specializes to zero at $a=0$. Moreover $[S,[S,U]]x$ specializes to zero there. Indeed expand by the product rule. The terms differentiating (16) or $[S,D]$ contain $V$ acting on a word in $D,\widehat L$ applied to $x$, which is still independent of $u$. All terms with undifferentiated commutator-coefficients vanish on that fibre; $D,\widehat L,V$ differentiate only along the fibre. Hence
$$
 (S^2 Ux)|_{a=0}=(U S^2x)|_{a=0}.
$$
By (14), $S^2x=6(y+xu)^2$ at $(a,b)=(0,1)$.

Finally $D^{p-3}g_t(P)=-\sum_Te_T(D^{p-4}x)(P-T(t))$ by the zeta addition law. Substituting in (9) and carrying each true marking through $S$ gives
$$
 \boxed{\quad
 \frac{h_{3,j}^{1/p}}{C_p^2}
 =\overline{\frac{6p^2}{(3p-1)!}
       \sum_Te_T\,\big(\widehat L_0^{\,2}D^{p-4}(y+xu)^2\big)(T,a_T)},
 \qquad
 \widehat L_0=\frac{D^p-6H'(0)V}{p}.
 \quad}                                                         \tag{17}
$$
Here $H'(0)$ is the integer multinomial in (6), and $D,V$ act on the **fixed** characteristic-zero $E_0^\#$ before reduction. The sign in (17) uses that the final function is odd under simultaneous inversion: the square is even, $p-4$ is odd and the two odd operators $\widehat L_0$ occur twice. Thus evaluation at $(-T,-a_T)$ contributes another minus sign. Formula (17) contains the vertical correction at both divided derivatives and evaluates one fixed algebraic function at the actual torsion lifts. Although the source function is a square, the weighted sum of its divided derivatives has no established nonvanishing for infinitely many $p$.

The source in (17) is the symmetric square of a fixed second-order equation. In fact $v=y+xu$ and $x$ both solve $D^2s=6xs$ on this $b=1$ curve, with $xDv-vDx=-2$. Thus
$$
 D^3(v^2)-24xD(v^2)-24y v^2=0,\qquad D(v/x)=-2/x^2 .
$$
These are identities before reduction and retain the same $u=a_T$ at every mark.

## The two elliptic primitives on the fixed fibre

Let $p=6l-1>7$, $c=K(0)$, $R=D^{p-2}x$, $v=y+xu$ and $B=D^{p-4}v^2$. Work in characteristic $p$ on $E_0^\#$. Then
$$
 D^2B=cv/3,\qquad DB=c(x-u^2)/6,\qquad D^{p-1}v=-cu.             \tag{18}
$$
Indeed $D^p=cV$ gives $D^pv^2=2cxv=(c/3)D^2v$. The difference $D^{p-2}v^2-cv/3$ is killed by $D^2$, hence by $V$. It is elliptic with possible pole only at $O$, of order at most $p+4$. Its derivative, killed by $D$, is a $p$th power whose root has at most a simple pole and is constant. Its weight $p+5$ excludes that constant. The same argument at weight $p+4$ proves the first equality. Use $D(x-u^2)=2v$ for the second, of weight $p+3$. Use $D^pv=cx$ and $Du=-x$ for the last, of weight $p+2$. For the pole bounds use the regular coordinate $u-s^{-1}$ at $O$, $s=-x/y$. Thus $D^2W=(c/3)\widehat L_0^2v$ for $W=\widehat L_0^2B$ in (17). The [four-derivative comparison](2026-12-07-four-derivatives-and-the-marked-fixed-connection-for-the-complete-lame-value.md) gives the pole bounds under which this derivative determines the marked sum.

There are elliptic functions $U,A_1$ with
$$
 D^{p-2}v=uR+U,\quad B=Ru^2/6+Uu/3+A_1,\quad
 DU=xR,\quad DA_1=x(U/3+c/6).                                    \tag{19}
$$
Apply $V$ to the first formula. For the second use $VB=2D^{p-4}(xv)=D^{p-2}v/3$ and the vertical degree bound two. Applying $D$ proves the last two assertions. Write $X=x^3$, $M=(p-1)/2$, $R=yxA(X)$, $U=U(X)$, $A_1=yx^2T(X)$. The shapes follow from the pole bounds and weights $p,p+1,p+2$. The degrees of $A,U,T$ are at most $l-1,l,l-1$. Explicitly
$$
 6X(1+X)A'+(5X+2)A=-c,\quad U'=A/6,\quad
 6X(1+X)T'+(7X+4)T=U/3+c/6.                                      \tag{20}
$$
Hence $A=-(c/2)\,{}_2F_1(1,1-l;1+2l;-X)$ through $l-1$. Let $U_*$ integrate $A/6$ with $U_*(0)=0$. Exactness of $x(U/3+c/6)\eta$ forces its Cartier coefficient at $x^{p-1}$ to vanish. Since $[X^{2l-1}](1+X)^M=c$,
$$
 U=U_*-c/2-c^{-1}[X^{2l-1}](1+X)^M U_*(X).
$$
The last equation in (20) uniquely determines $T$ since a difference gives an elliptic $p$th power of odd weight and pole at most $p+2$. Termwise integration yields $U(-1)-U(0)=c(H_{3l-1}-H_{2l-1})/6$ with $H_m=\sum_{j=1}^m1/j$. Indeed the integral is $c/12$ times $\sum_{n=0}^{l-1}(1-l)_n/((1+2l)_n(n+1))$. Differentiating the terminating Vandermonde identity $F(-l,b;2l;1)=(2l-b)_l/(2l)_l$ at $b=0$ evaluates this sum.

One component after both divided operators is explicit. Write $F_m$ for the elliptic Faber function with principal part $Y^{-m}$ in the strict parameter of the Fay calculation. The weights used below exclude additive constants. Put $L=\widehat L_0$ and $L_{\rm ell}=D^p/p$ on characteristic-zero elliptic functions. After reduction,
$$
 W=-y^p u^2/3+I(P)u+J(P),\qquad
 DI=-\tfrac23\big(cF_{2p+1}+xy^p\big).                            \tag{21}
$$
Indeed $V^2B=R/3$. The group-additive function $u^p-R$ has constant $L(u^p-R)$: lift its coproduct defect as $ph$ and apply $L$ in the first factor. The defect reduces to zero since $L$ is integral and invariant. The weight excludes a constant. The product rule gives $L(f^p)=-(Df)^p\bmod p$. The terms differentiating just one factor cancel the vertical contribution since $D^p=cV\bmod p$. The term differentiating every factor once has coefficient $(p-1)!\equiv-1$. Each other distribution of derivatives has a multinomial coefficient divisible by $p$ and its cyclic orbit has length $p$. Thus $LR=x^p$ and $L^2R=-2y^p$.

In characteristic zero $L^2u=-D^{2p-1}x/p^2$. Its pole in the additive coordinate $z$ is $(2p)!\,z^{-2p-1}/p^2$, with $(2p)!/p^2\equiv2$. The strict parameter preserves this principal part since $z=Y+O(Y^{p^2}/p)$ and $2p+1<p^2-2$. Thus $L^2u=2F_{2p+1}$ upon reduction and $L_{\rm ell}^2x=-2DF_{2p+1}$. Comparing $u$ coefficients in $D^2W=(c/3)L^2v$ gives $D^2I=-(2c/3)DF_{2p+1}-4y^{p+1}/3$. The ambiguity in $DI$ is a $p$th power with root of pole order at most three since the full pole bound for $W$ is $3p+2$. A root of the required weight one modulo six is absent in $\langle1,x,y\rangle$.

For the characteristic-zero period lattice $\Lambda$ with $\eta=dz$, write $x=\wp_\Lambda(z)$ and $G_m(\Lambda)=\sum_{\lambda\ne0}\lambda^{-m}$. The three nonzero two-torsion marks have the same value of $D^{2p}x$ since $2p+2$ is divisible by six. Summing their absolutely convergent lattice series gives
$$
 (L_{\rm ell}^2x)(D_0)=\frac{(2p+1)!}{3p^2}(2^{2p+2}-1)G_{2p+2}(\Lambda),
 \qquad D_0=(-1,0).                                                \tag{22}
$$
Set $s=x^{-1/2}$ with $y=-s^{-3}\sqrt{1+s^6}$, $z=sH_\ell(s^6)$, $N=(p-2)/3$. Matching the polar part in $s$ gives
$$
 F_{2p+1}=-yx^{p-1}P(x^{-3}),\quad
 P(U)=\left[(1+U)^M/H_\ell(U)\right]_{\le N},\quad
 (L_{\rm ell}^2x)(D_0)\equiv6P(-1)\pmod p .
$$
Here $(s/z)^{2p+1}=H_\ell(s^6)^{-1}$ through degree $2p+1$ and $(1+U)^{-1/2}\equiv(1+U)^M\bmod U^{N+1}$. The lowest remaining power of $x$ is $p-1-3N=1$. The differential identity $H_\ell+6UH_\ell'=(1+U)^{-1/2}$ gives $P(-1)=1-6([\log H_\ell]_{\le N})'(-1)$. This identifies one half-length endpoint with the level-one Hurwitz value (22). The original readout in (17) includes both $I$ and $J$ at every marked torsion point. Its horizontal nonvanishing remains open.
