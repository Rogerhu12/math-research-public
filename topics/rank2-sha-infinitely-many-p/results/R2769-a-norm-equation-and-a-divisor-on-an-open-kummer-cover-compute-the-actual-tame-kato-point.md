# R2769 — A norm equation and a divisor on an open Kummer cover compute the actual tame Kato point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-norm-equation-and-a-divisor-on-an-open-kummer-cover-compute-the-actual-tame-kato-point.md)。以下保留全部证明正文。

# A norm equation and a divisor on an open Kummer cover compute the actual tame Kato point

Use $E=389\mathrm a1$ and keep $q,n,D=389qn^2,c,d,\xi,\iota$ of [R2765](../notes/2026-12-12-one-coefficient-of-a-siegel-symbol-in-the-rational-picard-group-and-its-simultaneous-finite-field-tests.md). We give a formula in the function fields of curves over a finite field for the actual point in that result. At any given $q,n$ a positive density of primes $r$ can be used. The output has the **exact** order of the rational class $\mathscr B_{q,n}$, even for composite $n$ and nonprimitive classes.

## Choice of the finite field

Choose $r$ as in (2) there, completely split also in the following finite Galois extension $L$. Start with a cyclotomic field defining the components and all cusps of $X(D)$ and containing $\mu_D$. At each cusp of every component take the tame symbol of the pair $u,v$ of marked Siegel units in the symbol of R2765. Adjoin the $n$th roots of these finitely many nonzero numbers and their conjugates. This defines $L$. The units and the markings in this description are those on the full level before trace. Cusps and the determinant components at full level have cyclotomic fields of definition by the Tate curve description. We omit the finitely many primes of bad specialization of the data for the particular $q,n$.

Indeed $L$ is metabelian. The full joint translation group of the two rational points over the $n$-division field is contained in the second derived subgroup of the Galois group of their joint division extension over $\mathbf Q$. To see this, use [R2745](../notes/2026-12-12-a-four-by-four-frobenius-determinant-for-the-entire-integral-tame-regulator-and-its-exact-square-on-split-division-fields.md) and take commutators with a lift of $-I$. This puts all translations in the first derived subgroup. The image of that subgroup contains $-I$ again, since elementary unipotents over each $\mathbf Z/p^a$ are commutators with diagonal matrices and generate $\mathrm{SL}_2$. Repeat the commutator. Consequently every translation extends acting trivially on $L$. Take the two columns to be a basis. Chebotarev now gives the asserted density, including the isomorphism of rational point reduction modulo $n$.

## Divisor prescription

On each open component $Y$ over $k=\mathbf F_r$, denote the tautological determinant root of order $n$ by $\zeta$. Use the degree-$n$ cover
$$
       \rho:T=\operatorname{Spec}_Y(\mathcal O_Y[z]/(z^n-u))
                         \longrightarrow Y,\qquad \sigma z=\zeta z .
$$
We use $\sigma$ on functions and the corresponding action on divisors, so that $\operatorname{div}(\sigma f)=\sigma\operatorname{div}(f)$. The function algebra at the generic point may be a product of fields.

* Solve $N_{T/Y}w=v$ in the multiplicative group of that function algebra.
* On the **open** cover solve the integral divisor equation
$$
                     \operatorname{div}_T(w)=(\sigma-1)B .
$$
* Use $\rho_*B$ on $Y$. Push forward by the fixed marked map to $Y_1(389)$ and weight by $\iota(a)$ for the $q$-determinant label $a$ of R2765. Sum over all components. Close this divisor on $X_1(389)$, subtract its degree times a fixed cusp and map by the fixed old quotient to $E(k)/n$.

Both equations are soluble. The resulting point is $B_{q,n,r}$ of R2765 up to a single convention sign common to the components. No division by a group order, cusp multiplicity or residue degree is taken.

## Solvability and independence

The cyclic algebra of $u,v$ on $k(Y)$ has residues given, up to inversion, by the tame symbols modulo $n$th powers. Away from the cusps these are trivial because both functions are units. At the cusps they are trivial by the choice of $r$. By purity on the smooth curve the algebra extends in the Brauer group of the proper component, which is zero over the finite field. For the latter fact, geometric vanishing is Tsen's theorem, $\operatorname{Br}(k)=0$, and $H^1(k,\operatorname{Pic}\bar X)=0$ follows from Lang on the Jacobian and $H^1(k,\mathbf Z)=0$. See also [Colliot-Thélène and Skorobogatov, The Brauer–Grothendieck group](https://wwwf.imperial.ac.uk/~anskor/brauer.pdf).

In a split representation of dimension $n$ the maximal étale algebra defined by $z$ acts on a free rank-one module over itself, as one checks after separable closure. The second generator acts by $w\sigma$ and its $n$th power is $v$. This proves the first assertion including the disconnected case. Now $\rho_*\operatorname{div}_T w=0$ on the open curve. Above each closed point the summands have equal residue degrees and form a single cyclic orbit. An integral vector of sum zero on an orbit is a cyclic difference, proving the second assertion. Its ambiguity is an invariant divisor, the pullback of a divisor downstairs by étaleness. This changes $\rho_*B$ by an $n$-multiple. Changing $w$ multiplies it by $\sigma(f)/f$ by Hilbert 90 for a cyclic Galois algebra, so the corresponding change of $B$ can be taken principal. This version of Hilbert 90 also follows by applying the field version on one factor for its stabilizer and transporting the result around the orbit.

## The part surviving the splitting

To check the formula in $\operatorname{Pic}(Y)/n$, form
$$
                           \mathcal V=\rho_*\mathcal O_T(B).
$$
Multiplication by $z$ and the operator $w\sigma$ preserve this bundle and are automorphisms. In fact $\operatorname{div}(w)-\sigma B=-B$. They identify the cyclic Azumaya algebra with $\operatorname{End}(\mathcal V)$, by checking the usual diagonal and cyclic matrices on geometric fibers. The determinant of $\rho_*\mathcal O_T$ is trivial using $1,z,\ldots,z^{n-1}$. Hence
$$
              \det\mathcal V=\operatorname{Nm}\mathcal O_T(B)
                                  =\mathcal O_Y(\rho_*B).
$$

For precision, the obstruction to lifting the projective frames through $\mathrm{SL}_n\to\mathrm{PGL}_n$ is up to sign the Kummer class of this determinant, by taking local $n$th roots of the determinants of frame changes. It is also the contracted cup of the two units, **before** passing to the Brauer group. Indeed trivialize the two roots on an étale cover. Write $D_0,S$ for the constant diagonal and cyclic matrices with $SD_0=\zeta D_0S$, both of determinant one as $n$ is odd. A change of roots by $\zeta^a,\zeta^b$ is implemented on the normalized matrices up to the frame convention by $S^aD_0^{-b}$. Their multiplication has central factor $\zeta^{ba'}$ against the next change $(a',b')$. This is the cup in reverse order with the determinant-root contraction. Graded commutativity accounts for the uniform sign. The computation works over $\mathbf Z/n$ without decomposing $n$.

Kummer classes of divisors commute with finite étale trace by norm. Projection after closing the divisor on the old curve is well defined modulo $n$ because cusp differences on that fixed curve are torsion of bounded order by Manin–Drinfeld, excluded from $n$. It agrees with the old cohomological projection: the degree correction removes geometric degree two, and the edge of the degree-zero class is the Kummer cocycle of its Jacobian point. This proves the claimed formula by R2765.

Thus all sufficiently large study primes with finite usual primary are recovered as the prime divisors of the orders from these divisor operations as $q,n,r$ vary. In particular the generic splitting of every individual algebra cannot by itself decide the question. What matters is the weighted image of their splitting determinants modulo $n$.
