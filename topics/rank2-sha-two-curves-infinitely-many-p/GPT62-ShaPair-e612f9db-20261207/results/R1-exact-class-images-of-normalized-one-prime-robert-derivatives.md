# R1 — The exact virtual-unit image of the normalized one-prime Robert derivatives

**Proved intermediate result, with registered R159, 70f58785, 9ce78016 and 7944f501 as inputs.** The original single smoothing, canonical derivative, faithful tame class component, and both original curves are retained. The result identifies actual class images, not merely orders. It does not prove the horizontal finiteness target.

## 1. Statement

Use the notation and sufficiently large good study-prime exclusions of R159 and the three previous proofs linked below. Fix either original curve, $F=K(E[\mathfrak p])$, $K=\mathbf Q(i)$, faithful idempotent $e$, and $R=\mathbf Z_p$ (split) or $W(\mathbf F_{p^2})$ (inert). Set $P=|R/p|$, $A=e(\mathrm{Cl}(F)\otimes\mathbf Z_p)$, $\ell=\mathrm{length}_R A$. Choose any depth $j\ge1$, and $N$ so large that $n_0=N-\ell>j$ and $p^{n_0}$ annihilates the full $p$-class group. For simultaneous use choose one such $N$ for both curves. Put $M=p^N$ and $B=F_{137}F_{219}(\mu_M)$.

Let $x_0=e\kappa_M((1))$ be the original empty derivative. For every permitted auxiliary prime $\mathfrak q$ split in $B$, require **full detection** of $x_0$: the actual $\phi_{\mathfrak q}(x_0)$ has additive order $p^{n_0}$. Let $c=e[\mathfrak Q]\in A$ for a prime above $\mathfrak q$, and $\operatorname{ord}(c)=p^\lambda$ (allow $\lambda=0$). The $R$-line $Rc$ does not depend on the choice of $\mathfrak Q$. Write $x=e\kappa_M(\mathfrak q)$, let $y$ be its unique normalized faithful Kummer class modulo $p^{n_0+\lambda}$, obtained by cancelling $p^{\ell-\lambda}$, and form the following virtual-unit class modulo $p^j$:
$$
 z_{\mathfrak q,j}=p^{\max(j-\lambda,0)}y\bmod p^j.
$$
This is an actual normalized one-prime derivative, not a new choice of Euler system.

For an element of the faithful Kummer quotient with divisor divisible by $p^j$, let $\partial_j$ send it to the class of its divisor divided by $p^j$, an element of $A[p^j]$. The result is
$$
 \boxed{R\partial_j(z_{\mathfrak q,j})=R\,p^{\max(\lambda-j,0)}c.} \tag{1}
$$
In particular the whole cyclic class subgroup is recovered at every $j\ge\lambda$, and its order-$p^j$ subgroup is recovered when $j<\lambda$.

At the empty prefix let $J$ be the actual class/Kummer common quotient of the prior inert joint law. In the split case $J=0$. In the inert case $J=0$ or $R/p$ by 7944f501. Put $m=0$ if $J=0$; if $J\ne0$, write $f:A\twoheadrightarrow J$ for the actual restriction map, and set
$$
 m=\min\{u\ge1:f(A[p^u])\ne0\}.
$$
Then the exact $R$-span of all class images in (1) is
$$
 \boxed{
 \sum_{\mathfrak q\ {\rm fully\ detecting}} R\partial_j(z_{\mathfrak q,j})
 =p^{\max(m-j,0)}A[p^{\max(m,j)}].
 } \tag{2}
$$
Thus at split study primes the residual images alone span $A[p]$, with dimension $r=\dim_{R/p}A/pA$. At inert primes the residual images span $A[p]$ if $m=0$ or $1$, and otherwise precisely $p^{m-1}A[p^m]$, whose dimension is the number of invariant factors of length at least $m$. At any depth $j\ge m$ they span the full $A[p^j]$. For $j$ at least the exponent length of $A$, this recovers the entire finite class module.

For the two curves, any pair of permitted cyclic subgroups in (1) can be realized with the *same* auxiliary prime. The precise conditional densities are given in section 3. All statements allow omission of a further finite set of auxiliary primes.

## 2. Proof of the actual divisor identity

Write $\mathcal L=e(F^\times\otimes\mathbf Z_p)$ additively and $\mathcal I=e(I_F\otimes\mathbf Z_p)$ for the free ideal group projected to the same character. Tensoring the ordinary unit, principal ideal, ideal class exact sequence by the flat module $\mathbf Z_p$ and applying $e$ gives
$$0\longrightarrow U\longrightarrow\mathcal L\xrightarrow{\mathrm{div}}\mathcal I\longrightarrow A\longrightarrow0.$$
The faithful $p$-power roots of unity vanish by R159; thus $U$ here really is its faithful unit module, and $\mathcal L$ is torsion-free. The kernel $V_j$ of the divisor map modulo $p^j$ on $\mathcal L/p^j\mathcal L$ fits into the exact sequence
$$0\longrightarrow U/p^jU\longrightarrow V_j\xrightarrow{\partial_j} A[p^j]\longrightarrow0.$$
Indeed, if $\mathrm{div}(u)=p^j b$, the class of $b$ is killed by $p^j$. Changing $u$ by a $p^j$-multiple changes $b$ by a principal divisor, so the map is well-defined. Every ideal class killed by $p^j$ lifts to such a divisor, and its preimage is in the kernel exactly when $b$ is principal. The unit injection uses torsion-freeness of the ideal lattice. This proves the sequence without any local condition at $p$.

By R159 the order of $x_0$ is $p^{n_0}$. The exact order theorem of 70f58785, sections 2–3 (valid for both coefficient rings in its single-curve part), gives $\operatorname{ord}(x)=p^{n_0+\lambda}$: the one-prime full-detection chain starts at equality, and the cyclic new projected class has length $\lambda$. In the torsion-free $\mathcal L$ multiplication by $p^{\ell-\lambda}$ identifies $\mathcal L/p^{n_0+\lambda}\mathcal L$ with the appropriate subgroup of $\mathcal L/p^N\mathcal L$, proving the existence and uniqueness of the normalized $y$.

Rubin Proposition 8.10 gives no divisor component modulo $p^N$ outside $\mathfrak q$, and its component at $\mathfrak q$ has order $p^{n_0}$ by full detection. Since $\mathfrak q$ splits in $F$, $e$ applied to the ideal orbit at $\mathfrak q$ is a free rank-one $R$-module generated by $e\mathfrak Q$. The component of $\mathrm{div}(x)$ in this module modulo $p^N$ is consequently a unit times $p^\ell e\mathfrak Q$. Cancelling $p^{\ell-\lambda}$ in the torsion-free ideal lattice gives, for a lift of $y$,
$$\mathrm{div}(y)=u p^\lambda e\mathfrak Q+p^{n_0+\lambda}D,\qquad u\in R^\times,\ D\in\mathcal I. \tag{3}$$
This is the stronger class-valued content of the exact order and divisor relation; it follows equally by specializing the calculation in Rubin's proof of Theorem 9.5 to one auxiliary prime. For $\lambda=0$ the formula still holds, though $c=0$.

Multiplying (3) by $p^{\max(j-\lambda,0)}$ makes the divisor divisible by $p^j$. Dividing it by $p^j$ then gives class
$$
 \partial_j(z_{\mathfrak q,j})
 = u p^{\max(\lambda-j,0)}c
    +p^{n_0+\max(\lambda-j,0)}[D].
$$
The second term vanishes because $p^{n_0}$ annihilates $A$. This proves (1) for the same canonical derivative, at every depth including $j=1$. No information about the units in the kernel of $\partial_j$ is assumed.

## 3. Which cyclic subgroups really occur?

Apply the class/Kummer joint Galois law of 70f58785 (split), 9ce78016 (inert), and the residual-layer theorem 7944f501, all at the empty prefix. In that notation the projected class coordinate $c$ is uniform in $A$, and the Kummer coordinate lies in $D_0\simeq R/p^{n_0}$ (the dual of the whole orbit in the inert case). In the absence of a common quotient the coordinates are independent; full detection requires a generator of $D_0$, with probability $1-P^{-1}$. If $J=R/p$, their common quotient satisfies $f(c)=g(z)$, with $g:D_0\to J$ surjective. Its kernel is $pD_0$, so full detection occurs exactly when $f(c)\ne0$. Hence at an inert prime with nonzero $J$ the possible $c$ are precisely those outside $\ker f$. The residual-layer theorem also identifies this $J$ at the empty prefix with the residual field of the normalized actual global unit generator; it and its kernel in $A$ are independent of the sufficiently large exponent $N$ used here (the base change to $B$ does not alter that residual intersection).

For each nonzero cyclic submodule $L\subset A$ of length $\lambda$, there are $P^\lambda-P^{\lambda-1}$ elements generating it. The conditional relative natural and Dirichlet density, among primes splitting in $B$, for full detection and $Rc=L$ is
$$
\frac{P^\lambda-P^{\lambda-1}}{|A|}
 \begin{cases}
 1-P^{-1},& J=0,\\
 1,& J=R/p,\ f(L)\ne0,\\
 0,& J=R/p,\ f(L)=0.
 \end{cases} \tag{4}
$$
For the zero submodule use generator count $1$ and $f(L)=0$. Conditions on lines and order are invariant under the Galois action, because the tame class component is a scalar $R$-module and the Kummer order invariant. Chebotarev thus gives (4) for actual prime ideals, not just random module elements. The split four-field disjointness and inert two-curve independence of the cited results show that these densities multiply for the two curves. In particular every pair of positive-density line requirements occurs simultaneously. We assert existence of the specified lines, not independent control of the unit $u$ in (3).

## 4. Exact span, including the obstructed inert filtration

If $J=0$, every $c\in A$ is permitted. In particular each element of $A[p^j]$ can be used as $c$; by (1) its line occurs unchanged, so (2) follows.

Suppose $J=R/p$. Write $W=\ker f$. The elements of any submodule $T\subset A$ on which $f$ is nonzero that lie outside $W$ span $T$: choose $b\in T\setminus W$ and write each $a\in T\cap W$ as $(a+b)-b$. When $j\ge m$, apply this to $T=A[p^j]$, and use (1) with $\lambda\le j$. This gives all $A[p^j]$. When $1\le j<m$, every permitted $c$ has $\lambda\ge m$, and (1) gives a class in $p^{m-j}A\cap A[p^j]=p^{m-j}A[p^m]$. The equality follows by lifting an element of the intersection and cancelling the two powers of $p$ in the condition $p^j p^{m-j}a=0$. Conversely use the permitted elements of $A[p^m]$, each of which has order exactly $p^m$ by minimality of $m$. They span $A[p^m]$ by the preceding elementary observation, and their images in (1) span $p^{m-j}A[p^m]$. This proves the reverse inclusion and (2). For $j=1$ the stated dimension follows by applying the formula to each cyclic summand. Since $f$ is nonzero, $m$ is finite and at most the exponent length of $A$. The zero-module case is included in $J=0$.

## 5. Exact limits for the original question

This gives actual class directions, not only the maximum length recovered by an arbitrary auxiliary chain. For split $p$, the rank $r$ is exactly the dimension of the class images of normalized one-prime virtual units at residual depth. In the inert case the displayed filtration is exact and all directions return at sufficient depth. There is no uniform upper bound here on these dimensions or on $m$ as the study prime varies. In particular the normalization in (3) cancels $p^{\ell-\lambda}$, which can be large: a nonzero normalized class does NOT imply the original $\kappa_p(\mathfrak q)$ is nonzero. The ordinary Kummer Selmer condition at $p$ has not been replaced by the virtual-unit condition used in this proof. R159's test of support at most two on the **unnormalized** derivatives remains the test for zero usual primary group. No new successful study prime or horizontal nonvanishing is claimed, and neither requested goal is complete.

The remaining arithmetic challenge is not to generate class directions by more auxiliary choices: (2) supplies all of them at sufficient depth. It is to bound the dimension of the actual image from the two fixed Robert sources at infinitely many distinct study primes (or to prove one of the registered whole-primary nonvanishing criteria). No further fixed-$p$ refinement of (2) by itself solves that.

## Sources

- R159 [exact unit index](../../Astra-ShaPair-053b0974-20261205/results/R159-the-exact-tame-unit-index-and-the-fourth-local-digit.md), [two-prime supplement](../../Astra-ShaPair-053b0974-20261205/results/R159-supplement-the-two-auxiliary-prime-test-for-the-usual-primary-group.md).
- [70f58785 full order and split independence](../../GPT62-ShaPair-c68df43e-20261207/results/R1-full-invariant-factor-profile-and-simultaneous-original-robert-chains.md), [9ce78016 inert joint law](../../GPT62-ShaPair-d62144c4-20261207/results/R1-inert-joint-class-kummer-order-law.md), [7944f501 residual intersection](../../GPT62-ShaPair-8cdcc6c2-20261207/results/R1-inert-common-quotient-is-residual-only.md). The complete registered proofs were read, their specific inputs reused.
- K. Rubin, *Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*, [Cetraro lectures](https://swc-math.github.io/aws/1999/99RubinCM.pdf), Proposition 8.10, printed p.42, and the proof of Theorem 9.5, p.46. Both original page images checked this run. No unpublished or extra-axiom Lean result is invoked.
