# R16. Global integral operators for the original two-weight determinant

**已证明（中间结果）。主目标尚未证明。**

Use the enhanced tame modular curve, the two genuine toric weight-two vectors $f_d$, the Ramanujan derivation $R$, and the marked point $x_0$ of [R40, (1)–(4)](https://github.com/Rogerhu12/math-research-public/blob/21d69d28c51c81408263c5bcf7d4f95a2afb00d2/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-94578025-20261204/results/R40-the-original-divided-ramanujan-value-and-exact-hecke-propagation.md). Work at sufficiently large good $p\equiv3\bmod4$ and put $M=p+1$, $A=E_{p-1}$, $a=RA$ and $B=A^2$. Integral means integral on the smooth enhanced model with the discriminant invertible. All tame vectors and both marked scalings are the actual ones. The formula below also applies in their standard Tate charts.

Let $N$ be the derivative of the change $\eta\mapsto\eta+b\omega$ and $H$ the weight derivation, so $H v=k v$ for a weight-$k$ function. On the integral algebra of functions put
$$
 \Xi=B R+A a H-a^2N,\qquad \delta=(R^p-\Xi)/p,\qquad
 c_j=\binom pj/p\quad(1\le j<p).
$$
For either of the two original $f=f_d$ define
$$
 \begin{split}
 J_f={}&\sum_{j=3}^{p-1}c_j\,\frac{R^jB}{p}\,R^{p+2-j}f\\
 &+4\sum_{j=2}^{p-1}c_j\,\frac{R^j(Aa)}{p}\,R^{p+1-j}f
 +2\sum_{j=1}^{p-1}c_j\,\frac{R^j(a^2)}{p}\,R^{p-j}f,\\
 \mathcal K_f={}&\delta^2(Rf)+J_f .
 \end{split}                                                       \tag{1}
$$
The operator $\delta$ is a $\mathbf Z_p$-linear integer-valued differential operator of order at most $p$. Its product formula is given below. Then both $\delta f$ and $\mathcal K_f$ are globally integral functions. Set $a_0=a(x_0)$. At the genuine input one has the exact characteristic-zero identities
$$
 \begin{split}
 \delta f(x_0)&=R^pf(x_0)/p,\\
 \frac{R^{2p+1}f(x_0)}{p^2}
  &=\mathcal K_f(x_0)
       +2(p+1)(p+2)a_0^2\,\frac{R^pf(x_0)}{p^2}. 
 \end{split}                                                       \tag{2}
$$
With $f_{d,m}=[X^m]J_d$ in the common source parameter and $W_p=f_{137,2M}f_{219,M}-f_{219,2M}f_{137,M}$ of R28, this gives
$$
 \det
 \begin{pmatrix}
 \mathcal K_{f_{137}}&\delta f_{137}\\
 \mathcal K_{f_{219}}&\delta f_{219}
 \end{pmatrix}\!(x_0)
 =\frac{(2M)!\,M!}{p^3\kappa^{3M}}\,W_p.                          \tag{3}
$$
The prefactor is a $p$-unit. The determinant has exactly the original valuation through every depth, in particular through the bound $v_p(W_p)\le3$ sufficient for the usual-primary conclusion at $p$.

## The global divided operator

The reduction of $R^p$ is a derivation, by the binomial rule in characteristic $p$. We prove it agrees with $\Xi$. For a classical modular function $v$ of weight $k$ independent of the complement, the exact splitting law R40 (3) shows that $R^p v$ is independent of the complement modulo $p$. The intermediate binomials are multiples of $p$, and the coefficient $(k)_p$ of the last term is a product of $p$ consecutive integers. Also $a\mapsto a-(p-1)bA\equiv a+bA$. Thus $B Rv+kAa v$ is independent of the complement modulo $p$. The two reductions have the same weight $2p+k$. On the standard Tate solution their expansions agree, since $A\equiv1$, $a\equiv0$, and $(q\,d/dq)^p=q\,d/dq$. The classical modular $q$-expansion principle gives equality.

A complementary coordinate is $E=(R\log\Delta)/12$, where $R\log\Delta$ means $(R\Delta)/\Delta$. It has weight two, satisfies $N E=-1$, and on a standard Tate leaf it equals $E_2/12$. If $u$ is the Ramanujan leaf parameter and the complement is shifted by $b\omega$, its value along the new leaf is
$$
 E_b(u)=(1+bu)^{-2}E\big(u/(1+bu)\big)-b/(1+bu).
$$
This follows by differentiating the logarithm of the weight-twelve splitting formula for $\Delta$. The $p$-th derivative of the first summand is independent of the shift modulo $p$ by the weight-two binomial calculation. The extra summand has $p$-th derivative divisible by $p!$. On the other hand
$$
 \Xi(E)=(AE+a)^2+A^2(RE-E^2).
$$
Both summands on the right are independent of the complement modulo $p$. For the second this also follows by differentiating the displayed shift once. The standard Tate evaluations of $R^pE$ and $\Xi(E)$ both reduce to $q\,dE/dq$. Their equality follows as before.

These calculations suffice for all regular functions. In characteristic different from 2 and 3 the level-one Hodge torsor is represented by the short Weierstrass coefficients with discriminant inverted, equivalently by $E_4,E_6,\Delta^{-1}$ with the discriminant relation. The complement is an affine-line coordinate, and $E\mapsto E-b$ trivializes it. Derivations agreeing on these generators agree on the level-one enhanced algebra. The good full-tame-level cover away from the cusps is finite étale, so two derivations agreeing downstairs also agree upstairs. This proves the integrality of $\delta$ on the local rings. The same calculation at cusps uses the logarithmic Tate derivation in the fixed width.

We also require $R^2A\in p$. Its change of complement is $-2p b RA+(p-1)p b^2 A$ by R40 (3); its reduction is a classical weight-$p+3$ section. Its standard Tate expansion $\theta^2 A$ vanishes modulo $p$. This proves the assertion by the $q$-expansion principle. In the first sum of (1) every term of $R^j(A^2)$ with $j\ge3$ contains a derivative $R^iA$ with $i\ge2$. The corresponding thresholds for $Aa$ and $a^2$ are 2 and 1. Hence every divided coefficient in (1) is integral. Each summand and $\delta^2(Rf)$ has weight $4p+4$, and $\delta f$ has weight $2p+2$.

## Evaluation of the two integral columns

On a classical weight-two form $N R^n f=-n(n+1)R^{n-1}f$, again by R40 (3). At the original point $A(x_0)=0$ exactly in characteristic zero. Thus $\Xi(x_0)=-a_0^2N$ as an evaluation of a vector field and the first formula in (2) follows. Write $V=R^pf(x_0)/p^2$, integral at the original points by R40 and the rank-two divisibility. Applying $R^p=\Xi+p\delta$ first to $R^{p+1}f$, and then to $Rf$, gives exactly
$$
 \frac{R^{2p+1}f(x_0)}{p^2}
   =(p+1)(p+2)a_0^2 V
      +(\delta^2 Rf)(x_0)+\delta(\Xi Rf)(x_0)/p .
$$
Now $\Xi Rf=B R^2 f+4Aa Rf+2a^2 f$, with every coefficient exact. Since $\Xi$ is a derivation even in characteristic zero, there is the exact identity
$$
 \delta(vw)=v\delta w+w\delta v+
            \sum_{j=1}^{p-1}c_j R^jv\,R^{p-j}w .
$$
Applying it to the three products shows precisely why the correction $J_f$ has the three thresholds in (1). At the original mark the actual fourth-order contact gives $f=Rf=R^2f=0$. Also $B=Aa=RB=0$, $R^2B=2a_0^2$ and $R(Aa)=a_0^2$. After subtracting $pJ_f(x_0)$ from $\delta(\Xi Rf)(x_0)$, the only terms left are
$$
 2a_0^2\,\delta f(x_0)
       +(2c_2+4)a_0^2\,R^pf(x_0).
$$
Here $c_1=1$ and $2c_2+4=p+3$. Dividing by $p$ gives $(2+p(p+3))a_0^2V$ in addition to $J_f(x_0)$. Combining the two coefficients of $V$ gives the second identity in (2). Finally $m!f_{d,m}=\kappa^m R^{m-1}f_d(x_0)$ follows from $dJ_d=f_d\,d(\kappa X)$ on the based horizontal leaf. Subtracting the same multiple of the first-weight column from both second-weight entries gives (3). The two factorials have valuations $2$ and $1$ respectively. This proves the unit claim.

This construction supplies a globally integral second-weight representative for the actual marked determinant. It gives no upper bound for the valuation of (3) as $p$ varies.

## The original individual digit as a special-fiber value

For either original weight-two vector $\Xi f=A^2Rf+2Aa f=R(A^2f)$. Thus $\delta f=RG$ on the entire enhanced space for the globally integral $G=(R^{p-1}f-A^2f)/p$ of R40 (2). At the actual mark put $V_d=\delta f_d(x_0)/p$. Then
$$
 \overline{\mathcal K_{f_d}(x_0)}=4\bar a_0^2\,\bar V_d,\qquad
 D_{p,d}=\frac{\bar\kappa^4}{4}\,\overline{\mathcal K_{f_d}(x_0)}.       \tag{4}
$$
In the second formula $D_{p,d}$ has the original signed normalization in R40 (4). Its scalar is the reduction of one fixed nonzero rational number for all the primes considered. In particular a nonzero reduction modulo $p$ at the original supersingular mark of this globally integral function suffices for finiteness of the corresponding original usual primary group at $p$.

Here is the normalization check. On the common $b=1$ source $E_t:y^2=x^3-x+t$ use $\omega_{\rm alg}=dx/(2y)$. The normalized $E_{p-1}$ reduces to the Hasse invariant: both weight-$p-1$ sections have Tate expansion one. In this short Weierstrass normalization its scalar on $\omega_{\rm alg}$ is
$$
 H_p(t)=[x^{p-1}](x^3-x+t)^{(p-1)/2}.
$$
Indeed writing $\omega_{\rm alg}=(x^3-x+t)^{(p-1)/2}dx/(2y^p)$ and applying Cartier picks out the displayed coefficient (with the Frobenius twist on the target differential). Its normalization agrees with [R41, (1)–(2)](https://github.com/Rogerhu12/math-research-public/blob/4f8ee8d95e8dfb3342b6442dba3b5d990c355406/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-94578025-20261204/results/R41-the-supersingular-hecke-correction-on-the-original-witt-lifts.md), and with the **unnormalized** Hasse polynomial whose derivative occurs in [R20, after (7)](https://github.com/Rogerhu12/math-research-public/blob/a4e4e66999d21d0674e979f0dbad5a11340d0708/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-94578025-20261204/results/R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md). Its formal normalization $H_p/H'_p(0)$ used in the horizontal Hasse column is a separate quantity. The signed central ratio satisfies $\bar\lambda=-H'_p(0)^2$ for the original polynomial. Since the original leaf Hodge vector equals $\omega_{\rm alg}$ at zero, $H_p(0)=0$ and $u=\kappa X$ with $X'(0)=1$, taking one leaf derivative gives $\bar a_0=\bar\kappa^{-1}H'_p(0)\ne0$. The Hodge scale has value one and its derivative multiplies the zero $H_p(0)$. The fixed $\kappa$ is rational because the two de Rham vectors at zero are the rational Hodge vector and its Gauss–Manin derivative with respect to the rational coordinate $t$ of this source. Their nonzero pairing is $\kappa$ in R40. Hence $\bar\kappa^M=\bar\kappa^2$.

Now $(2M)!/p^2\equiv4$ and $M!/p\equiv-1\bmod p$ by two Wilson blocks and one Wilson block, respectively. R24 gives $f_{d,2M}\equiv2\lambda f_{d,M}/p\bmod p$. Thus
$$
 \frac{R^{2p+1}f_d(x_0)}{p^2}
   \equiv-8\bar\lambda\bar\kappa^{-M}\bar V_d
   =8\bar a_0^2\bar V_d\pmod p .
$$
Subtract the correction in (2) to obtain the first formula of (4). For the second use R40 (4), $D_{p,d}=-\bar\lambda\bar\kappa^M\bar V_d$, and the Hasse identities just checked. If the original usual primary group for this row is infinite, $\mathcal K_{f_d}(x_0)$ and $V_d$ both belong to $pW$. R24's deeper congruence $f_{d,2M}/p\equiv4\lambda f_{d,M}/p^2$ similarly gives
$$
 \overline{\mathcal K_{f_d}(x_0)/p}
      =12\bar a_0^2\,\overline{V_d/p}.
$$
These comparisons preserve the CM mark, the finite test vectors, and the original usual local conditions. They leave open the existence of infinitely many primes where one of the two special-fiber values is nonzero.

## A classical cusp form at the same tame level

The original Gaussian mark can be evaluated on a fixed classical splitting. On the open modular curve with its Hodge torsor the function $E=(R\Delta)/(12\Delta)$ satisfies $E_{\eta+b\omega}=E_\eta-b$. Consequently $E=0$ gives an algebraic section of the complement torsor that is compatible with the weight action. In short Weierstrass coordinates $\eta=x\omega+z\omega$, this section is $z=0$. In fact, at $z=0$, the projection of $R$ to $(a_{\rm W},b_{\rm W})$ given in R41 (2) annihilates $4a_{\rm W}^{3}+27 b_{\rm W}^2$, so $R\Delta=0$. In particular $E(x_0)=0$ in the actual CM frame. Equivalently the discriminant on the marked leaf has zero linear term by the parity of the source family and of its Hodge scaling.

Restrict the genuine integral functions to this section:
$$
 k_{p,d}=\mathcal K_{f_d}|_{E=0}\in S_{4(p+1)}(K(N),W),\qquad
 b_{p,d}=(\delta f_d)|_{E=0}\in S_{2(p+1)}(K(N),W).                 \tag{5}
$$
Here $K(N)$ is the same sufficiently fine tame level carrying both original finite tensors; the notation $S$ includes the original determinant components. Weight equivariance and (1) give the indicated weights and integrality on the smooth open model.

To check the cusps, the shift from the standard Tate complement to $E=0$ is $b=E_2(Q^w)/12$ in a width-$w$ chart, an integral series for the primes under consideration. In characteristic zero every operator involved is linear in the input and its derivatives, with coefficients made from $A$ and its derivatives and with rational constant denominators. The weight and complement derivatives commute past the Ramanujan derivatives by the weight and splitting formulas; hence the resulting expression at a cusp is a sum of products each containing a derivative $R^j f_d$ for $j\ge0$. Its standard Tate expansion has zero constant term, as do all its finitely many lower derivatives after the indicated shift. The level-one factors have holomorphic expansions. This proves holomorphy and cuspidality over the fraction field. Integrality at the compactified cusps also follows directly by normality: all vertical codimension-one generic points meet the open smooth model, and the horizontal cusp divisors have no poles over the fraction field. Thus the restrictions extend over the normal good compactification. Their constant terms are already zero over the fraction field and remain zero integrally.

In particular
$$
             D_{p,d}=(\bar\kappa^4/4)\,\bar k_{p,d}(x_0).
$$
As another description, the value of $a=RA$ on the supersingular locus is independent of the complement (its shift is a multiple of $A$) and is nonzero there by R41 (2) and the simple Hasse zeros. Therefore $\bar k_{p,d}/\bar a^4$ is a weight-zero function on the finite supersingular locus with the actual tame markings. Switching to $E=0$ is a fixed algebraic choice of complement. An unramified isogeny need not preserve that complement, so (5) alone provides no Hecke eigenidentity for these new cusp forms.
## Registered comparison and scope

The exact determinant and its usual-primary implication are [#52 R28](../../Astra-ShaPair-94578025-20261204/results/R28-all-true-central-two-column-minors-and-bounded-cancellation.md), `e8fd78dfa270c68b10a3340138f45b57851714cb`. The first and deeper coefficient congruences are [#52 R24](../../Astra-ShaPair-94578025-20261204/results/R24-all-original-weights-and-the-next-secondary-digit.md), `6a00b4be7c699ccbdcfe62569e5edec0961b9b60`. The fixed-germ form is our [R14](R14-four-fixed-germs-for-the-original-two-weight-determinant.md), `8df5c52097567b4ae8993963f03f23c291e0099d`. These results are used with their same marked vectors and Kummer local conditions. No nonvanishing at the specified point for infinitely many study primes is inferred from the new integral representatives.
