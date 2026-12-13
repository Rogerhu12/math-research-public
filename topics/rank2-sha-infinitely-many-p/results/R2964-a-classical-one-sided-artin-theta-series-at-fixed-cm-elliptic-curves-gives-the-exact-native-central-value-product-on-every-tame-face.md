# R2964 — A classical one-sided Artin theta series at fixed CM elliptic curves gives the exact native central-value product on every tame face

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-classical-one-sided-artin-theta-series-at-fixed-cm-elliptic-curves-gives-the-exact-native-central-value-product-on-every-tame-face.md)。以下保留全部证明正文。

# A classical one-sided Artin theta series at fixed CM elliptic curves gives the exact native central-value product on every tame face

Keep $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $C:y^2=x^3+25$, the fixed arithmetic CM characters and the cubic anticyclotomic $\Omega$ satisfying $\psi_B\Omega=\psi_A$, $\psi_B\Omega^{-1}=\psi_C$. Write $\mu_B$ for the unitary character attached to $\psi_B$. There is a classical holomorphic weight-one realization of the fully isolated central value in R2944. Its Fourier expansion is an explicit integral partial ideal theta series. No varying definite Hecke eigenvector is needed to specify this form.

Let $\Sigma$ be a finite set of good rational primes split in $K$, with one marked prime $\mathfrak q$ over each $q$. Take odd $p>3$ away from the old data and $n_q=p^{b_q}\mid q-1$, $\Delta=\prod C_{n_q}$. Write $\eta$ for an anticyclotomic character of this quotient. If an ideal is prime to all marked $\mathfrak q$, write $[\mathfrak a]_+$ for its one-sided angular class. Namely choose a generator (the class number is one) and reduce it at the marked primes, homomorphically in the indicated quotients. The global units have order dividing six. Orient the angular characters so that their values on unramified ideals use the marked factor divided by the conjugate one. The group-ring modular form is
$$
 \mathscr G_\Sigma(Q)=
       \sum_{\substack{\mathfrak a\subset\mathcal O_K,\ \mathfrak a\ne0\\
                        (\mathfrak a,\prod_{q\in\Sigma}\mathfrak q)=1}}
                \Omega(\mathfrak a)[\mathfrak a]_+^2 Q^{N\mathfrak a}.
                                                                          \tag{1}
$$
Use zero for the finite character at ideals not prime to its conductor. Every Fourier coefficient lies in $\mathbf Z[\Omega][\Delta]$, and its first coefficient is one. Its specializations are classical weight-one dihedral forms, with one specified stabilization at every missing letter. A fixed old local test operation and evaluation on a finite list of fixed CM elliptic curves with horizontal $\mathfrak q$-level markings gives an integral array $P_\Sigma$, after excluding fixed denominators and allowing the algebraic CM marking field. With the finite algebraic CM period normalization and $P_\Sigma^*$ denoting the conjugate dual reading (conjugate coefficients and inverse angular labels), one has at every character
$$
 P_\Sigma(\eta)\,P_\Sigma^*(\eta)=
       c_0\,\mathcal L_C(1)\,\mathcal L_A(\eta^2)
           \prod_{\substack{q\in\Sigma\\ \eta\text{ unramified on }q\text{-units}}}
                              L_q(\psi_A\eta^2,1)^{-1}.                   \tag{2}
$$
Here $\mathcal L_A,\mathcal L_C$ use fixed CM periods, $\mathcal L_C(1)$ uses the trivial character, and $c_0$ is a fixed nonzero algebraic number independent of $p,\Sigma,\eta$. In particular there is no varying global adjoint factor, no factor $q-1$ or $|\Delta|$, and no correction at full-support letters. The individual horizontal markings and the field of the individual readings can vary with $\Sigma$. The CM elliptic curves before these extra markings and the old local tests are fixed. No distinct-root hypothesis at $q$ is required for (1)–(2).

## Exchanging the induction and the toric character

The two unitary characters $\mu_B\eta,\Omega\eta$ satisfy Chan's central compatibility: the product of their restrictions to the rational ideles is $\chi_K$. Exchanging the inducing and the toric character preserves the degree-four Rankin $L$-function by automorphic induction. The product of the two individual central factors is $L(\psi_A\eta^2,1)L(\psi_C,1)$ as in R2944. On the exchanged side the automorphic representation is the weight-one dihedral representation $\theta(\Omega\eta)$ and the toric character is $\mu_B\eta$. The quaternion algebra of local distinction on this side is globally split. Indeed $\Omega$ is the Kummer twist from the sixth root of $225/2025=1/9$, hence unramified away from $3$. The finite Artin theta representation at every old prime other than $3$ is unramified principal series, and at every marked prime the quadratic extension splits, so the representation is principal series there also. At infinity it has weight one and is not discrete series. None of these places permits a transfer to a division algebra. The global toric sign is positive, so parity of the distinguished algebra leaves no ramified place. This also works when an individual central value vanishes, using the local sign criterion and the global root number. In particular the original definite algebra is ramified just at $3,\infty$: the two local inner forms differ exactly where $-1$ is not a local norm from $K$. This holds at the real place and at $3$ (reduction of a unit norm modulo $3$ is a square there), and nowhere else.

For the exchange of inner forms and the explicit see-saw period identity see Charlotte Chan, *Period identities of CM forms on quaternion algebras*, Forum of Mathematics, Sigma 8 (2020), formula (1.4) and its main theorem. Here the numerical normalization of (2) will follow directly from the split Whittaker model and the bilinear Waldspurger formula, so it does not assume that a Schwartz test on one side is integrally primitive on the other. [Chan](https://doi.org/10.1017/fms.2020.21)

## One-sided twisting and the integral family

Let $\nu$ be the even Dirichlet character of conductor dividing $\prod q$ whose marked unit angular coordinates are those of $\eta$, with a consistent choice of ideal versus local Artin convention. It is trivial on $-1$. Writing $\lambda_\eta$ for the one-sided finite Hecke character with $\lambda_\eta(\mathfrak a)=\eta([\mathfrak a]_+)$, one has on ideals away from the conductor
$$
             \eta=\lambda_\eta/\lambda_\eta^c,\quad
             \nu\circ N=\lambda_\eta\lambda_\eta^c,\quad
             \theta(\Omega\eta)\otimes(\nu\circ\det)
                                  =\theta(\Omega\lambda_\eta^2).
$$
In the last expression the twist on $\mathrm{GL}_2$ is the character of the determinant. Its central character is $\chi_K\nu^2$. Move the inverse twist into the toric weight, which becomes $(\mu_B\eta)(\nu^{-1}\circ N)$. At each marked split place choose the diagonal coordinate in the quotient torus to be the marked component. On this coordinate the toric weight is unramified on units. The unramified inducing factor in the first slot is the conjugate (unmarked) ideal's factor. The other inducing factor carries the possibly ramified one-sided square. For a nontrivial local angle the squared character remains ramified. The standard normalized local newvector then transforms on Iwahori by its nebentypus at the lower diagonal entry. In the induction model with first inducing character unramified it is supported on the closed cell: the second inducing unit character acts on the lower diagonal there and on the upper diagonal on the other cell. Twisting back gives exactly the matching compact horizontal angular transformation. At a missing letter, (1) deletes only the marked ideal's Euler factor and hence gives the stabilization retaining the unmarked root in the $U_q$ eigenvalue.

Formula (1) follows coefficientwise from the elementary ideal expansion of the classical Hecke theta series. When specializing the finite character, deleting a newly unramified marked ideal corresponds to $1-\xi(\mathfrak q)V_q$ on its primitive series, where $\xi=\Omega\lambda_\eta^2$ and $V_q g(z)=g(qz)$. This verification includes missing letters when the other letters still twist the uniformizer value at $q$. In particular all specializations have Whittaker normalization $W(1)=1$. For each fixed group element its coefficient modular form is a characteristic-zero Fourier combination of the specializations on a common $\Gamma_1$ level. Its expansion at infinity is integral by (1) itself. The algebraic $Q$-expansion principle at good $p$ makes it integral on the modular curve; use a fixed fine old level and the connected modular curve over the field of the level data. Equivalently a section integral on the generic fiber with integral expansion at a smooth cusp has no vertical pole on its smooth geometrically integral special fiber, and the same argument applies after unramified coefficient extension.

At the fixed old places choose a test vector with nonzero local toric functional for the exchanged pair, and choose the holomorphic archimedean line with the matching oriented CM embedding. Such a product exists by the local toric distinction just established (at infinity one can exchange the two orientations). A finite algebraic combination of right translates of the normalized old newvector represents the old finite test, since these translates span its smooth representation. One can choose it over a fixed number field: the local algebraic realization spans after scalar extension and the nonvanishing local functional is linear. Apply the same operations to (1) after twisting, compensating each old translate by its determinant twist where necessary. These are fixed old correspondences and the compensation factors are group elements. At $2,3,5$ the anticyclotomic angles are locally trivial before the determinant twist. At good old refinements use the spherical vector. Outside fixed denominators these operations preserve integrality.

The compact angular transform of the form and the weighted torus cancel on the new split units, in the one-sided model as well as in the original horizontal model. The global toric integral is thus a sum over the same fixed old finite cosets, with one choice of new horizontal level marking per coset. On the split algebra this is classical evaluation of the algebraic weight-one modular form at the corresponding CM elliptic curves with chosen differential. At a new prime the two eigensubgroups are the horizontal prime-ideal torsion; a compatible generator or quotient marking realizes the nebentypus convention. Old idele weights and the new weights of the chosen coset representatives are included in the sum. They are fixed CM constants times group elements; changing a compatible lift cancels against its diamond character. The CM periods relating the archimedean torus integral to algebraic evaluation are fixed, as the old curves and differentials are fixed. Complex conjugation yields the dual array and the conjugate period with its corresponding fixed scale. Tame level choices can be made in the algebraic closure, at good reduction primes above $p$.

## The local Mellin integral and cancellation of the Petersson normalization

Work with unitary Whittaker normalization, a conductor-zero local additive character and volume one on local multiplicative units. At $q$ the diagonal of the actual normalized vector from (1) is
$$
 W(a(q^j u))=
 \begin{cases}
       q^{-j/2}\alpha^j,&j\ge0,\\
       0,&j<0,
 \end{cases}\qquad a(y)=\operatorname{diag}(y,1),\quad u\in\mathbf Z_q^\times.
$$
Here $\alpha$ is the unmarked unitary Euler root of $\theta(\Omega\lambda_\eta^2)$. The diagonal values are exactly the one-factor local Euler coefficients of (1) in Whittaker normalization; negative valuations vanish for the newvector and for the indicated old stabilization, and $\operatorname{diag}(u,1)$ fixes the vector. This proof also covers a repeated unramified root. In the split Kirillov pairing use $b(W,W)=\int|W(a(y))|^2d^\times y$. For the moved toric character $\chi'$ on the diagonal quotient, Fubini and multiplication in $\mathbf Q_q^\times$ give
$$
  \int b(\pi(a(x))W,W)\chi'(x)d^\times x
               =\left|\int W(a(y))\chi'(y)d^\times y\right|^2 .
$$
Both integrals in the factorization are absolutely convergent by the explicit diagonal sequence. The diagonal Mellin evaluation is $(1-q^{-1/2}\alpha\chi'(q))^{-1}$. The product $\alpha\chi'(q)$ contains no moving angle: the retained conjugate inducing component had the inverse angular factor before twisting, and the determinant twist cancels its toric inverse. In fixed arithmetic characters it is the unitary parameter of $\psi_C(\mathfrak q)$, up to simultaneous exchange of the two conjugate ideals. Therefore the squared Mellin evaluation is exactly $L_q(\psi_C,1)$.

To see which normalization this supplies in the global identity, multiply the local factors in the two standard global formulas. For an adelically normalized newform the Rankin unfolding of the Petersson pairing gives $L(1,\operatorname{Ad}\pi)$ times the product of the Kirillov norms normalized by
$$
             \frac{\zeta_q(2)}{\zeta_q(1)L_q(1,\operatorname{Ad}\pi)} .
$$
The archimedean scalar uses the fixed weight, and the factor at a spherical vector is one. The same pairing formula holds for old translates by invariance. For the Rankin normalization one can use Hsieh, *Hida families and $p$-adic triple product $L$-functions*, Section 2.8, equations (2.15)–(2.18), passing between the Fricke dual and the Hermitian norm there. Use the adelic measure, which divides the classical norm by the level index. The Waldspurger factor is the local torus integral divided by the Kirillov norm, multiplied by
$$
        \frac{L_q(1,\chi_K)L_q(1,\operatorname{Ad}\pi)}
             {\zeta_q(2)L_q(1/2,\pi_K\otimes\chi')}.
$$
See Yuan, Zhang and Zhang, *The Gross–Zagier Formula on Shimura Curves*, Section 1.4. Thus both the adjoint and the local vector norm cancel. Since $K$ splits at $q$ we have $L_q(1,\chi_K)=\zeta_q(1)$. The surviving local correction is precisely
$$
  \frac{ L_q(\psi_C,1) }
       { L_q(\psi_C,1)L_q(\psi_A\eta^2,1) }
                 =L_q(\psi_A\eta^2,1)^{-1}.
$$
At an actually ramified letter the last local Euler factor is one. At every other marked letter it is exactly the deletion in (2). This calculation uses no congruence between roots. The global Rankin adjoint cancels the global Waldspurger adjoint. Every remaining old or archimedean factor is fixed; the unramified determinant twists transported at old places cancel in the toric pairing. This proves (2).

The nonzero old scalar after division by the fixed CM periods is algebraic: use a single nonzero short-conductor primitive specialization from the R2684 calibration, square roots of angular labels permuting all nontrivial odd characters. The two normalized CM values and the algebraic modular evaluations are then nonzero algebraic numbers. The scalar has a fixed finite set of exceptional primes. This argument does not treat the individual Petersson norm of a weight-one eigenform as a $p$-adic unit.

## Consequence for the original primary

At the ordinary study primes of R2952 and on its regular supports, the product (2) is a fixed unit times the integral native angle Katz array with the labels squared. Indeed the study Euler factors are units as there, and (2) uses exactly the imprimitive finite Euler factors. The identity holds on all characters of a torsion-free group ring. Consequently the product generates the square ideal of $[2]T_\Sigma$ from R2684 after the indicated coefficient extension. On one cyclic angle both algebraic period arrays have zero augmentation, since their complex empty central value vanishes. At odd depth $n=p^b$, the quadratic term of their product modulo $p^b$ is the product of their actual linear readings; both $n$ and $\binom n2$ are zero modulo $p^b$. An occurrence of a nonzero such product proves finiteness of the whole usual primary. When it is finite, R2956 gives instances for arbitrarily large $b$ with exact valuation $t_p$ for that product, $t_p=\log_p|\Sha(A/\mathbf Q)[p^\infty]|$. Conversely if the primary is infinite all these products are zero. This conclusion uses a pair of algebraic readings and does not require identifying the two individual linear terms up to a unit at a chosen $p$-adic place.
