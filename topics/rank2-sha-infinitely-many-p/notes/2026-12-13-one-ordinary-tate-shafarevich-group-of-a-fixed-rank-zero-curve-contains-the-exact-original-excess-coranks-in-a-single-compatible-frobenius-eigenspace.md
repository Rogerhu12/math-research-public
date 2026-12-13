# One ordinary Tate–Shafarevich group of a fixed rank-zero curve contains the exact original excess coranks in a single compatible Frobenius eigenspace

Take the fixed curve $A=E_{225}$, the rank-zero quadratic twist $B=A^d$ and its quadratic character $\epsilon$ over $K=\mathbf Q(\sqrt{-3})$ from the [fixed twist realization](2026-12-13-one-fixed-rank-zero-quadratic-twist-receives-the-genuine-centered-graph-points-at-every-conductor-on-an-abelian-field-where-the-two-curves-are-locally-isomorphic-everywhere.md). There are an infinite set $\mathcal P$ of strong ordinary study primes and one abelian field $F/K$ such that $K(\sqrt d)F/F$ is a nontrivial quadratic extension split at every finite place and the following assertions hold simultaneously for all $p\in\mathcal P$.

Write $\chi_p=\epsilon\,\psi_{A,p}/\bar\psi_{A,p}$ in the connected coefficient orientation. Inside the **usual** Tate–Shafarevich group of the fixed $B$ over the fixed $F$, take
$$
  W_p=\{x\in\Sha(B/F)[\pi^\infty]:
                 \sigma x=\chi_p(\sigma)x
                          \text{ for all }\sigma\in\operatorname{Gal}(F/K)\}.
$$
Then $W_p$ is integrally the entire inverse-weight kernel on the holomorphic companion, and
$$
        \operatorname{corank}_{\mathbf Z_p}W_p
                   =\operatorname{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty].
                                                                         \tag{1}
$$
The prime-to-$p$ invariant part at the **trivial** tame character vanishes already in the ordinary Selmer group of $B$. Moreover the same family of integral operators, with coefficients in the fixed CM ring, cuts out all of the $W_p$:
$$
                    [\bar\lambda_v]\operatorname{Fr}_v
                             -[\epsilon(v)\lambda_v],
           \qquad \lambda_v=\psi_A(v).                                    \tag{2}
$$
Here $v$ ranges over the good places outside one fixed density-zero ramification set. Each Frobenius in (2) is an element of the same abelian group on the same field; it is not a choice of a different finite layer at each precision.

In case the primitive rational strict line and the specialization of the global point generator are distinct, the specified classes from the two original rational points give one actual copy of $\mathbf Q_p/\mathbf Z_p$ in $W_p$. In the aligned case their classes in $W_p$ are zero. In particular all the specified divisible lines for the different nonaligned study primes form their direct sum in this single usual group. These statements concern a designated nontrivial tame character; the rank-zero theorem over the base does not force its vanishing.

## Making all auxiliary extension degrees prime to the study characteristic

Choose $\mathcal P$ successively in the infinite conductor construction, so that distinct study primes never divide each other's predecessor $q-1$; force splitting of the fixed twist at the study primes. One can use the [mutually coprime conductor selections](2026-12-13-a-short-mixed-point-with-fixed-integer-coefficients-reads-all-its-usual-primary-lengths-in-one-finite-field.md), adding the ramification of the fixed twist to the old finite set. At any finite step the new study prime can be arbitrarily large. Exclude the finitely many primes where $B(K)$ has torsion or $\Sha(B/K)$ has a nonzero primary. This is possible by rank-zero finiteness for $B/\mathbf Q$ and its rationally isogenous $-3$-twist, using quadratic restriction over $K$.

Interleave this choice with auxiliary rational primes $\ell$ to handle the finite places $v$ of $K$ not already split in $K(\sqrt d)$. For each choose $\ell$ split in $K$, congruent to $3\bmod4$, different from the residue characteristic, with $\operatorname{Nm}v$ a square modulo $\ell$. Also require $\ell\ne1\bmod p$ for every study prime already chosen. If $\operatorname{Nm}v$ is a rational prime $r$, it is different from $3$ and from every already chosen study prime, since the latter split in the twist. If it is a square the square condition is automatic. Consequently the extra congruences coexist by quadratic reciprocity and Dirichlet (or abelian Chebotarev): fix any allowed nonzero residue different from one at the earlier study primes and prescribe the quadratic condition at $r$ when needed. The cases over $2,3$ have already split in the twist. Choose all subsequent study primes larger than every previous $\ell$; our ordinary study primes are $1\bmod4$. Arrange that the union of these two prime sequences has density zero by arbitrarily large successive choices.

Let $F$ be the field of the twisted projective characters $\epsilon\rho_p$ to all depths for $p\in\mathcal P$ and $\epsilon\rho_\ell\bmod\ell$ for these auxiliary primes, with $\rho=\psi_A/\bar\psi_A$. The diagonal $-1$ and odd-order Frobenius proofs of the fixed twist result apply verbatim to these coordinates. Thus the quadratic extension has the asserted everywhere splitting. For $p\in\mathcal P$ let $F_{p^\infty}$ denote its own full twisted projective field. Every finite degree in $F/F_{p^\infty}$ is prime to $p$, since all other coordinate groups have prime-to-$p$ order at each finite level. The same holds over the wild subfield $K_{\infty,p}$ of $F_{p^\infty}$ after including the tame factor of order $p-1$.

## Descent of the whole ordinary group

Across a Galois extension of prime-to-$p$ degree the full usual $p$-primary of an abelian variety descends exactly to invariants: restriction is injective, and the average of the conjugates is inverted by dividing by the degree on the primary group. The same applies to the Selmer group. These statements extend to pro-prime-to-$p$ extensions by continuous cohomology, or by passage through the finite levels, where averaging gives the normalized projections.

One may use the ordinary local-triviality definition of $\Sha$ over these algebraic Galois unions. It agrees here with the direct limit of the ordinary groups. A class and its torsor descend to a number field layer and are already locally trivial outside finitely many places there, by good spreading out and Lang's theorem. At a remaining place a smooth torsor with a point in the completion of the union has a point in a finite local stage: approximate a smooth point and apply the étale local form of Hensel's lemma. A finite Galois layer containing these finitely many choices works at all places over them by conjugation. Global triviality likewise descends to a finite layer. This also permits the prime-to-$p$ descent at the infinite base.

Let $\theta_p=\omega(\rho_p)$ and $\theta'_p=\omega(\chi_p)=\epsilon\theta_p$. The genuine connected coefficient of $B$ is $\epsilon\psi_{A,p}$. Hence, exactly and before reduction,
$$
                 T_{B,\pi}(\theta_p'^{-1})=
                              T_{A,\pi}(\theta_p^{-1})=T_\Phi .
$$
The wild part of $\chi_p$ is the original $\kappa$ with $\kappa(s)=\gamma$. Taking invariants in all other graph directions descends the usual group to $F_{p^\infty}$, and its $\theta'_p$ tame component is precisely the usual $\Phi$ coefficient over $K_{\infty,p}$ by the integral prime-to-$p$ tame projector. The remaining condition in $W_p$ is $s x=\gamma x$. The [entire inverse-weight control](2026-12-13-the-entire-infinite-layer-usual-sha-at-inverse-weight-has-the-original-excess-corank-and-bounded-capitulation.md) therefore identifies $W_p$ with $H_\infty[s-\gamma]$ and proves (1). The statements about the specified rational classes now follow from the [exact capitulation and injectivity alternatives](2026-12-13-one-primitive-strict-class-generates-the-entire-eventual-inverse-weight-capitulation-and-the-exact-index-of-the-original-heegner-corrections.md).

For the trivial tame component with all other directions fixed, descent instead gives the usual $B$ Selmer group over $K_{\infty,p}$. Its invariants under the wild Galois group are the ordinary $B$ Selmer group over $K$, which vanishes by the prime exclusions. For clarity the exact control used here follows on the connected CM coefficient from the ordinary full/zero local conditions. The residual local characters at $p$ have no invariants in the wild tower: $p$ splits in the fixed twist, the reduction of $A$ is nonanomalous, and the extension is totally ramified of $p$-power degree. Away from $p$ the tower is unramified and the old component groups have order prime to the sufficiently large study prime. Inflation-restriction therefore identifies the invariants, using the full/zero conditions at the two study places and their unramified conditions elsewhere. The conjugate CM coefficient works identically. A nonzero discrete $p$-primary module for a pro-$p$ group always has a nonzero invariant of order $p$, by taking the finite orbit span of an element of order $p$. Hence the entire trivial component vanishes.

Finally the primes of ramification of $F/K$ lie over the two sparse sequences and the fixed old set. Frobenii at all other good places are dense in $\operatorname{Gal}(F/K)$: every class of a finite quotient has positive Chebotarev density and a density-zero deletion cannot remove it. At those places $\bar\lambda_v$ is a unit at every study $p$ and $\chi_p(\operatorname{Fr}_v)=\epsilon(v)\lambda_v/\bar\lambda_v$. Since the action on each finite-order element is continuous, the simultaneous kernels of (2) are exactly the stated compatible eigenspaces. The argument isolates their orders and coranks on one fixed pair $B,F$; establishing a uniform finiteness theorem for this integral Frobenius kernel remains open.