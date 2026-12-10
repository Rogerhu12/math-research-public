# The pole columns of the distinguished Cassels row and the exact one-pole two-Selmer group

**Proved.** Use the notation and hypotheses on $p,g,\lambda$ and the two adjacent isogeny lattices of [the one-pole descent](R2119-binary-descent-at-a-single-true-pole-and-the-parity-of-the-split-shifted-contacts.md). Let $R$ be an odd product of distinct primes $r\ge5$ with $r\equiv3\bmod4$, $(r/p)=-1$. Let $Q=\prod_{j=1}^{m}q_j$ be a product of an odd number of distinct primes $q_j\equiv3\bmod4$, $(q_j/p)=1$, coprime to $pR$. Set $d=QR$. For the $\kappa_p\chi_d$ twist the two isogeny Selmer groups are
$$
           S_\phi=\langle p\rangle,\qquad
           S_\psi=\langle-1,p,q_1,\ldots,q_m\rangle.
$$
For each $j$, let $s_j$ count primes of $R$ split in $\mathbf Q(\sqrt{-pq_j})$. Identify $\frac12\mathbf Z/\mathbf Z$ with signs by $0\mapsto+1$. Then the Cassels pairing on $S_\psi$ satisfies
$$
          \langle p,q_j\rangle_{\rm sign}=
                      -(q_j/p)_4(-1)^{s_j}.                         \tag{1}
$$
In particular, when $m=1$ the full two-Selmer group at $\lambda$ has dimension **one** if the right side is $-1$ and **three** if it is $+1$. The rank-zero conclusion of the one-pole theorem is the first case. In the second case the rank and the dimension of the two-torsion in Tate–Shafarevich add up to two after removing the one rational torsion class. For $m$ arbitrary a nontrivial entry in (1) gives coefficient rank at most $m-1$.

Use also the [dyadic refinement](R2119-the-dyadic-condition-removes-the-residue-modulo-eight-of-the-true-odd-pole.md) throughout for the unit at two and the quartic sign for both residues modulo eight.

## A reference twist with no poles

Take the twist by $\kappa_p\chi_{-R}$ first. The local calculation in the one-pole theorem now gives $S_\phi=\langle p\rangle$, $S_\psi=\langle-1,p\rangle$. Indeed the conditions at two are again the unramified-source Kummer calculation, the twist is unramified quadratic there, and $\chi_{-R}(p)=-1$ gives exactly the same ramified Tate model at $p$. At each $r\mid R$ the two unramified isogeny lines apply. At infinity $L_\phi=0$ and $L_\psi$ is the full line by the rational connecting class $-1$. The induced Cassels form is alternating, and its radical contains $-1$ from rational torsion. On this two-dimensional space it is consequently zero. Thus $p$ lifts to the full two-Selmer group of the reference twist. Its global cohomological representative is unique since $S_\phi$ is exhausted by the opposite kernel point.

Identify the source two-torsion $M$ with the permutation module for $F=\mathbf Q(\sqrt p)$, and let $\epsilon$ be a norm-$-1$ unit positive at the place $\sqrt p>0$. The representative in $F^\times/F^{\times2}$ is
$$
                               \alpha=\epsilon\sqrt p\,R.
$$
To check this, positivity at both real places fixes its sign, every $r\mid R$ has odd valuation, good primes have even valuations, the unique local lift at two is unramified, and $p$ itself is square in $F$. These are exactly the Shapiro and local Kummer arguments of the one-pole descent. This step supplies the existence of the particular lift at the places $2,p$ as well as its explicit representative.

## Relocating the local conditions

Use the canonical common identification of the source two-torsion under quadratic twists. For the twist by $\kappa_p\chi_d$, the local isogeny conditions away from $Q$ are as in the reference case; at each $q_j$ the two images are zero and the full space, respectively. This gives the claimed $S_\phi,S_\psi$; in particular $q_j$ is a square at $p$ and an odd unit at two.

At every place outside $Q$, the same global representative $\alpha$ is already a local full Kummer lift of $p$. At infinity it is totally positive. At $p$ the twists are locally isomorphic since $(-Q/p)=1$. At two the lift of the nontrivial unramified quotient class is unramified for either twist, uniquely so by the singleton nonzero Frobenius coinvariant. At $r\mid R$, where both twists ramify, Shapiro identifies the local cohomology with the squareclasses of the unramified quadratic field over $\mathbf Q_r$. In that field exactly one class has odd valuation and nontrivial unit norm squareclass downstairs: the field has odd residue characteristic, norm preserves the residue nonsquare condition, and a rational uniformizer has square norm. By the two-torsion half-point calculation this is exactly the local lift of $p$ for both twists. At other good primes the usual unramified condition suffices.

At $q_j$ the quotient $p$ is locally trivial, the $\phi$-image is zero, and the unique permissible full lift of the trivial class is zero. Both Shapiro coordinates of $\alpha$ have even valuation and the same residue squareclass because their product has squareclass $p=1$ locally. Thus the local correction from the diagonal kernel is the unramified squareclass $u_j$ whose sign is
$$
 \left(\frac{\epsilon\sqrt p}{\mathfrak q_j}\right)
 \left(\frac{R}{q_j}\right)=-(q_j/p)_4(-1)^{s_j}.
$$
The first symbol follows from the totally real cyclic quartic field cut out by the quartic character modulo $p$ times $\chi_{-4}$, as proved in the one-pole descent. Explicitly the residue sign of $u_j$ is $+1$ when its local squareclass is trivial and $-1$ otherwise.

For clarity, in the finite-module Cassels pairing formula for a short exact sequence, a global cocycle lift of the first argument makes its cohomological obstruction cocycle zero. The remaining terms are the local differences between that global lift and the chosen local Selmer lifts, cupped with the second argument; see Morgan–Smith, *The Cassels–Tate pairing for finite Galois modules*, [arXiv:2103.08530](https://arxiv.org/abs/2103.08530). Here the differences vanish outside $Q$ and are represented by the diagonal classes $u_j$ at its primes. Hence for any $x\in S_\psi$,
$$
                  \langle p,x\rangle_{\rm sign}
                      =\prod_{j=1}^{m}(u_j,x)_{q_j}.
$$
The unramified class at an odd prime pairs with the valuation modulo two, proving (1). When $m=1$, the alternating form on the three-dimensional space has $-1$ in its radical; (1) is its only potentially nontrivial matrix entry. Its rank is therefore exactly zero or two. Since $S_\phi/\langle p\rangle=0$, its radical is the full two-Selmer group. The same dimension count gives the asserted bound for general $m$.
