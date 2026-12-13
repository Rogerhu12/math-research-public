# R3313 — The complete prime-conductor second symbol is one fixed semiabelian Frobenius determinant times the same local scalar without any reduction-group exclusions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md)。以下保留全部证明正文。

# The complete prime-conductor second symbol is one fixed semiabelian Frobenius determinant times the same local scalar without any reduction-group exclusions

Keep $E:y^2=x^3+225$ and the [integer $H_q(g)$](../notes/2026-12-13-one-integer-at-each-split-prime-reads-all-usual-primary-lengths-to-the-full-first-invariant-factor-of-the-reduction.md) formed from its even modular symbol. Choose independent $P_1,P_2\in E(\mathbf Q)$, scaling by a fixed positive integer to meet the identity components at the bad primes. Use these points throughout, including for the [identity-Frobenius scalar $c_p$](../notes/2026-12-13-one-common-integral-scalar-for-the-actual-prime-conductor-second-symbols-and-the-squared-weil-pairings-at-all-identity-frobenius-primes.md). Let
$$
                  1\longrightarrow\mathbf G_m^2
                    \longrightarrow G\longrightarrow E\longrightarrow0
$$
be the extension defined by $P_1,P_2$ in this order under the principal polarization. It has the integral Poincaré model over the identity components. Choose integral lifts $R_i$ of $P_i$. They exist since the fibers are products of two multiplicative torsors and $\operatorname{Pic}(\mathbf Z)=0$; choices differ by signs. Use one fixed model and these same two points at all good auxiliary primes. None of the data below depend on Mordell–Weil points over varying fields.

Let $n=p^a\mid q-1$ with $p$ any sufficiently large study prime of either type and $q$ **any** good rational prime. Write $\Phi$ for arithmetic Frobenius at $q$. Set $\xi=g^{(q-1)/n}$ for a generator $g$ of $\mathbf F_q^\times$. In $G[n]$ take the first two basis vectors to be the two toric copies of $\xi$ and the last two to be arbitrary lifts $\hat e,\hat f$ of a basis of $E[n]$. For division points on the good reduction put
$$
  \mathcal D_{q,n}(g)=\det\big(
      (\Phi-1)n^{-1}\bar R_1,\ 
      (\Phi-1)n^{-1}\bar R_2,\ 
      (\Phi-1)\hat e,\ 
      (\Phi-1)\hat f\big)\quad\text{in }\mathbf Z/n.                    \tag{1}
$$
Here $n^{-1}$ means any preimage under multiplication by $n$. The determinant is independent of every lift and of the elliptic basis. Adding a division ambiguity adds a combination of the last columns, the torus is fixed, and changing the elliptic basis cancels between rows and columns. In particular this determinant can also be read on the Tate realization of the fixed 1-motive $[\mathbf Z^2\to G]$, mapping the two generators to $R_1,R_2$.

**Theorem.** With exactly the previously defined scalar, one has
$$
                     H_q(g)=c_p\,\mathcal D_{q,n}(g)\pmod n.           \tag{2}
$$
In particular the scalar is independent of the splitting of $q$ in the CM field and of all the elementary divisors of $\Phi-1$ on $E[n]$. This includes the case that $\Phi-1$ is zero modulo $p$ but nonzero modulo $p^a$. No inverse of that endomorphism is used. The equality $v_p(c_p)=\ell\Sha(E/\mathbf Q)[p^\infty]$ uses the entire usual primary. At good $q$ with $\Phi-1$ invertible, (1) is $\#E(\mathbf F_q)$ times the determinant of the two toric reductions in $G(\mathbf F_q)/n$ in discrete logarithm coordinates. At the other extreme $\Phi=1$ on $E[n]$, it is precisely the squared Weil logarithm. The normalization at this second extreme fixes signs below.

The [earlier integral lift to semiabelian surfaces](../notes/2026-12-12-the-integral-selmer-lift-to-two-fixed-semiabelian-surfaces-and-the-height-of-every-simultaneously-matching-rational-point.md) treats a different curve and the toric readings on a regular locus. Here we keep the extra two rows and columns even at completely singular reduction.

## A common determinant comparison over the rationals

Use the same auxiliary regular prime $r$ of arbitrarily high depth $B$ for an arbitrary finite list of target primes and depths, as in the identity-Frobenius scalar theorem. We recall the comparison, specifying its use also when $q$ is inert in $K=\mathbf Q(\sqrt{-3})$. Put $T=T_pE$ with coefficients extended to an unramified ring $O$ large enough to split the CM multiplication. The induced single CM line from $K$ is $T\otimes O$ integrally: the two conjugate summands are interchanged by a coset representative. Thus Shapiro identifies the compact complexes along the rational Dirichlet variables with the rational complexes for $T$, with the usual study condition by Kummer, and unrestricted at the auxiliary primes. At an inert $q$ the one local term over $K$ induces the same rational local term. The actual Euler product for omitting $q$ at augmentation is in both cases
$$
         e_q=\det(\Phi/q-1\mid T)=(q+1-a_q(E))/q.
$$
At an inert prime the CM scalar is $-q$ and its local norm is $q^2$, giving $1+1/q$ as required.

Let $C$ be the base compact usual complex with differential $N$. Write $C^q$ for the complex relaxed at $q$. The singular quotient $S_T$ in the triangle $C\to C^q\to S_T$ has in degrees one and two the differential $S=\Phi/q-1$ on $T(-1)$, using the notation $\Phi$ on the untwisted module. Choose the same bases on its source and target. At augmentation the matrix of $C^q$ can be taken to be
$$
                     \begin{pmatrix}N&B_q\\0&S\end{pmatrix}.          \tag{3}
$$
In this note $B_q$ denotes this off-diagonal block. The two slots of the bottom row group are the terminal singular coordinates. All integral matrices and complexes in the proof may be extended to $O$.

Let $X$ be the variable at $q$, using $\sigma_q=1+X$ for the generator given by $g$. Use the matrix $M_q(X)$ of the relaxed deformation with the bases (3) at zero. Its constant determinant is zero. There are at least two integral zero columns in $N$ in kernel bases, so its linear determinant term is zero modulo $n$. If the old usual primary is infinite there are more than two such columns, so the quadratic determinant term vanishes modulo $n$ also. The unit cofactor identity and Dirichlet Gauss comparison of the [single integer theorem](../notes/2026-12-13-one-integer-at-each-split-prime-reads-all-usual-primary-lengths-to-the-full-first-invariant-factor-of-the-reduction.md) give the same vanishing for $H_q$. This proves (2) in that case.

Otherwise write $t=\ell\Sha[p^\infty]$. In (3) arrange that $N$ has two zero columns from $P_1,P_2$, two zero rows projecting onto the free quotient of $H^2(C)$, and an invertible-over-the-field block $N'$ with $v_p(\det N')=t$. Fix the same base choices for all $q$. The determinant comparison in the [common scalar proof](../notes/2026-12-13-one-common-integral-scalar-for-the-actual-prime-conductor-second-symbols-and-the-squared-weil-pairings-at-all-identity-frobenius-primes.md) gives a single unit, modulo the respective $n$, relating $H_q(g)$ and $[X^2]\det M_q(X)$ for the whole finite list. More explicitly take $B>t+\max(a+v_p(e_q))$, and add to the list any desired identity-Frobenius witness. At $X=0$ the additional variable $Y$ of $r$ gives a triangular cone with fixed old $r$-matrix and singular determinant of constant term $e_q$. The ratio of the actual $Y^2$ coefficient and the $r$-matrix quadratic coefficient determines the unit at $(0,0)$ modulo $p^{B-t-v_p(e_q)}$ by the two Euler identities. At $Y=0$ the removed actual factor has constant $e_r$, a unit. Bases at the common origin are exactly (3), with the acyclic $r$ quotient removed using the same old identification for all $q$. Equivalently take the actual matrix restricted to $Y=0$ for $M_q(X)$; its $r$-term stays acyclic, and the determinant normalization at the origin is fixed in the triangular presentation at $X=0$. The Gauss augmentation is $-1$. This argument needs $e_q\ne0$ in characteristic zero only. The local basis of $S_T$ contributes no factor since it is the same in both degrees.

## The free rows via the torus extension

We prove that, up to one fixed unit independent of $q$,
$$
             [X^2]\det M_q(X)=\det N'\ \mathcal D_{q,n}(g)\bmod n.     \tag{4}
$$
Set $U=\mathbf Z_p(1)^2$, $W=T_pG$. Use the compact integral local conditions for the sequence
$$
                      0\to U\to W\to T\to0 .
$$
For each term denote the base and relaxed complexes by $C_L,C_L^q$, the local singular complex by $S_L$. They give a diagram of exact triangles in both directions. Here are details of the local and global comparisons used in this diagram.

Away from the bad primes and $p$ use unramified cochains before relaxation. At the bad primes the nonidentity elliptic components have fixed order prime to the retained $p$; the old elliptic $p$-cohomology is acyclic by its additive prime-to-$p$ inertia with no invariants. The integral condition on the torus is units. At $p$ the semiabelian scheme has good reduction. The compact Kummer groups are exact for the three terms by integral lifting over the local ring and the torus valuation, as in the integral lift argument. The corresponding local finite complexes here are represented by those groups in degree one: there are no residual invariants at $p$ even over an unramified $p$-extension, since $p\nmid\#E(\mathbf F_p)$ for the retained $p$ and $\mu_p$ is ramified. For $E$ the assertion follows from the rational three-torsion and Hasse for large $p$; no new fixed vectors appear under a $p$-group extension if there were none at the base. Reduction and passage to first-order coefficients commute with this local condition. Indeed over the unramified $p$-extensions involved, completion of integral points is identified by the formal logarithm with $p$ times the Lie lattice, free over the local group ring by the unramified normal basis; the reduction groups have order prime to $p$. The maps to cochains are the compatible Kummer maps. At other unramified places the finite complexes are the usual two-term Frobenius complexes. These descriptions also justify functoriality for the first-order cyclotomic-at-$q$ deformation used below.

For one copy of $\mathbf Z_p(1)$, the base compact complex with unit conditions has only $H^3=\mathbf Z_p$. This follows from global units, class number one, and compact duality (the dual finite condition is unramified, with no nontrivial everywhere unramified abelian extension of $\mathbf Q$). Relaxing $q$ adds $H^1$ generated by the Kummer class of $q$ and removes $H^3$, with no other cohomology. Indeed the singular complex on the torus is $[\mathbf Z_p\xrightarrow{0}\mathbf Z_p]$, and its terminal map to base $H^3$ is an isomorphism by the local invariant, dual to restriction on constants. These assertions hold for the two copies separately. In particular
$$
          H^2(C_W^q)\simeq H^2(C_T^q),\qquad
          H^2(S_U)\simeq H^3(C_U).
$$
The base connecting map
$$
                  \delta:H^2(C_T)\longrightarrow H^3(C_U)
$$
is the pair of free coordinates given by $P_1,P_2$, up to a fixed change of basis. In fact its Pontryagin dual is the boundary on the two constant dual generators, by Poitou–Tate functoriality. The Cartier dual extension of the $p^j$-torsion of a Poincaré extension has boundary at $1$ the Kummer class of the defining point up to the common sign: lifts of $1$ are splittings above that character of the kernel, equivalently trivializations after choosing a $p^j$-division of the defining dual point. Translation of the division by a torsion point changes the splitting by the Weil pairing. Thus passing to the discrete limit gives the two point lines. They are a basis on the divisible part in the finite-primary case. This proves the free-coordinate assertion, including annihilation of torsion.

Consider the composite
$$
       h:H^2(C_T^q)\xrightarrow{\sim}H^2(C_W^q)
                              \longrightarrow H^2(S_W).
$$
On classes from $H^2(C_T)$ this is $\delta$ followed by the inverse of $H^2(S_U)\to H^3(C_U)$ and inclusion into the singular $W$ quotient, up to the triangle sign. This follows by lifting in the two triangles: the boundary of a base lift is killed in $C_U^q$, and its chosen primitive there gives the singular class mapping to that boundary. In toric singular bases the local invariant is fixed independently of $q$ by arithmetic Frobenius and the tame character of a uniformizer. In particular the map on old free rows is a fixed invertible matrix $J$, and the old torsion rows map to zero.

Choose lifts of the elliptic basis in $W(-1)$ and write the singular differential of $W$ as
$$
                  \begin{pmatrix}0&B'\\0&S\end{pmatrix}.
$$
The target of $h$ is its cokernel. From (3), $h$ lifts on the old free and two singular rows to a matrix
$$
                    L=\begin{pmatrix}J&D\\0&1_2\end{pmatrix}.
$$
Indeed it induces the natural projection to the same elliptic singular cokernel; the last two lifts can therefore be changed by singular columns to have bottom coordinates exactly the identity. Take zero on the old torsion rows. Then
$$
              L\binom{B_{q,\mathrm{free}}}{S}=\binom{B'}S             \tag{5}
$$
**integrally**. Both sides represent zero in the target, and $S$ is injective over $\mathbf Z_p$ because the Frobenius eigenvalues have complex absolute value $\sqrt q$. Thus two combinations of its singular columns with equal bottom coordinates have equal top coordinates also. This argument imposes no bound on the inverse of $S$ modulo a power of $p$.

## The two derivative columns

Expand the determinant along the two old kernel columns modulo $(n,X^3)$. Their derivatives are the Bocksteins of $P_i$ in $H^2(C_T^q)/n$. This is simply the connecting map of the deformation modulo $X^2$ applied to the reduced integral cocycles. After applying $h$, each derivative is represented in the singular $W$ cokernel modulo $n$ by
$$
                 \pm(\Phi-1)n^{-1}\bar R_i                           \tag{6}
$$
in tame coordinates. To verify this, lift the two old cocycles to the global Kummer classes of $R_i$ in $C_W^q$. They satisfy the integral conditions by construction. Bockstein commutes with projection to $T$ and restriction to $q$. There is no additional degree-three term in either relaxed complex by the displayed triangles. Locally the Kummer classes are unramified, with Frobenius values in (6). Cup with the infinitesimal Dirichlet character and passage to inertia degree one sends such a value to itself up to the fixed cup sign, in the cokernel of $\Phi/q-1$. Explicitly the unramified degree-one cocycle on Frobenius cups with the restricted character on tame inertia, which takes value $1$ on a generator acting by $g$ on $\mu_q$; the action on the inertia cohomology introduces $q^{-1}=1\bmod n$. One may choose a compatible $p$-adic tame basis giving this generator in the order-$n$ quotient. Its tame root at level $n$ is exactly $g^{(q-1)/n}$ by the uniformizer calculation in the identity-Frobenius proof. This is the coordinate convention in (1). In particular no choice of a local division in the rational reduction group has been assumed.

The other old columns supply $\det N'$. In the remaining four rows apply $L$, of fixed unit determinant. By (5) the two constant extra columns become the last two columns in (1), since $q=1\bmod n$. By (6) the two derivative columns give its first two columns up to adding combinations of the last two and the common sign. This proves (4).

Finally, if $\Phi=1$ on $E[n]$, the Kummer pairing for the two Poincaré extensions makes $B'$ the two rows pairing with $V_{P_i}$ under the Weil form, up to the common sign. This is the same Cartier dual description as for $\delta$, now over the residue field. In a symplectic basis for $\xi$ its determinant is the determinant of the two $V_{P_i}$ coordinates. The two lower coordinates of (6) are those vectors themselves. Swapping two pairs of columns has positive sign, giving $\mathcal D=\Delta^2$. If $\Phi-1$ is invertible, eliminate the bottom coordinates of the first two columns by the last two: this leaves the toric Kummer images under the inverse of the inclusion on quotients and the determinant $\det(\Phi-1)=\#E(\mathbf F_q)$. For the general case include in the comparison a fully split prime with unit point determinant at the maximal desired depth. The fixed unit in (4) together with the analytic comparison is then calibrated by the already established scalar $c_p$. This proves (2) for all $q$. The remaining horizontal problem is to show that this common scalar is nonzero at infinitely many different study primes.
