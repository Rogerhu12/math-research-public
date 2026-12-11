# The adjoint Weil–Châtelet obstruction to descending the first derivatives

Use an arbitrary sufficiently large actual exceptional pair, $r,N,l_0,W_l$ as in [independent rooted derivatives](R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption.md), and put
$$
       H_i=\mathbf Q(\mathbf P E[p^i],\mathbf P E[r^N]),\qquad
       W=\bigoplus_{l=l_0}^N W_l/pW_l,\qquad U=E[p].
$$
Write $M=J_r[p]_{\mathfrak m}$ for the fundamental residual module. Use $\mathrm{ad}^0 U$ for trace-zero endomorphisms with conjugation action. The notation $H^1(H_i,J_r)$ denotes Weil–Châtelet cohomology over the indicated field.

**Theorem.** The descended first derivatives give a Galois-equivariant injection
$$
      (\mathrm{ad}^0 U)\otimes W
           \ \hookrightarrow\
           \ker\big(H^1(H_1,J_r)[p]_{\mathfrak m}\longrightarrow
                             H^1(H_2,J_r)[p]_{\mathfrak m}\big).              \tag{1}
$$
Its composite with localization at the places over $p$ is injective. In particular these classes do not lie in the Tate–Shafarevich group. Among the $p+1$ first derivatives, each with its sibling copy, the subspace which is Kummer over $H_1$ is **exactly** the root marking-difference subspace of multiplicity $p-2$, even allowing arbitrary other Mordell–Weil points over $H_1$.

## 1. The three-dimensional quotient

For each initial line $x$ choose $P_x$ on it and a common pairing root $\zeta$. Use the resulting normalized additive derivative $\lambda_x$ of [the rooted identity](R2119-one-and-the-same-pointed-modular-unit-for-every-cyclic-derivative.md). It is defined with coefficients $C=\mathbf F_p D_r$ over $H_1$. Indeed over the full initial frame it is the specified pointed Kummer unit with $\zeta$ identified with $D_r$. The diagonal scaling of $P_x$ by $a$ multiplies the unit class by $a^2$, canceled by the simultaneous scaling of the pairing root to $\zeta^{a^2}$. The scalar extension has prime-to-$p$ degree. In transporting the frame through an initial auxiliary path transport $\zeta$ also. Over $H_2$ the image in $M$ is the derivative of the actual point and is therefore Kummer. Its membership in the relative kernel of (1) follows.

The $p+1$ maps have independent images in full $M$ cohomology already after restriction, by rooted independence. The translation-derivative rows
$$
            \big(\det(P_y,P_x)^{p-3}\big)_y\qquad (x\in\mathbf P U)
$$
give the marking differences on the root by [edge reversal](R2119-every-marking-difference-moves-to-the-next-sphere-modulo-p.md), §§1–3. This equality of Kummer classes after restriction holds also before restriction on the indicated sibling parts. Indeed the restriction kernel is inflated from $\operatorname{Gal}(H_2/H_1)$ on $M^{G_{H_2}}=C$, since $\mu_p(H_2)=1$. The auxiliary group acts trivially on this kernel by disjointness, so it contains no copy of any of the nontrivial $W_l/pW_l$. Thus these rows are in the Kummer subspace over $H_1$.

Write the column basis as $[P_x]$ with the scaling rule $[aP]=a^2[P]$. The quotient by the rows is given by
$$
       [P]\longmapsto P^2\otimes\zeta^{-1}
                 \quad\text{in}\quad \operatorname{Sym}^2 U\otimes(\det U)^{-1}
                      \simeq\mathrm{ad}^0 U .                                 \tag{2}
$$
Here $\zeta^{-1}$ in the tensor denotes the dual basis vector of the determinant line. Indeed each row is killed since each component of the sum is the sum on projective representatives of a homogeneous form of degree $p-1$, zero by affine summation and the point at infinity. The rows have rank $p-2$ by Vandermonde and the squares span dimension three. The determinant twist is exactly the inverse change of the normalization by $\zeta$ under Galois. The usual alternating pairing identifies the target with trace-zero endomorphisms. It remains to exclude every other linear combination even locally.

## 2. Detecting the quotient locally

Take $d_x\in\mathbf F_p$ with $\sum_x d_x P_x^2\ne0$. By auxiliary equivariance it suffices to test the resulting scalar combination as a map on a single $W_l/pW_l$, using all places over $p$. Indeed each $W_l/pW_l$ is absolutely simple, the types are distinct, and the auxiliary group has order prime to $p$ and fixes the initial frame data.

Use the fields $K=K_0(t^{p-1})$, $L=K_0(t)$ with $t^{p^2-1}=p$ and the paths $w_b$ from §§1–3 of rooted independence. They contain respectively the local projective data at level one and the full initial frame. Write $a_x$ for the leading residues of the transported parameters relative to $t$ at the reference path. These identify $U$ with a scalar multiple of $\mathbf F_{p^2}$ over $\mathbf F_p$. The three moments
$$
              M_0=\sum d_x a_x^2,\quad M_1=\sum d_x a_x^{p+1},
                        \quad M_2=\sum d_x a_x^{2p}
$$
are coordinates of the symmetric square in (2) after extension of scalars: the linear forms $a$ and $a^p$ are independent. Since $M_2=M_0^p$, either $M_0\ne0$ or $M_1\ne0$.

If $M_0\ne0$, the logarithmic differential of the unit over $L$ representing the combination has first nonzero term of degree one with coefficient proportional to $c_0 M_0$, $c_0\ne0$, by (3)–(4) of rooted independence. The multiplicative depth is two after removing the constant. If $M_0=0$, take the difference of inputs $w_b-w_0$ with $b\ne0$. In the same formulas the degree-one term of the differential on the formal curve contributes
$$
                     c_0 b\sum_x d_x Z_x^p\,dZ_x
$$
to the difference. All higher terms give higher order, since substitution changes $Z_x$ by $bZ_x^p$ and does not change $dZ_x$. Hence the first nonzero coefficient is at $t^pdt$, proportional to $b c_0 M_1$. The depth is $p+1$: lower terms of $p$-divisible order in a unit can be removed by $p$-th powers in the truncated ring, and the two detected depths are prime to $p$.

The multiplicative break over $L$ for depth $k$ is $p(p+1)-k$ by [the maximal-break calculation](R2119-a-maximal-break-additive-character-from-a-wild-cyclic-derivative.md), §1. Here $L$ contains $\mu_p$, and we have simply identified the additive character with its multiplicative version. Dividing by the tame index $p-1$ from $L$ to $K$ gives respectively the positive breaks
$$
                                   p+2,\qquad p+1 .                          \tag{3}
$$

On the other hand an additive character over $K$ whose image in $M$ is locally Kummer must be in the local isogeny Kummer image for the rational kernel $C$. This follows from the two Kummer sequences by factoring $[p]=h q$ with $\ker q=C$. On the integral height-two factor of the cited calculation, $q$ has derivative order $p-1$ and a nonzero kernel parameter has order one. The good supersingular reduction contributes no $p$-part, so the input to $q$-Kummer can be taken in the formal group of the quotient. Any input of order $k<p$ has break $p-k\le p-1$ by the same calculation. For order at least $p$ one can pass to an unramified extension and lift through $q$: substitute a uniformizer times the unknown and divide the equation by its $p$-th power. The resulting reduction has a nonzero linear coefficient and a degree-$p$ term, and Hensel applies over a residue extension. This yields no positive break. Thus neither value in (3) can occur for a local Kummer class. A class Kummer over the original completion would remain so over $K$.

The obstruction therefore survives in local Weil–Châtelet cohomology on every nonzero quotient direction, proving (1) and the exact Kummer subspace. The assertion about the product of localizations uses the full auxiliary orbit of the tested place, without identifying the global Selmer group with a local space.
