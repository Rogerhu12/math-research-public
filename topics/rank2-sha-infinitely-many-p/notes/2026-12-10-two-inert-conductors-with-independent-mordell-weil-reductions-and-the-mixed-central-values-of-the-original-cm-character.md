# Two inert conductors with independent Mordell–Weil reductions and the mixed central values of the original CM character

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\ell=89$, $O=\mathcal O_{K,\ell}$ and $k=O/\ell\simeq\mathbf F_{\ell^2}$. Let $\psi$ be the Hecke character of $E/K$ of infinity type $(1,0)$ in the fixed CM marking. We use the *same two* rational generators $P_1,P_2$ as in the [single-conductor division-field theorem](2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md). Write $w\in\mathbf P^1(\mathbf F_\ell)$ for their nonzero projective row of localization at $\ell$. For a prime $q\equiv-1\bmod6\ell$ the unramified Kummer values of the two rational points on the squared Frobenius at $q$ form an $\mathbf F_\ell$-row in a common one-dimensional $\mathbf F_\ell$-space. When it is nonzero, denote its projectivization by $h_q$. Then $q\in\mathcal Q_-$ means exactly that this row is nonzero and $h_q\ne w$.

Choose two distinct primes $q_1,q_2\in\mathcal Q_-$ such that
$$
                              h_{q_1}\ne h_{q_2}.                    \tag{1}
$$
This is a condition in the fixed joint division field of the two original points; explicitly its test is a nonzero two-by-two determinant over $\mathbf F_\ell$. For any fixed admissible $q_1$, the relative density of the permitted $q_2$ in every fixed invertible progression inside $-1\bmod6\ell$ is $(\ell-1)^2/\ell^2$. Indeed all $\ell^2$ vectors in $\mathbf F_\ell^2$ are equally likely before projectivizing, and we remove two distinct lines, including their common zero. This allows arbitrary fixed refinements specifying $q_i\equiv-1\bmod\ell^{a_i}$.

For $i=1,2$ let $D_i/K$ be the cyclic ring class subextension of conductor $q_i$ and degree $d_i=\ell^{a_i}$, where $a_i\ge1$ and $d_i\mid q_i+1$. Write $G_i=\operatorname{Gal}(D_i/K)$ and $F=D_1D_2$. The fields are linearly disjoint over $K$: every nontrivial subextension of $D_i/K$ is ramified at its own conductor and the other field is unramified there. The assertions below hold simultaneously for all allowed $a_i$.

For every pair of nontrivial characters $\chi_i$ of $G_i$, of any orders, one has
$$
                          L(\psi\chi_1\chi_2,1)\ne0.                  \tag{2}
$$
They are actual ring class characters on the two conductors, with all the original factors at $2,3,5$. The single nontrivial characters $\psi\chi_i$ have simple central zeros. We obtain the following integral conclusions as well:
$$
 E(F)\otimes\mathbf Z_\ell
         =O[G_1]X_1\ \oplus\ O[G_2]X_2,\qquad
              \Sha(E/F)[89^\infty]=0,                               \tag{3}
$$
where the $X_i$ are points in the reflection-fixed fields of $D_i$ whose respective traces $R_i$ are independent modulo $\ell$ on the original curve. Each indicated orbit is inflated from its own field. In particular (3) gives the whole lattice, including its index at the prime dividing both group orders. A fixed automorphic induction with the two prescribed CM factors then gives a Rankin $L$-function of order exactly one at every nontrivial $\chi_2$, and exactly three at its trivial specialization.

## Localization over the first conductor

Choose $X_i\in E(D_i)$ and $R_i=\operatorname{Tr}_{D_i/K}X_i\in E(\mathbf Q)$ by the [integral trace theorem](2026-12-10-integral-traces-of-the-original-mordell-weil-points-in-the-prime-89-ring-class-fields.md), equations (2) and (9). Each $X_i$ can be fixed by the chosen complex conjugation, and $\bar R_i$ is a nonzero vector on the line $\ker h_{q_i}$ in $E(\mathbf Q)/\ell$. Here the bar means reduction of a rational Mordell–Weil class modulo $\ell$. The original rational basis gives the corresponding $k$-basis over $K$. In particular the two $\bar R_i$ are independent over $k$ by (1).

All $d_1$ primes of $D_1$ over the unique $K$-prime at $q_2$ have the same residue field $\mathbf F_{q_2^2}$. Indeed this $K$-prime is fixed by conjugation, its Frobenius in $G_1$ equals its inverse by anticyclotomicity, and $|G_1|$ is odd. Consequently
$$
 E(D_1)/\ell\longrightarrow
       \bigoplus_{v\mid q_2} E(D_{1,v})/\ell                         \tag{4}
$$
is a $k[G_1]$-linear map with target free of rank one over $k[G_1]$. To give this last identification choose a basis for $E(K_{q_2})/\ell\simeq k$ and label places by the common $K_{q_2}$-identifications. The Galois action permutes the places regularly, with identity on the identified local points. The local module has the stated size because $\operatorname{Fr}_{q_2}^2=[-q_2]$ acts trivially on $E[\ell]$, and $q_2\ne\ell$.

Consider (4) on its submodule $k[G_1]\bar X_1$. It is multiplication by one group-ring element, up to the common choice of generator and labeling by inversion. Its augmentation is the sum of the localizations of $X_1$ at all these places, namely the localization of $R_1$ over $K_{q_2}$. In the chosen basis it is a nonzero multiple of $h_{q_2}(\bar R_1)$, which is nonzero by (1). A polynomial in $k[G_1]=k[T]/T^{d_1}$ is invertible if its augmentation is nonzero. Thus (4) is an isomorphism on this orbit module and, in particular, is onto. The kernel has dimension one over $k$ by the single-conductor integral basis. Modulo any $d_2$ the same reasoning, or Nakayama from (4), gives surjectivity onto the sum of the finite-field quotients of exponent $d_2$.

## The mixed finite Selmer spaces

Let $1\le j\le a_2$, let $D_{2,j}/K$ have degree $\ell^j$ in $D_2$, and let $A_j$ denote the kernel of the trace of $\operatorname{Res}_{D_{2,j}/K}E$ at the last degree-$\ell$ step. The construction base changes to $D_1$ by disjointness. The coefficient DVR is $O[\zeta_{\ell^j}]$, with uniformizer $\varpi_j=1-\zeta_{\ell^j}$ and residual Galois module $A_j[\varpi_j]=E[\ell]$. The $\varpi_j$-Selmer and local intersection calculations of [Mazur–Rubin, Theorem 3.4 and Propositions 4.1 and 5.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf) apply over $D_1$. In fact $\ell$ and all the bad places of $E$ split in $D_2/K$. At a good unramified place away from $\ell$ the norm is onto. At each $v\mid q_2$ the extension is totally ramified and reduction of a relative norm at the final degree-$\ell$ step is an $\ell$-multiple. A point of $E(D_{1,v})$ with such reduction is already an $\ell$-multiple locally, since the formal group is uniquely $\ell$-divisible. Thus the old finite condition and the new finite condition there have zero intersection in $H^1(D_{1,v},E[\ell])$.

The entire old Selmer group over $D_1$ is $E(D_1)/\ell$ by the single-conductor integral trace theorem, which proves $\Sha(E/D_1)[\ell^\infty]=0$. Its image at $q_2$ fills the whole sum of the old finite conditions by (4). Global reciprocity and local self-duality for the original principal polarization therefore put even the relaxed global localization at these places inside that same sum: it must annihilate the full original image. Intersecting with the new conditions gives exactly
$$
 \operatorname{Sel}_{\varpi_j}(A_j/D_1)
       =\ker\left(E(D_1)/\ell\longrightarrow
                    \bigoplus_{v\mid q_2} E(D_{1,v})/\ell\right),
       \qquad \dim_k=1.                                             \tag{5}
$$
In the converse inclusion the other local conditions have been kept unchanged. The $\ell$-torsion invariants of $E$ vanish over all the fields here, since they are $\ell$-extensions over $K$ and the full prime-to-$\ell$ residual scalar image persists. Thus the finite quotient in the $\varpi_j$-Kummer injection gives the usual rank bound with no torsion contribution.

The full line in (5) is already accounted for by $A_j(K)$. More precisely the single-prime calculation gives $O[\zeta_{\ell^j}]$-rank one to this group. Its points remain nontorsion over $D_1$, so the rank over $D_1$ is still one by (5). The discrete $\varpi_j^\infty$-Selmer group has corank one and zero finite quotient by the Mordell–Weil image: the finite Kummer-to-Selmer sequence at $\varpi_j$ leaves no $\varpi_j$-torsion in $\Sha(A_j/D_1)$. It follows in particular that the rational finite Selmer over $D_1$ is precisely generated after rationalization by the $K$-points. No integral decomposition with respect to $G_1$ is used in making this rank comparison.

Now extend characteristic-zero coefficients to a splitting field of $G_1\times G_2$ and of the CM type. For every faithful $\chi_2$ of $G_{2,j}$, the module for $\psi_\ell\chi_2$ is a direct summand of the rational Tate module of $A_j$ over $K$. The finite Selmer condition commutes with the sum, coefficient extension and finite restriction/induction. Each nontrivial $G_1$-isotypic summand of this rational finite Selmer over $D_1$ is zero by the preceding paragraph. By Shapiro this gives
$$
                    H^1_f(K,\psi_\ell\chi_1\chi_2)=0
                              \qquad(\chi_1\ne1).                   \tag{6}
$$
The inverse labeling of character summands leads to the same assertion since the whole set of nontrivial $\chi_1$ is included. The associated CM newform $\mathrm{AI}_K^{\mathbf Q}(\psi\chi_1\chi_2)$ has trivial nebentypus and good nonordinary reduction at the fixed prime $89$. Its rational finite Selmer is zero by (6) and Shapiro. Applying [Burungale–Tian, Theorem 3.1](https://annals.math.princeton.edu/2026/203-1/p01) proves (2). Running over $j$ treats imprimitive characters of $G_2$ in their exact order as well, always using their primitive Hecke $L$-function.

## Integral points and the whole group over the compositum

Equation (5) at each $j$ and the one-dimensional characteristic-zero rank over the coefficient field show that $E(D_1D_{2,j})$ gains exactly $\varphi(\ell^j)$ in $O$-rank relative to $D_1D_{2,j-1}$. All those directions are already represented by the $D_{2,j}$-points. Thus the final $O$-rank is $d_1+d_2$. For each $i$, the orbit module $k[G_i]\bar X_i$ remains regular inside $E(F)/\ell$: its top norm $\bar R_i$ survives there, since $E(K)/\ell\to E(F)/\ell$ is injective in the absence of $\ell$-torsion over $F$. If the two orbit modules had a common element, it would be invariant under both groups, because each is fixed by the other group. Each regular module has only its own norm line of invariants. Their norm lines are distinct, hence their intersection is zero. Their total dimension is already the full dimension; Nakayama and equality of ranks prove the integral equality in (3).

To prove its assertion about the *usual* Tate–Shafarevich group, go up the single steps $D_1D_{2,j+1}/D_1D_{2,j}$ starting at $D_1$. All $d_1$ places at $q_2$ remain totally ramified in these relative steps and their residue fields stay unchanged. At each of them the local norm quotient of a step is $O/\ell$ by reduction. Away from these places there are no local norm quotients (good unramified places, or split bad and $\ell$-adic places). The original $D_1$-points still map onto all the local norm quotients by (4). Suppose the $\ell$-primary Tate–Shafarevich group at the lower field is zero. Then the relative $H^1$ of its upper Mordell–Weil group is zero: its inflation restricts to local classes annihilating the local norm subgroups, and global reciprocity together with the displayed surjectivity kills all of those local classes. The inflation belongs to the vanishing lower primary group.

The rational representation restricted to the group of a single step is $d_1$ trivial $K_\ell$-lines and $\ell^j$ regular $K_\ell$-modules. This follows from the two summands of (3) at level $j+1$, or directly from (5). Its Herbrand quotient is therefore $\ell^{2d_1}$; finite modules and integral index changes do not affect this quotient. With the relative $H^1$ zero, the global norm index equals exactly the product of the local indices $\ell^{2d_1}$. Consequently the cyclic $H^2$, the global norm quotient, injects into the product of the local norm quotients. An invariant upper $\ell$-primary locally trivial class has transgression in that $H^2$ with all localizations zero, so lifts to $H^1$ of the lower field. This lift can be taken $\ell$-primary. The same reciprocity and surjectivity kill all its localizations. It is zero by the inductive hypothesis. Finally a nonzero $\ell$-primary group under a cyclic group of order $\ell$ has a nonzero invariant, by taking the finite-dimensional orbit span in its subgroup killed by $\ell$. The induction proves (3) at the entire level, without assuming finiteness in advance. The same vanishing holds on the subfield fixed by a chosen reflection by restriction and trace of relative degree two.

## A fixed Rankin pair with orders three and one

Fix $q_1$ and a nontrivial $\chi_1$ once and for all. There is a unique $\ell$-power character $\eta$ in its cyclic character group with $\eta^2=\chi_1$. Put $\pi=\mathrm{AI}_K^{\mathbf Q}(\psi\eta)$ and, as $q_2,\chi_2$ vary, put $\Omega=\eta\chi_2$. In the algebraic weight-two normalization the *primitive* factorization is
$$
 L(\pi_K\otimes\Omega,s)
     =L(\psi\chi_1\chi_2,s)\,L(\psi\chi_2^{-1},s).                \tag{7}
$$
Indeed $\pi_K$ consists of $\psi\eta$ and $\psi^c\eta^{-1}$; the second resulting Hecke $L$-function becomes the second one displayed by conjugating ideals of $K$. This identity is local at all places, including $q_1$ in the first surviving factor and $q_2$ when $\chi_2$ is nontrivial. If $\chi_2=1$, the first factor has a simple zero by the original one-prime result, while the original $E$ has exact analytic rank two by [the exact second derivative certificate and its radial period, R1544](https://github.com/Rogerhu12/math-research-public/commit/18207a2f37f64ec3e6dcfc4f5c30fd95352989e4). Thus (7) has order three. If $\chi_2\ne1$, (2) and the negative one-prime result show that it has order exactly one.

The automorphic representation and the $q_1$-component of the toric character in (7) are fixed before choosing $q_2$. The local character at $q_2$ varies with $\chi_2$. In particular its nontrivial ramified period requires the corresponding conductor-$q_2$ test vector when a Gross–Zagier formula is used. Formula (7) is a primitive $L$-function statement and does not identify that vector with the original spherical vector at $q_2$. The tame characters here have $89$-power order, prime to the varying $q_2$; their nontrivial character values do not approach the trivial character $q_2$-adically. Equations (2)–(7) give no inference of finiteness for the varying usual $q_2$-primary groups from (1) alone.
