# The complete second anticyclotomic elliptic-unit derivative at every finite precision

Fix $E_j:y^2=x^3+37^j$, $j=1,3$, and a sufficiently large good inert prime as in [R1231](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md). Write $K=\mathbf Q(\sqrt{-3})$, $\Phi=K_p$, $\mathcal O=\mathcal O_\Phi$, $\Gamma=\operatorname{Gal}(K_\infty/K)$ for the anticyclotomic $\mathbf Z_p$-extension, choose $\gamma$ generating it, and put $t=\gamma-1$. The same generator is used at every level.

The original Rubin function $\mathscr L_j(t)\in\mathcal O[[t]]$ satisfies
$$
 \operatorname{ord}_t\mathscr L_j
 \ge \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E_j/\mathbf Q).
 \tag{1}
$$
The base usual Selmer injection, equality of the two corank conventions, the signed main conjecture, and the rank at least two are in R1231. In particular $\mathscr L_j=t^2 B_j$ with $B_j\in\mathcal O[[t]]$. If the entire usual primary group is infinite, then $B_j(0)=0$ exactly. The following two computations give $B_j(0)$ at any prescribed integral precision. Neither requires a first-digit unit.

## One local class at the $n$-th anticyclotomic layer

Let $\Psi_n$ be the completion of $K_n$ above $p$, with $G_n=\langle\gamma\rangle$ of order $N=p^n$. Use the CM lattice $\mathcal T=T_pE_j$ of rank one over $\mathcal O$, and its Weil dual $\mathcal T^\vee(1)$. Let $z_{j,n}$ be the original anticyclotomic specialization of the global system of elliptic units. The signed generator and all actions here use the dual lattice convention, before the conjugation which inverts $\gamma$.

Burungale–Kobayashi–Ota construct $z_{j,n}$ in Proposition 3.1 and define the Rubin function by
$$
 \operatorname{loc}_p z_{j,\infty}=\mathscr L_j\,v_+
$$
in Definition 3.13. Here the root number of each of our curves is positive. Their (2.7), Lemma 2.2(1), and Lemma 2.3(1) give
$$
 M_n=H^1(\Psi_n,\mathcal T^\vee(1))=
   \mathcal O[G_n]v_{+,n}\oplus\mathcal O[G_n]v_{-,n}.
$$
These are integral specializations of the Iwasawa modules. $K$ has class number one, the prime is good inert and $p\ge5$, and the local unit splitting assumed in the earlier signed theorem is proved for these primes. The signs and the actual Selmer inequality used in this application are those of R1231. [Burungale–Kobayashi–Ota, JIMJ 2024, §§2.2, 3.1.2 and 3.3.1](https://doi.org/10.1017/S147474802300021X)

Set $\mathcal N_n=\sum_{i=0}^{N-1}\gamma^i$ and $\mathcal D_{2,n}=\sum_{i=0}^{N-1}\binom i2\gamma^i$. Then, in the complete module $M_n/p^nM_n$,
$$
 \boxed{\ \mathcal D_{2,n}\operatorname{loc}_p z_{j,n}
       = B_j(0)\,\mathcal N_n v_{+,n}
       = B_j(0)\operatorname{res}_{\Psi_n/\Phi}v_{+,0}.\ } \tag{2}
$$
Indeed $t\sum i\gamma^i=N-\gamma\mathcal N_n$ and $t\mathcal D_{2,n}=\binom N2-\gamma\sum i\gamma^i$. As $N$ is odd, $t^2\mathcal D_{2,n}\equiv\gamma^2\mathcal N_n=\mathcal N_n\bmod N$ and $t\mathcal N_n=0$. Multiplying $\operatorname{loc}_p z_{j,n}=t^2B_j(t)v_{+,n}$ proves the first equality. The second follows by restriction after corestriction and the compatibility of the generators. The coefficients of $\mathcal N_n$ are all $1$. Freeness of $M_n$ therefore shows that the exact order of the class in (2) is
$$
 p^{\,\max(0,n-v_p(B_j(0)))}.
$$
For the single scalar reader one may pair (2) with the dual $v^\perp_{-,n}$ of BKO (2.12) using their local Tate pairing. The sum of the pairings with the conjugates of $v_{+,n}$ is $1$, by augmentation of (2.12).

Thus any nonzero value on the left side of (2), at any one finite level, implies finiteness of the entire usual $\Sha(E_j/\mathbf Q)[p^\infty]$. Infinite primary group forces the original complete second class to be divisible by $p^n$ at every $n$. This assertion concerns the actual twisted elliptic-unit localization and its second derivative. It does not assert vanishing of higher Taylor coefficients of the signed measure. No converse from primary finiteness to $B_j(0)\ne0$ is used.

## A formula from the interpolated odd layers alone

One may take $F=\mathscr L_j$, or $F=\mathscr L_j/\mathscr L_5$, where the fixed rank-zero partner's signed function is a unit outside a fixed finite exceptional set by R1231. Put $H=F/t^2$. The valuations of $H(0)$ and $B_j(0)$ are equal. Fix coherent signed generators once. For $i\ge1$ put $a_i=2i-1$, $P_i(t)=\Phi_{p^{a_i}}(1+t)$, $b_i=\zeta_{p^{a_i}}-1$ for a primitive root of that order, and define
$$
 C_i=-\operatorname{Tr}_{\Phi(\zeta_{p^{a_i}})/\Phi}
 \left(
 \frac{p^i F(b_i)}
 {b_i^3 P'_i(b_i)\prod_{k<i}P_k(b_i)}
 \right).
$$
For every $s\ge1$ one has the integral formulas
$$
                    C_i\in p^{i-1}\mathcal O,\qquad
                    H(0)\equiv\sum_{i=1}^s C_i\pmod {p^s}. \tag{3}
$$
An unramified coefficient field extension works without changing the formula. To prove it, divide $H$ in $\mathcal O[[t]]$ by the distinguished polynomial $D_s=\prod_{i\le s}P_i$ and denote the remainder by $R_s$. Because $D_s(0)=p^s$, $R_s(0)\equiv H(0)\bmod p^s$. Interpolating $R_s$ at the distinct roots $b$ gives the constant term as the sum of $-p^s H(b)/(bD'_s(b))$. For $b$ of exact level $a_i$, every $P_k(b)$ with $k>i$ equals $p$. This yields precisely the trace terms in (3); the extension by the $p$-power roots is totally ramified, so all primitive roots at each level constitute one Galois orbit. The integral congruences at successive $s$ show $C_i\in p^{i-1}\mathcal O$, even though the individual summands defining its trace have denominators.

Each $F(b_i)$ uses the actual character $\chi(\gamma)=1+b_i$ on the anticyclotomic tower. By BKO Lemma 3.14 its numerator, in the single-curve case, is the imprimitive central Hecke value $L_{pf}(\phi_j\chi,1)/\Omega_j$ and its denominator is $\delta_{\chi^{-1}}(v_{+,j})$. In the ratio case take the quotient of the two exact expressions. Retain these periods, Euler factors and coherent signed local generators in all layers; an independently discarded unit at each primitive root would change the sum. A single Iwasawa-unit change $F\mapsto VF$ multiplies the final $H(0)$ by $V(0)\in\mathcal O^\times$.

In particular an infinite usual primary group forces **every** partial sum in (3) to be zero modulo its indicated precision. The condition allows the nonzero terms of different layers to cancel. A nonzero partial sum at some depth suffices, even when its residue modulo $p$ vanishes. For two fixed curves, success at any finite depth for one of them for infinitely many distinct primes suffices by the pigeonhole principle. Identifying a fixed conductor Coleman value or a finite-binomial expression with (2) or the complete sum in (3) to its indicated precision remains a separate comparison. In particular R1231's first-layer coefficient calculation does not assert such a comparison at every precision.

For the non-CM $389{\rm a}1$ branch the corresponding all-depth statement concerns a different system: [R1230](../results/R1230-one-integral-heegner-scalar-and-the-unsquared-regular-height.md) uses the integral $\mu_p$, its original Heegner first derivatives at eligible auxiliary primes of each precision, and [R1225](../results/R1225-the-second-inert-heegner-quotient-and-the-exponent-of-the-whole-primary-group.md) gives the complete second-point divisibility at all $p^n\mid \ell+1$. Those results do not identify the two curves' anticyclotomic elliptic-unit classes with Heegner derivatives on $389{\rm a}1$.
