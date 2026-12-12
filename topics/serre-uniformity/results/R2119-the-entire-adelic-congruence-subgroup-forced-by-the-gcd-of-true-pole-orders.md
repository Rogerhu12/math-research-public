# The adelic congruence subgroup forced by the true pole orders

Let $E/\mathbf Q$ be non-CM, with nonsurjective image at some sufficiently large prime $p$, and $J=j(E)\notin\mathbf Z$. Set
$$
 d_q=-v_q(J)\quad(q\text{ a true pole}),\qquad d=\gcd_q d_q .
$$
Write $G$ for the full adelic image, $A=\mathbf Q^{\rm ab}$, $H=\rho_E(G_A)$, and $K_r(a)$ for the kernel of reduction modulo $r^a$ in $\mathrm{SL}_2(\mathbf Z_r)$, with $K_r(0)=\mathrm{SL}_2(\mathbf Z_r)$.

**Theorem (proved).** With $a_r=v_r(d)$ we have
$$
  H\ \supseteq\ K_2(a_2+1)\times\prod_{r\ {\rm odd}}K_r(a_r).        \tag{1}
$$
The factors are independent even of the complete complementary towers. At two the following stronger inclusions hold in the isolated factor.

* If $d$ is odd, the isolated dyadic subgroup of $H$ is the full inverse image of $A_3$ in $\mathrm{SL}_2(\mathbf Z_2)$.
* If $a_2>0$, it contains the inverse image in $K_2(a_2)$ of the two-dimensional space
$$
 \left\{\begin{pmatrix}x&y\\z&x\end{pmatrix}:x+y+z=0\right\}
       \subset\mathfrak{sl}_2(\mathbf F_2)
$$
under the map $g\mapsto (g-1)/2^{a_2}\bmod 2$.

In particular every odd nonsurjective prime divides $d$. The statement about $H$ is linear and includes arbitrary quadratic twists.

## 1. Removing the pole-prime coordinate

Fix a pole $q$. By [the Tate criterion](R2-exact-tate-local-criterion.md), $q\ge 2p-1$ and $p\mid d_q$. At $q$ itself the residual image is full. Otherwise the nonsplit normalizer description for a prime greater than 37 would apply. The local Tate representation at its own prime, up to a common quadratic twist, has diagonal characters the cyclotomic character and one. Inertia therefore contains a matrix with distinct rational eigenvalues and projective order $q-1>2$. Such an element is neither in the nonsplit torus nor in its inverting coset. By [separation of all large towers over the abelian closure](R2119-all-large-division-towers-are-independent-of-the-complete-complement-over-the-abelian-closure.md) and the usual full residual lifting theorem at $q\ge5$, $H$ contains the isolated $\mathrm{SL}_2(\mathbf Z_q)$. In particular one can erase any determinant-one coordinate there. We cannot simply erase the $q$-coordinate of an arbitrary tame inertia element.

Fix any $r\ne q$. In a Tate basis at every prime $s\ne q$ inertia acts through a common quadratic sign times
$$
               1+d_q t_s E_{12},\qquad (t_s)_{s\ne q}
                               \in\prod_{s\ne q}\mathbf Z_s .
$$
All tuples occur before the sign. Indeed over the maximal unramified extension the unit part of the Tate parameter has roots of every order prime to $q$, and the action on prime-to-$q$ roots of a uniformizer gives the full tame quotient. Choose $t_r=1$ and all other $t_s=0$. The resulting element $\gamma$ is central at every prime other than $r,q$.

Use [transitivity on all primitive points](R2119-simultaneous-transitivity-on-all-primitive-torsion-with-one-large-exceptional-prime.md). By compactness the actual $r$-adic image is transitive on primitive vectors in $\mathbf Z_r^2$: at every finite precision the set of elements sending one specified vector to another is nonempty, and these compact sets are nested. Write $N_v(w)=\det(v,w)v$ in one fixed basis. Conjugation by $g$ sends $N_v$ to $(\det g)^{-1}N_{gv}$. Conjugate $\gamma$ to make its transvection direction the primitive $+1$ eigenvector of any fixed complex conjugation $\sigma$ at $r$. This eigenvector exists even at $2$ by intersecting the rational eigenline with the lattice and taking a primitive generator. The coefficient has only changed by a unit. Since $\det\sigma=-1$, conjugating by $\sigma$ negates the nilpotent term. The commutator with $\sigma$ belongs to $H$, kills the common sign, and has only the $r,q$ coordinates possibly nontrivial. Its $r$-coordinate is
$$
                           1+2d_q u N_v,\qquad u\in\mathbf Z_r^\times .
$$
Its $q$-coordinate has determinant one, so we may now erase it.

By further conjugation and taking the closure of integer powers, $H$ contains the isolated $1+tN_w$ for every primitive $w$ and every $t\in 2d_q\mathbf Z_r$. Pick for each $r$ a pole minimizing $v_r(d_q)$. If it equals $r$, the entire special linear group at $r$ is already available by the first paragraph. Otherwise the asserted transvections are available for $t\in 2d\mathbf Z_r$.

## 2. Generation and the first dyadic quotient

When the coefficient ideal is the whole local ring the elementary upper and lower unipotents generate $\mathrm{SL}_2$ over that ring by row reduction. For any positive level $k$, transvections at that and every deeper level generate $K_r(k)$ topologically. Indeed at each $j\ge k$ the map $K_r(j)/K_r(j+1)\to\mathfrak{sl}_2(\mathbf F_r)$ is injective and additive, and $N_{e_1},N_{e_2},N_{e_1+e_2}$ span the latter space, including in characteristic two. Successive lifting proves the claim. Products of the isolated factors give (1) by closedness.

At two take the same inertia element with $v_2(d_q)=a_2$, and take its commutator with an element moving its direction to any other prescribed primitive vector. Again the $q$-coordinate can be erased and all signs cancel. If $a_2=0$, modulo two this gives a product of distinct transpositions, hence a generator of $A_3$. Every element of $H$ has trivial binary sign, giving equality by (1). If $a_2>0$, modulo $2^{a_2+1}$ these commutators give the differences of the three nonzero-direction nilpotents, since the determinant units are odd. Those differences span exactly the plane in the theorem. This proves both refinements.

## 3. An exact rational image in the minimal pole case

Suppose $d$ is odd and for each $r^{a_r}\parallel d$ the actual image is contained in a nonsplit normalizer $N_r(a_r)$ at that level. This includes $d=p$. Denote the outer characters by $\varepsilon_r$ and the binary sign by $\delta$, all regarded as Dirichlet characters on $\widehat{\mathbf Z}^{\times}$ via the arithmetic cyclotomic character. Then $G$ consists exactly of all $g\in\mathrm{GL}_2(\widehat{\mathbf Z})$ satisfying
$$
 \begin{split}
   &g_r\bmod r^{a_r}\in N_r(a_r),\qquad
     {\rm outer}_r(g_r)=\varepsilon_r(\det g) \qquad (r\mid d),\\
   &\operatorname{sgn}(g_2\bmod2)=\delta(\det g).
 \end{split}                                                        \tag{2}
$$
In particular
$$
             [\mathrm{GL}_2(\widehat{\mathbf Z}):G]
                  =2\prod_{r^{a_r}\parallel d}r^{2a_r-1}(r-1).       \tag{3}
$$

Indeed in the determinant-one kernel of (2) the allowed images at $r^{a_r}$ are the norm-one groups. Their simultaneous surjectivity over $A$ follows from [the attained-level theorem](R2119-the-joint-image-at-every-attained-normalizer-level-over-any-complementary-point.md). To lift any such tuple one can erase all other prime coordinates using (1) and the exact isolated dyadic assertion. All higher lifts in the determinant-one kernel follow again by (1). As the actual determinant is surjective, this proves (2). Finally at determinant one the order of the norm-one group modulo $r^{a_r}$ is $(r+1)r^{a_r-1}$, while the special linear group there has order $(r^2-1)r^{3a_r-2}$. The index at two is two. This proves (3) without any hypothesis of independence among the Dirichlet characters in (2).
