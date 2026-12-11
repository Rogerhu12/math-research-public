# A total slope bound for all embeddings over a fixed fundamental type

Use the notation of [the simultaneous slope theorem](R2119-simultaneous-nonprimitive-slopes-for-the-full-frobenius-fixed-locus.md) for a split fundamental Eisenstein form $f$, with coefficient field $F$. Thus $b_\lambda$ is the minimum valuation of the fine slopes for **all** Frobenius-fixed nonsplit normalizer markings, truncated above at one, and $B$ is the average with local degree weights. Put $E=\mathbf Q(\zeta_{p+1})^+\subset F$, $K=\mathbf Q(\sqrt{-2})$, and normalize $v(2)=1$.

**Theorem.** For every $\nu\mid2$ of $E$ one has
$$
                 \sum_{\lambda\mid\nu}
             [F_\lambda:E_\nu](1-b_\lambda)\le 1.                     \tag{1}
$$
In particular
$$
             b_\lambda\ge1-\frac1{[F_\lambda:E_\nu]},\qquad
             B\ge1-\frac1{[F:E]}.                                    \tag{2}
$$
If $p$ splits in $K$, all $b_\lambda=1$. If a single fine slope is a unit, the system at that embedding is the exceptional CM system of [the sign comparison](R2119-opposite-steinberg-signs-and-the-ramification-module-at-two.md), with exactly one split lift and no nonsplit lift at the specified type. At every other embedding over the same type all the indicated slopes are divisible by two.

In (1) one may even sum over distinct split fundamental Eisenstein newform orbits, taking each orbit once. No large lower threshold on $\log p$ is needed. The bound from [the trace argument](R2119-simultaneous-nonprimitive-slopes-for-the-full-frobenius-fixed-locus.md) is still useful at relative degree one.

## 1. Specializing each slope to a ramification point

For $b_\lambda<1$ the Frobenius-pairing argument of §§1–2 of [the even slope theorem](R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking.md) applies at a minimizing marking. Thus $p$ is inert in $K$ and we are at the exceptional residual system. Fix an embedding of $E$ inducing $\nu$. For this type the exceptional residual system is unique, since the odd ray character is fixed up to inversion. Use the curve $Y$ and the quotient $C=J_Y/\pi^*J_{Y/w_2}$ of [multiplicity one](R2119-multiplicity-one-at-the-dyadic-ramified-cm-system-with-binary-level.md). Here $\pi$ is the involution quotient, and we write $r$ for the map forgetting the binary line.

Each marked special annulus in question contains a fixed point $P_e$ of discriminant $-8$. To see this, take a CM lift with endomorphism $\sqrt{-2}$ and potentially good reduction, and identify the geometric special fiber with $C_0:y^2+y=x^3$ over $\mathbf F_2$. The reduced endomorphism is purely inseparable of degree two, hence $g\Pi$ for an automorphism $g$ and the two-power Frobenius $\Pi$. Projectively it is conjugate to $\Pi$ by a special automorphism. Indeed on the four three-lines the projective automorphisms are $A_4$, and $\Pi$ is a transposition by its polynomial $X^2+2$ modulo three. The odd permutation $g\Pi$ squares to one, so is likewise a transposition and conjugate under $A_4$. This gives the claimed projective conjugacy on all prime-to-two tags: the two degree-two maps after identification differ by a special automorphism acting trivially on the three-lines, hence by a sign. Lift any $\Pi$-fixed marking $e$ by prime-to-two specialization. With the binary line $\ker\sqrt{-2}$ this gives the required fixed point by §1 of the sign comparison.

In the fine parameter $z$ there, the unique nonzero kernel point has valuation $1/2$. Indeed the formal series for the endomorphism has linear coefficient of valuation $1/2$ by squaring, quadratic coefficient a unit by purely inseparable reduction and integral higher terms. This gives the assertion by the Newton polygon after removing the identity. The fine slope $M(e)$ is defined using
$$
                        B(P)=\varphi([3P-r^*r(P)]).
$$
On the fine annulus the torus lift has valuation vector an integral constant plus $M(e)v(z)$ before coefficient projection. The constant is integral because the family, markings and lift are defined over an unramified extension as in §1 of the even slope theorem. Thus the valuation vector of $B(P_e)$ modulo the integral cocharacter lattice is $M(e)/2$. This makes sense independently of the lift since periods of the split torus have integral valuations.

Let $P_0$ be the canonical CM marking for the same discriminant, rational by the sign comparison. Its $B$-image is rational torsion by the [rank bound](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md), of odd order since inertia at $p$ leaves no two-torsion fixed. In particular its valuation contributes zero in the two-primary part. As $\varphi$ kills the old term and the plus subvariety,
$$
               B(P_e)-B(P_0)=3\varphi([P_e-P_0])
$$
comes from $C[2]$, since twice a ramification difference is a pullback. In the chosen integral cocharacter coordinate its valuation reads $M_\lambda(e)$ modulo two, identifying $\tfrac12 R/R$ with $R/2$ by multiplication by two, $R=\mathcal O_{F_\lambda}$. This valuation map on two-torsion is integral and coefficient-linear: double any lift to get a period and take its valuation modulo twice the cocharacter lattice. It need not be injective.

## 2. The rank-one image and its exterior powers

Use the scalar extension and the ring $\mathcal O$ of §3 of the sign comparison. Inside $C[2]$ the ramification differences span the image of $D$ of (4) there. Indeed $C[2]$ is $L/(2L+L^+)$, and the image of $\ker(1+w_2)$ on $L/2$ is its quotient by $L^+/2$. In the explicit even-subset description, the correcting pullback disappears on passing to $C$. This also shows that the module of those differences is stable under all good operators.

By multiplicity one each of the two inertia lines of the Tate module of $C$ is free of rank one over $\mathbb T^-$. The latter is finite free over $\mathcal O$, and its embeddings over the specified type are exactly the split lifts in this residual system. Choose bases related by Frobenius at $p$. On one line the ramification module is generated over $\mathcal O/2$ by a single element $z$ of $\mathbb T^-/2$, by the regular-orbit calculation of the sign comparison. On the other line the same $z$ works since Frobenius exchanges the two lines and commutes with Hecke. For any integral lift $\tilde z$ the image of multiplication by $\tilde z$ modulo two is contained in the cyclic submodule generated by $z$. Thus every minor of size $j\ge1$ of its multiplication matrix over $\mathcal O$ is divisible by $2^{j-1}$. Indeed each column is a multiple of the same lift plus twice an integral column.

Write $z_i$ for the characteristic-zero values of $\tilde z$ under all the embeddings. Since the $j$-th exterior power divided by $2^{j-1}$ is integral, every product of $j$ different indexed values has valuation at least $j-1$. Using all indices with $v(z_i)<1$ gives
$$
                       \sum_i\max(0,1-v(z_i))\le1.                  \tag{3}
$$
Every projection to an integral quotient lattice at embedding $i$ sends the two coordinates of the ramification module into $z_i$ times that lattice modulo two, by Hecke equivariance. In detail, the map out of each free line is evaluation times the integral image of a basis vector. We can extend scalars to compare the given unramified base and the coefficient completion. The valuation map in §1 therefore gives $b_i\ge\min(1,v(z_i))$. This argument applies to the actual integral map, without requiring its image to generate the target lattice. Embeddings outside this one residual system have $b_i=1$ by §1. Each $\lambda$ contributes $[F_\lambda:E_\nu]$ embeddings with unchanged valuations. This proves (1)–(2) and the combined bound.

Finally, if any slope is a unit, $z$ maps to a unit at that embedding. Since $\mathbb T^-$ is local, $z$ generates $\mathbb T^-/2$ as an ideal. The cyclic ramification module on this line is thus the entire reduction, forcing $\mathcal O$-rank one. The sign comparison now gives zero opposite-sign lifts.
