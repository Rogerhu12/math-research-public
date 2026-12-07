# A fixed point of order six and two global units for the full native local pairing

Let $E':y^2=x^3-648$, $K=\mathbf Q(\omega)$ and $\delta=1+2\omega$. Use the original rational unit $U$ of [the native pairing](2026-12-07-one-ramified-steinberg-input-over-the-single-p-place-of-e24.md). Write $\operatorname{div}U=\sum_A m_A[A]$. The sum runs through primitive $72$-torsion, $m_{-A}=-m_A$, $U(O)=1$ and $U(-X)=U(X)^{-1}$. Set $G=E'[2]+E'[\delta]$. For $W=y^2/x^3$ put $h=(9-8W)(1-W)/W$. Its divisor is $\sum_{D\in G} n_D[D]$, with respective orders $6,-2,-3,1$ for the four types $O$, pure two, pure $\delta$, and mixed. We use the [full norm-fibre calculation](2026-12-07-cyclotomic-norm-fibres-in-the-complete-e24-residue-pairing.md) and the [single rational division ratio and its orientation](2026-12-07-one-rational-e24-division-ratio-and-a-strict-drop-in-observation-order.md). The [six mixed bottom units](2026-12-07-the-six-mixed-bottom-unit-values-for-e24.md) and the [two-variable finite projection](2026-12-07-a-quadratic-jacobi-sum-on-the-full-e24-translation.md) are distinct evaluations.

## One fixed endpoint on a positive-density Frobenius class

Take $Q=(97,-955)\in E'(\mathbf Q)$. It has infinite order by Nagell–Lutz, since $5\mid955$ and the discriminant is a $5$-unit. Fix $72\widetilde Q=Q$, $F=\mathbf Q(E'[72],[72]^{-1}Q)$ and a place of $F$ over $71$. The field $F$ is Galois. The CM field $K$ is contained in $\mathbf Q(E'[72])$, since conjugation acts nontrivially on the action of $\omega$ on $E'[72]$. Both $E'[72]$ and $[72]^{-1}Q$ are unramified at $71$ by good reduction and finite étaleness. Let $\sigma$ be the arithmetic Frobenius there and define the characteristic-zero point
$$
       T=-[4](\sigma^2-1)\widetilde Q\in E'[72].
$$
At an inert good rational prime $p$, the trace of rational Frobenius is zero and $\mathrm{Fr}_p^2=[-p]$ on the reduced curve. In particular $\sigma^2=1$ on $E'[72]$, since $-71\equiv1\bmod 72$. This shows both independence from the choice of $\widetilde Q$ and $\sigma T=T$. At $71$ the reduction of $T$ is $[4]Q=(8,19)$, whose doubles and triples are $(29,58)$ and $(36,0)$ respectively. Its double has nonzero $x$ and hence lies outside $E'[\delta]$. Thus $T$ has exact order six and belongs to $E'[6]\setminus G$. At this same point $W=43$, $h=30$ and $8-9/W^2=5\bmod71$, with $DW\ne0$ for $D=2y\,d/dx$ on rational functions of $x$. Therefore $(D\log h)(T)$ is a nonzero fixed algebraic number. The [exact finite-field check](../scripts/e24-fixed-order-six-endpoint.js) uses the chord law and the reduced rational function directly.

Take primes in the Chebotarev class of $\sigma$, excluding the finite ramified and bad sets and primes dividing these nonzero constants. For each choose a place of $F$ with arithmetic Frobenius **equal** to $\sigma$. These primes are inert in $K$ and are $-1\bmod72$ by the determinant on $E'[72]$. The selected embedding of $\mathbf Q(T)$ is in $\mathbf Q_p$. At that place
$$
       \overline T=\big[(p+1)/18\big]\overline Q .
$$
Indeed the formula before dividing by $72$ reads $-[4](\mathrm{Fr}_p^2-1)\overline{\widetilde Q}=[4(p+1)]\overline{\widetilde Q}$. The precise choice of place fixes which conjugate of $T$ is read. No local invariants over the other embeddings have been added.

For $1\le k\le m$, the rational mark $[p^k(p+1)/18]Q$ differs locally from $[p^k]T=(-1)^k T$ by an element of $E'_{k+1}(\mathbf Q_p)$, the formal subgroup of parameter valuation at least $k+1$. We can multiply the rational mark by $(-1)^k$ to compare with $T$ itself. Evaluating $h(P_m-\cdot)$ at the two marks gives a ratio in $1+p^{k+1}\mathcal O_{L_{m,p}}$, because $P_m$ reduces to zero and $T$ avoids the divisor of $h$. This ratio is a $p^k$th power by the logarithm and exponential. The rational EDS formula from the cited note may therefore be used at this mark without changing the local symbol. Direct evaluation at $T$ has a nonzero linear coefficient at the first graded piece since $(D\log h)(T)$ is a unit. The old-data restriction and the projection to the appropriate external Frobenius embedding are those in the native pairing.

## A six-division function gives a whole identity

Put $N=p^m$, $M=p^2-1$, $C_m=K(\mu_N)$, $L_m=K(E'[N])$, and choose an $\mathcal O_K/N$-generator $P_m$. Let $S=[p^{m-1}]P_m$ and $\zeta=e_N(P_m,\omega P_m)$. Over $B=K(T)C_m$ define
$$
       H(X)=\prod_{\substack{Y\in E'[N]\\e_N(Y,\omega Y)=\zeta}}h(Y-X).
$$
Choose $a\in6\mathcal O_K$, $a\bmod p=\gamma\in\mathbf F_{p^2}^{\times}$, and put $U_a(X)=U([a p^{m-1}]X)$. For a point $A$ of the original support denote by $Z$ the preimages of $A$ under $[a p^{m-1}]$. The multiplicity at $Z$ is $m_A$, since this morphism is étale in characteristic zero. Both $Z$ and $A$ are allowed to run through their complete Galois orbits. Every $Z$ has $p$-part of exponent dividing $p^{m-1}$.

For $Y=T,2T$ let $\ell_Y$ be the usual tangent line $y-y(Y)-3x(Y)^2(x-x(Y))/(2y(Y))$. Then
$$
       g=\ell_{2T}\left(\frac{\ell_T}{x-x(2T)}\right)^3,
       \qquad \operatorname{div}g=6[T]-6[O].
$$
The quotient inside the cube has divisor $2[T]-[2T]-[O]$, and $2T$ is a flex. At the specified $p$-place write $B_v=C_{m,p}$. In $K_2^M(B_v)$ we have
$$
 \sum_{[a p^{m-1}] Z=A}m_A\operatorname{Cor}_{B_v(Z)/B_v}
       \{g(Z),H(Z)\}
   = 6\operatorname{Cor}_{L_{m,p}/B_v}
       \{h(P_m-T),U(\gamma S)\}.                                      \tag{1}
$$
The sum is over closed points, equivalently over geometric points with the usual Galois grouping. The two support sets on the left and in $\operatorname{div}H$ are disjoint by their $p$-orders. Neither contains $O$ or $T$ and $U_a(O)=U_a(T)=1$.

To prove (1) take the three entries $\{g,H,U_a\}$ on the proper curve. Summing tame residues with transfer gives zero. At a zero or pole of $U_a$ the residue is the term on the left. At a point $Y-D$ of the divisor of $H$ the middle entry contributes the opposite sign, with multiplicity $n_D$; the last entry is $U([a p^{m-1}]Y)$, independent of $D$. Since
$$
 \prod_{D\in G} g(Y-D)^{n_D}
        =c\,\big(h(Y-T)/h(Y)\big)^6
$$
by equality of divisors, a constant $c\in K(T)^\times$ is the only ambiguity. Its transfer vanishes, because $Y\mapsto -Y$ belongs to the norm-one Weil orbit and $U$ is odd. For the same reason the transferred symbol with $h(Y)$ is killed by $2$, since $h$ is even; its coefficient is $6$. The orbit on $Y$ over $B_v$ is the full norm-one orbit by the CM Lubin–Tate description. This proves (1). This is the usual proper-curve reciprocity for Milnor $K_3$, in [Suslin, ICM 1986, (4.4) and (4.5.1)](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1986.1/ICM1986.1.ocr.pdf).

The signed weighted sum of (1) with coefficients $\widetilde\gamma^{-1}/(6M)$ gives the original two projectors in the order-$p^k$ Hilbert symbol. Here $\widetilde\gamma$ is the Teichmüller lift. Local corestriction identifies the two Hilbert exponents by the local invariant, using the same $\zeta^{N/p^k}$ at both fields. Moving the first rotation to the value and the second entry supplies the norm exponent $p+1$ as in the cited rational-ratio note. Thus the modulus has undergone no loss.

## Both entries can be made global units

Let $\mathcal A$ be all primitive $72$-points, so $|\mathcal A|=2592$. Set
$$
    \widehat g(X)=g(X)^{2592}/\prod_{Y\in\mathcal A}g(Y).
$$
In (1) substitution of $\widehat g$ for $g$ multiplies the identity by $2592$: the extra constant pairs with the norm of $\prod_Z H(Z)^{m_A}=1$, by evenness of $H$ and oddness of $m_A$. All counts here are over full geometric orbits. The multiplier $2592$ is a unit at every prime being considered.

At a finite place away from $p$, the $p^m$-part of each $Y$ in the defining product for $H$ survives reduction; the order of the $p$-part of $Z$ is smaller. Thus $Y-Z$ avoids every component of $\operatorname{div}h$. At $p$, reduction of $Z$ cannot lie in $G$, since its image under $[a p^{m-1}]$ is a primitive $72$-point. This also proves avoidance for $Y-Z$ at $p$, where $Y$ reduces to zero. At $2,3$ pass to a field of good reduction; the vertical valuation of $h$ there is zero by $N_{[2]}h=1$ (at the generic point of the special fibre the norm multiplies its common valuation by four). Hence $H(Z)$ is a global unit. For $g(Z)$, both $Z$ and $Z-T$ stay away from $O$ at every place: their images are $A$, whose prime-to-residue component is nonzero, since it is primitive at both $2$ and $3$. All $Y\in\mathcal A$ and $Y-T$ have the same avoidance, since subtracting a point of exponent six cannot remove either the top $8$ or the top $9$ component. Consequently $g(Z)$ and the $g(Y)$ have the same vertical valuation in each good model, including after passage to good reduction at $2,3$. The normalization shows that $\widehat g(Z)$ and its inverse are integral at every finite place.

The right side of (1), after the original rotations, is therefore a specified localization of a sum of global symbols of two units. At places away from $p$ their order-$p^k$ Hilbert symbols vanish. Reciprocity imposes a relation across the places over $p$ of $K(T)C_m$; the proof uses the selected one fixed above, without replacing its value by that sum. A nonzero value of the indicated projected localization with $k\le3$ would imply usual $\Sha(E_{24}/\mathbf Q)[p^\infty]$ finite by the native $p^3$ condition. The calculation does not prove such nonvanishing on infinitely many primes of the Frobenius class.