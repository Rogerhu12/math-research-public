# Distinct second finite readings separate the actual norm fields in a pencil of inert circles

**已证明。** 固定最浅正则圆 $J$ 和其原负点范数障碍。在两个不同次槽比例的新惯性圆各自此障碍都消失，但在其合成域中每个混合度 $p$ 子域均存活。可在同一初等合成域中指定多种不同单位比例；仅用同一个最浅圆的一条整点格，不改变给定点 $Z$。

Use $E=E_{137}$, $K=\mathbf Q(\sqrt{-7})$, the common sufficiently large study prime $p$, $J/K$ a least-depth regular circle, $A=A_J$, and $z=h^{1/2}-h^{-1/2}$ for the fixed regular Artin generator. Let $k=\mathbf F_p$, $e=p-1$, $R=k[\mathrm{Gal}(J/K)]=k[z]/z^p$. Let $T=T_J$ be the fixed primitive generator of $A(K)\otimes\mathbf Z_p$ over $O=\mathbf Z_p[\zeta_p]$. Its residual $z$-Kummer is $u$; put $y=\kappa_p Z$ for the fixed negative elliptic point. Use the same integral previous $137$ genus, both $32$ flags and Hall coordinates. We use the [second finite coefficient theorem](R1082-a-new-inert-prime-detects-the-second-finite-coefficient-and-makes-the-fixed-negative-point-a-true-norm.md). Its prime prescription lets us fix any nonzero $\rho\in k$ and choose a new good inert prime $t$ at which $p\parallel t+1$, $y(t)\ne0$, the positive evaluation has kernel $K_1=\ker B_J(\cdot,y)$, and
$$
               u(t)=0,\qquad y(t)=\rho\, U_1(t).
$$
Here $U_1(t)$ is the upper signed coefficient of the actual two-slot Kummer of $T$, in its fixed regular coefficient lattice. The two vectors belong to the same negative elliptic line. Changing the representative of $\mathrm{Fr}_{t^2}$ or its inert residue frame transports both by the same linear map. The theorem gives $Z\in N_{JC/C}E(JC)_p$ for the degree-$p$ circle of this $t$, where a subscript $p$ denotes tensor with $\mathbf Z_p$. The norm cokernel is killed by $p$, so a norm equality in the completed group also implies the ordinary integral norm condition on $Z$.

Choose distinct such primes $t_i$ with prescribed ratios $\rho_i$, and let $C_i/K$ be their degree-$p$ ring-class fields. They are independent by ramification, and each $C_j$ for $j\ne i$ splits completely at $(t_i)$, an unramified principal rational prime ideal. Put $F=\prod_i C_i$ (compositum). A degree-$p$ graph field $D$ in $F/K$ specified by $\sum a_i\eta_i\ne0$ is totally ramified at precisely the $t_i$ with $a_i\ne0$ among these places, with local residue degree one. It is disjoint from the old regular $J$.

Suppose $Z=N_{JD/D}X$, $X\in E(JD)_p$. The two group directions commute, so in the *old* $E(J)_p$ the point
$$
                     B=N_{JD/J}X-Z
$$
has $N_{J/K} B=0$: both terms have trace $p Z$. Hence $B=bT$ for a single $b\in O$, because the whole old norm-zero point lattice is $OT$. At every $t_i$ ramified in $D$ the local elliptic norm in $JD/J$ reduces modulo the maximal ideal to multiplication by $p$ on the common residue curve. The formal kernel is pro-$t_i$, and $t_i\ne p$, hence the norm vanishes on the local finite $p$-Kummer modulo $p$. In all $p$ branches of the split $J$ this gives
$$
                  \operatorname{loc}_{t_i}(bT)=-\,N_h y(t_i)
                    \quad\text{in } V\otimes R,\qquad
                       N_h=\sum_{j=0}^{p-1}h^j=z^e .
                  \tag{1}
$$
The equality $N_h=z^e$ holds in $R$ because $z=(h-1)h^{-1/2}$ and $(h-1)^{p-1}=N_h$; multiplication by a group element preserves $N_h$. We use the Shapiro split permutation coordinates in (1); a base point has a constant array. The (fixed) elliptic Weil coefficients are transported to all branches from one reference branch.

We spell out how the older $T$ is read in (1), since the leading digit must agree across primes. The inclusion $A[p]\hookrightarrow (\mathrm{Res}_{J/K}E)[p]$ over split $J$ is the inclusion $V\otimes zR\hookrightarrow V\otimes R$ in the coefficient label. With the fixed cyclic coordinate $O/p\cong k[z]/(z^e)$ used for the actual Kummers, its generator maps to $z\epsilon(z)$ for one unit $\epsilon(z)$, independent of all $t_i$. The truncation of the full $p$-Kummer of $T$ to two slots in this label agrees with $U_2=\kappa_{z^2}(T)$ in the coherent coordinates, up to one fixed unit: in the division-sequence comparison the reduction $A[p]\to A[z^2]$ is multiplication by $p/z^2$, which in the coherent $z^e$- and $z^2$-coordinates has just the fixed unit $p/z^e$. Absorb this unit into $\epsilon$. Consequently the image of $T$ in each $V\otimes R$ begins
$$
                   z^2\epsilon(0)\, U_1(t_i)\pmod {z^3}.
                  \tag{2}
$$
This is the Kummer of the actual point included in $E(J)_p$ by functoriality. A different common generator changes the factor $\epsilon(0)$ at every place alike.

Since $U_1(t_i)\ne0$, (1) and (2) force $v_z(b)=e-2$ and
$$
                (b/z^{e-2}\bmod z)\epsilon(0)=-\rho_i
                    \qquad\text{at every }i\text{ with }a_i\ne0.    \tag{3}
$$
Thus $Z$ cannot be a $JD/D$ norm when two active ratios are distinct. As the old $\delta_J(y)$ is usual, its restriction in $\Sha(A/D)[z]$ is then nonzero. On each individual $C_i$ it is zero by the actual complete daughter. In particular, choose $2\le n\le p-1$ distinct unit ratios. Among *all* degree-$p$ fields in this same $F/K$, the fields where $\delta_J(y)$ dies are exactly the $n$ individual $C_i$. Every other graph keeps the specified old class. We have used neither a replacement of an individual field for a graph nor any converse to the necessary condition (3) when equal ratios are repeated.

There is an additional point norm on every mixed two-axis graph, with an exact $z$-cost. Write $F=C_1C_2$, choose actual norm witnesses $X_i\in E(JC_i)_p$ for $Z$, and form $B_i=N_{JC_i/J}X_i-Z=b_iT$. Then $X_1-X_2$ is a point of $A(F)_p$. For a mixed degree-$p$ field $D\subset F$ the maps from $\mathrm{Gal}(F/D)$ onto each $\mathrm{Gal}(C_i/K)$ are isomorphisms. Therefore
$$
             N_{F/D}(X_1-X_2)=(b_1-b_2)T .
$$
By (3), $b_1-b_2$ has valuation exactly $e-2$ when $\rho_1\ne\rho_2$. Dividing by its $O$-unit part is legitimate on the complete point module, and proves $z^{e-2}T\in N_{F/D}A(F)_p$ on every such graph. The statement concerns the norm of a multiple of the actual old generator; it does not assert that this is the minimum valuation of the entire norm lattice. The surviving $\delta_J(y)$ is an auxiliary usual class, and these field comparisons do not settle the base elliptic $p$-primary group.