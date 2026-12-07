# What sixteen rational points force in the inert class group

Let $K=\mathbf Q(\sqrt{-3})$ and fix the single curve
$$
 E:\ y^2=x^3+16D,\qquad D=72513834653847828539450325493
 =41\cdot1768630113508483622913422573 .
$$
For every sufficiently large good prime $p\equiv5\bmod6$, put $k=\mathbf F_{p^2}$, $L=K(E[p])$, $\Delta=\operatorname{Gal}(L/K)$ and
$$
 s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q),\qquad
 r=\dim_k\operatorname{Hom}_{\Delta}(\operatorname{Cl}(L),E[p]).
$$
The homomorphisms in this formula are additive. The $k$-action is on the target. Thus $r$ counts copies of the actual residual representation in the unramified quotient. The equivalent description by the relative class group of the degree-six extension in De–Majumdar–Mondal, Theorem 3.2, uses the same character that acts on $E[p]$.

## Rank, root number and two absolute thresholds

Elkies, *Rank of an elliptic curve and 3-rank of a quadratic field via the Burgess bounds*, Theorem 1, proves that this curve has rank exactly sixteen. The sixteen points are in his (10). The root number can be computed independently of the Selmer obstruction. In Várilly-Alvarado, *Density of rational points on isotrivial rational elliptic surfaces*, Lemma 4.1, the inputs $v_2(16D)=4$, $D\equiv1\bmod4$, $v_3(16D)=0$ and $16D\equiv7\bmod9$ give $W_2=1$ and $W_3=-1$. Each prime $\ell\mid D$ has $v_\ell(16D)=1$, hence $W_\ell=(-1/\ell)$ by Proposition 4.3 of the same paper. Their product is $(-1/D)=1$. The real sign is $-1$, giving $W(E)=1$.

The $p$-parity theorem over $\mathbf Q$ gives even $p^\infty$-Selmer corank. The finite quotient of the usual $p$-primary Tate–Shafarevich group by its divisible subgroup has a perfect alternating Cassels–Tate pairing for odd $p$. Consequently $s$ is even. Kummer theory and the rational rank imply $s\ge16$. If the usual $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, its positive corank is even, so $s\ge18$. Since $r\le s\le r+1$ by De–Majumdar–Mondal, Theorem 3.2, we obtain
$$
 r\ge15\quad\hbox{at every such }p,\qquad
 r\ge17\quad\hbox{if the usual }p\hbox{-primary group is infinite}.       \tag{1}
$$
In fact $r\le16$ implies $s=16$ and $\Sha(E/\mathbf Q)[p^\infty]=0$. The result (1) concerns the unramified residual class group for this explicit curve and needs no comparison with a Coleman function from a different conductor.

## Removing the known classes

Let $d$ and $\ell$ be the $k$-dimensions of the local images at $p$ of $E(K)/p$ and $\operatorname{Sel}_p(E/K)$ respectively. The local finite Kummer space has dimension one over $k$: $[K_p:\mathbf Q_p]=2$, the formal group has $\mathbf Z_p$-rank two, and $E(K_p)[p]=0$ at these inert primes. Thus $0\le d\le\ell\le1$. Put $t=\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$.

The restriction of $K$-Selmer classes to $L$ identifies the subgroup with zero localization at $p$ with $\operatorname{Hom}_{\Delta}(\operatorname{Cl}(L),E[p])$. Here are the local verifications. The extension $L/K$ has order $p^2-1$, so restriction and taking invariants commute in degree one. It is totally ramified at the unique $p$ above $p$ by the good supersingular CM formal group. A $\Delta$-equivariant unramified homomorphism over $L_p$ vanishes: inertia acts trivially on the unramified quotient and surjectively by $k^\times$ on $E[p]$. At a good finite prime away from $p$ the finite Kummer condition is unramified. At a bad prime away from $p$, for all sufficiently large $p$ the finite Kummer space vanishes since the local point group has an open pro-residue-characteristic subgroup of finite index. The unramified local classes vanish there as well: on the potential-good additive reduction the inertia action has no invariants for large $p$. Indeed it has fixed finite image in the CM units in characteristic zero and contains a nonidentity unit; exclude divisors of its difference from $1$. If the reduction has become good over $K$, instead use the good-prime argument. Unramifiedness after restriction descends because the inertia extension has order prime to $p$. These verifications give the asserted identification.

The involution of $K/\mathbf Q$ acts semilinearly for $k/\mathbf F_p$ on each of the two $K$-spaces. Multiplication by $\sqrt{-3}$ interchanges its eigenspaces. Restriction identifies the invariant subspaces with the corresponding rational Mordell–Weil and Selmer groups modulo $p$ (quadratic degree is prime to $p$). Hence the two dimensions over $k$ are sixteen and $16+t$. In particular the strict rational-point Kummer subspace inside the displayed unramified dual class group has dimension $16-d$. Dividing by this explicit subspace leaves dimension
$$
 c=r-(16-d)=t-(\ell-d).                                            \tag{2}
$$
The sixteen published points span $E(K)/p$ over $k$ after finitely many more exclusions: they span the rational eigenspace over $\mathbf F_p$ outside their fixed finite index, and CM provides the opposite eigenspace. Formula (2) in particular yields $c=0$ if and only if $\Sha(E/\mathbf Q)[p]=0$, since $t$ is even and $\ell-d\le1$. It also accounts for the base fifteen unramified Kummer directions in (1).

## Precision available for an eventual logarithm comparison

An upper bound for a fixed logarithm's depth and a lower bound for a projected elliptic unit's depth concern different elements. For example suppose a whole unit coordinate $Y_p$ for this conductor is constructed and the analogues of the local conclusions of R1252 are proved for it,
$$
 v_p(Y_p)\ge16,\qquad
 v_p(Y_p)\ge18\ \text{whenever }\Sha(E/\mathbf Q)[p^\infty]\text{ is infinite}.
$$
These local statements are hypotheses of this paragraph. Assume also that at the selected primes an identity for the complete coordinate has been proved,
$$
 Y_p=p^a U_p\log_p\gamma+O(p^{18}),\qquad v_p(U_p)=0,
$$
with fixed algebraic $\gamma$ and a fixed integer $a$. If $v_p(\log_p\gamma)<18-a$, the first bound already forces $16-a\le v_p(\log_p\gamma)\le17-a$. Thus the rank-independent difference in absolute thresholds is two. In particular, when $v_p(\log_p\gamma)=1$ on a subsequence the asserted identity would require $a\ge15$ there, and it could detect finiteness by this digit only for $a=15$ or $16$. R1239 provides a bounded depth outside a set of small density for a fixed nontorsion multiplicative input. Its bound depends on the input and the density threshold. This supplies neither the identity nor a depth inside the indicated interval. The norm of a nontrivial $p$-inertia-character component to a fixed tame field is zero by character orthogonality. The sixteen-point input therefore yields (1) and (2); an independent bound on the remaining unramified classes, or a complete arithmetic logarithm comparison with its actual normalization, is still needed at infinitely many primes.

[Elkies, ANTS XVI](https://antsmath.org/ANTSXVI/papers/Elkies.pdf) · [Várilly-Alvarado, Algebra & Number Theory 5](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-p.pdf) · [De–Majumdar–Mondal, Theorem 3.2](https://arxiv.org/abs/2412.13022)
