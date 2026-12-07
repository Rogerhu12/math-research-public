# A single cubic flex detects the global two-unit class for the native E24 pairing

Keep $E':y^2=x^3-648$, $K=\mathbf Q(\omega)$ and the positive-density class of [the fixed six-torsion endpoint](2026-12-07-a-fixed-six-torsion-endpoint-for-the-whole-e24-local-pairing.md). Fix the same place over each $p$ and put $R=[4]T$, with $T$ the characteristic-zero point in that note. All field and unit normalizations on the **second** entry are those of [the original E24 source](2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md). In particular we use $S=[p^{m-1}]P_m$ on $E'$ and the original $U$, with $\operatorname{div}U=\sum_A m_A[A]$, $m_{-A}=-m_A$, $U(-X)=U(X)^{-1}$ and $U(O)=1$. The positive and negative $72$-components in $m_A$ are both included. Write $N=p^m$, $M=p^2-1$, $1\le k\le m$, $L_m=K(E'[N])$, $C_m=K(\mu_N)$, and $\zeta=e_N(P_m,\omega P_m)$. Let $\mathcal O=\mathcal O_{K,p}$, acting as external coefficients.

## A rational flex on the rank-zero curve

The flex $R$ is outside $E'[\sqrt{-3}]$. Hence $x_R^3=2592$ and $y_R^2=1944$, by the $3$-division polynomial. At $71$ it reduces to $(29,13)$. For $W=y^2/x^3$, $h=(9-8W)(1-W)/W$, we have $W(R)=3/4$, $h(R)=1$ and $(dh/dW)(R)=-8$ exactly. Since $DW=3888y/x^4$ on $E'$, $(D\log h)(R)\ne0$, with value $24\bmod71$ in the indicated orientation. In particular the first local unit has a nonzero initial slope for all sufficiently large primes of the fixed class. Put
$$
    t=\frac{3x_R}{y_R},\qquad t^6=\frac23,\qquad D_0=K(R)=K(t).
$$
The scaling $\iota(x,y)=(t^2x,t^3y)$ maps $E'$ isomorphically to $E_{-432}:y^2=x^3-432$ and sends $R$ to $R_0=(12,36)$; conversely these coordinates recover $R$ from $t$. The extension $D_0/K$ is cyclic of degree six: $K$ contains $\mu_6$, and $v_{(2)}(2/3)=1$. Its six conjugates of $R$ are precisely $[\lambda]R$ for $\lambda\in\mu_6$. Under the convention $[\omega](x,y)=(\omega x,y)$ the quotient $3x/y$ transforms by $\lambda$, as one checks on $\omega$ and $-1$.

The equality
$$
 h_{E'}(P-R)= h_{E_{-432}}\big(\iota P-R_0\big)                         \tag{1}
$$
holds as an identity of rational functions since both occurrences of $W$ are the same. The rational flex and the isomorphism in (1) fix its phase. The curve $E_{-432}$ is the rational $3$-isogenous curve to $E_{16}$, in the rank-zero isogeny class of conductor $27$. Its rank zero also follows directly from Fermat's theorem for exponent three: the coordinates $(36+y)/(6x)$ and $(36-y)/(6x)$ have sum of cubes $1$ on $E_{-432}$, and have rational inverse on the open set where their sum is nonzero. The rank status does not enter the identities below. The second slot still lies on $E'$ with the stated $U$; (1) transfers only the first slot. The corresponding Kummer character $\sigma\mapsto\sigma(t)/t$ cuts out the same field as a sixth root of $-18$, because $-18=(2/3)(\sqrt{-3})^6$.

## A division polynomial and the original small function

Let $\mathcal A$ be the $2592$ primitive $72$-points. The following are polynomials and rational functions over $C_m$:
$$
 \mathcal D(X)=\prod_{\substack{\{\pm Y\}\\e_N(Y,\omega Y)=\zeta}}
                   (x(X)-x(Y)),\qquad
 \widehat{\mathcal D}(X)=
  \mathcal D(X)^{2592}\Big/\prod_{Y\in\mathcal A}\mathcal D(Y).
$$
For $\gamma\in\mathbf F_{p^2}^{\times}$ choose $a\in6\mathcal O_K$ reducing to $\gamma$. Put $U_a(X)=U([a p^{m-1}]X)$ and let $Z$ range over its divisor, with coefficient $m_A$ where $[a p^{m-1}]Z=A$. For $B=D_0 C_m$ and $J=D_0L_m$, one has the exact identity
$$
 \begin{split}
 2592\,\operatorname{Cor}_{J/B}
          \{h(P_m-R),U(\gamma S)\}
   =-\sum_Z m_A\,\operatorname{Cor}_{B(Z)/B}
          \{\widehat{\mathcal D}(Z),h(Z-R)\}
       \qquad\text{in }K_2^M(B).                                       \tag{2}
 \end{split}
$$
The right-hand side uses closed points with their residue fields. For the proof, take the proper-curve reciprocity law for $\{\mathcal D,h(X-R),U_a\}$. The divisor of $\mathcal D$ has simple zeros at the indicated points and its only pole at $O$. Its zeros form one orbit over $B$. Indeed inertia at the single $p$-place of $K$ is already the full Lubin–Tate group $(\mathcal O_K/N)^\times$ on $L_m$; $p$ splits completely in $D_0/K$ on the chosen ray, giving linear disjointness. The Weil fibre is the orbit of the norm-one subgroup. Its multiplicity-one residues are $\{h(Y-R),U([a p^{m-1}]Y)\}$; their transfer is the left-hand symbol before multiplication by $2592$. The pole at $O$ contributes zero, as do the zeros and poles of $h(X-R)$, because $U_a(O)=U_a(R+D)=1$ for every $D\in E'[2]+E'[\sqrt{-3}]$. The remaining residues give the minus sign in (2). The normalization by the constant does not affect those residues: the global norm product of $h(Z-R)^{m_A}$ equals $1$ by ordinary Weil reciprocity for $h(X-R)$ and $U_a$ with disjoint divisors. This calculation proves independence from every lift $a$.

Both entries on the right of (2) are global units. For $h(Z-R)$, reduction of $Z-R$ cannot meet a divisor section $D$, since applying $[a p^{m-1}]$ would give zero while the reduction of $A$ retains a nonzero prime-to-residue-characteristic component. The vertical coefficient of $h$ on a good model is zero by its $[2]$-norm $1$ (after potential good reduction at $2,3$). For $\mathcal D$, $Z$ and each primitive $72$-point in the normalizing product avoid $O$ on such a model. At any place away from $p$, none can reduce to $\pm Y$ in the Weil fibre, since its full $p^m$-part survives and the $p$-part of $Z$ has exponent at most $p^{m-1}$. At $p$, $Y$ reduces to $O$. Thus all evaluations of $\mathcal D$ in the quotient have the same vertical valuation. Descending the resulting zero valuations proves the claim including primes above $2,3$.

## One localization detects divisibility in a number field

Define $\mathcal B_{m,k}(R)$ in $(K_2^M(B)/p^k)\otimes_{\mathbf Z}\mathcal O$ by taking the sum over $\gamma$ of either side of (2), with coefficients $\widetilde\gamma^{-1}/(2592M)$. A tilde denotes the Teichmüller lift. This uses the full original $\chi=\operatorname{Teich}(\psi_{E'}\bmod p)$ projection; the first rotation can be moved to the second entry and to the output with exponent $p+1$, as in [the oriented rational formula](2026-12-07-one-rational-e24-division-ratio-and-a-strict-drop-in-observation-order.md). Thus the localization at the chosen place, evaluated with $\zeta^{N/p^k}$, is the full original local Hilbert value with the first test (1). The local invariant is compatible with corestriction. All operations take place in the same external coefficient embedding; no application of coefficient Frobenius has been made to the second slot.

For $\lambda\in\mu_6$, $h(P_m-[\lambda]R)=h([\lambda^{-1}]P_m-R)$. The automorphism $P_m\mapsto[\lambda^{-1}]P_m$ fixes $B$ (its norm is $1$). Moving it across the transfer takes $U(\gamma S)$ to $U(\gamma\lambda S)$. Relabeling the full sum, and using that the Teichmüller lift of $\lambda\bmod p$ is $\lambda$ in the chosen embedding, gives
$$
                  \mathcal B_{m,k}([\lambda]R)
                       =\lambda\,\mathcal B_{m,k}(R).                  \tag{3}
$$
The action of $\operatorname{Gal}(D_0/K)$ on this element is given by (3), since it extends to $J$ acting trivially on $L_m$. There are exactly six primes over $p$ in $B$, permuted transitively by this group: $C_m/K$ is totally ramified at its single $p$-place and $D_0/K$ splits there (the selected Frobenius fixes $R$). In particular their localizations are all unit multiples of one another after transport. Away from $p$ every localization is zero in $K_2^M(B_v)/p^k$ by (2) and the tame Hilbert formula for two units. Complex places give zero.

Since $\mu_{p^k}\subset B$, the norm-residue theorem in degree two and a choice of its generator identify $K_2^M(B)/p^k$ with $\operatorname{Br}(B)[p^k]$ with its indicated Tate factor. The Brauer–Hasse–Noether injection into the sum of all local Brauer groups is injective after finite free extension of coefficients. Consequently
$$
 \mathcal B_{m,k}(R)\ne0
  \quad\Longleftrightarrow\quad
   \operatorname{loc}_{v_0}\mathcal B_{m,k}(R)\ne0                      \tag{4}
$$
at the **specified** place $v_0$ used for (1). This statement is about divisibility of the displayed global class, not a sum of its local invariants. For $k\le3$, either side of (4) is sufficient for finiteness of the usual $\Sha(E_{24}/\mathbf Q)[p^\infty]$. Formula (4) and the rank-zero identification (1) leave open whether the specified global class is nonzero for infinitely many $p$.