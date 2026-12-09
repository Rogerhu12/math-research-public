# Fixed multiplicative phases and fixed abelian Frobenius data in the original Miller-density argument

**已证明的中间结论；两个原目标均未完成。** This extends the sufficient input of R57.90. It permits finitely many fixed, possibly nontorsion multiplicative factors in the complete discrepancy, and permits their exponents to depend on Frobenius of fixed abelian varieties. The required expression for the actual discrepancy is not proved here.

## 1. Original objects and the sufficient assertion

Put $K=\mathbf Q(i)$ and retain the original $E=E_{219}$, the integral basis $P,Q$, $D=iP$, and
$$
 J=J(E;D,-D),\qquad y_0=[Q]-[O]\in J(K).
$$
Use the orientation of R57.128, so that at a good original prime $\mathfrak q$ above $q$,
$$
 N_q=q+1+2a,\quad \pi=a+bi,\quad
 Y_q=[N_q]\bar y_0,\qquad C_q^{N_q}=Y_q^{2b}.                 \tag{1}
$$
Here the Frobenius on $E$ is $-\pi$. The complete discrepancy of R57.144 is
$$
 D_q=\left(\frac{\mathcal B_q}{C_q^{12}}\right)^{64N_q}.       \tag{2}
$$
Neither $\mathcal B_q$ nor $C_q$ is replaced by a partial product.

Fix a nonempty original Frobenius packet $\mathscr R$, with its prescribed Gaussian marking, and work first with its degree-one prime ideals of $K$. It may be refined by any fixed finite Galois condition. Fix the following finite data, independent of $q$ and of the study prime $p$:

- integers $k\geq1$ and $J_0\geq1$;
- elements $u_1,\ldots,u_r\in K^\times$;
- finitely many abelian varieties over $K$, whose product is denoted by $A$;
- for $1\leq j\leq J_0$ and $1\leq i\leq r$, integer polynomials $e_{j,i}$ in $a,b,q$ and in the coefficients of the Frobenius characteristic polynomial of $A$.

An additional dependence on the fixed old Frobenius class is allowed, by specifying one finite list of polynomials on each old class. An empty list of $u_i$ has product one. Omit the fixed finite set of bad reductions and nonunit reductions of the $u_i$.

Let $\mathscr D$ be any subset of $\mathscr R$ on which, for at least one $j$,
$$
 D_q^k=\prod_{i=1}^r \bar u_i^{\,e_{j,i}(a,b,q,\operatorname{Frob}_{\mathfrak q}(A))}
       \quad\text{in }\mathbf F_q^\times.                 \tag{3}
$$
The notation in the exponent means evaluation on the integral characteristic-polynomial coefficients, not evaluation of a Frobenius matrix in $\mathbf F_q$.

**Theorem.** There is a finite set of excluded split study primes such that, for every finite set $T$ of the remaining primes with $\Sha(E/\mathbf Q)[p^\infty]$ infinite,
$$
 \overline\delta_{\mathscr R}(\mathscr D)
 \leq \prod_{p\in T}
 \left(1-\frac{p-3}{(p-1)^2}\left(1-\frac{J_0}{p}\right)\right).       \tag{4}
$$
The exclusions include $p\leq J_0$ and $p\mid 1536k$. Consequently, positive upper density in (3) implies
$$
 \sum_{\substack{p\text{ split in }K\\
                  \Sha(E/\mathbf Q)[p^\infty]\text{ infinite}}}\frac1p<\infty. \tag{5}
$$
In particular the split study primes for which the original usual primary is finite have relative Dirichlet density one. This would imply the first problem for the fixed curve $E_{219}$; it would not imply that its full Tate–Shafarevich group is finite.

The same qualitative conclusion holds if (3) is supplied for one choice of $\mathfrak q$ over each $q$ in a positive-upper-density set of rational primes. Such a choice gives a positive-upper-density set of degree-one prime ideals. The quantitative bound (4) is stated for the oriented prime-ideal packet; no unproved invariance of the chosen expressions under conjugation is needed.

More generally, polynomial exponents may be replaced by integer-valued data whose reduction modulo every sufficiently large $p$ is a conjugacy-invariant function of the same old class, the original CM action on $E[p]$, and the action on $A[p]$. The proof uses exactly this property.

## 2. The original central translation survives fixed multiplicative factors

Use the fixed $1$-motive
$$
 M=[\,\mathbf Z\xrightarrow{1\mapsto y_0}J\,].
$$
Its $p$-adic realization has graded pieces $\mathbf Z_p(1),T_pE,\mathbf Z_p$. For each $u_i$ also use the fixed Kummer realization of
$$
 M_i=[\,\mathbf Z\xrightarrow{1\mapsto u_i}\mathbf G_m\,].
$$
There is no assumption that the $u_i$ are multiplicatively independent, units everywhere, or roots of unity.

Over any fixed finite extension $F/K$, R57.90 shows that for every sufficiently large split $p$ the CM image on $E[p]$ is the full split Cartan. Over $F(E[p])$, the Kummer translations of $Q$ and of the extension point $2iP$ fill $E[p]^2$. This uses the actual Mordell–Weil basis of R57.89 and saturation, not a new choice of points.

Write $H=G_{F(E[p])}$. The image of $H$ on $M[p]$ is an upper-unitriangular group. Its two off-diagonal coordinates are the Kummer row and column just specified. The commutator of two such elements has only the central coordinate
$$
 r_1s_2-r_2s_1.
$$
As the row and column vary, this coordinate fills $\mathbf F_p$, identified with $\mu_p$. These central elements fix $J[p]$ and translate the division fibre $[p]^{-1}y_0$.

The image of $H$ on the $p$th roots of each $u_i$ is abelian: $F(E[p])$ already contains $\mu_p$, and its Kummer group embeds in $\mu_p^r$. Choose any two lifts of the required row and column in the joint image on $M[p]$ and all $M_i[p]$. Their commutator fixes all these multiplicative roots and has the stated central value on $M[p]$. Thus the joint image contains
$$
 \{\text{all central translations on }M[p]\}
       \times\{\text{identity on every }M_i[p]\}.             \tag{6}
$$
This remains true if some $u_i$ have dependent Kummer classes.

## 3. Why fixed abelian Frobenius data can also be held fixed

We prove the needed finite-group fact. Let $\Gamma\subset\operatorname{GL}_n(\mathbf F_p)$ act faithfully and semisimply, with $n$ fixed. For all $p$ larger than a constant depending only on $n$, $\Gamma$ has no nontrivial quotient which is a $p$-group.

Indeed, apply Larsen–Pink, Theorem 0.2, to obtain normal subgroups
$$
 \Gamma_3\subset\Gamma_2\subset\Gamma_1\subset\Gamma
$$
with bounded $[\Gamma:\Gamma_1]$, with $\Gamma_3$ a $p$-group, with $\Gamma_2/\Gamma_3$ of order prime to $p$, and with $\Gamma_1/\Gamma_2$ a product of finite simple groups of Lie type in characteristic $p$. We exclude the fixed small characteristics. A normal $p$-subgroup of a group acting faithfully and semisimply in characteristic $p$ is trivial. To check this, on each simple constituent its fixed vectors are nonzero because it is a finite $p$-group; normality makes the fixed space invariant under the whole group, so it is the whole constituent. Therefore $\Gamma_3=1$. Any homomorphism from $\Gamma$ to a $p$-group kills $\Gamma_2$, then kills the perfect quotient $\Gamma_1/\Gamma_2$, and finally kills the quotient of bounded order $[\Gamma:\Gamma_1]<p$. This proves the assertion.

For the fixed $A/F$, the module $A[p]$ is semisimple for all sufficiently large $p$, by Zarhin, Corollary 5.4.3(b). It remains semisimple upon restriction to the normal subgroup $H=G_{F(E[p])}$. Here is the elementary restriction argument. For a simple finite-dimensional $G_F$-module, the sum of all its simple $H$-submodules is nonzero and is invariant under $G_F$ by normality. It therefore equals the whole module and is semisimple as an $H$-module. Apply this to each constituent.

Consequently the image $\Gamma_p$ of $H$ on $A[p]$ has no nontrivial $p$-group quotient for all large $p$. The image $U_p$ of $H$ on $M[p]$ and all the $M_i[p]$ is a finite $p$-group. The joint image is a subgroup of $U_p\times\Gamma_p$ surjecting onto both factors. It is the full product. To see this without assuming any independence of the two varieties, the kernels of the two projections give a common quotient of $U_p$ and $\Gamma_p$: this is the elementary subdirect-product description, obtained by sending the first coordinate to the coset of its possible second coordinates. That common quotient must be trivial, since it is a $p$-group. Hence
$$
 \operatorname{im}(H\to U_p\times\Gamma_p)=U_p\times\Gamma_p. \tag{7}
$$
Combining (6) and (7), the full original central $\mu_p$ can be changed while all the fixed multiplicative Kummer data and the entire matrix on $A[p]$ remain unchanged. No non-CM assumption, large symplectic image, or absence of isogenies involving $A$ is needed.

A finite family of fixed smooth projective curves is covered by taking the product of its Jacobians. Their point counts are determined by the corresponding Frobenius traces and $q$, and hence may occur among the allowed integer exponents. The statement does not make the residue of an integer such as $a_q(A)$ in $\mathbf F_q^\times$ into a fixed Kummer value.

## 4. One detecting event with a fixed phase

Fix a sufficiently large split $p$ and one old Frobenius coset after a fixed finite base extension. The probability that the CM action has determinant one and eigenvalues $z,z^{-1}$ with $z\neq\pm1$ is
$$
 \frac{p-3}{(p-1)^2}.                                      \tag{8}
$$
This is the full-Cartan count of R57.90. In particular $q=1\bmod p$, and
$$
 2ib=z-z^{-1},\qquad N_q=(1+z)(1+z^{-1})\pmod p,
$$
so $b$ and $N_q$ are nonzero modulo $p$.

For such an automorphism $\tau$, the projected fibre $[p]^{-1}Q$ has a unique fixed elliptic point, because its linear part minus one is invertible. Choose a lift $z_0\in[p]^{-1}y_0$ above it. Then
$$
 \tau z_0-z_0=\xi\in\mu_p.
$$
Changing $\tau$ by the central subgroup of (6) changes $\xi$ through all $p$ possibilities while preserving the remaining data, including $A[p]$. All of these possibilities occur equally often.

Since $[N_q]$ kills $E(\mathbf F_q)$, the point $w=[N_q]z_0$ belongs to the torus and satisfies $w^p=Y_q$. Therefore, in multiplicative notation,
$$
 Y_q^{(q-1)/p}=w^{q-1}=\xi^{N_q}.                          \tag{9}
$$
Equation (1) and $p\nmid N_q$ give
$$
 C_q^{(q-1)/p}=\xi^{2b}.                                   \tag{10}
$$
These formulas fix the power of $N_q$ in the final calculation. Reversing the original orientation inverts the central coordinate and changes no probability.

If the original usual primary at $p$ is infinite, the generic original coefficient criterion used in R57.90 gives
$$
 \mathcal B_q^{(q-1)/p}=1.
$$
Substitute this and (10) into (2):
$$
 (D_q^k)^{(q-1)/p}=\xi^{-1536kbN_q}.                       \tag{11}
$$
The exponent is a unit modulo $p$. On the other hand, after the CM, $A[p]$, and fixed multiplicative Kummer data are held fixed, the right sides of all $J_0$ possible expressions in (3), raised to $(q-1)/p$, form at most $J_0$ fixed elements of $\mu_p$. The polynomial-exponent condition is used precisely here: each exponent modulo $p$ is already determined by the fixed matrices. Thus at most $J_0$ of the $p$ central possibilities can satisfy one of these expressions. At least a fraction
$$
 1-J_0/p
$$
is excluded by (3) at a bad study prime. Together with (8), this is the detecting proportion in (4).

## 5. Independence across the study primes and the density conclusion

Apply the independence theorem used in R57.90 to the single fixed family of integral representations
$$
 T_pM\ \oplus\ \bigoplus_{i=1}^r T_pM_i\ \oplus\ T_pA .
$$
Its rank is $4+2r+2\dim A$, independent of $p$, which verifies the bounded-dimension condition. Outside a fixed finite set, the geometric kernels and division fibres extend finite étale away from $p$, so the representations are unramified. At the remaining places, take one finite extension over which $E$ has good reduction and $A$ has semistable reduction. For a residue characteristic different from $p$, the inertia on the toric and lattice graded pieces is trivial, the original extension pieces are upper unitriangular, and the inertia on the Tate module of a semistable abelian variety is unipotent. Such compact unipotent groups are pro-$p$: modulo $p^n$ their orders are powers of $p$. This verifies the same potential semistability condition (PST), including the primes at which some $u_i$ are not units.

Serre's theorem therefore gives independence after one fixed finite extension $F$. Add the old packet fields to $F$. Enlarging this fixed field preserves independence after removing finitely many coordinates: its image is an open finite-index subgroup of the independent product and contains all full factors outside a finite set. The argument is unchanged for each prescribed old coset, where the measures are uniform on the corresponding image cosets. The local analysis of §§2–4 applies over this fixed $F$.

For a finite set $T$ of bad primes, the simultaneous detecting events have the product probabilities in (4). They are conjugacy invariant: their definition uses the original division fibre, the scalar central equation, the fixed multiplicative values, and characteristic polynomials. Finite Chebotarev counts their complement. Every prime of $\mathscr D$ avoids each detecting event, proving (4). There is no use of a uniform Chebotarev error as $T$ varies.

The excluded proportion equals $1/p+O_{J_0}(p^{-2})$. If the sum in (5) diverged, the finite products in (4) would tend to zero. Positive upper density rules this out. Finally a convergent reciprocal sum contributes a bounded amount to $\sum p^{-s}$ as $s\downarrow1$, whereas the split primes have a divergent logarithmic sum. This proves the relative Dirichlet-density assertion.

## 6. What remains geometric

A fixed exponent bound for the entire discrepancy is the special case $r=0$ of (3). A fixed finite set of nontorsion multiplicative factors is also allowed, as are fixed abelian point-count exponents. Their Kummer information does not use up an additional factor $1/p$ in the detection argument.

R57.145 has not supplied (3). Its protective multiplier $h_q$ and its finite auxiliary set of places are allowed to vary with $q$. This does not place its complete horizontal quotient in a single finitely generated multiplicative group. Distinct horizontal branches and their full norm factors still have to be compared with the original Miller target.

In particular, arbitrary exponents selected independently for each $q$ do not satisfy the theorem unless their reductions obey the fixed-Frobenius condition above. Nor does the theorem permit moving algebraic units or moving abelian varieties. No positive-density set $\mathscr D$ satisfying (3) is asserted here, and neither original target is claimed.

## Registered and published sources

- R57.89, commit 1fd0d92329d32fac357f4a8dced4f2457c2ba768: the exact original $P,Q$ basis.
- [R57.90](R57-ninetieth-supplement-a-density-bound-for-agreement-with-the-fixed-miller-value-on-the-original-219-ray.md): the actual fixed $1$-motive, full CM Cartan, mixed central translation, original generic usual-primary criterion, and verification of Serre's hypotheses. The root reread its full proof for this result.
- [R57.128](../proofs/R57-one-hundred-twenty-eighth-supplement-one-fixed-chord-on-the-original-graph-and-the-opposite-lang-kernel.md), [R57.144](R57-one-hundred-forty-fourth-supplement-the-lang-isogeny-in-the-original-surface-graphs-on-both-complete-selected-grids.md), and [R57.145](R57-one-hundred-forty-fifth-supplement-the-characteristic-zero-norm-at-the-original-two-elliptic-marks.md): the same oriented $Y_q,C_q,D_q$ and the complete horizontal source.
- Jean-Pierre Serre, *Un critère d'indépendance pour une famille de représentations $\ell$-adiques*, Commentarii Mathematici Helvetici 88 (2013), 541–554, Theorem 1, [DOI 10.4171/CMH/295](https://doi.org/10.4171/CMH/295). Its exact boundedness and potential-inertia hypotheses are verified above, as in R57.90.
- Yu. G. Zarhin, *A finiteness theorem for unpolarized Abelian varieties over number fields with prescribed places of bad reduction*, Inventiones Mathematicae 79 (1985), 309–321, Corollary 5.4.3(b), p. 316, [DOI 10.1007/BF01388976](https://doi.org/10.1007/BF01388976). The root read the original corollary and its proof in the reproduced article text, together with the original journal-scan entry.
- Michael J. Larsen and Richard Pink, *Finite subgroups of algebraic groups*, Journal of the American Mathematical Society 24 (2011), 1105–1158, Theorem 0.2, p. 1106, [author's published offprint](https://people.math.ethz.ch/~pink/ftp/LP5.pdf). The root read the theorem in that offprint; the no-$p$-group-quotient consequence and its use for the joint actual image are proved in §3 above.
