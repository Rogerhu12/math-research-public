# R3188 — A fixed 3-depletion splits both genuine ordinary modular quotients into CM elliptic powers with uniformly bounded isogeny exponent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-fixed-degree-three-depletion-splits-both-genuine-ordinary-modular-quotients-into-cm-elliptic-powers-with-uniformly-bounded-isogeny-exponent.md)。以下保留全部证明正文。

# A fixed 3-depletion splits both genuine ordinary modular quotients into CM elliptic powers with uniformly bounded isogeny exponent

Let $K=\mathbf Q(\sqrt{-3})$ and $E_1:y^2=x^3+1$. In the [two actual global point rows](../notes/2026-12-13-single-global-points-with-no-growing-external-denominator-for-the-two-ordinary-division-logarithm-lattices.md), let $A=A_{D,p}^+$ denote the primitive modular abelian quotient of either ordinary weight-two CM newform $f=f_{D,p}$. Let $N$ be its new level and $g=\dim A$. These forms are induced from $K$ by a character of infinity type $(1,0)$ whose finite twist varies only by the indicated Teichmüller character at a single prime above $p$. The old finite factors come from a fixed list.

There is an integer $c=c_{D,p}$ bounded independently of $D,p$ and a finite abelian extension $L_p/K$ of degree $O((p-1)^2)$ such that there are isogenies
$$
                  A\ \underset{v}{\stackrel{w}{\rightleftarrows}}\
                         E_1^g\quad\text{over } L_p,\qquad
                    vw=[c],\quad wv=[c].                                \tag{1}
$$
Thus both rows, including the reference row, have an isomorphism of integral $p$-adic Tate lattices through a genuine algebraic isogeny for every sufficiently large $p$. The bound in (1) is for the exponent of a kernel. Its cardinality can grow with $g$. An intermediate modular factor is actually isomorphic as an unpolarized abelian variety to $E_1^g$. The classical geometric isogeny to some power of a CM elliptic curve is treated by [Ribet, *Twists of modular forms and endomorphisms of Abelian varieties*, §§4–5](https://math.berkeley.edu/~ribet/Articles/annalen_253.pdf). Here a single old-place projection gives the bounded exponent and deals with all complex embeddings of the differential at once.

## The 3-depleted copy

The induction discriminant gives $3\mid N$ in both rows. Set
$$
 H=\Gamma_1(3N)\cap\Gamma_0(9N),\qquad
 \pi:X_H\longrightarrow X_1(N),\qquad d=[\Gamma_1(N):H]
$$
using the effective index if necessary. Only the level at $3$ changes, by at most two fixed congruence steps, so $d$ is bounded independently of $p$. The matrix $u=\left(\begin{smallmatrix}1&1/3\\0&1\end{smallmatrix}\right)$ normalizes $H$. Indeed the conjugated diagonal entries differ from the original ones by $\pm c_0/3$ and the upper right changes by $(d_0-a_0)/3-c_0/9$ for a matrix with entries $a_0,b_0,c_0,d_0$ in $H$. Also $u^3$ acts trivially on the quotient. Denote the corresponding automorphism of the Jacobian by $U$ and put
$$
                  D=1-\tfrac13(1+U+U^2).
$$
The idempotent is independent of which inverse convention defines $U$. It is the orthogonal projection for the Petersson inner product away from the $U$-invariants. The operator $3D$ is an actual integral endomorphism.

Let $i:A^\vee\hookrightarrow J_1(N)$ be the dual of the optimal quotient. Use $\pi^*$ and $\pi_*$ on Jacobians. Define
$$
                  B=\operatorname{im}\big((3D)\pi^*i\big)\subset J_H .
$$
In the complex tangent space one may use the antiholomorphic realizations of the newform lines with their Petersson metric. Pullback sends each original line to its old line at the higher level. Equivalently one can work on the conjugate holomorphic spaces. For every conjugate $h$ of $f$, the projection is its $3$-depletion $h^{[3]}$. The complementary projection is $a_3(h)h(3z)$ because $3\mid N$ and $a_{3n}(h)=a_3(h)a_n(h)$. On the surviving Fourier indices $n$ one has $n\equiv1\bmod3$. Indeed prime-to-$3$ ideals of $K$ have norms congruent to one modulo three, as inert primes have even norm exponent. Thus translation acts on **every** surviving holomorphic line by the same $\zeta_3$, including the embeddings which move $\zeta_3$ in the coefficient field. It acts on the antiholomorphic lines by the common conjugate. The image is $U$-stable since its connected tangent space is stable. All projected eigenlines are nonzero and linearly independent, for example by their distinct systems of good Hecke eigenvalues and their nonzero first coefficient.

Consequently the period lattice of $B(\mathbf C)$ is stable under scalar $\mathcal O_K=\mathbf Z[\zeta_3]$. It is a torsion-free rank-$g$ module over that principal ideal domain, hence has an $\mathcal O_K$-basis of $g$ vectors. They are complex linearly independent since their lattice spans the whole real tangent space. A complex linear change of basis identifies $B(\mathbf C)$ with $(\mathbf C/\mathcal O_K)^g$. The resulting abelian-variety isomorphism over $\overline{\mathbf Q}$ gives $B\simeq E_1^g$. No polarization assertion is needed.

## The cost of returning to the actual new quotient

The correspondence $P=\pi_*(3D)\pi^*$ preserves $i(A^\vee)$. Adelically this is a correspondence supported at $3$: $u$ lies in the original compact group outside $3$, including the $\Gamma_1(p)$ subgroup at $p$. The correspondence commutes with the good spherical Hecke operators. Strong multiplicity one and the one-dimensional newvector line at the exact conductor imply that the simultaneous eigenspace of each original conjugate in level $\Gamma_1(N)$ is its single line. This also excludes contributions from other old lines after taking the trace down.

In the index-normalized Petersson inner product the squared norm of $3h(3z)$ is that of $h$, by the unitary determinant-normalized right translation of a weight-two vector; the same equality follows by changing variables on a common finite-index subgroup. Without index normalization, the lifted vector has squared norm $d$ times its original one. Orthogonality of $D$ and adjunction of pullback and trace therefore give the eigenvalue of $P$ on the original line as
$$
            3d\,\frac{\|Dh\|^2}{\|h\|^2}
                    =3d\left(1-\frac{|a_3(h)|^2}{9}\right).
$$
The ratio on the left uses both norms at the lifted level. If the ramified prime of $K$ over $3$ divides the Hecke conductor, $a_3(h)=0$. Otherwise its one Euler root has absolute square $3$ at every complex embedding. Thus the eigenvalue is the same integer $c=3d$ or $2d$ on the entire factor. A homomorphism between complex abelian varieties is determined by its differential, so $P i= i[c]$.

In fact $\pi_* B\subset i(A^\vee)$, by the formula for the composite and surjectivity onto $B$. Let $u_1:A^\vee\to B$ be the indicated map and $v_1:B\to A^\vee$ the restriction of pushforward in this identification. Then $v_1u_1=[c]$, and $u_1v_1=[c]$ follows after precomposition by the surjection $u_1$. Dualize and use the product principal polarization on $E_1^g$ to obtain the geometric isogenies in (1).

## Definition field and the actual tower points

Choose a fixed old ideal $\mathfrak c$, stable under conjugation, containing the conductors of all the old finite twists in both rows and of $E_1$. The ray class field $L_p=K_{\mathfrak c p}$ has degree $O((p-1)^2)$ because $p$ splits and the old level is fixed. It may be enlarged by a fixed old ray field without changing the bound. On restriction to $G_{L_p}$, each conjugate inducing character and its complex conjugate give the two characters of $E_1$. More explicitly, after matching the holomorphic or conjugate infinity type, their quotient is of finite order, with conductor dividing $\mathfrak c p$. This comparison is valid for the $\ell$-adic realizations at any fixed auxiliary $\ell\ne p$. The usual induced representation of a CM theta newform gives $V_\ell A\simeq V_\ell(E_1^g)$ on this group, first after algebraic scalar extension and then by semisimplicity and character descent. The isogeny theorem gives an isogeny $\phi:A\to E_1^g$ defined over $L_p$. Every geometric homomorphism $h:A\to E_1^g$ is defined there: $h\phi^{-1}$ belongs to $M_g(K)$, and all those rational endomorphisms are defined over $K$. The reverse homomorphisms descend in the same way. This establishes (1) over the asserted field, separately from the choice of analytic coordinates for $B$.

All points in the [global Heegner comparison](../notes/2026-12-13-global-heegner-logarithm-generators-of-the-original-ordinary-division-lattices-using-two-tame-orbits-per-conductor.md) are defined in $K^{\rm ab}$, so (1) transports the integral points of both rows to genuine tuples in $E_1(K^{\rm ab})$. There is also a finite simultaneous bound. At depth $b$ use the old ideal enlarged once to include the fixed markings, cusp fields and modular maps. At $p$ write a CM torus unit as $(t_1,t_2)$. The subgroup
$$
          t_1/t_2\equiv1\bmod p^{2b+3},\qquad t_2\equiv1\bmod p
$$
fixes all the marked divisors and diamonds occurring up to that depth. Indeed the original unipotent translation and its inverse have denominators at most $p^i$ for $i\le b$, and the second orbit uses at most one extra degree-$p$ isogeny before a translation of smaller depth. In a fixed integral CM basis conjugating a matrix congruent to the identity modulo $p^{2b+3}$ through these transformations leaves it congruent to the identity modulo $p$, hence trivial on the $p$ marking. The split idempotents giving that basis are integral away from the fixed old primes. The scalar $t_2$ commutes with the transformations and its residue is one on the $p$ marking. This proves the claim by CM reciprocity. The subgroup also fixes $L_p$ after the old conditions are imposed. Its index at $p$ is $(p-1)^2 p^{2b+2}$. In particular a single abelian field of degree $O((p-1)^2p^{2b+2})$ suffices for the transported tuples. The wild local quotient here has one cyclic direction.

Under (1) the chosen differential is transported by $w^{-1}=v/c$ in the rational homomorphism category. At all large $p$ this comparison introduces no $p$-primary isogeny denominator, including on the reference row. The index of the original local logarithm lattices still concerns the chosen differential. Neither a global division on all coordinates nor a bound for the first strict inclusion across infinitely many $p$ follows from (1) alone.
