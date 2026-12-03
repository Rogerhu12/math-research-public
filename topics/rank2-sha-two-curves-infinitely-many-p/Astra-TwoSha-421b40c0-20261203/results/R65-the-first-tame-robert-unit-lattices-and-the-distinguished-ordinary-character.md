# The odd character lattice of the two actual first tame Robert orbits

Put $K=\mathbf Q(i)$, $F=K(\sqrt{137},\sqrt{219})$, $p=\pi\bar\pi$ an ordinary split prime outside the fixed exceptions of [the original two-variable cofactor theorem](../../Astra-2Sha-a091f83b-20261203/results/R34-the-original-two-variable-cofactor-and-one-prime-quadratic-product.md), and $H=F(E_1[\bar\pi])$. Use the completion at $\bar\pi$ for formal points. The original two functions $R_d$ lie in $K(\sqrt d)(E_1)$. Write $P$ for a generator of $E_1[\bar\pi]$. Each specified CRT system determines such a generator, and multiplying it by $c\in\mathbf F_p^\times$ only multiplies the $j$-th projection below by the unit $[c]^j$.

There is a direct product $\operatorname{Gal}(H/K)=A\times\Delta$ where $A=\operatorname{Gal}(F/K)$ is biquadratic and $\Delta=\mathbf F_p^\times$. Indeed the Gaussian primary ideal character is surjective on the latter one-prime torsion group by the class number one ray description of #16 R28. No nontrivial quadratic subfield of $F/K$ is disjoint from ramification at the odd prime divisors of $137\cdot219$, whereas this torsion field is unramified there. Write $\chi_d$ for the appropriate nontrivial character of $A$ and $[v]\in\mu_{p-1}(\mathbf Z_p)$ for the Teichmüller lift of $v$. In additive notation for the completed multiplicative group set
$$
 \mathcal E_{d,p}^{(j)}
   =\frac1{p-1}\sum_{v\in\Delta}[v]^{-j} R_d([v]P)
                  \in\big(\mathcal O_H^\times\otimes\mathbf Z_p\big)
                           ^{\chi_d,[\,]^j}.                       \tag{1}
$$
The values and the action on the arguments in (1) are the actual original ones. These eigenspaces are integral direct summands.

The global unit assertion can be checked on the curve. At each finite place use good reduction after a finite extension if necessary: $E_1$ has integral $j$ and potentially good reduction at $2$, and is already good away from $2$. Each point of the divisor of $R_d$ has exact Gaussian annihilator $d(1+i)^3$, so its additive order has both an odd and a dyadic factor. Its specialization at any residue characteristic differs from $O$ by injectivity on the prime-to-characteristic torsion. There is no vertical divisor on the smooth proper model after this extension: its fiber is irreducible, the horizontal support avoids $O$, and $R_d(O)=1$ forces the vertical multiplicity zero. At residue characteristic different from $p$, reduction of $[v]P$ has exact order $p$ whereas the marks have order prime to $p$. At $p$, each mark keeps its entire tame order and $[v]P$ reduces either to $O$ or has order $p$. Thus every evaluated scalar is a unit at every finite place. The action of $A$ on $R_d$ is exponent $\chi_d$, as in #16 R28, and $R_d(-P)=R_d(P)^{-1}$. All even projections are consequently zero.

### The distinguished tame component and global saturation over a prime-to-$p$ extension

Put $\delta_d=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$. Then
$$
 \mathcal E_{d,p}^{(1)}\in
     p^{\,1+\delta_d}\big(\mathcal O_H^\times\otimes\mathbf Z_p\big)
                             ^{\chi_d,[\,]}.                      \tag{2}
$$
At the completion at $\bar\pi$, the local Kummer class of (1) for $j=1$ is divisible by $p^{\,2+\delta_d}$. These are bounds on the literal first tame layer, whose degree over $K$ is only $4(p-1)$.

Here is the specialization which removes every wild coordinate. Take the two-variable global class $Z_d^R$ of #16 R28 in the cochain model of #16 R34. Relative to the two independent principal-unit coordinates take the substitution
$$
       X=0,\qquad 1+Y=(1+p)^{-1};
$$
$Y$ is the $\bar\pi$-coordinate via $\langle\psi_{1,\bar\pi}\rangle$. The tautological action on coefficients is inverse, so this sends the twist of the original multiplicative Kummer class from $\psi_{d,\bar\pi}^{-1}$ to the **finite** character $\omega_{d,\bar\pi}^{-1}$. The quadratic marking belongs to this last character, and $A$ acts during the descent. Since $(X,Y)$ maps into $p\mathbf Z_p$, the integral coordinate inclusion of #16 R34 into $(X,Y)^{1+\delta_d}$ gives a cocycle divisible by $p^{1+\delta_d}$ in the specialized two-term finite free complex. Dividing its degree-one representative by this power gives another cocycle, since the degree-two module is torsion-free. The divisibility thus holds in actual global cohomology. On the formal-prime local line, [#16 R44, first section](../../Astra-2Sha-a091f83b-20261203/results/R44-the-all-depth-ordinary-product-and-exact-canonical-lift-ramification.md) gives $Y^{2+\delta_d}$-divisibility for the original pure class. Specializing there at $Y=(1+p)^{-1}-1$ gives the local assertion once the first-layer representative is identified. One does not specialize an augmentation quotient to a different point.

For that identification let $P_m$ be compatible under $[\bar\pi]$ with $P_1=P$, allowing the fixed scalar that records the two CRT markings. In the original diagonal rectangle of #16 R44 the formal component of $Q_m$ is $[\pi^{-m}]P_m$. After the new twist the full principal group acts trivially on the twist, so its corestriction on multiplicative inputs is the ordinary field norm. On the primitive opposite $\pi$-coordinate the exact division-law norm is
$$
    R_d(P_m)^{\epsilon^m}\,
    R_d([\pi^{-1}]P_m)^{-\epsilon^{m+1}},\qquad \epsilon=\chi_d(p).
$$
This follows by subtracting the two consecutive kernel norms as in #16 R44. Now take the unweighted $\bar\pi$ principal norm down to level one. It consists of the $[\bar\pi^{m-1}]$ fiber, so its value is $R_d(P)^\epsilon R_d([\pi^{-1}]P)^{-1}$. The residual orbit sum uses the full Teichmüller twist $[v]^{-1}$. With $c_\pi=\pi\bmod\bar\pi$ its result is
$$
       (p-1)\big(\epsilon-[c_\pi]^{-1}\big)\mathcal E_{d,p}^{(1)}.
                                                                    \tag{3}
$$
Indeed in the second orbit change $v=c_\pi w$. The original tame quadratic signs from the unit and the twist cancel, as does $|G_d|^{-1}$ after summing the tame markings. These formulas can equally be read modulo $p^k$ on a diagonal level $m\ge k+1$ and then passed to the inverse limit. At these coefficients the inverse tautological substitution exactly cancels the principal twist at every level. The scalar in (3) is a unit because $\epsilon c_\pi\not\equiv1\bmod p$ by the nonanomaly check in #16 R34. On restriction to $H$ the remaining twist is constant. A global unit divisible by $p^k$ in multiplicative Kummer cohomology is divisible by that power in the completed unit lattice: modulo $p^k$ Kummer theory supplies a root in $H$, and all its valuations are zero. Equivalently, use the injection of the completed units into the Kummer group and the same injectivity after reduction. This proves (2). The same norm and tame calculation with the raw pure class of #16 R44 omits its unit Euler multiplier and gives the stated local divisibility.

### Nonzero in every odd eigenspace

Each odd character component in (1) is nonzero and spans its one-dimensional rationalized eigenspace. The two rows for fixed $j$ lie in distinct summands. To check nonzero at all coefficient embeddings, first use complex characters $\chi:\Delta\to\mathbf C^\times$, $\chi(-1)=-1$. In the unit square picture $P$ generates the lattice $\bar\pi^{-1}\mathbf Z[i]/\mathbf Z[i]$. Define $L_P(k)=p\langle k,P\rangle\bmod p$ for Gaussian frequencies $k$, using the real dot product and periods divided by the fixed real period of $E_1$. This is a nonzero $\mathbf F_p$-linear functional on $\mathbf Z[i]/p$: under multiplication of $k$ by $\alpha$, the point in the adjoint pairing is $[\bar\alpha]P$. Consequently $L_P(\alpha k)=(\bar\alpha\bmod\bar\pi)L_P(k)$ in the integer residue convention. In particular the functional is a nonzero scalar times the projection modulo the opposite Gaussian prime.

By [#16 R17, first section](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md) the Fourier transform of the divisor of $R_d$ is a nonzero constant times
$\sin(2\pi\langle k,\mathcal C_d\rangle)\chi_d(Nk)$,
where $\mathcal C_d$ is one of the two signs of $(-1+i)/4$. The nonzero Fourier coefficients of $\log|R_d|$ are therefore those numbers times a fixed nonzero constant divided by $Nk$. In the $\chi^{-1}$ orbit sum the additional finite Fourier transform is the ordinary Gauss sum $\tau(\chi^{-1})\chi(L_P(k))$, with the extension-by-zero convention. This holds also when $\chi$ is not faithful, since each odd character modulo the prime $p$ is nontrivial and primitive.

For odd Gaussian $k$ take its unique primary associate $k_0\equiv1\bmod(1+i)^3$. The value of the sine depends only on this dyadic residue. On the four associates $1,-1,i,-i$ its values for the displayed sign are $-1,1,1,-1$, respectively. The normalized $\chi(L_P(\cdot))$ character contributes $1,-1,\chi(-i),-\chi(-i)$ under our conjugate projection. The resulting sum is $-2+2\chi(-i)\ne0$, since $\chi(-i)^2=-1$; the other dyadic sign negates the sum. For even norm the sine is zero. Summing by ideals now gives
$$
  \sum_{v\in\Delta}\chi(v)^{-1}\log|R_d([v]P)|
     = C_{d,\chi,P}\, L_K(1,\xi),\qquad C_{d,\chi,P}\ne0,         \tag{4}
$$
where on good ideals $(k_0)$ the finite character is $\xi((k_0))=\chi_d(Nk_0)\chi(\bar k_0\bmod\bar\pi)$. Euler factors at marked primes are omitted if necessary. The character is nontrivial by its $p$-component, so Hecke's classical nonvanishing at one applies; any omitted unramified Euler factor at one is also nonzero. To justify summation at the boundary, first heat-smooth $\log|R_d|$ as in #16 R17. The disjoint evaluated points avoid all singularities. The resulting lattice characters have zero total mean over a fixed period cell by their nontrivial $p$-component and CRT, so sums in norm balls have boundary error $O_{p,d}(\sqrt x+1)$. Partial summation identifies the heat limit with (4).

Dirichlet's unit theorem identifies the rational logarithmic representation of the relative Galois group after real scalar extension with the augmentation of the regular representation: fix the embedding of $K$ into $\mathbf C$ and use the complex place of $H$ extending it in each conjugate pair. The places form a free transitive $A\times\Delta$-set. Hence each nontrivial character occurs once. The unit orbit is defined before changing coefficients; (4) for every odd complex character makes its corresponding cyclotomic rational factors injective. After extension to $\mathbf Q_p$ they thus remain nonzero on every associated odd Teichmüller eigenline. In particular if both original primary groups are infinite, the common global unit quotient by the two respective $\Delta$-orbit lattices has a direct summand of order at least $p^6$ on the **same** distinguished $[\,]$-component, with a quotient $(\mathbf Z/p^3)^2$. This follows from (2), the distinct characters of $A$, and $\delta_d\ge2$ for each such rank-two curve by $p$-parity. This concerns saturation of actual units; no comparison of its size with a class number is needed here.

### A horizontal block where the two true Kummer projections are primitive

Use $\varpi=t(P)$, $t=-x/y$, at the formal place over $\bar\pi$. Over a fixed unramified enlargement including the tame coefficients this is a uniformizer of the level-$p$ formal CM extension and $v_p(\varpi)=1/(p-1)$. The extension is tame of degree $p-1$ by the ordinary Lubin–Tate character. The invariant logarithm in the chosen differential is $z(t)=t+\cdots$. Put $z_{<p}(t)$ for its truncation through $t^{p-1}$; it is integral since the differential is integral and all integration denominators are prime to $p$ in this range. Write
$$
       b_{d,j}=[z^j]\log R_d(\exp_{E_1} z)
$$
in that fixed differential. Then, for every odd $1\le j\le p-2$,
$$
 \log_p\mathcal E_{d,p}^{(j)}
       \equiv b_{d,j}\ z_{<p}(\varpi)^j\pmod{\varpi^p}.           \tag{5}
$$
Here the logarithm means the linear extension of the local logarithm to completed units; it is not an algebraic exponentiation of $p$-adic coefficients. The coefficient $b_{d,1}$ is zero by the original rank-two central comparison in #16 R20; oddness and the fixed good model give $R_d(t)-1\in t^3\mathcal O[[t]]$. Up to degree $p-1$ the formal exponential inverse of $z(t)$ and the series for $\log R_d$ are integral. When evaluating the latter directly at any $[v]P$, terms with logarithm index $k\ge p$ have $\varpi$-valuation at least $3k-(p-1)v_p(k)\ge p$. For $k<p$ discarded Taylor degrees at least $p$ also lie in $\varpi^p$. Thus it is legitimate to work in the truncated integral power series algebra modulo $t^p$; the identity $z_{<p}([v]t)=v\,z_{<p}(t)\bmod t^p$ holds there by the characteristic-zero formal group logarithm identity. Replacing the integer $v$ by $[v]$ in the nonconstant powers at the evaluated point costs a factor $p\varpi$. Tame orthogonality now proves (5). The truncated logarithm at this point has valuation $1/(p-1)$, although its full elliptic logarithm vanishes at torsion.

For each odd $j>2$, $b_{d,j}$ is a nonzero fixed algebraic number. In fact [#16 R3, exact weight](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md) and [#17 R6, (8)–(10)](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md) identify $j b_{d,j}$ after the specified fixed tangent scaling with a nonzero factor times $L_K(\bar\psi_d^j,j)$; its Euler product is absolutely convergent and nonzero because $j-j/2>1$. Therefore for each such fixed $j$ and all sufficiently large ordinary split $p$, (5) has valuation exactly $j/(p-1)$ for **both** rows. Every local unit logarithm at this tame level has valuation at least $1/(p-1)$: remove the Teichmüller part and use $k/(p-1)-v_p(k)\ge1/(p-1)$ in the logarithm series. Thus neither of the two local Kummer projections is divisible by $p$.

In fact one may take all odd $3\le j\le c\log p/\log\log p$ simultaneously for a fixed $c>0$. Here are height details. In a fixed field $F_0$ of definition of the two functions and the algebraic differential, put $B_{d,j}=j!b_{d,j}$; this is the $(j-1)$-th invariant derivative at $O$ of $d\log R_d/\omega$. Outside finitely many places $v$ the corresponding function is integral regular in the formal neighborhood at $O$ and the vector field is integral, so every $B_{d,j}$ is integral there. At any remaining finite place take a fixed sufficiently small closed parameter disk on which both that function and the analytic coefficient of the vector field $D=a(t)\partial_t$ are bounded. Differentiation on its Tate algebra has operator norm at most the reciprocal radius since $|n|_v\le1$, hence $|B_{d,j}|_v\le C_v^{j+1}$. A single integer $M_0>0$ consequently makes $M_0^{j+1}B_{d,j}$ integral at every finite place. At each of the finitely many complex embeddings a fixed disk in the actual invariant coordinate is regular, and the ordinary Cauchy bound gives $|B_{d,j}|\le j!C^{j+1}$. The logarithm of the absolute norm of the nonzero algebraic integer $M_0^{j+1}B_{d,j}$ is at most $[F_0:\mathbf Q]j\log(j+1)+O(j+1)$. Take any $c<1/[F_0:\mathbf Q]$ and then $p$ sufficiently large. Throughout that block the norm is a nonzero integer smaller than $p$ in absolute value, so $b_{d,j}$ is a unit in every selected embedding. This proves simultaneous primitivity over the whole stated block.

### Average saturation and the two central components

Put $n=(p-1)/2$. Work modulo roots of unity, and take the saturated integral sublattice $L_d$ in $\mathcal O_H^\times/\mu(H)$ on which $A$ acts by $\chi_d$ and $-1\in\Delta$ acts by minus. Let $C_d$ be its sublattice generated by the $R_d([v]P)$; the sign on these values holds as an actual function identity. Write $a_{d,j}$ for the $\mathbf Z_p$-length of $e_j(L_d/C_d)\otimes\mathbf Z_p$, with the projector of (1), for each odd $j$ modulo $p-1$. The lattice has rank $n$ and $C_d$ has full rank by (4). Each $a_{d,j}$ is exactly the divisibility of the nonzero (1) in its saturated global unit line: the orbit on that line consists of the single generator times the units $[v]^j$. All denominator orders in the sign projectors on $A$ and $-1$ are prime to $p$. Roots of unity do not affect these lengths; in fact $H$ does not contain $\mu_p$ for large $p$, since it is unramified at $\pi$ while $\mu_p/K$ ramifies there.

One has the uniform bounds
$$
 \sum_{j\ {\rm odd}}a_{d,j}\ \le\
       n\left(\frac12+\frac{C}{\log p}\right),\qquad
 \#\{j\ {\rm odd}:\min(a_{137,j},a_{219,j})\ge3\}
       \ \le\ n\left(\frac16+\frac{C}{\log p}\right) .            \tag{6}
$$
Here and below the ranges contain one representative of each odd residue. We supply the estimates for this particular unit lattice; they use no conjectural class-number bound.

Fix one archimedean embedding extending the designated embedding of $K$ and a set $J$ of representatives of $\Delta/\{\pm1\}$. For $u\in L_d$ put $\lambda(u)=(\log|\sigma_v u|)_{v\in J}$, with $\sigma_v$ the pure torsion action. The $A$ and $-1$ signs determine the other absolute-value coordinates, and conjugating a complex embedding preserves its absolute value. Therefore $h(u)=(2n)^{-1}\sum_{v\in J}|\log|\sigma_v u||$ for these global units. All $H$ lie in the abelian closure $F^{\rm ab}$ of the one fixed field $F$. The published [Amoroso–Zannier uniform relative height theorem, Theorem 1.2](https://doi.org/10.1112/blms/bdq008), as used with this field in [#16 R24](../../Astra-2Sha-a091f83b-20261203/results/R24-uniform-kummer-independence-of-the-original-robert-values-at-division-points.md), gives $h(u)\ge c_F>0$ for each nonzero lattice vector. Thus its maximum logarithmic coordinate has absolute value at least $2c_F$. The interiors of translates of the cube $[-c_F,c_F]^n$ by $\lambda(L_d)$ are disjoint; hence $\operatorname{covol}\lambda(L_d)\ge (2c_F)^n$.

For the matching upper bound take the square Gaussian torus with its unit flat metric. The full subgroup $E_1[\bar\pi]$ is a rotated square grid with separation $1/\sqrt p$; it is $\bar\pi^{-1}\mathbf Z[i]/\mathbf Z[i]$. At every fixed marked zero or pole $T$ the distance from this grid is at least $1/(M\sqrt p)$ for one fixed $M$, since $MT=0$ and $T$ is outside the grid. The only singularities of $\log|R_d|$ are at these finitely many marked points, where it is an integer multiple of the log of the distance plus a bounded function. A disk of radius $r\le1$ around a mark contains $O(1+pr^2)$ grid points by the separation bound. For each mark, integrating the counting bound for distances below $e^{-y}$ against $2y\,dy$ up to $\log(M\sqrt p)$ gives $O(p+\log^2 p)=O(p)$ for the sum of squared positive log inverse distances. Consequently
$$
             \sum_{S\in E_1[\bar\pi]}
                           \big|\log|R_d(S)|\big|^2=O(p).
$$
All constants are independent of $p$. Each of the $n$ columns $\lambda(R_d([w]P))$, $w\in J$, is a signed permutation of the same vector; its Euclidean norm is $O(\sqrt p)$. These columns generate $\lambda(C_d)$ and are independent by (4). Hadamard's inequality gives $\operatorname{covol}\lambda(C_d)\le(C_1\sqrt p)^n$. Divide by the preceding lower bound to find $[L_d:C_d]\le(C_2\sqrt p)^n$. Decomposing its $p$-part on all the odd $\mathbf Z_p$-characters yields the first inequality of (6). Sum it for the two rows and charge six for each angle counted by the second inequality to obtain that result.

Simultaneous usual infinity puts the **designated** $j=1$ in the set on the second line of (6), by (2). The two row indices contribute to different $\chi_d$ summands of the same global unit lattice. The bound on the *number* of eligible angles, even together with the simultaneous primitive block of (5), does not exclude this particular angle. The local divisibility $2+\delta_d$ is not substituted for the global index in (6).

The first tame character $j=1$ is exactly where the fixed coefficient in (5) vanishes. Primitivity on the growing higher odd block and nonzero rationalized lattice components in (4) do not bound the $p$-saturation of that designated first character from above. In particular (2) currently provides no contradiction to simultaneous infinity across the study primes.
