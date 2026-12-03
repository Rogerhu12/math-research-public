# R22 — Two transverse theta branches and the ordinary projection of their weight-one tangent

**已证明的中间结论。** 本文识别实际分支与原投影，不证明原低阶调节子在无穷研究素数上非零。

Put $a=137,\ b=219,\ c=30003,\ K=\mathbf Q(i),\ k=\mathbf Q(\sqrt{-c})$. Use the fixed primitive theta triple of the [second CM branch theorem](R19-ordinary-selmer-nonlifting-on-the-second-cm-branch.md): before distributing tame Dirichlet twists, it is $f=\theta_K(\psi_1r_b)$ of weight two and $g=\theta_K(r_a), h=\theta_K(r_c)$ of weight one, with $r_c=r_ar_b,\ r_d^2=\chi_d|_{G_K}$, and $r_d^j=r_d^{-1}$. Here $j$ denotes conjugation over $\mathbf Q$. We specify all tame changes below. Let $p$ be any sufficiently large prime satisfying
$
  p\equiv1\bmod4,\qquad (137/p)=(219/p)=-1 .
$
These primes have density $1/8$. They split in $K$ and $k$. Write $L$ for a finite $p$-adic coefficient field large enough for these families, with scalars enlarged for CM periods when needed.

The form $h$ admits ordinary $K$-theta branches $h_+,h_-$ with respective finite characters $r_c,r_c^j$, and an ordinary $k$-theta branch $h_0$. All use the prescribed place above $p$ in their own field. At the origin their stabilized forms coincide, since the central Frobenius is scalar. When $h$ is multiplied by a fixed Dirichlet character below, multiply **each** of the three branches by it.

1. The image of the completed local Hecke algebra on the pair $h_+,h_0$ is exactly $L[[T]]\times_L L[[S]]$. The two fixed operators $T_5,T_{11}$ generate the two respective branch maximal ideals in this image.
2. Fix the indicated $f,g$ at weights $2,1$, with their ordinary stabilizations and the translated $g$-vector specified below. Along each $K$-branch the true $f$-dominant Hida triple product $\mathscr L_\pm$ vanishes to order at least two at the common origin. In particular the nonzero weight-one tangent $h'_+-h'_-$, differentiated in the same ordinary weight coordinate, has **zero** original $f$-component in the following precise sense:
$
 a(1,\eta_f1_{\breve f}\operatorname{Tr}_{N/N_f}\,
 e_{\mathrm{ord}}\{ V_{24}g\,[(h'_+-h'_-)|[\Theta_0]]\})=0 .     \tag{1}
$
Here $V_d A(q)=A(q^d)$ up to a fixed nonzero normalization if using adelic translates, $N$ is the common tame level, and $[\Theta_0]$ is Hsieh's fixed central coefficient twist and $p$-depletion (§3.6). The symbol $\eta_f1_{\breve f}$ is his $f$-congruence projection. The input $q$-series inside braces in (1) is nonzero, for every such $p$.

## The fixed transverse Hecke directions

At $5=(2+i)(2-i)$ the prime splits in $K$ and is inert in $k$, because $-c\equiv2\bmod5$. Its Hecke trace vanishes identically on the $k$-branch. On the $K$-branch the two finite characters at the conjugate ideals are opposites: their sum is zero because the same $h$ is induced from $k$. In an ordinary ray-character weight coordinate, if $A=\Xi_{\mathfrak p}'( (2+i))$ and $B=\Xi_{\mathfrak p}'( (2-i))$, then $A-B$ is, up to the fixed reciprocity sign,
$
 \frac{\log_p((2+i)/(2-i))}{\log_p(1+p)} .
$
Indeed on principal ideals the variable character is the pro-$p$ component of the indicated $p$-adic embedding of a generator, raised to the universal weight. Gaussian units drop out. The ratio is a $p$-unit and not a root of unity, by its unequal valuations at the primes over 5. Its logarithm is nonzero: the kernel of the $p$-adic logarithm on the units of a finite extension is torsion. Thus $T_5$ is a uniformizer on $h_+$ and identically zero on $h_0$. The coefficient of $q^5$ in $h'_+-h'_-$ is $2r_c((2+i))(A-B)$, up to the nonzero common tame character value at 5. In particular it is nonzero.

At $11$ the roles reverse: it is inert in $K$, while $-c\equiv5\bmod 11$ is a square. If $\mathfrak l\mid11$ in $k$, take $\mathfrak l^{h_k}=(z)$, where $h_k$ is its class number. The pair of induced finite character values again sum to zero. The difference of the ray-character derivatives is a nonzero multiple of $\log_p(z/\bar z)/(h_k\log_p(1+p))$, by the identical principal-ideal computation and the two valuations at 11. Hence $T_{11}$ is zero on $h_+$ and is a uniformizer on $h_0$. In the product of the two completed branch rings the Hecke image is contained in the equal-residue fiber product since the systems agree at the origin. It contains $(u(T),0)$ and $(0,v(S))$, where each series has order one; formal inversion and completeness give $(T,0)$ and $(0,S)$. Adding constants proves assertion 1. This two-coordinate computation specifies the transverse operators. In fact the published theorem of Betina–Dimitrov gives the entire local geometry here. Its character $\psi_-=\psi/\psi^j=r_c/r_c^j=\chi_c|_{G_K}$ is quadratic and its splitting field is $N$, biquadratic over $\mathbf Q$; $p$ splits completely there. The paragraph immediately after their Theorem C identifies the complete characteristic-zero minimal ordinary eigencurve ring with the fiber product of **four** weight rings over their common residue field (over $\overline{\mathbf Q}_p$): the two $K$-CM branches and two $k$-CM branches. It also gives simple zeros of the two **finite-order Artin** anticyclotomic Katz functions belonging to those branches. Their infinity type differs from the elliptic Katz functions in the original projection below.


## The exact four-branch image after deleting $p$

Call the two $k$-branches $h_{0,+},h_{0,-}$; their primitive finite characters are conjugate. Write $Y=e^s$ in a characteristic-zero completed local weight coordinate, the same for all four, normalized using $1+p$. For each coefficient $a_n$ with $p\nmid n$ normalize it by multiplying by $Y^{-\log_p(n)/(2\log_p(1+p))}$. This is a unit of the common weight ring and hence preserves the weight algebra generated by these coefficients. Let $B^{(p)}$ be the closed subalgebra of the four branch rings generated by the common weight ring and all these $p$-depleted eigenvalues. Then
$
 B^{(p)}=
 \left\{(F_1,F_2,F_3,F_4)\in L[[s]]^4:
     F_i(0)\ {\rm all\ equal},\quad
     F_1'(0)+F_2'(0)=F_3'(0)+F_4'(0)\right\}.               \tag{3}
$
The order is $K+,K-,k+,k-$. For an ideal $\mathfrak n$ prime to the primitive conductor in either field $J$ and of norm $n$ prime to $p$, its variable factor after normalization is
$
 \Xi_J(\mathfrak n)(Y)/\Xi_J((n))(Y)^{1/2}.
$
This is inverted by $\mathfrak n\mapsto\bar{\mathfrak n}$, since $\mathfrak n\bar{\mathfrak n}=(n)$. Finite characters and the primitivity support are carried to the conjugate branch (the fixed Dirichlet twist is conjugation invariant). Thus the whole normalized coefficient on $J-$ is that on $J+$ at $-s$. Every normalized $p$-depleted coefficient has derivative sums zero in each pair. Common weight series have equal derivative sums, and (3)'s right side is closed under products by the equal-residue condition. This proves one inclusion.

On the $K$-branches the normalized $T_5$ equals $(u(s),-u(s))$ with $u$ odd of order one: its two summands have opposite finite coefficients and inverse variable factors, while the other two branches vanish. Likewise normalized $T_{11}$ gives $(v(s),-v(s))$ on the $k$-pair, identically zero on the $K$-pair, and $v$ is odd of order one. Divide by the respective diagonal weight units $u(s)/s$, $v(s)/s$ to obtain
$
 d_1=(s,-s,0,0),\qquad d_2=(0,0,s,-s)
$
in $B^{(p)}$. Write $z=(s,s,s,s)$ for the common weight. The vectors $z,d_1,d_2$ span all allowed linear terms. Moreover $(d_i^2\pm zd_i)/2$ are the four individual coordinate vectors multiplied by $s^2$. Multiplying by diagonal weight series realizes every four-tuple with zero constant and linear terms. This proves (3), including the independence of the second and third jets in this algebra.

The actual missing first-order direction can also be identified directly. Let $(\pi)=\mathfrak p$ be the chosen ray prime of the Gaussian field and $(z_0)=\mathfrak q^{h_k}$ the corresponding power of the chosen ray prime of $k$. The common central eigenvalue $A$ of $U_p$ is nonzero. On the two $K$-branches it has the same first derivative $A\log_p(\bar\pi)/\log_p(1+p)$, and on the two $k$-branches it has the same first derivative $A\log_p(\bar z_0)/(h_k\log_p(1+p))$, up to the common reciprocity convention. Indeed the ordinary theta series omits the ray prime and has $p$-coefficient the finite character times the variable character on the opposite prime; the central character values are all $A$ by scalar Frobenius. These two derivative values differ: $\bar\pi^{h_k}/\bar z_0$ is a $p$-adic unit at the fixed embedding, but its divisor in $N$ is nonzero. The extensions to $N$ of the two opposite primes of the *different* fields consist of two distinct pairs among the four primes over $p$, with only one prime in common. Consequently the ratio is not torsion, and its logarithm is nonzero. Adjoining $U_p$ to (3) realizes all four first jets and hence the entire equal-residue fiber product on these branches. The full four-branch structure is in agreement with the cited published theorem, without inferring it just from a local tangent dimension.

## The same primitive projection on both $K$-branches

Distribute inverse finite Dirichlet twists to reach minimal conductor exponents: at split $137$ cancel one quartic inertial character of $g$ and apply the inverse twist to $h$; at split $73$ cancel one quartic inertial character of $f$ and apply the inverse to $h$. At each prime the two affected original characters have the same unordered $\{\rho,\rho^{-1}\}$ on inertia with $\rho$ quartic, hence the two twisted principal series both have exponent one. The triple tensor is unchanged. In the order $f,g,h$ the exponents are
$
 137:(0,1,1),\qquad 73:(1,0,1),\qquad
 3:(2,0,2),\qquad 2:(5,2,4).
$
At 3 the two induced supercuspidals for $f,h$ have equal inertial pairs, a tame quartic and its inverse on the unramified quadratic field. Thus their tensor has inertia invariants and $L(f_3\times h_3,s)\ne1$. Hsieh's Case IIa translates the spherical $g_3$ by $3^{\lceil2/2\rceil}=3$. At 137 and 73 both positive exponents equal one, so the Case I shifts are trivial. At 2, $f$ is supercuspidal of exponent 5, $h$ supercuspidal of exponent 4, and $g$ a twist-minimal principal series with characters of exponents 0 and 2. The quartic $r_a$ is unramified there, and $r_b/r_b^j$ is nontrivial unramified there. The dyadic local representations therefore agree, up to local unramified twists, with the types in the [four-factor formula](R18-four-cuspidal-cm-factors-and-an-actual-balanced-class.md). Its explicit rank-one integral on the conductor-two principal-series vector applies with $g\mapsto V_8g$; the integral is nonzero and the unramified normalizations are units in the central germ. Consequently Hsieh's adjustment has $d_g=24,\ d_h=d_f=1$, with no IIb spherical stabilization of any factor. These data are constant on the two families because the ordinary ray character at $p$ is unramified at all the tame places. The residual distinguished hypothesis on the dominant $f$ holds for all large $p$ here: its two local roots have slopes zero and one, and the CM residual induction is irreducible since its two inertial weights are different. Construction of the dominant function only requires ordinarity of the other two forms, allowing the repeated $h$-root.

In [Hsieh, Def. 3.3, §3.6, (3.8), Def. 3.5], fixing $f,g$ now gives exactly the linear functional
$
 \mathscr L_\pm(T)=
  a(1,\eta_f1_{\breve f}\operatorname{Tr}_{N/N_f}\,
  e_{\rm ord}\{V_{24}g\,[h_\pm(T)|[\Theta(T)]]\}) .           \tag{2}
$
Specifically, the auxiliary sum involving $d_f$ is the identity; $\Theta(T)$ depends only on the common three weights and the fixed branch character of $f$. For $A=\sum a_nq^n$, $A|[\Theta]=\sum_{p\nmid n}\Theta(n)a_nq^n$. No balanced class or regularity of a $g$- or $h$-dominant projection is used in (2).

The weight-one specializations used here are in the stated domain of the published interpolation formula. Hsieh §3.1 includes classical weight-one forms in $X_{I}^{\rm cls}$, and §3.7 defines its actual $f$-dominant domain using $X_{I_1}^+\times X_{I_2}^{\rm cls}\times X_{I_3}^{\rm cls}$ with $k_1\ge k_2+k_3$ and equal parity. Thus Corollary 3.13 applies directly to the classical CM points of weights $(2,1,1)$, including the finite characters below. The proof of Proposition 8.1 explicitly uses these weight-one CM points as well. No limit through a nonexistent dominant fixed-weight-two range with both other weights at least two is used.

To calculate vanishing orders, one can vary $g,h$ in two $K$-CM weight parameters and then fix $g$. Write $X,Y$ for the normalized unit coordinates of the two ordinary weights, central values 1. Put $1+W_1=(XY)^{1/2}$ and $1+W_2=(X/Y)^{1/2}$. At finite-order points the four characters selected by $f$-dominance are $\psi_d^{-1}$ times the anticyclotomic characters along the following rows, where $\zeta_i$ denotes the finite character of $1+W_i$:
$
\begin{array}{c|c|c|c}
 (g,h)\text{ orientation} &\text{finite twist on Katz row}
   & d\ (h_+) & d\ (h_-)\\ \hline
 (1,1)&\zeta_1^{-1}&c&1\\
 (j,j)&\zeta_1&a&b\\
 (1,j)&\zeta_2^{-1}&1&c\\
 (j,1)&\zeta_2&b&a
\end{array}
$
This follows by multiplying $\psi_1 r_b\,r_a^{e_1}r_c^{e_2}$; the change from $h_+$ to $h_-$ interchanges the two $h$ columns of the original tensor labels, and does not conjugate the distributed Dirichlet twist. The calculation of the four local interpolation modifiers is exactly the row calculation of the four-factor formula with the displayed new labels. Explicitly at positive conductor exponents $m_1,m_2$, all eight local $L$-factors are 1; with $A_d=(\psi_d^{-1})_{\mathfrak p}(p)$ both Hsieh and the product of Katz have
$
 [p^{m_1}(A_{d_{11}}A_{d_{jj}})^{m_1}
   p^{m_2}(A_{d_{1j}}A_{d_{j1}})^{m_2}]^{-1}
$
by $\tau(\zeta_i)\tau(\zeta_i^{-1})=p^{m_i}$. The four archimedean types are $(1,0)$, so the period discrepancy is constant in the pair; divide each interpolation by a nonzero reference value as in the four-factor formula. The one-variable Katz nonvanishing and Weierstrass argument there applies to these same four branches. The only tame change in unit normalization is the shifts just verified. This gives the product of the four corresponding Katz germs, up to a unit, as $\mathscr L_\pm^2$. On $X=1,\ Y=1+T$, both $W_i$ have order one. The two moving target germs have orders at least two each by the ordinary Katz Selmer bound for the two actual elliptic groups. The other two have nonzero constant terms since $E_1,E_c$ have nonzero complex central values. Thus $2\operatorname{ord}\mathscr L_\pm=e_a+e_b\ge4$.

There is also an exact symmetry of these two projected functions, stronger than a relation on their tangent spaces. In the multiplicative weight coordinate $Y=1+T$ just used, it is
$
  \mathscr L_+(Y-1)=\mathscr L_-(Y^{-1}-1).
$
Indeed for $p\nmid n$ the contribution of a prime-to-conductor ideal $\mathfrak a$ of norm $n$ to $h_+(Y)|[\Theta(Y)]$ is its finite character times the fixed $\Theta_0(n)$ and $\Xi(\mathfrak a)(Y)/\Xi((n))(Y)^{1/2}$. The possibly ramification-lowering tame Dirichlet twist is incorporated into the primitive finite character. The square-root factor is exactly the $h$-weight part of $\Theta$ in Hsieh §3.6, since $\Xi((n))(Y)=Y^{\log_p(n)/\log_p(1+p)}$ in the ordinary weight convention. Conjugate $\mathfrak a$; its finite character for $h_-$ is the same and its admissibility for the conjugate primitive conductor is unchanged. Since $\mathfrak a\bar{\mathfrak a}=(n)$, the remaining ratio is the inverse of the original one at $Y$, hence the original one at $Y^{-1}$. The equality is coefficientwise, including the tame bad coefficients; all $p$-multiples have been deleted. Apply the same linear functional (2). In particular the two $K$-branches do not supply two independent scalar lower-order projections. This prime set is contained in the completely split set of the mixed ordinary heights. The regular $h=\theta_K(r_b)$ in the original four-factor diagonal class and the irregular $h=\theta_K(r_c)$ here are different weight-one forms on that common prime set.

Differentiate (2) and subtract at the origin. The part differentiating $\Theta$ cancels because $h_+(0)=h_-(0)$, giving (1). The $q^5$-coefficient established above survives $[\Theta_0]$ for $p>11$. The nonzero $V_{24}g$ times this nonzero series is nonzero in the formal series domain. Its ordinary $f$-projection vanishes nonetheless. In the logarithmic coordinate opposite branches have $n$-th derivatives differing by the sign $(-1)^n$. This imposes no single-branch evenness or cubic vanishing. Formula (3) also shows precisely why congruence of the incomplete Hecke germs alone does not propagate a nonzero quadratic or cubic coefficient from the $k$-branch to the $K$-branch: independent quadratic and cubic terms already occur in the incomplete algebra. The original $\mathscr L_\pm$ are specific elements whose values still require arithmetic. These fixed Hecke coordinates therefore detect nontrivial motion of the original cuspidal input without giving a nonzero quadratic or cubic coefficient of the dominant regulator or an upper bound for either usual Shafarevich–Tate group.

### Primary references

- M.-L. Hsieh, *Hida families and p-adic triple product L-functions*, Amer. J. Math. 143 (2021), 411–532, §§3.3–3.7, 6.1, 6.4–6.5. [Accepted author version](https://arxiv.org/pdf/1705.02717v5).
- A. Betina and M. Dimitrov, *Geometry of the eigencurve at CM points and trivial zeros of Katz p-adic L-functions*, Adv. Math. 384 (2021), 107724, especially the quadratic case immediately following Theorem C. [Author version](https://arxiv.org/pdf/1907.09422), [published paper](https://doi.org/10.1016/j.aim.2021.107724).
- M. Dimitrov and E. Ghate, *On classical weight one forms in Hida families*, JTNB 24 (2012), §7.4, for the double imaginary-CM branches in the Klein-four case. [Author paper](https://mathweb.tifr.res.in/~eghate/weight1-jntb-final.pdf).
- A. Agboola and B. Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, Ann. Inst. Fourier 56 (2006), Theorem 2.1.4 and Corollary 2.1.5. [Published paper](https://doi.org/10.5802/aif.2206).
