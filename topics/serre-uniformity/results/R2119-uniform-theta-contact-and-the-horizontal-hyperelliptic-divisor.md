# Bounded contact with the theta-null divisor and its horizontal hyperelliptic part

**Theorem (proved).** Fix an exact $2p$ graph profile of [the archimedean period theorem](R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md), with reduced binary minimum $r\ge40$ and $\min(n,l_1,l_2)>(\log p)^2$. Fix one of the 36 even characteristics. On the auxiliary connected modular curve specified below, the pulled-back sixteenth-power theta section is a nonzero elliptic modular form of weight 24. Its degree is $2\mu$ where $\mu$ is the degree of the $j$-map and $\mu\asymp p^2$. Its total cuspidal contribution is $O(\mu/r)$. An absolute constant $M$ bounds every noncuspidal vanishing order, for all $p$, profiles, and characteristics. The portion supported at decomposable polarized threefolds is
$$
 \ll (\log(2p))^2\log\log(3p)(p^2/r^{3/2}+p^{3/2}/\sqrt r).        \tag{1}
$$
For balanced $r\asymp\sqrt p$ this is $O(p^{5/4+o(1)})$, and for every retained profile it is $o(p^2)$. For each individual characteristic the curve consequently has $\gg p^2$ distinct noncuspidal complex points carrying smooth hyperelliptic Jacobians on which this marked theta-null vanishes. These are distinct points on the modular curve. Their underlying elliptic $j$-invariants may repeat, and their residue degrees are not bounded here.

## 1. A level on which to count

Work over $\mathbf C$. Fix the nonsplit Cartan $C\subset\mathrm{GL}_2(\mathbf F_p)$ and the nonscalar trace-zero graph operator $u$ in its algebra. Use the image in $\mathrm{PSL}_2(\mathbf Z)$ of
$$
  \Gamma=\{g\in\mathrm{SL}_2(\mathbf Z):g\equiv I\bmod8,\quad
                     \bar g\in C\cap\mathrm{SL}_2(\mathbf F_p)\}.
$$
The open curve has a universal elliptic curve with its full level-eight basis. The graph at $p$ is defined with its chosen orientation because $C$ centralizes $u$. The graph at two is the diagonal, with the third elliptic copy geometrically identified with the first. After removing this graph the intermediate variety is an elliptic cube. The odd quotient identifies its eight-torsion with that of the final threefold, so all the individual theta labels are marked. The fixed polarization matrices give an algebraic principally polarized family there. Choosing a symplectic level basis for its polarization costs at most a fixed basis change on a constant module. The individual algebraic weight-eight form $s_m$, analytically proportional to $\theta_m^{16}$ as in [the weight-eight construction](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md), pulls back to this curve. Pullback of top differentials by the graph isogeny identifies the threefold Hodge determinant on the open curve with the cube of the elliptic Hodge line, making the section an elliptic form of weight 24.

The covering degree $\mu=[\mathrm{PSL}_2(\mathbf Z):\overline\Gamma]\asymp p^2$ follows from the Chinese remainder theorem and $|C\cap\mathrm{SL}_2(\mathbf F_p)|=p+1$. Its degree over the geometric nonsplit *normalizer* curve is bounded independently of $p$, because orienting costs at most two and adding level eight costs a fixed factor. The level is torsion-free. Every cusp has width $8p$: a unipotent parabolic must be identity in $C$ and modulo eight, while its negative cannot equal the identity modulo eight by its trace. Hence the number of cusps is $\mu/(8p)$.

At any cusp choose its Tate basis. The same trace-zero operator has no eigenline in every basis, so its lower-left entry is nonzero. The exact twist-free geometric uniformization in [the archimedean period theorem](R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md) gives
$$
       \Omega(t)=(t/p)G+C_0,\qquad Q=e^{2\pi it}
$$
with $C_0$ constant symmetric and $G$ the integral period form in that cusp's angular basis. The angular wedge comparison has constant nonzero determinant: the two-gluing has angular determinant $\pm2$, and the odd graph does not change the angular torus. The characteristic is permuted on changing chart. By [the swapped-ratio theorem](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md) the series has nonnegative exponents $D/(2p)$ with
$$
 D=k^2+(k-i)^2+n i^2+l_1(i-j)^2+l_2j^2,
$$
on the half-integral coset specified by its upper characteristic. Its minimum is $O(1+n+l_1+l_2)$, and the minimizing $(i,j)$ up to sign in the four possible parities is $(0,0),(0,1/2),(1/2,0),(1/2,1/2)$, respectively, with a compatible $|k|\le1$. The leading coefficient is nonzero. Indeed opposite terms add by evenness. The only remaining ambiguity up to sign is $(i,j)=(0,1/2)$ with $k=\pm1/2$, where the phase ratio squares to the primitive $p$th root $\exp(2\pi i\Omega_{03})$ by [the swapped-ratio theorem](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md). It cannot be $-1$. Thus the section extends holomorphically, is nonzero, and has order $O(1+n+l_1+l_2)$ in $Q^{1/(8p)}$, including its sixteenth power. Sum over cusps using $n+l_1+l_2\ll p/r$. The elliptic discriminant is a section of the twelfth Hodge power with precisely the cusps with their widths as divisor, so the twenty-fourth Hodge power has degree $2\mu$.

## 2. Absolute contact bound on the interior

Use the complex algebraic symplectic-Hodge basis variety $B_3$ over a fixed fine Siegel level, with full level eight if needed. Its points carry a symplectic de Rham basis whose first three elements frame the Hodge space. It is of finite type. Tiago J. Fonseca, *Higher Ramanujan equations I: moduli stacks of abelian varieties and higher Ramanujan vector fields*, [arXiv:1612.05081](https://arxiv.org/abs/1612.05081) (2016 preprint), Definition 5.6 and Proposition 5.7, constructs the algebraic vector fields $v_{ij}$, $1\le i\le j\le3$. They pull back through a finite etale marking. In *Higher Ramanujan equations II: periods of abelian varieties and transcendence questions*, [arXiv:1703.02954](https://arxiv.org/abs/1703.02954) (2017 preprint), Definition 4.1 and Theorem 4.2, he constructs a holomorphic lift $\varphi:\mathfrak H_3\to B_3(\mathbf C)$ of the period map satisfying
$$
          (2\pi i)^{-1}\partial_{Z_{ij}}\varphi=v_{ij}\circ\varphi .
$$
Local lifting to the fixed marking suffices.

On $B_3\times\mathrm{Sym}_3$ with coordinates $N_{ij}$ on the second factor put $\mathscr D=\sum N_{ij}v_{ij}$, giving derivative zero to the parameters. Trivialize the Hodge determinant by the universal frame, so the theta form is a regular algebraic function $f$ on $B_3$. Its order along a holomorphic curve agrees with its order in any nonvanishing holomorphic Hodge frame. The ascending ideal sheaves $(f,\mathscr D f,\ldots,\mathscr D^k f)$ stabilize on this fixed noetherian variety: apply the ascending chain condition on a finite affine cover. Thus for an absolute $M$ the ideal generated through order $M$ contains all subsequent derivatives. Take the maximum over the finitely many labels and connected components of this level.

For an affine analytic line $Z(z)=Z_0+zN$ in Siegel space the lift $(\varphi(Z(z)),N)$ follows $2\pi i\mathscr D$. If all derivatives through $M$ vanish at one point then all Taylor coefficients vanish, so the restriction vanishes identically locally. On the modular curve the affine expression of §1 continues in its marked homology basis on the simply connected upper half-plane, by holomorphy of the lifted period map and the identity principle. Equivalently the same expression is obtained for every $t$ by the torus quotient with fixed torsion matrix. The upper-half-plane variable is an unramified local parameter at every interior point, by torsion-freeness. Identical vanishing is excluded by the cusp computation. This proves the uniform interior order bound.

## 3. Size of the decomposable locus

A non-CM elliptic source never gives a decomposable profile in this range, by the [exact graph's geometric elliptic-minimum calculation](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md). For a CM source with order $\mathcal O$ of discriminant $\Delta$, the [exact ordinary product criterion](R2119-an-exact-criterion-for-every-ordinary-product-in-the-marked-threefold.md) and its [dependent row theorem](R2119-a-dependent-elliptic-projection-at-any-good-fibre-and-the-odd-degree-condition.md) apply over $\mathbf C$. In fact the only elliptic endomorphism hypothesis there is that the algebra is an imaginary quadratic field. The degree bounds, graph equation, integral adjoints, factorization through $[p]$ and the $p$-adic Tate module argument all apply in characteristic zero. Thus $\mathcal O/p\mathcal O=\mathbf F_p[u]$. The involution given by CM conjugation composed with vertical sign preserves the integral polarized endomorphism ring and fixes at least one elliptic projector, as the number of such projectors is one or three. The fixed projector has dependent binary row and gives a positive integer $d$ and a primitively represented positive integer $L_0=M_{\rm bin}(w)\ge r$ satisfying
$
         dL_0<2p,\qquad |\Delta|k^2=d(2p-dL_0),\qquad k\ge1 .
$
The adjugate binary form used in this argument is integrally equivalent to $M_{\rm bin}$. In particular one does not need to add a separate count of all orders of discriminant $O(p)$ for potentially independent rows.

For every realized CM $j$ there is at most one possible *unoriented Cartan marking*: its subalgebra is the image of the intrinsic endomorphism order on $E[p]$. The unit group of the subalgebra determines the marking modulo its normalizer. This remains true modulo the automorphisms at the two elliptic $j$-values. Passing to $\Gamma$ costs at most the bounded cover degree in §1, so an order contributes $O(h(\Delta))$ marked points.

For quadratic orders use
$$
     h(\Delta)\ll\sqrt{|\Delta|}\log(2|\Delta|)\log\log(3|\Delta|).
$$
Indeed the quadratic class number formula, $L(1,\chi)\ll\log(2|\Delta|)$, and the order conductor formula with $\prod_{\ell\mid f}(1+1/\ell)\ll\log\log(3f)$ imply this. Fix $d,L_0$. Summing over possible $k\ll p$ costs at most $O(\sqrt{dp}(\log(2p))^2\log\log(3p))$ by the harmonic bound. For fixed $d$, the number of represented $L_0\le2p/d$ is
$$
                  O(1+\sqrt{p/(dr)}+\sqrt p/d).
$$
Indeed $M_{\rm bin}(x,y)\ge(r x^2+t_0 y^2)/2$ in a reduced basis and $rt_0\ge2p$, and count all lattice vectors in the resulting rectangle. Sum over $d\le2p/r$ using elementary bounds for $\sum\sqrt d$ and $\sum d^{-1/2}$. This proves (1) for support cardinality and then for weighted degree by §2. Retaining the stated lengths implies $r\gg(\log p)^2$ since $2n+1,2l_1,2l_2$ are the three integers $s,r-s,t_0-s$. Therefore (1) is $o(p^2)$ even without a power-saving lower bound for $r$.

Subtract (1) and the cusp contribution from $2\mu$. Every remaining zero is an indecomposable genus-three Jacobian with effective even characteristic and hence is a smooth hyperelliptic Jacobian with its unique hyperelliptic pencil. The bounded multiplicity again gives $\gg p^2$ distinct points.

## 4. Arithmetic scope

On each fixed modular curve the height machine for the horizontal weighted product divisor $D_{\rm prod}$ gives, for any $\epsilon>0$,
$$
 h_{D_{\rm prod}}(P)\le
    \left(\frac{\deg D_{\rm prod}}{\deg j}+\epsilon\right)h(j(P))
          +O_{p,\lambda,\epsilon}(1)
$$
outside the support. Indeed the rational divisor $(\deg D_{\rm prod}/\deg j+\epsilon)j^*\mathcal O(1)-D_{\rm prod}$ has positive degree and height bounded below, first taking rational $\epsilon$. The constant is not controlled here as $p$ moves. There is a distinct obstruction to bounding every theta valuation at product *special* fibres. A horizontal hyperelliptic branch may specialize to a product point at a collision prime and carry arbitrarily deep local intersection. Such proximity is not measured by the characteristic-zero product divisor alone. The horizontal count does not itself imply an absolute bound on $p$ or guarantee a genuine hyperelliptic special fibre for a particular original rational point.
