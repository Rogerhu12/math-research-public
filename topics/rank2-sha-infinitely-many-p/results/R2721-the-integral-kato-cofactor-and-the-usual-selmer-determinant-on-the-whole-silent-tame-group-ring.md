# R2721 — The integral Kato cofactor and the usual Selmer determinant on the whole silent tame group ring

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-integral-kato-cofactor-and-the-usual-selmer-determinant-on-the-whole-silent-tame-group-ring.md)。以下保留全部证明正文。

# The integral Kato cofactor and the usual Selmer determinant on the whole silent tame group ring

Let $E:y^2+y=x^3+x^2-2x$ and take a sufficiently large ordinary nonanomalous $p$ as in [R2670](../notes/2026-12-12-a-cyclic-tower-of-squarefree-degrees-with-exact-primary-growth-and-simultaneous-nonvanishing-at-every-nonidentity-character.md). These primes have density one. Write $T=T_pE$, $V=E[p]$, $S=\operatorname{Sel}_p(E/\mathbf Q)$ and $s=\dim S$. A good prime $q\ne p$ is silent here if $q\equiv1\bmod p$ and $p\nmid q+1-a_q$. Take any squarefree product $f$ of such primes. At each $q\mid f$ take a nontrivial cyclic quotient $G_q$ of $p$-power order of $(\mathbf Z/q)^\times$. Let $F$ be the compositum of the corresponding fields and $G=\prod G_q$. Write $R=\mathbf Z_p[G]$. Use arithmetic symbols $\sigma_a$ and put
$$
 \Theta_f=\sum_{a\in(\mathbf Z/f)^\times}[a/f]^+\sigma_a\ \in R.
$$
Use the plus projection of the additive central integral with positive Fourier argument, divided by the real Néron period (the half sum at $a$ and $-a$). The fixed alternative integral normalizations differ by a unit. Include $f=1$ with its ordinary central value.

**Theorem.** In minimal free bases for the compact global complex relaxed at $p$, write its differential as $D:R^{m+1}\to R^m$ in degrees one and two. The real-period abelian Kato class $z_F$ satisfies
$$
             z_F=u V(D),\qquad u\in R^\times,                       \tag{1}
$$
where $V(D)$ is the signed maximal-minor column. For the Bockstein and duality conventions below one has
$$
 (\Theta_f)=\operatorname{Fitt}^0_R
        \big(\operatorname{Sel}_{p^\infty}(E/F)^\vee\big).        \tag{2}
$$
These identities project to every group quotient, using the projected class and element. A completely omitted inertia factor changes the primitive-modulus versions only by units. There are no splitting requirements at $p$, $389$ or among the different $q$. In particular the equality holds before deleting the trivial character or passing to any normalization. It does not assume finiteness of the rational group.

## Complexes and projection

Use $T$ with inverse tautological action on the regular coefficient, so that the action on Shapiro cohomology is the natural field action. Allow ramification at $p,389,f$ and infinity. At $389$ we have excluded the finitely many $p$ dividing the order of the reduction or the component number. Thus $V$ has no invariants there. The same holds at the silent primes. By self-duality and local Euler characteristic all these finite places away from $p$ have acyclic local complexes, also on successive extensions of $V$. Consequently the relaxed complex is the global one for this set. In enlarging the set by another silent prime with trivial inertia on the old twist, the extra singular complex is acyclic too, since the residue Frobenius minus one on $V(-1)$ is invertible.

We recall precisely the integral facts being used. Compact continuous cohomology here is perfect and commutes with derived reduction of the free coefficient. One can use the base-change and duality formalism of Nekovář, *Selmer complexes*, §§3, 5–6. Equivalently, reduce the cochains with finite free Galois coefficients through Artinian quotients. For discrete finite coefficients, continuous locally constant cochains with regular free coefficients are filtered colimits of finite free modules and reduction computes ordinary cochains. Derived reduction can be checked using finite free resolutions of the reduced coefficient modules truncated at increasing depth: the omitted syzygies contribute in degrees tending to minus infinity by the uniform cohomological dimension two bound. The same argument with compact inverse limits uses finite cohomology at the finite stages and the Mittag-Leffler condition. This gives finite Tor amplitude and finite residual cohomology, hence a bounded finite free model over the complete local ring. There is no archimedean Tate contribution at odd $p$. Residual invariants vanish by the full image. Thus the minimal model is in degrees one and two.

At $p$ the completions are unramified of $p$-power degree, with no residual invariants: raising residue Frobenius to a $p$-power cannot introduce eigenvalue one in characteristic $p$. The reduction group has order prime to $p$. The formal logarithm identifies the semilocal compact finite condition with $p\mathcal O_{F,p}$, where $\mathcal O_{F,p}=\mathcal O_F\otimes\mathbf Z_p$. Local duality identifies the singular quotient by the dual exponential with $p^{-1}\mathcal O_{F,p}$ in the Néron coordinate. These are free rank one over $R$ by unramified integral normal bases and induction. Corestriction corresponds to trace, with coinvariants isomorphic to the lower lattice. This follows either on local normal bases or by surjectivity of unramified trace and equality of ranks. The full local complex is concentrated in degree one and the free singular quotient splits as a module. Thus appending its localization row $b$ to $D$ computes the compact usual complex $C$. Its second group is the dual in (2), with contragredient action, by Poitou–Tate and the usual Kummer local annihilators. The statement holds with the integral action: the coefficient-of-identity trace identifies the group ring with its scalar dual, and translates of the scalar local pairing give all group-ring coefficients. See also the duality argument in [R2421](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md), here with group inversion on the dual side. All of this projects to a subgroup-fixed field by the same free coefficient reduction and trace description. In particular the appended matrix gives an actual presentation, even when its determinant is a zero divisor.

Write $W,W_0$ for the relaxed and strict residual Selmer spaces, with full and zero conditions at $p$ respectively. The finite condition there is a line in the two-dimensional local cohomology. Poitou–Tate gives
$$
 W_0\subset S\subset W,\qquad \dim W_0=m=s-\dim\operatorname{loc}_p S,
 \qquad \dim W=m+1 .
$$
Indeed the strict group is the kernel of localization, and the cokernel of relaxed-to-singular localization is dual to $S/W_0$. The second residual group of the relaxed complex is $W_0^*$. This proves the asserted matrix sizes and fixes residual bases.

## Moving the rectangular differential

For a new silent cyclic direction, its linear term modulo $p$ paired with $t\in W_0$ on $x\in W$ is the relaxed lifting obstruction paired by Poitou–Tate. We need the following range of these matrices, in one consistent choice of bases:
$$
       [\,B\mid d\,],\qquad B=B^t\in M_m(\mathbf F_p),
             \quad d\in\mathbf F_p^m\ \text{arbitrary}.             \tag{3}
$$
Here the first $m$ vectors of $W$ are the basis of $W_0$. The extra basis vector need not satisfy the usual condition.

For detail apply the cochain construction of [R2678](../notes/2026-12-12-one-silent-prime-prescribes-the-entire-symmetric-first-lifting-form-and-every-faithful-central-valuation.md) to the pairs $W\times W_0$. The Weil cup obstruction $e(x\cup t)$ is locally zero, at $p$ because $t$ is strict. Thus the primitive cochains exist by Brauer reciprocity; impose the transpose identity (5) there on the common block only. Make $p$, the bad place, the old support and all primes of ramification of the fixed cochains split in the new direction. At its conductor require Frobenius $-I$ on $V$ and zero values of all basis cocycles. The same global primitive of the two-step obstruction exists by the vanishing of the locally trivial degree-two kernel proved there. In the Poitou–Tate invariant sum the term at $p$ vanishes because the deformation is split and the local lift can have zero second component. The other terms are the same as in (6)–(7) of R2678. Hence the matrix consists of the primitive cochain values at this Frobenius, up to the orientation scalar. The joint evaluation on $W$ is full over the division field even after the specified radical splitting conditions, by the same central $-I$ argument. A commutator of rows supported on two basis elements of $W_0$ varies their symmetric entry, with a factor two allowed on the diagonal. A row supported on the extra vector and a row supported on any chosen basis vector of $W_0$ vary exactly that last-column entry. This gives (3) with no relation between the two blocks. Orient the cyclic direction by its order-$p$ coordinate. All choices are available at every prescribed depth.

Fix the original $G$. For each $n$ add $k=m(m+1)/2+m$ distinct new cyclic factors of order $p^n$ whose linear terms form the coordinate basis in (3), and write their variables as $Y_j=g_j-1$. The minimal matrices project to the fixed $D$ on killing these factors. Indeed a comparison between minimal models over a local ring is a degreewise isomorphism, and the change of bases lifts. Multiply the corresponding Kato classes by lifts of the inverse norm multipliers so that they project to the fixed $z_F$. This uses the Euler norm relations; every new factor reduces to $2-a_q\ne0$ in the residue field, in either reciprocal convention. Thus only units are used.

Put $A=R[[Y_1,\dots,Y_k]]$. Lift the matrices and the rescaled vectors to $A$ with the prescribed constant terms. The ideals generated by $(1+Y_j)^{p^n}-1$ tend to zero in the maximal-ideal topology (use the binomial expansion in every fixed degree). Compactness gives a common subsequential limit $D_*,z_*$ satisfying
$$
           D_*z_*=0,\qquad D_*(0)=D,\quad z_*(0)=z_F .
$$
In the reduction by the maximal ideal of $R$ the initial linear matrix is the generic symmetric square with an independent last column.

Two maximal minors of $D_*$ form a regular sequence. To see this first take initial forms in the residual power series ring: the determinant of the generic symmetric square and the determinant replacing its last column by the extra one are relatively prime. The former is irreducible by induction, expanding in its last diagonal entry. The coefficient is the preceding generic determinant and does not divide the constant term, as is seen by taking the preceding block diagonal of corank one and coupling its kernel to the last coordinate. The replaced determinant is nonzero and depends on the new column, with the same total degree. This includes $m=1$. Coprime initial forms imply a regular sequence in the power series ring: the associated graded quotient by the first is the quotient by its initial form, and the second initial form is regular there. To lift through $R$, filter $A$ by powers of the maximal ideal of $R$. Each graded piece is a finite free module over the residual power series ring. The first minor acts injectively on every piece, so multiplication is strict and the graded pieces of the quotient are obtained by dividing by its reduction. The second minor acts injectively there. Both filtrations are separated, also on the quotient by completeness or Krull intersection. This proves the assertion even on the nonregular coefficient ring.

Let $a,b'$ be the corresponding signed minors. Inverting $a$ expresses any kernel vector as its corresponding coordinate times $V(D_*)/a$. Clearing $a$ in the original ring is valid by regularity. For the coordinate indexed by $b'$ this gives $a z_{*,b'}=b'z_{*,a}$. Thus $z_{*,a}\in(a)$ and cancellation yields $z_*=u_*V(D_*)$ with $u_*\in A$. For $m=0$ the empty minor is one and integrality is immediate. Projection proves integral divisibility over each fixed $R$.

## Detecting the unit

Run the integral divisibility just proved with the fixed support enlarged first by one prime $w$ of R2678. Choose $w$ with a nondegenerate usual form, the auxiliary splitting used for the Kato vertex there, depth $n$ with $\varphi(p^n)>s$, and $w\nmid f$. Project away $G$ and then take a primitive order-$p^n$ character at $w$. The projected Kato class differs from the one at $w$ alone by a unit, by the norm relations at the silent primes. The projection of its localization in a singular basis has valuation exactly $s$ at $\pi=\zeta_{p^n}-1$ by R2678, (3) and (10) and the following local index computation there. This uses an integral projection of the regular module: at the split prime $p$ it is the character-weighted sum of the coordinates at distinct places, with no division by the character order.

On the other hand appending the singular row to the enlarged differential gives a square matrix whose residual nullity is $s$. The valuation of its determinant under this specialization is at least $s$, by elementary divisors. Pairing the singular row with the cofactor identity gives equality of this determinant times the scalar with the localized class, up to sign. Thus the scalar has valuation zero. A nonunit of the enlarged local group ring could not have such image. Project back by killing just the $w$ factor: minimality persists, the Euler norm multiplier is a unit and basis changes multiply the cofactor comparison only by units. This proves (1). It follows already that the coordinate of $\operatorname{loc}_{/f}z_F$ generates the Fitting ideal in (2), where the subscript denotes the local singular quotient.

## All imprimitive faces at once

We give the exact group-ring adjustment since equality of valuations at individual characters would not prove (2). Fix compatible complex and $p$-adic roots for the calculation. Set $e_f=\operatorname{Tr}_{\mathbf Q(\mu_f)/F}\zeta_f$. It generates $\mathcal O_{F,p}$ over $R$: this module is free of rank one, and the trace of $e_f$ to $\mathbf Q$ is $\mu(f)=\pm1$, so its class generates the residual coinvariants. Write
$$
 p\exp^*(\operatorname{loc}_p z_F)=c_f e_f\,\omega_E,\qquad
 Z_f=\frac{f c_f}{p-a_p\sigma_p^{-1}+\sigma_p^{-2}} .
$$
The denominator is a unit by nonanomaly. Here $c_f\in R$ is the singular coordinate. Use the real-period reciprocity formula of [Kim, §2.3.1](https://arxiv.org/pdf/2203.12159), following **Takenori Kataoka**, Theorem 6.1 cited there. Use the unmodified imprimitive Kato classes, as in [Bullach–Honnor, Theorem (2.8)](https://dominikbullach.github.io/MazurTate.pdf), restoring the fixed bad Euler factors by their part (b). For the distinction from the modified norm convention see [Ota, Remark 3.12](https://arxiv.org/pdf/1509.00682). For even $\chi$ the sum of the conjugate exponentials weighted by $\chi(\sigma)$ is the central value with the Euler factors at $fp$ deleted, divided by the period and multiplied by the differential. In arithmetic notation the twist uses $\chi(\ell)$ in the Dirichlet series. Thus if the conductor of $\chi$ is $f$ then
$$
 \chi^{-1}(c_f)\tau_f(\chi)
     =(p-a_p\chi(p)+\chi(p)^2)L(E,\chi,1)/\Omega_E^+ .
$$
The primitive Gauss sums multiply to $f$ since all characters are even. The Fourier formula for the plus symbol now gives
$$
 \chi^{-1}(Z_f)=\tau_f(\chi^{-1})L(E,\chi,1)/\Omega_E^+
                  =\chi^{-1}(\Theta_f).
$$
The same convention at $f=1$ uses the empty Gauss sum one.

If $q\mid f$ is omitted, denote the arithmetic Frobenius in the other factors by $\sigma_q$, also viewed in $G$ with identity $q$-coordinate. Trace of $e_f$ to the lower field is $-\sigma_q^{-1}e_{f/q}$ by the Chinese remainder theorem and $\sum_{b\ne0\bmod q}\zeta_q^b=-1$. The Euler removal in the character formula introduces $1-a_q\chi(q)/q+\chi(q)^2/q$. Multiplying by the changed conductor and inverse trace factor gives the two projection formulas
$$
 Z_f\longmapsto S_qZ_{f/q},\qquad S_q=a_q-q\sigma_q-\sigma_q^{-1},
 \qquad
 \Theta_f\longmapsto R_q\Theta_{f/q},\qquad R_q=a_q-\sigma_q-\sigma_q^{-1}.
$$
For the first formula the resolvent of the lower $e_{f/q}$ never vanishes, since it is a normal basis generator. The second is the Hecke distribution: summing the $q$ lifts of a residue gives $a_q$ times the old symbol minus the symbol with numerator multiplied by $q$, and removing the nonunit lift subtracts the one with numerator multiplied by $q^{-1}$. Both factors are units by silence.

Let $N_q=\sum_{g\in G_q}g$. Then in the **integral** ring
$$
       Z_f=\Theta_f\prod_{q\mid f}
                 \left(1-\frac{q-1}{|G_q|}\,N_q\frac{\sigma_q}{R_q}\right).
                                                                    \tag{4}
$$
Indeed each parenthesis is integral since $|G_q|\mid q-1$, and has residual augmentation one. At any character it is one for a nontrivial $q$-coordinate and $S_q/R_q$ for a trivial one. Repeated projection followed by the primitive calculation proves (4) at every character, hence in the torsion-free group ring. This step uses exact character equalities after specifying the integral multiplier. It also shows directly that killing a whole inertia factor costs only a unit. Combining (4) with (1) proves (2), and projecting the presentation proves the quotient assertion.

The determinant can vanish at the original trivial character. No cancellation there has been used. In particular neither (1) nor (2) bounds the order of its zero at that character as $p$ varies.
