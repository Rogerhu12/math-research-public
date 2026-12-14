# The exact local index and absolute cyclotomic height of a primitive point at its own inert conductor

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p\equiv1\bmod 360$ be sufficiently large. Use one ordinary CM line and its coefficient-dual line. Write $D=\mathbf F_p[[S]]$ for the residual anticyclotomic algebra. The nonunit blocks of the old alternating differential are $J S^{b_i}$, where $J$ is the standard two by two alternating matrix, $b_1\ge\cdots\ge b_k>0$, and $B=\sum b_i$. Write $A$ for this differential and $M=\operatorname{coker} A$, with its alternating linking pairing. A good inert prime $q$ with $v_p(q+1)=1$ specifies a column $x$ in the relaxed finite-coordinate graph. Set $e=[x]\in M$ and $R=\operatorname{length}_D De$. Changes of the local basis preserve $R$. All densities below are relative to these shallow inert primes.

Take any order-$p$ nontrivial anticyclotomic angular character $\eta$ at $q$, and any primitive wild anticyclotomic character $\nu$ of order $p^t$. Set $O_t=\mathbf Z_p[\zeta_{p^t}]$, $\pi_t=\zeta_{p^t}-1$, $n=p^{t-1}$ and $\phi_t=(p-1)n$. The coefficient is the original CM Tate line twisted by the indicated characters, with compatible inversions if the dual reciprocity convention is used. The only new tame ramification is at $q$. Use the $O_t$-linear dual lattice into $O_t(1)$ for the second height argument. In the two corresponding compact usual Selmer groups over $K$ take primitive generators $P_t,Q_t$. These groups are completed rank-one point lattices at the orders considered below. The cyclotomic height $h_t$ on them is the coefficient-valued ordinary Bockstein height with a fixed generator difference $Y$ of the cyclotomic $\mathbf Z_p$-extension of $K$. Its value denotes the coefficient of $Y\bmod Y^2$.

**Theorem.** Whenever $n>2b_1$, localization of each of the two primitive point lattices at its own ramified place has exact index $p^R$ in the full finite local group. In inertia coordinates the image is
$$
          \pi_t^R O_t/\pi_t^nO_t\quad\subseteq\quad O_t/\pi_t^nO_t .
 \tag{1}
$$
Whenever $n>2B$, the absolute valuation of the primitive cyclotomic height is
$$
             v_p h_t(P_t,Q_t)=-\frac1{p-1}+\frac{2R}{\phi_t}.
 \tag{2}
$$
The choices of generators of either point lattice and of the cyclotomic group preserve this valuation. The height is evaluated over $K$ on native coefficient lattices, before applying any coefficient trace. An unnormalized sum of heights over a splitting field or the trace to $\mathbf Q_p$ has its own degree or different factors.

In particular the index of the actual local point image and the two consecutive orders of the actual height obey
$$
 \log_p[\ H^1(K_q,T_{\eta\nu}):\operatorname{loc}_q O_t P_t\ ]
 =R=\frac{p^t}{2}\big(v_p h_t(P_t,Q_t)-v_p h_{t+1}(P_{t+1},Q_{t+1})\big).
 \tag{3}
$$
For $n>2B$, surjectivity at $q$, height valuation $-1/(p-1)$ and equality of the successive valuations all occur on the same set of natural relative density $p^{-2B}$. In general their local-index exponent has distribution
$$
        \Pr(R\le u)=p^{-2\sum_i(b_i-u)_+}.
 \tag{4}
$$
Thus the full finite-character, primitive-point calculation has no undetermined scalar height content and no correction from a possible finite submodule at the infinite layer. The [single-mark symplectic quotient theorem](2026-12-14-the-entire-shafarevich-tate-group-of-each-deep-single-inert-rank-one-twist-as-a-symplectic-quotient-and-a-density-test-for-the-original-curve.md) determines the whole selected primary as $e^\perp/De$ of length $2(B-R)$. Its characteristic exponent is at most $b_1$ and its compact point rank is one. We use those results and its Chebotarev law (4). The geometric identification of the rank-one lattice uses the self-dual CM rank-one converse of [Fan and Wan, Theorem 1.1, preprint](https://arxiv.org/pdf/2304.09806#page=2) and Gross–Zagier–Kolyvagin as in that theorem.

## Recovering the genuine local image from the finite-coordinate graph

In the [relaxed-coordinate graph](2026-12-13-two-inert-primes-determine-every-original-residual-anticyclotomic-elementary-divisor-from-the-exact-katz-degree-distribution.md) the last source coordinate $c$ for one added prime is its singular, or inertia, coordinate. This follows from the choice of finite coordinates at the auxiliary reference primes and singular coordinates at the new primes as a basis of the relaxed group. Thus it computes an actual localization. For $H\le n$ the native angular character disappears on $O_t/\pi_t^H=D/(S^H)$, and the local finite condition reduces to inertia with Frobenius coordinate zero. Indeed inertia acts by a generator $1+x_q$ with $x_q=\eta(\tau)-1$, of $\pi_t$-valuation $n$. Frobenius acts by $u_q=-q$ in the old Tate convention and is trivial on the angular components. The ratio $(u_q-1)/x_q$ has valuation at least $n$. The dual convention has the same property. Over the complete lattice the local group $H^1(K_q,T_{\eta\nu})=O_t/(x_q)$ is wholly finite, generated in cocycle coordinates by the vector with inertia value one and Frobenius value $(u_q-1)/x_q$. For instance the local complex in degrees zero through two has Koszul differentials for $(x_q,u_q-1)$. In the tame relation the geometric sum for the residue cardinality $q^2$ is $1$ since $(1+x_q)^{q^2}=1+x_q$ and $x_q\ne0$. This also gives the inertia-coordinate map on reduction.

In $D_H=D/(S^H)$ the finite global Selmer coordinates $(y,c)$ satisfy
$$
                       Ay+xc=0,\qquad x^t y=0.
$$
For $H\ge b_1$, the first equation forces $ce=0$ in $M$, so $c\in S^R D_H$. Conversely $c=S^R$ is achieved by reducing $y=-S^R A^{-1}x$ from $D$. This vector is integral by the definition of $R$, and the second equation follows by alternation. Hence the inertia image of the full Selmer group at this truncation is exactly $S^R D_H$.

The full finite-coefficient group can contain classes from the finite primary. To isolate the image of points, set $h=R+1$ and $H=h+b_1\le n$. In the Kummer exact sequences at these two orders, the transition on the primary quotient from $H$ to $h$ is multiplication by $\pi_t^{b_1}$. This annihilates it. Conversely every point class at order $h$ lifts by using that same point at order $H$. The image upon projection is therefore exactly the point image modulo $\pi_t^h$. The inertia coordinate obtained above descends by ordinary reduction. It follows that the integral point image has minimum valuation precisely $R$ in $O_t/(x_q)$, which proves (1). Complex conjugation carries the two coefficient-dual lines into one another with matching angular labels under inversion. Equivalently apply the same argument on the dual graph, whose row and column differ by the alternating transpose and local units. This gives the same $R$ on each point line.

## The strict two-variable determinant

Fix $\eta$, put $O=\mathbf Z_p[\zeta_p]$ and $\varpi=\zeta_p-1$, and retain both $S$ and $Y$. At $q$ impose the zero compact local subcomplex. Write $C_{\rm str}$ for this complex over $O[[S,Y]]$. This condition is defined integrally throughout both variables. At the split study places use complementary full and zero complexes, at the other good places the unramified ones, and at the old additive places the prime-to-$p$ inertial nontriviality. All commute with derived coefficient change. At $q$ no integral deformation of a transverse generator in the $Y$ direction is required. The strict complex is perfect of amplitude $[1,2]$ and Euler rank zero. Indeed global degree-zero invariants vanish, and local degree-zero terms inject where present in the residual Selmer cone. In degree three the dual obstruction is a global invariant in the dual complex with relaxed condition at $q$, also zero. The residual Euler rank follows from the old ordinary structure, since omission of the unramified free complex in degrees zero and one changes it by zero. Perfectness and these residual facts give a two-term square presentation. Denote its determinant, up to a unit, by $d(Y,S)$.

Upon reduction modulo $\varpi$, the coefficient is the original residual wild and cyclotomic deformation. Inserting the missing unramified subcomplex at $q$ yields the original ordinary complex. That subcomplex has two free terms in degrees zero and one and differential $u_q(Y)-1$. Here $u_q(Y)=u_q(1+Y)^w$, with the possible simultaneous inverse convention. The inert ideal has no wild anticyclotomic image and the cyclotomic Frobenius exponent $w$ is a $p$-adic unit since $v_p(q^2-1)=1$. The exact triangle from strict to unramified conditions, or the determinant of this two-term local quotient, gives
$$
       \bar d(Y,S)\ \doteq\ (\,\bar u_q(Y)-1\,)\, d_{\rm old}(Y,S)
                         \quad\text{over }\mathbf F_p[[S,Y]],
 \tag{5}
$$
where $\doteq$ allows a power series unit. The sign of the factor's exponent is fixed by its local cokernel occurring in degree one while the determinant of the global complex measures degree two. At $Y=0$ the old reduced determinant has $S$-order $2B$, and $\bar u_q(0)=1$.

In characteristic zero on $Y=0$ the strict complex agrees rationally with the transverse one because its local quotient is $[O[[S]]\xrightarrow{x_q}O[[S]]]$ in degrees zero and one. The latter has an odd alternating differential of generic corank one. Consequently $d(0,S)=0$ exactly. Its coefficient $d_1(S)=[Y]d(Y,S)$ is integral, has scalar content zero in valuation units, and has residual order precisely $2B$ by (5). If $n>2B$ and $\nu$ is primitive of order $p^t$, the $\pi_t$-valuation of $d_1(\nu)$ is exactly $2B$. Indeed evaluation sends $S$ to a uniformizer times a unit and $\varpi$ to an element of valuation $n$, so the first coefficient surviving in the residue ring decides the valuation. These identities are invariant under replacing the chosen presentation by another.

## The height on saturated point generators

At the given finite wild character let $L_{\rm pt}$ and $L_{\rm pt}^*$ be the two usual compact point lattices over $O_t$. Write $\ell$ for the length of the local image of the first one at $q$. The strict compact lattice is a sublattice of $L_{\rm pt}$ of index length $\ell$. The dual of the strict condition is the relaxed condition. On the dual side the relaxed compact degree-one group equals $L_{\rm pt}^*$ integrally: at $q$ the transverse local complex maps isomorphically onto the full local cohomology in degrees zero and one. The cone for passing from the transverse to the relaxed condition has cohomology only in degree two at this specialization. At other places the dual conditions are the ordinary ones. Over the fraction field the strict, transverse and relaxed complexes agree, including their cyclotomic first-order deformations, since inertia at $q$ has $x_q$ invertible there. The height on a strict point and a relaxed dual point is therefore the ordinary coefficient-valued height.

The quotient for the change from strict to transverse at $Y=0$ is $[O_t\xrightarrow{x_q}O_t]$ in degrees zero and one. Its degree-one group has length $n$. The resulting cohomology sequence gives a surjection from $H^2_{\rm str}$ onto $H^2_{\rm tr}$ with finite kernel of length $n-\ell$. Its induced map on the free quotients is an isomorphism, hence it surjects on torsion as well. By the symplectic quotient theorem the torsion length of $H^2_{\rm tr}$ is $2(B-R)$. Thus
$$
                \operatorname{length}(H^2_{\rm str})_{\rm tors}
                         =2(B-R)+n-\ell .
 \tag{6}
$$

Over $O_t$ the specialized strict differential at $Y=0$ has one-dimensional kernel, with saturated generator, and free rank-one cokernel modulo torsion. Place it in Smith form. Its first determinant coefficient has valuation equal to the torsion length plus the valuation of the cyclotomic Bockstein on the kernel generator, paired against the primitive generator of the dual kernel. Indeed in this basis the first coefficient is the product of the nonzero Smith entries times the lower-right first derivative, up to sign and a unit. Compact Poitou–Tate identifies the dual kernel with the relaxed dual compact lattice via the $O_t$-linear coefficient pairing. The Bockstein of the ordinary Selmer complex paired with duality is the cyclotomic height. This description also shows that its specialization over $K$ incurs no field-degree trace factor. See [Nekovář, *Selmer complexes*, §§8.10 and 11.1](https://www.numdam.org/item/AST_2006__310__R1_0/), and [Agboola–Howard, Theorem 3.1.2 and the equivariant pairing following it](https://web.math.ucsb.edu/~agboola/papers/cm1-final.pdf#page=27). For fractional coefficients at $q$ the local complexes vanish before and after reduction modulo $Y^2$ by the same nontrivial inertia. At the study places full or zero commutes with this change, and the remaining unramified complexes have the displayed two-term models. Naturality of the Bockstein sequence and of local trace then gives the stated identification directly with the ordinary height rather than a different choice of local splitting.

The strict kernel generator is $\pi_t^\ell P_t$ up to an $O_t$-unit, and the relaxed dual generator is $Q_t$ up to a unit. Therefore (6) and the finite valuation of $d_1$ yield
$$
                 2B=2(B-R)+n-\ell+\ell+
                                      v_{\pi_t}h_t(P_t,Q_t).
$$
This is (2). Using $\ell=n-R$ from (1), the Bockstein on the primitive **strict** point generator and the primitive relaxed dual generator has integral $\pi_t$-valuation exactly $R$, and the strict terminal torsion has length $2B-R$. Thus its Bockstein is a unit precisely when the ordinary point generates the entire local group. The trace pairing over $\mathbf Z_p$ identifies the ordinary $\mathbf Z_p$-Cartier dual of $O_t$ with its codifferent. The coefficient dual used here is $\operatorname{Hom}_{O_t}(T,O_t(1))$. If one uses the trace-dual abelian-variety lattice instead, its codifferent generator must be inserted in the second argument before applying the trace. Both native point lattices used here are realized as CM components of the integral Serre twists by the rank-one $O_t$ character and its inverse. This fixes their integral homotheties. Taking adjoining orders gives (3), since $1/\phi_t-1/\phi_{t+1}=p^{-t}$. Equation (4) now gives the density assertions.

For the original curve an independent relative lower density strictly exceeding $p^{-4}$ for surjectivity of these primitive *point* images at their own conductors would force $B=1$, hence $\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)=2$ and $\Sha(E/\mathbf Q)[p^\infty]=0$. No such lower bound for infinitely many study primes follows from the local formula itself.