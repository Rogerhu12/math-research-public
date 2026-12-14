# R4304 — The rank-zero twist has a canonical mixed torsor and old point coefficients cannot sustain its ambiguous part

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-rank-zero-twist-has-a-canonical-mixed-torsor-and-old-point-coefficients-cannot-sustain-its-ambiguous-part.md)。以下保留全部证明正文。

# The rank-zero twist has a canonical mixed torsor and old point coefficients cannot sustain its ambiguous part

Use an admissible pair $M,H$ for $389\mathrm a1$ from [the two actual Heegner directions](../notes/2026-12-14-exactly-two-heegner-directions-carry-point-norms-and-the-common-mixed-height-radical-is-the-original-usual-tate-module.md). Put $L=MH$, write $\epsilon_1,\epsilon_2$ for the quadratic characters and put $A_i=E^{\epsilon_i}$ and $B=E^{\epsilon_1\epsilon_2}$. Thus $B$ is a fixed elliptic curve of analytic rank zero, while the two $A_i$ have analytic rank one. All sufficiently large indicated $p$ have $\operatorname{Sel}_{p^n}(B/\mathbf Q)=0$ for every $n$. Let $J_n$ be the full square compositum of the two degree-$p^n$ cyclic layers over the respective quadratic fields. Write $G_n=\operatorname{Gal}(J_n/L)=C_N^2$ with $N=p^n$, and $F_{12,n}$ for the compositum of the two reflection fields. The two commuting reflections form $\Delta\simeq C_2^2$ with fixed field $F_{12,n}$ inside $J_n$. Write $\gamma_1,\gamma_2$ for the positive cyclic shifts and $F_{i,n}$ for the pure reflection fields.

For an exponent-$N$ original Selmer class $u$ admitting a simultaneous ordinary lift to $(\mathbf Z/N)[X,Y]/(X^2,Y^2)$ there is a **unique marked mixed torsor**
$$
                       Z_{12,n}(u)\in\Sha(B/F_{12,n})[N].               \tag{1}
$$
Uniqueness here means independence of all choices of the simultaneous cochain lift for this construction, with the two generators and reflections fixed. Every integral multiple clearing the bounded denominators of a rational common-radical lift gives such an input at every $n$. After restriction to $J_n$ and the marked twist identifications, it satisfies
$$
 \begin{aligned}
 (\gamma_1-1)Z_{12,n}(u)&=-Z_{2,n}(u),\\
 (\gamma_2-1)Z_{12,n}(u)&=-Z_{1,n}(u),\\
 (\gamma_1-1)(\gamma_2-1)Z_{12,n}(u)&=\operatorname{res}_{J_n}\bar u .
 \end{aligned}                                                          \tag{2}
$$
The $Z_{i,n}$ are the actual pure affine classes of [the pure second-height pairing](../notes/2026-12-14-the-original-pure-second-height-is-the-full-precision-cassels-tate-pairing-of-two-affine-torsors-on-the-actual-heegner-tower.md); for finite inputs they are defined by the same linear table. The bar denotes the image in the usual original primary. Both restrictions on the right of the first two equations are part of the formulas. They cannot be discarded on the basis of invariance before base change.

There is an upper bound on any **simultaneously invariant** usual $\Sha(B/J_n)[p^\infty]$ class $z$ fixed by the entire $\operatorname{Gal}(J_n/\mathbf Q)$. Its Hochschild–Serre transgression over $L$ will be denoted by $d(z)$. For $0\le b\le n$,
$$
 d(z)\in\operatorname{im}\left(
 H^2(G_n,B(J_b)\otimes\mathbf Z_p)\to H^2(G_n,B(J_n)\otimes\mathbf Z_p)
 \right)\quad\Longrightarrow\quad p^{2b}z=0 .                          \tag{3}
$$
In particular the bottom point lattice supplies no nonzero such torsor. The bound applies to (1) when both first differences in (2) vanish after restriction. A simultaneously invariant mixed torsor of order $p^a$ cannot have a transgression supported on points of a square of depth less than $a/2$.

## The mixed coefficient in the usual primary

Use the truncated character $(1+b_1(g)X)(1+b_2(g)Y)$ over $G_L$ and the indicated sign actions on $X,Y$ to extend its coefficients over $\mathbf Q$. Equivalently the two marked affine indices transform by $j\mapsto\epsilon_1(g)j+b_1(g)$ and $k\mapsto\epsilon_2(g)k+b_2(g)$. Over $L$ the characters are ordinary additive characters. The four reflections may be averaged integrally. In the ordinary Selmer cone write a lift with coefficients $a,a_1,a_2,a_{12}$. At exponent $N$, on $J_n$ the mixed coefficient is a genuine ordinary Selmer cocycle of the elliptic representation. The integral ordinary conditions agree with the point Kummer conditions there, by the good ordinary nonanomalous filtration and the fixed old-prime exclusions of the cited comparison. The mixed coefficient transforms by $\epsilon_1\epsilon_2$ under the chosen reflections. Descend its torsor image quadratically twice to obtain (1). The complete coefficient homomorphism to restriction-of-scalars coefficients for $B[N]$ has table
$$
                (j,k)\longmapsto a_{12}-j a_2-k a_1+jk a .             \tag{4}
$$
Translation or reflection of the indices verifies the formula, including both minus signs. Shapiro evaluation at $(0,0)$ gives the descended class. Taking the indicated differences of this same table proves (2).

For independence, choose two simultaneous lifts with the same bottom representative. Subtracting a lifted coboundary permits this choice and changes the mixed restriction by a coboundary. Their first-coefficient differences define elements of the actual finite ordinary groups $\operatorname{Sel}_{N}(A_i/\mathbf Q)$. Both groups are generated by genuine rational points modulo $N$, since the fixed companions have finite usual primary of order prime to the chosen $p$.

More is required here than these two rank-one assertions. Each rational generator $T_i$ is a trace of an actual completed point along the **other** tower. This is the crossed genus construction in the two-directions theorem. Its $T_1$ lifts along the $H$-tower over $L$ may be projected to the $\epsilon_1$ component for $L H_n/H_n$, identified with $A_1(H_n)$, and averaged by the remaining reflection to give a point of $A_1(F_{2,n})\otimes\mathbf Z_p$. Its trace to $\mathbf Q$ is $T_1$. The degree-two projections are integral. The same reasoning interchanges the indices.

Take such a point lift at depth $n$ and apply Shapiro to its finite Kummer class. Map the permutation coefficients for the opposite tower to its length-two character algebra, sending the cyclic generator to $1+Y$ for $A_1$, respectively $1+X$ for $A_2$. This is defined at exponent $N$ since $(1+Y)^N=1$ modulo $(N,Y^2)$ and commutes with reflection. Its constant term is the trace Kummer class. Its first coefficient on $J_n$ is an integral weighted sum of the conjugate point Kummer classes, and hence has zero torsor image. Multiply the first such lift by $X$, the other by $Y$. These are lifts of the two differences inside the mixed coefficient module with vanishing bottom, with zero mixed contribution in the usual primary on $J_n$. Subtract them. The remaining difference has zero first coefficients in cohomology. After subtracting lifted coboundaries its mixed coefficient comes from $\operatorname{Sel}_N(B/\mathbf Q)=0$. Restriction to $J_n$ is injective on classes descended to $F_{12,n}$ at the prime $p$, since the relative degree is four. This proves the stated uniqueness. A formal rank-one specialization without the two true opposite point norms would not justify this step.

The rational lifting assertion for the common radical comes from ordinary Poitou–Tate duality and the empty $\epsilon_1\epsilon_2$ degree-two slot as in the two-directions theorem. Clearing one power of $p$ in a representative and its three correction cochains gives simultaneous reductions to every finite exponent. Cochains are continuous on compact arguments and the truncated coefficients are finite-dimensional. The resulting finite torsors are compatible by restriction and multiplication by $p$ as both depths increase together.

## The exact removal of the old coefficient obstruction

At our primes the local norm on $B$ from $J_n$ to $L$ is surjective on completed points. Away from $p$ the relative extension is unramified and the fixed bad component groups over unramified extensions have prime-to-$p$ order after fixed exceptions. Good reduction uses Lang's theorem and the formal norm filtration. At $p$ the curve is ordinary and nonanomalous over the fixed split base. Split the abelian local extension into its unramified and totally ramified pieces. The residue group has prime-to-$p$ order on the latter, the ordinary formal norm is onto by [Mazur–Rubin, Appendix B](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf), and the unramified norm is onto. Local Tate duality gives injectivity of local restriction on the $p$-primary Weil–Châtelet groups. These assertions concern the local factors of the Galois extension.

The Hochschild–Serre map embeds $\Sha(B/J_n)[p^\infty]^{G_n\rtimes\Delta}$ into $H^2(G_n,B(J_n)\otimes\mathbf Z_p)^\Delta$. Indeed a class with zero transgression lifts globally over $L$. For its primary part, local restriction injectivity makes the lift everywhere locally soluble. Taking the $\Delta$-average over four produces an invariant lift and descends it to $\Sha(B/\mathbf Q)[p^\infty]=0$. Restriction identifies the finite-group cohomology of the Mordell–Weil lattice at $p$ with the indicated completed computation, since all positive-degree cohomology has finite exponent dividing $|G_n|$.

Put $A_b=B(J_b)\otimes\mathbf Z_p$. At the bottom, $G_n$ acts trivially on the torsion-free $A_0$ and
$$
 H^2(G_n,A_0)=\operatorname{Hom}(G_n,A_0\otimes\mathbf Q_p/\mathbf Z_p).
$$
This follows from the rational coefficient sequence. With the generators fixed, the two Bockstein generators of $H^2(G_n,\mathbf Z_p)$ have signs $\epsilon_1,\epsilon_2$. Thus the entire invariant piece of $H^2(G_n,A_0)$ consists of the first cyclic generator tensored with the $\epsilon_1$ point line of $A_0$, and the second with the $\epsilon_2$ line. Because the coefficient curve is $B$, these points are respectively $T_2$ and $T_1$ under identification with $E$ over $L$. They are actual norms along the first and second towers respectively. By cyclic cohomology $H^2(C_N,A)=A^{C_N}/\operatorname{Tr}A$, the first class already vanishes after mapping its coefficients into $B(LM_n)\otimes\mathbf Z_p$ on the first cyclic group. Inflation to the product is valid since the other cyclic group acts trivially on those point coefficients. The second class vanishes in exactly the same manner. This kills the full old image in $H^2(G_n,A_n)^\Delta$.

For $b>0$ the norm $A_b\to A_0$ followed by inclusion is the sum of the $p^{2b}$ group endomorphisms coming from a system of lifts of $G_b$ in $G_n$. Each acts identically on $H^2(G_n,A_b)$: for an abelian group the coefficient action by a group element induces the same map as simultaneous inner conjugation on cohomology. Consequently $p^{2b}$ times the coefficient map factors on cohomology through $H^2(G_n,A_0)$. If an invariant class has a preimage at depth $b$, average this preimage by $\Delta$ before applying the factorization. The preceding removal of the old image proves (3) by injectivity of transgression.

The three signs in (2) alone do not put a class in the invariant subgroup, and a global transgression need not have bounded-depth point coefficients. Formula (3) isolates the genuine new Mordell–Weil information that any unbounded surviving invariant class under the rank-zero twist would require.
