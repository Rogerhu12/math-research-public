# R1893 — The two ordinary Euler factors, rational reflection primes, and the single norm ideal on the conjugate division axis

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-two-ordinary-euler-factors-and-the-single-reflection-norm-ideal-on-the-conjugate-division-axis.md)。以下保留全部证明正文。

# The two ordinary Euler factors, rational reflection primes, and the single norm ideal on the conjugate division axis

Let $E=E_{225}:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $A=K(\sqrt[3]{10})$, and let $\chi,\chi^{-1}$ be the two nontrivial characters of $A/K$. We extend the rational test by [reflection primes](../notes/2026-12-11-reflection-primes-a-rational-descent-of-the-two-robert-cups-and-a-single-ideal-in-a-division-point-field.md) to every sufficiently large ordinary split study prime $p$. The auxiliary rational prime $q$ remains inert in $K$. At the first study layer one of the two ordinary division axes alone detects the exact restricted cup.

## The ordinary local lattice and both Euler factors

Write $p=\pi\bar\pi$ and $\mathcal O_{K,p}=\mathbf Z_p\times\mathbf Z_p$. The three primitive CM characters at the fixed old cubic are those of $E,E_{22500},E_{144}$; their coefficients are $15^2,150^2,12^2$. Each curve has a rational point of order three given by $x=0$, with tangent meeting the curve there with multiplicity three. For good $p>5$ split in $K$, therefore, $3$ divides each group order over $\mathbf F_p$, while $p\equiv1\bmod3$. For large $p$, Hasse's bound implies that the only possible group order divisible by $p$ is $p$ itself. This proves
$$
                   p\nmid\# E_\nu(\mathbf F_p),
                \qquad \nu=1,\chi,\chi^{-1}.                            \tag{1}
$$
Here $E_\nu$ denotes the corresponding one of the three curves. At either study place of $K$, the residue degree in $A$ is one or three. In degree three the Frobenius on the cubic twists runs over the three cube-root multiples of either CM root, the conjugate roots occurring in inverse pairs. Hence
$$
               \#E(\mathbf F_{p^3})
                    =\prod_{\nu=1,\chi,\chi^{-1}}\#E_\nu(\mathbf F_p)
$$
in this case. All study completions of $A$ are unramified and nonanomalous.

On such a completion the $p$-primary completion of the points is consequently the formal group with logarithm lattice $p\mathcal O_{A_w}$ in the ordinary invariant differential. The formal group has no $p$-torsion in this unramified field and its logarithm is an isomorphism on the maximal ideal. Local Tate duality identifies the opposite singular quotient via the dual exponential with $p^{-1}\mathcal O_{A_w}$: the local trace dual has no different correction because the extension is unramified. In the split CM action the formal lattice is on the connected axis, and the singular coordinate is on the conjugate axis by the Weil adjoint. At the conjugate place of $K$ these roles are exchanged. Thus $p\exp^*$ supplies the integral singular coordinates on both axes, using all the study places. The full mod-$p$ local invariant groups for $E[p]$ vanish by (1) and its degree-three counterpart. This ensures that the finite coefficient identifications are the reductions of these lattices.

The study Euler product in [Kato's imprimitive comparison, Proposition 15.9](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=143) must include **both** split prime ideals. For $\nu$ let the two Frobenius eigenvalues be $\alpha_\nu,\bar\alpha_\nu$, of product $p$. The study contribution at the central argument is
$$
      (1-\alpha_\nu/p)(1-\bar\alpha_\nu/p)
            =\frac{p+1-a_p(E_\nu)}p
            =\frac{\#E_\nu(\mathbf F_p)}p .                              \tag{2}
$$
With the same Betti generator, rational differential, old smoothing and period as in [the cubic comparison](../notes/2026-12-11-the-fixed-cubic-robert-class-and-primitive-two-place-cups-at-all-sufficiently-large-inert-study-primes.md), Fourier inversion therefore gives singular coordinates of $z_\nu=e_\nu z_A$ equal to
$$
          u_p\,\#E_\nu(\mathbf F_p)\,\iota_w(x_\nu)
                         \quad(\nu=\chi,\chi^{-1}).                     \tag{3}
$$
Here $x_\nu=e_\nu x\in A^\times$ are the same fixed nonzero algebraic numbers from the complex imprimitive comparisons with the study factors omitted. The two projections of the unit $u_p\in\mathcal O_{K,p}^{\times}$ correspond to the two integral CM markings; the subscript $w$ includes the appropriate CM coefficient embedding. The old Euler and smoothing factors and the nonzero central values of the two fixed rank-zero companions are already included in $x_\nu$. The integers in (2) depend on $\nu$ and $p$. Their being rational and $p$-adic units after multiplication by $p$ is what is used here.

On each axis the singular coordinate of each of the two columns is primitive, by (1), (3) and exclusion of the finitely many prime divisors of the fixed $x_\nu$. The two distinct cubic eigencomponents therefore split off jointly modulo the full usual group, on both axes at every $p^a$. The full relaxed global line in either nontrivial cubic component and axis has rank one: the corresponding usual group vanishes for these large $p$ by the fixed rank-zero CM theorem, the finite-coefficient local $H^2$ gates vanish as above, and Poitou–Tate followed by the Euler characteristic over $K$ gives the assertion with reduction at every order. All old local finite groups at the remaining fixed places are zero after increasing the finite exceptional set.

## Reflection and descent on the split coefficient ring

The fixed scalars $d_\nu\in K^\times$ chosen in the reflection calculation satisfy $c(d_\nu x_\nu)=d_\nu x_\nu$. Complex conjugation exchanges the two ordinary axes. Since each factor $\#E_\nu(\mathbf F_p)$ is rational, (3) and the rank-one detection imply that $z_\nu^+=u_p^{-1}d_\nu z_\nu$ is again $c$-invariant. The relative change of the two native markings is independent of $p$.

The full Cartan now has two factors. Inertia at $\pi$ fills the units of the connected factor by ordinary local CM and acts trivially on the étale factor, and inertia at $\bar\pi$ supplies the other factor. In particular their combined image is the full Cartan at every precision, even over $A$ which is unramified at both places. Any subextension of the full CM division field unramified at both study places is trivial over $K$. Central scalar $2$ still separates the cyclotomic unit radicals, of conjugation weight $4$, from the two Tate translation factors, of weight $2$ under this scalar. The separate Cartan factors distinguish the two Tate characters from each other. This gives the same joint first-order translation conclusion as in the inert coefficient calculation: on each factor the annihilator of the translation group is zero by restriction and the central scalar, and finite linear duality gives the whole dual; interpolation on one factor does not constrain the other. Fixed old degree prime to $p$ and the abelian next Cartan digits do not change this argument.

Write $b=p^a$, $R=\mathbf Z/b$, $T_b=E[b]$, and choose a marked inert auxiliary $q$ with rational Frobenius acting as $c$ on $A$, on $T_b$ and on the old ray, and $q\equiv-1+b\bmod pb$. It can be chosen with its square splitting the required $S_A$-unit radicals since the next determinant digit in the split Cartan is the sum of the two free digits. The $c$-fixed part of $R\times R$ is the diagonal and the anti-fixed part is its multiple by $\delta=\sqrt{-3}$. For an invariant column the square-Frobenius variation is $v+c v$, surjective onto the real Tate line. Thus the two actual normalized Robert evaluations may be set equal to the same real basis without imposing an evaluation on any usual class.

At the $c$-fixed place of $A$ above $q$ the primitive one-place character $\eta$ exists under the stated unit and principalizer prescriptions, and $c\eta=-\eta$ as before. Set
$$
   X_q=\operatorname{Cor}_{A/K}\big((z_\chi^+-z_{\chi^{-1}}^+)\cup\eta\big).
$$
The two constituent cups have identical primitive local readings at the sole prime above $q$ and zero readings elsewhere. Their difference is locally zero and its multiple by $\delta$ descends to the actual rational $T_b$ coefficient. At the old set let $Y_a^+$ be the rational strict group for $T_b$. Over $K$ the strict group equals $Y_a^+\oplus\delta Y_a^+$ by quadratic descent: this applies to split as well as inert CM coefficients. The first readings are uniform $l\in\operatorname{Hom}_{R}(Y_a^+,R)$. The secondary readings on $\delta\ker l$ vary by $2 e(1,v(y))$ under the same square of a commutator perturbation as for inert $p$. The real basis $1$ is primitive on both split axes; for example pairing it with $\delta$ gives a primitive scalar since $p>3$. The full product Cartan supplies all $R$-linear functionals on the anti-fixed strict part. The true zero density is consequently
$$
 D_a=|Y_a^+|^{-2}\sum_{l\in\operatorname{Hom}_R(Y_a^+,R)}|\operatorname{im}l|,
 \qquad D_1=\frac{1+(p^r-1)p}{p^{2r}},\quad r=\dim_{\mathbf F_p}Y_1^+ .
$$
The limiting exponent and constant in (2) of the reflection calculation are unchanged. In particular an infinite usual primary group implies $D_1<p^{-2}$ at these split study primes as well.

## A single ordinary axis suffices for the norm ideal

At $a=1$ take $B=K(E[p])$, $M=AB$, and let $h:E[p]\to\mu_p$ be a nonzero additive functional supported on the $\pi$-axis. Its Cartan character on the space of such functionals is $\det(\psi)/\psi_\pi=\psi_{\bar\pi}$. For $x=z_\chi^+-z_{\chi^{-1}}^+$ take the cyclic degree-$p$ extension $L_h/M$ cut out by $h(x)$ and the ideal $C_h$ of the fixed-field norm computation. Form
$$
         J=N_{L_h/B_{\bar\pi}} C_h,\qquad B_{\bar\pi}=K(E[\bar\pi]).
$$
Then
$$
   X_q=0\quad\Longleftrightarrow\quad[J]=0
                 \ \text{in }\mathrm{Cl}_{B_{\bar\pi},S_0\cup\{q\}}/p .        \tag{4}
$$
Indeed the strict group of $A$ still has only its base cubic constituent, so restriction to $M$ transports the original strict class with only a factor $3$. Contracting with $h$ detects the entire $\pi$-component. If it vanishes, $cX_q=-X_q$ forces the contraction with $ch$ to vanish as well; the two functionals are supported on opposite axes and span the dual. The scalar class of $N_{L_h/M} C_h$ is invariant under the cubic group over $B$ and under the kernel of $\psi_{\bar\pi}$ in the full Cartan. Norm to $B_{\bar\pi}$ followed by extension therefore multiplies the class by $3(p-1)$, prime to $p$. This proves (4). Choosing the other pure functional interchanges the two division fields.

Here $B_{\bar\pi}$ has degree $p-1$ over $K$ and is unramified at $\pi$. In the faithful $\psi_{\bar\pi}$-part of its ordinary mod-$p$ class group all prime divisors above $S_0$ already have zero projection. At $\bar\pi$ inertia is full, and at $\pi$ the unramified unit root is different from $1$ modulo $p$ by (1). At $2,3,5$ the fixed CM character has nontrivial finite inertia (its original conductor has support at all three), and at the good ideal $(11)$ its Frobenius is $-11$. For all sufficiently large $p$ these actions remain nontrivial. A permutation module on the primes over any one such place contains the faithful character only if it is trivial on the stabilizer. Thus one can use the full ordinary class group in (4), quotienting in that block just by the prime classes over $q$.

The degree $2(p-1)$ over $\mathbf Q$ is minimal for detecting this constituent by ordinary norms to a subfield of $B$. In the split normalizer a vector supported on one axis has stabilizer of order $p-1$, while a vector supported on both axes has stabilizer of order at most two. Semisimplicity and restriction followed by norm identify the visible part with subgroup invariants. An arbitrary proper subfield with smaller degree therefore detects none of this constituent by its ordinary norm.

Finally the bounded-order condition for the fixed anti-real cubic unit at $q=dn-1$ only used the primitive one-place ray, and hence applies to both kinds of study prime in this native construction. In the several-place calculation there are three fixed anti-invariant $S_A$-unit rows before adding the study primes. A split study prime contributes one exchanged pair of places if its Frobenius in $A/K$ has order three, and three exchanged pairs if it splits completely. There are accordingly at most six rows, giving uniform cutoffs seven for one character and thirteen for two crossed arrays supported where both actual readings are units. These finite-module statements do not show that bad usual primary groups force a primitive one-place character when its fixed-unit obstruction is nonzero.