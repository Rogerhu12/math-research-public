# The two actual Kummer symbols in the matching Bianchi Satake character and a conjugate commutator for the squared Weil regulator

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and keep the two fixed independent rational points $P_1,P_2$ used in the [prime-conductor comparison](2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md). Let $n=p^a$ for a sufficiently large good prime of either splitting type. Extend coefficients to $R=\mathcal O/p^a$ for an unramified coefficient ring splitting the two CM embeddings. On $G_K$ write $V=E[n]\otimes R=V_+\oplus V_-$ with characters $\psi,\bar\psi$ and $\psi\bar\psi=\epsilon$, the cyclotomic character. Tensor products of coefficient lines below are over $R$.

We identify the two-point regulator in the actual characters of a Bianchi Eisenstein symbol. For split $p$ its two entries are ratios of actual theta values, without taking roots of functions. The regulator occurs in a secondary operation on this symbol. The argument also specifies an obstruction to using the usual prime-to-level smoothing in place of these functions.

## The character and its coefficient module

Use the arithmetic Artin convention for a ray character $\lambda$. In class number one the Eisenstein homology map of Lecouturier, Sharifi, Shih and Wang has $T_w$ acting through $Nw+R_{\mathcal N}(w)$ and $S_w$ through $R_{\mathcal N}(w)$ away from the level. Its Hecke polynomial in a $\lambda$ specialization therefore has roots $\epsilon(w),\lambda(w)$. We use the stated relations in their preprint only to identify its proposed automorphic input. The point, function and Galois identities below have independent proofs. See their [Propositions 5.1.2 and 5.1.3](https://arxiv.org/pdf/2504.19125).

Twisting the two roots by $\nu=\bar\psi^{-1}$ and setting $\lambda=\bar\psi^2$ gives exactly $\psi,\bar\psi$, with determinant $\epsilon$. There is also the conjugate choice. These are the only choices over $R$ when the two residual CM characters are distinct. Indeed Chebotarev extends equality of traces and determinants to the finite common Galois quotient. Choose an element $u$ at which the two residual eigenvalues differ. The two distinct roots at $u$ have unit difference and can be ordered uniquely after fixing their residual ordering. For any $g$, the trace identities at $g$ and $ug$ then form an invertible two-by-two system for the two individual character values at $g$. This gives the same ordering globally.

A $\lambda$-eigen Chern class in $H^2(L,R(2))$ over its ray field $L$, if descended after the coefficient twist, belongs to $H^2(K,R(2)\lambda^{-1})$. Indeed its tensor product with the inverse character is invariant. For the indicated choice this is $H^2(K,V_+^{\otimes2})$. Invariance over a ray extension of degree divisible by $p$ supplies no inverse to restriction. No such inverse enters the following construction.

## What the primary cup and its primitive actually measure

Let $x_{i,\pm}$ be the two coordinate projections of the Kummer cocycle of $P_i$. Both $x_{1,\pm}\smile x_{2,\pm}$ vanish in $H^2(K,V_\pm^{\otimes2})$. At good places away from $p$ the classes are unramified. The unramified quotient has $p$-cohomological dimension one. At the finitely many bad places the local groups $E(K_v)/p^a$ vanish for every sufficiently large $p$ by the local reduction filtration. At $v\mid p$, local duality identifies the dual of the target with the invariants of the ratio of the two CM characters. This ratio has nontrivial reduction on inertia: at ordinary primes one line is unramified and the other has cyclotomic inertia, and at inert primes the fundamental characters of level two are distinct. Thus the cup is locally zero everywhere. For the Cartier dual $A=R(\bar\psi/\psi)$ or its conjugate, a class locally zero everywhere restricts to the zero homomorphism over the splitting field of $A$ by Chebotarev. Its inflation source is $H^1$ of an abelian character image containing an element acting with $g-1$ a unit, hence is zero by the central-element lemma. Poitou–Tate duality now gives the asserted global vanishing.

Choose continuous cochains $B_\pm$ with
$$
 B_\pm(gh)=B_\pm(g)+gB_\pm(h)+x_{1,\pm}(g)\otimes g x_{2,\pm}(h).
$$
Fix complex conjugation $c$ and $F=K(E[n])$. For any $s\in G_F$ let $d=[s,csc^{-1}]$ with commutator convention $[g,h]=ghg^{-1}h^{-1}$. Use the canonical map
$$
 \iota:V_+^{\otimes2}\otimes V_-^{\otimes2}\longrightarrow(\det V)^{\otimes2},
 \qquad (u\otimes u')\otimes(v\otimes v')\longmapsto(u\wedge v)\otimes(u'\wedge v').
$$
Then the full integral tensor identity is
$$
 -\iota\bigl(B_+(d)\otimes B_-(d)\bigr)
   =\bigl(\kappa(P_1)(s)\wedge\kappa(P_2)(s)\bigr)^{\otimes2}.          \tag{1}
$$
Here $\kappa(P_i)(s)$ denotes its full $V$-valued evaluation. To prove it choose divisions of $P_i$ fixed by $c$, possible since $2$ is invertible on $E[n]$ and $H^1(\langle c\rangle,E[n])=0$. Take a basis $e_+$ with $e_-=ce_+$. If $\kappa(P_i)(s)=u_i e_++v_i e_-$, its two coordinates at $csc^{-1}$ are $v_i,u_i$. On $G_F$ the group law for $(x_1,x_2,B)$ is the ordinary Heisenberg law. Its commutator on $s,t$ has central coordinate $x_1(s)x_2(t)-x_1(t)x_2(s)$. The two values at $d$ are thus $(u_1v_2-u_2v_1)e_+^{\otimes2}$ and its negative times $e_-^{\otimes2}$, as claimed. Changes of primitive restrict on $G_F$ to additive homomorphisms, which vanish on $d$. The restriction of each Kummer class is itself independent of division. Formula (1) therefore commutes with reduction in $a$ even without compatible initial choices of the primitives.

Under the Weil isomorphism $\det V\simeq R(1)$ the right side at an identity-Frobenius prime is the squared Weil tensor in the actual modular-symbol comparison. This also gives a nonzero instance at $89$ on the [specified Frobenius locus](2026-12-14-positive-density-unit-second-modular-symbols-at-eighty-nine-on-the-actual-identity-frobenius-branch-of-arbitrarily-high-depth.md), whenever the two Kummer columns are independent. For this commutator identity it is already enough to have the two primitives over $G_F$, obtained by restricting the point cups whenever the local and global conditions above hold.

## A genuine rotation symbol at the rational point marks

Suppose now $p$ splits. Let $\mathfrak c$ be the $a$th power of the prime ideal giving the opposite line to $V_+$ and choose an additive generator $T$ of $E[\mathfrak c]$. Its order and $N\mathfrak c$ both equal $n$. The theta function $\theta_{\mathfrak c}$ has divisor $n[0]-\sum_{U\in E[\mathfrak c]}[U]$. Since translation by $T$ permutes the sum, we get
$$
 W_T(X)=\frac{\theta_{\mathfrak c}(X-T)}{\theta_{\mathfrak c}(X)},\qquad
 \operatorname{div}(W_T)=n([T]-[0]).                                  \tag{2}
$$
Divisor evaluations remove constant normalizations. Choose $Q_i\in E(\mathbf Q)$ so the arguments below avoid the supports, and put $D_i=[P_i+Q_i]-[Q_i]$. Each $w_i=W_T(D_i)$ belongs to $F^\times$. Its $n$th-root Kummer character on $G_F$ is the Weil pairing with $T$ of the Kummer class of $P_i$, up to the common choice of pairing order. For an explicit check choose a function $g_T$ with divisor $[n]^*([T]-[0])$. This divisor is principal by the action of $[n]^*$ on $\operatorname{Pic}^0$. It has a defining function over $F$, and $g_T^n$ is a constant times $W_T\circ[n]$. At divisions $Q_i',P_i'$ the quotient $g_T(Q_i'+P_i')/g_T(Q_i')$ is an $n$th root of $w_i$. Translation of $g_T$ by any $n$-torsion point acts by its Weil character. The change of $Q_i'$ cancels in this quotient, giving the stated character of $\kappa(P_i)$. Pairing with $T$ kills the opposite line and detects the full $V_+$ line, including its integral precision. Use the conjugate ideal for the other orientation.

The Milnor symbol $\{w_1,w_2\}$ is the integral bilinear expansion into sixteen signed evaluations of the rotation symbol $\{\theta_{\mathfrak c}(X),\theta_{\mathfrak c}(Y)\}$: for each point take translation by $-T$ minus the identity, and evaluation on the degree-zero divisor $D_i$. This is exactly the type of function-field symbol at $J:(X,Y)\mapsto(-Y,X)$ in the [absolute Gaussian Bianchi cycle, formula (1)](2026-12-07-an-absolute-bianchi-cycle-for-the-full-gaussian-second-coefficient.md). The rotation identity follows directly from the residues of the two coordinate theta functions in the Gersten complex. We use only its symbol at these evaluations, with no assertion that the sixteen inputs form an absolute homology cycle. Its mod-$n$ Galois symbol is zero by the preceding cup calculation. Its two Kummer entries admit the nontrivial secondary reading (1).

For inert $p$, using $\mathfrak c=(n)$ gives divisor $n^2([T]-[0])$ in (2). The ratio at a degree-zero divisor is the $n$th power of the corresponding divisor evaluation of a Weil function with divisor $n([T]-[0])$. This last function exists over $F$; its divisor evaluation specifies the root. Two independent $T$ recover the full pairing and coefficient extension gives the two CM projections. Only the split one-sided formula (2) gives the required individual Weil functions directly from the ratios.

## The missing integral comparison

The character $\lambda=\bar\psi^2$ is ramified at the split study place of the opposite line, already modulo $p$ for sufficiently large $p$. Thus the smoothing ideal in (2) and the specialized ray modulus supporting that $\lambda$ share a prime. Section 5.1 of the cited Bianchi construction imposes coprimality. There is also a function-field obstruction to replacing (2) with products of the usual smoothing functions. Over the algebraic closure allow arbitrary translates of finitely many $\theta_{\mathfrak d}$ whose smoothing norms are prime to $p$. For an integer $m$ prime to $p$ killing every $E[\mathfrak d]$, the pushforward $[m]_*$ kills each translated divisor: every term goes to the same point and their total degree is zero. It kills the divisor of every product $H$ of such functions and their inverses. If $W_T=Hh^n$ up to a constant, its pushed-forward divisor would give
$$
 [mT]-[0]=[m]_*\operatorname{div}(h).
$$
The right side is principal by the norm of $h$, while the left side has nonzero class $mT$ in $\operatorname{Pic}^0(E)$. Thus replacement fails even modulo $n$th powers. The same proof allows pullbacks along finitely many isogenies of degree prime to $p$, by choosing $m$ to kill the enlarged kernels as well.

The Gaussian cycle used two unit functions on a finite torsion orbit, compatible shears, and a transfer in its original coefficient system. A pair of $K$-linearly independent nontorsion marks modulo torsion has trivial stabilizer under the linear Bianchi action, so that finite-orbit closing argument does not directly transport the present evaluations. Formula (1) gives a common geometric frame for the regulator as $p$ varies. To compare $H_q(g)$ across the study primes requires a chain-level identity with the analytic symbol or a secondary regulator measuring its coefficient in this frame. The primary Chern class and the Satake equality do not give that coefficient.
