# Replacing every prime of a fixed CM order by arbitrarily large primes in the original full-Cartan-inertia problem

Date: 2026-12-10. Status: proved for the original curves and the ordered quantifiers below.

Fix an imaginary quadratic $K$ with only $\{\pm1\}$ as units, a choice $e\in\{3,4,6\}$, and any $k\ge1$. Set $t=3$ for $e=3,6$ and $t=2$ for $e=4$. Choose distinct reference primes $q_1,\dots,q_k\nmid 6D_K$, with $q_i\equiv\chi_K(q_i)\pmod t$ (automatic for $t=2$); split and inert positions may be prescribed whenever these local congruences are compatible. Set $a_*=\prod_iq_i,\ \Delta=D_K a_*^2<0$ using the signed fundamental discriminant. Let $H_\Delta(X)$ be the monic ring class polynomial of $\mathcal O_{a_*}$. Put

$$
 B_* = 6\, |D_K|\,a_*\,|\mathrm{disc}(H_\Delta)\,H_\Delta(0)\,H_\Delta(1728)|.

$$
This is an effective nonzero integer, independent of the eventual level. Let $p>37$ be **any** prime inert in $K$ and not dividing $B_*$, satisfying $p\equiv-1\bmod3$ in the cubic case or $p\equiv-1\bmod4$ in the quartic case.

**Theorem.** For each position $i$ there is a positive-density Chebotarev set $S_i$ of primes of the same $K$-splitting and the same residue class mod $t$ as $q_i$. For *every* choice of distinct $q_i'\in S_i$, put $a=\prod_iq_i'$. Any original rational elliptic curve with full nonsplit normalizer, full own-prime Cartan inertia, semistability defect $e$, normalizer field $K$, and same-type prime-to-$p$ conductor $a$ has the matched non-CM rank-zero quotient on every full-level pairing branch. All such rational $j$ are in the effective $p$-only list of the full-inertia theorem. For each fixed $p$, outside a computable finite list of $(K,a)$ there is no such original curve, including curves with integral $j$. One can delete all primes dividing its finitely many exceptional $a$'s from the $S_i$; every remaining combination is then excluded.

The construction includes the full cubic-inertia congruences $p\equiv2,5\bmod9$ and quartic $p\equiv3\bmod8$, where the lone minimal primary character can be an excluded inverse in the finite cuspidal representation. It puts no upper bound on any chosen $q_i'$. For the stated $k,K,q_i$, all admissible $p$ outside the displayed finite set work; no claim with arbitrary $k$ at a single fixed $p$ follows. For $K=\mathbb Q(\sqrt{-7})$ all choices of the relevant local toric characters described below are genuine and there are infinitely many levels in each of those congruence classes. More generally, this primitivity statement holds whenever $\gcd(h_K,r)=1$, for the order $r$ in §1. Nonexistence of original curves is asserted independently of this last sufficient condition.

## 1. Keep the non-primary part of the actual character

Write $n=p+1,\ R=\mathbb F_{p^2}^\times/\mathbb F_p^\times$ and choose a faithful $\psi_0$ on $R$. Take $\psi=\psi_0^{6/t}$, of order $r=n/\gcd(n,6/t)$, and $\Xi=\psi\circ(\rho_{E,p}|_{G_K})$. Its prime-to-$p$ conductor $a$ is precisely the one detected by projective order-$t$ local inertia over $K$. All other bad primes, including true poles, disappear from this parameter. The [full-inertia theorem](R2119-a-rank-zero-quotient-on-the-full-cartan-inertia-twist-using-only-the-matching-additive-primes.md), §§1–2, gives the actual local exponent $B$: $(B,n)=1$ and $B-1$ has additive order $t\bmod n$. Thus $\theta=\psi^B$ has order $r>2t$ and differs from $\psi^{\pm1}$. The regular finite type $R_\theta$ contains the actual normalizer pair $\psi^{\pm1}$. The central-trivial character $\Omega=\Xi^{-1}$ has exact ring conductor $pa$, and $\Omega_p$ is $\theta$ on units and 1 on $p$.

Decompose $\Omega$ canonically into its $t$-power part and its part of order prime to $t$, the latter denoted $\chi$. Every inertia character of $\Omega$ at primes away from $p$ has order dividing $t$; hence $\chi$ is an actual character of $\mathrm{Pic}(\mathcal O_p)$. At a prime $\Lambda\mid t$ of a splitting coefficient field, the reduction of $\Omega$ on $\mathrm{Pic}(\mathcal O_{pa})$ equals that of the pullback of $\chi$. In general $\chi$ is nontrivial even at $p$. We retain all these phases.

## 2. Weighted CM packets in a fixed integral Brandt module

Let $Y$ be the finite definite quaternionic set at discriminant $p$, with full maximal compacts away from $p$ and $\mathbb Z_p^\times(1+\mathfrak P)$ at $p$, modulo rational center, as in the [refined full-inertia period criterion](R2119-full-quartic-inertia-with-unbounded-cartan-discriminants-and-matching-conductors-at-every-level-seven-mod-eight.md), §2. For any conductor $b$ prime to $p$, choose an optimal Gross point of that conductor at maximal level, keeping the same unramified $K_p$-embedding at the refined prime. Define

$$
 F_{\chi,b}=\sum_{u\in\mathrm{Pic}(\mathcal O_{pb})}
              \chi(\bar u)\,[u x_b]\quad\text{in }\mathcal O[Y],
 \qquad \bar u\in\mathrm{Pic}(\mathcal O_p).

$$
All needed $\chi$, and all the corresponding coefficient roots, run over a finite list for the fixed $K,p$. The mod-$\Lambda$ reduction of the actual toric divisor of $\Omega$ is exactly $F_{\chi,a}\bmod\Lambda$. Its nonvanishing suffices. Indeed pairing with a nonzero coordinate gives a complex toric period. The $p$-local quotient of the quaternion division group by center and $1+\mathfrak P$ is dihedral on $R$; the actual unit type $\theta^{\pm1}$ is regular. Only the two-dimensional induction of this pair can contribute, and away from $p$ the transfer is spherical. Waldspurger and Jacquet–Langlands therefore give the nonzero matched $L(1/2,\pi_{f,K}\otimes\Xi)$; $r>4$ excludes CM. The nonzero actual quotient with finite rational points on every branch and the effective level-only list then follow from the full-inertia theorem §§4–5. This argument uses the actual $\Omega$ before reduction; it does not replace its characteristic-zero toric parameter by $\chi$.

The base element $F_{\chi,a_*}$ is nonzero modulo $\Lambda$ for **every** such $\chi$. In fact the $h(\mathcal O_{a_*})$ different CM $j$-values have distinct reductions at $p\nmid\mathrm{disc}(H_\Delta)$. None reduces to $0$ or $1728$. Thus each ordinary vertex in their image receives exactly one CM class and has stabilizer $w_j=1$; all global units modulo signs are also trivial. Over that class the fiber of $\mathrm{Pic}(\mathcal O_{pa_*})\to\mathrm{Pic}(\mathcal O_{a_*})$ is the full size-$n$ local projective torus, acting simply transitively on the $n$ marks above its vertex. Hence at each such mark precisely one term contributes, with coefficient a root of unity. This proves the assertion over every coefficient residue field and justifies the exact displayed finite set excluded for $p$.

For a prime $q\nmid bpD_K$, the relation is

$$
 F_{\chi,bq}=(T_q-H_\chi(q))F_{\chi,b},\qquad
 H_\chi(q)=
 \begin{cases}
 0,&q\text{ inert in }K,\\
 \chi(\mathfrak q)+\chi(\overline{\mathfrak q}),&q=\mathfrak q\overline{\mathfrak q}.
 \end{cases} \tag{1}

$$
Here $\mathfrak q$ is viewed in $\mathrm{Pic}(\mathcal O_p)$; the two values are inverses by central triviality. To choose compatible $x_b$, use the lattice of multiplier order $\mathbb Z+b\mathcal O_K$ locally away from $p$ (homotheties in $K_q$ may be chosen once), and the same mark at $p$ for all $b$. On applying the degree-$q$ correspondence, horizontal targets correspond to multiplication by the two norm-$q$ prime ideals at a split prime, permuting the whole marked packet with the stated inverse phases. At an inert prime there is no horizontal target. The other targets have multiplier order with extra factor $q$ and each has exactly one ascending neighbor, by the local lattice inclusions. The ascent forgets that factor in $\mathrm{Pic}(\mathcal O_{pbq})\to\mathrm{Pic}(\mathcal O_{pb})$, and preserves the $p$-mark; it has the same image in $\mathrm{Pic}(\mathcal O_p)$. These counts as classes are exact since the order units are only $\{\pm1\}$. This is also the adelic $K_q^\times$-orbit count of neighbors of a maximal vertex: the nonsplit torus is transitive on the $q+1$ descending neighbors, and a split torus has two horizontal fixed lines and one orbit of $q-1$ other lines. Applying (1) repeatedly is legitimate for the squarefree conductors here.

## 3. A finite Galois quotient that preserves the complete Hecke operators modulo $\Lambda$

There is a single finite Galois extension $T/\mathbb Q$, unramified outside $tpD_K$, such that at unramified primes with the same Frobenius conjugacy class in $T$:

$$
 T_q\equiv T_{q'}\pmod{\Lambda}\quad\text{on the full divisor lattice }\mathcal O[Y],
 \qquad H_\chi(q)=H_\chi(q')\quad\text{for every such }\chi. \tag{2}

$$
Include the ring class field of $\mathcal O_p$ and $\mu_t$. Its generalized-dihedral conjugate pair gives the exact horizontal term, including the splitting in $K$. For the first assertion, the commuting away-from-$p$ Hecke operators on $\mathbb Q[Y]$ are simultaneously diagonalizable: by automorphic decomposition they act by scalar eigenvalues on the spherical spaces away from $p$ (equivalently the Brandt operators are self-adjoint for the positive mass form). Only finitely many eigensystems occur. The cuspidal ones give via Jacquet–Langlands weight-two newforms unramified outside $p$, with trivial central character. The others are one-dimensional through reduced norm; for these, $T_q$ acts by $(q+1)$ times a finite idele class character, unramified outside $p$, on the weight-zero quaternionic function. The same scalars occur on the divisor dual, also by the symmetric double-coset correspondence modulo center.

Take a finite coefficient extension $L_\Lambda$ splitting the characteristic-zero eigensystems and the finite characters in question. The diagonalization matrix $S$ and its inverse have finite denominators. Thus for some fixed positive integer $m$, congruence of *every* individual scalar eigenvalue modulo $\Lambda^m$ implies congruence modulo $\Lambda$ of the actual integral operators: this follows by writing their difference $S\operatorname{diag}(d_i)S^{-1}$ in the fixed integral basis and clearing both denominators. One may split only the eigenspaces and keep any basis on multiple copies. This step permits nilpotents in the mod-$t$ Hecke algebra. Deligne's Galois representations of the finitely many weight-two forms with stable integral lattices reduce modulo $\Lambda^m$ to finite representations unramified outside $tp$, and their traces equal the unramified $T_q$-eigenvalues. Include these extensions, the finite norm characters, and a sufficiently high $t$-power cyclotomic extension to read $q+1\bmod\Lambda^m$. Their compositum supplies (2). No semisimplicity over the residue field has been assumed.

Take $S_i$ to be the Chebotarev set of primes with the same Frobenius class as $q_i$ in $T$, removing excluded/ramified primes. Even if two sets coincide one can choose distinct primes in the slots. Multiplying (1) for all positions and using the whole-operator congruence (2) gives

$$
                   F_{\chi,a}\equiv F_{\chi,a_*}\pmod{\Lambda}

$$
for the actually induced $\chi$, uniformly in its choice. If one uses different compatible Gross representatives, both sides may acquire nonzero root-of-unity factors; the nonvanishing conclusion is unchanged. §2 proves the asserted central value and the original point condition.

## 4. Quantifiers and nonempty examples

For each level $p$ extract all its non-CM rational candidates from the finite effective list, compute their projective division groups, and for those of the full required type compute the intrinsic $K$ and the matching projective-inertia support and conductor $a$. This uses one model per $j$, since quadratic twisting preserves its projective representation. The resulting list of pairs is finite effective and depends only on $p$; deleting the primes of its conductors (at most finitely many) from every $S_i$ yields the stated exclusion. Even if $K$ is in the finite list of *fields*, arbitrarily large choices in any single slot suffice.

When $\gcd(h_K,r)=1$, the order-unit sequence identifies the $r$-primary subgroups (for each prime dividing $r$) of $\mathrm{Pic}(\mathcal O_{pa})$ with those of the product of local cyclic groups $R_p\times\prod R_{q_i'}$, $|R_q|=q-\chi_K(q)$. The local character of order $r$ prescribed at $p$ and any nontrivial order-$t$ character at each $q_i'$ extend across the prime-to-$r$ part trivially, hence give a central-trivial ring class character of exact order $r$ and exact conductor $pa$. Every one has its nonzero toric period by §§2–3. The hypothesis is only a convenient sufficient guarantee of primitivity for the arithmetic family. The original-point exclusion holds for any $K$ in the theorem.

For $K=\mathbb Q(\sqrt{-7})$, it is automatic as $h_K=1$; $K$ and $\mathbb Q(\mu_3)$ are distinct, so there are arbitrarily many admissible split and inert reference primes even in the cubic case. CRT/Dirichlet gives infinitely many $p$ inert in $K$ in every allowed own congruence (in particular in the previously missing shallow primary orders), and finite $B_*$ removes only finitely many. Distinct $q_i'$ can be made arbitrarily large independently at each surviving level. This argument does not bound the other projective inertia type, the denominators or the level, or give a uniform elimination of all conductors.
