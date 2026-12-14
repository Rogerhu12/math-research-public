# R4332 — Every growing mixed capitulation space lifts to all orders in its own direction and lies in one explicit pencil of two pure Cassels–Tate heights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-every-growing-mixed-capitulation-space-lifts-to-all-orders-in-its-own-direction-and-lies-in-one-explicit-pencil-of-two-pure-cassels-tate-heights.md)。以下保留全部证明正文。

# Every growing mixed capitulation space lifts to all orders in its own direction and lies in one explicit pencil of two pure Cassels–Tate heights

Let $E=389\mathrm a1$ and use the ordinary biquadratic rectangle of [the two-direction theorem](../notes/2026-12-14-exactly-two-heegner-directions-carry-point-norms-and-the-common-mixed-height-radical-is-the-original-usual-tate-module.md). Identify the coefficient curve over $L=M_1M_2$ with $E$, applying the twist identification to the base $\Delta$-characters when passing back to the rank-zero curve $B$. Write $W_0=E(L)\otimes\mathbf Z_p$. The common first-height radical $U$ maps isomorphically to $V_p\Sha(E/\mathbf Q)$. Put $s=\dim U$. The two following alternating forms on $U$ are genuine arithmetic data:
$$
 A(u,v)=h^{(2)}_{b_1,L}(u,v),\qquad B_2(u,v)=h^{(2)}_{b_2,L}(u,v).
$$
Use logarithmic deformation parameters, the same marking of both primitive directions throughout, and the ordinary finite-place homotopies. Each form is the pure second-height reading by the actual affine torsors of [the finite Cassels–Tate formula](../notes/2026-12-14-the-original-pure-second-height-is-the-full-precision-cassels-tate-pairing-of-two-affine-torsors-on-the-actual-heegner-tower.md), with the fixed restriction factor to $L$. No nondegeneracy of either of these forms is assumed.

For a mixed direction $\ell=(x,y)$ with $xy\ne0$, let $K_{\ell,\infty}$ be the union of the actual kernels on the usual primary along its degree-$p^n$ fields over $L$. These are subgroups of the original primary as in [the mixed point-rank test](../notes/2026-12-14-an-upper-bound-for-rank-zero-transgression-by-relations-among-actual-capitulation-kernels-and-an-exact-test-for-growing-mixed-point-directions.md). Identify $V_p K_{\ell,\infty}$ with its unique preimage $U_\ell\subset U$. Then every element of $U_\ell$ has a compatible lift to **all rational ordinary deformation orders** along $\ell$. In particular,
$$
       U_\ell\ \subset\ \ker(x^2 A+y^2 B_2).                               \tag{1}
$$
For distinct mixed reflection orbits the quantities $z=(y/x)^2$ are distinct. Two such cap spaces can only intersect in the simultaneous radical of both pure forms.

If the pencil $A+z B_2$ is regular (its determinant is not identically zero), the number of mixed reflection orbits with unbounded actual point rank is at most $s/2$. Their entire rational cap spaces are in direct sum in the original Tate–Shafarevich space. More precisely,
$$
 \sum_{\rm growing\ mixed\ orbits}\dim_{\mathbf Q_p}U_\ell\ \le\ s .
$$
Consequently even arbitrarily many possible homogeneous flats in a Monsky decomposition cannot introduce any *mixed-only* divisible relation under this regularity condition. In the two pure universal-point cases the entire rank-zero transgression has bounded exponent by [the orbit relation bound](../notes/2026-12-14-opposite-growing-mixed-directions-contribute-only-one-actual-capitulation-kernel-to-the-full-rank-zero-transgression-bound.md). One sufficient test for regularity is a pure universal-point direction with all its extra augmentation exponents equal to two, by [the reduced-ambiguity theorem](../notes/2026-12-14-the-entire-original-tate-shafarevich-rank-and-every-even-augmentation-length-in-the-reduced-ambiguous-groups-of-the-rank-one-companion.md). The general assertion also gives a test for a singular pencil: a nonzero relation among $k$ distinct mixed orbits forces a nonzero polynomial nullvector of degree at most $k-2$.

## Descent of genuine infinite-layer point functionals

Fix $\ell$. Write $\Lambda=\mathbf Z_p[[\operatorname{Gal}(D_\infty/L)]]$ with augmentation parameter $Y$, and put
$$
 \mathcal D=E(D_\infty)\otimes(\mathbf Q_p/\mathbf Z_p),\qquad
 M=\mathcal D^\vee,\qquad X=\operatorname{Sel}_{p^\infty}(E/D_\infty)^\vee.
$$
The true points are a subgroup of the ordinary Selmer group, so $X$ surjects onto $M$. Both are finitely generated over $\Lambda$. The ordinary control comparison at the augmentation has finite errors here; the global invariants of the residual representation in the pro-$p$ tower vanish, the ordinary quotient at $p$ stays nonanomalous, and inertia and the old prime-to-$p$ component conditions give the comparison away from $p$. In particular, after taking rational Tate modules the inverse image of $\mathcal D^\Gamma$ in the bottom Selmer group is a subspace $\mathcal P_\ell$ fitting into
$$
 0\longrightarrow W_0\otimes\mathbf Q_p\longrightarrow\mathcal P_\ell
   \longrightarrow V_p K_{\ell,\infty}\longrightarrow0.                   \tag{2}
$$
Indeed a bottom ordinary class gives an infinite-layer point precisely when its torsor becomes zero there. A point, its finite Kummer class and an equality of continuous cohomology classes involved in this direct limit all descend to some finite layer. Thus the kernel here is the union of actual finite cap kernels. The inverse image maps onto $\mathcal D^\Gamma$ up to finite index by control. Under the usual duality $\mathcal P_\ell$ identifies with $\operatorname{Hom}_{\mathbf Q_p}((M/YM)\otimes\mathbf Q_p,\mathbf Q_p)$ as a subspace of the bottom Selmer space.

There is a useful determination of the augmentation torsion of $M$ which uses the noncoordinate *point* trace bound and requires no finiteness conjecture for the primary. An element of $M$ is a compatible family of $\mathbf Z_p$-valued functionals on the finite-level completed point lattices $W_n^\ell$. This follows by tensor and Pontryagin duality, since $\operatorname{End}(\mathbf Q_p/\mathbf Z_p)=\mathbf Z_p$. Restriction makes sense on the point lattices themselves. If $Y^j$ kills such an element, then $Y$ kills its restriction at each finite layer by semisimplicity in characteristic zero. Hence $Y$ kills the original element. This argument, with denominators cleared before localization, also excludes longer torsion elementary factors in $M_{(Y)}$.

Restriction from $M[Y]$ to $W_0^\vee$ is injective. Indeed invariance requires a finite-level functional $f_n$ to satisfy $p^n f_n(P)=f_0(\operatorname{Tr}P)$. Conversely, for every old integral functional $f_0$ all the expressions
$$
                  p^{-n} f_0(\operatorname{Tr}_{D_{\ell,n}/L}P)
$$
are integral up to the *same* bounded denominator for all $n$ and $P\in W_n^\ell$. This is exactly the noncoordinate height bound on **all four** old point directions. The expressions are compatible on inclusions and so provide a genuine element of $M[Y]$ after one fixed scaling. Consequently the augmentation DVR localization $R=\Lambda_{(Y)}$ has
$$
 M_R\simeq R^{d_\ell}\oplus (R/Y)^4,\qquad
          d_\ell=\dim V_p K_{\ell,\infty},                                \tag{3}
$$
by (2). The rank of $M[Y]$ survives localization since its $\Lambda$ action is already by augmentation. In particular (3) is an equality between the generic rank of the *true point* dual and original capitulation corank. The argument also proves the simple augmentation torsion directly in this example; the general structure of the point dual is studied by [J. Lee, Theorem 2.1.2](https://www.ams.org/tran/2020-373-04/S0002-9947-2019-07937-0/S0002-9947-2019-07937-0.pdf).

We explain why the free dual in (3) supplies genuine Selmer lifts rather than just a dimension count. Work at $R$ or its completion. The self-dual ordinary Selmer complex near the augmentation has a presentation by finite free modules in degrees one and two with degree two cohomology $X_R$, up to the usual involution and fixed finite errors. This is the ordinary Poitou–Tate identification; global degrees zero and three vanish here, the ordinary local exceptional terms are zero, and finite errors vanish at $R$. Equivalently the dual complex has kernel in degree one equal to the linear functionals on the degree-two presenting module which vanish on the image of the differential, namely $\operatorname{Hom}_R(X_R,R)$. The self-duality identifies that kernel with lifting classes in the same ordinary complex, with $Y$ changed by the inverse group element. At augmentation the specialization is the functional on $X_R/Y$ and belongs to the ordinary bottom Selmer group under the same bottom duality used in (2). Thus each $\operatorname{Hom}_R(M_R,R)\to\operatorname{Hom}_R(X_R,R)$ specializes to a member of $\mathcal P_\ell$ lifting along the whole formal disk. This only uses rational compatible lifts; uniform integral denominator bounds over all deformation orders are not asserted. See [Nekovář, *Selmer complexes*, Chapters 8–11](https://www.numdam.org/item/AST_2006__310__R1_0/) and [Howard, *Derived p-adic heights and p-adic L-functions*](https://arxiv.org/abs/1202.6343).

By (3) these specializations span a subspace of dimension $d_\ell$ inside $\mathcal P_\ell$. They lie in the radical of the first height, which is $U$ on this mixed direction. Since $U$ is disjoint from the entire four-dimensional old point space, (2) implies this subspace maps isomorphically onto $V_p K_{\ell,\infty}$. It is therefore exactly the unique subspace $U_\ell$ in the statement. This argument does not replace genuinely capitulating classes by arbitrary lifts of the same dimension.

## The second ordinary obstruction at every mixed slope

Use the two-variable logarithmic parameters $X_1,X_2$ which linearize the two reflections. For each $u\in U$ take a simultaneous first-order lift in the ordinary cone. It extends to the quotient modulo $(X_1^2,X_2^2)$ since the $X_1X_2$ obstruction is in the zero fourth-character Selmer-dual slot, as in the two-direction theorem. On substituting $(X_1,X_2)=(xT,yT)$ into the first correction terms, the second obstruction paired with $v\in U$ is
$$
              h^{(2)}_{\ell}(u,v)=x^2 A(u,v)+y^2 B_2(u,v).
$$
Indeed the two pure coefficients are the respective pure second Bocksteins. The mixed coefficient is a boundary, with its actual local homotopies, by the simultaneous lift; equivalently its pairing with this trivial-character pair is zero by reflection. Changes of first lifts contribute only first heights against $v$ and vanish. Each pure form is alternating by the second ordinary duality, also seen directly in the actual Cassels–Tate formula. A class lifting along the full $\ell$-disk has zero second height against the first radical. This proves (1) with the pure forms on the same original $U$.

Choose $z_0\in\mathbf Q_p$ with $A+z_0B_2$ invertible in the regular case. The singular kernels for distinct $z\ne z_0$ are eigenspaces of the single endomorphism $(A+z_0B_2)^{-1}B_2$, with distinct eigenvalues $-1/(z-z_0)$. This gives the direct-sum statement. The Pfaffian is a nonzero polynomial of degree at most $s/2$ (regularity in positive dimension forces even $s$), which bounds the number of possible slopes up to reflection. By the mixed point-rank test every genuinely growing mixed orbit supplies a positive-dimensional kernel. In pure case I the height-row kernel point is the universal Selmer specialization on that pure axis. Since the other row takes a nonzero value on that point, $U$ is a complement to it in the original pure first radical. The reduced-ambiguity theorem then identifies the rank of the pure form restricted to $U$ with the number of exponents exactly two, proving the sufficient test.

Finally suppose $\sum_{i=1}^k u_i=0$ is a nonzero relation of vectors from distinct mixed cap orbits, with parameters $z_i$. Form the interpolation polynomial
$$
             V(Z)=\sum_i u_i\prod_{j\ne i}(Z-z_j).
$$
Evaluation at the $z_i$ shows $V\ne0$, and the coefficient of $Z^{k-1}$ is zero. Since $(A+z_iB_2)u_i=0$,
$$
 (A+ZB_2)V(Z)=\prod_j(Z-z_j)\,B_2\sum_i u_i=0 .
$$
This proves the singular-pencil assertion. For two orbits it gives a nonzero constant simultaneous radical vector. The criteria are restrictions on actual growing directions and their intersections, verifiable from two pure Cassels–Tate forms. They do not prove that this pencil is regular at infinitely many study primes; even its regularity and bounded rank-zero transgression would still allow extra original usual-primary directions in pure case I.
