# The whole primary of every split-prime angular twist on the deep wild characters and the exact local error of integral Iwasawa specialization

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, a sufficiently large $p\equiv1\bmod 360$, and one ordinary CM determination. Put $\Gamma=\operatorname{Gal}(K^-/K)$ for the anticyclotomic $\mathbf Z_p$-extension, $S=\gamma-1$ for a generator, and $D=\mathbf F_p[[S]]$. Write
$$
 M=\bigoplus_i (D/S^{b_i})^2,\qquad b_1\ge\cdots\ge b_k>0,\qquad B=\sum b_i .
$$
This is the original residual terminal module with its alternating presentation. Its positive Katz measure has $\mu=0$ and $\lambda=2B$. See the [original alternating elementary divisors](2026-12-12-successive-exact-minima-of-divided-inert-katz-degrees-recover-the-original-residual-anticyclotomic-module.md) and their [true wild character realization](2026-12-13-two-inert-primes-determine-every-original-residual-anticyclotomic-elementary-divisor-from-the-exact-katz-degree-distribution.md).

Let $\theta$ be an arbitrary $p$-power ray character whose conductor consists of good degree-one places $v\nmid p$ of $K$ above split rational primes. The two characters on conjugate prime ideals may be chosen independently. Write $T$ for the precise support of the conductor, $p^a$ for the order of $\theta$ (use $a=0$ for the trivial character), and $O=\mathbf Z_p[\mu_{p^a}]$. At each active $v$ let $f_v\in\mathbf Z_p$ be the exponent of its arithmetic Frobenius in $\Gamma$. Define
$$
 r_v=\begin{cases}
       p^{v_p(f_v)},&\text{if the old CM Frobenius equals $1$ modulo $p$ at }v,\\
       0,&\text{otherwise}.
     \end{cases}
 \tag{1}
$$
Every $f_v$ here is nonzero. At active $v$ the residue cardinality is one modulo $p$, so the old-Frobenius test has the same answer on the conjugate Tate-dual determination, after transporting the places if necessary.

**Theorem.** The primitive ordinary Katz measure for $\psi\theta$ on $\Gamma$ has
$$
                   \mu_\theta=0,\qquad \lambda_\theta=2B+\sum_{v\in T}r_v.
 \tag{2}
$$
The dual native usual Selmer over $K^-$ is a torsion $O[[S]]$-module with the same invariants and with no nonzero finite submodule. At a primitive $\nu$ of wild order $p^t$ use $O_t=\mathbf Z_p[\zeta_{p^t}]$ and $\pi=\zeta_{p^t}-1$. If
$$
                p^{t-a}\ge b_1+1+\max_{v\in T}r_v,\qquad t\ge\max(a,1),
 \tag{3}
$$
with the empty maximum zero, then the twist $\psi\theta\nu$ has **whole usual primary** isomorphic to $M$ in elementary exponents, independent of $\theta$. This is induced on the determining truncation through $\pi^{b_1+1}$ by comparison in common finite Galois cohomology, identifying $S$ with $\nu(\gamma)-1$. In particular each twist has point rank zero and a nonzero CM central value. There is a canonical local-control exact sequence for its native Iwasawa specialization
$$
       0\longrightarrow\bigoplus_{v\in T} H^1(K_v,T_{\theta\nu})
          \longrightarrow X_\theta\otimes_{O[[S]],\nu}O_t
          \longrightarrow G_{\theta\nu}^{\,\vee}\longrightarrow0,
 \qquad H^1(K_v,T_{\theta\nu})\simeq O_t/\pi^{r_v}.
 \tag{4}
$$
In (4) $T_{\theta\nu}$ is the compact line, $G_{\theta\nu}$ denotes the discrete usual group on its Cartier-dual determination, and $X_\theta$ is the matching big dual. Use compatible inversion in the wild coefficient when labeling a dual representation. The first and last terms are intrinsic; no splitting of (4) is asserted. The same statement gives the usual group of the chosen line itself on taking the dual determination. For
$$
                        p^{t-a}>2B+\sum_{v\in T}r_v
 \tag{5}
$$
the primitive Katz evaluation, including its interpolation factor at $p$, has exact $\pi$-valuation $2B+\sum r_v$. Both (3) and (5) can be made uniform over the entire table of one- and two-sided characters on any finite set of split-prime ray quotients, using the maximum allowed $a$ and all the indicated $r_v$.

For a single rational $q=v\bar v$ splitting completely in $\mathbf Q(E[p^b])$, $b\ge1$, both integers in (1) equal $p^h$, where
$$
 h=v_p\!\left((\alpha/\bar\alpha)^{p-1}-1\right)-1\ge b-1,
 \qquad \alpha=\psi(v),
 \tag{6}
$$
using an embedding above $p$. A one-sided branch has degree $2B+p^h$ and every primitive two-sided branch has degree $2B+2p^h$, at all available orders. As $q$ varies in this completely split family,
$$
                   \Pr(h=b-1+j)=(1-p^{-1})p^{-j},\qquad j\ge0.
 \tag{7}
$$
This law persists after prescribing $v_p(q-1)=b$, and after conditioning on any allowed conjugacy-invariant prescription for the simultaneous reductions of fixed rational points in the division-Kummer extension through $p^b$. Thus one can impose the point-spanning test of the [full ray theorem at the center](2026-12-13-one-fully-split-prime-transfers-the-original-residual-tate-shafarevich-group-throughout-the-two-sided-ray-family-and-an-euler-product-counts-all-study-primes-simultaneously.md) and independently attain the minimal or any prescribed larger local error in (4). In particular, if $(p-1)p^{b-1+j}\ge b_1+1$, then for a relative fraction $1-p^{-j-1}$ one has (3) simultaneously on every order-$\le p^b$ branch at all $t\ge2b+j$. The one-place Frobenius-depth calculation is related to the [short-prime theorem for ordinary reduction](2026-12-13-many-short-ordinary-reduction-primes-detecting-every-small-marked-point-and-reversing-the-usual-local-condition-in-a-bounded-wild-layer.md), which studies a different family of primes with $v_p(\#E(\mathbf F_q))=1$, their point detection and their relaxed field Selmers.

## Why split active primes become unramified finite conditions

Global class field theory over the class-number-one field identifies the free pro-$p$ anticyclotomic quotient of the two study-place principal-unit groups with the quotient by their diagonal. The global units have order prime to $p$. If $(\alpha)=v$, the anticyclotomic Frobenius exponent is consequently, up to sign and a $p$-adic unit, $\log_p(\alpha/\bar\alpha)/\log_p(1+p)$. If this vanished the algebraic number $\alpha/\bar\alpha$ would be a root of unity in the split completion and therefore a global root of unity. Its divisor $v-\bar v$ rules that out. This gives (6) where applicable.

At an active split place use an inertia generator and a lift of Frobenius, and let $x_v,y_v$ be the differences from one of their actions on $T_{\theta\nu}$. Then $v_\pi(x_v)\ge p^{t-a}$. When the old Frobenius is nontrivial modulo $p$, $y_v$ is a unit. Otherwise the wild factor in $y_v$ contributes valuation $p^{v_p(f_v)}=r_v$ under (3). Indeed $t>v_p(f_v)$ there. The unramified tame multiplier differs from $1$ to valuation at least $p^{t-a}>r_v$, and the old multiplier differs from $1$ by a multiple of $p$. The wild term alone decides the valuation, giving $v_\pi(y_v)=r_v$ in both cases.

The full local cochains are represented by the tame Koszul differentials for $(x_v,y_v)$: the residue cardinality is $1$ modulo the order of $\theta(I_v)$, so the geometric sum occurring in the tame relation is exactly $1$ at this nontrivial character. Thus $H^0=0$, and $H^1$ is cyclic of length $r_v$ and is rationally zero. A local compact cocycle representing its generator has Frobenius value $1$ and inertia value $x_v/y_v$. For the finite coefficient modulo $\pi^H$, $H=b_1+1$, the representing cocycle has zero inertia value, since $v_\pi(x_v/y_v)\ge H$. The class itself can have length less than $H$: the unramified line has the Frobenius coboundaries for $y_v$ in common on both sides. This identifies the *entire* true finite condition with the original unramified finite condition. Equivalently take the connecting image of the invariants in the corresponding discrete coefficient. There is no global torsion correction because the old residual CM character is nontrivial.

Globally $\theta$ is trivial on $O_t/\pi^H$ under (3). At the split study places the ordinary conditions are complementary full and zero with vanishing residual invariants for the relevant line and dual, as in the original finite coefficient theorem. At the old additive places the old prime-to-$p$ inertia kills local cohomology. At all other places use the unramified condition. The finite Selmer groups on the full truncation consequently agree with those of $\psi\nu$ over the same ring. The original has only the factors specified by $M$, all shorter than $H$. The equality excludes any new factor of length at least $H$ and any divisible group. The finite group is the whole primary on this CM component by Kummer. Nonvanishing of the complex center also follows from the [rank-zero converse for CM newforms of arbitrary nebentype, Burungale–Tian, Theorem 3.1](https://arxiv.org/pdf/2506.03465v2#page=5), applied to the induced character and its Bloch–Kato condition by Shapiro.

## The two characteristic computations and the local kernels

On reducing the integral full Katz array for the finite tame quotient modulo the coefficient uniformizer, evaluation at any $p$-power tame character is augmentation. The projection to trivial tame character omits one Euler factor per active prime. Hence for the primitive tame measure, up to reciprocity labels and unit period,
$$
       \overline{\Theta}_{\theta}(S)=
          \overline{\Theta}_{0}(S)\prod_{v\in T}
             \bigl(1-\bar d_v(1+S)^{\pm f_v}\bigr).
 \tag{8}
$$
Here $d_v$ is the old Euler multiplier. A prime with $\bar d_v=1$ supplies degree $p^{v_p(f_v)}$, and each other prime supplies a unit. None of these factors is the zero series. The [integral ray Coleman comparison](2026-12-12-successive-exact-minima-of-divided-inert-katz-degrees-recover-the-original-residual-anticyclotomic-module.md) supplies the integral normalization, and the original measure has residual degree $2B$. This proves (2) analytically. Evaluating a series of this residual degree at $S=\nu(\gamma)-1$, a uniformizer times a unit, gives the asserted exact valuation when (5) holds.

At all active primes use the strict compact complex over $L=O[[S]]$. Its degree-two module is $X_\theta$. To check this identification, the dual discrete condition at each of these places in the tower is unrestricted. The actual discrete degree-one local group there is zero: the tower is unramified at $v$, with open decomposition group by $f_v\ne0$. The final residue Galois group has $p$-cohomological dimension zero. On inertia the tame $p$-generator has nontrivial finite multiplier; its difference acts surjectively on the divisible rank-one coefficient, giving zero inertia degree-one cohomology. Inflation–restriction gives the claimed vanishing. The unrestricted discrete local complex contributes no degree-zero correction to the global ordinary Selmer group at this place. At the remaining places the ordinary complex gives the usual groups, with invariants as above. Compact duality thus gives the asserted degree-two identification. In big compact coordinates the full local complex at $v$ is the Koszul complex on $x_v$ and $d'_v(1+S)^{f_v}-1$, where $d'_v$ includes the old and tame unramified scalars. This pair has no common height-one divisor: the first is a scalar uniformizer power times a unit, and the second stays nonzero modulo the uniformizer. Its only cohomology is finite in degree two. At a finite wild character the same two entries can have a nonunit common divisor, which accounts for the change in (4).

The global strict complex has a two-term square free presentation in degrees one and two. Perfectness follows from the global/local cone, the residual invariants and their dual vanishing give this amplitude, and puncturing by the unramified two-term models preserves Euler rank zero. Reduce its determinant modulo the uniformizer of $O$ and reinsert the old unramified subcomplexes. By the strict-to-unramified triangles this determinant is associated to $\det A(S)$ times the same local residual Euler factors as in (8), in the compact Tate convention. Their orders agree since the residue cardinality equals one modulo $p$. The determinant is nonzero, of residual order $2B+\sum r_v$. This proves the algebraic invariants, as well as injectivity of the matrix over $L$. Hence $X_\theta$ has a free resolution of length one and no nonzero finite submodule by depth over the regular local ring of dimension two.

At the finite character, degree two is $X_\theta\otimes_{L,\nu}O_t$ by right exactness and derived control for the strict complex. The same compact conditions apply everywhere except that the usual condition at each active prime inserts the truncation through degree one of full local cohomology. That local term has degree-zero group zero and degree-one group $H^1(K_v,T_{\theta\nu})$ of length $r_v$. The previously proved finiteness and absence of global residual invariants make the compact usual degree-one group zero. The resulting cohomology sequence is (4). In particular the local summands in that sequence persist even if the old primary were trivial on a particular positive wild character. The measure's entire excess degree over $2B$ has a finite specialization contribution at the named places.

## The depth law at a completely split prime

For fixed $p$, large enough that the split CM image contains the two full principal-unit factors, conditional on Frobenius being the identity on $E[p^b]$ its two higher components vary with Haar measure on $(1+p^b\mathbf Z_p)^2$. This follows from the local CM inertia characters at the two study primes and Chebotarev in every finite quotient. The two logarithms divided by $p^b$ are independent uniform elements of $\mathbf Z_p$. Their difference gives $h-(b-1)$ by (6), so it has the geometric valuation law (7). Their sum determines $v_p(q-1)-b$. Their sum and difference are independent since $p$ is odd. The formula descends from degree-one prime ideals to rational split primes by symmetry under interchanging the two places.

To include fixed rational-point Kummer conditions through $p^b$, take the compositum of the old division field with the fields of $p^b$-division of the indicated points. Its group over the division field embeds by translations in a sum of copies of $E[p^b]$. The old scalar $-1$ acts on these translations by negation. Commutators with any lift of that scalar therefore contain the entire translation subgroup because $2$ is a unit. Every subextension abelian over $K$ is consequently contained in $K(E[p^b])$. The higher CM division extension over $K$ is abelian and so does not further constrain the Kummer rows. This proves the asserted independence, including for invariant spanning tests. The final range statement follows by inserting $h\le b-1+j$ into (3). The depth law and the whole group comparison describe the fully split ray family; neither provides horizontal nonvanishing for the original rank-two curve.