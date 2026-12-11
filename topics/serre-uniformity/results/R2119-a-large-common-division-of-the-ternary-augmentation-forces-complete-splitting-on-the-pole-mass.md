# A large common division of the ternary augmentation forces complete splitting on the pole mass

Let $p$ be a sufficiently large original exceptional prime with at least one true pole, $J=j(E)$, and take **any** weight-two trivial-character newform $f$ of exact level $3p^2$ with $w_{p^2}=+1$. Let $M=K_f$, $O=\mathcal O_M$ and $g=[M:\mathbf Q]$. Take the mixed quotient $\pi:J_Y\to A$ of $Y=X_0^{\rm ns}(3,p)$, composed if necessary with an isogeny so $O$ acts integrally as in [the split kernel calculation](R2119-scalar-frobenius-or-many-distinct-residue-kernels-on-the-split-binary-poles.md). Let $L$ be the original projective three-division field, of degree at most $24$. Label its four lines and let $y_i$ be the four corresponding points with their common original marking. For the forgetting map $r_3$ put
$$
             B_i=\pi([4y_i-r_3^* r_3(y_i)]),\qquad
                       H=\widehat h(B_1).
$$
Then $B_1,\ldots,B_4$ sum to zero, are permuted transitively and have no other $M$-relation modulo torsion, by [the whole-augmentation theorem](R2119-the-whole-augmentation-of-the-original-small-lines-on-each-individual-mixed-new-quotient.md). This includes both the $S_4$ case and the dihedral case. Use a fixed symmetric ample height on $A$. Take
$$
 \mathfrak s^{-1}=\{u\in M:\ uO B_i\subset A(L)/A(L)_{\rm tors}
                                      \text{ for every } i\},
 \quad N=\mathrm N\mathfrak s,\qquad
 \mu_q=\frac{-v_qJ}{3p}\log q
$$
at each true pole $q$. The inverse ideal is interpreted inside $A(L)\otimes\mathbf Q$. All constants below depend on the fixed modular and height data. We do not assume a lower bound for this saturation in general.

**Theorem.** Given $\epsilon>0$, once $N$ exceeds a threshold depending only on $\epsilon$ and the fixed data, the total mass $\sum\mu_q$ of primes not splitting completely in $L$ is at most $\epsilon h(J)$. On the completely split primes there exist ideals $\mathfrak d_q\mid\mathfrak s$, prime to $q$, with
$$
       \operatorname{Fr}_q=1\quad\text{on } A[\mathfrak d_q],\qquad
           \sum_{q\ {\rm split}}\mu_q\log\frac N{\mathrm N\mathfrak d_q}
                                    \le\epsilon h(J)\log N .        \tag{1}
$$
In particular $\mathfrak d_q^2\mid(q+1-a_q(f))$. The complete splitting assertion requires no prior condition on the permutation sign at the true poles. It implies $q\equiv1\bmod 3$ and $3p\mid-v_q J$ outside the indicated exceptional mass by the three-line Tate description.

## 1. The curve and the three independent maps

Use the curve $C$ with the given normalizer level at $p$ and all four labels ordered at three. Take one geometric component over $E_0=\mathbf Q(\zeta_3)$, choosing a compatible initial ordering. Indeed the permutation group of the four labels is $\mathrm{PGL}_2(\mathbf F_3)=S_4$, and the geometric group on the labels is $\mathrm{PSL}_2(\mathbf F_3)=A_4$ by the determinant modulo squares. This gives the two components over $E_0$, independent of the normalizer level by the Chinese remainder theorem on $\mathrm{SL}_2$. The field $L$ contains $E_0$ by the same determinant. Each label map to $Y$ is defined on $C$, and the $B_i$ are maps there with zero sum. They take torsion values on cusps by Manin–Drinfeld. Choose $c>0$ killing these values and $t>0$ killing torsion of $A$ in degree at most $24$, possible by Northcott. Set $U_i=tc B_i$ as maps, $1\le i\le 3$, with the same notation for their values at the actual point $x\in C(L)$ when the argument is shown.

We need the surjection $J_C\to A^3$ induced by $(U_1,U_2,U_3)$. First $\operatorname{End}^0_{E_0}(A)=M$. The proof of [the centralizer calculation, §1](R2119-transcendence-of-the-two-cubic-logarithm-directions-at-every-coefficient-embedding.md) works here with Steinberg at three in place of two. Explicitly choose an auxiliary Tate prime away from $3p$. Each two-dimensional coefficient summand stays absolutely irreducible over $E_0$, since two distinct conjugate stable lines would diagonalize the restriction contrary to persistent unipotent inertia at three. If two restrictions were isomorphic they would be twists by a character of $\operatorname{Gal}(E_0/\mathbf Q)$, by the one-dimensional intertwining space. The nontrivial twist ramifies at three, impossible for two Steinberg systems with unramified central character and trivial semisimplified inertia there. The untwisted good traces distinguish the embeddings. Schur's lemma and the Tate-module injection give the assertion. Thus $A$ is $E_0$-simple. A proper image of the Jacobian would give a nonzero $M$-linear combination of the maps constant after clearing denominators by complete reducibility over $E_0$. Its value at a cusp is zero and its value at $x$ cannot be torsion by independence. This proves surjectivity, in particular after geometric base change.

All maps have good models at the true poles by the prime-to-residue-characteristic levels and the Néron property. Choose a place above each $q$. At that place $x$ meets a cusp of $C$ to depth
$$
                        b_q=-v_q J/(3p),
$$
since the labeled Tate chart has width $3p$. In particular $U_i(x)$ are zero modulo that depth. The cusp field is unramified at $q$. We have $H\ll_A1+h(J)$ by comparison of heights on this fixed curve. Also $N\ll_A H^{g/2}$ by Minkowski on $\mathfrak s^{-1}$ and the uniform positive lower height of a nontorsion point in degree at most $24$, as in [the saturation estimate](R2119-two-simultaneous-hecke-divisibilities-from-one-binary-saturation-ideal-on-the-true-poles.md).

## 2. An additive test on the whole exterior square

Write $\mathcal D=\mathfrak s^{-1}/O$. For $u\in\mathfrak s^{-1}$ let $Z_i(u)$ be $tc$ times any representative of $uB_i$ in $A(L)$. These are $O$-linear, $Z_i(1)=U_i(x)$, and all four transform by the actual label permutations, with zero sum. Their reductions factor through $\mathcal D$. Choose $0\ne\alpha\in\mathfrak s$ with $(\alpha)=\mathfrak s\mathfrak h$ and $r=\mathrm N\mathfrak h\le\sqrt{D_M}$ by Minkowski, where $D_M$ is the field discriminant. Put
$$
                   P_i=Z_i(r/\alpha),\qquad
                         \alpha P_i=rU_i(x).
$$
Let $\Gamma=\mathbf Z^4/\mathbf Z(1,1,1,1)$ with the four permutation classes $e_i$, taking the first three as basis. On $\mathcal D\otimes_{\mathbf Z}\bigwedge^2\Gamma$ use the character
$$
     \chi_q\left(\sum_{i<j}\xi_{ij}e_i\wedge e_j\right)
         =\prod_{1\le i<j\le3}
                e_\alpha((\alpha\xi_{ij})\overline P_i,\overline P_j),
                                                                    \tag{2}
$$
where $e_\alpha$ is the squared polarized pairing of [the Poincaré bound, §3](R2119-small-division-points-and-the-total-pole-mass-with-trivial-poincare-pairing.md). Use arbitrary lifts of the three entries in $\mathfrak s^{-1}$. Integrality, balance, alternation and independence of the lifts follow from that calculation. In particular for any local Galois element $\sigma$, acting on the permutation lattice, $\chi_q(\sigma v)=\sigma\chi_q(v)$, since $O$ acts over $\mathbf Q$, the polarization is rational and the reductions of the $P_i$ have exactly the given permutation law.

For every element $v$ of this source of additive order $n$ write $d_q(v)=\operatorname{ord}(\chi_q(v))\mid n$. We claim the uniform estimate
$$
            \sum_q\mu_q\log(n/d_q(v))=o_A(h(J)\log n)
                    \qquad(n\text{ large}).                       \tag{3}
$$
For the proof take any nonzero lifted alternating matrix $\xi$ of entries in $\mathfrak s^{-1}$ and put $\beta_{ij}=\alpha\xi_{ij}$, extended skew-symmetrically with zero diagonal. Form the three parameters
$$
                           T_j=\sum_{i=1}^3\beta_{ij}P_i .
$$
At least one is nontorsion by independence, and their heights sum to $O_A(\|\xi\|_\infty^2 H)$ with the norm over all entries and all real embeddings. Use the degree-zero bundle on $C$
$$
                \mathcal L_T(y)=
                    \bigotimes_{j=1}^3\mathscr P(T_j,rU_j(y))^{\otimes2}.
$$
It is nontorsion since the dual of $J_C\to A^3$ has finite kernel and the polarization is an isogeny. At $x$ the factors from each pair of indices provide the norm-one comparison between
$$
             \mathscr P(\beta_{ij}P_i,\alpha P_j)
                     \quad\text{and}\quad
             \mathscr P(\alpha P_i,\beta_{ij} P_j)
$$
after squaring, by moving $\alpha$ in one direction and $\beta_{ij}$ in the other. This is the same rigidified comparison as for two rows. Modulo depth $b_q$ the $\beta_{ij}$ move is trivial under the rigidifications because $\alpha P_i=0$ there. Consequently on reduction the resulting vector equals (2) up to inversion, and modulo the given depth it is killed by $|\mathrm N\alpha|$. If (2) is one it meets the rigidified vector at the cusp to depth at least $b_q-v_q(|\mathrm N\alpha|)$ when positive, by the principal-unit logarithm since $24<q-1$.

The line-bundle lemma of the Poincaré bound applies unchanged with $A^3$ as the abelian variety, $(T_1,T_2,T_3)$ as first parameter, the second parameter zero, and map $(rU_1,rU_2,rU_3)$. In its proof replace degree six by $24$ and take the coefficient field to contain $E_0$. Only boundedly many $r$ occur. We get
$$
       \sum_{\chi_q(v)=1}\mu_q
          \le\epsilon h(J)+C_\epsilon(1+\|\xi\|_\infty^2 H)
                               +\log(\sqrt{D_M}N).                 \tag{4}
$$
For each prime power $\ell^a\mid n$, the loss condition $\ell^a\mid n/d_q(v)$ means that $\chi_q$ kills the cyclic subgroup generated by $(n/\ell^a)v$. Its inverse image in $(\mathfrak s^{-1})^3$ has covolume $D_M^{3/2}/\ell^a$. Use a nonzero vector of sup norm at most $D_M^{1/(2g)}\ell^{-a/(3g)}$ by Minkowski. This vector is nonintegral when the bound is less than one. For $\ell^a>B$ apply (4) to this vector and multiply by $\log\ell$. Their weights sum to at most $\log n$. The remaining prime powers give $O_{B,M}(h(J))$ using $\sum_q\mu_q\le h(J)/(3p)$. First choose $\epsilon$ small, then $B$ large and finally $n$ large, using the height bounds of §1. This proves (3).

## 3. Detecting all nonidentity permutations

Take $\xi_0\in\mathcal D$ of maximal order $n$, so $n\ge N^{1/g}$ since $\mathcal D$ is generated by at most $g$ elements. For each nonidentity permutation $\sigma\in S_4$ there are fixed integral wedges $u_\sigma,v_\sigma\in\bigwedge^2\Gamma$ such that
$$
            u_\sigma\ne0,\quad \sigma u_\sigma=u_\sigma,\qquad
                         (\sigma-1)v_\sigma\ne0 .
$$
Indeed a finite-order real three by three matrix has an eigenvalue one on its exterior square: either it has a nonreal conjugate pair with product one, or two equal eigenvalues among $\pm1$. Rationality gives an integral invariant. The action on the exterior square cannot be the identity, since that would make the original action scalar $\pm1$, neither possible for a nonidentity permutation on this augmentation lattice. The latter follows from the standard trace, number of fixed letters minus one.

Any fixed nonzero integral wedge $w$ gives an element $\xi_0 w$ of order between $n/O_w(1)$ and $n$, by any nonzero coordinate. Thus (3) gives
$$
             \sum_q\mu_q\log(n/d_q(\xi_0 w))=o_A(h(J)\log n)
$$
for each of the finitely many nonzero wedges needed here, using the total mass bound to absorb the bounded difference. If $\sigma$ occurs in the inertia group at a prime then $\chi_q(\xi_0(\sigma-1)v_\sigma)=1$ by equivariance. These primes have negligible mass by the preceding estimate. If $\sigma$ occurs as a Frobenius permutation then
$$
         d_q(\xi_0u_\sigma)\mid\gcd(n,q-1),\qquad
         d_q(\xi_0(\sigma-1)v_\sigma)\mid n/\gcd(n,q-1).
$$
Indeed the invariant has value fixed by Frobenius and the difference has value a $(q-1)$-st power in a group killed by $n$. Their product of orders is at most $n$, so the sum of the two logarithmic losses is at least $\log n$. This proves the asserted mass bound for every nonidentity permutation. The argument uses the presence of three independent rows, since a plane can have exterior square equal just to a nontrivial sign.

## 4. Two rows after splitting

On the split set use $B_1,B_2$ alone with the same denominator ideal $\mathfrak s$. The pair map of the Jacobian is still surjective, giving non-torsion of the corresponding line bundle for each nonzero test. At each pole use the length of the kernel of the reduction map on $\mathcal D^2$ and truncate each local length at $v_{\mathfrak l}(\mathfrak s)$, giving the ideal $\mathfrak b_q$ of the Poincaré bound. Its proof of the common-divisor estimate applies using the two maps $U_1,U_2$ and the same replacements of degree and base field as above. For every $\mathfrak a\mid\mathfrak s$ this gives
$$
        \sum_{\mathfrak a\mid\mathfrak b_q}\mu_q
            \le\epsilon' h(J)+
              C_{\epsilon'}(1+H/(\mathrm N\mathfrak a)^{2/g})
                        +\log(\sqrt{D_M}\,\mathrm N\mathfrak a).
$$
The proof uses only the inclusions of the given denominator ideal in the two point lattices, so no maximality for the chosen pair is required. Summing with the prime-power weights as in §4 there yields $\sum_q\mu_q\log\mathrm N\mathfrak b_q=o_A(h(J)\log N)$. The Smith calculation gives (1) with $\mathfrak d_q=\mathfrak s/\mathfrak b_q$. This does not give a lower bound on the common saturation or a uniform threshold as the modular quotient varies.
