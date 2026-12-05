# R1169 — Fixed torsion translations, integral primitive-ray coefficients, and the two opposite ordinary tests

Fix one of the original Gaussian rows $d=137,219$, $K=\mathbf Q(i)$, and the original signed Jacobi factor $P=P_d$, with $J_d=e_d P\otimes P$, $e_d=\pm1$. Use the doubled period units $w$, $\Lambda=\mathbf Z[i]$, of the neighboring topic's [R85](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R85-the-original-signed-fourier-cells-as-a-bounded-height-opposite-division-tower.md). Write $F_U(w)=U(2\Omega w)$ and $F_P(w)=P_d(2\Omega w)$; they have indices $4$ and $D=4d$. All markings below are chosen once, independently of the study prime.

Choose a fixed positive integer $N$ with $N^2>D$. There is $t_0\in N^{-1}\Lambda/\Lambda$ with $F_P(t_0)\ne0$, since the nonzero section has only $D$ zeros with multiplicity. Let $V=N^{-2}\Lambda/\Lambda$, and $\tau=t_0/N\in V$, choosing any division point with $N\tau=t_0$ on the torus. Write
$$
 F_{U,N}(w)=F_U(Nw),\quad F_{P,N}(w)=F_P(Nw),\quad
 Q_v=W_v^{DN^2}F_{P,N},\qquad U_v=W_v^{4N^2}F_{U,N}\quad(v\in V),
$$
where $W_v^aF(w)=\exp(-\pi a\bar v w-\pi a|v|^2/2)F(w+v)$ uses the actual theta metric. Set $m_v=Q_v(0)$ and $b_{(v_1,v_2)}=U_{v_1}(0)U_{v_2}(0)$. In particular $m_\tau\ne0$.

The following statements hold outside a fixed finite set of split study primes $p=\pi\bar\pi$. Use the + marking with $\pi$ the connected prime and set $\lambda=\bar\pi$, $\rho=\pi/\bar\pi$ acting on $V$. The - marking switches these two Gaussian numbers. There is a fixed number field $F\supset K$, a fixed positive integer $c$, and a fixed finite set $\mathcal A\subset\mathcal O_F$ such that the following conclusions hold in both markings.

* The ordinary measure of $Q_\tau$ has nonzero mass on $\mathbf Z_p^\times$ at every sufficiently large split $p$. Its value at the full additive group is the fixed $m_\tau$; moreover $c\lambda\mu_{Q_\tau}(p\mathbf Z_p)$ lies in a fixed finite set of algebraic integers of $F$, independently of $p$.
* Let $R_{j,v}(u)$ denote the mixed measure $(\mu_{F_{P,N}}\boxtimes\mu_{Q_v})(B_j((u:1)))$ on the full primitive ray of unit slope $u\bmod p^j$. There are actual marked word coefficients $A_{j,v}(u)\in\mathcal A$ with $A_{0,v}=0$ such that
$$
       c e_d\lambda^{j+1}R_{j,v}(u)
              =\lambda A_{j,v}(u)-A_{j-1,\rho v}(u\bmod p^{j-1}).       \tag{1}
$$
Each $A_{j,v}(u)$ is the unmodified old signed finite sum written below. The finite set controls each individual slope before the principal tame projection.
* With $n=p^{j-1}$, $h(u)=\log\langle u\rangle/\log(1+p)\bmod n$, define
$$
             L_{j,v}=\sum_{u\in(\mathbf Z/p^j)^\times}[h(u)]_n A_{j,v}(u).
$$
If the original principal derivative vanishes in each marking, in particular under failure of finiteness of the original usual primary, then
$$
                      L_{j,v}\in n\mathcal O_F\quad(j\ge1,\ v\in V).    \tag{2}
$$
For every sufficiently deep level at a fixed $p$, one can choose two systems of integer lifts of this same logarithm for $v=\tau$ giving values $L^{(0)},L^{(1)}$ of house at most $nK_0$, with $K_0$ independent of $p,j$, and difference $n A_{j,\tau}(u_0)\ne0$ for an actual slope. Both satisfy (2) under its hypothesis. Thus at least one normalized nonzero value belongs, under that hypothesis, to a fixed finite set of algebraic integers independent of both $p$ and $j$.
* More explicitly set $\mathcal M=\sum_{a\in\mathcal A}\mathbf Z a$. For all sufficiently large $p$ subject to (2), one has $L_{j,v}\in n\mathcal M$ at every level, also after the stated changes of representatives.

## 1. Fixed algebraic phases and an ordinary Fourier estimate

The index-$a$ theta sections have multiplier $F(w+h)=\exp(\pi a\bar h w+\pi a|h|^2/2)F(w)$ for $h\in\Lambda$. All indices used for a single translated section are divisible by $4N^2$. Consequently $W_v^a$ maps its theta space to itself for $v\in V$, and changing the lift of $v$ by $h\in\Lambda$ changes no value: $W_h^a$ is the identity and the Weyl commutation phase $\exp(\pm\pi i a\Im(\bar h v))=1$. Also $(W_v^a)^{N^2}=1$, by collinearity. For every Gaussian matrix $G$ with $G^*G=sI$ there is the exact identity
$$
 W_v^{as}\big(F(G\,\cdot)\big)=(W_{Gv}^aF)(G\,\cdot).                  \tag{3}
$$
This follows by substituting in the displayed exponential, including the term in $|v|^2/2$; in two variables use the product metric.

The sections just defined are algebraic in the original Abel rigidification over a single number field. Here are details of this point, which is also needed for all finite denominators. The space of index $a$ is the analytic representation of $H^0(E',\mathcal O(a[O]))$ by the factor $\sigma_{E'}(z)^a$, $z=2\Omega w$, where the sigma has derivative one in the algebraic tangent. The $a$'s are even; the square-lattice quasi-period homomorphism is proportional to $\bar h$, giving exactly the multiplier used above. The original sections after substitution $w\mapsto Nw$ are algebraic in this representation: their quotient by $\sigma_{E'}(z)^a$ is elliptic and its Laurent jet belongs to $K$ by the original algebraic tangent expansions, so lies in $K(E')$ by finite-dimensional Riemann–Roch descent. For $v\in V$, translation by the corresponding algebraic torsion point preserves the bundle class as $av=0$. Over $\overline K$ take an algebraic bundle isomorphism covering this translation. Its $N^2$-th power is a scalar because the underlying translation is identity and $E'$ is proper connected. Scaling by an algebraic root makes this power one. The analytic $W_v^a$ covers the same translation and likewise has $N^2$-th power one. Their scalar ratio is therefore an algebraic root of unity. This proves algebraicity in the fixed rigidification, without assuming a transcendental metric factor is algebraic on its own. Take $F/\mathbf Q$ finite normal containing all these finitely many sections, torsion marks, and their conjugates, as well as $K$. In the algebraic tangent each fixed section has an integral ordinary germ outside finitely many places: its algebraic Weierstrass-basis coefficients have only finitely many denominators, $\sigma_{E'}$ is integral ordinary by the CM symmetry as in [R43](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R43-supplement-the-original-integral-sigma-measures-and-signed-moments.md), and its zero of order $a$ cancels the allowed pole at $O$. Every fixed nonzero section has a unit first nonzero coefficient after finitely many more exclusions.

We record explicitly the Fourier bound for these fixed sections. For any one of them, say $G$ of index $a$, in the original ordinary multiplicative frame its cells $m^G_{b,j}$ satisfy, for a fixed common integer $C>0$,
$$
 C\lambda^j m^G_{b,j}\in\mathcal O_{F(E'[\bar\pi^j])},\qquad
 \sigma m^G_{b,j}=m^G_{v b,j}\ (\sigma|_F=1),\qquad
 |\iota(m^G_{b,j})|\le C_G p^{-j/2}                                \tag{4}
$$
at every complex embedding, with $v$ the action on the opposite division group. To justify extension of the [R85 integral-cell proof](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R85-the-original-signed-fourier-cells-as-a-bounded-height-opposite-division-tower.md) and its [complex house proof](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R85-supplement-a-uniform-house-bound-for-every-original-signed-cell.md), note first that $G(\beta z)/G(z)^{N\beta}$ is an algebraic elliptic function over $F$ for every $\beta\in\mathbf Z[i]$, by multiplier cancellation and tangent descent. At nonzero connected torsion the integral formal germ is nonzero since it starts with a unit times a power of the parameter. The four fixing multipliers $1\pm\pi^j,1\pm i\pi^j$ from R85 have coprime exponents $N\beta-1$, giving field descent and covariance of the exact smooth values by their Bézout product. At zero one uses $G(0)\in F$. For a uniform global denominator one can use $U^{a/4}$ as a reference with nonzero value one at $O$: the quotient $G/U^{a/4}$ is rational with fixed divisor. The vertical-divisor calculation of R85 for $U_{\rm ar}$ on a fixed good-reduction extension and the divisor of this fixed quotient give a lower bound independent of the varying division point, zero outside a fixed finite set. Equivalently the exact valuation is its intersection with the closure of the zero divisor of $G$ plus a fixed vertical constant. These arguments apply also to every fixed Galois conjugate of the sections. The finite Fourier inversion and the Weil pairing now give the stated opposite-field action. Its global denominator initially divides $C p^j$; the integral bounded measure at each embedding above the connected prime $\pi$, applied also to the conjugate fixed section and with the compatible generator reindexed by a unit, removes $\pi^j$.

For the archimedean estimate, the fixing multiplication formula gives the arithmetic value at a point represented by $v=1/\pi^j$ as $\xi(W_v^a G)(0)$. Its modulus is the theta norm by the periodic multiplier computation with $1+p^j$. Integer multiplication gives the phase $\xi^{b^2}$ at $bv$; comparison through a full period gives $\xi^{p^j}=1$. When $G(0)\ne0$, equality at $p^j v$ itself gives $\xi^{p^{2j}}=1$; when $G(0)=0$ use the comparisons at $b=1,2$ and $b+p^j$ as in R85. In either case the nonzero values off the origin suffice. With $\pi^j=A+iB$, the identity at $1+\pi^j$ gives $\xi=e_{p^j}(c')$, $4c'\equiv aB/A\bmod p^j$, as in the house proof. All hypotheses of its finite Weyl isometry now hold for this $G$: the index is divisible by four, prime to the large $p$, and the input is an index-$a$ holomorphic theta section. Orthogonality of the $p^j$ translates on the common lattice and the disk mean-value bound there yield (4), including frequency zero. The argument applies to the finite family of conjugate sections with one constant. A fixed unit change in the chosen primitive generator only reindexes the frequencies.

In particular $m^G_{0,1}=\mu_G(p\mathbf Z_p)$ is fixed by every automorphism over $F$, by the zero index in (4), so belongs to $F$. The algebraic integers $C\lambda m^G_{0,1}\in\mathcal O_F$ have uniformly bounded house. They belong to a single finite set by discreteness of the integer lattice at all archimedean places. This proves the assertion about $Q_\tau$, since $\mu_{Q_\tau}(\mathbf Z_p^\times)=m_\tau-m^{Q_\tau}_{0,1}$, and at our fixed complex embedding $m_\tau\ne0$ while the second term tends to zero.

## 2. Exact primitive rays with a fixed torsion mark

Put $\nu_v=\mu_{U_{v_1}}\boxtimes\mu_{U_{v_2}}$ for $v=(v_1,v_2)\in V^2$; let $C_{v,j}(b)=\nu_v(B_j(b))$ for complete primitive rays. Equation (4) shows each $C_{v,j}(b)$ belongs to the fixed field $F$: simultaneous Galois multiplication by the one opposite unit on both coordinates preserves the full ray. Moreover $C^2\lambda^{2j}C_{v,j}(b)$ is integral. Finitely many marks work in this same field.

Use the actual analytic Hecke eigenidentity [R42 (1)](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R42-one-integral-theta-vector-for-both-original-ordinary-periods.md), with matrix $g_\alpha$ and sign $\epsilon_\alpha$ on the primary norm-$p$ Hamilton letters. Rescale by $N$, then apply (3) with mark $s\in V^2$ and total index $4N^2p$. The resulting measure identity is
$$
 \sum_\alpha\epsilon_\alpha(g_\alpha^t)_*\nu_{g_\alpha s}
       =\pi[\pi]_*\nu_{\pi s}+\lambda[\lambda]_*\nu_{\lambda s}.
$$
The transpose appears in the pushforward on measure coordinates. The ordinary isomorphism transports each Gaussian multiplier to the $p$-adic integer given by the chosen embedding; this is the pushforward calculation of R43. For target mark $v$, take $s=\lambda^{-1}v$ in $V^2$. The $\pi$ term misses primitive vectors and unit scalar multiplication on the other branch preserves every complete ray. The unique letter $\alpha$ with the given image line gives, for $j\ge2$,
$$
       \lambda C_{v,j}(b)=\epsilon_\alpha C_{v',j-1}(b'),\qquad
                   v'=g_\alpha\lambda^{-1}v .
$$
The inverse ray $b'$ is given by the actual matrix $g_\alpha^t$ in Smith bases as in [R43, (2)–(3)](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R43-supplement-the-full-original-toric-measure-is-the-jacobi-autocorrelation.md).

For $j=1$ the inverse ray is all primitive vectors except the kernel line $b^*$ of the letter. Write $M_v=\nu_v(\mathbf Z_p^2\setminus p\mathbf Z_p^2)$; (4) gives $M_v=b_v+O(1/p)$ at all archimedean places, uniformly on the finite set, since the removed product consists of the two zero-frequency cells at depth one. Then
$$
 \lambda C_{v,1}(b)=\epsilon_\alpha(M_{v'}-C_{v',1}(b^*)).
$$
The maximum $H$ of the absolute values of these finitely many ray masses over slopes and marks at any embedding is at most $(\max_v|M_v|+H)/\sqrt p$, hence $H=O(p^{-1/2})$ uniformly. The adjugate $g_{\bar\alpha}=\operatorname{adj}g_\alpha$ is the next unique letter for $b^*$, with the same sign; its kernel line is $b$. After these two steps the mark is $v''=\rho v$. Thus
$$
 \lambda^2 C_{v,1}(b)
   =\lambda\epsilon_\alpha M_{v'}-M_{\rho v}+C_{\rho v,1}(b)
   =\lambda\epsilon_\alpha b_{v'}-b_{\rho v}+O(p^{-1/2}).
$$
The difference in the last equality has a fixed denominator by (4) and the fixed alphabet of $b_v$, and has the indicated bound at every embedding. It is zero for all sufficiently large $p$, by the product formula. This proves an exact first-layer formula without a moving denominator $\lambda^{2k}-1$.

Define $D_{0,v}=b_v$ and recursively
$D_{j,v}(b)=\epsilon_\alpha D_{j-1,g_\alpha\lambda^{-1}v}(b')$ with the empty ray at depth zero. Every $D$ is one signed $b_{v'}$. The recursion and depth-one identity imply
$$
       \lambda^{j+1} C_{v,j}(b)
           =\lambda D_{j,v}(b)-D_{j-1,\rho v}(\operatorname{parent} b).
$$
Indeed deleting the first letter commutes with deleting the last on a nonbacktracking word. At $j=2$ the parent of the residual depth-one ray is empty. The scalar $\rho$ commutes with every Gaussian matrix on the marking.

Finally apply the marked original identity $e_d P\otimes P=\sum_y \xi_y F_U\otimes F_U(g_y^t\,\cdot)$ in the notation of [R43](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md), with $N$ rescaling and with the translation $(0,v)$. Equation (3) gives exactly
$$
 e_d\, \mu_{F_{P,N}}\boxtimes\mu_{Q_v}
     =\sum_y\xi_y (g_y)_*\nu_{g_y^t(0,v)},\qquad \xi_y=v_d(y)W_d(y).
$$
Here $\det g_y=d$, a unit at $p$, so $g_y^{-1}$ maps any primitive ray to a single primitive ray and commutes with reduction to its parent. Define
$$
 A_{j,v}(u)
     =c\sum_y \xi_y D_{j,g_y^t(0,v)}
                         \big(g_y^{-1}(u:1)\big).
$$
Choose the one fixed integer $c$ sufficiently divisible to make this finite old alphabet integral, and to satisfy the earlier denominator statements. Then $A_{0,v}=c e_d F_{P,N}(0)Q_v(0)=0$. The preceding identities prove (1). In particular the actual depth-$j$ opposite torsion points no longer occur in the coefficients of the unstabilized words.

## 3. Simultaneous divisibility on the two markings

The measure of $F_{P,N}$ is the pushforward under multiplication by $N$ of the original measure of $P$. On the units its mass is zero. Its principal logarithmic derivative is the same as $M'_{d,p}(0)$, since $h(Nu)=h(u)+h(N)$ and the added constant multiplies zero mass. For the full ratio of unit coordinates $x/y$ in the two-dimensional mixed measure, the logarithm derivative is consequently
$$
                M'_{d,p}(0)\,\mu_{Q_v}(\mathbf Z_p^\times).
$$
This is the ordinary integral of $h(x)-h(y)$; the second summand multiplies the zero first mass. In particular the total of all $R_{j,v}(u)$ over $u$ is zero. Summing (1) first at $j=1$ and then upwards proves $\sum_u A_{j,v}(u)=0$ for all $j,v$, since every parent unit slope has $p$ lifts for $j\ge2$.

When the original derivative vanishes, the weighted sum of $R_{j,v}(u)$ with integer weights $[h(u)]_n$ is divisible by $p^{j-1}$ at the defining embedding: these weights approximate the bounded integral $p$-adic logarithm modulo that power. This applies at every embedding of the fixed field $F$ above $\pi$. To check this last assertion explicitly, apply the embedding to the algebraic torsion-point Fourier expression for the mixed ray. Its effect above the connected prime on $F_{P,N}$ is trivial on the original rational coefficients, followed by a common unit reindexing of the unit cells from the choice of generators. It sends $Q_v$ to its integral conjugate section and reindexes by the same unit. The ray and its ratio are unchanged by simultaneous scalar multiplication. The first measure's zero mass also makes its zero derivative invariant under this reindexing. At the opposite marking, the original model and the power series $P_d$ have rational coefficients and the two CM embeddings interchange $\pi,\bar\pi$. The ordinary formal group and its multiplicative isomorphism can be chosen the same on this rational model; changing it by a unit again leaves derivative vanishing invariant. Thus under the original whole-primary failure this argument holds in both markings, as it does if the two derivative vanishings are assumed explicitly.

For $j\ge2$, summing the log weights on the $p$ lifts of a parent of label $t$ gives $p[t]_{n/p}+(n/p)p(p-1)/2$. The last term vanishes when summed against the parent alphabet by zero augmentation. From (1) we obtain
$$
       L_{j,v}\equiv\pi L_{j-1,\rho v}\pmod{\pi^{j-1}\mathcal O_F}
$$
at the + marking. Here and in the statement divisibility by $\pi^L$ means at all primes above that Gaussian prime; the other finite integrality of $L$ is already established. Since $L_{1,v}=0$, induction gives $\pi^{j-1}\mid L_{j,v}$, simultaneously for every mark. The same proof in the minus marking gives $\bar\pi^{j-1}\mid L_{j,v}^{-}$.

It remains essential that these divisibilities control the same algebraic word. Put $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. For every actual quaternion matrix one has $\bar g=J^{-1}gJ$, also after transposition. Thus the reductions of the same $g_\alpha^t$ and $g_y$ at the two Gaussian embeddings are identified by $b\mapsto J^{-1}b$, at every power of $p$. For a word of given length $j$ this identification preserves the unique sequence of original letters, their signs, and the inverse ray after each letter. The old weight $\xi_y$ is unchanged: the index $y$ and its matrix are the very same on the two sides. At the endpoint the complex torsion mark is $\lambda^{-j}$ times the same product of Gaussian matrices applied to $g_y^t(0,v)$. The unit $\lambda$ in the minus marking is $\pi$; its initial mark $\rho^j v$ restores exactly the same endpoint. Since $J^{-1}(u:1)=(-u^{-1}:1)$, this proves, in the fixed field $F$ without applying complex conjugation to any value,
$$
                   A_{j,v}^+(u)=A_{j,\rho^j v}^-(-u^{-1}).
$$
As $h(-u^{-1})=-h(u)\bmod n$, the two weighted sums are negatives modulo $n\mathcal O_F$. Hence $L_{j,v}^+$ is divisible also by $\bar\pi^{j-1}$. Their product is $p^{j-1}=n$, proving (2). This argument uses both markings on the same rational curve, including the unchanged family of original word labels.

## 4. A nonzero pair of uniformly bounded normalized representatives

For $v=\tau$, both bounded measures on the principal units in the ratio product are nonzero: the first is the original signed series of [R43's full-measure comparison](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R43-supplement-the-full-original-toric-measure-is-the-jacobi-autocorrelation.md), up to the harmless $N$-translation, with $\mu=0$; the other has nonzero augmentation by part 1. Each is therefore nonzero at every sufficiently deep primitive character for a fixed $p$. Indeed divide out its smallest coefficient valuation and take the first unit index $k$; when $k\,v_p(\zeta-1)$ is smaller than the least positive valuation of the coefficient field, that term is the unique term of least valuation. The coefficient field here is an unramified extension completed with discrete valuation, after omission of the finitely many primes ramified in $F$. The complete mixed slope measure projected to the principal units consequently has nonzero primitive spectrum at sufficiently deep levels. In (1) its term inflated from the parent vanishes on such a character, so some slope $u_0$ has $A_{j,\tau}(u_0)\ne0$.

Every unit slope is uniquely $\delta(1+p)^t,\ \delta\in\Delta,\ t\in\mathbf Z/n$. On each tame coset, $[t-a]_n+a$ is a system of integer lifts of the same logarithm for every integer cut $a$. Changing just one tame coset's cut from $a$ to $a+1$ increases the weight by $n$ precisely on its slope of label $a\bmod n$. Choose that coset and $a$ to pick $u_0$. The resulting two genuine weighted sums differ by $n A_{j,\tau}(u_0)$. For each $E\in\mathcal A$ gather the weights of the first sum on slopes with that letter and write their total as $n k_E+r_E$, $|r_E|\le n/2$. Subtract the same $n\sum_E k_E E$ from both sums; this can be implemented by changing one actual logarithm representative by $-n k_E$ on an occurrence of each nonempty letter. Both systems still represent the same prescribed logarithm at every slope. Their exact difference is unchanged, and their houses are bounded by
$$
    nK_0,\qquad K_0=\tfrac12\sum_{E\in\mathcal A}\operatorname{house}(E)
                              +\max_{E\in\mathcal A}\operatorname{house}(E).
$$
This finite constant and $F$ are independent of the study prime and depth. True divisibility (2) persists for both. Under (2) their normalizations by $n$ are therefore in the fixed finite set $\{x\in\mathcal O_F:\operatorname{house}(x)\le K_0\}$, and their difference is the nonzero original letter $A_{j,\tau}(u_0)$. Finally $(\mathbf Q\mathcal M\cap\mathcal O_F)/\mathcal M$ is finite with fixed exponent. For $p$ prime to it, $L/n\in\mathcal O_F$ and $L\in\mathcal M$ imply $L/n\in\mathcal M$. This proves the last claim. No further divisibility by $p$ of a nonzero member of the fixed finite set has been established.

## Exact calibration on the finite set of torsion marks

The depth-one formula also determines the previously bounded zero-frequency mass without division points. Substitute $\lambda^2 C_{v,1}(b)=\lambda\epsilon_\alpha b_{v'}-b_{\rho v}$ and its adjugate instance back into the original one-letter identity $\lambda C_{v,1}(b)=\epsilon_\alpha(M_{v'}-C_{v',1}(b^*))$. This gives $M_{v'}=b_{v'}-\lambda^{-2}b_{\rho v'}$ for every $v'$, since $v\mapsto g_\alpha\lambda^{-1}v$ permutes $V^2$ even for fixed $\alpha$, $p\nmid N$. Thus
$$
 \mu_{U_a}(p\mathbf Z_p)\,\mu_{U_b}(p\mathbf Z_p)
       =\lambda^{-2}U_{\rho a}(0)U_{\rho b}(0)\qquad(a,b\in V).
$$
For $a=b=0$ the sign could be fixed by the original $U$ mass $\lambda^{-1}$ in R43; this applies to $U_0=F_{U,N}$ as $N$ is a unit. In particular the individual formula is $\mu_{U_a}(p\mathbf Z_p)=\lambda^{-1}U_{\rho a}(0)$. Apply the doubly translated version of the old $J_d=e_d P_d\otimes P_d$ identity to $p\mathbf Z_p^2$. Each $g_y$ is invertible there, so the marked measure identity and the last display yield
$$
          \lambda^2\mu_{Q_a}(p\mathbf Z_p)\,\mu_{Q_b}(p\mathbf Z_p)
                  =m_{\rho a}m_{\rho b}.
$$
Since at least one $m_a$ is nonzero and $\rho$ is a permutation, a single $\epsilon=\pm1$ gives
$$
        \mu_{Q_a}(\mathbf Z_p^\times)=m_a-\epsilon\lambda^{-1}m_{\rho a}
                                                      \quad(a\in V).
$$
For the opposite marking the same sign occurs. Complex conjugation sends the individual algebraic translated section $Q_a$ to $Q_{\bar a}$ (the original $F_{P,N}$ is real and its chosen magnetic operator obeys this identity). Under the conjugate Gaussian embedding the zero-frequency Fourier sum uses the conjugate connected line and all its points. Its value is consequently the complex conjugate of the original zero-frequency sum, by the R85 Bézout descent of each smooth specialization. Conjugating the displayed identity thus gives the corresponding one with $\lambda$, $\rho$, the mark and $m_a$ all conjugated. Uniqueness of the common sign proves its equality for the two markings.

Put $(R\mathbf m)_a=m_{\rho a}$. The exact logarithmic integral and the inflation computation from section 3 now give, without assuming any derivative zero,
$$
 L_{j,v}=\pi L_{j-1,\rho v}
    +c e_d\,\lambda^j(m_v-\epsilon\lambda^{-1}m_{\rho v})M'_{d,p}(0)
                           \pmod{\pi^{j-1}} .
$$
Ordinary congruences here are taken at the original embedding with the same rational formal model; in the marked family this is valid after simultaneously conjugating all of its data over $K$. Iterating from $L_{1,v}=0$ gives
$$
 \lambda^{-j}L_{j,v}\equiv c e_d
 \big[(I-\epsilon\lambda^{-1}R)(I-\rho R)^{-1}\mathbf m\big]_v
                     M'_{d,p}(0)\pmod{\pi^{j-1}} .
$$
Indeed $\rho=\pi/\lambda$ has valuation one there, so the terms omitted from the infinite geometric series begin in valuation $j-1$. The matrix inverse itself is defined over $K$, since $R$ has finite order and the quotient of the two distinct Gaussian prime generators is not a root of unity.

On any fixed ray where $\rho$ acts trivially on $V$, this becomes particularly explicit. Endow $F\otimes\mathbf Q_p$ with its product of local embeddings. The scalar $M'_{d,p}(0)$ is a rational $p$-adic number: Frobenius acts on each finite signed cell by multiplicative reindexing by the étale-unit character, and since the full unit mass is zero it fixes the limiting principal logarithmic derivative. The coefficients of these finite approximants are unramified at the connected prime, so Frobenius fixes precisely $\mathbf Q_p$. Equivalently this follows by applying the same Galois reindexing to R85's formula (3) at all depths. The two Gaussian markings give the same rational $p$-adic scalar, because the original rational curve and $P_d$ define the same ordinary formal germ in the two embeddings and any change of multiplicative frame is a common unit reindexing, which leaves this derivative unchanged. Use the exact opposite-word identity in section 3 and $h(-u^{-1})=-h(u)\bmod n$. At the two factors $(\pi),(\lambda)$ the two resulting congruences combine to
$$
 (\lambda-\pi)L_{j,v}^+
  \equiv c e_d m_v\big[\lambda^{j+1}+\pi^{j+1}
                       -\epsilon(\lambda^j+\pi^j)\big]\,M'_{d,p}(0)
                   \pmod{p^{j-1}(\mathcal O_F\otimes\mathbf Z_p)} .
$$
At the connected factor the terms containing $\pi^j$ disappear, and at the opposite factor the terms containing $\lambda^j$ disappear; both denominators $\lambda-\pi$ are units there. The parenthesis is an ordinary rational integer given by the two Frobenius roots. This last formula identifies the fixed calibration $m_v$ and its exact Frobenius multiplier. The remaining $p$-adic derivative varies with the study prime.
