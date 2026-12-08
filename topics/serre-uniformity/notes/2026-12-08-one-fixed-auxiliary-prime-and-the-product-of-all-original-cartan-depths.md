# One fixed auxiliary prime and the product of all original Cartan depths

For a non-CM elliptic curve $E/\mathbf Q$, put $J=j(E)$. At the positive contacts let
$$
 U=\prod_{\substack{q\ge5,\ v_qJ>0\\3\nmid v_qJ}}q,\qquad
 R=\prod_{\substack{q\ge5,\ v_q(J-1728)>0\\2\nmid v_q(J-1728)}}q,\qquad S=UR.
$$
For a prime $\ell$ let
$$
             T_\ell=\prod_{\substack{q:\,v_qJ<0\\ \ell\nmid v_qJ}}q.
$$
Let $P(E)=\prod_{p>37}p^{h_p}$ over the actual exceptional primes, with $h_p$ the maximal original nonsplit Cartan normalizer depth, and $K_p$ its original quadratic quotient. Only containment in the normalizer is used. Empty products are one.

**Theorem.** There is a fixed prime $\ell_0>37$, independent of every elliptic curve and of every exceptional prime, and effective absolute constants $c,C$ such that
$$
                          P(E)\ \le\ c(6S T_{\ell_0})^C.              \tag{1}
$$
One may take any fixed $\ell_0>163$ which splits in the nine imaginary quadratic fields of ordinary class number one. In particular, if every pole order is a multiple of this one fixed integer $\ell_0$, the entire product of the original Cartan powers is bounded by a fixed power of $6UR$, even when either or both positive contact supports are empty. All primes of $S$, the auxiliary prime itself if exceptional, and integral $J$ are included. Pole primes of arbitrarily large size and number make no contribution when their orders are multiples of $\ell_0$.

More generally fix *any* prime $\ell>37$. If it is exceptional, remove the primes $p$ having $K_p=K_\ell$; otherwise remove none. Then
$$
          \prod_{\substack{p>37\ {\rm exceptional}\\
                      K_p\ne K_\ell\text{ if }\ell\text{ is exceptional}}}
                   p^{h_p}\ \ll_\ell (6S T_\ell)^{C_\ell},         \tag{2}
$$
with effective constants depending only on $\ell$. The size of the compositum of the $K_p$ does not occur in this exponent. When the omitted field has class number greater than one, the removed product also satisfies a polynomial bound in $6R$.

## 1. The auxiliary torsion and its ramification

If there is no exceptional prime the assertions hold directly. Otherwise the original Tate criterion puts every pole outside $2,3$ and outside every exceptional representation prime. For each $q\ge5$ of potentially good reduction, tame inertia is cyclic of order $e_q=12/\gcd(12,v_q\Delta_{\min})$, with $3\mid e_q$ precisely when $q\mid U$ and $4\mid e_q$ precisely when $q\mid R$. Thus outside $6S$ inertia at a potentially good prime is scalar, of order dividing two. Choose one global quadratic twist $E_0$ which has good reduction at all these primes and multiplicative reduction at every pole. It is enough to multiply together the odd primes where a ramified quadratic twist is required. Twisting does not change any original Cartan depth or quotient: it multiplies matrices by scalars.

Every $K_p$ is unramified at $p$, which is inert, by [R5](../results/R5-quadratic-self-twist-and-inertness.md). At an original pole the residual projective inertia is trivial. At a potentially good prime $q\ge5$, $q\ne p$, outside $R$, projective inertia of order one or three cannot map nontrivially to the quadratic quotient. Consequently
$$
                      |\operatorname{disc}K_p|\mid24R.              \tag{3}
$$
For this divisibility use the fundamental-discriminant formula, allowing exponent three at $2$ and at most one at each odd ramified prime.

Set $W=\mathbf Q(E_0[\ell])$ and $n=[W:\mathbf Q]\le|\mathrm{GL}_2(\mathbf F_\ell)|$. At a multiplicative place $q\ne\ell$, inertia on $E_0[\ell]$ is trivial if $\ell\mid v_qJ$: the order of the Tate unipotent is read from $-v_qJ$, and the splitting character of a multiplicative curve is unramified. It follows that $W$ is unramified away from the primes of $6\ell S T_\ell$. Moreover
$$
                |\operatorname{disc}W|
                      \ \le\ n^n\operatorname{rad}(6\ell S T_\ell)^n.   \tag{4}
$$
Indeed in a finite local extension with ramification index $e$ the different exponent is at most $e-1+e\,v_q(e)$ over its maximal unramified subextension. In the Galois extension $W/\mathbf Q$, $e\mid n$. Summation with residue degrees gives $v_q(\operatorname{disc}W)\le n(1+v_q(n))$ at a ramified $q$. There is no factor for the other pole primes in (4).

## 2. Which sign can fail the trace test

For a quadratic field $K_p$, call an element $\gamma$ of the absolute Galois group a witness for its sign if $\chi_{K_p}(\gamma)=-1$ and $\operatorname{tr}\bar\rho_{E_0,\ell}(\gamma)\ne0$. If $\ell$ is surjective, every $K_p$ has witnesses. When its quadratic character is independent of $W$, take the identity matrix and negative quadratic sign. Otherwise the character of $\mathrm{GL}_2(\mathbf F_\ell)$ is the quadratic determinant: its commutator subgroup is $\mathrm{SL}_2(\mathbf F_\ell)$. The matrix $\operatorname{diag}(a,1)$ with $a$ nonsquare different from $-1$ is a witness.

If $\ell$ is exceptional, let $H^+$ be the preimage in $G_\mathbf Q$ of its rotation subgroup, so $H^+=G_{K_\ell}$. The projective rotation order $d$ satisfies $d\ge(\ell+1)/3>2$; it is in fact greater than four. To recall the local estimate, in a fundamental-character orientation the exponent $B$ of the inertial Cartan character has $B\equiv1\bmod(\ell-1)$ by the determinant, and $12B\equiv12$ or $12\ell\bmod(\ell^2-1)$ by R21. Thus $\gcd(B,\ell+1)$ divides $12$ and is odd. The projective rotation on inertia has order at least $(\ell+1)/3$. This calculation allows proper subgroups of the normalizer. If $K_p\ne K_\ell$, $\chi_{K_p}$ is nontrivial on $H^+$, and its negative coset there projects to at least $d/2$ distinct projective rotations. At most one projective rotation has zero trace: on $\mathbf F_{\ell^2}$ multiplication by a trace-zero unit has ratio of eigenvalues $-1$, the unique projective element of order two. Hence $K_p$ has a witness. For $K_\ell$ itself the trace on the negative coset always vanishes.

Both tests concern a single fixed finite group. In any finite Galois quotient carrying both $W$ and $K_p$, the proportion of witnesses for every field under consideration is at least
$$
                         \delta_\ell=(2|\mathrm{GL}_2(\mathbf F_\ell)|)^{-1}.
                                                                    \tag{5}
$$
Indeed the joint quotient for just these two representations has order at most $2|\mathrm{GL}_2(\mathbf F_\ell)|$, and at least one point in it is a witness.

## 3. Uniform prime bound with all the signs present

Take $m=24\ell S T_\ell$ and $V=W\mathbf Q(\zeta_m)$, $G=\operatorname{Gal}(V/\mathbf Q)$. By (3) the quadratic signs of *all* the original exceptional primes factor through this same group. Every prime dividing $6\ell S T_\ell$ ramifies in the cyclotomic factor: the odd prime divisors occur to exponent at least one and $8\mid m$. Fix any $\sigma\in G$. The natural map $G\to\operatorname{Gal}(W/\mathbf Q)\times\operatorname{Gal}(\mathbf Q(\zeta_m)/\mathbf Q)$ is injective, so $\operatorname{Gal}(V/W)$ is central. Thus
$$
 H=\langle \sigma,\operatorname{Gal}(V/W)\rangle
$$
is abelian. Its fixed field is $F=W^{\langle\sigma|_W\rangle}$, a subfield of $W$ of degree at most $n$. In particular $W/F$ is cyclic.

Every character of $H$ is a product of restrictions of a character of $\operatorname{Gal}(W/F)$ and a Dirichlet character modulo $m$. Indeed $H$ embeds in the product of that cyclic group and $\operatorname{Gal}(\mathbf Q(\zeta_m)/\mathbf Q)$, and every character of a subgroup of a finite abelian group extends to the whole group (or extend successively by choosing a root of the value on a power of a generator). The conductor–discriminant formula for $W/F$ bounds the norm of the finite conductor of the first factor by $|\operatorname{disc}W|$. For the second character local reciprocity gives pullback by the norm $F_v^\times\to\mathbf Q_q^\times$. It is trivial on elements congruent to $1\bmod m\mathcal O_{F_v}$: their norms are $1\bmod m\mathbf Z_q$, by the integral determinant formula for the norm. Thus its conductor norm is at most $m^{[F:\mathbf Q]}$. In particular the maximum conductor norm $\mathcal Q$ of the characters of $H$ is at most $|\operatorname{disc}W|\,m^n$, and $|\operatorname{disc}F|\le|\operatorname{disc}W|$.

Use Thorner–Zaman, *An explicit bound for the least prime ideal in the Chebotarev density theorem*, Algebra Number Theory **11** (2017), 1135–1197, Theorem 1.1, pp. 1136–1137, applied to $V/\mathbf Q$, the conjugacy class of $\sigma$ and the subgroup $H$. Their definition (1-3) takes the minimum norm of an unramified prime with the specified Frobenius and requires that norm to be a rational prime. Their (1-6) takes the maximum finite conductor norm over the characters of $H$. The theorem gives a rational prime $r$ with Frobenius conjugate to $\sigma$ satisfying
$$
 r\ll |\operatorname{disc}F|^{694}\mathcal Q^{521}
       +|\operatorname{disc}F|^{232}\mathcal Q^{367}
                         [F:\mathbf Q]^{290[F:\mathbf Q]}
 \ \ll_\ell (6S T_\ell)^{c_\ell}.                                 \tag{6}
$$
Their footnote 1 makes the implied constant effective. The base of the Galois extension to which the theorem is applied is $\mathbf Q$; $F$ enters only on the right of (6). This avoids replacing $n$ by $[V:\mathbf Q]$, which could grow with the cyclotomic modulus. [Publisher's text, Theorem 1.1 and definitions (1-3), (1-6)](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf#page=3).

## 4. One rational trace and all the selected depths

Apply (6) whenever $\operatorname{tr}\bar\rho_{E_0,\ell}(\sigma)\ne0$. The resulting $r$ avoids $6\ell S T_\ell$. If $E_0$ is good at $r$, let $t_r=a_r(E_0)$. If $r$ is a pole, let $t_r=\epsilon_r(r+1)$, with $\epsilon_r$ the split multiplicative sign. In the latter case $\ell\mid -v_rJ$, so this is precisely the trace modulo $\ell$ of the unramified auxiliary residual representation. In both cases
$$
                      0<|t_r|\le r+1,\qquad \ell\nmid t_r .
$$
The prime $r$ cannot itself be an original exceptional prime. Indeed an original exceptional prime is potentially good and therefore is not a pole. If it equals $r$, the curve $E_0$ is actually good there since $r\nmid6S$; its good reduction is supersingular by the original nonsplit inertia criterion. The Hasse bound at $r>37$ then forces $a_r=0$. This contradicts $\ell\nmid t_r$.

For each original $p$ such that $\chi_{K_p}(\sigma)=-1$, the matrix of any Frobenius at $r$ belongs to the exterior coset of the nonsplit normalizer modulo $p^{h_p}$. The exterior matrix is multiplication by a unit followed by the nontrivial quadratic automorphism and has trace zero, also over $\mathbf Z/p^{h_p}$. The actual characteristic-zero trace is the same integer $t_r$: at a multiplicative place an arbitrary Frobenius lift is triangular with the signed diagonal eigenvalues $r,1$. Therefore the product of all the selected $p^{h_p}$ divides $t_r$. For every such $\sigma$ this gives a bound $O_\ell(\log(6S T_\ell))$ for the sum of the selected $h_p\log p$ by (6).

Average this inequality over $G$, assigning zero when the auxiliary trace is zero. Interchange the finite sum over primes with the average and apply (5). The result is (2), with the factor $\delta_\ell^{-1}$ absorbed in the effective exponent. This counts the weights for the same original curve and the same simultaneous family of depths.

## 5. Paying for the possible self-twist and comparing the supports

Choose $\ell_0$ once and for all congruent to $1$ modulo $8\cdot3\cdot7\cdot11\cdot19\cdot43\cdot67\cdot163$ and greater than $163$; existence follows from Dirichlet and the first such prime is effectively findable. The class-number-one theorem lists exactly the fields of discriminants $-3,-4,-7,-8,-11,-19,-43,-67,-163$. All split at $\ell_0$. If $\ell_0$ is exceptional then $K_{\ell_0}$ is inert there, so its ordinary class number exceeds one. The effective [same-class prime bound, R2118, (C)–(D)](../results/R2118-effective-same-class-primes-and-all-original-Cartan-depths.md) applied to this single field gives
$$
   \prod_{\{p:\ K_p=K_{\ell_0}\}}p^{h_p}\ll
      |\operatorname{disc}K_{\ell_0}|^{24}
               (\log(2|\operatorname{disc}K_{\ell_0}|))^{144}
          \ll(6R)^{C_0}
$$
for an effective absolute $C_0$, using (3). This proves (1) including the auxiliary prime if it is exceptional. The enhanced exponents $k_p$ in that same result are at most $2h_p$, so (1) also gives a bound of the stated polynomial shape for their product, by squaring.

[R1837](../results/R1837-original-Rankin-separation-and-all-Cartan-depth-product.md) gives the sharper exponent $1/2+\epsilon$ for $P(E)$ in terms of the support containing **every** pole as well as $U,R$. Here every pole whose order is a multiple of $\ell_0$ is deleted from the right of (1). In particular a hypothetical sequence with unbounded $P(E)$ must have unbounded $UR T_{\ell_0}$, even if all its retained pole orders and quadratic quotient fields vary. This is independent of integral level lowering or any individual Mordell rank test. The estimate retains a growing right side when the two positive supports or the auxiliary shallow pole support grow.