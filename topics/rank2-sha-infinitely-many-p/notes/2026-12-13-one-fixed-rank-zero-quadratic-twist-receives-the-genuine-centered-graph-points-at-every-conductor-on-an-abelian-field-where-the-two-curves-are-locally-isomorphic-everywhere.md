# One fixed rank-zero quadratic twist receives the genuine centered graph points at every conductor on an abelian field where the two curves are locally isomorphic everywhere

Let $A:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. There exist a **single** quadratic twist $B/\mathbf Q$ of analytic rank zero, a quadratic extension $D/K$ defining the twist over $K$, a finite set $S$ of rational primes and an abelian extension $F_\infty/K$ with the following properties.

1. The quadratic field $DF_\infty/F_\infty$ is nontrivial and splits at **every finite place** of $F_\infty$. The curves $A,B$ are therefore isomorphic over every completion there, although $\operatorname{Hom}_{F_\infty}(A,B)=0$.
2. For every $\ell\notin S$, their full integral Tate modules are isomorphic as $G_{F_\infty}$-modules. The isomorphism is the exchange of CM coordinates, or coefficient conjugation in the nonsplit case.
3. At every conductor $N>2$ supported on the good strong split primes outside $S$, let $L_N=K((\psi_A/\bar\psi_A)\bmod N)$ be the genuine graph field. The field $F_N=K(\epsilon_D(\psi_A/\bar\psi_A)\bmod N)$ lies in $F_\infty$. The centered original numerator
$$
     Y_N^0=2\sum_{a\in(\mathbf Z/N)^\times}[a]\sigma_{a^{-1}}X_N
                         -[N]\operatorname{Tr}_{L_N/K}X_N
$$
is a point of the **fixed** curve $B(F_N)$ under the one fixed twisting isomorphism over $D$. Its order modulo $[N]B(F_\infty)$ is exactly the original order modulo $[N]A(L_N)$. In particular at $N=p^b$ it is $p^{(b-\nu_p)_+}$, and on the infinite mixed semigroup of the [full conductor formula](2026-12-13-one-mixed-graph-on-the-original-curve-retains-every-prime-power-denominator-through-all-conductors-on-an-infinite-set.md) it is the product of these exact prime powers. Here $\nu_p=\infty$ is allowed.

The quadratic extension $DF_N/F_N$ at every such finite stage is already everywhere unramified. Thus the passage from the moving twist in the [genus-two gluing](2026-12-13-a-genuine-genus-two-jacobian-for-the-original-corrected-graph-point-splits-in-degree-twelve-over-the-graph-field-and-requires-degree-at-least-the-squared-conductor-over-its-index-two-subfield.md) to this fixed rank-zero curve introduces no finite ramification over the new graph fields.

## Choosing the curves and the one field

Choose a positive quadratic discriminant $d$ which is locally split at every rational prime of bad reduction or fixed old marking and at $2,3$, and such that $L(A^d,1)\ne0$. Such twists exist by the prescribed-local-character theorem of [Friedberg and Hoffstein, Theorem B](https://annals.math.princeton.edu/1995/142-2/p04), using the positive root number of the original rank-two curve and prescribing the trivial local character also at infinity. Take $B=A^d$, $D=K(\sqrt d)$, and let $\epsilon_D$ denote its quadratic character. A positive nontrivial $d$ gives nontrivial $D/K$, ramified at a good prime since its defining rational quadratic field splits at the old primes. The quadratic twist of $B$ by $-3$ is $\mathbf Q$-isogenous to $B$ by the rational degree-three isogeny $E_c\to E_{-27c}$. The rank-zero theorem for modular elliptic curves therefore also gives rank zero over $K$. Enlarge $S$ to contain the old primes, $2,3$ and every prime dividing $d$.

Write $\psi_\ell$ for the CM representation on the free rank-one $(\mathcal O_K\otimes\mathbf Z_\ell)$-module $T_\ell A$ and $\rho_\ell=\psi_\ell/\bar\psi_\ell$. Let $M$ be the field of all these $\rho_\ell$ for $\ell\notin S$. The field $M$ is unramified above the primes dividing $d$ by good reduction and the exclusion of those residue characteristics. Hence $M\cap D=K$. Its Galois image contains the element $z$ equal to $-1$ in every projective coordinate. Here is the simultaneity check. Outside the excluded set the integral CM characters on any finite set of residue powers have full unit image jointly: prescribe a principal generator equal to one modulo the fixed Hecke conductor and taking the specified unit residues, and use the principal-ideal formula for the CM Hecke character. This argument suffices at prime powers of nonsplit as well as split primes. Prescribe the unit $\sqrt{-3}$ in all the specified coordinates; its ratio to its conjugate is $-1$. Compactness gives $z$ in the full image. All fields under consideration are abelian over $K$.

Let $\tau$ denote the nonidentity element in $\operatorname{Gal}(D/K)$. Set
$$
                F_\infty=(DM)^{\langle(\tau,z)\rangle}.
$$
Equivalently $F_\infty$ is determined by the entire collection of characters $\epsilon_D\rho_\ell$. One has $DF_\infty=DM$ and $[DM:F_\infty]=2$. For $g\in G_{F_\infty}$, $\psi_\ell(g)/\bar\psi_\ell(g)=\epsilon_D(g)$. On $T_\ell A$ the conjugation map $x\mapsto\bar x$ therefore intertwines $\psi_\ell$ with the coefficient action $\epsilon_D\psi_\ell$ on $T_\ell B$. On the other hand every geometric homomorphism between the two curves, after the twisting identification, is a CM endomorphism defined already over $K$. The nontrivial remaining quadratic character negates it. This proves the global nonisogeny assertion.

## Splitting at each finite place

At a place $v$ of $K$ split in $D$, its decomposition group in $DM/K$ cannot contain $(\tau,z)$. This includes every old bad place. At any other $v$ the curve $A$ is good, and $v$ is away from $2,3$. Choose a rational prime $\ell\notin S$ different from its residue characteristic, split in $K$, congruent to $3\bmod4$ and with $\operatorname{Nm}v$ a square modulo $\ell$. Such primes exist: require splitting in $K(\sqrt{\operatorname{Nm}v})$ and nonsplitting in $\mathbf Q(i)$. The first compositum does not contain $i$, since $\operatorname{Nm}v$ is a square or a rational prime different from $3$ (up to squares). Frobenius at $v$ in the projective mod-$\ell$ coordinate is
$$
                     \frac{\psi_A(v)}{\overline{\psi_A(v)}}
                       =\frac{\psi_A(v)^2}{\operatorname{Nm}v}.
$$
It is a square in the split coordinate $\mathbf F_\ell^\times$ and consequently has odd order. This coordinate is unramified at $v$. Every member of the local decomposition group projects to that odd subgroup, which excludes the coordinate of $z$. This works even at the primes ramified in $D$. Hence the decomposition group of $DM/F_\infty$ at every finite place is trivial. In fact each particular splitting is already detected in a finite intermediate extension depending on $v$. There are no real places.

## Placement and exact divisibility of the original points

On a finite split conductor outside $S$ one has
$$
        F_N=(DL_N)^{\langle(\tau,\sigma_{-1})\rangle}.
$$
The ramified places of $D/K$ and $L_N/K$ are disjoint: $D$ is split at old places and primes dividing $d$ divide neither $N$ nor the conductor of $A$. At every finite place the inertia in their compositum therefore excludes this diagonal element. This gives the asserted finite-stage unramified quadratic extension.

The identity $\sigma_{-1}Y_N^0=-Y_N^0$ holds exactly by replacing $a$ with $N-a$ in its ordinary integer coefficients. The point is fixed by the resulting twisted descent datum, so lies in $B(F_N)$. If a multiple of $Y_N^0$ has an ordinary $N$-division point on $B(F_\infty)$, it has one on $A(K^{\rm ab})$ after the fixed quadratic twist. Saturation for the original numerator gives exactly the original divisibility obstruction in $A(L_N)$, as in the mixed graph formula. Conversely if that multiple is $[N]Q$ over $L_N$, then $Q$ is unique there, since the diagonal CM scalar $-1$ fixes $L_N$ and $N$ is odd. Consequently $\sigma_{-1}Q=-Q$ and the same division point descends to $B(F_N)$. This proves equality of the orders, including after adjoining the whole $F_\infty$. Centering multiplies the original class by $2$, which is a unit at every study prime.

The local isomorphisms here come from the fixed quadratic twist and preserve the CM lines; the simultaneous global Tate-module maps exchange them. The existence of both kinds of compatibility does not identify the two usual Kummer conditions at a study prime or imply a nonzero original correction.