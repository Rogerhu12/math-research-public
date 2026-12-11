# Four actual fixed fields for either full auxiliary quartic type

**Proved.** Let $d\ge7$ be an odd auxiliary prime at which the actual projective marking gives $G=\operatorname {Gal}(D/\mathbf Q)=\mathrm{PGL}_2(\mathbf F_d)$. The argument works over any ground number field with this quotient. Let $U$ be the subgroup of translations, $T_s$ the split diagonal torus and $B=U\rtimes T_s$. Put $T=T_s$ if $d\equiv1\bmod4$ and let $T$ be a nonsplit torus if $d\equiv3\bmod4$. In each case choose a character $\xi:T\to\mu_4$ of exact order four. Write $N(T)=T\rtimes\langle s\rangle$, where the reflection $s$ inverts $T$, and set
$$
 H_4=\ker(\xi)\rtimes\langle s\rangle,\qquad
 H_2=\ker(\xi^2)\rtimes\langle s\rangle.
$$
Write $[H]=\mathbf Q[G/H]$ and $F_H=D^H$.

**Four-field identity.** If $V$ is the full quartic principal series or discrete series for the indicated torus, then its characteristic-zero character satisfies
$$
 V=\begin{cases}
 [H_4]-[H_2]-[T_s]+[B],&d\equiv1\bmod4,\\
 [T_s]-[B]-[H_4]+[H_2],&d\equiv3\bmod4.
 \end{cases}                                                    \tag{1}
$$
Each term is a permutation representation of an actual subgroup of the same marking. All coefficients have absolute value one. In particular $V$ has a rational realization: equality of complex characters makes $V$ itself a rational irreducible class of Schur index one, by the uniqueness of rational irreducible decompositions and the multiplicity one on the right.

## Proof of (1)

For any nontrivial additive character $\alpha$ of $U$,
$$
 \operatorname {Ind}_U^G\alpha=[T_s]-[B].
$$
Indeed the permutation representation of $B$ on its affine line is the trivial line plus $\operatorname {Ind}_U^B\alpha$, by Fourier decomposition on the translation group. Induce this identity from $B$ to $G$.

The action of $N(T)$ on $N(T)/H_4$ factors through the dihedral action on the four vertices of a square. Its functions decompose into the constants, the alternating function on the cyclically ordered vertices, and the two-dimensional summand $\operatorname{Ind}_T^{N(T)}\xi$. The first two functions give the two cosets of $H_2$. Induction to $G$ proves
$$
 \operatorname {Ind}_T^G\xi=[H_4]-[H_2].
$$
This identity holds for either choice of reflection class.

It remains to identify the difference of the two induced characters. The character of $\operatorname {Ind}_U^G\alpha$ is $d^2-1$ at the identity, $-1$ at every nontrivial unipotent, and zero at every nonidentity semisimple element. The character of $\operatorname {Ind}_T^G\xi$ is $|G|/|T|$ at the identity, vanishes off conjugates of $T$, and has value $\xi(t)+\xi(t)^{-1}$ at $1\ne t\in T$. The last formula includes the involution: there the two normalizer cosets give twice the same value. These are the standard rank-one split and nonsplit quartic character formulas. Subtracting in the two indicated orders gives dimensions $d+1,d-1$, respectively, and all the required values.

## Fixed-field consequences

Write $e_H$ for the coefficient of $[H]$ in (1). For any characteristic-zero finite-dimensional $G$-module $X$,
$$
        \dim\operatorname {Hom}_G(V,X)=\sum_H e_H\dim X^H.       \tag{2}
$$
Over a number field $F$ take a Galois extension with this marking, and any abelian variety $C/F$. Then the left side for $C(D)\otimes\mathbf Q$ is the same integral combination of the four Mordell–Weil ranks. For
$X=X_\ell(C/D)=\operatorname {Sel}_{\ell^\infty}(C/D)^\vee\otimes\mathbf Q_\ell$
it gives the same formula in the four Selmer coranks. Restriction and corestriction identify invariants after tensoring with $\mathbf Q_\ell$; the kernels and cokernels in the finite-extension restriction map are killed by the extension degree, and the Selmer groups in question are cofinitely generated. The argument also works after any further fixed base extension by restricting (1) and applying Mackey, with all factors of the resulting étale algebras counted.

For a self-dual geometric parameter $M$ over the ground field, Artin formalism gives
$$
 L(M\otimes V,s)=\prod_H L(M/F_H,s)^{e_H},\qquad
 w(M\otimes V)=\prod_H w(M/F_H)^{e_H}.                         \tag{3}
$$
The Euler identity holds in the common half-plane of absolute convergence and then wherever the factors have meromorphic continuation. The root-number identity holds for the products of the local constants. In particular, if $\ell$-parity is known for $C$ over all four fields, (2) and (3) give
$$
 (-1)^{\dim\operatorname {Hom}_G(V,X_\ell(C/D))}
       =w(C\otimes V).
$$
For an elliptic curve admitting a ground-field rational $\ell$-isogeny, $\ell>2$, this hypothesis follows from Česnavičius's isogeny parity theorem over arbitrary number fields. The same implication applies after a base change over which the isogeny is defined, using the components of the four étale algebras there. To pass from Selmer coranks to Mordell–Weil ranks one still needs control of the divisible part of the corresponding Tate–Shafarevich groups.

## The local correction and the actual multiplicative primes

Let $M$ be symplectic of dimension $2k$ at a place $v$. Use the trace pullback of a local additive character for each completion of each $F_H$. Then
$$
 w_v(M\otimes V)=
   (\det V_v(-1))^k
   \prod_H\prod_{w\mid v}w_w(M|_{F_{H,w}})^{e_H}.             \tag{4}
$$
Indeed the induction formula gives a factor $\lambda_{F_{H,w}/F_v}^{\,2k}$. The square of the lambda constant is the determinant at $-1$ of its permutation representation, by local duality and the trivial-character root number. Taking the signed product gives (4). The determinant of $V$ can also be read from (1); in the nonsplit case it is the determinant square class $\epsilon_d=\chi_{-d}$, since a split involution has trace zero and $(d-1)/2$ is odd. In the split case the same determinant is $\epsilon_d=\chi_d$: a nonsplit involution has nonsquare determinant, trace zero, and $(d+1)/2$ is odd. Thus the correction in (4) equals one at all finite places away from $d$. At $d$ its value over $\mathbf Q$ is $\bigl(\frac{-1}{d}\bigr)^k$.

For a semistable multiplicative elliptic curve over $F_v$, the local product on the right of (4) has a direct interpretation. For split multiplicative reduction every factor contributes $-1$. For nonsplit multiplicative reduction precisely the places $w$ of even residue degree contribute $-1$. The signed exponents cause no ambiguity because these are signs.

There is an additional simplification if $C=E$ itself supplies the actual full $d$-marking. At a finite place $v\nmid d$ over $\mathbf Q$ with $v(j(E))<0$, put $m=-v(j(E))$. Then
$$
 w_v(E\otimes V)=
 \begin{cases}
   \epsilon_d(\operatorname{Fr}_v),
     & E\text{ has multiplicative reduction and }d\mid m,\\
   +1,&\text{otherwise}.
 \end{cases}                                                   \tag{5}
$$
To prove this, let $\eta$ be the quadratic splitting character of the potentially multiplicative curve, including the trivial case. The local parameter of $E$ is $\eta\otimes\mathrm{Sp}(2)$ in unitary normalization. Put $W=\eta V$. Deligne's monodromy factor and local duality give
$w_v(E\otimes V)=\det W(-1)\det(-\operatorname{Fr}_v\mid W^{I_v})$.
The first factor is one because $\dim V$ is even and $\epsilon_d$ is unramified. Projectively the Tate uniformization makes the inertia image in the marking trivial for $d\mid m$ and equal to $U$ otherwise: units admit $d$-th roots after unramified extension in residue characteristic prime to $d$. For ramified $\eta$, inertia contains an element trivial projectively and negative under $\eta$, since its two quotient orders are coprime; hence $W^{I_v}=0$. For unramified $\eta$ and trivial projective inertia, the determinant on the whole even-dimensional $W$ is $\epsilon_d(\operatorname{Fr}_v)$. For image $U$, the discrete series has no $U$-invariants. The principal series has two, with diagonal characters $\xi,\xi^{-1}$ of $B/U$: restriction to $B$ consists of these two lines plus $\operatorname {Ind}_U^B\alpha$, by the rank-one character formula already used above. Frobenius normalizes $U$ and belongs to $B$. The determinant on the two invariant lines is one. This proves (5).

## Rational rotation packets

The four-field formula is stable under tensor product with any integral combination of permutation characters, including every rational packet of original dihedral angles. More explicitly, let $\langle t\rangle\rtimes\langle s_0\rangle$ be the original dihedral group, $t$ of order $n_0$. For $m\mid n_0$ let $P_m$ be the permutation representation on the cosets of $\langle t^m,s_0\rangle$. For $n>2$ dividing $n_0$,
$$
 \mathcal A_n=\sum_{m\mid n}\mu(n/m)P_m
   =\bigoplus_{a\in(\mathbf Z/n)^\times/\{\pm1\}}
                 \operatorname {Ind}_{\langle t\rangle}^{\langle t,s_0\rangle}
                       (t\mapsto e^{2\pi i a/n}).
$$
Indeed $P_m$ is the dihedral action on functions on a cyclic $m$-gon; its Fourier modes are exactly the characters of order dividing $m$, with inverse pairs interchanged. Möbius inversion gives the identity. A one-dimensional quadratic angle is the difference between its two-coset representation and the trivial line. Pull these identities and (1) back to the actual compositum of markings. The tensor product of permutation modules is the permutation module on the product of their sets; its orbits give genuine fixed fields, even if the markings intersect. Thus (2) and (3) apply integrally to $\mathcal A_n V$ or $A V$ for a real scalar $A$. For $n>2$ the conclusion counts the entire displayed rational packet.
