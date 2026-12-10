# R1730 — A rational normal curve of actual split Kummer directions in one bicyclic field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-rational-normal-curve-of-actual-split-kummer-directions-in-one-bicyclic-field.md)。以下保留全部证明正文。

# A rational normal curve of actual split Kummer directions in one bicyclic field

Keep the study primes, acyclic split directions and notation of [the primitive Pfaffian theorem](../notes/2026-12-10-a-primitive-pfaffian-divides-the-first-actual-split-moment-and-bounds-the-original-residual-dimension.md) for $E:y^2=x^3+225$ over $F=\mathbf Q(\sqrt{-11})$. Put $k=\mathbf F_p$, $S=\operatorname{Sel}_p(E/\mathbf Q)$, $d=\dim S$, $n=d-2$ and $m=n/2$. Work with $n>0$ and $h=1+\min b\le(p-1)/2$, as in that theorem. The original polynomial $Y$ of degree $h$ and its Pfaffian vector $P$ satisfy
$$
              Y=A P,\qquad P=*(\ell\wedge C^{[m]}),\qquad
                     e=\deg A=h-(d-1).
$$
Here $\ell$ is linear in the directions, $C$ quadratic, $C^{[m]}$ is the divided exterior power and the star uses a fixed volume form. On a direction $\xi$ the alternating form restricted to $\ker\ell_\xi$ is intrinsic; adding a wedge with $\ell_\xi$ has no effect on $P$. We use the full prescribed mixed differential on that hyperplane, and use it on the whole $S$ only when $\ell_\xi=0$.

Starting from **any** fixed minimal direction $\chi$, there is one character $\delta$ supported on fresh acyclic split primes, disjoint from $\chi$, for which on the pencil $r\chi+s\delta$ the Pfaffian is a rational normal curve. More precisely, in a suitable fixed basis of $S$ its coordinates, up to a common nonzero constant, are
$$
              P(r\chi+s\delta)=(r^{d-1},r^{d-2}s,\ldots,s^{d-1}).     \tag{1}
$$
The two cyclic fields generate one field $D=B_\chi B_\delta$ with group $k^2$ over $F$. Among its $p+1$ intermediate degree-$p$ fields, at most $e$ directions have $Y=0$. In every other direction the auxiliary norm kernel has Mordell–Weil rank one over $\mathbf Z_p[\zeta_p]$ and finite primary group
$$
                  (\mathcal O/z)^2\oplus(\mathcal O/z^2)^{d-2},
       \qquad \mathcal O=\mathbf Z_p[\zeta_p],\quad z=\sigma-1 .
$$
Any $d$ of these nonexceptional directions give a basis of $S$ by their actual Kummer classes. When $e=0$ there are no exceptional directions, including the two coordinate axes. This is the zero-excess case of [the exact terminal-order comparison](../notes/2026-12-10-the-excess-degree-of-the-split-pfaffian-is-the-exact-terminal-inert-order-in-every-minimal-split-field.md).

For this one specific bicyclic field the entire primary restriction kernel is
$$
       \ker\big(\Sha(E/F)[p^\infty]\longrightarrow
                   \Sha(E/D)[p^\infty]\big)=\Sha(E/F)[p].             \tag{2}
$$
In fact all the $p$-primary global elliptic cocycles dying over $D$ are locally trivial. For any nonexceptional intermediate field $B=B_{r\chi+s\delta}$ write $\bar Y_B$ for the elliptic Weil–Châtelet image of the corresponding vector. If $V_F=\Sha(E/F)[p^\infty]_{\rm div}$, then
$$
 \ker\big(\Sha(E/B)[p^\infty]_{\rm div}
                  \longrightarrow \Sha(E/D)[p^\infty]_{\rm div}\big)
       \simeq V_F[p]/(k\bar Y_B\cap V_F).                             \tag{3}
$$
For $rs\ne0$ the extension $D/B$ is cyclic and everywhere unramified. Its primes above the conductors, the fixed bad places and $p$ split completely. Thus (3) gives an exact elementary unramified capitulation group of dimension $\operatorname{corank}V_F-\dim(k\bar Y_B\cap V_F)$, even when $e>0$. When $e=0$ the divisible group upstairs is the quotient of the original divisible group by its entire $p$-torsion, under the actual restriction map. In particular the rotation acts trivially on it.

## Independent prescription of the quadratic value on fresh directions

We explain the quadratic step, since surjectivity of a first differential at the starting character does not by itself prescribe $C_\delta$. Allow fresh directions satisfying the fixed splitting conditions at the support of $\chi$, the bad places and $p$, whose own primes split in $B_\chi$. Include only characters on finitely many fresh primes in any one vector. On the space $U$ of their combinations with $\ell_\theta=0$, the whole form $C_\theta$ is intrinsic, as is its bilinear polarization.

For every nonzero linear functional $\lambda$ on the space $\mathcal A=\bigwedge^2S^\vee$, the scalar quadratic form $\lambda C$ on $U$ has infinite bilinear rank. Indeed $U$ is infinite-dimensional: one can keep choosing fresh directions, whereas $\ell$ takes values in finite-dimensional $S^\vee$. For any nonzero $\xi\in U$ the prescribed mixed differential on $\ker\ell_\xi=S$ takes all values of $\mathcal A$ on still fresher directions with zero first form. One can maintain the previously imposed splitting requirements and exclude the finite support of $\xi$. Thus there is a $\theta\in U$ with $\lambda(dC)_\xi(\theta)\ne0$. This excludes a finite-rank bilinear polarization on the infinite-dimensional space. Passage to any subspace of finite codimension leaves its rank infinite. This argument only uses the full mixed prescription with base first form zero.

Here is a finite version implementing the simultaneous choices. Prescribe any $\ell_\delta=\ell_1$ first, and prescribe $(dC)_\chi(\delta)$ modulo $\ell_\chi\wedge S^\vee$. One can find $\delta_0$ with these specifications: first use the first-form prescription and then use directions of zero first form and the surjectivity of the mixed restriction on $\ker\ell_\chi$. These restrictions on corrections are finitely many linear conditions. In their common kernel inside $U$, for every nonzero $\lambda$ choose a finite-dimensional subspace on which the polarization has rank at least $2\dim\mathcal A+2d+2$. There are finitely many $\lambda$, and the sum of the chosen subspaces is still finite-dimensional and retains each lower rank bound. Make all finite choices of quadratic representative for $C$ on this common finite space together with $\chi,\delta_0$. If a choice changes the mixed representative for $\delta_0$ by a term visible on $\ker\ell_\chi$ when $\ell_1\ne0$, correct $\delta_0$ by the mixed directions already included for surjectivity. In detail one may first include a finite spanning set of those correctors; on them $\ell=0$, so the mixed restriction is independent of the change of gauge. The high-rank space of subsequent corrections can be taken in the kernel of that restricted mixed map.

Now impose on these remaining linear directions the vanishing of the **whole** mixed value at $\chi$, so that the mixed matrix for $\delta$ stays fixed even in the chosen representative. There are at most $d-1$ additional constraints since its restriction to $\ker\ell_\chi$ was already zero. Restriction to a codimension-$j$ subspace lowers a bilinear rank by at most $2j$. Hence each nonzero scalar quadratic still has rank greater than $2\dim\mathcal A$ on the resulting common space $U_0$. On $\delta_0+U_0$, the quadratic part of the actual finite matrix is $C|_{U_0}$, unaffected by gauge. The complete sum of any nontrivial additive character of the resulting polynomial $\lambda C(\delta_0+\theta)$ has absolute value at most $p^{\dim U_0-R/2}$ when its polarization has rank $R$. This follows by differencing the square of the complete sum, using additive orthogonality on the complement of the radical. Fourier inversion on $\mathcal A$ shows that every matrix occurs: the trivial term is $p^{\dim U_0}$ before division by $\#\mathcal A$, and the sum of the absolute errors is at most $(p^{\dim\mathcal A}-1)p^{\dim U_0-R/2}$, which is smaller. Thus after fixing the mixed representative in full we can select the whole self-quadratic matrix at $\delta$.

## An explicit pencil and its initial matrix

Put $\ell_0=\ell_\chi$. Since $\chi$ is minimal, $P(\chi)\ne0$. The restriction of $C_\chi$ to the odd-dimensional space $\ker\ell_0$ has rank $d-2$. Choose $e_0,\ldots,e_{d-1}$ in $S^\vee$ with $\ell_0=-e_{d-1}$ so that on this hyperplane those pairs of its alternating form are $e_1\wedge e_2,\ldots,e_{d-3}\wedge e_{d-2}$, with the remaining direction its radical. Define
$$
 L_j(r,s)=s e_j-r e_{j+1}\quad(0\le j\le d-2),\qquad
 \ell(r,s)=L_{d-2}(r,s),\qquad
 C^\circ(r,s)=\sum_{i=0}^{m-1}L_{2i}(r,s)\wedge L_{2i+1}(r,s).
$$
At $(1,0)$ the prescribed $C^\circ$ agrees on $\ker\ell_0$ with the given form. Add $\ell(r,s)\wedge r a_0$ to $C^\circ$, for a fixed covector $a_0$, to match the entire representative at $(1,0)$. Denote the result $C^*$ and its $s^2$ coefficient by $C_1$.

Use the prescriptions above with $\ell_1=e_{d-2}$ and mixed restriction the $rs$ coefficient of $C^*$ restricted to $\ker\ell_0$. To avoid any dependence on an initial choice of extension, fix first a chosen representative of $C_\chi$ and the finite linear mixed restriction for pairs with zero first form. On enlarged finite coordinate spaces one may keep the representative at $\chi$: adding $\ell\wedge a$ with $a$ linear in the direction extends the required gauge. Corrections to $\delta_0$ by the mixed-surjective finite space keep $\ell_1$ fixed. Once the representative and mixed value are fixed, the difference of the actual mixed coefficient from the target is $\ell_0\wedge u$ for some covector $u$. Prescribe the actual self-quadratic value to be $C_1+\ell_1\wedge u$. The difference of the two quadratic matrices on the entire pencil is now
$$
                           s\,\ell(r,s)\wedge u ,
$$
which vanishes after wedging the divided-power expression with $\ell(r,s)$. All changing characters remain supported away from $\chi$ and have the indicated fixed-place splittings. The independence of $\ell_0,\ell_1$ proves that the two fields have group $k^2$.

The target Pfaffian is therefore the dual of
$$
                  \pm L_0(r,s)\wedge\cdots\wedge L_{d-2}(r,s).
$$
The signed maximal minors of the successive two-entry rows give (1), including both endpoints; this also follows directly from the relations $s v_j=r v_{j+1}$ and the two endpoint minors. Restriction of the actual scalar factor $A$ to this pencil is a nonzero homogeneous polynomial because $A(\chi)\ne0$. It has at most $e$ zeros on $\mathbf P^1(k)$. Any $d$ distinct remaining values in (1) are independent by the Vandermonde determinant, including a possible endpoint at infinity. Since $d-1+e\le(p-1)/2$, more than $d$ such values are available. No assertion about the scalar on the exceptional directions is needed.

## The complete kernel in the same field

For a minimal direction the corresponding point line in the original Selmer group is $kY$ by the cyclic Kummer theorem. Its image in the elliptic Weil–Châtelet group is the full kernel of restriction to that cyclic field: on the cyclic norm-zero point lattice the quotient by the generator difference is generated by the divided point. These classes are ordinary at every place in the acyclic split construction. Over $D$ the Kummer classes of all minimal directions become point classes at once. Their span is all of $S$. The negative point generator contributes no negative usual group, so the entire $\Sha(E/F)[p]$ dies.

For the converse let $u$ be any primary class killed in $D$. At every minimal intermediate field, multiplying its restriction by $p$ gives zero by the relative norm. Thus $pu$ belongs to the intersection of the base restriction kernels for all these fields. Each such kernel is the projected single point line. The projections of all the corresponding $Y$ span $\Sha(E/F)[p]$. Since $n>0$ is even, its dimension is at least two and the intersection of all those projected lines is zero. Hence $pu=0$. The cyclic kernels consist of usual classes. To check directly that $u$ itself is usual, at a ramified conductor the residual representation is acyclic with Frobenius $-1$, and remains without invariant points after a residue extension of $p$-power degree. There is no $p$-primary local kernel there because the completed local point module at the good prime away from $p$ is zero, also upstairs. At the fixed bad places the same acyclicity or splitting applies. At other unramified good places the local norm for the unramified cyclic extension is onto on points by good reduction, including at $p$; equivalently use the unramified norm on the connected smooth special fiber followed by the surjective unramified traces on its successive formal quotients. The local decomposition group in an unramified extension is cyclic, and local Tate duality gives zero kernel of restriction on primary elliptic cohomology. This proves (2) also for global primary cohomology.

At a minimal $B$ all the nontrivial rational Selmer constituents are already supplied by points. More precisely the sum of the base and norm-kernel divisible Selmer groups gives the full divisible Selmer group at $B$ by isogeny, and the second summand is the actual divisible point group. Therefore restriction maps $V_F$ onto $\Sha(E/B)[p^\infty]_{\rm div}$, with kernel $k\bar Y_B\cap V_F$. Combining with (2) proves (3). If $e=0$, the isogeny from $E$ and the norm kernels of all $p+1$ degree-$p$ subfields to the full restriction of scalars over $D$ supplies every rational component; this is the character decomposition of $k^2$ in characteristic zero. The same divisible-group argument then proves $\Sha(E/D)[p^\infty]_{\rm div}=\operatorname{res}_{D/F}V_F\simeq V_F/V_F[p]$. More generally the only possible additional rational divisible components upstairs lie in the at most $e$ exceptional directions. All auxiliary finite primary assertions used here refer to the norm kernels, not to prior finiteness of $V_F$.
