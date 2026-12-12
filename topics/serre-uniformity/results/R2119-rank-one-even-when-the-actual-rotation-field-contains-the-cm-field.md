# A rank-one argument in the presence of the CM field

Use the setting of [the cubic gonality theorem](R2119-a-cubic-class-number-range-for-actual-rotation-support-on-full-markings.md). Write $H=K(y)$ for the field of the marked CM point over $K$, and $L=M_\theta$ for the field cut out over $K$ by an actual rotation character $\theta$ of order $d\nmid4$ factoring through $M'$. Thus $L\subset H$ and $\operatorname{Gal}(L/\mathbf Q)$ is dihedral. Write $\sigma$ for a generator of $\operatorname{Gal}(L/K)$ and $c$ for complex conjugation. Let $A_g$ be a simple modular factor as in that theorem, $F=\mathbf Q(g)$.

**Theorem (proved).** Suppose a rational good-Hecke morphism to $A_g$ gives a nonzero Heegner projection in the indicated joint embedding of $F$ and $\theta$. Then the $\theta$ and $\theta^{-1}$ spaces of the rationalized points over $L$ (equivalently, over $M$) each have dimension one after the indicated extension of coefficients. This includes a CM form whose CM field is contained in $L$.

We use the CM-point classes and first reciprocity relation of J. Nekovář, [*The Euler system method for CM points on Shimura curves* (2007), §§3.1, 3.5, 4–5, 6.5, 7.1–7.2](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf). His Theorem 3.2 already gives the result except when the CM field $K_0$ is inside $L$. We prove this remaining case below. Specifically we replace the use of absolute irreducibility over $L$ in §6.3 by a calculation on the two required spaces of cohomology classes. We only assert the rank conclusion here.

## 1. Fixed fields and auxiliary coefficients

The field $K_0$ differs from $K$ since its discriminant is supported on $p$ by the quadratic self-twist, whereas $p$ is inert in $K$. In particular $d$ is even and $\sigma$ acts nontrivially on $K_0$. Use the data of [the non-CM projection theorem, §2](R2119-forcing-a-non-cm-rank-one-rotation-on-full-markings.md), now allowing the indicated CM quotient. Let $C$ be a number field containing the given Hecke field and character values in the specified embedding. Use the isogenous model with endomorphism order $\mathcal O_F$ over $\mathbf Q$, then the scalar extension $A=A_g\otimes_{\mathcal O_F}\mathcal O_C$ of Nekovář §3.5. For a prime $\mathfrak l$ of $C$ over a rational prime $\ell$ splitting completely in $C$, the residual module $V=A[\mathfrak l]$ has dimension two over $k=\mathbf F_\ell$.

For all sufficiently large such primes, after imposing one further fixed splitting condition, the following properties hold.

* $G_L$ acts diagonally on $V$ through two distinct characters. A lift of $\sigma$ interchanges their lines.
* For any sufficiently large $N$ with $\mathfrak l^N$ principal, restriction from $H^1(L,V)$ to $G_{H_N}$, where $H_N=H(A[\mathfrak l^N])$, is injective.

Here and below $G_J$ denotes the absolute Galois group of a field $J$. To verify the assertions, the quadratic self-twist gives an intertwiner which commutes with $G_{K_0}$ and anticommutes with its other coset. Over a splitting field in characteristic zero its square is scalar by irreducibility, and its two eigenspaces are lines permuted by that coset. Thus the representation on $G_L$ is abelian. Fix a rational prime $s$ of good reduction split completely in $H$, with $\sqrt{s}\notin F$ (only finitely many primes are ruled out by this last condition). The polynomial $X^2-a_s(g)X+s$ has distinct roots and neither is one by the Weil bounds. Require $\ell$ to split in their splitting field as well, and exclude the finite set where the differences or the differences from one vanish modulo $\mathfrak l$. The eigenspace idempotents of this Frobenius preserve the local lattice at $\ell$ since the eigenvalue difference is a unit. This gives the asserted residual splitting and permutation. The group $\operatorname{Gal}(H_N/L)$ is abelian, as $H/L$ and the torsion extension over $L$ are abelian. It contains a central element acting on $V$ with no eigenvalue one, the image of this Frobenius. Its first cohomology with coefficients in $V$ is zero: comparing a cocycle on the two products of the central element with an arbitrary element shows it is a coboundary. Inflation-restriction proves injectivity.

## 2. Evaluation on two characters

Write $\beta$ for one of the two character conventions for which the projected Heegner class is nonzero. Let
$$
 W=W_\beta\oplus cW_\beta\subset H^1(L,V)
$$
where $W_\beta$ is any finite-dimensional subspace of the $\beta$-eigenspace. Take $\ell$ prime to $2d$. The characters on the two summands are distinct, and even their restrictions to $\langle\sigma^2\rangle$ are distinct, because $d\nmid4$. In particular $W$ is stable under $G_{\mathbf Q}$.

Restrict to $G_{H_N}$, obtaining homomorphisms to $V$. Projection of these homomorphisms onto either of the two lines of $V$ is injective on $W$. In fact the kernel of each projected restriction is stable under $\sigma^2$, so is the sum of its intersections with the two weight spaces. Each such intersection is stable under $\sigma$ itself, which acts by a scalar there. But $\sigma$ interchanges the two projection kernels by the equivariance of restriction. Their intersection is zero by §1. This proves the claim.

Consequently the evaluation homomorphism
$$
 G_{H_N}\longrightarrow\operatorname{Hom}_k(W,V),\qquad
                  g\longmapsto (w\mapsto w|_{G_{H_N}}(g))
                                                               \tag{1}
$$
is onto. Its image is a $k$-space as $k$ is the prime field. It is stable under $G_L$ on the target $V$ because $G_L$ acts trivially on $H^1(L,V)$ by inner automorphisms. The chosen Frobenius has two distinct eigenvalues, so the image splits into its two coordinate projections. Each fills the corresponding dual of $W$ by the injectivity just proved and elementary duality.

## 3. A single auxiliary prime

Suppose there are two independent points in the indicated extended $\beta$-space. Use the projected Heegner point and a second independent vector. After clearing denominators they give points in the $\beta$-space of $A(L)$, modulo torsion which can be killed by a common multiple on the second vector. The first vector is the actual projected trace $e_\beta y_0$ in Nekovář §3.5. For all but finitely many $\mathfrak l$, their reductions modulo $\mathfrak l$ are independent by finite generation. We can therefore choose $\mathfrak l$ as above by Chebotarev, avoiding also the prime divisors of the polarization degree, the unit index $u(0)$, the different of $C$ and the fixed bad component orders of §5.12. Take $N$ sufficiently large as in §5.3. Their Kummer classes for $\mathfrak l^N$ lie in the Selmer group of §7.1. Under reduction to $V$ they remain independent by Kummer injectivity. Here the chosen generator of $\mathfrak l^N$ at the local coefficient factor is a unit times $\ell^N$, so reduction gives the usual first Kummer classes up to a common unit. The first class is $\kappa_1$ of §7.2.1 since the excluded component orders give $C_1(\mathfrak l)=0$. Call the second class $s_1$.

Apply (1) with $W_\beta$ the span of the two residual classes. Choose an evaluation taking them to a basis of $V$, and extend it $c$-equivariantly to $W$, possible since $cW_\beta$ is a distinct summand. Its half is realized by some $g\in G_{H_N}$. The field over $H_N$ cut out by all the restricted classes in $W$ is finite Galois over $\mathbf Q$ by stability. Choose a rational prime $r$ and a place over it with arithmetic Frobenius $cg$ in this extension over $\mathbf Q$, avoiding the finite exclusions of §5.2. Its restriction to $H_N$ is $c$, so $r$ is a Kolyvagin prime there with $M_0=0$ in that notation. At the induced place of $L$ the residue degree over $r$ is two. Frobenius evaluates as $(cg)^2$, whose image in (1) is the chosen evaluation since the half was $c$-equivariant. Thus the two localized classes evaluated at Frobenius are independent modulo $\mathfrak l$.

Now apply Nekovář Proposition 7.2.3 **with one prime**, taking the Selmer class $s_1$. It gives
$$
              [L:K]\big((s_1)_r,(\kappa_1)_r\big)_N=0               \tag{2}
$$
for the alternating pairing of §5.19, with the localizations evaluated at Frobenius at the indicated place. The generator compatibility in that proposition can always be arranged for one prime. In detail, §§4.13, 5.10, 5.12 construct the derived class $\kappa_r$ with the Selmer conditions off $r$. The global cup product with $c s_1$ thus has only the terms over $r$ left by §7.1.5. These are equal by the opposite characters. The local comparison of §§5.18, 5.20 replaces the singular localization by the Frobenius transform of $\kappa_1$, and the local involution on $s_1$ is the same Frobenius action, giving (2). This part of the argument precedes the hypothesis on endomorphisms in Theorem 7.3 and does not use the surjectivity assertion of §6.3. The pairing modulo $\mathfrak l$ is perfect by the choice of $\ell$. Two independent vectors in its two-dimensional space have nonzero pairing and $\ell\nmid [L:K]$. This contradicts (2). The inverse character follows by $c$, proving the theorem.

## 4. All prime congruence classes

Let $t=b h_K/w_K$ and let $\gamma$ be the full gonality used in the cubic gonality theorem. Apply its argument with $U=\sigma_0^4-1$ for the generator $\sigma_0$ on $M'/K$. Since $m=(p+1)/b>4$, this is nonzero. Thus $12t<\gamma$ gives a rank-one system of order not dividing four. For each $d\mid m$ with $d\nmid4$, the condition $6\cdot 2^{\omega(d)}(m/d)t<\gamma$ suffices for exact order $d$. This removes the least nonresidue cost in the rank conclusion: $h_K=o(p^3)$ suffices for some system, and $h_K\le p^{3-\epsilon}$ for any fixed $\epsilon>0$ suffices for order $m$ at large $p$. The proof permits the detected system to be CM. It does not bound the class number of an arbitrary sign field.
