# The two normalized diagonal classes and the usual Shafarevich–Tate groups

Put $a=137,\ b=219,\ c=ab,\ K=\mathbf Q(i)$. Use the fixed triple and tame test vectors of [R22](R22-transverse-theta-branches-and-the-original-ordinary-projection.md), with inducing characters $\psi_1r_b,r_a,r_c$ before the indicated redistribution of inverse Dirichlet twists. In this result the **study primes** satisfy
$
 p\equiv1\bmod4,\quad (a/p)=(c/p)=-1,\qquad\text{hence }(b/p)=+1.       \tag{1}
$
This Chebotarev set has density $1/8$, by the independence of the three square classes $-1,a,c$. As throughout, omit finitely many small primes and primes of bad reduction. Both $g=\theta(r_a)$ and $h=\theta(r_c)$ are $p$-regular: the ratio of their two finite Frobenius eigenvalues is $-1$. The only possible real multiplication fields are $\mathbf Q(\sqrt a)$ and $\mathbf Q(\sqrt c)$, respectively, where $p$ is inert. Indeed their quadratic self-twists are precisely the three nontrivial characters of the biquadratic projective field, as in [R18](R18-four-cuspidal-cm-factors-and-an-actual-balanced-class.md). Thus BSV's weight-one hypotheses hold for either $K$-stabilization of $h$. These are distinct weight-one eigenpoints. We use no assertion about their being branches at a common point.

Let $L$ be a sufficiently large finite extension of $\mathbf Q_p$ for the cohomology, extending constants when comparing CM periods; the orders and divisor multiplicities are unchanged under field extension. With the centered multiplicative weight coordinates $X,Y$ for $g,h$, write $1+U=(XY)^{1/2},\,1+V=(X/Y)^{1/2}$. Write $A=L[[U]], R=A[[V]]$, and $F_d$ for the anticyclotomic Katz germ for $E_d:y^2=x^3-d^2x$. Set
$
 e_d=\operatorname{ord}_0 F_d,\qquad
 \delta_d=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty].
$
The two target curves have rank two, and $F_1(0)F_c(0)\ne0$; see the input sources and Euler-factor verification in R18. All four germs are nonzero by Agboola–Howard, Corollary 2.1.5.

**Theorem.** In each of the two fixed triples choose the true balanced BSV class with the R22 tame functional. Use $d=a,d'=b$ for $h_+$, and $d=b,d'=a$ for $h_-$. It takes values in the base change to $R$ of the one-variable *reversed* compact Selmer group $M_d$ of the $\psi_d$ row. This group is free of rank one over $A$. In any basis $m_d$, the actual class has the exact form
$
               \kappa_d(U,V)
       =u_d(U,V)\,U^{\tau_d/2}V^{e_{d'}/2}\,m_d(U),\qquad
               u_d\in R^\times .                                      \tag{2}
$
Here $\tau_d$ is the $A$-length of the torsion in $H^2$ of the same reversed Selmer complex. This torsion has exactly $\delta_d$ nonzero cyclic elementary divisors. In particular the normal coefficient of the indicated transverse order detects the *usual* group:
$
 \left.\big(V^{-e_{d'}/2}\kappa_d(U,V)\big)\right|_{U=V=0}\ne0
        \ \text{in }H^1(\mathbf Q,V_pE_d)\otimes L
  \quad\Longleftrightarrow\quad
           \Sha(E_d/\mathbf Q)[p^\infty]\ \text{is finite}.             \tag{3}
$
On the left one uses Shapiro's isomorphism. Coordinates and generators can change the resulting class by a nonzero scalar. In (2) the exponent uses lengths, whereas the number of elementary divisors measures corank.

## The projection and its local regulator

Use the full primitive Galois realizations and the fixed primitive oldform projection, equivalently the common-level class composed with the test functional $f(q),g(q^{24}),h(q)$. All tame local types and integrals of R22 apply to (1). They only use the fixed tame characters, unit unramified local twists and absence of a vanishing special-value factor, already checked by purity. The tensor of the three actual inductions decomposes over their parameter ring by multiplying the first inducing character by each choice $1,j$ of conjugations in the last two. In row order $(1,1),(j,j),(1,j),(j,1)$ the Katz factors are $c,a,1,b$ on $h_+$ and $1,b,c,a$ on $h_-$, in variables $\iota(U),U,\iota(V),V$, respectively. Here $1+\iota(U)=(1+U)^{-1}$, likewise for $V$. These identities of the actual characters and the Hsieh–Katz comparison in R18/R22 give
$
                 \mathscr L_d(U,V)^2
          =\text{unit}\cdot U^{e_d}V^{e_{d'}}.                          \tag{4}
$
In applying that comparison to (1), the dominant form $f$ still has ordinary roots of slopes 0 and 1, and the ramified test characters in its two free variables can still be chosen independently on the two anticyclotomic directions. Neither the character products, the cancellation of Gauss/period factors nor the unramified tame factors uses $(b/p)=-1$. The conditions on $g,h$ at the center needed for the geometric construction are verified in (1).

Fix the order of the two primes $\mathfrak p,\bar{\mathfrak p}$ above $p$ so that the usual compact local conditions of the $\psi_d$ CM row are $(*,0)$, where $*$ denotes full local cohomology. The covariant character of this row, denoted $T(U)$, is the corresponding summand of $V_pE_d|_{G_K}$ times the universal anticyclotomic character with the sign dictated by the $(j,j)$ row (inverting $U$ has no effect on any index below). By the two-plus-sign definition of the balanced filtration, the $(j,j)$ term has conditions $(0,*)$; each of the other three terms has $(*,0)$. In detail, at the chosen $\mathfrak p$, the $f$-line is $+$, while the two conjugated characters of $g,h$ select their $-$ lines. Only the $(j,j)$ term has fewer than two $+$ signs there. At $\bar{\mathfrak p}$ all signs reverse, permitting only this term. The nonzero localization of this last term is in $f^-g^+h^+$, the rank-one quotient read by the $f$-regulator. For each of the other rows the usual compact group vanishes by Agboola–Howard, Theorem 2.4.17(1)(a), as its elliptic root number is $+1$. Each row and its conditions descend along $U$ or $V$ alone. Flat base change of its perfect Selmer complex therefore gives the two-variable group. Thus only $M_d\otimes_A R$ occurs.

We check that the scalar in (4) reads the local cohomology *without a zero or pole even at the closed point*. For either prime above $p$, the central character of $T(0)$, and that of its Kummer dual, has no invariants: on the unramified line its Frobenius eigenvalue has complex absolute value $\sqrt p$, and the complementary line has nonzero Hodge–Tate weight. By local Tate duality $H^2=0$ at the center as well. The local Euler characteristic gives $\dim_L H^1=1$. The perfect local complex, by base change and the minimal free complex over the complete local ring, is consequently a free rank-one module in degree one, over $A$ and after base change to $R$. Denote these free modules by $L_w$. At the unrestricted reversed place $w=\bar{\mathfrak p}$, the central line is unramified of weight zero with Frobenius eigenvalue different from 1. Its finite subspace is zero, so the dual exponential is an isomorphism onto its one-dimensional crystalline line; this also follows from Bloch–Kato's exponential on the complementary Tate dual.

In BSV, §§7.1–7.3, the local map factors through exactly this line. Proposition 7.1 gives the unramified-character Perrin–Riou regulator, (139)–(144) pair it with $\eta_f\omega_g\omega_h$, and Proposition 7.3 gives its value at the center $(2,1,1)$. There $c_w=1$. The two potential vanishing denominators or numerators require $\alpha_f\beta_g\beta_h=p$ or $\beta_f\alpha_g\alpha_h=p$; their complex absolute values are $\sqrt p$ because the finite-order roots have absolute value 1. The other displayed factors $(p-1)\alpha_f$ and the factorial are nonzero. For the differential factors, $f$ is fixed classical weight two; (117)–(119) identify each $\omega$ with the actual eigenform, (125) is perfect, and (127)–(129), §7.1.1.1 explicitly extend the pairings to regular weight one. In particular evaluation at weight one in (117) gives the nonzero normalized eigenform: equivalently its eigenfunctional on the localized ordinary forms is the eigensystem with value $1$ at the identity under the Hecke/form Fourier pairing. For the translated test form use the primitive functional dual to the degeneracy $g\mapsto g(q^{24})$. The common-level $\omega$ is the image of the primitive one under this injection (BSV (95), (117)–(119)); pairing against it amounts to first applying the adjoint trace to the class. On that primitive output the period is precisely the nonzero primitive $\omega_g$. The same holds with the identity degeneracies for $f,h$, up to fixed nonzero normalization. These verifications show that the map $L_{\bar{\mathfrak p}}\otimes_A R\longrightarrow R$ has nonzero residue, hence is an isomorphism of free rank-one $R$-modules. BSV Theorem A identifies its value on localization of the projected geometric class with $\mathscr L_d$, with the fixed $f$-congruence normalization differing only by a nonzero constant. This is the full two-variable unit assertion needed in (2).

## The one-variable indices

Use $C_F$ for the compact Selmer complex of $T(U)$ with local conditions $F$ at $p$ and the usual unramified conditions elsewhere. Use the labels ${\rm ord}=(*,0),\ {\rm rev}=(0,*),\ {\rm rel}=(*,*)$, and put $X_F=H^2(C_F)$, keeping the subscript on the *compact complex*. It corresponds to the Pontryagin dual for the orthogonal conditions on the dual representation. These identifications are in the characteristic-zero completed augmentation ring of the anticyclotomic Iwasawa algebra. One first forms the integral Iwasawa complexes and then localizes and completes flatly. Nekovář, §§6.2–6.5, 8.5–8.10, 9.6–9.7, supplies their functorial duality and base change. More explicitly, the weight-zero local condition is the zero subcomplex and the full one is the whole complex. Away from $p$, inertia of the elliptic CM character is finite, varying characters are unramified, and degree-zero inertia invariants commute with these base changes (average over the finite inertia image in characteristic zero). The unramified local model is the two-term Frobenius complex on those invariants. At ramified inertia its terms vanish if the character is nontrivial, and at unramified inertia the relevant invariants and singular correction in the closed fiber vanish by weight. The local $H^0$ corrections at $p$ vanish as checked above. Globally the character and its Kummer dual are nontrivial. Thus $H^1$ computes the ordinary kernels for all the local structures in use, $H^2(C_{\rm ord})$ is the usual discrete-dual Iwasawa module for the conjugate CM character/orthogonal locals as in Agboola–Howard, and there is no extended $H^0$ or $H^3$ contribution. This comparison uses the Selmer complex **before** reducing $H^1$ modulo $U$.

By Agboola–Howard, Proposition 2.4.4 and Theorem 2.4.17,
$
 H^1(C_{\rm rel})\text{ is torsion-free of rank one},\quad
 H^1(C_{\rm ord})=0,\quad
        \ell_A X_{\rm ord}=e_d .
$
Conjugation or inversion of the weight coordinate in this characteristic ideal does not change its length. From (4) and reciprocity the reversed compact module $M_d=H^1(C_{\rm rev})$ is nonzero: flat extension to $R$ contains the nonzero geometric class. It is a submodule of the free rank-one $H^1(C_{\rm rel})$, with quotient embedding into the free $L_{\mathfrak p}$ by localization. Equal ranks imply that quotient is zero. Thus $M_d=H^1(C_{\rm rel})$ and is free of rank one. Its localization $j:M_d\to L_{\bar{\mathfrak p}}$ is nonzero by reciprocity, hence is injective. Set
$
            t_d=\ell_A\operatorname{coker}j,\qquad
            s_d=\ell_A X_{\rm rel}.
$
The local-condition triangle $C_{\rm ord}\to C_{\rm rel}\to R\Gamma(K_{\bar{\mathfrak p}},T(U))$ gives
$
       0\to M_d\xrightarrow j L_{\bar{\mathfrak p}}
          \to X_{\rm ord}\to X_{\rm rel}\to0 ,
       \qquad e_d=t_d+s_d.                                            \tag{5}
$
The triangle from ${\rm rev}$ to ${\rm rel}$ analogously gives
$
           0\to L_{\mathfrak p}\xrightarrow q X_{\rm rev}
                  \to X_{\rm rel}\to0 .                               \tag{6}
$
Thus $X_{\rm rev}$ has free rank one. We specify exactly the index of $q$ in its torsion-free quotient. Write $T'=\operatorname{Hom}_A(T(U),A(1))$. Under the Weil pairing its central character is the conjugate CM character, and the parameter character is the inverse. Anticyclotomicity means that conjugation on $K$ inverts the parameter character and exchanges the two primes. Consequently the dual reversed complex, with orthogonal conditions $(*,0)$ on $T'$, is identified by conjugation with the reversed complex on $T(U)$, including the local module and restriction at the exchanged prime. If group-ring reciprocity conventions apply the involution on $A$, it is an automorphism preserving all these lengths.

Functorial Poitou–Tate duality identifies $C_{\rm rev}$ with the derived $A$-dual of this orthogonal complex shifted by $-3$. By the universal coefficient sequence over the DVR, the natural map from $H^2(C_{\rm rev})$ to $\operatorname{Hom}_A(H^1(C_{\rm rev}^{\rm orth}),A)$ is onto with torsion kernel: the only other term is $\operatorname{Ext}^1_A(H^2(C_{\rm rev}^{\rm orth}),A)$. This identifies $X_{\rm rev}/\mathrm{tors}$ with that dual. Under this identification $q$ followed by the quotient is the transpose, up to sign, of localization on the orthogonal complex at $\mathfrak p$. Indeed the inclusions of the zero into the full local condition and the quotient from full to zero in the orthogonal local-condition triangle are each other's local Tate duals. Global duality is functorial for these inclusions; on mapping-cone cochains the composition evaluates a global cocycle restricted at $\mathfrak p$ against the local class by local cup and invariant. Local duality is perfect on the free rank-one $L_{\mathfrak p}$ and its dual line. After the preceding conjugation this localized map is $j$. A matrix and its transpose have the same index. As $q$ projects injectively to the free quotient with index $t_d$, (6) gives
$
               s_d=t_d+\tau_d,\qquad e_d=2t_d+\tau_d .                 \tag{7}
$

## The central specialization and the actual coefficient

Derived base change at $U=0$ yields
$
 0\to M_d/U M_d \to H^1(C_{\rm rev}(T(0)))
                \to X_{\rm rev}[U]\to0 .                               \tag{8}
$
This follows directly from the triangle for multiplication by $U$. It proves injection of the primitive line into actual global cohomology. We compute the dimension of the middle term. The usual compact space at $U=0$ identifies by Shapiro with the elliptic $p$-Selmer space over $\mathbf Q$, of dimension $2+\delta_d$. Its restriction to the one-dimensional finite condition is onto: a rational nontorsion point has a nonzero local elliptic logarithm, since a nonzero multiple lies in the formal group and its logarithm is injective on a sufficiently small neighborhood. The one-dimensional local condition for the conjugate character is likewise spanned by such a localization, by conjugation. Finite-level Poitou–Tate for enlarging the usual condition to the relaxed condition therefore adds no dimension: the singular quotient is dual to this one-dimensional localization and its full dual injects into the dual Selmer space. Thus the finite-level relaxed and usual global spaces coincide. Imposing the zero condition at the ordinary place now subtracts one dimension, while the other localization was already zero. It follows that the actual reversed space is of dimension $1+\delta_d$. In (8) the first term is a line, so $\dim_L X_{\rm rev}[U]=\delta_d$. Over a DVR this is exactly the number of cyclic factors of $(X_{\rm rev})_{\rm tors}$, proving the asserted vanishing equivalence $\tau_d=0\Longleftrightarrow\delta_d=0$.

Finally write $\kappa_d=C_d m_d$ over $R$. The localization of $m_d$ in its free local line equals $U^{t_d}$ times a unit in $A$. By the verified regulator isomorphism, the scalar $\mathscr L_d$ is $C_d U^{t_d}$ times a unit in $R$. Equation (4) and unique factorization in $L[[U,V]]$ force $e_{d'}$ even and $C_d$ equal to a unit times $U^{e_d/2-t_d}V^{e_{d'}/2}$. Formula (7) gives (2), including the evenness of $\tau_d$; formula (8) then proves (3). Since the usual Shafarevich–Tate $p$-primary group is cofinitely generated, zero corank is equivalent to finiteness.

This theorem identifies exactly what the doubly specialized *geometric class* measures after division along the independent transverse weight. It gives neither nonvanishing in (3) for infinitely many study primes nor an upper bound for the orders of the two actual joint diagonal classes as $p$ varies.

### Primary texts

- A. Agboola and B. Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves*, Ann. Inst. Fourier **56** (2006), in particular pp. 1027, 1034. [Published paper](https://doi.org/10.5802/aif.2206).
- M. Bertolini, M. A. Seveso and R. Venerucci, *Reciprocity laws for balanced diagonal classes*, Astérisque **434** (2022), pp. 77–174; in the author's pagination §§5–8, especially (95), (117)–(129), (136)–(144), Proposition 7.3 and Theorem A. [Author PDF](https://www.esaga.uni-due.de/f/massimo.bertolini/publications/Ast-BSV1.pdf).
- J. Nekovář, *Selmer complexes*, Astérisque **310** (2006), §§6.1–6.5, 8.5–8.10, 9.6–9.7. [Published book](https://doi.org/10.24033/ast.717).
- M.-L. Hsieh, *Hida families and p-adic triple product L-functions*, Amer. J. Math. **143** (2021), §§3, 5, 6. The actual conductor-two calculation needed here is proved in R18 and applied in R22. [Accepted author version](https://arxiv.org/pdf/1705.02717v5).


The same fixed class is compared with the original integral Robert system, including its degree-$p$ anticyclotomic quadratic moment, in the [companion proof](R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md).
