# One auxiliary rational prime prescribed by two fixed Mordell–Weil points

Let $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $E_j:y^2=x^3+37^j$ for $j=1,3$. Fix any two independent rational points $P_j,Q_j$ on each curve. In what follows $p$ runs through all sufficiently large good inert primes and $k=\mathbf F_{p^2}$. Write $L_{j,p}=K(E_j[p])$ and use $\chi_j=\operatorname{Teich}(\psi_j\bmod p)$, $s_{j,p}$, $r_{j,p}$, the original smoothed units $c_{\mathfrak n}$ and the local coordinates $x,y,\beta$ from the [minimal auxiliary order theorem](2026-12-07-minimal-complete-auxiliary-derivatives-of-the-original-tame-elliptic-unit.md). Put
$$
M_{j,p}=L_{j,p}([p]^{-1}P_j,[p]^{-1}Q_j).
$$
All these are splitting fields of explicitly given division equations attached to the same four fixed points.

**Theorem.** There is a single $\tau\in\operatorname{Gal}(\overline{\mathbf Q}/K^{\mathrm{ab}})$ with the following property. For *any finite set* $\mathcal P$ of the above primes one can choose infinitely many rational primes $\ell$ and a prime $\lambda$ of $K$ over $\ell$ such that
- $\ell=\lambda\bar\lambda$ splits completely in all $K(\mathfrak fp)$ and the residues of $5,p$ at both primes are $p$th powers for every $p\in\mathcal P$;
- for one common place above $\lambda$ the Frobenius on every $M_{j,p}$ is the restriction of $\tau$.

At every one of these $\ell$, and simultaneously for $j=1,3$ and every $p\in\mathcal P$, one has
$$
s_{j,p}=2\quad\Longleftrightarrow\quad
\bigl(\beta(D_\lambda c_\lambda),\
       \beta(D_{\bar\lambda}c_{\bar\lambda}),\
       x(D_\lambda D_{\bar\lambda}c_{\lambda\bar\lambda})\bigr)
                  \ne (0,0,0)\pmod p .
$$
Either direction uses the fixed lower bound of two on Mordell–Weil rank. Any nonzero triple gives rank two and $\Sha(E_j/\mathbf Q)[p^\infty]=0$. The prime $\ell$ can depend on the finite set; the curve and its two prescribed global points do not. The theorem leaves open nonvanishing of these triples at infinitely many distinct $p$.

## Prescribing the same Kummer coordinates

Suppress $j$ temporarily. The two rational points are independent over $\mathcal O_K$. Indeed an $\mathcal O_K$-relation and its complex conjugate separate their coefficients in the fixed $\mathbf Q$-basis $1,\delta$. Their $\mathcal O_K$-span in $E(K)$ thus has finite index in its saturation modulo torsion, by Mordell–Weil. After discarding finitely many $p$, no nonzero $k$-linear combination vanishes in $E(K)/p$. Restriction from $K$ to $L=L_{j,p}$ preserves this independence of Kummer classes because $[L:K]=p^2-1$ is prime to $p$. Over $L$ the Kummer cocycles are homomorphisms into $E[p]$. The simultaneous image $U$ in $E[p]^2$ is an additive subgroup stable under all scalar multiplications by $k^\times=\operatorname{Gal}(L/K)$. It is a $k$-subspace. Any proper such subspace would give a nontrivial $k$-linear relation between the two Kummer classes. Consequently
$$
\operatorname{Gal}(M_{j,p}/L_{j,p})=E_j[p]^2 .
$$
For $g$ fixing $L$ and $R_P\in[p]^{-1}P$, the coordinate $gR_P-R_P$ is independent of the choice of $R_P$. The same holds for $Q$.

Put $A=K^{\mathrm{ab}}$, which contains the division fields $L_{j,p}$ by CM. The preceding Galois group has no nonzero quotient with trivial $\operatorname{Gal}(L/K)$-action. Thus $M_{j,p}\cap A=L_{j,p}$, since an abelian extension over $K$ has trivial conjugation action. The Galois group of $M_{j,p}A/A$ still has the full Kummer coordinates and has two copies of the same simple $\mathbf F_p[\operatorname{Gal}(A/K)]$-module. On this module the action is multiplication by $\psi_{j,p}=\psi_j\bmod p$ on $k$. Here $\psi_{j,p}$ denotes the residual character on the chosen CM embedding.

For the two different curves these simple modules are nonisomorphic. Their order-$p^2-1$ inertia characters at $p$ agree when the same CM embedding is used. On inertia at $37$ the ratio is the nontrivial cubic twist: identifying the curves over $K(37^{1/3})$ multiplies the CM character by the Kummer character of this cyclic cubic extension or its inverse. The two characters therefore differ. The $p$-power conjugate character has a different restriction on inertia at $p$. This rules out an isomorphism over $\mathbf F_p$ as well. On the other hand, $\operatorname{Gal}(A(p^{1/p},5^{1/p})/A)$ is a sum of copies of the cyclotomic character $\epsilon$ as a submodule of $\mu_p^2$, since both radicands are rational and $\mu_p\subset A$. That character has order at most $p-1$, so it has a different type from either of the preceding simple modules. It follows that the two Kummer division fields and the radical field over $A$ have a direct product as their compositum Galois group. Indeed any common subextension supplies a common simple quotient of the associated abelian elementary $p$-groups; the same argument separates the third field from the first two together. This uses no assertion about independence of $p$ and $5$ in $A^\times/A^{\times p}$.

For distinct $p$ the composita just constructed have coprime degrees over $A$, so their Galois groups form a direct product over every finite set of primes. Fix one embedding into $\mathbf C$ and choose $e_{j,p}\ne0$ in $E_j[p]$ fixed by its actual complex conjugation $c$ (for example the point with argument the real period divided by $p$). It is a generator of $E_j[p]$ over $k$. Prescribe simultaneously
$$
       (gR_{P_j}-R_{P_j},gR_{Q_j}-R_{Q_j})
                    =(e_{j,p},\delta e_{j,p})
$$
and prescribe the identity on the radical field, for both $j$ and all our $p$. The product statement and compactness of $\operatorname{Gal}(\overline{\mathbf Q}/A)$ give an element $\tau$ with all the prescribed values. For a finite $\mathcal P$, apply Chebotarev over $\mathbf Q$ to the restriction of $\tau$ to the finite normal compositum of $M_{j,p}$, $K(\mathfrak fp)$ and the radical splitting fields. The ray modulus is invariant under conjugation. The primes are unramified and split in $K$. Choose the place realizing the chosen representative in its conjugacy class. At the conjugate place the Kummer coordinates are $(e_{j,p},-\delta e_{j,p})$, since the two original rational points are fixed by $c$. The two vectors are independent over $k$ for these odd inert primes. The splitting of the rational radicands makes the completions at $p$ unchanged in the auxiliary degree-$p$ fields and preserves the index of $5$. All required Frobenius conditions have now been imposed without using any ideal class group.

## Comparison to the reflected class group

Let $H_{j,p}/L_{j,p}$ be the exponent-$p$ Hilbert subextension with the rational isotypic Galois quotient of type $\bar\chi_j,\bar\chi_j^p$. Write $r=r_{j,p}$ and $s=s_{j,p}$. Over $L$, restriction identifies the strict $E_j[p]$-valued classes with
$$
   \operatorname{Hom}_{\mathbf F_p[\Delta]}
           (\mathrm{Cl}(L)/p,E_j[p]),\qquad\Delta=\operatorname{Gal}(L/K).
$$
Indeed an unramified character of this type is split at the unique prime above $p$, whose ideal class is $\Delta$-fixed. Conversely strict classes are unramified away from $p$ after restriction. At good places away from $p$ the finite condition is precisely the unramified condition. The finitely many bad local cohomology groups over $K$ vanish for all sufficiently large $p$, and $\Delta$ has order prime to $p$, so descent has no extra kernel or cokernel. The intersection of the kernels of all displayed maps cuts out $H_{j,p}$. When scalar Kummer units are used instead of $E_j[p]$-valued cocycles, the coefficient character on them is $\epsilon\bar\chi_j^{-1}=\bar\chi_j^p$. Conjugating the external coefficients interchanges the two embeddings and recovers the $\chi_j$-unit used by the $x,\beta$ coordinates. The rational component defining $H_{j,p}$ includes exactly this pair.

Suppose $s=2$. The saturated independence above and semilinear descent $\dim_k\mathrm{Sel}_p(E_j/K)=s$ imply that the Kummer classes of $P_j,Q_j$ are a $k$-basis of the Selmer space. Every strict class is their linear combination. Thus $H_{j,p}\subset M_{j,p}$. Its Galois group over $L$ is a $k$-quotient of $E_j[p]^2$ of dimension $r$. The two projected ordinary ideal classes at $\lambda,\bar\lambda$ are the images of the two prescribed Kummer vectors and therefore span this quotient. For $r=2$ this gives $M_{j,p}=H_{j,p}$, and the two classes form a basis. The minimal auxiliary order theorem gives $x(D_\lambda D_{\bar\lambda}c_{\lambda\bar\lambda})\ne0\bmod p$. For $r=1$ at least one of their classes spans, and the corresponding $\beta(Dc)$ is nonzero. Conversely a nonzero triple contains one complete derivative with at most two auxiliaries, which gives $s=2$ by the same theorem. The inclusion $H_{j,p}\subset M_{j,p}$ was needed only in the case $s=2$; the construction of $\tau$ did not use it.

## Selecting a single reading from the fixed elliptic logarithms

There is an unconditional way to decide which reading is required at each $p$. Choose a rational Néron differential $\omega$ on $E=E_j$. For its two rational points define
$$
 A_P={\log_\omega([p+1]P)\over p(p+1)}\pmod p,\qquad
 A_Q={\log_\omega([p+1]Q)\over p(p+1)}\pmod p .
$$
Both lie in $\mathbf F_p$. Indeed $[p+1]$ kills their reductions at a good inert $p$, and the formal logarithm identifies the formal group over $\mathbf Q_p$ with $p\mathbf Z_p$ for $p>3$. The reduction over $K_p$ has $(p+1)^2$ points since the square of rational Frobenius is $[-p]$, so reduction contributes no $p$-part there either. Division by $p+1$ is a unit. These are therefore the coordinates, in a common rational frame, of the local Kummer classes in $E(K_p)/p\simeq k$; the CM action corresponds to the chosen embedding by the invariant differential.

If $(A_P,A_Q)\ne(0,0)$, the ordinary Selmer space has nonzero localization at $p$. Hence $s=r+1$ by the two-line comparison. If $s=2$, the strict subspace of the span of $P,Q$ is the line with coefficient vector $(-A_Q,A_P)$. Its Kummer evaluation at the chosen Frobenius is $(-A_Q+\delta A_P)e_{j,p}\ne0$, since $\delta\notin\mathbf F_p$. Thus the class at $\lambda$ alone is already a basis of the dimension-one Hilbert quotient. It follows that on this branch
$$
                  s=2\quad\Longleftrightarrow\quad
                  \beta(D_\lambda c_\lambda)\ne0\bmod p .
$$
When $s=2$, the descended $\kappa'_\lambda$ has an additional fixed-point description in $E[p]$-valued Kummer cohomology after the stated coefficient conjugation. The projected ideal class spans, so all valuations are zero and $S^\lambda=S$; here the ordinary Selmer space equals $S$. The one-prime corrected and raw components agree. The Kolyvagin local condition at $\lambda$ is transverse. On the unramified subspace this condition cuts out zero: BSS Definition 2.8 uses the local ray extension of degree $p$, which is totally ramified, so restriction to it is injective on unramified classes. The descended class must therefore be zero at $\lambda$. Testing a combination $aP+bQ$ there evaluates $(a+\delta b)e_{j,p}$. Its kernel in their two-dimensional span is the line of the fixed point $\delta P-Q$. The already proved global nonvanishing shows that the original class is a **nonzero scalar multiple** of $\operatorname{Kum}_p(\delta P-Q)$ in this case. Its fixed-point localization at $p$ is nonzero since $\delta A_P-A_Q\ne0$. The scalar comparing the original derivative to this fixed class has not been proved nonzero at infinitely many $p$.

If $A_P=A_Q=0$ and $s=2$, the two classes are both strict and span the Selmer space. Hence $r=2$, $H_{j,p}=M_{j,p}$, and the chosen $\lambda,\bar\lambda$ give a class basis. On this branch
$$
                  s=2\quad\Longleftrightarrow\quad
                  x(D_\lambda D_{\bar\lambda}c_{\lambda\bar\lambda})\ne0\bmod p .
$$
Its descended witness has nonzero localization at $p$ whereas both rational Mordell–Weil classes are strict. In both branches the reverse implication still follows from the global bound for the complete derivative. This selection uses the two local reductions and has no rank or class-group oracle.
