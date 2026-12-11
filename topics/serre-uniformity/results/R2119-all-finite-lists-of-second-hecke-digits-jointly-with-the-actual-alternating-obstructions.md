# All finite lists of second Hecke digits jointly with the actual alternating obstructions

Use the hypotheses of [the uniform matrix theorem](R2119-uniform-alternating-lift-matrices-and-visible-nondivisible-sha-in-a-fixed-field.md), with $H,W,g,d,X,M,T_t,B_t,K_p$ as there. We can also take a finite list of pairwise distinct orthogonal types satisfying the spectral condition, as in [the simultaneous theorem](R2119-simultaneous-visible-sha-and-rank-exclusion-over-many-preselected-fields.md). Fix any compatible Frobenius class in $H K_p$ and keep $q_p(t)\ne0$. Let $\mathcal L$ be an arbitrary finite set of rational primes other than $p$. Omit the finite set $t\in\mathcal L$.

Write $F_\ell$ for arithmetic Frobenius on $M$ at $\ell$ and define the actual second digit
$$
              b_\ell(t)=\frac{a_\ell(f_t)-(1+\ell)}p\bmod p,
$$
using the trace on the fundamental lattice $T_t$ at the receiving level. Write $\mathcal L_*$ for the primes in $\mathcal L$ for which $F_\ell$ is nonscalar.

**Theorem.** If $F_\ell$ is scalar, $b_\ell(t)=0$ identically. The tuple $(b_\ell(t))_{\ell\in\mathcal L_*}$ is uniform on $\mathbf F_p^{\mathcal L_*}$, independently of the alternating matrices. Thus any compatible prescription of the digits and the matrices has relative natural density
$$
                p^{-|\mathcal L_*|-\sum_i\binom{\dim X_i}{2}} .
$$
There is no restriction on how large the finite list is or on the splitting of these primes in $H$. In particular the even-dimensional rank exclusion and visible classes persist with their original relative proportions under any such digit prescription.

## 1. The local trace calculation

Choose $e$ generating the rational line $C$ in $M$, pairing $\langle\, ,\,\rangle$ and quotient map $m\mapsto\langle e,m\rangle\in\mu_p$. For two distinct receiving primes write
$$
 x=(\rho_t\rho_u^{-1}-1)/p\bmod p,\quad
 x_{21}=\Lambda_p([t]/q_p(t)-[u]/q_p(u))
                      \quad\text{in }H^1(\mathbf Q,\mu_p)
$$
with $\Lambda_p\ne0$, as in [the local second-layer theorem](R2119-a-fixed-frobenius-test-for-the-local-second-layer-at-every-auxiliary-level.md). We can take $x_p=0$ since the strict local isomorphism holds. The trace difference of interest is
$$
        b_\ell(t)-b_\ell(u)=
              \operatorname{tr}\big(x(\mathrm{Frob}_\ell)F_\ell\big).       \tag{1}
$$
Here $x$ is trace zero by the fixed determinant. All actions at $\ell$ on the two lattices are unramified.

First let $\ell\not\equiv1\bmod p$. Split $M$ at $\ell$ in the two eigenspaces with $e$ first. Write $h_\ell$ for the first diagonal entry of $x(\mathrm{Frob}_\ell)$. Then (1) is $(1-\ell)h_\ell$. The unramified class of $x$ has a diagonal representative, since the off-diagonal weights are nontrivial. This includes $\ell\equiv-1\bmod p$.

For $\ell\equiv1\bmod p$, $F_\ell$ is either the identity or $\left(\begin{smallmatrix}1&c_\ell\\0&1\end{smallmatrix}\right)$ with $c_\ell\ne0$. In the first case $\det(1-\rho_t(\mathrm{Frob}_\ell))$ vanishes modulo $p^2$ since the matrix inside is zero modulo $p$. This gives $b_\ell(t)=0$. In the second case (1) equals
$$
             c_\ell\Lambda_p
       \left(\frac{\chi_\ell(t)}{q_p(t)}-\frac{\chi_\ell(u)}{q_p(u)}\right),  \tag{2}
$$
where, in the same local basis, $\chi_\ell(v)$ is the unramified Kummer value of a unit $v$ on arithmetic Frobenius at $\ell$. With $\mu_p$ trivial locally, this is the surjective character of $\mathbf F_\ell^\times$ represented by $v^{(\ell-1)/p}$, using a fixed identification of the local roots. Thus its variation in $t$ uses the cyclic degree $p$ subfield of $\mathbf Q(\zeta_\ell)$.

## 2. Global comparison for the other digits

For $v=p$ or $v\in\mathcal L$ with $v\not\equiv1\bmod p$, choose a cocycle $Z_v$ in $M$ lifting $[v]$, unramified at finite primes outside $p,v$. At $p$ use the very cocycle of the local second-layer theorem (suppressing the tensor $e$). For $v\ne p$ existence follows in the same way: the obstruction belongs to $H^2(G_{\mathbf Q,\{p,v\}},\mathbf F_p)=0$. Indeed $H^2$ for just $p$ vanishes by Kronecker–Weber and Euler characteristic, and the localization term $H^1(\mathbf F_v,\mathbf F_p(-1))$ vanishes because $v\ne1\bmod p$. Ramification at infinity is allowed throughout.

Let $C_v(t)$ denote the coefficient on $e$ of the unramified class of $Z_v$ at $t$, projecting along the other Frobenius eigenspace. Thus this is the value in $M/(F_t-1)M=\mathbf F_p e$. It does not depend on the Frobenius representative, since $e$ is fixed and coboundaries project to zero.

For $\ell\not\equiv1\bmod p$ pair $x e\in Z^1(\mathbf Q,M)$ with $Z_\ell$ by the alternating pairing. Its global cup product has reciprocity sum zero. At $p$ the first cocycle is zero. At $\ell$ its class is $h_\ell e$ in unramified coordinates so the invariant is $h_\ell$, with convention that unramified Frobenius value one cupped first with the uniformizer gives invariant one in $\mathbf F_p$. At $t$ use the unramified representative $C_\ell(t)e$ for the second cocycle. The pairing with $e$ in the second slot is minus the quotient coordinate, and interchanging Kummer and unramified factors adds another minus. This gives $\Lambda_p C_\ell(t)/q_p(t)$, with the corresponding negative contribution at $u$. All other terms vanish. Consequently
$$
        h_\ell=-\Lambda_p
            \left(\frac{C_\ell(t)}{q_p(t)}
                             -\frac{C_\ell(u)}{q_p(u)}\right).       \tag{3}
$$

## 3. Independence including the local data at p

In fact before conditioning on the extra cocycle $Z_p$, vary Frobenius above
$$
                      K=H\,\mathbf Q(M,\zeta_{p^2}).
$$
Over $K$ the Kummer characters of the distinct rational primes $v$ used for $Z_v$ are independent. They are independent already over $\mathbf Q(\zeta_p)$ by valuations, including the ramification index $p-1$ at $p$. The Galois group of $K$ over $\mathbf Q(\zeta_p)$ has no cyclotomic quotient as module under conjugation. In detail the $H$ factor has order prime to $p$, the unipotent part for $M$ has weight $-1$, and the new cyclotomic layer has weight zero. These last two lines have distinct characters, and neither is of weight one. This also proves independence if considered in their compositum.

The simultaneous translations of the $Z_v$ over $K$ therefore project onto all quotient coordinates. They fill all of $M^{\#\{v\}}$: the image is a vector subspace stable under conjugation, and applying a nonidentity unipotent minus one gives every tuple of $C$ coordinates. The degree $p$ cyclotomic fields used in (2) are linearly disjoint from this whole extension over $K$ and from each other there. Indeed at each corresponding $\ell$ the other fields have ramification index prime to $p$ (only $H$ may ramify there), whereas that cyclic field is totally ramified of degree $p$. Successive adjunction proves the assertion.

Thus at fixed Frobenius element on $K$ the $\chi_\ell$ and $C_v$ vary independently and uniformly; one may even fix the entire value of $Z_p$ when varying the others. Together with (1)–(3) this proves the digit statement on each prescribed class in $H K_p$, by ordinary Chebotarev. The invariance under conjugacy permits counting elements of the finite group directly.

There is also an independent local parameter if only the class on $K$ is fixed. Without imposing equality of $Z_p$, the local second-layer proof first makes $x_p$ upper triangular with unramified first diagonal $h_p$. Pairing with $Z_p$ as in Section 2 gives
$$
        h_p(\mathrm{Frob}_p)=-\Lambda_p
           \left(C_p(t)/q_p(t)-C_p(u)/q_p(u)\right).
$$
Consequently for any $\sigma\in G_{\mathbf Q_p}$ one has
$$
 \frac{\operatorname{tr}\rho_t(\sigma)-\operatorname{tr}\rho_u(\sigma)}p
   =(1-\bar\chi(\sigma))\,\operatorname{ord}_{\rm unr}(\sigma)
                        \,h_p(\mathrm{Frob}_p)\pmod p ,
$$
where $\operatorname{ord}_{\rm unr}$ sends arithmetic Frobenius to one modulo $p$. Thus a single such digit for a lift of Frobenius with nontrivial residual cyclotomic character is uniform independently of all the listed away-from-$p$ digits on this larger set of primes. This statement is about Galois traces on the local group.

## 4. Conditioning the alternating forms

Enlarge the finite group in the proof of the uniform matrix theorem by all the data used here. The commutators there are commutators of elements over $H\mathbf Q(M)$. They are trivial on the extra cyclotomic fields by abelianity. Every $Z_v$ is additive on the latter kernel of the action on $H,M$, and hence also zero on those commutators. Thus all the translations independently changing the upper triangular entries of the alternating forms preserve the digit data exactly. They exist on the enlarged group by lifting the two inputs of each commutator. The same applies for several distinct types by the simultaneous theorem, since the translation spaces for distinct nontrivial simple $G$-types split there. The uniformity proof therefore applies on each digit fiber, proving the joint density and the assertion on visibility.
