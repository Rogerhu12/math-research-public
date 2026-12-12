# R2631 — The empty-or-cofinite exterior prime dichotomy for the complete original first wild character and the single finite group of exceptions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-empty-or-cofinite-exterior-prime-dichotomy-for-the-complete-original-first-wild-character-and-the-single-finite-group-of-exceptions.md)。以下保留全部证明正文。

# The empty-or-cofinite exterior prime dichotomy for the complete original first wild character and the single finite group of exceptions

Fix a sufficiently large split study prime $p$ of $K=\mathbf Q(\sqrt{-3})$, let $A:y^2=x^3+225$, and let $D/K$ be the first anticyclotomic layer of degree $p$ and conductor $p^2$. Write $C=\operatorname{Gal}(D/K)$, $e_C=p^{-1}\sum_{g\in C}g$, and
$$
              X_p=\ker\bigl(N:\operatorname{Res}_{D/K}A\to A\bigr).
$$
Over the algebraic closure this kernel is the connected kernel of addition of $p$ copies of $A$. For each good split exterior prime $\ell\ge7$, $\ell\ne p$, and either $\lambda\mid\ell$, let $M_\lambda=K(A[\lambda])$, $B_\lambda=M_\lambda D$, $H_\lambda=\operatorname{Gal}(M_\lambda/K)$, and $\theta_\lambda$ its actual character on $A[\lambda]$. Put
$$
 d_{\ell,\lambda}=\dim_{\mathbf F_\ell}
   (1-e_C)e_{\theta_\lambda}
                    \bigl(\operatorname{Cl}(B_\lambda)/\ell\bigr).
$$
For this fixed study prime exactly one of the following alternatives holds.

* If the original first pure wild central value vanishes, **every** exterior $\ell$ above, at **both** choices of $\lambda$, has a nonzero actual $\theta_\lambda\eta$ class component for **every** nontrivial angular character $\eta$ of $C$. In particular $d_{\ell,\lambda}\ge p-1$.
* If that central value is nonzero, the actual $\theta_\lambda\eta$ components are **all zero for all but finitely many** exterior $\ell$, simultaneously for both orientations and every $\eta\ne1$. More precisely $\Sha(X_p/K)$ is finite and
$$
     \prod_{\substack{\ell\ge7\ {\rm split}\\\ell\ne p}}
                     \ell^{\,d_{\ell,\lambda}+d_{\ell,\bar\lambda}}
                         \ \mid\ \#\Sha(X_p/K).                       \tag{1}
$$
At every exterior prime outside this fixed finite order the [single full-conductor Robert unit](../notes/2026-12-12-one-full-conductor-robert-unit-for-all-first-wild-class-lengths-and-its-sharp-height-exponent.md) generates all these genuine unit components integrally.

Thus finding one exterior prime with any missing original class character is equivalent to the existence of a cofinite set having every original character missing. The alternative uses the full ordinary class group and holds without an ordering condition between the two primes.

## The strict kernel over the first layer

For clarity identify $A[\lambda]$ with the one-dimensional $\mathbf F_\ell$-space of character $\theta_\lambda$. There is a natural $C$-equivariant identification
$$
 \operatorname{Hom}_{\mathbf F_\ell[H_\lambda]}
     \bigl(\operatorname{Cl}(B_\lambda)/\ell,A[\lambda]\bigr)
  =
 \ker\left(\operatorname{Sel}_\lambda(A/D)
      \longrightarrow \bigoplus_{v\mid\lambda}A(D_v)/\lambda A(D_v)\right).
                                                                    \tag{2}
$$
The ideal $\lambda$ is principal; the local quotient denotes the cokernel of any generator. Since $D/K$ is totally ramified at the study primes and the old torsion field is unramified there, $[B_\lambda:D]=[M_\lambda:K]=\ell-1$. Restriction identifies global cohomology over $D$ with $H_\lambda$-equivariant homomorphisms on $G_{B_\lambda}$ by inflation-restriction. Class field theory selects on the left of (2) precisely those homomorphisms which are unramified at every finite place.

At any finite place $v$ of $D$ at which inertia acts nontrivially on $A[\lambda]$, an everywhere-unramified homomorphism over $B_\lambda$ has **zero local restriction**. Indeed an inertia lift carrying a nontrivial scalar acts trivially on the unramified quotient of the local absolute Galois group of $B_\lambda$, forcing the equivariant homomorphism to vanish there. The reverse implication from zero over $D_v$ is immediate, and restriction back to $B_{\lambda,w}$ is injective on the local cohomology of $D_v$ since its relative degree is prime to $\ell$.

At $v\mid\lambda$, the extension $D_v/K_\lambda$ is unramified, and the connected ordinary line has surjective tame inertia. This imposes exactly the strictly zero condition in (2). At $v\mid\bar\lambda$, the $\lambda$-isogeny extends to a finite étale isogeny of the good abelian scheme. The finite Kummer condition there equals unramified cohomology. Indeed the finite étale torsor of division points extends over the valuation ring, and conversely Lang's theorem on the special fiber and Hensel lifting identify its étale kernel cohomology with the full cokernel on integral points. Restriction to the unramified extension $B_{\lambda,w}/D_v$ preserves and detects unramifiedness. No condition on $A(\mathbf F_{\ell^p})[\lambda]$ is needed.

At every other good place, including the study primes, the prime-to-residue-characteristic good-reduction Kummer condition is again unramified, and the torsion extension is unramified. At $2,3,5$ the place of $K$ is fixed under complex conjugation and unramified in $D/K$, so its Frobenius in the odd anticyclotomic group is trivial. The curve has additive potentially good reduction there; the discriminant valuations over $K$ are respectively $4,14,4$ modulo $12$. Both CM lines have nontrivial inertia, since their characters on inertia are inverse, their finite inertia eigenvalues lie in $\mu_6$, and trivial inertia would imply good reduction. Reduction at $\ell\ge7$ preserves this nontriviality. The local isogeny cokernel is zero: the additive smooth identity component, formal group and component group of order at most four all have order or pro-order prime to $\ell$. These descriptions prove (2) in both directions.

At the connected places, the target of (2) is a single regular $\mathbf F_\ell[C]$-module. In an unramified completion $D_v/K_\lambda$ of degree $f\mid p$, the CM formal group occupies the local $\lambda$ direction. Its uniformizer is $\ell$ up to a unit on this line, and the $\ell$-adic logarithm on the first formal neighborhood identifies the lattice with the maximal ideal, since $\ell\ge7$ and absolute ramification index is one. Reduction-group contributions at the connected isogeny vanish: its special-fiber kernel is connected and has no geometric points, so this isogeny induces bijections on residue-field points. The quotient is the additive residue module of dimension $f$, regular for the decomposition group by the normal basis theorem. Inducing over all the places gives the assertion.

If the first central value vanishes, the [first wild corank gap](../notes/2026-12-12-integral-mordell-weil-stabilization-at-the-first-ordinary-anticyclotomic-layer-and-a-gap-for-every-exterior-selmer-corank.md) gives at least two copies of each nontrivial angular character in the residual $\lambda$-Selmer module. This follows from the rank-zero converse of [Burungale and Tian, Theorem 3.1](https://arxiv.org/html/2506.03465v2#S3.SS1), odd-prime parity, and reduction of a full lattice in the divisible Selmer group. Since $\ell\ne p$, angular idempotents remain integral. The localization in (2) can remove at most one copy of each. The Hom in (2) dualizes the angular character and selects the actual $\theta_\lambda$ on the class group. Inverses permute all the nontrivial angular characters. This proves the first alternative at every exterior prime in the statement.

## The finite group containing all exceptions

If one first pure wild central value is nonzero, all its Galois conjugates are nonzero. The trace-zero factor has $X_p(K)$ and $\Sha(X_p/K)$ finite. To recall the descent, the permutation representation for the reflection subfield of $D/\mathbf Q$ decomposes into the trivial representation and the primitive two-dimensional dihedral factors. After tensoring with $V_\ell A$, the new factors are the weight-two CM newforms associated with the twists $\psi\chi$, $\chi$ of order $p$, and their conjugates. The full regular representation for $D/\mathbf Q$ gives the same new factors with multiplicities, including their quadratic $K$-twists, which are isomorphic on induction from $K$. Thus $\operatorname{Res}_{K/\mathbf Q}X_p$ is isogenous over $\mathbf Q$ to products of the corresponding newform abelian varieties. One can equivalently see this from the decompositions of Tate modules, modularity of the CM inductions, and Faltings' isogeny theorem. Every newform has trivial central character and analytic rank zero. The rank-zero Gross–Zagier–Kolyvagin–Logachev theorem gives finite rational points and finite whole usual Sha for each; see the theorem in the [introduction to Skinner, Annals 191](https://annals.math.princeton.edu/wp-content/uploads/annals-v191-n2-p01-s.pdf). Shapiro and isogeny invariance of finiteness give the assertion over $K$.

Addition $A\times X_p\to\operatorname{Res}_{D/K}A$ using the diagonal copy of $A$ is an isogeny with kernel killed by $p$. Its second factor realizes $1-e_C$ on the $\lambda$-Selmer groups whenever $\ell\ne p$. The $\lambda$-torsion of $X_p(K)$ is zero, since $X_p(K)$ injects into $A(D)$ and inertia above $\lambda$ acts nontrivially on $A[\lambda]$. Therefore the finite group $X_p(K)$ has zero $\lambda$-isogeny cokernel and Kummer identifies
$$
     (1-e_C)\operatorname{Sel}_\lambda(A/D)
                \simeq \operatorname{Sel}_\lambda(X_p/K)
                \simeq \Sha(X_p/K)[\lambda].
$$
By (2) the dual of the indicated class sector, tensored with its fixed coefficient line, injects in this group. The separate construction at $\bar\lambda$ gives the conjugate inclusion. The $\lambda$- and $\bar\lambda$-annihilated subgroups of this finite $\mathcal O_K$-module have trivial intersection. Their contributions at different rational primes are coprime, proving (1).

This criterion determines the behavior in the varying exterior prime at each fixed study prime. It gives no numerical bound here for the exceptional order in (1) and does not yet count the study primes in the second alternative.
