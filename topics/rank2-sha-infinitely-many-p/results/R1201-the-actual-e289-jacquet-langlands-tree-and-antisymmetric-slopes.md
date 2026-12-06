# R1201 — The fixed Jacquet–Langlands vector for the actual rank-two and rank-zero tree

Status: proved. The individual antisymmetric slopes do not yet prove the required tame centered trace is nonzero.

Use $S=H_{1,17}$, $H=H_{3,17}$ and the original finite tree quantities $M_j(t),W_j(t)=\pi^jM_j(t)$ of [R1198](R1198-the-fixed-unitary-tree-values-of-the-two-original-measures.md). For this note index the Hecke characters by twist exponent: $\psi_i$ denotes the true type-$(1,0)$ character of $y^2=x^3+17^i$ for $i=1,2,3$. Write $\chi_i=\psi_i/|\cdot|^{1/2}$ in the conventions of [R290, (2)–(3)](R290-jzero-original-schwartz-local-weil-and-full-weight-square.md). Sextic twisting gives the identities of Hecke characters
$$
 \chi_2^2=\chi_1\chi_3,\qquad \eta=\chi_1/\chi_2=\chi_2/\chi_3.
$$
The finite character $\eta$ is trivial on rational idèles, with $\eta^c=\eta^{-1}$. At a good split prime put $\pi=\psi_1(\mathfrak p)$, $\rho_p=\psi_2(\mathfrak p)/\pi$. Then $\rho_p^2=\epsilon$ with the actual rank-zero core $\epsilon/\bar\pi$ of [R308, (5), (9)–(11)](R308-jzero-rank-zero-reference-full-pcore-and-central-masses.md).

Let $B=K+J K$, $J^2=-1$, $J a=\bar a J$. This is the definite quaternion algebra of discriminant three: $(-3,-1)$ is ramified at infinity and at $3$, has no odd ramification outside $3$, and is split at $2$ by reciprocity. Use the right $K$-coordinates on $B$. Its reduced norm is the positive Hermitian form $N(x)+N(y)$, and $P B^\times$ is its projective unitary group. Define the torus orientation using left multiplication by $a\in K^\times$; in these coordinates it acts as $\operatorname{diag}(a,\bar a)$.

**Theorem.** There is a fixed weight-zero definite quaternionic automorphic vector $F_B$ of trivial center, in the Jacquet–Langlands transfer to $B^\times$ of the weight-two newform of $E_{289}:y^2=x^3+289$. In the original split coordinates let $h_{p,j,t}$ be the single local lattice translation taking the spherical indicator, up to scalar, to the indicator of $x+ty\in p^j\mathbf Z_p$ in $\mathbf Z_p^2$. With the original normalization, 
$$
                         F_B(h_{p,j,t})=\rho_p^j W_j(t).             \tag{1}
$$
At the compact old torus the vector transforms by $\eta$, with the first coordinate occupied by $H$. The toric product at this old character has underlying Hecke factors $\psi_1$ and $\psi_3$, since $\psi_2\eta=\psi_1$ and $\psi_2\eta^{-1}=\psi_3$. The formula (1) identifies the actual vector and its phase at all the stated vertices. It does not use a uniqueness assumption about an old line at the bad level.

For some fixed $d>0$ and every sufficiently large good split $p$,
$$
 \#\{t\in(\mathbf Z/p^2)^\times:W_2(t)\ne W_2(t^{-1})\}\ \ge\ d p^2. \tag{2}
$$
At level two the same factor $\rho_p^2$ occurs for both values. This is a pointwise assertion on individual slopes. The true centered rational trace also sums over the $p-1$ tame labels before taking its odd wild moment.

## 1. The fixed vector, the center, and its old character

Use the oscillator of the preceding tree construction with the actual finite vector $\Phi_H\otimes\Phi_S$ and the product of the two holomorphic real Gaussians. Absorb in the theta-summation functional the two fixed normalization constants from R307 and (7) of the tree construction. Write $\mathcal U=U(N(x)+N(y))$. Choose the unitary Weil splitting on $\mathcal U$ attached to the one-dimensional partner's character $\chi_2$; all three unitary Hecke characters restrict to the quadratic character $\omega_K$ on the rational idèles. The theta function on $\mathcal U(\mathbf A)$ is
$$
                         F(g)=\Theta(\omega_{\chi_2}(g)\Phi).
$$
We record the splitting conventions explicitly. Under restriction to the two positive diagonal lines, the common splitting uses $\chi_2$ on each. This is the compatible-splitting rule for the split étale algebra $\mathbf Q\times\mathbf Q$ in Borade, Franzel, Girsch, Yao, Yu and Zelingher, *On tori periods of Weil representations of unitary groups*, §3.2.1, in particular the character after composition with the product norm. Changing the one-dimensional splitting character from $\chi_i$ to $\chi_2$ multiplies the action of $z=a/\bar a$ by $(\chi_2/\chi_i)(a)$, using the determinant change of Kudla's splitting; see also Gan, *Automorphic forms and the theta correspondence*, the change-of-splitting formula on pp. 14–15. Thus at the compact local tori the two original vectors, invariant in their own Yang splittings, transform in this common splitting respectively by $\eta(a)$ and $\eta(a)^{-1}$. In particular their product is invariant on the compact unitary center. R290 and R306–R307 supply the local invariant vectors, including the exceptional places. Their archimedean vacuum characters in the common splitting are trivial: the three splitting characters agree at infinity, and the Yang Hermite type is zero. The full $U(2)$ real vacuum line is then trivial since a character of $U(2)$ is determined on its diagonal torus.

Every finite norm-one central idèle is a rational norm-one element times local units. Indeed its nonzero valuations occur in opposite pairs at split primes and $\mathcal O_K$ has class number one, so products of $\varpi/\bar\varpi$ realize those pairs. Centrality, rational automorphy, the just established finite-unit invariance and infinity invariance show that $F$ has trivial entire adelic center. The same central identity holds for the theta functional applied with an arbitrary local Schwartz test at one split prime: remove the one local central element by the rational norm-one element with the same split valuations. The leftover compact unit multiplier at this split place preserves every lattice indicator, since it acts by a common unit dilation and its unramified splitting character is trivial. At the remaining places one uses the two unchanged compact center eigenlines.

For precision about descent, write $H_v$ for the image of $\mathcal U(\mathbf Q_v)$ in $P B^\times(\mathbf Q_v)$. It consists of the projective quaternion classes whose reduced norm is a local norm from $K_v$, using the description of the similitude group by left quaternion and right $K$ multiplications. Reduced norm here is taken modulo rational squares, which are local norms. Thus $H_{\mathbf A_f}=\prod'_v H_v$ contains an open compact, with all usual maximal integral compact subgroups away from the finite ramified set. If a rational projective class lies in $H_{\mathbf A_f}$, its positive rational reduced norm is a norm at every finite place and at infinity. The Hasse norm theorem for the quadratic extension gives a rational unitary lift. Consequently the center-invariant function descends to this adelic image and extends by left rational invariance to $P B^\times(\mathbf Q) H_{\mathbf A_f}$. Taking zero on the other cosets gives a fixed finite-level automorphic function $F_B$ on $P B^\times$ of weight zero. This concrete extension suffices. Every element of the embedded torus $K_v^\times/\mathbf Q_v^\times$ lies in $H_v$. A unitary lift of $a$ is $\operatorname{diag}(a/\bar a,1)$ in the two right $K$-coordinates. Hence at the old torus the character is exactly $\eta(a)$ on its compact subgroups, including the full compact quotient at the nonsplit bad places, rather than just its square on norm-one elements.

## 2. The exact split phase and the full spherical operator

In split Schrödinger coordinates an element taking the spherical support to an index-$p^j$ lattice multiplies the new indicator by $p^{j/2}e_p^j$, where $e_p\in\{u_p,\bar u_p\}$, $u_p=\psi_2(\mathfrak p)/\sqrt p$. There is no extra sign. On a diagonal one-dimensional generator the formula is $\chi(g)|g|^{1/2}\phi(xg)$ in Yang, *Theta liftings and Hecke L-functions*, Corollary 2.10(i), Proposition 2.11, for the natural split polarization. On the two axes the character is the same one applied to the determinant, since the linear Schrödinger Levi action is already a representation and a character of $\mathrm{GL}_2$ is determined on $\operatorname{diag}(g,1)$. The determinant unit part introduces no factor because $\chi_2$ is unramified. Exchanging the two split embeddings or using support instead of argument interchanges the two displayed possibilities. We pin the orientation by the genuine cores.

Let $L_p(R)$ be the theta-summation value with local indicator of $R$ in the split model and all other test factors and original constants fixed. For integral lattice tests $R\subset\mathbf Z_p^2$ this equals the product mass of $R$: apply the two rational Weyl translations independently to project onto rectangular residue balls, as in the tree proof, and add the balls comprising $R$. For $R=\Lambda_j(t)$ the two nonunit cores give
$$
                       L_p(pR)=(\bar\epsilon/\pi^2)L_p(R).
$$
A common unit rescaling fixes a lattice and a sixth-root difference on either coordinate fixes its actual full measure. For each $p$ some such $R$ has nonzero value. The nonzero original principal Iwasawa series of [R295](R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md) has nonzero values at sufficiently deep primitive characters by Weierstrass preparation. The $H$ principal mass is a unit. At these characters the primitive Ramanujan formula at level $j$ gives a nonzero cross Fourier coefficient, and therefore a nonzero $M_j(t)$, because the contribution of level $j-1$ is killed. This holds in particular at arbitrarily large even $j$.

The local central support dilation $pI$ acts by $p e_p^2$ times that dilation. Apply the central identity of §1 to the nonzero lattice test just found. It gives
$$
                  1=p e_p^2\bar\epsilon/\pi^2,\qquad e_p^2=u_p^2.
$$
As $\psi_2(\mathfrak p)/\psi_2(\bar{\mathfrak p})$ has nonzero valuation at $\mathfrak p$, $u_p^2\ne\bar u_p^2$. Hence $e_p=u_p$. Now $p^{j/2}e_p^j M_j(t)=\psi_2(\mathfrak p)^j M_j(t)$ proves (1).

Let $T_p$ be the unnormalized sum over all $p+1$ projective neighbors. Their lattice indicators sum to the spherical indicator plus $p$ times the indicator of $p\mathbf Z_p^2$. The latter indicator is the central translate divided by $p e_p^2$. Thus on the whole unitary image, not just at one vertex, the right Hecke action satisfies
$$
       T_pF_B=\sqrt p(e_p+e_p^{-1})F_B=a_p(E_{289})F_B.             \tag{6}
$$
Off its rational translates both sides vanish since at $p$ the local unitary image is the whole projective group.

## 3. The single global cuspidal constituent

The vector is nonzero by §2. No reduced-norm character can occur: its absolute $T_p$ eigenvalue is $p+1$ at a good split prime whereas $|a_p(E_{289})|\le2\sqrt p$. All remaining finite-level constituents of the weight-zero definite quaternionic function transfer by Jacquet–Langlands to cuspidal weight-two $\mathrm{GL}_2/\mathbf Q$ representations with trivial central character. For every such constituent the split prime traces agree with those of $E_{289}$ by (6).

Compare their characteristic-zero Galois representations at one auxiliary residue prime. They have equal determinants. Over $K$ all good degree-one prime Frobenius traces agree, and the omitted degree-two primes have density zero. By Chebotarev and Brauer–Nesbitt the restrictions to $G_K$ therefore have the same semisimplification, the sum of the two distinct CM characters of $E_{289}$ in the common Tate-module convention. The representation of a cuspidal weight-two form is irreducible, and restricts semisimply to the index-two normal group. Conjugation interchanges the two character lines. Induction from either gives the representation of $E_{289}$ on $G_{\mathbf Q}$. Strong multiplicity one identifies the newform; twisting this induction by the quadratic character of $K$ returns the same representation. This proves the claimed single global constituent, with its old space allowed.

## 4. Actual nonzero antisymmetric slopes at level two

Take the rational norm-one quaternionic element with unitary matrix $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, changing the sign of the earlier generator if necessary. Put $F_B^J(g)=F_B(gJ_f)$ and $D=F_B-F_B^J$. Rational automorphy and real weight zero allow conjugation of $h_{p,j,t}$ by $J$. The new slope is $-t^{-1}$; the sign has no effect because both original sources are even. The determinant and its calibrated factor agree. Thus
$$
                D(h_{p,j,t})=\rho_p^j(W_j(t)-W_j(t^{-1})).          \tag{7}
$$
The compact old characters of $F_B$ and $F_B^J$ are $\eta$ and its inverse, since $J$ normalizes the torus and inverts it projectively. They differ already on norm-one elements at $17$. Indeed [R307](R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md) gives the two finite Weil characters $1,g^{12}$. On $\operatorname{diag}(z,z^{-1})$ their product on the ordered pair is $z^{-12}$ for $z$ in the residue group of order $18$, and the swapped value is $z^{12}$. A generator distinguishes them. Translating by this norm-one torus element preserves the base reduced-norm component. At an even-depth vertex in this component $F_B$ is nonzero by §2. Consequently $D$ cannot vanish on the entire base component, since that equality and its indicated torus translate would force this nonzero value to vanish.

Choose a fixed compact open subgroup $K_{\rm lev}$ fixing both vectors and maximal at almost all primes. In the fixed finite class set use the automorphic inner product with positive stabilizer weights. The projection of $|D|^2$ onto the one-dimensional constituents has a positive value $c_0$ at the base class. Indeed these constituents are the quadratic characters through reduced norm, and span the functions factored through the finite norm-class quotient
$$
 \mathbf Q_{>0}^\times\backslash\mathbf A_f^\times/
 \big((\mathbf A_f^\times)^2\operatorname{nrd}(K_{\rm lev})\big).
$$
Their projection at the base is the weighted average over its norm component, on which $D$ is nonzero.

For every sufficiently large good split $p$, the distance-two sphere consists of $p(p+1)$ local vertices. Its convolution operator is $T_p^2-(p+1)$ by the unique backward edge. On the norm characters its eigenvalue is $p(p+1)$. On every other constituent, Jacquet–Langlands and Deligne's weight-two Ramanujan estimate give absolute eigenvalue at most $3p+1$. The dimension and evaluation norm are fixed. Consequently
$$
             \sum_{v:\ d_p(v,1)=2}|D(v)|^2=c_0p(p+1)+O(p).
$$
Vertices are counted with their natural multiplicity in the finite adelic class set. The unit slopes omit only the $2p$ vertices reducing to $0$ or $\infty$ at depth one. Their contribution is $O(p)$ since $D$ is a fixed function on a finite set. The boundedness of $|D(v)|$ and (7) now prove (2). In particular exchange symmetry does not kill all individual physical slopes. This calculation supplies no lower bound after each complete tame orbit is summed and no upper bound of the required size for a nonzero centered trace.

### References for the Weil normalizations

- T. Yang, *Theta liftings and Hecke L-functions*, §2.2, Corollary 2.10 and Proposition 2.11. [Author's paper](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf)
- N. Borade, J. Franzel, J. Girsch, W. Yao, Q. Yu and E. Zelingher, *On tori periods of Weil representations of unitary groups*, Selecta Math. 31 (2025), §3.2.1. [Article](https://doi.org/10.1007/s00029-025-01047-4)
- W. T. Gan, *Automorphic forms and the theta correspondence*, splitting characters and their determinant twist, pp. 14–15. [Author's notes](https://swc-math.github.io/aws/2022/2022GanNotes.pdf)
