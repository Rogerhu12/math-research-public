# A single rational abelian surface and the global Serre uniformity question

状态：已证明的全量词等价归约；原一致性命题及下述计数上界均尚未证明。会话 Astra-serre-272e3495-20261206；2026-12-08。

Let $E/\mathbf Q$ be non-CM and let $\chi$ be a quadratic character, allowing the trivial character. Write $E^\chi$ for its quadratic twist. For an abelian surface $B/\mathbf Q$ which is $\mathbf Q$-isogenous to $E\times E^\chi$, let
$$
 {\cal P}(B)=
 \{\hbox{geometric principal polarizations of }B_{\overline{\mathbf Q}}\}
/\operatorname{Aut}_{\overline{\mathbf Q}}(B).
$$
A polarization here is the homomorphism to the dual variety. Automorphisms preserve the origin and act by pullback. Write ${\cal P}(B)^{G_{\mathbf Q}}$ for the fixed *classes*. Representability of such a class by a principal polarization defined over $\mathbf Q$ is a separate descent question.

The following statements are equivalent.

1. There is an absolute $C$ such that every non-CM rational elliptic curve has surjective mod-$p$ image for all $p>C$.
2. There is an absolute $U$ bounding $\#{\cal P}(B)$ simultaneously for all the triples $(E,\chi,B)$ above.
3. There is such a bound for $\#{\cal P}(B)^{G_{\mathbf Q}}$.

More generally (1) implies an absolute bound on the number of geometric isomorphism classes of principally polarized surfaces admitting an underlying isogeny over $K$ from $E_K^2$, taken altogether for a fixed $E,K$. The bound is uniform in rational non-CM $E$ and fields $K/\mathbf Q$ of degree at most two. For the reverse direction the fixed classes on **one** unpolarized surface over $\mathbf Q$ already suffice. Each actual exceptional $p>37$ gives such a surface with at least $(p-1)/4$ fixed classes. All these classes have representatives over the same actual quadratic Cartan quotient field.

Thus the equivalence is unconditional. A uniform upper bound in (2) or (3) is the open input. The reduction uses every exceptional coefficient of the original curve, including a single exceptional prime, with no condition on its size relative to the conductor, height, class numbers, pole orders or other primes.

## From a genuine exceptional coefficient to one surface

For $p>37$, a nonsurjective residual image of a non-CM $E/\mathbf Q$ lies in a nonsplit Cartan normalizer. Only containment is used. Choose the associated field $C=\mathbf F_{p^2}$ acting on $E[p]$, with $E[p]$ a rank-one $C$-module. Conjugation by the Galois action on $C$ is either the identity or its Frobenius. This defines $\chi$, with fixed field $K$ of degree at most two. The Weil pairing is the standard alternating form up to a nonzero scalar, and the multiplier of multiplication by $\alpha\in C^\times$ is $\operatorname{Norm}_{C/\mathbf F_p}(\alpha)$.

For $\alpha\in C\setminus\mathbf F_p$ put $B_\alpha=E_K^2/\Gamma_\alpha$, where $\Gamma_\alpha=\{(x,\alpha x):x\in E[p]\}$, and call the quotient $q_\alpha$. These graph subgroups and their quotients are defined over $K$ since $G_K$ commutes with every $\alpha$. If $\operatorname{Norm}\alpha=-1$, the graph is maximal isotropic in $E^2[p]$ for the product pairing. Hence $p\lambda_0$ descends to a principal polarization $\lambda_\alpha$ on $B_\alpha$, with $\lambda_0$ the product polarization. Indeed the polarization descent criterion for an isogeny with kernel inside $\ker(p\lambda_0)$ is isotropy for its alternating pairing; for the descended polarization its kernel is $\Gamma_\alpha^\perp/\Gamma_\alpha$. Here that quotient vanishes. Uniqueness follows from $q_\alpha$ being an isogeny, so the homomorphism $\lambda_\alpha$ is defined over $K$.

We recall explicitly the count used in §4 of G. C. Turcaş, *On Serre's uniformity question and the Bombieri–Lang conjecture*, December 2026. Every geometric elliptic subvariety of $E^2$ has the form $(a,b)E$ for coprime $a,b\in\mathbf Z$. It is isogenous to $E$ by either nonzero projection and $\operatorname{End}_{\overline{\mathbf Q}} E=\mathbf Z$; dividing an integer pair by its gcd preserves the image. The subgroup intersects $\Gamma_\alpha$ trivially: if $(ax,bx)\in\Gamma_\alpha$, Bézout gives $x\in E[p]$ and $(b-a\alpha)x=0$. The element $b-a\alpha$ is nonzero in $C$. The connected inverse image of any elliptic subvariety of $B_\alpha$, meaning the identity component of its inverse image, gives one of these subgroups. Hence every elliptic subvariety of $B_\alpha$ is an isomorphic image of $E$, and the restriction of $\lambda_\alpha$ to the image of $(a,b)E$ is $p(a^2+b^2)\lambda_E$. Exactly the images of the two coordinate factors have polarization degree $p$, where degree on an elliptic curve means the degree of the ample line bundle inducing its polarization.

An isomorphism of two polarized $B_\alpha,B_\beta$ must permute these two distinguished factors, acting on each by a sign since $E$ has only the automorphisms $\pm1$. Its composite with $q_\alpha$ agrees with $q_\beta$ times that signed permutation on both factors, hence on $E^2$. Comparing kernels gives $\beta\in\{\alpha,-\alpha,\alpha^{-1},-\alpha^{-1}\}$, and the same signed permutations realize all these equivalences. There are $p+1$ elements of norm $-1$, of which at most two are scalar. This produces at least $(p-1)/4$ distinct geometric polarized classes.

We now identify all their underlying surfaces over $K$. The Möbius action of $\mathrm{GL}_2(\mathbf F_p)$ is transitive on $C\setminus\mathbf F_p$: given $\alpha,\beta$ there, write $\beta=r+s\alpha$, $r,s\in\mathbf F_p,\ s\ne0$. The stabilizer of any nonrational slope is a nonsplit Cartan; in the basis $1,\alpha$ its determinants are the norms from $C^\times$, which fill $\mathbf F_p^\times$. We may therefore achieve determinant one in each transport. Lift a determinant-one transporter to $\mathrm{SL}_2(\mathbf Z)$ using elementary matrices. Acting on $E^2$, it transports the graph of $\alpha$ to that of $\beta$ (with slope $(c+d\alpha)/(a+b\alpha)$ for a matrix with rows $(a,b),(c,d)$). The denominator is nonzero because $\alpha\notin\mathbf F_p$. Thus all $B_\alpha$, including every nonrational slope of arbitrary nonzero norm, are isomorphic as unpolarized abelian varieties over $K$.

Choose nonzero $\tau\in C$ of trace zero. Then $g\tau g^{-1}=\chi(g)\tau$, so $\tau$ gives a $G_{\mathbf Q}$-equivariant isomorphism $E[p]\to E^\chi[p]$ after transporting through a twisting isomorphism over $K$. Its graph defines a subgroup over $\mathbf Q$ and a genuine rational surface
$$
 B=(E\times E^\chi)/\Gamma_\tau.
$$
Over $K$ this is $B_\tau$, and the preceding transports put all the polarizations on this single surface. Their geometric classes are $G_{\mathbf Q}$-invariant: an element acting nontrivially on $C$ sends the polarized slope $\alpha$ to $\bar\alpha=-\alpha^{-1}$, which represents the same polarized isomorphism class by the signed interchange. The class of a principal polarization on fixed $B_{\overline{\mathbf Q}}$ modulo its automorphisms is exactly the isomorphism class of the polarized pair with this underlying surface. This establishes the asserted lower bound on (3), proving (3) implies (1).

## From Serre uniformity to bounded isogenies for elliptic squares

Assume (1). There is a fixed integer $M\ge1$ with the following property. For each rational non-CM $E$, every $K/\mathbf Q$ of degree at most two and every prime $\ell$, the unital $\mathbf Z_\ell$-algebra generated by $\rho_{E,\ell^\infty}(G_K)$, in a basis of $T_\ell E$, contains
$$
                        M^2 M_2(\mathbf Z_\ell).                    \tag{1}
$$
For $\ell>\max(C,3)$ the residual image over $\mathbf Q$ is full. Its subgroup from $G_K$ has index at most two, hence contains $\mathrm{SL}_2(\mathbf F_\ell)$. For example the elementary unipotents of odd order map trivially to an order-two quotient. The matrices of this subgroup span the full matrix algebra: subtract the identity from the two elementary transvections to get the matrix units $e_{12},e_{21}$, and use their products. By Nakayama's lemma the integral algebra is already $M_2(\mathbf Z_\ell)$. This argument uses marginal $\ell$-adic images and needs no independence between primes.

At each prime in the remaining finite set the fixed-prime uniform open image theorem of Keisuke Arai gives an $n(\ell)$, independent of $E/\mathbf Q$, for which the image over $\mathbf Q$ contains the principal special-linear congruence subgroup of level $\ell^{n(\ell)}$. In the formulation with finitely many exceptional $j$-invariants, each such non-CM invariant is covered by Serre's open image theorem on a fixed model. All its rational quadratic twists retain the squares of the unipotents of that model pointswise in the image because scalar signs disappear on squaring. Increasing $n(\ell)$ once absorbs that extra factor of two. Passing from $G_{\mathbf Q}$ to $G_K$ again retains the square of every image element. We therefore have the two unipotents $1+\ell^{a_\ell} t e_{12}$, $1+\ell^{a_\ell}t e_{21}$ for all $t\in\mathbf Z_\ell$, with $a_\ell$ bounded independently of $E,K$. Subtracting $1$, then multiplying in both orders, gives $\ell^{2a_\ell}e_{ii}$ and all $\ell^{2a_\ell} e_{ij}$. Take $M=\prod_{\ell\le\max(C,3)}\ell^{a_\ell}$. Property (1) holds in all bases, since the scalar multiple of the full matrix algebra is conjugation-invariant. See Arai, *On uniform lower bound of the Galois images associated to elliptic curves*, Journal de Théorie des Nombres de Bordeaux **20** (2008), Theorems 1.2–1.3.

Let $f:E_K^2\to B'$ be any $K$-isogeny. Pull $T_\ell B'$ back along $f$ on rational Tate spaces and call the resulting lattice $L_\ell\subset V_\ell E\otimes\mathbf Q_\ell^2$. It equals the standard $T_\ell E\otimes\mathbf Z_\ell^2$ away from the finitely many primes dividing $\deg f$. The Galois action is on the first factor. Let $\widetilde L_\ell=M_2(\mathbf Z_\ell)L_\ell$, with the endomorphisms acting on that same factor. Then
$$
 M^2\widetilde L_\ell\subseteq L_\ell\subseteq\widetilde L_\ell.
$$
By using the diagonal projectors and the transposed matrix units, a lattice stable under every matrix unit has exactly the form $T_\ell E\otimes\Lambda_\ell$ for a lattice $\Lambda_\ell\subset\mathbf Q_\ell^2$ in the second factor. Choose one $b\in\mathrm{GL}_2(\mathbf Q)$ carrying all standard second-factor lattices to these $\Lambda_\ell$. Indeed their intersection on the diagonal $\mathbf Q^2$ is a rank-two lattice between $D\mathbf Z^2$ and $D^{-1}\mathbf Z^2$ for some integer $D$. The Chinese remainder theorem in that finite quotient shows that its $\ell$-adic completions are the given lattices, and its integral basis gives $b$.

The rational matrix $b$ acts on the two copies of $E$ as a $K$-quasi-isogeny. The map $f\circ b\circ[M^2]$ takes the standard integral lattice at every prime into $T_\ell B'$, with index dividing $M^8$ globally, because the combined cokernel is killed by $M^2$ and has at most four local generators. It is a genuine $K$-isogeny. To see integrality directly, write the quasi-isogeny $s^{-1}u$ with $u$ an integral homomorphism. The verified inclusions imply $u(E^2[s])=0$ prime by prime; it factors through multiplication by $s$. Consequently the kernel of the resulting isogeny is killed by $M^2$ (both source- and target-lattice elementary divisors agree), and the number of possible kernels is bounded by the number of subgroups of $(\mathbf Z/M^2)^4$. This bound is independent of $E,K$. Thus up to $K$-isomorphism every target occurs as $f_H:E_K^2\to E_K^2/H$ in a uniformly finite list.

For each such $H$, pulling back a geometric principal polarization along $f_H$ gives a positive definite integral symmetric $2\times2$ matrix $S$. Here we identify the source with its dual using $\lambda_0$. The Rosati involution on $M_2(\mathbf Z)$ is transpose, and the degree of the isogeny defined by $S$ is $(\det S)^2$. Thus
$$
       (\det S)^2=\deg(f_H^\vee\lambda f_H)=(\deg f_H)^2,
       \qquad 0<\det S=\deg f_H\le M^8.
$$
The pullback is injective on homomorphisms. The stabilizer of $H$ in $\mathrm{GL}_2(\mathbf Z)$ acts by changes of basis on these matrices and descends to automorphisms of the target; it contains the principal congruence subgroup modulo $M^2$. The number of its orbits of positive definite integral symmetric binary forms of determinant at most $M^8$ is bounded solely in terms of $M$. Explicitly, Gauss reduction under $\mathrm{GL}_2(\mathbf Z)$ arranges $|2s_{12}|\le s_{11}\le s_{22}$, hence $3s_{11}^2/4\le\det S$; this bounds all three coefficients. Passing to the stabilizer multiplies that upper count by at most $|\mathrm{GL}_2(\mathbf Z/M^2)|$ (take index one for $M=1$). No extra field degree or multiplicity of quadratic twists enters.

This proves the stronger upper assertion for the whole $K$-isogeny class. In particular a $B$ appearing in (2) is such a target over $K=\mathbf Q(\chi)$, whereas its geometric polarizations can be counted after every field extension. This proves that the first statement implies the second, and (2) immediately gives (3).

## What remains for an unconditional bound

The proof of the equivalence does not use Bombieri–Lang. Turcaş's December 2026 preprint, Lemma 2.2 and Proposition 4.3, instead gives a sufficient upper estimate from weak Bombieri–Lang in arbitrary dimension: the distinct polarizations lift to points of the fixed three-dimensional fine moduli variety $\mathcal A_2(29)$ over the same $K(E[29])$, of uniformly bounded degree. Brunebarbe's geometric general-type theorem alone does not bound its points as the field varies. In this note the lower bound and its rational graph are proved directly. The upper bound on the actual invariant polarization classes in (3), without assumption (1), would suffice for the original conjecture; no such absolute upper bound is proved here.

Sources: [Turcaş, §§2 and 4](https://hexagonmath.org/pdf/2612.00801v1#page=12), [Arai, primary publication](https://www.numdam.org/articles/10.5802/jtnb.614/), [Serre, original open image theorem](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf).
