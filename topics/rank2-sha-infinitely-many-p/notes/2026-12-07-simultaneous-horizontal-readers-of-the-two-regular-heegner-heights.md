# Simultaneous horizontal readers of the two regular Heegner heights

Keep the curve, field, actual points, Weil pairing and signs of the [unsquared regular-prime formula](2026-12-07-the-exact-unsquared-heegner-height-at-a-regular-inert-prime.md). Fix a sufficiently large prime $p$, $q=p^j$, $R=\mathbf Z/q$, and write $z_i,z_-$ for Kummer cocycles of $P_i,P_-$ with coefficients in $T=E[q]$, $i=1,2$. For every $(u_1,u_2)\in R^2$ there is a positive-density set of rational inert primes $d$, with
$$
 d\equiv-1\bmod q,\qquad a_d\equiv 2-2^{-1}\bmod q ,
$$
for which, with a choice of generator of the actual $d+1$ circle,
$$
              h_d(P_i,P_-)=u_i\quad(i=1,2).
\tag{1}
$$
With an unprescribed generator the assertion is up to one common unit. In particular actual regular conductors read the full content of the integral scalar at every fixed study prime and depth. One can take the prime set positive after removing any prescribed finite set. This does not assert uniformity as $p,j$ vary.

## Finite governing data

Let $S$ contain the primes of $K$ over $7,389,p$ and the archimedean place. The three Kummers are unramified off $S$. Fix complex conjugation $c$ and choose division points for which $cR_i=R_i$, $cR_-=-R_-$: the discrepancy of any division point lies in the appropriate opposite eigenspace of $T$, and is removed by dividing that discrepancy by $2$ in $T$. Thus $z_i(cgc^{-1})=c z_i(g)$ and $z_-(cgc^{-1})=-c z_-(g)$. In additive notation for the Weil pairing $e$, choose continuous normalized cochains
$$
                      db_i=z_i\cup_e z_- \quad (i=1,2)
\tag{2}
$$
on $G_{K,S}$. For existence, both classes locally are point Kummers and hence pair to zero in local degree two. The kernel of localization in $H^2(G_{K,S},\mu_q)$ is dual by finite Poitou–Tate to the kernel for $H^1(G_{K,S},R)$ at $S$. A character in the latter kernel gives an everywhere unramified abelian extension, trivial since $h_K=1$. We may average the cochains to ensure $b_i(cgc^{-1})=-c b_i(g)$. The group data are finite: in addition to their linear and point-translation coordinates record $b_1,b_2$ with multiplication
$$
 b_i(gh)=b_i(g)+g b_i(h)-e(z_i(g),g z_-(h)).
\tag{3}
$$
The rule is associative by bilinearity. The chosen covariance adds $c$ to this finite quotient over $\mathbf Q$. On a pure central coordinate the action is cyclotomic over $K$ and is the negative of cyclotomic on the coset of $c$.

For each split rational prime below $S$ choose a generator $\pi_s$ of one of the two primes, and put $\gamma_s=\pi_s/\bar\pi_s$. Adjoin its $q$th roots and $\mu_q$ to $K$. This field is Galois over $\mathbf Q$, and over $K(\mu_q)$ its Galois group is an abelian group of exponent dividing $q$. The intersection with $K(E[q])$ is $K(\mu_q)$, since the latter linear group over $K(\mu_q)$ is $\mathrm{SL}_2(R)$, which is perfect for $p\ge5$. Indeed elementary upper and lower transvections generate it over this local ring and each is a commutator with a diagonal element $\operatorname{diag}(s,s^{-1})$ with $s^2-1$ a unit. Full $\mathrm{GL}_2(R)$ over $K$ for all our $p$ follows from the open image of this fixed non-CM curve and deleting finitely many primes.

Over $K(E[q])$ the joint translations on the three division points fill $T^3$. For clarity, an $R/p$-linear relation among their restricted mod-$p$ Kummers would inflate from the linear group; its $H^1$ on $E[p]$ vanishes by the central scalar $2$ and Sah's lemma. Independence of the three actual points modulo $p$ for large $p$ excludes such a relation. The $\mathrm{GL}_2$-stable image in $E[p]^3$ must then be full: the group algebra on the natural representation contains all matrix units, so every submodule is $E[p]\otimes W$ for a coefficient subspace $W$. Reduction of the $q$-division cocycles gives these very mod-$p$ Kummers and Nakayama gives fullness at depth $j$. This fullness persists after adjoining the radicals. A common quotient of the translation group and the radical group, over the linear field, is acted on by the central matrix $2I$ as $2$ on the former and as $4$ on the latter (the $\gamma_s$ lie in $K$). The diagonal action is independent of lifts because these groups are abelian. The quotient is therefore killed by $2$, and is trivial.

Choose a rational Frobenius specification $g$ above $c|_K$, with linear matrix $\operatorname{diag}(2,-2^{-1})$ in a $c$-eigenbasis and with the exact action of $c$ on the radical field. The matching cyclotomic determinant is $-1$, so the disjointness just established permits this. Adjust the translations, preserving both conditions, to have $gR_i=R_i$, $gR_-=-R_-$. Hence $z_i(g^2)=z_-(g^2)=0$. For elements in the kernel of the linear and radical actions with prescribed translations, (3) makes their commutator a pure center, whose $i$th coordinate is
$$
          -e(x_i,y'_-)+e(y_i,x'_-)
$$
where the two translation triples are $(x_1,x_2,x'_-)$ and $(y_1,y_2,y'_-)$. Taking $x'_-=y_i=0$, one primitive $y'_-$ and arbitrary $x_i$, gives all of $\mu_q^2$. The chosen $g$ acts on this center by $(-1)\det g=1$. Multiplying $g$ by such a commutator varies the two $b_i(g^2)$ by twice any prescribed central vector and leaves its given actions unchanged. Thus these two values can be prescribed arbitrarily. Chebotarev supplies a positive-density set of rational $d$ realizing the class of the resulting $g$. We can choose the prime in the finite governing field so that its arithmetic Frobenius is exactly $g$.

At each such $d$, the ring-class character $\chi=\chi_d$ of the preceding formula is locally zero at $S$. At a split $s$ its Artin class in the inert ring-class circle is represented, under the quotient $\mathbf F_{d^2}^\times/\mathbf F_d^\times\simeq\mathbf F_{d^2}^{\,1}$, by $\gamma_s$ or its inverse. A $q$th root of $\gamma_s$ of complex absolute value one is carried by $c$ to its inverse. Its reduction therefore lies in $\mathbf F_{d^2}^{\,1}$, so the Artin class is a $q$th power. An inert prime in $S$ has a rational generator and the class of a ramified prime has order at most two. The extension is unramified at these places. These facts give the assertion on all their decomposition groups.

## Local evaluation of the actual height

Represent a global plus lift of $z_i$ for the regular height by $(z_i,x')$, with $dx'=-\chi\cup z_i$, and at each place choose an induced finite plus lift $(z_i,x'_v)$. Representatives with the specified first cocycle are reached by adding a coboundary. Subtracting the finite lift in the cup against the locally finite minus lift of $P_-$ gives the sum of invariants of $(x'-x'_v)\cup_e z_-$. The global two-cochain
$$
                    x'\cup_e z_- -\chi\cup b_i
$$
is closed by (2) and the cochain product rule. Global reciprocity makes its sum of local invariants zero. Hence the height is the sum of the local invariants of $\chi\cup b_i-x'_v\cup_e z_-$, using the fixed $\iota_q$.

At $S$ take $x'_v=0$. This is an induced finite lift even if the local extension itself is nontrivial. Choose a norm-preimage of the finite point at one prime upstairs and use the identity coset for this prime. All labels in its local decomposition group have trivial $\chi$ and map to $1$ in the dual-number quotient. The resulting cohomology class is thus exactly the augmentation norm with zero linear coefficient. Away from $S,d$ the chosen Kummers and $b_i$ are unramified. There one can use unramified induced finite lifts at good reduction away from $p$; the resulting unramified degree-two class is zero. At $d$, both Kummers are literally zero as cochains on the decomposition group: they are unramified and vanish on $g^2$. We obtain
$$
               h_d(P_i,P_-)=\iota_q\operatorname{inv}_{K_d}
                                      (\chi_d\cup b_i|_{K_d}).
\tag{4}
$$
Here $b_i$ restricts to an unramified $\mu_q$-character with value $b_i(g^2)$ at arithmetic Frobenius. The restriction of $\chi_d$ to the local inertia group is onto $R$ since $K[d]/K$ is totally ramified there. The pairing of this generator with unramified $H^1(K_d,\mu_q)$ is an isomorphism to $R$, by finite local duality (or the tame symbol). Its normalization is the same in the two coordinates. Prescribe the two central coordinates in a fixed primitive basis of $\mu_q$. The common unit in (4) can be absorbed in the choice of $\sigma_d$, since $(\mathbf Z/(d+1))^\times\to R^\times$ is onto. This proves (1).

In particular with $(u_1,u_2)=(1,0)$ the original point satisfies $v_d=a_d\mu_pP_2$ modulo $q$ at positive density; $(0,1)$ isolates $-a_d\mu_pP_1$. This gives no lower bound for $|\mu_p|_p$ as $p$ varies. The [earlier old non-core calculation](../results/R1084-genuine-first-bockstein-on-the-old-noncore-cyclic-field.md) also uses central commutators. Here both entries are fixed rational points, the primes have prime-to-$p$ quadratic residue point group, and (4) evaluates the signed height occurring in the actual unsquared Heegner identity.