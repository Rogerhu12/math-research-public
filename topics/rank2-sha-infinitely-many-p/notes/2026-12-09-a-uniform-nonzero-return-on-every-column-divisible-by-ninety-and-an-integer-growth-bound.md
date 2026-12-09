# A uniform nonzero return on every column divisible by ninety and an integer growth bound

Let $H_{K,a}$ be the fixed rational binomial matrix of [the original spherical section](2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md). The single verified prime $89$ gives an integer $K_0$ such that
$$
                   H_{K,90b}\ne0\qquad(K\ge K_0,\ b\ge1).           \tag{1}
$$
The same $K_0$ works for both [integer normalizations](2026-12-09-simultaneous-integer-normalizations-of-the-original-angular-values-and-their-binomial-returns.md) and their variant divisible by the index below. For each integer normalization in this assertion the chosen set of primes must include $89$. Its CRT height budget therefore retains the $89$ term even when other small primes are omitted. In particular the same-depth Pascal determinants on any distinct columns divisible by $90$ are nonzero once $K\ge K_0$.

## The characteristic-zero calibration at 89

The actual finite calculation gives $\Sha(E_{225}/\mathbf Q)[89^\infty]=0$; see [the two conductor-90 traces and the original noncentral bound](2026-12-09-two-original-conductor-ninety-traces-at-eighty-nine-and-the-vanishing-usual-primary-group.md). To apply this precise prime, we check the comparisons in characteristic zero.

The signed complex in [the supersingular mixed-regulator proof, (S1)–(S3)](2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md) applies to inert $p>5$ with the one-dimensional CM coefficients. The $-3$ twist is rationally 3-isogenous to the curve, so the finite-primary input gives the two-dimensional usual fiber over $K_{89}$. Its strict Mordell–Weil line has perfect cross-height with the complementary quotient, by the local mixed-height theorem there. The first signed Bockstein is nondegenerate. The elementary divisor argument gives $\operatorname{ord}_0\mathscr L_{225}=2$. For the physical rank-zero reference $\mathscr L_{5625}(0)\ne0$ by its nonzero central specialization. Only this characteristic-zero assertion about the latter value is needed.

On $E_1$ take the real degree-360 sections $C(2z),s_R=a_{5625}(2z)$ in the spherical comparison and $B(2z)$ in the fixed rational matrix. The integral coordinates $D_C,D_B$ for the first and third use the common rigidified symmetric line. The formal argument for these coordinates at $89$ uses good reduction, $89\nmid2\cdot360$, and the primitive half-Weil stabilizer on a nonzero point of $E_1[89]$. More explicitly $s=t^{90}$ has valuation $1/88$ at this point and the stabilizer multiplier for a primitive norm-one generator is a primitive $89$th root by the nonzero norm and the polarization degree $360$. Thus the coefficient of $s$ in the multiplier minus one is a unit, and the successive $(T-1)$ powers give the integral cyclic frame exactly as in [the finite-flat spectrum, (1) and (4)](2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md). The formal unit frame for $B(2z)$ has center one. In the Taylor comparison the angular Gaussian unit is also nonzero, by $89\nmid360\binom{44}{29}$ and the equal-degree Newton formula. Hence $D_B(0)=90$ is a unit. The physical $s_R$ can be treated over the fraction field of the coefficients. Indeed it is a fixed algebraic section in the same line; after a constant scaling it is integral at the smooth origin, and its original rigidified center is one. Its tame-sum coordinate satisfies $D_R(0)=90$.

The all-character proof of [the original wild toric square, (5)–(9)](2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md) now gives, after clearing the two reference factors,
$$
           \mathscr L_{225}\,D_R^2
                = c\,U(Y)\,\mathscr L_{5625}\,D_C^2,                 \tag{2}
$$
up to the same Artin inversion. Here $c$ is a fixed nonzero scalar and $U\in\mathcal O[[Y]]^\times$. To see why the finite exclusions for a *unit* period comparison introduce no further exclusion in (2), the support at $2,3,5$ and its old vectors are unchanged at $89$, the primitive Euler factor at the ramified character of conductor $89^{2m}$ is one, and the local sextic identification uses a cube root of $5$ in $\mathbf Q_{89}$ since $(3,88)=1$. Thus the signed local generators and their Coates–Wiles evaluations agree under transport up to a single Iwasawa unit. The fixed old Gram factors and relative Betti scales occur in $c$ with their actual nonzero values. The rank-one functional on the selected norm orbit contributes the *same* nonzero multiplier in the two theta sections. It cancels after cross multiplication. Character evaluations where the reference vanishes can be omitted: a nonzero bounded-fraction series has only finitely many such zeros. The bounded-fraction identity follows from the other infinitely many primitive evaluations by Weierstrass preparation after clearing a fixed scalar. The fixed split-seven cutoff used in returning to the original line has nonzero augmentation $1-\beta_7$ since $|\beta_7|_\infty=7^{-1/2}$. This verifies the use of the actual spherical return even if one keeps nonunit scalar normalizations at this prime.

It follows from (2) that $D_C$ has characteristic-zero order one. The actual rational quotient $F_{89}=D_C/D_B$ has
$$
                       c_{89}=v_{89}F'_{89}(0)<\infty .
$$
It is integral, but the argument does not set $c_{89}=0$.

For $b>0$ write $t=v_{89}(b)$. The main term in the binomial return has valuation $1+t+c_{89}$, and the error has valuation at least $E_{89}(K,b)$. Legendre's digit-sum formula with $v_p(j!)\le(j-1)/(p-1)$ for $j\ge1$ gives
$$
 E_p(K,b)\ge (K+1)(1+t)-s_p(K)/(p-1)
             \ge K(1+t)+t-\lfloor\log_p K\rfloor .
$$
Here $s_p(K)$ is the base-$p$ digit sum and the second inequality uses at most $1+\lfloor\log_p K\rfloor$ digits. Choose $K_0$ so $K-\lfloor\log_{89} K\rfloor>1+c_{89}$ for all $K\ge K_0$. This works for every $b$ simultaneously, and yields the sharper equality $v_{89}H_{K,90b}=1+t+c_{89}$. The two integral corrections have the same first derivative, so their returns obey exactly the same equality.

## Removing the remaining integer-index denominators

The least-representative constructions of the integer-normalization proof can be made divisible by the index globally. For its additive correction replace $W_n$ by $nT_n$, where $T_n$ is a positive integer. For $p+1\mid n$ put $i=n/(p+1)$. Its congruence (4) for $T_n$ has modulus $p^{e_{p,i}-v_p(i)}$: the whole right side before division by $n$ has valuation at least $v_p(i)$ since $R_n=F_p(g^{ri}-1)$ and $v_p(z_i)=1+v_p(i)$. The new Newton coefficient is integral by the same calculation after multiplying back by $n$. Thus $W_n=nT_n$ retains the exact derivative at every indicated prime and increases the earlier upper bound for $\log W_n$ by at most $\log n$. For its multiplicative version take
$$
 A'_n=\prod_{p\in\mathcal P(n)}p^{v_p(R_n)-v_p(n)}
$$
at nonzero $R_n$, and put $V_n=n A'_n c_n$. In its congruence (1) replace $A_n/R_n$ by $nA'_n/R_n$, a unit at each indicated prime. Zeros are treated by the original zero rule. The new $V_n$ keeps the complete local ideal and exact derivative, and $V_n/n$ is an integer as well.

Write $J_n=nT_n$ for either of these versions. Define the actual integer
$$
 B_{K,a}=\frac{H^J_{K,a}}a=
          \sum_{i=1}^K (-1)^{i-1}\binom Ki T_{ai}.
$$
Let $a$ be any positive multiple of $90$ and let $\mathcal Q$ be any set of retained inert primes $p$ such that $p+1\mid a$ and $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is infinite. Then
$$
     \limsup_{i\to\infty}|T_{ai}|^{1/i}
              \ \ge\ \prod_{p\in\mathcal Q}p^{1+v_p(a/(p+1))}-1 .    \tag{3}
$$
Indeed $B_{K,a}$ is nonzero for all $K\ge K_0$ by (1). At each $p\in\mathcal Q$ its valuation is bounded below by $E_p(K,a/(p+1))-v_p(a)$. The quotient of this last bound by $K$ has limit $1+v_p(a/(p+1))$, by the defining minimum and Legendre's formula, using $j=K+1$ for the upper estimate. Consequently $\liminf_K |B_{K,a}|^{1/K}$ is at least the product in (3). If $\rho$ is the limsup on the left of (3) and is finite, then for any positive $q>\rho$ one has $|T_{ai}|\le C_q q^i$. The binomial theorem bounds $\limsup_K |B_{K,a}|^{1/K}$ by $1+q$. Letting $q$ decrease to $\rho$ gives the result. There is a stronger unconditional lower bound for the same limsup. Put $W_i^*=J_{ai}$ for $i\ge0$ with $W_0^*=0$. For every native prime $p$ the binomial forward difference at zero satisfies
$
 \Delta^K W_0^*=\sum_{i=0}^K(-1)^{K-i}\binom Ki W_i^*
       \in p^{K(1+v_p(a/(p+1)))}\mathbf Z_p .
$
Indeed expand the bounded coordinate of $J$ in powers of $Y$. Each individual monomial evaluated at $Y=g^{ai}-1$ is a finite integer linear combination of $g^{aij}$ for $j\ge0$. Its $K$-th difference has factors $(g^{aj}-1)^K$, giving the asserted bound. Truncation in $Y$ converges at every one of the finitely many sample points. The differences are nonzero at arbitrarily large orders. Otherwise binomial inversion makes $W_i^*$ a polynomial in $i$. In the weight coordinate this would make the nonconstant bounded Iwasawa series a polynomial in $\log(1+Y)$, contradicting the Gauss-norm argument in the fixed-matrix source. Applying the same Archimedean binomial bound on this infinite subsequence and noting $W_i^*=aiT_{ai}$ proves
$
 \limsup_i |T_{ai}|^{1/i}\ge
       \prod_{\substack{p\ \mathrm{retained\ inert}\\p+1\mid a}}
                             p^{1+v_p(a/(p+1))}-1.                    \tag{4}
$
The unweighted differences in (4) give the growth obstruction already without any assumption on the usual primary group. The arithmetic that distinguishes the original derivative is the valuation of the *divided*, signed binomial sums $B_{K,a}$ themselves for all sufficiently large $K$. The Archimedean growth rate by itself does not make that distinction.
