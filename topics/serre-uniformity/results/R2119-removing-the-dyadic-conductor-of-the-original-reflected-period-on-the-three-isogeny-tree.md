# Removing the entire dyadic conductor of the original reflected period using the 3-isogeny tree

**Proved.** Let $E/\mathbf Q$ be non-CM, $p$ a sufficiently large exceptional prime, $C,N$ its original nonsplit Cartan and normalizer, and $x$ its original marked point. Let $k=\mathbf Q(i)$ and $\chi=\chi_{-4}$. Marking at the auxiliary prime $3$ consists of a pair of vertices in the local tree, or equivalently an isogeny segment. Its length is bounded below in the proof by the number of distinct neighbors needed to avoid the zeros of a weight-one form.

**Theorem.** There is a finite Gaussian character $\nu$ of angular order $m\gg\log p$, with $\eta=\nu/\nu^{c_k}$, such that, for **each sign** $\epsilon=+,-$, a trivial-central-character weight-two system $f_\epsilon$ has all of the following properties:

1. Its exact conductor is $3^{a_\epsilon}p^2$, with $a_\epsilon>0$ odd. In particular it is spherical at two. One has $3^{a_+}\ll p^2$ and $3^{a_-}\ll p^5$, with absolute constants.
2. There is an original $C$-invariant $f_\epsilon$-differential of $N/C$-sign $\epsilon$, nonzero at the original $x$ with its selected $3$-marking. No dyadic marking is required for this differential. The negative sign on the actual exceptional Galois image is the character of its actual Cartan field.
3. The same $f_\epsilon$ has
$$
 L(f_\epsilon,1)\,L(f_\epsilon\otimes\chi,1)\,
 L(1/2,\operatorname{BC}_{k}\pi_{f_\epsilon}\otimes\eta)\ne0 .
$$
The angular order of $\eta$ is $m/(m,2)$. Both congruence classes of $p\bmod4$ are covered. The $3$-markings lie in the projective $3$-power torsion field, a solvable extension since $GL_2(\mathbf F_3)$ is solvable and all higher kernels are $3$-groups.

The proof converts a dyadic average at a single point, whose reflected Hermitian form has both signs, to a two-variable pairing on the original connected modular curves. The field-cutting character $\chi$ determines which determinant components are accessible. Its value at $3$ is essential. The statement gives no bound independent of $p$ for the length of the auxiliary $3$-segment.

## Local types and determinant components

By the [initial reflected-period theorem](R2119-three-nonzero-central-values-on-the-original-normalizer-quotient-from-gaussian-weight-one.md), choose a nonvanishing original Gaussian weight-one vector belonging to $\pi=\mathrm{AI}_k\nu$, with $p$-angle $m\gg\log p$, large enough that $m>4$. It has $C$-trivial $p$-line and fixed dyadic principal level. Write $V=\pi_p^{K(p)}$, and select an irreducible finite compact type $W$ in the dyadic vector, leaving the actual evaluation on $V[1]\otimes W$ nonzero. This is possible by decomposing the bounded finite dyadic representation and freezing a nonzero irreducible copy. At $3$ use the spherical line, and fix the other vectors. Denote by $g_{v,w}$ the resulting family and use an invariant Hermitian product for each finite type. At both split and inert $p$, $V$ is irreducible and $V|_{SL_2(\mathbf F_p)}$ is irreducible. Indeed a nontrivial determinant self-twist of the finite principal series would have to exchange its two characters and so make their quotient quadratic. In the cuspidal case a nontrivial self-twist would exchange the two torus parameters, so their quotient would factor through the norm; its restriction to the norm-one torus is the square of the angle. Both alternatives contradict $m>4$. Clifford theory for the cyclic determinant quotient, or Frobenius reciprocity applied to the regular representation of that quotient, proves irreducibility on $SL_2$. Hence the matrices of each prescribed determinant coset span $\operatorname{End}V$ over $\mathbf C$.

On the original nonsplit $C$, the characters $1,\epsilon_C=(\det/p)|_C$ occur with multiplicity one. In the split Gaussian case the restriction is the regular representation on the projective Cartan because the original nonsplit torus acts simply transitively on the split flag line. In the inert Gaussian case precisely two non-self-conjugate characters are omitted by the finite cuspidal restriction formula. There is also a pair of distinct characters $\xi,\xi^p$ occurring once each, since $p$ is large. The original complex reflection $c_p\in N\setminus C$ fixes the two self-conjugate lines and exchanges the two lines of the pair.

At a full finite level $2^Ap$, enlarge the absolute $A$ as required so $4\mid2^A$. Index determinant components relative to $x$ by $\Delta=(\mathbf Z/2^Ap)^\times$, with $x$ in the identity component. For a fixed weight-one vector $F\in\pi$, non-identical vanishing on a component depends only on its $\chi$-class. In fact the projection to component $d$ is
$$
 |\Delta|^{-1}\sum_{\alpha\in\widehat\Delta}
        \overline{\alpha(d)}\, F\otimes\alpha .
$$
The only determinant self-twists of the global primitive $\pi$ are $1,\chi$. Indeed a further one would exchange the inducing characters, and its restriction to the norm-one torus at $p$ would be both trivial (as a norm pullback) and the square of the angle. A twist fixing the inducing character on restriction to $k$ is $1$ or $\chi$. Thus distinct cosets modulo these two characters lie in orthogonal global isotypic spaces. For two $d$'s with the same $\chi$-value, the coefficient change in each coset is a common nonzero factor. This proves the component assertion, also for a linear combination of vectors of $\pi$. It applies to antiholomorphic conjugates by conjugating the entire form.

## A zero count for the neighbor search

In the $3$-tree, the sphere of distance $r>0$ comprises $4\cdot3^{r-1}$ cyclic degree-$3^r$ targets. They have pairwise distinct $j$-invariants for non-CM $E$. Two cyclic isogenies to an isomorphic target would differ by a sign, since $\operatorname{Hom}(E,E')$ is a rank-one lattice and the degrees are equal. The spherical vector is fixed by $GL_2(\mathbf Z_3)$; evaluating a right translate is evaluation at the corresponding neighbor with the induced markings, up to the consistent nonzero Hodge scalar. All these points lie on the same determinant component $3^{\pm r}$, with $\chi=(-1)^r$. The inverse convention gives the same character.

On a connected modular curve of fixed dyadic level and full principal $p$-level a nonzero weight-one form has $O(p^3)$ zeros. For a $C\cap SL_2$-eigenform the bound on distinct underlying $j$'s is $O(p^2)$. Indeed pass to the subgroup stabilizing its vector or to the full cover and use the valence formula, which gives the degree proportional to the index. The zero divisor is invariant under the geometric Cartan of order $p+1$; over non-CM $j$'s the size of a geometric-Cartan deck orbit is $\gg p$, even if the weight character is nontrivial. The fixed dyadic level costs only an absolute factor. These bounds apply to any nonconstant determinant component of the indicated nonzero form, and also if the form has no zeros there.

## The positive sign

Let $v_1,v_e$ be unit vectors in the $1,\epsilon_C$ lines. The tensor $X=P_1-P_e$ of orthogonal projectors is traceless and $N$-invariant. At two take the invariant identity tensor for $W\otimes W^\vee$; this makes the weight-two product **spherical** there. Write $w_i$ for an orthonormal basis of $W$, $c_2$ for the marked real reflection at two, and $d_1=1,d_e=-1$. With the first variable fixed at $x$, the evaluation kernel in the second variable is
$$
 H(y)=\sum_{j=1,e}\sum_i d_j\,
 g_{v_j,w_i}(x)\,
 \overline{g_{c_p v_j,c_2 w_i}(y)} .
$$
Here and below a consistent Hodge frame is understood; changes multiply the whole expression by a common nonzero scalar. This follows from the ordinary contragredient identification provided by the holomorphic reflected vector: it is the conjugate evaluation with $c_p,c_2$ inserted. The reflection at $3$ fixes the initial spherical vector and preserves distances after translation.

The form $H$ is nonzero on a component of negative $\chi$-class. At $y=x c_2 b$, $b\in SL_2(\mathbf F_p)$, the dyadic reflections cancel. By the matrix spanning result one can take a linear combination of such $b$'s sending $c_pv_1$ to $v_1$ and $c_pv_e$ to zero. The resulting linear combination of values is $\sum_i|g_{v_1,w_i}(x)|^2>0$ (take conjugate coefficients if necessary). Hence at least one value is nonzero. These points have dyadic determinant $-1$ and $p$-determinant one; their $\chi$-class is negative. The determinant-component lemma makes $H$ nonzero on every odd-distance $3$-component. Both $p$-lines in $H$ are trivial on the geometric Cartan. The $O(p^2)$ zero bound gives an odd $r$ with $3^r\ll p^2$ and an actual distance-$r$ neighbor at which $H\ne0$. Use that translate for the second global spherical $3$-vector. Diagonal evaluation of the resulting holomorphic weight-two product tensor at $x$ is nonzero, as claimed.

## The negative sign

Take orthogonal unit vectors $v_\xi,v_{\xi^p}$ on the two non-self-conjugate lines. The traceless $X=P_\xi-P_{\xi^p}$ is $C$-invariant and negated by the outside normalizer. First select an even-distance $3$-neighbor $x_1$ for which $g_{v_\xi,w_i}(x_1)\ne0$ for at least one $i$. To see this, choose $i$ with $g_{v_1,w_i}(x)\ne0$. Some $b\in SL_2(\mathbf F_p)$ gives $g_{v_\xi,w_i}(x b)\ne0$ by the matrix spanning property. This form is nonzero on that component, hence on all even-distance components. It is an eigenvector of the geometric Cartan. The zero count allows an even $r_1$ with $3^{r_1}\ll p^2$.

In the same kernel formula use $x_1$ for the first variable, and replace $1,e$ by $\xi,\xi^p$. At $y=x_1 c_2 b$ the matrix spanning argument sends $c_pv_\xi$ to $v_\xi$ and $c_pv_{\xi^p}$ to zero. The dyadic trace then gives a sum of absolute squares with a nonzero term. Thus the kernel is nonzero on a negative $\chi$-component. The two $p$-characters in the second variable can differ on the geometric Cartan, so use the full $O(p^3)$ zero count. Choose a second neighbor of the original $x$ at odd distance $r_2$ with $3^{r_2}\ll p^3$ and nonzero kernel. Translating the two $3$-vectors accordingly leaves an actual nonzero evaluation over the original $x$. The two tree vertices are separated by at most $r_1+r_2$.

## Exact conductors, markings and the three centers

The dyadic invariant tensor is fixed by all $GL_2(\mathbf Z_2)$, so every spectral projection is dyadically spherical. The traceless $p$-tensor lies in $\operatorname{End}V$ with zero projection to its unique scalar subspace. The finite Steinberg has no $C$-invariants since $C$ is transitive on $\mathbf P^1(\mathbf F_p)$. Thus every contributing isotypic component has exact $p$-exponent two: exponent at most two follows from principal-level invariance, while a spherical representation or an unramified twist of Steinberg only has finite types $1,\mathrm{St}$. All primes except $3,p$ are spherical. At $3$ a translated spherical vector is fixed by the compact vertex stabilizer, and the common compact stabilizer of the two vertices is conjugate to $K_0(3^b)$ for their distance $b$, allowing a central scalar by triviality of the weight-two central character. Therefore its weight-two systems have $3$-exponent at most $b$. In the negative-sign case the intersection can be based off the original hyperspecial vertex. The finite translate of the differential is understood on the original marking with the two isogenies selected above; this conjugation does not change the conductor or eigenvalues. A full enough original $3$-power marking defines the segment.

Take a weight-two Hecke projection with nonzero value, of the indicated sign. Its inner product with the weight-two product tensor is its squared norm. By multilinearity at least one of its constituent products has nonzero split-quaternion diagonal period with this projection. The two weight-one representations are the same $\pi$ and its contragredient, including after their different $3$-translations, and the weight-two representation has trivial central character. The main theorem of Harris–Kudla consequently gives a nonzero central triple product, also at the holomorphic weight-one limits. Dihedral tensor-product factorization gives exactly the three stated central values. Since $f_\epsilon$ has level coprime to four, the ratio of its standard sign and the sign after the quadratic twist is $\chi(-3^{a_\epsilon}p^2)=(-1)^{a_\epsilon+1}$. Both standard central values are nonzero, so $a_\epsilon$ is odd. The distance bounds above prove the assertions about its size.

The argument visits different vertices above the original elliptic curve. It provides no rationality of the individual cyclic $3$-subgroups over the actual Cartan field. In particular removing the dyadic conductor this way does not give a contradiction from an untwisted exact-level-$p^2$ root number.

## References

- [Three central values from the original normalizer descent](R2119-three-nonzero-central-values-on-the-original-normalizer-quotient-from-gaussian-weight-one.md), including the real reflection and central-character conventions.
- [Large original angular order](R2119-large-angular-order-and-nonzero-primitive-gaussian-weight-one-values-at-every-original-cartan-graph.md).
- M. Harris and S. S. Kudla, [*On a conjecture of Jacquet*](https://arxiv.org/abs/math/0111238).
- H. Darmon, M. Harris, V. Rotger and A. Venkatesh, [*The derived Hecke algebra for dihedral weight one forms*](https://arxiv.org/abs/2207.01304), section 1.3, for comparison with the sign obstruction in a level-lowered trace.
