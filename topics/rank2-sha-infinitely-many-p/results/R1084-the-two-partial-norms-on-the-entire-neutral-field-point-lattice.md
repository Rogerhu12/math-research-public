# The two partial norms on the entire neutral-field point lattice

**已证明（同一四标签加强选择下）。** Let $N/K$ be the bicyclic neutral field of the anisotropic quadratic and independent cubic construction. Put $G=\langle s,t\rangle$, with the three original mark blocks having $s$-inertia and the fourth having $t$-inertia, and take $C_s=N^{\langle t\rangle}$, $C_t=N^{\langle s\rangle}$. Write $W=M_K$, $M_L=E(L)\otimes\mathbf Z_p$ for a number field $L$, and $N_s=\sum s^i$, $N_t=\sum t^i$. Use inverse limits of the local point groups modulo $p^j$ for local completions. The following calculations concern the entire $M_N$. Their mixed submodule is $M=\ker N_s\cap\ker N_t$, the points of the actual connected norm variety $B$.

## The integral boundary

The integral row and column sums give an exact sequence of abelian varieties
$$
 0\longrightarrow B\stackrel{i}{\longrightarrow}\operatorname{Res}_{N/K}E
 \stackrel{(N_t,N_s)}{\longrightarrow}\mathcal F\longrightarrow0,
 \qquad
 \mathcal F=\ker\left(\operatorname{Res}_{C_s/K}E\oplus
 \operatorname{Res}_{C_t/K}E\xrightarrow{\,N_s-N_t\,}E\right).
$$
Over a splitting field the two prescribed margin vectors must have equal sums. Given such a pair, fill a matrix using its last row and last column, with the corner determined by their equality. The kernel is freely parametrized by the upper left $(p-1)$ by $(p-1)$ block. These are integral operations, hence both indicated kernels are connected and the maps retain their stated lattices. Write
$$
 F=\{(a,b)\in M_{C_s}\oplus M_{C_t}: N_sa=N_tb\},\qquad
 T=(N_t,N_s)M_N\subset F .
$$
Flatness over $\mathbf Z$ identifies $F$ with the completed global point group of $\mathcal F$. For either pure cyclic field the actual point norms are $pW+\mathbf Z_p Z$, where $Z$ is the original negative point. The same field $N$ contains an actual point $Y_Z$ with $N_tY_Z=N_sY_Z=Z$ by [the three physical orbit restrictions](R1084-both-protected-classes-in-the-complete-neutral-heegner-point-orbit.md). Consequently every $w=N_sa=N_tb$ has a simultaneous lift $Y_w$ with both margins $w$: if $w=pv+cZ$, use $v+cY_Z$. Then
$$ P_f=a+b-Y_w\in M_N,\qquad (N_t,N_s)P_f=p(a,b), \qquad f=(a,b). \tag{1} $$
In particular $pF\subset T$. The group $F/T$ injects by the connecting homomorphism into $H^1(K,B)[p]$.

There is a finite lift of each one of these actual boundary classes. In
$0\to B[p]\to(\operatorname{Res}E)[p]\to\mathcal F[p]\to0$, the last term has no $K$-invariants: it embeds into the two induced elliptic $p$-torsion modules, whose relevant number fields have no $p$-torsion. The point Kummer of $P_f$ maps to zero since its two margins equal $pf$. Thus it has a unique global inverse image in $H^1(K,B[p])$. Its WC image is $\delta_{\mathcal F} f$ with the positive coboundary convention. Indeed choose a $p$-division of $P_f$ and adjust its margins by a geometric $p$-torsion lift so that its image is $f$. Its coboundary gives both claimed classes. This calculation can be done with discrete representatives modulo $p$ and gives the same maps after completion. Changing $Y_w$ by an element of $M$ changes the finite representative by a $B$-point Kummer.

## All the local conditions

At a mark with $s$-inertia, the place splits in $C_t$, and is totally ramified in $C_s$ with unchanged residue field. The complete split labels at the other blocks ensure the decomposition group is just that inertia group. Good reduction away from $p$ identifies all the local $p$-completed point groups involved with $D_q=E(k_q)[p^\infty]$; inertia acts trivially. Write $b_j$ for the reductions of $b$ at the $p$ split places. The two prescribed margins have a local lift exactly when
$$ b_j\in pD_q\quad\text{for every }j. \tag{2} $$
Indeed the local map on the $p$ actual components is $(u_j)\mapsto(\sum_j u_j,(p u_j)_j)$. If $p u_j=b_j$, their sum differs from $a$ by an element of $D_q[p]$, by the defining relation $pa=\sum_j b_j$. Correct one root by this difference. At a mark with $t$-inertia the exact test is that every split local component of $a$ belong to $pD_q$. At the study and fixed bad primes all labels are split. Elsewhere there is good reduction and the labels are unramified. The sequence of integral abelian schemes then has connected kernel with good reduction, by unramified descent of the split row-column sequence. Lang's theorem on the special fiber and smooth lifting make the map on local integral points surjective. The archimedean places give no $p$-primary obstruction. These facts give an exact global characterization
$$
 \ker\big(\Sha(B/K)[p^\infty]\stackrel{i_*}{\longrightarrow}
                 \Sha(E/N)[p^\infty]\big)
 = F_{\rm loc}/T,
 \qquad F_{\rm loc}=\{(a,b)\in F:\text{all tests (2) and their transposes hold}\}. \tag{3}
$$
Here the kernel on full WC is already killed by $p$, by (1). A finite representative from (1) is ordinary at all places if and only if its WC class is locally zero, by the local Kummer exact sequence.

The actual two positive invariant margins are detected by (2). One has $F^G=\operatorname{diag}W$ and $T^G=\operatorname{diag}(pW+\mathbf Z_p Z)$. For the reverse inclusion in the second equality, if $P$ is a common invariant margin of $Y$, the connecting class in $H^1(G,M)$ for $\operatorname{diag}P$ depends only on $P\bmod pW$, since $p$ kills $F/T$. More directly, the exact point sequence gives $0\to T^G/\operatorname{diag}(pW)\to H^1(G,M)\to H^1(G,M_N)$. Its kernel is precisely the negative line supplied by $Y_Z$, by [the physical overorder and cohomology](R1084-the-physical-two-direction-overorder-and-its-entire-cohomology-image.md). For a base point $P$ the finite lift of the diagonal margin in (1) is $n'\kappa_p(P)$ in the mixed label, where $xy n'=N_G$ up to the defining centered generators; the scalar is fixed by requiring this equality exactly. Indeed (1) can take $P_f=P$, and Shapiro sends its finite Kummer to $N_G\kappa_p(P)$. By (2) it is usual exactly when the Kummer of $P$ vanishes at every old mark. The original full marked three-dimensional Selmer group has protected basis $X_1,X_2,\kappa_p(Z)$, all strict at those places. Its intersection with the base point Kummers is exactly $k\kappa_p(Z)$, since the WC images of the two $X_i$ are independent. Thus the image of $F^G$ in the actual boundary (3) is zero in the precise sense $(F^G\cap F_{\rm loc})\subset T$. This uses the full collection of original finite rows; (2) for a pair of general pure-axis points still requires the tests at the opposite blocks.

## A common numerical constraint on every mixed cyclic restriction

Put $L=N_G M_N$. Then
$$
 p^2 W+\mathbf Z_p\,pZ\ \subseteq\ L\ \subseteq\ pW . \tag{4}
$$
The lower inclusion uses base points and the true $Y_Z$. For the upper one, factoring through a cyclic field puts $L$ in $pW+\mathbf Z_p Z$. A complete norm with a unit coefficient of $Z$ modulo $pW$ would give an ordinary $p$-Selmer preimage of $\kappa_p(Z)$ by point Kummer and corestriction. This contradicts [the actual bicyclic norm obstruction](R1084-four-label-every-cyclic-norm-and-the-genuine-bicyclic-norm-obstruction.md). Define the common integer
$$ d_N=\dim_k L/(p^2W+\mathbf Z_p\,pZ),\qquad 0\le d_N\le2. $$
Let $C/K$ be any mixed cyclic field inside $N$; its defining covector sees both original inertia axes. For $H=\operatorname{Gal}(N/C)$ put $Q_C=\ker(N_{C/K}:M_C\to W)$ and take the cyclotomic uniformizer $\pi$. The mixed point calculation cited above gives $N_HM=\pi^3 Q_C$. The whole intersection is thus $N_H M_N\cap Q_C=\pi^{r_C}Q_C$ with $0\le r_C\le3$, since $Q_C$ is free of rank one over its cyclotomic ring. Applying the actual cyclic point norm on $M_C$ gives
$$ [M_C:N_HM_N]=[pW+\mathbf Z_pZ:L]\,[Q_C:\pi^{r_C}Q_C]=p^{3-d_N+r_C}. \tag{5} $$
The restriction kernel on whole elliptic WC is $H^1(H,M_N)$ by inflation-restriction and finite-group cohomology on the completed point lattice. It is killed by $p$. Every element is locally usual: the marked primes split in $N/C$, the fixed bad and study primes split, and at unramified good primes local unramified WC vanishes by good reduction and Lang's theorem. For this last assertion over an unramified finite extension one may compute finite cyclic cohomology using the good special fiber and formal coordinates; equivalently it is contained in $H^1_{\rm ur}(C_w,E)$, which is zero.

Write $h_C=\dim_k H^1(H,M_N)$. The rational ranks are $p^2+2$ for $M_N$ and $p+2$ for its $H$-fixed lattice $M_C$: there are $p+1$ rank-one faithful cyclotomic constituents in the former, with base rank three. Under $H$ the rational trivial multiplicity is $p+2$ and its faithful cyclotomic multiplicity is $p$. The cyclic Herbrand quotient $\#\widehat H^0/\#H^1$ is therefore $p^{p+2-p}=p^2$. Combining with (5) yields the simultaneous actual identities and bounds
$$ h_C=1-d_N+r_C,\qquad
   1+d_N\le r_C\le3,\qquad 2\le h_C\le4-d_N. \tag{6} $$
Here the lower bound $h_C\ge2$ uses the two true positive classes, independent over $C$ and both killed over $N$. This calculation leaves the finite row evaluations (2) for general margins and the two possible positive full norm directions in (4) to be determined.
