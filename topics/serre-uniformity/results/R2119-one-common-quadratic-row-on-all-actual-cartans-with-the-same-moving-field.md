# A common finite-inertia exponent and one common sign row at all original Cartan levels

**Proved.** Use [the effective same-class theorem](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md) and the [same-class angular grouping theorem](R2119-archimedean-grouping-of-same-class-primes-at-all-actual-depths.md). Fix a non-CM $E/\mathbf Q$, an actual rotation field $K$, and any nonempty finite set $S$ of its actual exceptional primes $p>37$ with that field. Use the enhanced depths $k_p$ of R2118, its $h_p$, and put $D=|\operatorname{disc}K|$. Write

$$
 G=\gcd(12,\{p+1:p\in S\}),\qquad P_S=\prod_{p\in S}p^{k_p}.

$$
Thus $G$ is even. There is a possibly smaller exponent $e=e(E,K)$ defined without $S$. At each finite place $v$ of $K$ where $E$ is potentially good, take all orders of the geometric automorphisms arising from the actual inertia $I_{K_v}$ in the prime-to-residue-characteristic good-reduction representation. At each potentially multiplicative place take the order $1$ or $2$ of its potentially multiplicative quadratic character on $I_{K_v}$. Let $e$ be the lcm of these orders, with the empty lcm one. Only finitely many places contribute. In particular this definition uses the restriction to $K_v$, including at places ramified over $\mathbf Q$.

Then $e\mid G$. Set

$$
                       b=e/\gcd(e,2).

$$
For $h(K)>1$ and every fixed $\epsilon>0$,

$$
 P_S\ll_\epsilon D^{3b/2+\epsilon}
      \ll_\epsilon D^{3G/4+\epsilon}.                                    \tag{1}

$$
The constants are effective and uniform in the curve, field and subset. When $b=1$, the angular proof gives $P_S\ll D^{3/2}\log^{9}(2D)$ without an epsilon. In particular the full enhanced exponent is at most $9+\epsilon$. It is at most $9/2+\epsilon$ if $G\mid6$, at most $3+\epsilon$ if $G\mid4$, and at most $3/2+\epsilon$ if $G=2$. An actual $p\equiv1\bmod12$ in $S$, or primes in both residue classes $5,7\bmod12$, forces $G=2$. The estimates apply to the whole product in $S$ in these cases. For integral $j$, or if every pole order is divisible by $(\prod_{p\in S}p^{h_p})^2$, $k_p=2h_p$ in this set, giving the square roots of the displayed bounds for the product of the actual Cartan depths.

## The finite inertia in and away from the residual characteristic

Use local reciprocity sending uniformizers to arithmetic Frobenius. Write $a_p$ for the actual character on $G_K$ modulo $p^{k_p}$ from R2118 §4. At the unique $v\mid p$, $K_v/\mathbf Q_p$ is unramified quadratic. Fix the embedding $\iota_p$ giving the principal-ideal formula $a_p^{12}((\gamma))=\iota_p(\gamma)^{12}$. On local units the Lubin–Tate character $\lambda_{\rm LT}$ in this orientation sends $\operatorname{rec}_v(x)$ to $\iota_p(x)^{-1}$. R2118 gives $a_p^{12}=\lambda_{\rm LT}^{12}$ on inertia at $v$, and $a_p^{12}=1$ on inertia elsewhere. For the proof set

$$
 u_{p,v}=
 \begin{cases}
 a_p|_{I_v},&v\nmid p,\\
 (a_p/\lambda_{\rm LT})|_{I_v},&v\mid p.
 \end{cases}

$$
All its values are twelfth roots of unity at enhanced depth, determined by reduction modulo $p$. At $v\nmid p$ their norms are one by the determinant on inertia. At $v\mid p$ the norm is also one because both $a_p$ and the Lubin–Tate character have cyclotomic norm. For the order claim it already suffices to use this last equality modulo $p$.

At a place of residue characteristic $l\ne p$ where $E$ has potentially multiplicative reduction, the two Tate inertia eigenvalues are the same quadratic sign. Thus $u_{p,v}(\sigma)$ has the order of that sign, also at enhanced depth. At a potentially good place, inertia acts by automorphisms fixing the origin on the geometric special elliptic curve after good reduction. Its action on each prime-to-$l$ Tate module is the action of this same automorphism by good reduction. Such an automorphism has determinant one and integer trace in $\{2,1,0,-1,-2\}$, including at $l=2,3$. Its eigenvalues have absolute value one and orders in $\{1,2,3,4,6\}$; their common order is the order of the automorphism, by faithfulness of the Tate module action in characteristic zero coefficients. Its two eigenvalues are inverses. Reduction modulo $p>37$ preserves their order. Therefore the order of $u_{p,v}(\sigma)$ is precisely the geometric order in the definition of $e$.

This must also be checked when $l=p$; in particular, the check cannot rely on another member of $S$. The own-prime input in R2118 gives potentially good supersingular reduction and the distinct fundamental-character constituents after taking twelfth powers on inertia. Write a minimal integral short model $y^2=x^3+A x+B$ over $\mathbf Q_p$, with $n=v_p(\Delta_{\min})$, and take $b_0=p^{n/12}$. The change $x=b_0^2x',y=b_0^3 y'$ gives good reduction over a tame extension: integrality of $j$ gives $3v_p(c_4)\ge n$, the discriminant identity gives $2v_p(c_6)\ge n$, and the new discriminant is a unit. Every nonzero $p$-torsion point reduces to the origin of the supersingular good model. Its parameter $t'=-x'/y'$ has the same valuation for all these points. Otherwise a strict nontrivial level of the good formal-group filtration on $E[p]$ would give an inertia-stable $\mathbf F_p$-line. This filtration is stable already over the original field, since $t' = b_0(-x/y)$ and $\sigma(b_0)/b_0$ is a unit. Irreducibility follows from R2118: the inertia image of $\omega_2^{12}$ has size $(p^2-1)/12>p-1$, where $\omega_2$ is a fundamental tame character of niveau two. A triangular inertia representation with a stable $\mathbf F_p$-line cannot have such an eigencharacter. Weierstrass preparation for $[p](T)/T$ gives a distinguished polynomial of degree $p^2-1$ and constant coefficient $p$ times a unit, by height two on the good model. The common valuation is $1/(p^2-1)$, with $v_p(p)=1$.

Choose $\varpi=p^{1/(p^2-1)}$ and compatibly $b_0=\varpi^{n(p^2-1)/12}$. Reduction of $t'/\varpi$, sending the origin to zero, injects $E[p]$ $\mathbf F_p$-linearly into $\overline{\mathbf F}_p$ by the leading term of the integral good formal group law and the absence of a deeper nonzero point. On inertia $t=-x/y$ is defined over the original field, and $t'/\varpi=t/(\varpi/b_0)$. With $\omega_2(\sigma)=\overline{\sigma(\varpi)/\varpi}$, the two eigencharacters are

$$
 \omega_2^{1-n(p^2-1)/12}
 \quad\text{and its $p$-power conjugate}.

$$
Their twelfth powers distinguish the orientations because $p+1>12$. In the orientation selected by R2118, dividing by the corresponding Lubin–Tate character therefore gives modulo $p$ the root $\xi^{-1}$ or its $p$-power conjugate, where $\xi=\overline{\sigma(b_0)/b_0}$. Choosing the other common identification of the residual quadratic fields merely conjugates both sides. On the other hand the prime-to-$p$ geometric inertia on the good model acts, up to inverse convention, by $(x',y')\mapsto(\xi^2 x',\xi^3 y')$. Its order equals the order of $\xi$: the two weights are relatively prime. This proves the required equality of the order of $u_{p,v}(\sigma)$ with the geometric order. Restriction to $I_{K_v}$ makes no change here since $K_v/\mathbf Q_p$ is unramified. The argument covers the case of just one actual prime.

At each $v,\sigma$, the order just identified divides $12$ and $p+1$ for every $p\in S$, by the norm-one condition. Consequently $e\mid G$. If $e$ is even, $u_{p,v}^{e/2}$ takes values in $\{\pm1\}$ and is independent of the actual $p$. Indeed an element of order dividing $e$ has $e/2$-power $-1$ exactly if its order does not divide $e/2$; this depends only on the geometric order just proved. Denote the resulting common local character on units by $s_v$. For the specific sixth-power sign, independently of any refinement by $e$, the same reasoning gives nontrivial tame quadratic inertia at own $p$ exactly when $n$ is odd, since $\xi^6$ is that character when $n$ is odd and is trivial otherwise.

## Principal ratios of the same marked Frobenius lifts

Take a family of oriented split prime ideals $\mathfrak q_i$ in one ordinary class as in the angular theorem, after handling any true poles there. At each of its fixed good-reduction Frobenius lifts choose an element of $K_{\mathfrak q_i}^\times$ of valuation one whose reciprocity image is the local abelianization of the lift. Such an element exists since local units map onto the inertia part in the abelianization. Regard it as an idele $x_i$ with components $1$ away from $\mathfrak q_i$; all choices are made once for $E$. The auxiliary split primes differ from each of the actual $p$. Write $c_{p,i}=a_p(x_i)$ and $\mathfrak b\mathfrak q_i=(\gamma_i)$ as in the angular theorem.

For $i,j$, set $\gamma=\gamma_i/\gamma_j$ and $w=x_i/(x_j\gamma)$. All finite components of $w$ are units because $(\gamma)=\mathfrak q_i/\mathfrak q_j$. At the unique $v\mid p$, $w_v=\gamma^{-1}$. Global reciprocity kills the principal idele $\gamma$; the complex infinite place makes no contribution. For any positive integer $d$, separating the Lubin–Tate character at $v\mid p$ therefore gives

$$
 \left(\frac{c_{p,i}/c_{p,j}}{\iota_p(\gamma_i/\gamma_j)}\right)^d
       =\prod_{v\ {\rm finite}} u_{p,v}(\operatorname{rec}_v(w_v))^d
                       \pmod {p^{k_p}}.                                  \tag{2}

$$
In particular the left side is one for $d=e$. If $e$ is even, for $d=e/2$ it is the fixed sign $\prod_v s_v(w_v)$, independent of $p$. The products are finite. This uses the same Frobenius lifts at every $p$, including lifts at additive primes. Any ordinary-class-group ambiguity disappears on the principal ratio. No common characteristic-zero character on all nonprincipal ideals is needed.

Use the exact colors $(c_{p,i}/c_{p,0})/\iota_p(\gamma_i/\gamma_0)$, fixing a common base index. They lie in $\mu_e$ by (2). When $e$ is even, retain the larger part of the partition by their common $e/2$-power sign. This retains at least half the indices, and every $p$ then has at most $b=e/2$ colors. When $e$ is odd, use all the indices and the bound $b=e$. In either case two equal full colors ensure $p^{k_p}\mid F_{ij}$ for the fixed nonzero integer of the angular theorem, including at repeated finite-ring Weil roots.

## Simultaneous bound

Choose the supply of primes from the angular theorem with an arbitrarily large fixed minimum count. Its argument using the difference of two split poles handles the case that at least half the sampled primes are true poles. Otherwise remove these poles. Apply the preceding common sign selection when needed and then the angular grouping, reducing the surviving number of primes by at most another factor two before taking the narrow arc. For $k>b$ fixed, every pair among $k$ chosen indices in this arc has a nonzero pair integer of absolute value $O_k(D^{3/2}\log^{9}(2D))$. For each $p$, there are at least $k(k-b)/(2b)$ pairs of exactly equal colors. Taking the product over the common pairs for all $p$ gives

$$
 \log P_S\le b\frac{k-1}{k-b}
       \log\!\left(C_kD^{3/2}\log^{9}(2D)\right).

$$
This yields (1), with $k$ sufficiently large in terms of $\epsilon$; here $b\le6$. For $b=1$ every pair works simultaneously and the logarithmic-power version follows directly. In the many-poles case $P_S\le P_K^2\ll (T/t)^2\ll D^{3/2}\log^{9}(2D)$, where $T,t$ are the original batch parameters, so the same statement holds there. Taking $S$ to be the full actual set is justified by the effective bounds of R2118. The discriminant can still grow, and these estimates do not address the class-number-one fields or establish an absolute exceptional-prime bound.
