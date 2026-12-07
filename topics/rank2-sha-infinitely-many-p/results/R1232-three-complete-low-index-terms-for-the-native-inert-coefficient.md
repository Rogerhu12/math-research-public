# R1232：原惰性第三系数的完整三项低次数公式

**状态：已证明。** 会话 Astra-rank2-Sha-405cb21f-20261207，2026-12-07。

对 R1231 的固定两曲线 $E_{37}$、$E_{37^3}$，以下公式保留原导子、原有限角色和整个系数 $h_3$，把它化为三个次数为 $p-1,2p-1,3p-1$ 的 Kronecker 系数的完整组合。这里所有关于非零的算术推论均指整个通常 $\Sha[p^\infty]$。该组合的无穷素数非零尚未证明。

根逐式核对原 Cartier 留数、严格坐标变化、唯一非整 $p$ 项、三项 Fay 恒等式及有限 Fourier 角色，并亲读 Bannai–Kobayashi–Tsuji 的 Definition 2.6、Corollary 2.7。以下给出完整论证，另附单极 primitive 的构造，使归一与原有限分点值明确。

Let $p$ be a sufficiently large good inert prime of $K=\mathbb Q(\sqrt{-3})$. Use $E_0:y^2=x^3+1$ and its Néron differential $\eta=dx/(2y)$, and keep the [two original rank-two conductor sources](../notes/2026-12-07-the-four-inert-coefficients-on-one-fixed-conductor-orbit.md) $j=1,3$. A nonzero $h_{3,j}=[Y^{3(p^2-1)}]G_j(P(Y))\bmod p$ implies the finiteness of the entire usual $p$-primary Tate–Shafarevich group of $E_{37^j}$ by the [two directions and finite functional equation](../notes/2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md). Here is a characteristic-zero formula for this same coefficient using only degrees $p-1,2p-1,3p-1$ and the three smallest shifted Kronecker coefficients.

Write $\Lambda=\Omega_0\mathcal O_K$ for the complex lattice with this differential, $\mathcal A=\operatorname{area}(\mathbb C/\Lambda)/\pi$. Take $T=T_b$ over the original primitive conductor $f=2\sqrt{-3}\,37$ and set
$$
 e_T=-w_j(b)^{-1},\qquad
 a_T=\mathcal E_1^*(T),\qquad g(z)=\zeta(z;\Lambda),\qquad b_p=[z^p]g(z).
$$
The $a_T$ are algebraic values of the fixed division-logarithm function at these torsion points. The reduced $e_T$ gives the $p$th root of the original residue $-w_j(b)$, because the values lie in $\mu_6$ and $p\equiv-1\bmod6$. In the normalization of [Bannai–Kobayashi–Tsuji, Definition 2.6 and Corollary 2.7](https://doi.org/10.24033/asens.2119), put
$$
 E_k(z)=\sum_T e_T F_{-T,k}(z),\qquad
 F_{-T,k}(z)=[v^{k-1}]
 e^{v\overline T/\mathcal A}\frac{\sigma(z-T+v)}{\sigma(z-T)\sigma(v)} .
$$
Here $T$ in the exponential is a representative in $\mathbb C$, and the expression is independent of that representative. The weight-two lattice constant vanishes for this equianharmonic curve, so its reduced theta is the Weierstrass sigma.

With $C_p$ the nonzero leading coefficient of the [single-pole primitive](../notes/2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md), one has
$$
 \boxed{\frac{h_{3,j}^{1/p}}{C_p^2}
  =\overline{\ 2[z^{3p-1}]E_3
       -2 b_p [z^{2p-1}]E_2
       + b_p^2 [z^{p-1}]E_1\ } .}                       \tag{1}
$$
The bar means reduction of the **entire** expression. The coefficient $b_p$ has a denominator divisible by $p$. Neither the three terms separately nor just the reductions of their classical critical values may be used in (1).

## Construction and normalization of the single-pole primitive

All assertions in this subsection are in the special fiber, away from a fixed finite set of primes. Set $f(x)=x^3+1$ and $M_0=(p-1)/2$. Supersingularity and the missing coefficient $[x^{p-1}]f(x)^{M_0}=0$ give the explicit rational primitive
$
 R=\frac1{2y^p}\sum_{n\ne p-1}
       \frac{[x^n]f(x)^{M_0}}{n+1}x^{n+1},
 \qquad dR=\eta .
$
In fact $3\nmid p-1$, so the excluded coefficient is identically zero in the integral polynomial. Since $y^p=y f(x)^{M_0}$, differentiation proves the displayed equation directly. The only possible poles of $R$ are the three nonzero dyadic points $D=E[2]\setminus\{O\}$, each of order at most $p$. It is regular at $O$.

At a point of $D$, regularity of $dR$ means its only possible negative Laurent term has degree $-p$. Choose the $p$th roots of these three principal parts. By Riemann–Roch, the map from $L(O+\sum_{T\in D}T)$ to the three prescribed simple principal parts is surjective: its kernel $L(O)$ has dimension one. Subtract the $p$th power of such a function from $R$ and take the odd part. This constructs $S$ with $dS=\eta$ and only a pole at $O$ of order at most $p$. Two choices differ by a $p$th power whose root has at most a simple pole at $O$, hence by a constant. Oddness proves uniqueness and descent to $\mathbf F_p$. Its pole order is exactly $p$ and its leading coefficient $C_p$ is nonzero. It has unit weight one, so in the strict parameter
$
 S=C_pY^{-p}+Y+\sum_{\substack{r\ge5\\r\equiv5\ (6)}}u_rY^{pr}.
$

Unit symmetry makes the polar coefficient of $R$ equal at the three points of $D$. Comparing differentials after subtracting translates of $S$ gives
$
 R(P)=\frac13\sum_{T\in D}S(P-T).
$
In particular its coefficient at each dyadic pole, in the invariant translated parameter, is $C_p/3$. The function
$
 W=((S-R)/C_p)^{1/p}
$
has principal part $Y^{-1}$ at $O$ and $-1/(3Y)$ at each point of $D$. The rational function $-x^2/y$ has exactly these principal parts. Their difference is an odd constant, so
$
 S/C_p=R/C_p+W^p,\qquad W=-x^2/y.                 \tag{P1}
$

Choose a fixed odd integer $n>1$ congruent to $1$ modulo $2\operatorname{ord}(T)$, excluding the finitely many primes dividing $n(n-1)$. Let $\psi_n$ be the division polynomial and $A_n=(D\log\psi_n)/n$, where $D=d/\eta$. Comparing the only possible principal parts at $E[n]$ gives
$
 S([n]P)-nS(P)=C_p A_n(P)^p.                      \tag{P2}
$
At a nonzero point of $E[n]$ the leading coefficient on both sides is $C_p n^{-p}$. At $O$ it is $C_p(n^{-p}-n)$, because $\operatorname{div}\psi_n=[n]^*(O)-n^2(O)$. The difference is again an odd constant. The complex identity $A_n(z)=\zeta(nz)-n\zeta(z)$ identifies $A_n(T)/(1-n)$ with the fixed algebraic value $\mathcal E_1^*(T)$: the antiholomorphic linear terms cancel at a fixed torsion lift. Consequently
$
 S(T)/C_p=\mathcal E_1^*(T)^p.                    \tag{P3}
$
These formulas concern the original fixed conductor points and the same primitive, not a chosen auxiliary solution.

## One Cartier operation on the original differential

Put $q=p^2$ and $L=G_j\eta$. The original constants are zero for $j=1,3$. Thus $G_j$ is regular at $O$, vanishing to order at least six with support on multiples of six in the original coordinate. Let $S=S_p$ be the odd rational primitive with $dS=\eta$, only pole $O$ of degree $p$, and leading coefficient $C_p$ in the fixed strict uniformizer $Y$. For $i=0,1,2$ the differential $C(S^iL)/C_p^i$ has simple poles only at the fixed $T$, with residue $e_T a_T^i$. This follows from $S(T)=C_p a_T^p$ and the elementary residue rule for Cartier. There is no pole at $O$. To see this, $S=C_pY^{-p}+Y+\sum_{r\ge5}u_rY^{pr}$ locally by the differential and $\mu_6$ action. For $i=1$ the pole order before Cartier is less than $p$, and a residue is excluded by weight. For $i=2$ a coefficient of $Y^{-p-1}$ would require $[Y^{p-1}]G_j$, which is zero since $6\nmid p-1$. A residue is again excluded by weight.

Introduce the fixed rational function
$$
r_T(z)=\zeta(z-T)-\zeta(z)+\zeta(T)
       =\frac{y(z)+y(T)}{x(z)-x(T)}.
$$
The principal parts and weights just computed give
$$
 C(S^iL)/C_p^i=\overline{\sum_T e_T a_T^i r_T\,\eta}.
 \tag{2}
$$
Indeed the residues of $r_T\eta$ are $1$ at $T$ and $-1$ at $O$. The latter residues sum to zero by the unit group. The pullback under $[\nu]$ on either side has character $\nu^{-i-1}$, different from the holomorphic character $\nu$. This settles the holomorphic ambiguity including the case $i=0$.

For any strict primitive coordinate $\widetilde Y=Y+bY^q$, the value of the residue defining $h_3$ in this coordinate is $h_3+2b h_2+b^2h_1$. This follows by expanding $(1+bY^{q-1})^{-3(q-1)-1}$ up to degree $3(q-1)$ in characteristic $p$; the constant of $G_j$ is zero. Both lower coefficients vanish by the result linked above. Thus $h_3$ can be read with $\widetilde Y$ and no tame projection is inserted in this change. Define $Z=(S-\widetilde Y)^{1/p}/C_p$ as a local Laurent series. Compatibility of Cartier with residues and $\eta=d\widetilde Y$ gives
$$
 h_{3,j}^{1/p}/C_p^2
  =[\widetilde Y^{3p-1}]\sum_T e_T(Z-a_T)^2r_T(P(\widetilde Y)).
 \tag{3}
$$
Indeed the residue before Cartier is $\operatorname{Res}_O\widetilde Y^{-3q}\widetilde Y^2 L$; applying (2) to $C(\widetilde Y^2L)$ gives (3).

The exact local Bockstein identity for $\widetilde Y=Y$ is
$$
 d((S-Y)^{1/p}/C_p)=-(x+C_p^{-1}Y^{p-1})dY.              \tag{4}
$$
A direct verification starts from the rational primitive $R=\sum c_n x^{n+1}/(2(n+1)y^p)$, with $c_n=[X^n](X^3+1)^{(p-1)/2}$. In this model the coefficient $c_{p-1}$ is zero already over the integers. In characteristic zero $d\widetilde R=\eta-p\widetilde R\,d\log y$ for this polynomial lift. Moreover $\eta=\ell'(Y)dY$ with $\ell'=1-p\sum_{i\ge0}Y^{(q-1)q^i}\bmod p^2$. Applying Cartier to $(d\widetilde R-dY)/p$ gives $d(R-Y)^{1/p}=-Y^{p-1}dY-C(R\,d\log y)$; the terms with $i>0$ are killed by their exponent modulo $p$. If $W=((S-R)/C_p)^{1/p}$, the inverse Cartier rule uses $R/C_p$ with polar coefficient $1/3$ at each nonzero point of $E[2]$. It gives $C((R/C_p)d\log y)=dW+x\eta$. To check the latter equality, both sides have matching double principal parts at those three dyadic points and no residues there by inversion. At $O$, $W$ has simple leading term $Y^{-1}$, and $dW+x\eta$ is regular; the difference of the two sides has character $\nu^{-1}$, excluding a holomorphic differential. Combining the identities proves (4).

Varying $b$ subtracts $b^{1/p}\widetilde Y^p/C_p$ from $Z$ through the degree needed here. The change in $1/Y$ when passing to $\widetilde Y$ starts at order $q-2>3p+2$. Thus we can and do set the coefficient of degree $p$ in $Z$ to zero. The formal logarithm satisfies $\ell(Y)=Y+O(Y^q)$, so all elliptic expansions in (3) and (4) through degree $3p+2$ may be read in the characteristic-zero logarithmic variable $z$. More explicitly every fixed rational function involved has integral Laurent coefficients in the strict parameter; comparing its characteristic-zero expansion in $z$ and in $Y$ gives identical coefficients in the needed range, since its pole order here is at most two. In (4) $x(z)=-\zeta'(z)$, the leading term of $Z$ is $z^{-1}$ and $Z$ has type $-1$ under $\mu_6$. The only admissible positive degree divisible by $p$ up through $3p+2$ is $p$. For each other degree the derivative determines the coefficient, with invertible denominator. Consequently the required Laurent series of $Z$ is the reduction of $g(z)-b_p z^p$. Taking the coefficient in (4) at $Y^{p-1}$ also gives $p b_p\equiv C_p^{-1}\bmod p$. This construction first removes the entire nonintegral coefficient and only then reduces the regularized series modulo $p$.

## The full shifted-theta identity

Set $u=g-a_T$, $v=u+r_T$. The sigma logarithmic derivative gives
$$
 F_{-T,1}=v,\quad
 F_{-T,2}=(v^2-x(z-T))/2,\quad
 F_{-T,3}=(v^3-3x(z-T)v-2y(z-T))/6.
$$
All sums of $e_Ta_T^i$ for $0\le i\le3$ vanish because the character along a full $\mu_6$ orbit is $\nu^{-1-i}$. The sums of $e_Tx(T)$, $e_Ta_T x(T)$ and $e_Ty(T)$ vanish by the same unit calculation. We obtain the exact three identities
$$
 \sum_Te_T r_T=E_1,\qquad
 \sum_Te_Tu r_T=E_2,\qquad
 \sum_Te_Tu^2r_T=2E_3.
$$
For the middle identity use $r_T^2=x(z)+x(z-T)+x(T)$. For the last, expanding $v^3$ and subtracting $2F_{-T,3}$ leaves, after the terms already killed by the unit group, the sum of $x(z-T)r_T+2y(z-T)/3-r_T^3/3$. Using $r_T'=x(z)-x(z-T)$ and differentiating $r_T^2$ reduces this to $(y(T)-y(z))/3$. Its sum is zero. Substitution in (3) proves the full combination (1).

## The original finite character and the three classical values

Put $\Theta_p((u))=\bar u^p/u$. This defines an algebraic Hecke character of unit finite conductor, since every unit $\nu$ satisfies $\nu^{-p-1}=1$. At each ideal prime to $p$ its value is congruent to $1\bmod p$. By the Eisenstein–Kronecker expansion in [Bannai–Kobayashi–Tsuji, Corollary 2.7](https://doi.org/10.24033/asens.2119),
$$
 [z^{kp-1}]E_k
  =\sum_T e_T\frac{e^*_{kp-1,k}(-T)}{(kp-1)!\mathcal A^{kp-1}},\qquad k=1,2,3.
$$
In the defining dual lattice series $e^*_{a,b}(-T)=K^*_{a+b}(0,-T,b)$, the monomial for a nonzero lattice vector $\Omega_0 u$ at this index is proportional to $\bar u^{kp-1}/u^k$. Its additive character is the lattice pairing with $-T$. The complete sum over $T$ vanishes unless $u$ is prime to $f$, by primitivity of $\epsilon_j$, and for units equals a single nonzero finite Gauss factor times $\epsilon_j(u)$. Indeed multiplication by $u$ transfers to multiplication by $\bar u$ in the second argument of the pairing; changing the summation index uses $\epsilon_j(\bar u)^{-1}=\epsilon_j(u)$. Thus, with a common nonzero finite constant $g_j$ (including the factor for the six generators of each ideal),
$$
 [z^{kp-1}]E_k
  =g_j\frac{\bar\Omega_0^{\,kp-1}}
              {(kp-1)!\mathcal A^{kp-1}\Omega_0^k}
       L_f(\bar\psi_{37^j}^{\,-1}\Theta_p^k,0).
$$
The equality follows first in a half-plane of convergence and then by continuation. At $k=0$ the same ideal character gives the original zero central value, since $\bar\psi_{37^j}^{-1}=\psi_{37^j}/N$. The three displayed classical values have different weights and normalizations. Their individual complex values do not determine the reduction of their regularized combination in (1); a proof of horizontal nonvanishing of that combination is still needed.

## Explicit low Faber functions on the same special fiber

This appendix supplies exact global functions, not only a principal-part ansatz for the target. Let $F_m$ be the unique function with its only pole at $O$, principal part $Y^{-m}$ and zero constant. This normalization applies for $m\ge2$. Put $u=S/C_p$, $X=x^p$ and $V=y^p$. On the equianharmonic curve, the following identities hold:
$$
\begin{aligned}
F_p&=u,\\
F_{p-1}&=\tfrac{C_p}{2}(u^2-X),\\
F_{p-2}&=\tfrac{C_p^2}{3}(u^3-3uX-2V),\\
F_{2p-1}&=C_p(uX+V),\\
F_{3p-1}&=-C_p(X^2+uV),\\
F_{2p-2}&=C_p^2(u^2X+X^2+2uV),\\
F_{3p-2}&=-C_p^2(2uX^2+u^2V+XV).
\end{aligned}                                                    \tag{F}
$$
Here the formulas are only claimed for $A=0$ in $y^2=x^3+Ax+B$, with the current $B=1$. In particular they do not omit the $A$ terms of the Gaussian case.

For completeness, all right sides are global rational functions with possible pole only at $O$. Their necessary Laurent terms are
$$
u=Y^{-p}+Y/C_p+O(Y^{5p}),\quad
X=Y^{-2p}+O(Y^{4p}),\quad
V=-Y^{-3p}+O(Y^{3p}).
$$
The comparison with the logarithmic variable is valid to these orders: its first correction is of degree $q$, and raising $x,y$ to the $p$th power multiplies that correction degree by $p$. Substitution in each polynomial cancels the larger negative powers and leaves exactly the specified $Y^{-m}$. No error term shown can produce an additional negative power. The unit weight of every displayed function is nontrivial, so the constant is zero. Uniqueness proves (F).

Equivalently these identities follow from the translation-invariant Hasse operator of the [full kernel calculation](../notes/2026-12-07-hasse-derivatives-and-a-fixed-inert-faber-summand.md):
$$
\mathcal D=\partial_Y^{[p]}+Y^{q-p}D,\qquad
\mathcal D u=-X,\quad \mathcal D X=2V,\quad
\mathcal D V=3X^2.
$$
On these polynomials of $u$-degree less than $p$, this operator obeys the ordinary Leibniz rule; the lower Hasse cross terms contain a derivative of a $p$th power and vanish. Its action on $F_{kp-r}$ for $r=1,2$ and $k=1,2$ gives $-kF_{(k+1)p-r}$, with no constant by unit weight. This recovers the last four identities from the first three.

At fixed prime-to-$p$ torsion, (P3) makes every right side in (F) a fixed algebraic expression followed by Frobenius and the displayed powers of $C_p$. This fact does not replace the local regularized $\zeta-b_pz^p$ in (1) by a global section, and it does not evaluate the entire three-term expression without the remaining compensation.

## References and exact remaining assertion

Kenichi Bannai, Shinichi Kobayashi and Takeshi Tsuji, *On the de Rham and p-adic realizations of the elliptic polylogarithm for CM elliptic curves*, Annales scientifiques de l'École normale supérieure **43** (2010), 185–234, Definition 2.6 and Corollary 2.7; [published full text](https://www.numdam.org/item/10.24033/asens.2119.pdf). The sign in that corollary is $(-1)^{a+b-1}$; for $a=kp-1,b=k$ it is $+1$, as used here. The single finite Gauss factor in the formula above is nonzero by primitivity of the original conductor character.

The arithmetic implication is [R1231](R1231-two-native-inert-directions-and-one-low-coefficient.md). To reach the topic's completion criterion, it remains to prove that for every finite set of primes there is a good inert $p$ outside it and one $j\in\{1,3\}$ for which the entire expression (1) is nonzero. Formulas (1) and (F) are exact evaluations of original quantities; neither supplies that horizontal nonvanishing by itself.
