# R1855 — Fixed prime tests and the Hecke spectrum of two weight-three square classes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-fixed-prime-tests-and-the-hecke-spectrum-of-two-weight-three-square-classes.md)。以下保留全部证明正文。

# Fixed prime tests and the Hecke spectrum of two weight-three square classes

Use $N=24300$, $E:y^2=x^3+225$, one auxiliary prime $q$, the [weight-three form on fixed level](../notes/2026-12-11-a-weight-three-test-on-one-fixed-level-with-all-moving-primes-removed.md) and its [character](../notes/2026-12-11-the-fixed-weight-three-form-under-hecke-trace-and-square-changes-of-the-unary-parameter.md). Write $G=\overline G_{p,q,\eta}(a)$, $M=\operatorname{lcm}(16N,4a)$, $\psi=\chi_a\eta$ with $\chi_a(d)=(a/d)$, and $b_m(H)=[X^m]H$. Throughout $p$ is sufficiently large, $q\equiv-1\bmod p$ and we use one of the following settings.

| Setting | $a$ | $p,q\bmod120$ | Other conditions | $L$ |
|---|---:|---:|---|---:|
| I | $120$ | $11$ | none | $120$ |
| II | $28N$ | $-1$ | $p,q\equiv1\bmod7$ | $840$ |

Both satisfy the nonsquare conditions of the fixed-level construction. Here $M=16N$ in I and $M=112N$ in II. In II the square class of $a$ is $21$. Let $\mathcal C$ consist of the unit square classes modulo $L$ which equal the negative of the square class of one modulo $120$. In I there is just one, denoted $C$. In II denote the two by $C_+,C_-$ according as the residue is square or nonsquare modulo seven. For a unit square class $D$ denote restriction of a Fourier series to indices in that class by $P_D$.

## Statements

One can select $q$ in a positive-density subset of its stated progression so that $T_q$ is invertible on the part of the fixed spectrum needed for $G$. There are finite sets of **fixed rational primes** $U$ depending only on the setting and $\eta$ such that for all these $q$ and all sufficiently large $p$,
$$
       \boxed{\quad
             G\ne0\quad\Longleftrightarrow\quad
                 b_{qu}(G)\ne0\text{ for some }u\in U .
          \quad}                                                     \tag{1}
$$
In I each $u$ can be taken $61$ or $109\bmod120$, in II each $u$ can be taken $1$ or $49\bmod120$. Thus the coefficients in (1) concern the norms $pq^2u$ before the two divisions in the fixed-level formula. There is also a fixed prime test for $G$ itself at indices $71,119\bmod120$, without the $T_q$ selection. In both statements the residue choices specify where the fixed primes lie. They do not assert that the smallest primes in these progressions suffice.

Here is a separate result when testing a prescribed vector while varying $q$. Fix $p$. Let $H$ be a fixed weight-three form modulo $p$ on $\Gamma_0(M)$ with character $\psi$, supported on the negative unit square class modulo $120$. In I there exists a fixed prime $u_0\equiv-11\bmod120$ such that if $H\ne0$, the test $b_{q u_0}(H)$ is nonzero on a positive proportion of the stated $q$. In II one has
$$
 \begin{array}{ll}
       P_{C_+}H\ne0 &\Longrightarrow\ b_q(H)\ne0
                              \text{ on a positive proportion},\\
       P_{C_-}H\ne0 &\Longrightarrow\ b_{qu_-}(H)\ne0
                              \text{ on a positive proportion},
 \end{array}                                                        \tag{2}
$$
where $u_-$ is one fixed prime $1\bmod120$ and nonsquare modulo seven. The proportions can be bounded below by a positive constant depending only on the fixed spectrum. They hold even after fixing any compatible Frobenius in any additional finite abelian extension of $\mathbf Q$, relative to that choice. In I one may even fix a conjugacy class in an additional finite solvable Galois extension, subject to compatibility. The $T_q$ invertibility in (1) may be imposed simultaneously.

For instance, if a nonzero projection in (2) of the actual $G$ is constant up to nonzero scalars throughout such a Frobenius selection, that test succeeds for some $q$. For arbitrary $q$-dependent vectors (1) holds, while (2) alone need not detect them. The nonvanishing of any actual coefficient in (1) or (2) implies that the entire usual $\Sha(E/\mathbf Q)[p^\infty]$ is zero.

## The square classes and the fixed spectrum

On the support of the marking in the fixed-level formula,
$$
                   pqm=Q_0(w)+a n^2\equiv-\nu(w)^2\bmod120 .
$$
Indeed $120\mid a$, and the local diagonal coordinate determines the determinant modulo $8,3,5$ with the indicated sign. Since $pq$ is a square unit modulo $120$, all indices $m$ are $71$ or $119\bmod120$. In particular they are prime to $30$.

Work over a number field containing the coefficients of all normalized newforms at the finitely many levels dividing $M$ with the indicated character, including all conjugates with that character. Use the usual newform decomposition, and retain the series $\pi$ of those newforms on indices prime to $M$. The only degeneracy copies visible there are the unscaled ones. Moreover in II the exponent of seven in $M$ is one and $\chi_{21}\eta$ is ramified there, so every source level already contains that seven. No degeneracy copy by a positive power of seven occurs. Thus restriction to the indices prime to $M$ detects a form supported on units modulo $30$. Indeed on those indices only the unscaled forms can contribute, and their distinct prime-to-$M$ eigensystems are linearly independent. This uses newform multiplicity one. The same argument works in characteristic $p$ for large $p$. At this fixed good level the weight-three cusp space reduces from characteristic zero, by base change on the smooth compact modular curve of $\Gamma_1(M)$ and the character projector away from finitely many primes. Equivalently, Serre duality and Kodaira–Spencer identify the obstruction for $\omega^3(-\mathrm{cusps})$ with the dual of the sections of $\omega^{-1}$, which vanish. An integral characteristic-zero basis from the degeneracy copies gives a basis after excluding finitely many primes, and finitely many differences of good Hecke eigenvalues suffice to keep distinct systems distinct.

On such good indices one has the projection formula
$$
         P_D\pi=\frac1{|\mathcal X|}\sum_{\chi\in\mathcal X}
                                  \chi(D)(\pi\otimes\chi),
        \qquad \mathcal X=\operatorname{Hom}((\mathbf Z/L)^\times,\{\pm1\}).
                                                                         \tag{3}
$$
Formula (3) is understood on indices prime to $M$. Two systems related by such a twist give the same projection up to the corresponding sign. Distinct untwisted and twisted eigensystems on good indices are independent by the coefficient Hecke operators there. A self-twist negative on $D$ gives zero. Otherwise the projection for that orbit is nonzero. These assertions again persist for large $p$ by the same finite-difference argument.

A CM newform is induced from an imaginary quadratic field ramified only at primes of $M$, by the conductor formula, and has a self-twist by its quadratic character. Every fundamental quadratic character ramified only at the primes of $M$ has conductor dividing $L$. In I every possible CM character is negative on $C$, so the projected CM contribution is zero. In II the CM characters with conductor prime to seven are likewise excluded. For the others the corresponding quadratic character is $\chi_{-7}$ times a character of conductor dividing $120$ which is even. It takes value $+1$ on $C_+$ and $-1$ on $C_-$. Thus the surviving CM fields of II all split both $p$ and $q$. These are the only CM systems we retain below.

## Restriction of the residual representations

For a non-CM system use the residual representation $\rho$ attached to its newform. For all large $p$ its image contains a conjugate of $\mathrm{SL}_2(\mathbf F_p)$ by Ribet's large image theorem, in the form recalled in [Ribet, *On l-adic representations attached to modular forms II*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F479AB9B1A49D47D2834FCAA5ADD255E/S0017089500006170a.pdf/div-class-title-on-span-class-italic-l-span-adic-representations-attached-to-modular-forms-ii-div.pdf#page=4). This holds simultaneously for the finite list. Restrict to the kernel $K$ of any finite abelian quotient containing the cyclotomic data of $Lp$. For a solvable quotient in I the following argument is unchanged. The image of $K$ contains the same perfect subgroup because the quotient is solvable. In particular each restriction is absolutely irreducible.

For the surviving CM systems of II the inducing field $F$ is contained in $\mathbf Q(\mu_L)$ and $p$ splits in $F$. Over $K$ the restriction consists of two distinct characters. To see the distinction even with arbitrary added abelian data, write the inducing Hecke character as $\xi$ of infinity type $(2,0)$ after choosing the embedding. For $t\in\mathbf F_p^\times$ choose $\alpha$ equal to one modulo its fixed conductor and with residues $(t,1)$ at the two primes over $p$. Use the Artin action $g$ of the principal ideal $(\alpha)$ in the abelianization over $F$, lifted to the absolute group over $F$. One may impose also the conjugate conductor condition. The ratio of the two residual characters on $g$ is $t^2$ up to inversion, since on these principal ideals the character is $\alpha^2$ in the chosen convention. Hence on $[g,c]$ for complex conjugation $c$ the ratio is $t^4$ up to inversion. These commutators lie in $K$. This proves the distinction and gives a lower bound $(p-1)/4$ for the order of the ratio on $K$.

We justify carefully that different quadratic-twist orbits have disjoint constituents over $K$ for every such choice. Two non-CM restrictions which are isomorphic differ before restriction by a character by Schur's lemma and normality. Their determinants are the same, so this character is quadratic or trivial. For two CM systems a common constituent over $K$ has stabilizer exactly the corresponding quadratic subgroup in the absolute group, so the two fields coincide. After aligning the inducing characters, their ratio is trivial on $K$ and hence extends to the whole abelian quotient over $\overline{\mathbf F}_p^\times$. Here one uses divisibility of the multiplicative group of the algebraic closure. The induced representations are thus twists as well, and the determinant again makes the character quadratic or trivial. A CM and a non-CM restriction cannot have a common constituent by their dimensions.

To remove a possible moving quadratic twist in this argument, suppose one fixed pair from distinct orbits could be related in this way for arbitrarily large $p$. At every fixed good prime $v$ the two characteristic-zero Hecke eigenvalues would have equal squares by reduction at infinitely many primes. Take the characteristic-zero $2$-adic representations from the two newforms. Their determinants agree, and their adjoint actions on traceless matrices have equal characters by Chebotarev, since the adjoint trace is the square of the original trace divided by the determinant, minus one. Thus the two adjoint representations are isomorphic. For clarity, these are semisimple in characteristic zero, since the Zariski closure of an irreducible two-dimensional representation is reductive, its unipotent radical acting trivially by normality and the existence of fixed vectors. The adjoint isomorphism can be chosen to preserve the trace pairing. Indeed the two nondegenerate invariant symmetric forms differ by an invertible commuting self-adjoint operator, whose inverse has a polynomial square root over the algebraic closure by its Jordan decomposition. Adjust the determinant by a sign. Now $\mathrm{SO}_3=\mathrm{PGL}_2$ for this adjoint realization, so the original projective representations are conjugate. The common determinant makes the resulting twist quadratic or trivial. It is unramified outside $M$ since the two $2$-adic representations are unramified there and $2\mid M$. Its conductor divides $L$, contrary to the choice of orbits. This proves the assertion uniformly for all the added finite quotients.

## Evaluation on a single Frobenius coset

Fix a compatible element $\sigma$ in the chosen finite quotient. On its coset the good prime trace functions are the functions of $h\in K$ given by
$$
                         \operatorname{tr}\big(\rho(\sigma)\rho(h)\big) .
                                                                         \tag{4}
$$
Choose any lift of $\sigma$ here. For a non-CM system this is a nonzero matrix coefficient because the matrix in front is invertible and the representation on $K$ is irreducible. In II for a CM system split at the prescribed class it is a linear combination of its two distinct characters, with both coefficients nonzero. For an inert class the corresponding projected system was already excluded. For different twist orbits the functions in (4) are independent. Indeed the group algebra of the finite image of $K$ maps onto the product of the matrix algebras of the distinct simple modules under consideration, by the semisimple quotient of the group algebra. Hence the individual matrix coefficient spaces are independent even in characteristic $p$.

By (3), the functions (4) therefore detect every nonzero vector in the projected space for that unit square class, including with one prescribed residue rather than a union of residues in the class. More precisely, the character coefficients combining the systems in each twist orbit on the coset are exactly the signs in the projection. Chebotarev in the finite extension including the residual representations gives the corresponding good primes. For a conjugacy class prescription in a solvable quotient one takes the union over conjugate cosets, with the same proportions by conjugation.

The assertion has a uniform positive lower bound. Let $r$ be a fixed upper bound for the number of systems involved, at least one. The translates on $K$ of any nonzero linear combination of (4) span a space of dimension at most $4r$. The supports of a basis taken from the translates cover the group, since every point lies in the support of some translate. Thus at least $1/(4r)$ of the elements have nonzero value.

Simultaneously one can avoid zero trace at $q$ on **every** retained system. For each non-CM system a coset of the perfect subgroup in its residual image gives trace zero on a proportion $O(1/p)$. In fact the trace of $BX$ with $B$ invertible is a nontrivial linear condition on the entries of $X\in\mathrm{SL}_2(\mathbf F_p)$, even after choosing a nonzero scalar projection of this condition to $\mathbf F_p$. The intersection with determinant one has at most $2p^2$ elements by eliminating a variable and using the degree-two bound. For surviving CM systems in II the fraction is at most $4/(p-1)$ by the character ratio just proved. A union bound over the fixed list removes less than $1/(8r)$ for large $p$. This proves both simultaneous invertibility on the retained systems and the positive proportions for the evaluation assertions. It requires no independence of the different Galois images.

## Fixed primes and application to the moving coefficients

First apply the evaluation result to a fixed vector on its supported square class. In II for $C_+$ this is exactly evaluation at $q$. For $C_-$ choose a fixed prime $u_-\equiv1\bmod120$, nonsquare modulo seven, with all relevant non-CM eigenvalues nonzero in characteristic zero. Such a prime exists by the same non-CM large image and finite union argument at one sufficiently large auxiliary residual prime, prescribing the indicated congruences. All its nonzero eigenvalues remain units for sufficiently large $p$. The CM systems are absent on $C_-$. Multiplication by $u_-$ transports $C_+$ to $C_-$. By multiplicativity at distinct good primes the projected coefficient at $q u_-$ is the coset trace combination for $q$ with the orbit coefficients multiplied by the fixed nonzero eigenvalues at $u_-$. The twist signs are now those for $C_-$. Thus the same lower bound applies. This proves (2). In I one uses the same argument with one fixed prime $u_0\equiv-11\bmod120$, since multiplication by this prime carries the class of $q$ to $C$. All systems in that test are non-CM.

Next consider the varying form $G$. The preceding arguments with no extra prescription show that prime coefficients on the indicated supported classes detect every vector in the projected spaces. One may choose **finite** lists independent of $p$. For example choose one sufficiently large auxiliary residual prime at which the projected eigensystems retain their characteristic-zero dimensions, and take finitely many prime evaluations spanning each dual by the preceding proof. A maximal minor of their matrix on the fixed projected systems is nonzero there. It is an algebraic number nonzero in characteristic zero and remains nonzero at all sufficiently large primes. This gives the asserted finite test at indices $71,119\bmod120$.

For the other test choose $q$ with the simultaneous nonzero traces as above. On unscaled good-index systems the operator $T_q$ multiplies by the corresponding good eigenvalue. It is invertible on the retained spectrum, and the coefficients of $T_qG$ on units lie in the square classes obtained by dividing the supported classes of $G$ by the class of $q$. In I these are the residues $61,109\bmod120$. In II these are $1,49\bmod120$ with either square class at seven. The same finite-prime argument applies to these shifted classes. In II the retained CM fields still split on the shifted class that is square at seven, since the residues are squares at $120$ and seven. They give zero on the other shifted class. Thus finitely many fixed prime evaluations there detect all of $T_qG$ on good indices. Since $q\equiv-1\bmod p$, by increasing the lower bound on $p$ we can ensure $q$ is outside these lists. At each selected prime $u$ one has $b_u(T_qG)=b_{qu}(G)$. The injectivity on forms supported on units modulo $30$ established above proves (1).

The fixed spectrum and the proportions do not give a uniform lower bound for the actual moving vector $G$ in its finite-dimensional space. Establishing its nonvanishing for infinitely many study primes remains necessary.