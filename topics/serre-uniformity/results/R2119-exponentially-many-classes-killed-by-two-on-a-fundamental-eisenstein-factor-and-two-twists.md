# Exponentially many classes killed by two on a fundamental Eisenstein factor and two twists

Assume $p>67$, $p\equiv2\bmod3$. Let $f$ be a weight-two form of exact level $2p^2$, trivial character, split Steinberg at two, with the fundamental cuspidal type at $p$ and the Eisenstein congruence at the specified place over $p$ as in [the global trace comparison](R2119-a-positive-proportion-of-nonprimitive-dyadic-slopes-on-every-large-fundamental-eisenstein-factor.md). Put $F=K_f$, $d=[F:\mathbf Q]$ and take a $\mathbf Q$-isogenous model $A$ with integral $\mathcal O_F$ action as in [the split Steinberg rank bound](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md). For $D=1,-1,-2$ let $A^{(D)}$ be its quadratic twist, with $D=1$ denoting $A$ itself.

**Theorem.** For each of these three varieties,
$$
 \begin{array}{ll}
  \dim_{\mathbf F_2}\mathrm{Sha}(A^{(D)}/\mathbf Q)[2]\ \ge d/4
       &\text{if }p\text{ splits in }\mathbf Q(\sqrt{-2}),\\[2mm]
  \dim_{\mathbf F_2}\mathrm{Sha}(A^{(D)}/\mathbf Q)[2]\ \ge 0.0015\,d
       &\text{if }\log p>10^7 .
 \end{array}                                                               \tag{1}
$$
We write $\mathrm{Sha}$ for the Tate–Shafarevich group. In particular these are lower bounds on finite groups of classes killed by two; finiteness of the whole Tate–Shafarevich group is unnecessary. The model with integral coefficient action matters here.

If $p$ is inert in $K_0=\mathbf Q(\sqrt{-2})$, put $g=\Theta(1+\sqrt{-2})+\Theta(1+\sqrt{-2})^{-1}$ for the primitive character of the local type and $a=a_3(f)$. A more precise lower bound valid without the large threshold is
$$
       \frac14\sum_{\lambda\mid2}[F_\lambda:\mathbf Q_2]\,
                       \max(0,1-v_\lambda(a-g)),                            \tag{2}
$$
with $v_\lambda(2)=1$. In particular for $[\mathbf Q(g,a^2):\mathbf Q(g)]\ge1000$ the bound exceeds $0.025d$ by [the simultaneous trace estimate](R2119-simultaneous-nonprimitive-slopes-for-the-full-frobenius-fixed-locus.md), §3.

## 1. Measuring failure of an invariant quadratic form

Fix $\lambda\mid2$, $R=\mathcal O_{F_\lambda}$, uniformizer $\varpi$, ramification index $e$ and residue degree $f_\lambda$. Write $T$ for the free rank-two component of the Tate module of $A$. Its determinant is cyclotomic. At $p$ choose a tame inertia eigenbasis over a finite scalar extension, with eigencharacters given by the primitive type $\Theta,\Theta^{-1}$. The two eigenvalues on a generator differ by a unit because the odd part of $p+1$ is divisible by three. The splitting is integral and Frobenius at $p$ exchanges the lines, as in §1 of the global trace comparison. In particular residual inertia has no fixed vectors.

Use a finite extension of valuation rings $S/R$, enlarged as needed below, always normalizing $v(2)=1$. Put $S_b=S/\{v\ge b\}$ for positive $b\le1$. In the eigenbasis put $Q(X,Y)=XY$ and denote its polar pairing in characteristic two by $B$. Define $s\in[0,1]$ to be the minimum valuation, truncated at one, of the coefficients of
$$
                      Q(\rho(h)^{-1}v)-Q(v),\qquad h\in G_{\mathbf Q},
$$
where $\rho$ acts on $T$ and $v$ here denotes a vector. Modulo $2$ these differences have only square terms since the determinant is one there.

If $s>0$, the representation over $S_s$ is monomial. Indeed an invertible matrix preserving $XY$ over this local ring is diagonal or anti-diagonal, as is seen by setting the coefficients of $X^2,Y^2$ to zero and using the unit determinant. The permutation of the two lines is nontrivial by Frobenius at $p$. Its field $K$ is unramified outside two: the inertia at $p$ is diagonal and the other odd primes are good. Hence
$$
                           K=\mathbf Q(\sqrt{-2}),\ \mathbf Q(i)
                                      \ \text{or}\ \mathbf Q(\sqrt2)
$$
and $p$ is inert there.

At two the split toric line has cyclotomic action and is fixed modulo $2$. A primitive generator has both coordinates units since the dyadic decomposition group contains an element of the exchanging coset. Thus the diagonal characters over $G_K$ are trivial on the entire decomposition group at the dyadic prime of $K$. They are unramified away from $p$ at finite places of $K$, and determined on tame inertia there by the primitive type.

The real case is impossible. Modulo the maximal ideal the ray character is trivial on signs and must kill the unit $1+\sqrt2$ by reciprocity. On $\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$ its order is the odd part of $p+1$. For $p$ inert in $\mathbf Q(\sqrt2)$ the two-part of $p+1$ divides four. Thus $(1+\sqrt2)^4=17+12\sqrt2$ would be rational modulo $p$, impossible.

For the two imaginary fields the class number is one, so the diagonal characters over $S_s$ are given by the type on generators prime to $p$, up to inversion. This is the ray reciprocity calculation in §1 of the global trace comparison. For $K=\mathbf Q(i)$ the generator $1+i$ at two has projective order four modulo $p$: its square is $2i$, its fourth power $-4$. Its primitive type value differs from one by valuation $1/2$. Triviality at two therefore forces $s\le1/2$. For $K=K_0$, taking the trace at a prime generated by $1+\sqrt{-2}$ gives
$$
                            v_\lambda(a-g)\ge s .                            \tag{3}
$$

## 2. A cocycle retaining half the precision

Only $s<1$ requires a construction. Enlarge $S$ to contain square roots of the two pure-square coefficients of each difference modulo $2$, using any lifts. Only finitely many values occur by continuity. Also include $2^{1/4}$ and the square roots needed for the finitely many basis changes below. Squaring into $S_1$ is injective from $S_{1/2}$, and these choices guarantee existence of the roots used. There is a unique vector $c(h)$ over $S_{1/2}$ satisfying, in $S_1$,
$$
                   B(c(h),v)^2=Q(\rho(h)^{-1}v)-Q(v).
$$
This is a continuous cocycle: the difference for $h h'$ is the sum of that for $h$ and that for $h'$ evaluated on $\rho(h)^{-1}v$, and the action preserves $B$. Replacing $Q$ by the product in another symplectic basis changes $c$ by a coboundary, since two refinements with the same polar pairing differ by a square of a linear form after enlargement. One may always rescale the second member of a chosen basis to have determinant one.

By construction $c$ is zero on inertia at $p$, and its minimum coordinate valuation is $s/2$. No nonzero scalar multiple as a function can be a coboundary: a bounding vector would be fixed by that inertia, whose generator minus the identity is invertible. Put
$$
         c'=\begin{cases}2^{1/4}c&s=0,\\ c&0<s<1.\end{cases}
$$
Its cohomology class has annihilator over $R$ given by the elements of valuation at least
$$
                 L=\begin{cases}1/4&s=0,\\(1-s)/2&0<s<1.\end{cases}          \tag{4}
$$
As the coefficient module is killed by two, all three quadratic twists have the same action on it.

## 3. Local conditions for all three twists

We explain the local Kummer conditions with the extended coefficients. As a finite $R$-module write $S_{1/2}$ as a sum of $R/\varpi^{k_i}$ by elementary divisors. Here $k_i\le e$. We require the Kummer condition after projection to each of these summands, identifying $T/\varpi^{k_i}T$ with the corresponding torsion via the local divisible module. This condition is independent of the chosen decomposition by functoriality. One can use an element of $\mathcal O_F$ of the prescribed valuation and take its $\lambda$-part to realize the Kummer sequences.

At odd primes other than $p$ the cocycle is unramified in its original basis. These primes are good for all three varieties, and the local Kummer condition is the unramified subgroup by smooth reduction and Lang's theorem. At $p$ an inertia-trivial cocycle has zero class since there are no inertia invariants. At the real place, if $s>0$ conjugation exchanges the two lines modulo the residue field by the imaginary-field conclusion in §1. One vector and its conjugate then form a basis, and the regular module for the order-two group has zero first cohomology. If $s=0$, choose a primitive eigenvector for eigenvalue one and complete to a symplectic basis. Conjugation has matrix
$$
                              \begin{pmatrix}1&u\\0&-1\end{pmatrix}
$$
since the determinant is $-1$. In this basis $c$ there is represented by the vector $(\sqrt u,0)$ in $S_{1/2}$, with square root read modulo $2$. If $v(u)\ge1/2$, multiplication by $2^{1/4}$ kills it. Otherwise $1/4+v(u)/2\ge v(u)$ and the product is in the image of conjugation minus one. Thus $c'$ is locally zero at infinity.

At two the split toric uniformization gives a saturated rank-one toric submodule and a rank-one period quotient over $R$. In a compatible symplectic basis the matrices are
$$
            \begin{pmatrix}\chi_{\rm cyc}(h)&q_h\\0&1\end{pmatrix}.
$$
Write $q$ for the Kummer class of the period, in the pro-two completion of $\mathbf Q_2^\times$ tensored with $R$. One may equivalently define it by the upper-right cocycle in this basis. Modulo $2$ the refinement cocycle is the toric class with coefficients the square roots of those of $q$ in a rational squareclass basis. Indeed over $S_1$ the displayed matrices are unipotent, giving $Q(h^{-1}v)-Q(v)=q_h Y^2$. The root operation is additive at the indicated precision. We denote this toric class over $S_{1/2}$ by $\sqrt q$.

Every such toric class maps into the untwisted Kummer subgroup. This follows by mapping the Kummer sequence of the split torus to that of the abelian variety by uniformization, taking the $\lambda$ component. For a twist by $D=-1,-2$ it suffices that the toric class be a norm from $\mathbf Q_2(\sqrt D)$ modulo the line generated by $q$. Indeed over the quadratic extension it is the original split uniformization. Corestriction of a toric Kummer class is Kummer for the twist and on these torsion coefficients corestriction is the usual norm, since the twisting sign is trivial on them. The line generated by $q$ maps to zero in the full torsion cohomology by the connecting homomorphism from the period quotient. These assertions hold on the extended module by projection onto the cyclic $R$-summands, or by scalar linearity from the toric Kummer sequence.

Write $b_D$ for the additive Hilbert pairing of $q$ with $D$, extended by coefficients to $S_1$. The norm condition on the class of $c'$ modulo $q$ is precisely that
$$
                      \alpha\sqrt{b_D}\in b_D S_{1/2},\qquad
                  \alpha=2^{1/4}\ (s=0),\quad \alpha=1\ (s>0).
$$
Indeed the kernel of the Hilbert functional on rational squareclasses is the norm subgroup and tensoring this linear condition over $\mathbf F_2$ is exact. For $s=0$ this follows from the same valuation inequality as at infinity, using any lift of $b_D$. For $s>0$ the residual extension at two restricts trivially to the dyadic subgroup of $G_K$ and is nontrivial on the other coset, by the diagonal and exchange descriptions of §1. Thus $q$ modulo the maximal ideal is a nonzero scalar times the squareclass of $-1$ or $-2$ according to $K$. All pairings between these two classes, including their self-pairings, are nonzero over $\mathbf Q_2$ by the dyadic Hilbert symbol formula. Hence $b_D$ is a unit for either twist. This proves the local assertions.

## 4. Global size

The split Steinberg rank bound gives rank zero over $\mathbf Q$, $\mathbf Q(i)$ and $\mathbf Q(\sqrt{-2})$, since the two imaginary quadratic fields have one dyadic place and class number one. All three twists therefore have rational rank zero. None has rational $\lambda$-primary torsion by inertia at $p$. Consequently the $\lambda^{k_i}$-Selmer group of each identifies with the corresponding Tate–Shafarevich subgroup, by the Kummer sequence.

The components of $c'$ from §3 lie in these Selmer groups. By (4), one of the components has order as an $R$-module element of length at least $\lceil eL\rceil$, since the annihilator of a tuple is the intersection of its component annihilators. It therefore generates a subgroup killed by two of $\mathbf F_2$-dimension at least $f_\lambda\lceil eL\rceil$. This step does not count the degree of any auxiliary coefficient extension in the bound.

If $p$ splits in $K_0$, either $s=0$ or the Gaussian case gives $s\le1/2$, so always $L\ge1/4$. If $p$ is inert, (3) and the other two possibilities give
$$
                        L\ge\tfrac14\max(0,1-v_\lambda(a-g))
$$
with $L=0$ allowed when $s=1$. Summing over dyadic places, using $e f_\lambda=[F_\lambda:\mathbf Q_2]$, gives the split bound and (2). For inert $p$ the estimate on the trace loss itself in §§1–2 of the simultaneous trace estimate gives a weighted average of at least $0.006$ for $\log p>10^7$. This yields (1).

The argument forces large two-torsion in these groups. An exclusion of exceptional primes would require a further restriction on these classes or on the original points; no upper bound for the groups is assumed here.
