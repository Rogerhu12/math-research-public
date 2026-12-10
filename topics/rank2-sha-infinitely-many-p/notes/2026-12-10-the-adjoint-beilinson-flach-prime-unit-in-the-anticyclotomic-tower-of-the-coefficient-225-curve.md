# The adjoint Beilinson–Flach prime unit in the anticyclotomic tower of the coefficient-225 curve

Write $K=\mathbf Q(\sqrt{-3})$, let $c$ be its nonidentity automorphism, and put $\chi_K=\chi_{K/\mathbf Q}$. Take $p>5$ split as $\mathfrak p\bar{\mathfrak p}$, choose $\pi$ with $(\pi)=\mathfrak p$, and fix the embedding at $\mathfrak p$. Write $D_n$ and $C_n$ for the degree-$p^n$ layers over $K$ in its anticyclotomic and cyclotomic $\mathbf Z_p$-extensions. The former is the tower of the [original split boundary and global Robert class](2026-12-10-the-split-ordinary-boundary-of-the-fixed-coefficient-144-vector-and-the-global-robert-class.md). In multiplicative groups tensored with $\mathbf Z_p$ or $\mathbf Q_p$, write
$$
        v=\pi/\bar\pi,\qquad
        s=v_p\!\left({\log_p v\over\log_p(1+p)}\right).
$$
Here $\log_p p=0$. Changing the generator adds only a root of unity. At $\mathfrak p$, $\log_p v=-2\log_p\bar\pi$. This is nonzero since $\bar\pi$ is a $p$-adic unit and is not a root of unity. In particular $s$ is a finite nonnegative integer.

There is a norm-compatible system of completed global $p$-units on $D_\infty$ whose value at $K$ is $v^{p^s}$. The system can be chosen anti-invariant under $c$. At every level, the divisor can be prescribed to be $p^s(\mathfrak P_n-\bar{\mathfrak P}_n)$, where the two primes over $p$ are totally ramified. By contrast, the exact condition for $v^a$ to be an *element norm* from $C_n$ is
$$
                       v_p(a)+s\ge n,\qquad a\in\mathbf Z\setminus\{0\}.
                                                                    \tag{1}
$$
This condition also holds necessarily for a norm of completed $p$-units in $C_n$. It distinguishes the two directions even after allowing a fixed nonzero multiple before passing up the towers.

## The class of the actual weight-one pair

On the ordinary study primes with Frobenius a three-cycle in $K(\sqrt[3]{10})/\mathbf Q$, let $g=\theta_\xi$ for the cubic character of this extension over $K$. This is the weight-one factor in the fixed $(f_{144},g,g)$ construction. The representation $\rho$ of $g$ is the standard representation of $S_3$. Thus $\operatorname{ad}^0(\rho)=\chi_K\oplus\operatorname{Ind}_K^{\mathbf Q}\xi^2$, with the first summand the trace-zero diagonal. The dual form $g^*$ is isomorphic to $g$ as an Artin representation. Keep the refinement $(g_\alpha,g^*_{1/\beta})$ used in the adjoint exceptional-zero theorem. Its residual representation is absolutely irreducible for $p>3$, the two eigenvalues at $p$ are distinct primitive cube roots, and the $S_3$ field has just the imaginary quadratic subfield. These verify the hypotheses in the dihedral case of [Rivero and Rotger, Theorem B and Proposition 5.1](https://arxiv.org/pdf/1806.10022).

In their notation, choose the $p$-unit basis vector in the diagonal $\chi_K$ line. It is a nonzero algebraic multiple of $v$ by the divisor map, class number one and finiteness of the global units of $K$. Its local off-diagonal logarithm is zero. The global unit in the standard summand has nonzero selected off-diagonal logarithm as in their Theorem B. Equivalently the standard unit module of the $S_3$ field is the augmentation representation on its three complex places, and Baker–Brumer gives linear independence over the algebraic numbers of the logarithms of an independent integral basis. Substitution in Theorem B leaves the negative of the chosen $p$-unit times the adjoint $\mathcal L$-invariant up to their algebraic normalization. Proposition 5.1 identifies the latter with $\log_p(v)$ up to a nonzero algebraic factor. Consequently the derived Beilinson–Flach class is a nonzero multiple of $\log_p(v)\operatorname{Kum}(v)$ in $H^1(\mathbf Q,\chi_K(1))$, and its projection to the cubic standard summand is zero. This identifies the actual summand before tensoring with the elliptic representation.

## The two independent local reciprocity characters

Let $\ell^+$ and $\ell^-$ be the additive Galois characters of $G_K$ cutting out $C_\infty$ and $D_\infty$, each normalized to have image $\mathbf Z_p$. Normalize the cyclotomic character by the logarithm divided by $\log_p(1+p)$. A common change between arithmetic and geometric reciprocity changes the displayed local evaluations by a sign and leaves their orders intact.

The ray sequence, $h_K=1$, and $\mathcal O_K^\times=\mu_6$ identify the maximal abelian pro-$p$ quotient unramified away from $p$ with the product of the principal unit groups at $\mathfrak p,\bar{\mathfrak p}$. Complex conjugation exchanges the two factors. The sum and difference give the two primitive coordinates, since $2$ is a unit. Each inertia group maps surjectively to each of $\operatorname{Gal}(D_n/K)$ and $\operatorname{Gal}(C_n/K)$. In the direct product for $C_nD_n/K$ it maps to a graph of order $p^n$. This proves that $C_nD_n/D_n$ is a cyclic unramified extension of degree $p^n$.

For the principal idele $v$, all local evaluations away from $p$ vanish, by the unit and unramified conditions. Its local evaluations for $\ell^-$ at $\mathfrak p$ and $\bar{\mathfrak p}$ agree, since $cv=v^{-1}$ and $c\ell^-=-\ell^-$. Global reciprocity therefore gives $\ell^-_{\mathfrak p}(v)=\ell^-_{\bar{\mathfrak p}}(v)=0$. For $\ell^+$ the two evaluations are opposite. At $\mathfrak p$ their absolute $p$-adic valuation is $s$, by local cyclotomic reciprocity and the specified logarithm. In particular both evaluations are nonzero. This proves (1) by the local norm criterion and the Hasse norm theorem for the cyclic extension $C_n/K$. In cup-product terms the anticyclotomic Bockstein of $\operatorname{Kum}(v)$ vanishes, whereas its cyclotomic Bockstein over $K$ has opposite nonzero local Brauer invariants over $p$. These assertions follow from the compatibility of the local Tate pairing with local reciprocity, and the injection of the global Brauer group into the sum of the local Brauer groups. The same injection for rational Tate coefficients follows by first taking the compatible finite Kummer pairings.

## Uniform principalization at the two ramified primes

Consider $A_n=\mathrm{Cl}(D_n)^{\operatorname{Gal}(D_n/K)}$. Chevalley's ambiguous class number formula gives
$$
             |A_n|
              ={h_K\,p^{2n}\over
                p^n[\mathcal O_K^\times:
                   \mathcal O_K^\times\cap N_{D_n/K}D_n^\times]}
              =p^n .
$$
The two primes over $p$ are the only ramified ones and the $p^n$-power map on the six units is surjective. See [Yu, Theorem 1.1](https://arxiv.org/pdf/1412.1458).

Let $\vartheta_n$ denote the Artin map to $\operatorname{Gal}(C_nD_n/D_n)$. The two ramified prime classes belong to $A_n$, and their images under $\vartheta_n$ agree because conjugation fixes this cyclotomic Galois quotient. More precisely, $v$, regarded in $K_\mathfrak p^\times$, is a local norm from $D_{n,\mathfrak P_n}$ since $\ell^-_\mathfrak p(v)=0$. Its valuation is one, so any such preimage under the norm has valuation one in the totally ramified extension. Local Artin functoriality now gives
$$
         \operatorname{ord}\vartheta_n(\mathfrak P_n)
                  =p^{\max(n-s,0)} .
$$
The image of $A_n$ therefore has at least this order. The difference of the two prime classes belongs to its kernel, of order at most $p^{\min(n,s)}$. In particular
$$
      p^s[\mathfrak P_n-\bar{\mathfrak P}_n]=0\quad\text{in }\mathrm{Cl}(D_n)
                         \quad\text{for every }n .                     \tag{2}
$$
Choose a generator of the corresponding principal fractional ideal. It is a global $p$-unit. Its norm to $K$ differs from $v^{p^s}$ by a unit in $\mu_6$, which can be removed by multiplying the generator by a unit of $K$. Passing to the pro-$p$ completions, take the compact nonempty set of $p$-units with this prescribed divisor and bottom norm at each level. The compactness follows from finite generation of the group of $p$-units. Norm sends each set into the preceding one since the residue degrees are one. The product of these compact sets has a point satisfying every norm relation, by the finite intersection property using the highest level in any finite list. Applying $(1-c)/2$ to the resulting system preserves its divisors and bottom component. This proves the asserted global universal norm. The construction identifies a lift of the actual adjoint class after scalar extension, without asserting it is the Beilinson–Flach family in all layers.

## The transverse map for the original reversed Selmer condition

Let $T=\mathbf Q_p(\psi_{225,\mathfrak p})$ over $K$ with the usual compatible marked embedding, and use the reversed conditions $0$ at $\mathfrak p$ and full at $\bar{\mathfrak p}$ as in the split-boundary comparison. Let $U_v$ be the Kummer extension of $\mathbf Q_p$ by $\mathbf Q_p(1)$ attached to $v$ over $K$. Tensoring by $T$ gives
$$
  0\longrightarrow T(1)\longrightarrow T\otimes U_v
                         \longrightarrow T\longrightarrow0.          \tag{3}
$$
Use the same two local conditions on all three terms. Outside a finite set containing $p$ and the bad primes take the usual unramified cochains. At the old primes the Tate module has nontrivial finite inertia character on its CM line (equivalently the primitive character has nontrivial inertia at each conductor prime), and $v$ is a unit. On rational cochains the unramified condition is compatible with (3): when inertia is trivial this follows from the unramified Kummer extension of a local unit away from $p$, and in the nontrivial-character case the corresponding invariant terms are all zero. Thus (3) gives the connecting homomorphism for the actual reversed Selmer complex
$$
 \partial_v:\ H^1_{0,\emptyset}(K,T)\longrightarrow
                     H^2_{0,\emptyset}(K,T(1)),\qquad y\mapsto v\cup y .
                                                                    \tag{4}
$$
A simultaneous sign change is possible under the opposite cup convention. By Poitou–Tate duality its target is dual to $H^1_{\emptyset,0}(K,T^{-1})$. For every finite place the image of this cup in unrestricted local $H^2(K_w,T(1))$ is zero. Local duality identifies its dual with $H^0(K_w,T^{-1})$, which is zero by the nontrivial CM character, including at the good primes by the absolute value of its Frobenius eigenvalue. At $\mathfrak p$ the character has nontrivial inertia, and at $\bar{\mathfrak p}$ its unramified eigenvalue has complex absolute value $\sqrt p$. The same statement holds at the old places by their inertia.

There is also a literal two-step Yoneda extension: compose (3) with the cyclotomic infinitesimal character, or equivalently use the class $\ell^+\cup v$ as a degree-two endomorphism with twist $T\to T(1)[2]$. It is locally nonzero as an **extension class** in $H^2(K,\operatorname{Hom}(T,T(1)))=H^2(K,\mathbf Q_p(1))$. Its map on the original degree-one reversed Selmer classes has target $H^3_{0,\emptyset}(K,T(1))=0$ by duality and $H^0(K,T^{-1})=0$. Thus the known nonzero cyclotomic invariant measures an obstruction on the prime unit itself. The one-step map (4) tests lifts of the original elliptic class through (3) and retains the indicated opposite Selmer group as its dual. The calculations give neither a nonzero value of (4) on the specialised generalised Kato class nor an upper bound on the dimension of the usual Selmer group of $E_{225}$.
