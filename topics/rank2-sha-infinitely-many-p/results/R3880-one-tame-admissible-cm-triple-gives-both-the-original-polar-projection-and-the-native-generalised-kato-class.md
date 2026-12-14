# R3880 — One tame-admissible CM triple gives both the original polar projection and the native generalised Kato class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-tame-admissible-cm-triple-gives-both-the-original-polar-projection-and-the-native-generalised-kato-class.md)。以下保留全部证明正文。

# One tame-admissible CM triple gives both the original polar projection and the native generalised Kato class

Write $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$, $\delta=\sqrt{-3}$, and $E_D:y^2=x^3+D$. Use $E=E_{225}$, with CM character $\psi=\psi_{225}$. For a positive rational $r$, write $\xi_r$ for $\psi_{225r^2}/\psi$. Rational cubes give isomorphic models. In a single choice of CM type this is the cubic Kummer character of $r$ or its inverse, with the same convention for every $r$. In particular $\xi_{rs}=\xi_r\xi_s$ and $\xi_r^c=\xi_r^{-1}$.

Choose the two directions $10,9$ and set
$$
 A=E_{22500},\qquad B=E_{25},\qquad C=E_{2500}.
$$
Their CM characters are $\psi\xi_{10},\psi\xi_9,\psi\xi_{90}$, respectively. Indeed their cubic parameters are represented by $150,135,1350$, with $135/5=1350/50=27$. Each of the three has strictly positive central value. The exact interval certificates are the rows $24300{\rm w}1$, $2700{\rm u}1$ and $2700{\rm t}1$ of the [fixed 54-curve table](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). The same table gives $E$ sign $+1$, rank exactly two and points $P=(-6,3)$ and $Q=(6,21)$ independent over $\mathbf Q$. The analytic-rank-zero theorem and positive rational rank give $L(E,1)=0$. The sign therefore gives positive even analytic order without requiring the order to be exactly two. The [fixed cubic-character calculation](../notes/2026-12-10-twenty-seven-rational-cubic-twist-rows-for-the-original-derivative-with-its-physical-reference.md) gives the character convention.

**The two conclusions.** The functions for $A,B$ on the actual old orbit $E[90]$ satisfy
$$
 \Pi_{\chi,1}\big(G_A^{[90]}G_B^{[90]}\big)
       =c_0\,G_C^{[30]}(0)\,G_{225}^{[90]},
 \qquad c_0\in\overline{\mathbf Q}^{\,\times}.                       \tag{1}
$$
Here and below the common algebraic differential is fixed; the coefficient $c_0$ only uses finite character sums. The same triple of nonzero central values supplies the three auxiliary factors of a single fixed weight-$(2,1,1)$ triple satisfying Castella's tame-level condition. Its residual distinction set has density $2/9$ among rational primes. At each of these primes of good ordinary reduction its full rational balanced diagonal specialization is supported in the $E$ summand, and its value there is nonzero exactly when the entire usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite.

## The old marked product

Set $U=(\mathcal O/90)^\times$ and $T_t=t/90$ on the common lattice. Let $Z$ be the completed Weierstrass zeta function of residue one, and $G_\eta^{[90]}(z)=\sum_{t\in U}\eta(t)Z(z-T_t)$. Use the residue weights $\eta_A,\eta_B,\rho,\chi$, respectively, given by the conjugates of the finite characters of $A,B,C,E$. Then $\rho=\eta_A\eta_B\chi^{-1}$. Their conductor ideals are $(90),(30),(30),(90)$, respectively. Indeed $N(E_D)=3N(\mathfrak f_D)$, the moduli above $2,5$ have exponents at most one here, and these inert primes and the ramified prime $\delta$ are the only conductor primes. The certified conductors determine the four exponents at $\delta$ as $4,2,2,4$. The product uses the actual pull-up for $B$. All lifts from modulus $30$ to $90$ of a unit remain units, and the three-isogeny zeta distribution gives $G_B^{[90]}(0)=3G_B^{[30]}(0)$.

Take the simple-pole isogeny trace projector of [the fixed polar product calculation](../notes/2026-12-14-two-rank-zero-cm-functions-project-exactly-to-the-original-rank-two-source-with-a-nonzero-jacobi-factor-and-a-quadratic-height-trace-determinant.md). It first projects off constants and double poles, then averages multiplication of old labels to obtain the $\chi$-line. Its scalar is the sum, divided by $|U|$, of the contributions of $\eta=\eta_A,\eta_B$. At the argument $y/90$ of $Z$ the finite coefficient in the contribution of $\eta$ is
$$
 b_\eta(y)=\sum_{t\in U}\rho(t)\eta(1-y/t).                          \tag{2}
$$
Extend multiplicative characters by zero off the units and assign zero to the constant Laurent term of $Z$ at zero. Formula (2) follows by writing the difference of the two old labels as $t(1-x)$ in the simple-pole coefficient. It factors over the three prime-power rings. Scaling $y$ by a unit $w$ multiplies it by $\rho(w)$.

At each of $2,5$, the value at zero of the local factor is zero by primitivity of $\rho$. At every nonzero argument it is a nonzero scalar times $\rho(y)$. The scalar is the finite-field Jacobi sum of $\rho^{-1}$ and $\eta$, nonzero also when their product is trivial.

At $\delta$ put $R=\mathcal O/(\delta^4)$. For $y=\delta^s$ with $0\le s<4$, the local factor is
$$
 \sum_{u\in R^\times}\rho^{-1}(u)\eta(1-\delta^s u).                \tag{3}
$$
For $\eta_B$ this is zero for every $s$. For $s=0$ both characters descend to length two, where $\eta_B=\rho$ since their ratio is a cubic character of $10$ and $10\in1+9\mathbf Z_3$ is a cube in $\mathbf Q_3$. The inverse-character Jacobi sum at length two vanishes: the substitution $v=(1-u)/u$ reduces it to summing a primitive character over units $v$ with $v+1$ a unit, a union of residue classes modulo $\delta$. For $s\ge1$, the second factor depends only on $u\bmod\delta$, whereas $\rho$ has conductor two.

For $\eta_A$, when $s=0$ lift $u$ through its classes modulo $\delta^3$. On each admissible class the second factor runs through a nontrivial character of $1+\delta^3R$, while the first is constant. For $s=1$ use the lifts of $u$ modulo $\delta^2$ to the same effect. For $s\ge3$ the second factor depends at most on $u\bmod\delta$ and again $\rho$ kills the sum. When $s=2$, the function $u\mapsto\eta_A(1-\delta^2u)$ is a primitive additive character of $\mathcal O/(\delta^2)$: the square of $\delta^2R$ vanishes and $\eta_A$ is nontrivial on $1+\delta^3R$. Thus (3) is a positive integer times the Gauss sum of two primitive characters, one multiplicative and one additive. This is nonzero by additive Fourier inversion and character orthogonality. Both halves at $y=0$ vanish by the nontriviality of $\rho$.

Consequently exactly the arguments $y=3z$ for $z\in(\mathcal O/30)^\times$ survive. They form one unit orbit, with coefficients $b_{\eta_A}(3)\rho(z)$ and $b_{\eta_A}(3)\ne0$. This proves (1), with $c_0=b_{\eta_A}(3)/|U|$ in the chosen normalization. The weight-one Eisenstein--Kronecker special value for $C$, recalled in the fixed polar product calculation, gives $G_C^{[30]}(0)\ne0$ by its certified central value.

## One fixed classical tensor with the required tame levels

Put $a=\xi_{10}$, $b=\xi_9$, and take
$$
 \lambda_1=a^{-1},\qquad \lambda_2=b^{-1},\qquad
 \lambda_0=\psi/(ab)=\psi_{1296}.
$$
For the last equality the cubic parameter $15/90=1/6$ is equivalent to $36$. The three modular forms are the weight-two CM form of $E_{1296}$ and the weight-one Artin theta series of the two cubic characters. Each finite character is anticyclotomic and trivial on rational ideles, so the weight-one nebentypes are both $\chi_K$, while the weight-two nebentype is trivial. The finite inductions are irreducible since each cubic character is different from its conjugate.

The three levels are $243,300,243$. The first is certified in the table. The weight-one inductions are the standard representations of the splitting fields of $X^3-10,X^3-3$, since $\mathbf Q(\sqrt[3]9)=\mathbf Q(\sqrt[3]3)$. Their Artin conductors are the absolute cubic-field discriminants by the permutation representation and the conductor-discriminant formula. At $2,5$ the cubic field for $10$ is tamely totally ramified of degree three, giving exponents two. At $3$, since $10$ is a local cube, its completion as an algebra is $\mathbf Q_3\times K_\delta$ with discriminant exponent one. For $3$ itself the Eisenstein polynomial $X^3-3$ gives a local integral uniformizer and derivative $3X^2$, hence discriminant exponent five. The polynomial discriminants exclude other primes. Therefore $\gcd(243,300,243)=3$, so no prime square divides the triple gcd. This verifies condition (T) of [Castella, Theorems A and B, (1.2), (1.5), Proposition 4.3.2, and Definition 6.1.2](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf). The author lists the paper as accepted in the *American Journal of Mathematics*.

For comparison, the polar triple with directions $5,12$ has weight-two factor $E_4$ of level $108$. Both Artin factors ramify over $\delta$. The parameter $12$ has $\delta$-valuation two and $5$ gives a ramified cubic extension there as witnessed by the Eisenstein polynomial $(X-1)^3-5$ over $\mathbf Q_3$, with constant $-6$. A ramified cubic extension of $\mathbf Q_3$ remains ramified after the ramified quadratic base change. Hence both induced levels are divisible by $3^2$ and (T) fails at $3$ for that triple. Its polar identity remains available.

With $c$ denoting complex conjugation, the four CM character products in the order of Castella's (1.2), before taking the contragredient convention, are
$$
 \lambda_0\lambda_1\lambda_2=\psi_C,\quad
 \lambda_0\lambda_1^c\lambda_2^c=\psi,\quad
 \lambda_0\lambda_1\lambda_2^c=\psi_A,\quad
 \lambda_0\lambda_1^c\lambda_2=\psi_B.
$$
This proves (1.5) using the three certified central values; all four signs are $+1$. The quadratic field has class number one. A split $p>5$ is ordinary for the weight-two form and separates its two crystalline roots modulo $p$. The two Artin refinements have distinct residual roots exactly when $a(\mathfrak p),b(\mathfrak p)$ are both nontrivial, since they are inverse cubic roots and $p\ne3$. The valuations at primes above $2,3$ prove independence of $10,9$ in $K^\times/K^{\times3}$. Thus their marked Kummer group over $K$ has order nine. Four elements have both coordinates nonzero, and the set is stable under inversion. Chebotarev in the degree-eighteen extension over $\mathbf Q$ gives density $4/18=2/9$. This is a density of admissibility; the central specialization may vanish at an admissible prime.

## The exact target of the class comparison

On each admissible prime the fixed classical Galois tensor is the sum of the four elliptic representations displayed above. This decomposition can also be obtained on CM lattices by taking the two cosets in each induced module: the three two-element sets give four pairs of simultaneous conjugate labels. Proposition 4.3.2 puts the second summand of the balanced class in the reversed local condition and the other three in the usual $(\varnothing,0)$ conditions. Specialization preserves these restrictions. At the classical weight the latter are the ordinary conditions on the indicated CM eigenspace: over $\mathbf Q_p$ the connected line has full local $H^1$ and the unramified line has zero finite subgroup. Indeed the unit root differs from $1$ by the complex Weil bound on a Frobenius root, so rational local invariants and their dual invariants vanish. At every other finite prime the rational unramified condition agrees with the usual one. The rank-zero central-value theorem gives zero rational Selmer groups on $A,B,C$. Their three specialized components consequently vanish. By Castella's Lemma 6.1.3 the remaining component is his $\kappa_p$ in the usual Selmer group for $E$ and has zero localization. The full specialization is nonzero precisely when this component is nonzero. This argument uses the specialization of the given class, and requires no surjectivity of specialization on Selmer groups.

A nontorsion rational point has nonzero $p$-adic elliptic logarithm because the kernel of the logarithm on $E(\mathbf Q_p)$ is torsion. Therefore Castella's Theorem B gives
$$
 \kappa_p\ne0
 \quad\Longleftrightarrow\quad \dim_{\mathbf Q_p}\operatorname{Sel}(\mathbf Q,V_pE)=2
 \quad\Longleftrightarrow\quad \#\Sha(E/\mathbf Q)[p^\infty]<\infty . \tag{4}
$$
The second equivalence uses the usual Kummer exact sequence, the proved rational rank two and the cofinite generation of the usual primary group. For the two fixed rational points define the genuine strict class
$$
 R_p=\log_p(P)\operatorname{Kum}_p(Q)
           -\log_p(Q)\operatorname{Kum}_p(P).
$$
Global Kummer injectivity and the two independent points give $R_p\ne0$ at every such $p$. The localization vanishes in the one-dimensional local logarithm space. When (4) holds this vector spans the strict line by rank and localization; when (4) fails the canonical class is zero. In particular $\kappa_p=s_p R_p$ for a unique $s_p\in\mathbf Q_p$ once a scalar convention for the canonical class is chosen (or in the chosen coefficient field after scalar extension). Its nonvanishing, unlike the nonvanishing of $R_p$ and the fixed coefficient in (1), is the remaining comparison. We have obtained (1) and (4) with the same three physical companion characters and genuine central factors. Identifying the scalar of the old polar trace with the arithmetic specialization scalar would require a comparison of the diagonal-cycle class with the two-point strict regulator. No such comparison is used here.
