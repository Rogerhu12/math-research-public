# The second ramified CM coefficient in an integral crystalline frame

**已证明（2026-11-30）。** 同一原 ramified CM 两结构 lift 的整二阶余项，由实际晶体框中的三次 jet 精确给出；完整有号和仍是原 $g'_{137}(-5p)/p^2$，其非零尚待证明。

This continues [the original division packet and second CM error](R1082-the-original-division-packet-and-the-ramified-cm-second-error.md). Source checkpoint: 2216899a0620f9f3015c6b889498883306f2ddac1904e3fdfe65b7fad3a6cf30. The root checked Messing's original Chapter V, admissibility in (1.4), the equivalence (1.6), and the abelian-scheme version (1.10); the nilpotent divided powers and precision after division by the ramified parameter are specified below.

Use the fixed modular curve $X=X_0(32)$, its map $\phi:X\to E_1$ with $\phi^*\omega_{E_1}=m f_1$, and the primitive quaternionic section $\Phi$ for $h_1$ on $B_{p,\infty}$ from the division-algebra packet. All signs and automorphism masses on the two true $2$-orientations, the type-I function at $137$, and the ideal-representative norm character at $137$ are as in that packet. Take a marked supersingular $A/k$, $k=\mathbf F_{p^2}$, $W=W(k)$, $F=W[1/p]$, with the canonical $p^2$-Frobenius $[-p]$. Conjugation on $F/\mathbf Q_p$ is denoted by a bar. Throughout $p>7$ on the original ray. All residue fields and uniformizers in the proof are fixed by these data.

### Two structural CM points in the same truncated deformation space

Use the contravariant crystalline $H^1$ of $A$ over $W$. Its integral endomorphism representation acts by pullback. This reverses products, and leaves reduced traces and reduced norms unchanged. Choose an unramified quadratic order inside the maximal division order and a uniformizer $\Pi$ conjugating that order and satisfying $\Pi^2=p$. Such a presentation exists since the norm from the unramified quadratic units is onto $\mathbf Z_p^\times$. The two idempotents of the split action on the crystalline module give free rank-one $W$ summands. Modulo $p$, $\Pi^*$ has rank one and kernel the Hodge line. Indeed its determinant has valuation one, it acts trivially on differentials, and its square vanishes. Choose the basis $e_1,e_2=\Pi^*e_1$ so that $e_1$ generates the complementary eigenline. This makes $e_2$ a generator of the other eigenline, reducing to the Hodge line. Name the two unramified embeddings in this order.

In this same basis use the entries of the actual pullback matrices to define $A_0,B,C,E\in W$ by
$$
 M_\Phi=\begin{pmatrix}pA_0&pB\\ \bar B&-pA_0\end{pmatrix},\qquad
 M_Y=\begin{pmatrix}pC&pE\\ \bar E&-pC\end{pmatrix}.
$$
Here $\bar A_0=-A_0$, $\bar C=-C$, and $Y^2=dp$ with $d\in\mathbf Z_p^\times$. In particular $E\bar E=d-pC^2$, so $E$ is a unit. The shape of $M_\Phi$ uses the radical assertion already proved for the physical section. Direct multiplication gives
$$
 q_\Phi(Y):=\frac{\operatorname{Trd}(\Phi Y)}p
   =\operatorname{Tr}_{F/\mathbf Q_p}(p A_0 C+B\bar E).
 \tag{1}
$$

Take $R=W[w]/(p,w)^4$ and the analogous constant base $W/p^4$. The nilpotent kernel of $R\to k$ has divided powers $x^j/j!$ for $j=1,2,3$, and all subsequent divided powers vanish. These extend the canonical structure on $(p)$ since $p>7$. The crystal on this thickening is obtained by scalar extension from the crystalline module over $W$. The Grothendieck–Messing deformation theorem and Serre–Tate identify the line $R(e_2+w e_1)$ with a framed deformation of $A$ to $R$. Its cyclic subgroup of order $32$ lifts uniquely. Write $P_A(w)$ for its map to the modular curve, with $P_A(0)$ pulled back along the constant-base map. The construction is functorial for maps of these divided-power thickenings. See [Messing, *The crystals associated to Barsotti–Tate groups*, Chap. V, (1.4), Thms. (1.6) and (1.10), pp. 150–158](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/messing72.pdf), applying the abelian-scheme version after duality to the stated contravariant convention; for the canonical height-one lifting with specified structural embedding see Gross, *On canonical and quasi-canonical liftings*, Prop. 2.1, and Gross–Zagier, *Heegner points and derivatives of L-series*, III §5, pp. 258–259.

Let $s^2=dp$ and $R_s=W[s]/(s^2-dp,s^4)$. Its kernel over $k$ has the same nilpotent divided powers. The two structural CM lifts $P_\pm$ over $\mathcal O_{F(s)}$ reduce over $R_s$ to
$$
               P_A(w_\pm),\qquad w_\pm=(pC\pm s)/\bar E.               \tag{2}
$$
Indeed $Y^*$ acts on the Hodge line of the specified lift by $\pm s$. Applying its second row to $(w_\pm,1)^t$ uniquely forces (2) over $R_s$ and the first row agrees since $E\bar E+pC^2=d$. Thus one uses the actual eigenvalue on the lifted cotangent line, even though over this Artin ring other invariant lines with unspecified eigenvalue could coincide to lower order.

### The finite formula

Take $t=-x/y$ on $E_1:y^2=x^3-x$ at the origin and define three coefficients at this single vertex by
$$
 t\bigl(\phi(P_A(w))-\phi(P_A(0))\bigr)
             =F_1 w+F_2w^2+F_3w^3\quad\text{in }R.                    \tag{3}
$$
The three coefficients are defined modulo $p^3,p^2,p$ respectively. On $E_1$ the formal group in the $t$ coordinate agrees with addition up to terms of total degree at least five. One way to see this is the action of Gaussian $i$ by a primitive fourth root on $t$. The formal logarithm is $t+O(t^5)$; its coefficient in degree $n$ has denominator dividing $n$ over the ring of good reduction. Thus for $t\in s\mathcal O_{F(s)}$, its terms of degree $n\ge5$ lie in $s^5\mathcal O_{F(s)}$, since $n-2v_p(n)\ge5$. The points $\phi(P_+)-\phi(P_-)$ and their parameter $t$ are anti-invariant for $s\mapsto-s$. In the anti-invariant part, congruence modulo $s^4$ therefore gives congruence modulo $s^5$, since the only nonzero coefficient degrees can be odd. The same holds for the difference of the two sides of (3) at $w_+,w_-$. Substituting (2) into (3) now gives
$$
 \mathscr L(A,Y)=\frac{d}{2ms}\log_{E_1}\bigl(\phi(P_+)-\phi(P_-)\bigr)
 \equiv \frac d m\left\{\frac{F_1}{\bar E}
       +p\left(\frac{2CF_2}{\bar E^2}+\frac{dF_3}{\bar E^3}\right)\right\}
                    \pmod{p^2}.                                      \tag{4}
$$
The cubic divided difference in (4) is $(3p^2 C^2+dp)/\bar E^3$ before truncation. Evenness of the $s^4$ term is essential to the precision after dividing by $s$.

Let $\tilde c\in W$ lift the single global nonzero $c$ specified by the division-algebra comparison, and put $D_j=\tilde cF_j/m$. The first-digit comparison $q_\Phi(Y)\equiv-\operatorname{Tr}(\tilde c\,\mathscr L(A,Y))\pmod p$ gives
$$
             B+\overline{D_1}\equiv0\pmod p.
$$
For completeness this is an equality of elements of $k$, stronger than an equality of their traces at one $Y$. The calculation of the first digit uses only the local action on the formal group of $A$, the two structural liftings, and the fixed modular map on the framed deformation space. It applies to every $Y$ of the indicated matrix shape with $C=0$ and arbitrary $E\in W^\times$, taking $d=E\bar E$. Equations (1) and (4) then give the trace against all $\bar E\in k^\times$. The trace pairing on $k/\mathbf F_p$ is nondegenerate. Alternatively one may take global traceless elements with those residues in the completed marked endomorphism lattice before the first-digit comparison; positive definiteness at infinity imposes no congruence on their local residues.

The integral vertex coefficient $J_A=(B+\overline{D_1})/p\bmod p$ is consequently defined. Use $d/\bar E=E+pC^2/\bar E$ in (4). The second residual coefficient from the division-algebra packet is precisely
$$
 \boxed{\displaystyle
 \mathscr E_\Phi(A,Y)\bmod p=
 \operatorname{Tr}_{k/\mathbf F_p}\left(
       J_A\bar E+A_0 C+
       D_1\,\frac{C^2}{\bar E}
       +2D_2\,\frac{CE}{\bar E}
       +D_3\,\frac{E^2}{\bar E}\right).}                              \tag{5}
$$
All entries on the right of (5) are reduced modulo $p$. In particular the second Witt coordinate of the endomorphism marking $Y$ has disappeared. One vertex coefficient still records the true characteristic-zero eigenvector $\Phi$ at the next precision. The coefficient $D_1$ is a unit at every vertex because the fixed differential is nowhere zero on the genus-one curve, or equivalently because $B\bmod p$ was proved nonzero everywhere. The individual summands in (5) use the chosen crystal frame. Their total is the intrinsic residual coefficient of the same physical marking.

### The actual signed sum and good Hecke correspondences

For the true labels at $d=-685$ the complete signed average of (5), including the original weights at $2$ and $137$ and automorphism masses, equals $g_{137}'(-5p)/p^2\bmod p$. The Gross–Zagier vanishing of the full genus trace is used here at the logarithmic level prior to truncation. The trace-pairing formula at each marking retains all three Taylor terms in (4).

One can also verify where the Hecke sensitivity of (5) lies. For a good prime $j\nmid 2\cdot137p$ and each actual cyclic $j$-isogeny $\alpha:A\to A'$, transport the two lifted points by the unique lift of its subgroup, and put $Y'=j\alpha Y\alpha^{-1}$, $s'=js$, $d'=j^2d$. These specify actual lifted pairs even when the resulting global order is imprimitive at $j$. The local structural embedding at $p$ is maximal since $j$ is a unit there. Let $\mathcal T_j=j^{-1}\sum_\alpha$ on the transported pairs, and let $a_j=a_j(E_1)$, $t_j=a_j(h_1)/j$. The true Hecke correspondence on $\phi$ gives
$$
 \mathcal T_j\mathscr L=a_j\mathscr L,\qquad
 \mathcal T_j q_\Phi=t_j q_\Phi.
$$
For the first identity, $d'/s'=j d/s$ cancels the normalizing $1/j$ and the constant cusp translation disappears on a difference. For the second, reduced trace transports by conjugation and $Y'$ contains the factor $j$. Applying the common lift $\tilde c$ on all vertices gives exactly
$$
       (\mathcal T_j-a_j)\mathscr E_\Phi
             =\frac{t_j-a_j}{p}\,q_\Phi .
$$
After the full original signed genus average the right side is zero modulo $p$, since $\sum^*\mathscr L=0$ and $q_\Phi\equiv-\operatorname{Tr}(\tilde c\,\mathscr L)\pmod p$. Thus a nonzero first Hecke eigenvalue difference does not by itself force a nonzero value in (5). A nonzero complete sum would give $v_p(u_1)=1$ by the already known common $p$-divisibility of $g'_1$ and $u_1$. This calculation does not establish such a prime.
