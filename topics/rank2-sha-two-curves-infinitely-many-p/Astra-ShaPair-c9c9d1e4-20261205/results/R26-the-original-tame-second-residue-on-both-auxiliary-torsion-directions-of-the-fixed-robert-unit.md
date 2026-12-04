# R26. The original tame second residue on both auxiliary torsion directions of the fixed Robert unit

**Proved intermediate result.** Formula (8) gives an exact primitive CM central-value identity using the previous complete unit for 219. Formula (9) identifies its ordinary reduction at the study prime with the nonvanishing of the original angular product. The required frequency of that nonvanishing is open.

Use [R23](R23-a-single-horizontal-central-value-for-the-original-first-residue.md) on its regular ray, $p\ge7$, excluding the fixed exceptions, and $\nu(2)=1$. Write $K=\mathbf Q(i)$, $O=\mathbf Z[i]$, $\kappa=\chi_{-219}$, $\mathfrak f=(1+i)^3$, $m_0=4\cdot219$. Let $\Omega O$ be the period lattice of the arithmetic differential $dx/(2y)$ of $E_1:y^2=x^3-x$, with positive real $\Omega$. Use its complex coordinates $X=\wp(z)$, $Y=\wp'(z)/2$. Every odd integral Gaussian ideal has exactly one generator $\alpha=1\bmod\mathfrak f$; the conductor-32 CM character may be chosen as $\lambda((\alpha))=\alpha$. The conjugate choice defines the same weight-two form. With the two Gaussian places above $Q$, let $d_Q:(O/Q)^\times\longrightarrow\mathbf F_p$ be
$$
                d_Q(u)=\operatorname{ind}_Q((u/\bar u)\bmod\pi).
$$
For each unit $u$ let $P_u=[\Omega u/Q]\in E_1[Q]$. The argument of $d_Q$ is well-defined through the split algebra $O/Q\simeq\mathbf F_Q\times\mathbf F_Q$; its real scalar factors disappear.

Set $\mathcal A=\{c\in(O/m_0)^\times:c\equiv1\bmod\mathfrak f\}$, $C_c=[\Omega c/m_0]$ and $w_c=\kappa(Nc)$. All the $C_c$ are distinct. Let $Z(z)=\mathcal E_1^*(z,\Omega O)$ be the completed Weierstrass zeta function. On the square lattice this equals $\zeta(z)-\pi\bar z/\operatorname{area}(\Omega O)$: the quasi-period constant proportional to $z$ vanishes by the $i$ symmetry. It is single-valued on the torus, odd, with principal part $1/z$ at the origin. Its value at a nonzero torsion point is written $Z(C)$. Define
$$
  H(P)=\sum_{c\in\mathcal A}w_c
        \left[Z(C_c)+\frac{Y(P)-Y(C_c)}{X(P)-X(C_c)}\right].           \tag{1}
$$
This is a single rational function over a fixed number field, independent of $p,Q$. The sum of the $w_c$ is zero: the primary restriction is dyadic, and the norm on the residue factors at the odd primes is surjective onto their rational units, where $\kappa$ is nontrivial. By the Weierstrass addition law (1) equals $\sum_c w_c Z(P+C_c)$. In particular it is regular at $0$ and has simple poles at exactly $-C_c$, with nonzero principal coefficients $w_c$. The two descriptions agree at removable singularities.

For reduction at $p\nmid 2m_0 Q$ all $Z(C_c)$ are integral. An elementary check works for a point $C$ of order $m\ge3$ prime to $p$. Sum the zeta addition law from $(C,C)$ through $((m-2)C,C)$; oddness and $(m-1)C=-C$ express $-mZ(C)$ as the sum of those $m-2$ chord slopes, taking the tangent at $C$ in the first term. The coordinates and all denominators are integral at $p$, with the denominator in each slope a unit: good reduction injects prime-to-$p$ torsion and $kC\ne\pm C$ for $2\le k\le m-2$. The tangent uses $2Y(C)\ne0$ in the special fibre. The case $m=2$ has $Z(C)=0$. All coordinates and zeta values here lie in the unramified torsion field at $p$. For the $P_u$ the values $H(P_u)$ are likewise integral there since their torsion orders are prime to $m_0$ and $p$; no reduced evaluation lies at a pole.

**Exact positive characteristic test.** Write $\bar H$ for the good reduction of (1) in the chosen maximal unramified extension at $p$, and use the reductions of $P_u$. Then
$$
 \boxed{
   \operatorname{ind}_Q(\mathcal B_Q)\ne0
     \quad\Longleftrightarrow\quad
       \sum_{u\in(O/Q)^\times} d_Q(u)^2\,\bar H(P_u)\ne0
                    \quad\text{in }\overline{\mathbf F}_p .}           \tag{2}
$$
The two lower moments obey $\sum_u H(P_u)=0$ in characteristic zero and $\sum_u d_Q(u)\bar H(P_u)=0$ in characteristic $p$.

To prove this, put $M=m_0 Q$. Initially for $\operatorname{Re}s$ large, split the Hecke $L$-series of a character $\lambda\xi$ into the primary residue classes modulo $M$, omitting all primes dividing $M$. Since the summand attached to a primary $\alpha$ is $\xi(\alpha)\alpha/|\alpha|^{2s}$, at $s=1$ analytic continuation of the Eisenstein–Kronecker series gives
$$
 \frac{L^{(M)}(\lambda\xi,1)}{\Omega}
       =\frac1M\sum_{\substack{a\in(O/M)^\times\\a=1\bmod\mathfrak f}}
                   \xi(a) Z([\Omega\bar a/M]).                         \tag{3}
$$
The conjugate on $a$ comes from the numerator $\alpha$ instead of $\bar\alpha$. This formula can be obtained simply by replacing $\alpha$ by $a+M t$ before continuation, and scaling the square lattice by $\Omega$; no factor from the four Gaussian units remains because the generator is primary. For the analytic identification use Bannai–Kobayashi's Eisenstein–Kronecker convention or the analogous partial Hecke formula used by Coates–Li. [Bannai–Kobayashi](https://arxiv.org/abs/math/0610163) · [Hecke residue-class formula](https://doi.org/10.1112/plms.12379)

First take $\xi=\kappa\circ N\cdot\theta/\theta^c$, the numerator in R23. All primes of $M$ are already omitted by the primitive $L$-series (at both degree-one places above $Q$, at all places over $3,73$, and by the dyadic character of $\lambda$). Write $\bar a/M=c/m_0+u/Q$ by the Chinese remainder theorem. Then $c=\bar a/Q\bmod m_0$ is primary since $Q=1\bmod8$, and $\kappa(Nc)=\kappa(Na)$ since $Q^2$ is a square. Also $u=\bar a/m_0\bmod Q$, so the logarithmic exponent of $\theta/\theta^c$ at $a$ is $-d_Q(u)$. Hence (3) becomes the exact equality
$$
      \frac{M}{\Omega}L(g\otimes\kappa,1)
           =\sum_{u\in(O/Q)^\times}\zeta_p^{-d_Q(u)}H(P_u).           \tag{4}
$$
The factor $\zeta_p$ and the choice of index are paired as in R15. Units $Q$ and $m_0$ in these residue systems are rational, so no further Gaussian ray condition at $3$ or $73$ is required. At the trivial tame character the same sum without weights is zero: it equals the imprimitive central value of the fixed rank-two CM twist $E_{219}$, with Euler factors removed.

Here even R23's denominator can be compared directly with $\Omega$. Represent $f^\#$ by $\lambda(\theta^c)^{-2}$. Formula (3) for this character gives an integral element in the extension of the unramified torsion field by $\mu_p$. Modulo $\varpi$ its weights all reduce to 1, so its reduction is that of the fixed $L(\lambda,1)/\Omega$ times the missing Euler factors of the untwisted series at places dividing $3,73,Q$. The fixed value is nonzero, algebraic (apply (3) with only the dyadic modulus), and a $p$-unit outside finitely many fixed primes. The fixed-place factors at $3,73$ are nonzero algebraic numbers and can be treated in the same way. At $Q$ the two factors reduce to $1-r/Q$ and $1-s/Q$, both units on the regular ray. Restoring the Euler factors for the primitive one-sided $f^\#$ leaves them $p$-units: at a restored root their unit character is $1\bmod\varpi$, and the fixed prime-to-$p$ denominators were just checked. Thus $L(f^\#,1)/\Omega$ itself has $p$-adic unit valuation. Equation (4) has the same valuation as R23's normalized ratio.

Choose integral lifts $e_u$ of $-d_Q(u)\in\mathbf F_p$. All $H(P_u)$ belong to an unramified $p$-integral ring. Modulo $\varpi^3$, expand the right side of (4) as the sum of the constant, linear and quadratic binomial moments. The constant is exactly zero. R23 proves valuation at least $2$, so $\sum e_uH(P_u)$ is divisible by $\varpi$; since it is unramified it is divisible by $p$. For $p\ge5$ the term $\varpi\sum e_uH(P_u)$ consequently vanishes modulo $\varpi^3$. The remaining second divided residue is
$$
        \tfrac12\sum_{u\in(O/Q)^\times}d_Q(u)^2\,\bar H(P_u).
$$
This proves both lower-moment assertions and (2), including the fact that the arbitrary integer lifts have no effect.

**Two exact elliptic trace identities.** For any primary Gaussian $\alpha$ prime to $m_0$, one has the identity of rational functions
$$
         \sum_{D\in E_1[\alpha]} H(P+D)
                 =\alpha\,\kappa(N\alpha)\,H([\alpha]P).               \tag{5}
$$
Indeed the completed zeta distribution is $\sum_{D\in E[\alpha]}Z(z+D)=\alpha Z(\alpha z)$: the poles and anti-holomorphic parts agree by $N\alpha=\alpha\bar\alpha$, and the remaining holomorphic elliptic constant is zero by oddness. Multiplication by $\alpha$ permutes the primary unit classes modulo $m_0$ with multiplier $\kappa(N\alpha)$ on their weights. In particular the two Gaussian trace eigenfactors at each admissible $Q$ are $-\pi$ and $-\bar\pi$. Also $H(0)=0$ by the fixed rank-two central value in (3) with level $m_0$. These properties give consistency of all unweighted traces without providing cancellation information for the second moment. The pole divisor of (1) is fixed and nonempty. Proving that its weighted second moment in (2) is nonzero across infinitely many study primes remains open.


## Identification with the complete old Robert marking

Here the even part of $H$ is precisely a pullback of the logarithmic derivative of the old fixed Robert unit for $d=219$. This identifies the source of the new auxiliary-torsion moment without constructing it by interpolation. Write $\lambda_0=(1+i)^3$, $\delta=4/\bar\lambda_0=-1+i$, $T_0=(0,0)$, and $v=y/x$. The previously normalized unit $R=R_{219}$ and its derivative $f=\partial\log R$ for $\partial$ dual to $\omega=dx/(2y)$ use
$$
 P_b=[\Omega(1+\bar\lambda_0 b)/(d\bar\lambda_0)],\qquad
 \gamma_b=\left(\frac{N(1+\bar\lambda_0 b)}d\right),\qquad
 f(Z)=2\sum_b\gamma_b\,v(Z+P_b).
$$
Terms with zero Jacobi weight are omitted. Here $R(O)=1$ and $R(-P)=R(P)^{-1}$. See [the fixed unit and literal norm identities (2)--(7)](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md) and [the full derivative and marking](../../Astra-ShaPair-053b0974-20261205/results/R8-original-single-first-division-unit.md).

Multiplication by $\delta$ carries $C_c$ to $[\Omega c/(d\bar\lambda_0)]$; reduction of the numerators from $4d$ to $d\bar\lambda_0$ maps $\mathcal A$ onto the retained old orbit with precisely two lifts of each point. Indeed the two numerators at the dyadic component are the lifts of the single residue $1\bmod\bar\lambda_0$; $\bar\lambda_0$ and $\lambda_0$ generate the same ideal. The two odd components are unchanged. Quadratic reciprocity gives $\kappa(n)=(n/d)$ for the odd positive $n$ here, since $-219$ is the fundamental discriminant. Thus both lifts have the original weight $\gamma_b$. Set $L(Z)=\sum_b\gamma_b Z^*(Z+P_b)$, writing $Z^*$ for the completed zeta called $Z$ above. Its isogeny distribution used in (5) gives
$$
                      H(P)=\delta L([\delta]P).                       \tag{6}
$$
Each $P_b$ has the same dyadic component $D$, with annihilator $(1+i)^3$; the point $2D$ is the unique nonzero point of $E_1[1+i]$, namely $T_0$. The map $P_b\mapsto T_0-P_b$ fixes $D$ and negates every odd component. It therefore permutes the full old orbit and preserves $\gamma_b$. Oddness gives $L(Z+T_0)=-L(-Z)$. The addition law and $Z^*(T_0)=0$ give $v(Z)=Z^*(Z+T_0)-Z^*(Z)$. Consequently
$$
   f(Z)=-2\big(L(Z)+L(-Z)\big),\qquad
   \frac{H(P)+H(-P)}2=-\frac{\delta}{4}f([\delta]P).                   \tag{7}
$$
The angular weight on $u$ in (4) is invariant under $u\mapsto -u$ and under $u\mapsto\delta u$, because $\delta/\bar\delta=-i$ has order four and $p$ is odd. Both maps permute the full set of units modulo $Q$. We have the exact identities
$$
  \boxed{\frac{4dQ}{\Omega}L(g\otimes\kappa,1)
          =-\frac{\delta}{4}
              \sum_{u\in(O/Q)^\times}\zeta_p^{-d_Q(u)}\,
                              (\partial\log R_{219})(P_u),}             \tag{8}
$$
$$
 \boxed{\operatorname{ind}_Q(\mathcal B_Q)\ne0
       \quad\Longleftrightarrow\quad
       \sum_{u\in(O/Q)^\times} d_Q(u)^2
                         \overline{\partial\log R_{219}}(P_u)\ne0.}    \tag{9}
$$
In particular the ordinary scalar in the divided second coefficient of (8) on the right is $-\delta/8$. The earlier study-prime first-division moment concerns a different set of evaluation points and weights.

For completeness the full unsymmetrized $H$ is also the logarithmic derivative of an elliptic function. Let $D_H=\sum_c w_c[-C_c]$. Its group sum is zero in $E_1[m_0]$: project to any one primary component modulo $4$, $3$, or either prime over $73$. In that component the independent sum of the norm character at another odd rational prime is zero (use $73$ for the component at $3$, and $3$ at $73$). The degree is zero for the same reason. The Abel criterion on the elliptic curve gives $\operatorname{div}(U)=D_H$ over $\bar{\mathbf Q}$. Normalize $U(O)=1$. The differentials $H\omega$ and $d\log U$ have equal residues and simple poles, so their difference is a scalar times $\omega$. For a primary $\alpha$ prime to $m_0$, let $\phi=[\alpha]$. The divisor pushforward is $\phi_*D_H=\kappa(N\alpha)D_H$. The norm of $U$ therefore equals a constant times $U^{\kappa(N\alpha)}$, proving $\phi_*d\log U=\kappa(N\alpha)d\log U$. From (5),
$$
  \phi^*\phi_*(H\omega)
       =\sum_{D\in\ker\phi}\tau_D^*(H\omega)
       =\alpha\kappa(N\alpha)H(\phi P)\omega
       =\kappa(N\alpha)\phi^*(H\omega).
$$
Pullback is injective and $\phi_*\omega=(N\alpha/\alpha)\omega=\bar\alpha\omega$. Taking for instance $\alpha=5$ distinguishes the two eigenvalues and proves $H\omega=d\log U$, with no residual holomorphic differential. Only its even part in (7) enters (8).

One can also index (9) by the cyclic subgroups of $E_1[Q]$ different from its two CM eigenspaces. Write $D_t$ for the line through $(t,1)$ in the split labeling, $t\in\mathbf F_Q^\times$. For $\pi_t:E_1\to E_1/D_t$, use the uniquely normalized quotient differential $\pi_t^*\omega_t=\omega$. Set $R_t=\operatorname{Norm}_{\pi_t}R$. The coefficient attached to $t$ in (8) is exactly
$$
                    (\partial_{\omega_t}\log R_t)(O)
                       =\sum_{P\in D_t} f(P)
                       =\sum_{P\in D_t\setminus 0} f(P).
$$
Here $f(O)=0$ by the old marking or (7). This is an identity at the marked origin for each individual line, with no factor $Q$ by the differential normalization. The character weight is $\operatorname{ind}_Q(t)^2$ in (9). Finis, [Theorem 1.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p02.pdf), fixes a split conductor prime and varies in its tower of powers, with residue characteristic different from that conductor prime. In the present problem the order-$p$ character belongs to the tame quotient at level one for the varying $Q$ and reduces to $1$ in the residue characteristic $p$. Even using all tame characters of order $p$ at one $Q$ supplies just scalar multiples of the same divided quadratic moment. Cross-$Q$ nonvanishing of (9) remains the open step.
