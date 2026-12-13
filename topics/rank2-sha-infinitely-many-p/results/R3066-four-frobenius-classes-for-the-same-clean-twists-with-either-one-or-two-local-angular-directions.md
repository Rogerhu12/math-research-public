# R3066 — Four Frobenius classes for the same clean twists with either one or two local angular directions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-four-frobenius-classes-for-the-same-clean-twists-with-either-one-or-two-local-angular-directions.md)。以下保留全部证明正文。

# Four Frobenius classes for the same clean twists with either one or two local angular directions

The two locally coincident angular towers in the [mixed-kernel construction](../notes/2026-12-13-two-separately-selmer-zero-towers-for-one-fixed-curve-and-the-full-rational-descent-in-their-mixed-kernel.md) can instead be made locally independent at the unique study-prime place. Both cases occur for the **same** fixed pair of elliptic curves, on positive-density sets. In the independent case the local reciprocity map has two independent residue coordinates and determines the conductor of every mixed character, including those of equal depth.

**Theorem.** For $A:y^2=x^3+225$ there are a fixed odd negative fundamental discriminant $D$, a fixed positive squarefree $\delta\equiv1\bmod8$, and a fixed modulus $M_0$, with $(D,\delta)=1$ and $(D\delta,30)=1$, such that for every $(d,e)\in\{1,-1\}^2$ a set of primes of natural density $1/(6\varphi(M_0))$ satisfies
$$
       \chi_D(p)=d,\qquad\chi_\delta(p)=e,\qquad
       S(A^\delta/\mathbf Q)=S(A^{Dp}/\mathbf Q)=S(A^{D\delta p}/\mathbf Q)=0 .
\tag{1}
$$
Here $S$ is the entire usual $p^\infty$-Selmer group, and the three twists appearing in (1) also have nonzero complex central value. The *fixed* twists by $D,\delta,D\delta$ have trivial $2$-Selmer group. Put $F^+=\mathbf Q(\sqrt\delta)$, $F_1=\mathbf Q(\sqrt{Dp})$, $F_2=\mathbf Q(\sqrt{D\delta p})$, $L=F_1F_2$, and take the two anticyclotomic towers and their degree-$p^i$ reflection fields $J_{1,i},J_{2,i}$ as before.

* For $e=+1$, $L$ has two places above $p$ with local inertia diagonal and antidiagonal, as in the mixed-kernel construction.
* For $e=-1$, $L$ has a single place above $p$. After base change to its completion the two angular towers are linearly disjoint, and local inertia is the *entire* global $\mathbf Z_p^2$. A product of characters of exact orders $p^i,p^j$ has exact local ring-class conductor exponent $\max(i,j)$ over the real quadratic base. This holds for all primitive choices even when $i=j$.

For both signs the fixed curve $B=A^\delta$ has zero usual $p$-Selmer on both entire separate towers and
$$
        S(B/J_{1,n}J_{2,m})[u_1,u_2]
                  \simeq \operatorname{Sel}_{p^{\min(n,m)}}(A/\mathbf Q).
\tag{2}
$$
The separated ranges of [rank-zero mixed trace varieties](../notes/2026-12-13-rank-zero-mixed-trace-kernels-in-native-wild-layers-with-exact-full-primary-orders-and-all-rational-descent-depths.md), their exact entire primary orders and all descent depths apply in both cases.

There is a *fixed* cuspidal weight-one dihedral theta form $g$ whose projective splitting field is $\mathbf Q(\sqrt D,\sqrt\delta)$, such that $L(A,\operatorname{ad}^0g,1)\ne0$. The four sets in (1) realize all four projective Frobenius classes of this form. The construction below also distinguishes the local representations of weight-one lifts for the *moving* biquadratic field $L$. In the full-inertia case their obstruction to an unramified quotient holds for every finite linear lift.

## Independent fixed marks

Apply the three-twist construction with parameters denoted initially by $D_0,\delta_0$. Here $\delta_0$ is the positive lifting prime of the two independent residual classes of $A$. We recall one local property of that construction. Every prime dividing $D_0$ splits in $\mathbf Q(\sqrt{\delta_0})$, and $D_0$ is a square at $\delta_0$. Before the final pair of simultaneous twists this follows because $\delta_0$ was chosen congruent to one on the entire $D_0$-ray, with $\delta_0\equiv1\bmod8$, and by reciprocity. If the final pair of primes in Mazur–Rubin Proposition 5.1 was needed, both signed radicands $-q$ were locally square at $\delta_0$. As $-1$ is a square modulo $\delta_0$, this implies $(q/\delta_0)=1$, hence $(\delta_0/q)=1$ by reciprocity. The same local conclusions follow at the end. Take $M_0=8\cdot30\,|D_0|\delta_0$.

Choose two different good primes $r,s$ away from $M_0$, congruent to $1\bmod M_0$, with Frobenius a three-cycle on $A[2]$, and with $s\equiv1\bmod r$. Such choices follow from Chebotarev since the abelian intersection of the two-division $S_3$-field with any of the indicated cyclotomic fields is just $\mathbf Q(\sqrt{-3})$. Put
$$
                        D=D_0r,\qquad\delta=\delta_0s.
$$
These are still the desired fundamental squareclasses. Each fixed curve appearing in the three-twist construction keeps its entire $2$-Selmer group when multiplied by either newly required mark. At $r,s$ the *full* local $H^1$ for $A[2]$ is zero, by the three-cycle and local duality. The local squareclasses are unchanged at the other old places, and the usual unramified condition holds at every remaining good place. This proves the asserted three simultaneous residual vanishings for the enlarged parameters. All primes of $D$ split in $\mathbf Q(\sqrt\delta)$ and all primes of $\delta$ split in $\mathbf Q(\sqrt D)$ by the preceding local property and the choice of $r,s$.

For the study primes require $p\equiv1\bmod M_0$, a three-cycle on $A[2]$, and independently require $(p/r)=d$ and $(p/s)=e$. Since $D_0,\delta_0$ already split at $p$ these give (1)'s two character values by reciprocity. The density is
$$
            \frac1{\varphi(M_0)}\cdot\frac23\cdot\frac12\cdot\frac12 .
$$
Only the fixed common quadratic subfield identified above enters this count. In twisting $A^D$ and $A^{D\delta}$ by $p$ the two marked prime places $r,s$ have identically zero $H^1$ even when $p$ is a quadratic nonresidue there. All other local conditions agree, so the two $2$-Selmer groups still vanish. The CM rank-zero converse of Burungale–Tian gives the genuine central nonvanishing, including for the fixed three twists. On the two moving curves, the complete rank-zero CM BSD formula over $K=\mathbf Q(\sqrt{-3})$ gives $\#\Sha(C/K)\ll_\eta p^{2+\eta}<p^4$ exactly as in the [three-twist estimate](../notes/2026-12-13-two-separately-selmer-zero-towers-for-one-fixed-curve-and-the-full-rational-descent-in-their-mixed-kernel.md). If their rational $p$-primary were nonzero the square-order condition and the $3$-isogeny with the $K$-quadratic twist would give a divisor $p^4$ over $K$. This proves (1). [Burungale–Tian](https://annals.math.princeton.edu/2026/203-1/p01), [Burungale–Flach](https://arxiv.org/abs/2206.09874).

For each of the two imaginary fields the pro-$p$ ring-class group at conductor $p^j$ is still cyclic of exact order $p^j$, since the fixed parameter times $p$ has class number $O(\sqrt p\log p)<p$ and the ramified quadratic local logarithm identifies the order filtration. The two Galois towers are globally disjoint over $\mathbf Q$ because their unique quadratic subfields differ.

## The full inertia and exact norm coordinates

If $e=+1$ the local calculation of diagonal and antidiagonal inertia goes through for both possible ramified quadratic completions of $F_1$. Assume now $e=-1$. Write
$$
  U=\mathbf Q_{p^2},\qquad \eta=\sqrt\delta\in U,\qquad
  \rho=\sqrt{Dp},\qquad L_w=U(\rho).
$$
Here $U$ denotes the unramified quadratic field and $\eta$ has trace zero. Its discriminant is a $p$-unit, so $(1,\eta)$ is an integral basis of $\mathcal O_U$. The two ground ramified quadratic fields in $L_w$ are $\mathbf Q_p(\rho)$ and $\mathbf Q_p(\rho\eta)$. Conjugation over $U$ sends $\rho$ to $-\rho$. The pro-$p$ quotient of local units by scalar $U$-units has integral coordinate
$$
                \lambda(z)=\frac{1}{2\rho}\log(z/\bar z)
                            =x+y\eta,\qquad x,y\in\mathbf Z_p .
\tag{3}
$$
The logarithm and exponential on the ramified principal units are inverse for $p>3$. The image of the order of conductor $p^k\mathcal O_U$ is $p^k\mathcal O_U$. Explicitly the residue coordinate of $1+(a+b\eta)\rho$ is $a+b\eta$. The uniformizer $\rho$ has rational square and gives no $p$-primary anti-invariant class.

Let $\lambda_1,\lambda_2$ use respectively $\rho,\rho\eta$ as the normalizing uniformizers in their quadratic fields. Local reciprocity and the norm maps give **exactly**
$$
 \lambda_1(N_{L_w/\mathbf Q_p(\rho)}z)=2x,\qquad
 \lambda_2(N_{L_w/\mathbf Q_p(\rho\eta)}z)=2y.                    \tag{4}
$$
The first norm is the sum of the two $U$-conjugates of $\lambda$ after logarithms. For the second norm the other automorphism changes sign on both $\rho$ and $\eta$; summing the logarithms gives $2\rho(\lambda-\lambda^\sigma)$ before dividing by $2\rho\eta$. Thus each coordinate in (4) is independently surjective at every depth, including on inertia. In character notation an order-$p^n$ additive character with labels $(a,b)$ pairs with $\lambda$ by $\operatorname{Tr}_{U/\mathbf Q_p}((a+b\eta/\delta)\lambda)\bmod p^n$. The two coordinates give an invertible residue pairing. In particular for $i=j=n$ any pair with at least one primitive coefficient is primitive at the single local place. This proves the claimed conductor law and local disjointness. At depth one the primitive characters up to rational Galois conjugacy are exactly $\mathbf P^1(\mathbf F_p)$, or $\mathbf F_{p^2}^\times/\mathbf F_p^\times$.

The unramified ordinary quotient at $L_w$ has Frobenius eigenvalue $\alpha_p^2$ on the residue field, where $\alpha_p$ is the $p$-adic unit root for $A$. Remove primes for which $a_p\equiv\pm1\bmod p$. The case $a_p=1$ is already impossible in our progression by rational three-torsion. The case $a_p=-1$ is a zero-density set: the CM Frobenius of trace $-1$ and norm $p$ gives $4p=1+3b^2$ with $b\in\mathbf Z$, so there are $O(\sqrt X)$ such primes up to $X$. Hasse's bound makes these the only cases for all large $p$. The resulting sets retain the displayed natural densities. The ordinary formal line has no residual invariants by tame inertia. The old-prime local fields vary in a finite list including the two possible nonsquare residues at the marked $r,s$. Removing their fixed finite torsion exceptions proves ordinary control as in the two-axis theorem. Taking the sign idempotents of the same global $\mathbf Z_p^2\rtimes(\mathbf Z/2)^2$ group gives (2) without a local correction in either case.

For the mixed trace theorem the algebraic determinant and trace lattices are identical constructions for the current $p$. Nonzero specialization on the first axis still follows from the definite Cornut–Vatsal theorem over $F_1$ and Nekovář's rational Selmer vanishing. In the analytic argument over $F^+$, the torus gives just one local tree when $e=-1$, of residue cardinality $p^2$. Use the spherical recurrence with Hecke polynomial $X^2-a_{p^2}^{\rm tr}X+p^2$, where $a_{p^2}^{\rm tr}=\alpha_p^2+(p/\alpha_p)^2$ is the Frobenius trace after unramified quadratic base change. Its unit root is $\alpha_p^2$. The local order stabilizers change by index $p^2$ on the outward ray; (4) identifies their two-dimensional pro-$p$ quotient with the full product tower. Ordinary regularization now uses one depth index, still giving a bounded measure on $\mathbf Z_p^2$. A high character on the first global axis is primitive locally by (4), and has nonzero period because its central value factors as the product for $A/F_1$ and $A^\delta/F_1$, both nonzero at high characters. The level of $A^\delta$ is $N_A\delta^2$ and is prime to $\operatorname{disc}F_1$. For the other $p$-ramification regime the same level statement holds. The two-variable minimum-term calculation from the mixed trace theorem thus applies to this bounded nonzero measure in global character coordinates. This proves the asserted nonzero complex centers on separated ranges together with the same finite-group formulas. [Cornut–Vatsal, Theorem 1.4](https://webusers.imj-prg.fr/~christophe.cornut/papers/part1.pdf), [local spherical test vectors](https://msp.org/ant/2017/11-2/ant-v11-n2-p01-s.pdf).

## Fixed and moving dihedral weight-one forms

The local square conditions above make $\delta$ a norm from $F_0=\mathbf Q(\sqrt D)$. Indeed $(D,\delta)_v=1$ at every odd divisor of $D\delta$ by the mutual splitting, at $2$ because $\delta\equiv1\bmod8$, and at infinity because $\delta>0$. The other odd primes have two unit entries. Hasse's norm theorem gives an $\alpha\in F_0^\times$ with $N\alpha=\delta$. The field
$$
             H=\mathbf Q(\sqrt D,\sqrt\delta,\sqrt\alpha)
$$
is dihedral of order eight. The last square root does not belong to the biquadratic field, since neither $\alpha$ nor $\alpha/\delta$ can be a square in $F_0$ by taking rational norms. Conjugation of $F_0$ interchanges the roots $\sqrt\alpha$ and $\sqrt\delta/\sqrt\alpha$. A lift fixing $\sqrt\delta$ and interchanging these two roots and a lift fixing $\sqrt\alpha$ and negating $\sqrt\delta$ are involutions whose commutator negates $\sqrt\alpha$. Induce from $F_0$ its quadratic character cutting out $\sqrt\alpha$. The resulting faithful irreducible dihedral representation is odd since complex conjugation is a noncentral reflection. The Hecke theta series is a cuspidal weight-one form $g$. Direct conjugation on the three trace-free lines gives
$$
                    \operatorname{ad}^0(g)=\chi_D\oplus\chi_\delta\oplus\chi_{D\delta}.
$$
Thus its adjoint twist of $A$ has nonzero complex central value, and its auxiliary $p$-primary Selmer vanishes outside finitely many fixed primes by the three rank-zero theorems. On primes unramified in $H$ the scalar case is exactly $(d,e)=(+,+)$, and the other three cases have Frobenius eigenvalue ratio $-1$, so are $p$-regular for $p>2$. These are the same primes at which (1) and (2) were proved.

For the moving pair replace $D$ by $Dp$. Its quaternion class equals $(p,\delta)$ since $(D,\delta)=1$. It vanishes when $e=+1$: at $\delta_0$ the study prime is a square, at $s$ one has $(p/s)=+1$, and at $p$ one has $(\delta/p)=+1$. For $e=-1$ the quaternion class ramifies at *exactly* $s,p$. The dyadic and infinite places again contribute nothing. Thus the preceding norm construction with the same two reflection conventions gives a moving dihedral lift exactly in the first regime. There the local quadratic character of $F_{1,p}$ obtained from its norm solution is unramified, since its radicand has norm $\delta$ a $p$-adic unit and hence is a local unit. Its induction to $\mathbf Q_p$ is the sum of an unramified character and its twist by the ramified quadratic character. It has an ordinary weight-one local quotient.

In the second regime every finite-image complex linear lift of the moving projective Klein group has irreducible local representation at $p$ and no unramified quotient, even after a character twist. The projective local decomposition group is Klein, its inertia is an involution, and Frobenius represents an independent involution modulo it. Diagonalize a lift $T$ of a tame inertia generator with eigenvalues $\lambda,-\lambda$. In the Klein subgroup of $\operatorname{PGL}_2$ an independent involution interchanges the two eigenlines; a lift of Frobenius conjugates $T$ to $-T$. The tame relation then gives $\lambda^{p-1}=-1$ up to a scalar of $p$-power order, because wild inertia is scalar and pro-$p$. In particular the order of the $2$-primary part of $\lambda$ is exactly $2^{v_2(p-1)+1}$. A local linear character has prime-to-$p$ inertia of order dividing $p-1$ and cannot remove this order. The eigenline interchange also independently proves irreducibility. This calculation concerns moving projective data. The fixed $g$ is unramified outside its own fixed conductor.

The [older doubly CM weight-one construction](../notes/2026-12-09-a-doubly-cm-weight-one-factor-in-the-hamilton-table-and-its-four-ordinary-branches.md) concerns a fixed Hamilton representation and its CM branches. Here the adjoint has precisely the three clean quadratic twists built by simultaneous $2$-descent, and the Frobenius classes are prescribed independently of vanishing of the moving study-primary groups. The rank-two Selmer class in the generalized Kato theory still needs independent nonvanishing. Its CM main conjecture for three common inducing fields cannot be applied using the two different imaginary quadratic fields in this construction. [Castella, Theorem A and its common-CM hypotheses](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf).
