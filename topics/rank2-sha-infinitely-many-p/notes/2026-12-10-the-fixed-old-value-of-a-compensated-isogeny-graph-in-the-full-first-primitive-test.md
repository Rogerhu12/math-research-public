# The fixed old value of a compensated isogeny graph in the full first primitive test

Let $p$ be an admitted inert prime for $E_{225}$, write $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and put $\Lambda=\mathcal O_K$, $d=90$. Keep the degree-$d$ line $L$ on $E_1=\mathbf C/\Lambda$ and the actual holomorphic sections $C,B$ of [the first primitive calculation](2026-12-10-the-reference-normal-basis-and-the-original-numerator-in-the-first-anticyclotomic-field.md). The complex coordinate has been divided by the fixed period. Use the unitary coefficient of a section at a specified lift, with lattice rule $S(z+\ell)=\exp(\pi i d[\ell,z])S(z)$ and $[x,y]=(\bar xy-x\bar y)/\delta$. In particular $C_x=C(x/p)$ denotes a single fiber coordinate. Use $[x]_T$ for the multiplicative Teichmüller lift from $(\Lambda/p)^\times$ to $(\Lambda/p^2)^\times$. It is different from the alternating pairing. Put
$$
 A_m=\sum_{Nx=m} C_{[x]_T},\qquad B_m=\sum_{Nx=m} B_{[x]_T}
       \quad(m\in\mathbf F_p^\times).
$$
The previous calculation identifies $A_m/B_m$ with the exact primitive values of $F=D_C/D_B$, with a fixed primitive root for each marked generator; $B_m$ is a unit above $p$. All the $A_m$ vanish together.

For any Teichmüller $\theta$ with $N\theta=-1\bmod p$, the product $A_{Nx}B_{\theta[x]_T}$ has trivial wild character: the first and second characters at the generator are inverse, including their rigid fiber multipliers. All these products lie in $K(E_1[p])$, since the rational principal units also act trivially and Galois sends the two indices by common multiplication. Their finite-place denominator is bounded by one fixed integer. Their valuations at $p$ are precisely those of $F(\zeta^{Nx}-1)$ in the convention of the preceding source, because $B_{[y]_T}$ reduces to one. At infinity multiplication by this single $B$ costs at most its fixed sup norm. The square-mean bound for the $A_m$ in [the Cayley calculation](2026-12-10-the-cayley-trace-and-the-fixed-old-theta-matrix-of-every-first-layer-norm-orbit.md) therefore also gives, for each of these products, absolute logarithmic height at most $(5/8+\eta)\log p+O_{\eta}(1)$. This follows by Galois averaging over its orbit, which sees uniform norm classes, and Jensen's inequality. This scalar uses an oriented point in each fiber of the norm; summation over those fibers gives the full graphs below.

## The complete graph expansion, with all phases

Write $e_p(v)=\exp(2\pi i v/p)$. A test section $S$ may be any section of the same line $L$, and $S_m=\sum_{Nx=m} S_{[x]_T}$. For $j\in\mathbf F_p$ set
$$
                  T_j(S)=\sum_{m\ne0}e_p(jm) A_m S_{-m}.            \tag{1}
$$
Vanishing of every $T_j(B)$ is equivalent, by Fourier inversion, to vanishing of every original primitive value. If every original primitive value is zero then every $T_j(S)$ is zero for all tests $S$.

The terms on the right side of (1) correspond to all ordered pairs $x,y\ne0$ with $Nx+Ny=0\bmod p$. For each of the $p+1$ possible ratios $\theta=y/x$ choose $a,b\in\Lambda$ with $Na+Nb=p$ and $b/a=\theta\bmod p$. Such a choice exists elementarily. The lattice $b=\theta a\bmod p$ in $\mathbf C^2$ has covolume $3p^2/4$, and the open ball of squared radius $2p$ has volume $2\pi^2p^2>16\cdot 3p^2/4$. Minkowski supplies a nonzero pair with squared norm less than $2p$. Its squared norm is a positive multiple of $p$, and both entries are units modulo $p$, since $p$ is inert. This proves the assertion without any restriction on the ray of $p$.

The graph is a maximal isotropic subspace of $E_1[p]^2$ for the product Weil pairing since $1+N\theta=0$. The actual pullback along $z\mapsto([a]z,[b]z)$ gives the single-variable holomorphic section
$$
                 H_{a,b}(z)=C(az)S(bz)\ \in H^0(E_1,L^p).
$$
This formula in the unitary frame is exact by $Na+Nb=p$ and rigidification. In particular its values on the $p$-grid in the frame $e_t^p$ are independent of the lift of $t\bmod p$. For $u=a,b$ define $l_u=(u-[u]_T)/p\bmod p$ and
$$
                 \kappa_{a,b}=\tfrac d2\bigl([l_a,[a]_T]
                                      +[l_b,[b]_T]\bigr)\bmod p.
$$
For $t\ne0$ the chosen lifts of $at,bt$ differ from $a[t]_T,b[t]_T$ by the two recorded lattice shifts. The lattice rule gives the factor $e_p(\kappa_{a,b}Nt)$ from the Teichmüller-lifted values to the product $H_{a,b}(t/p)$. Define the holomorphic theta translations for this level by
$$
  G_x h(z)=\exp(-\pi i dp[x,z])h(z+x),\qquad x\in E_1[dp],
  \qquad
  W_u=p^{-1}\sum_{t\in\Lambda/p}e_p(uNt)G_{t/p}.
$$
For general old points the chosen lift in the formula for $G_x$ matters. For $x=t/p$ the lift is immaterial since $d$ is even. We obtain the complete identity
$$
               T_j(S)=p\sum_{\theta:\,N\theta=-1}
                       (W_{jNa-\kappa_{a,b}}H_{a,b})(0).             \tag{2}
$$
Here $C(O)=0$ permits inclusion of the origins. The right side is independent of the chosen norm-$p$ representative of each graph by its derivation from the left. Both the center of the quadratic character and its displacement $\kappa_{a,b}$ in (2) use the original lifts modulo $p^2$.

Each $W_u$ is unitary on the level-$dp$ theta space with the translation-invariant Hermitian product. Indeed $G_{t/p}G_{s/p}=e_p(d[t,s]/2)G_{(t+s)/p}$. In $W_u W_u^*$ the coefficient of $G_{v/p}$ uses the sum over $s$ with linear phase $u\operatorname{Tr}(\bar v s)-d[v,s]/2$. For $v\ne0$ this is a nonzero linear form: otherwise the coefficient $u-d/(2\delta)$ would vanish in $\mathbf F_{p^2}$ although $u\in\mathbf F_p$. At $v=0$ the coefficient is one.

## The compensated graph has a fixed old value

At $jNa=\kappa_{a,b}$ the graph in (2), including its factor $p$, is exactly
$$
             \frac{2p}{d}\sum_{\beta\in E_1[d/2]}
                             C(a\beta)S(b\beta).                    \tag{3}
$$
Use arbitrary lifts of $\beta$ in $(2/d)\Lambda$ in these unitary coordinates. Changing the lift by a lattice point leaves each coefficient unchanged because the pairings extend with even numerator at this denominator. Thus (3) uses only the original old theta values and the residues of $a,b\bmod(d/2)$. In particular it has $2025$ terms independent of $p$.

Here is the operator proof. Write $\mathcal I h(z)=h(-z)$. The group law shows $W_0G_{s/p}=G_{-s/p}W_0$, by reindexing $t$. The operator $\mathcal I W_0$ commutes with the $p$-translations. Its commutant inside the endomorphisms of the level-$dp$ theta space has the old translations $G_{\gamma/d}$, $\gamma\bmod d$, as an orthogonal basis. In detail $H^0(L^p)$ has dimension $dp$ by Riemann–Roch. For all $dp$-torsion labels the theta matrices have a perfect commutator and nonidentity translations have trace zero by conjugation. Those matrices form an orthogonal basis by counting their number. The ones in the perpendicular to the $p$-torsion labels are just the old labels.

The coefficient of $G_{\gamma/d}$ in $\mathcal I W_0$ is $d^{-1}\operatorname{Tr}(G_{-\gamma/d}\mathcal I)$. Indeed in the Hilbert–Schmidt coefficient each of the $p^2$ terms has the same trace since $p$ is odd and conjugation by a half-$p$-translation absorbs $G_{t/p}$ without affecting the old factor. If $\gamma\in2\Lambda$, conjugation by an old half-translation reduces the trace to $\operatorname{Tr}\mathcal I=2$. For this last identity the symmetric line has even degree $dp$. Its rigid inversion has fiber value $+1$ at each of the four 2-torsion points by the displayed unitary law. The holomorphic Lefschetz formula gives $4/2$, with $H^1=0$ for positive degree. Equivalently the even and odd dimensions of a symmetric even-degree elliptic line in this rigidification differ by two. If $\gamma\notin2\Lambda$, some 2-torsion translation commutes with inversion and gives commutator $-1$ with $G_{-\gamma/d}$, since $p$ is odd. The trace is zero. Hence
$$
              \mathcal I W_0=\frac2d\sum_{\beta\in E_1[d/2]}G_\beta .
$$
Evaluation at zero now proves (3).

## One actual old test and a positive-density family of compensated graphs

Take Gaussian primes $a+ib$ in the ray $a=1,\ b=10\bmod90$, with $a,b\in\mathbf Z$. The ideal $(1+10i)$ is coprime to $90$. The prime ideal theorem in ray classes over $\mathbf Q(i)$ gives a positive-density set of rational norms $p=a^2+b^2$, after discarding ideals of larger residue degree and allowing the indicated choice of generator. These primes satisfy $p=5\bmod12$ and are inert in $K$. For this particular graph there exists one fixed old translate of the actual $B$ for which (3) is a nonzero constant times $p$ throughout the ray.

To see this, decompose $\beta=t_9+t_5$ in $E_1[45]$. Since $b=0\bmod 5$ and $a$ is invertible modulo $45$, the sum in (3) becomes
$$
             5\sum_{t_9\in E_1[9]}
                     (J_5 C)(a t_9)S(b t_9),\qquad
             J_5=\tfrac15\sum_{t\in E_1[5]}G^{(d)}_t ,
                                                                    \tag{4}
$$
where the translations here act on level $d$ itself. The cross phases between the $5$- and $9$-parts are one because $d/(5\cdot9)=2$. The operator $J_5$ is unitary by the same finite translation calculation, using the perfect 5-torsion commutator at level $90$. Indeed $90/5=18$ is prime to $5$. The section $J_5 C$ is nonzero and vanishes on all $E_1[5]$: every translated value in its definition there reads a 5-torsion zero of $C$, by the [complete division divisor](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). If it vanished on all $E_1[9]$ it would have at least $25+81-1=105$ distinct zeros, exceeding its degree $90$. Thus the coefficients in (4) are not all zero.

The $81$ values of a variable $S\in H^0(L)$ on $E_1[9]$ can be prescribed independently by the vanishing of $H^1(L(-E_1[9]))$ in degree nine, and $b$ is invertible modulo nine. Therefore (4) is a nonzero linear functional on that space. The orbit of $B$ under the fixed $90$-torsion theta translations spans $H^0(L)$ by the perfect finite commutator and irreducibility. At least one of these actual old translates gives a nonzero value in (4). The functional and this choice are independent of the prime. Adding a fixed multiple of the test to $B$ can also preserve a nonzero origin value and the nonzero compensated value simultaneously, if required.

Formula (2) still contains the other $p$ graphs with their own displacements $jNa-\kappa_{a,b}$. The existence of the individual nonzero summand (3) and the integrality of the oriented products do not determine their complete sum. Nonvanishing of the primitive layer, or of the derivative at the augmentation for infinitely many primes, remains to be proved.
