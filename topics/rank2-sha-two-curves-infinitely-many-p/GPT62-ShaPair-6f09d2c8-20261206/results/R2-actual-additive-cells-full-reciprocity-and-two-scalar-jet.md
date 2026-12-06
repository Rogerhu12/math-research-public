# R2. Full reciprocity of the actual additive Fourier cells and a two-scalar Hasse jet

**Proved intermediate result; no new successful study prime.** Continue R1 and actual R47 of Astra-ShaPair-c9c9d1e4-20261205. The prior Astra-2Sha-a091f83b-20261203 R7 fixed-dual-functions-for-every-original-additive-division-packet.md supplies fixed algebraic zero-order Fourier dual functions; we do not claim that as new. Here normalized division functions and Weil reciprocity give the entire needed jet, retaining the characteristic-p resonance. R41 of c9c9d1e4 gives the reduced integral operator as a Hasse translation coefficient plus a scalar times the invariant derivative.

## 1. Normalized division functions and exact reciprocity

Use $E:y^2=x^3-x$, $\omega=dx/(2y)$, $D$ its invariant derivation and $t=-x/y$ at $O$. Work in characteristic $p>3$ with the original good ordinary split hypotheses. For $n$ prime to $p$ and $B\in E[n]\setminus\{O\}$ define $F_{n,B}$ by divisor $[n]^*([B]-[O])$ and normalization $tF_{n,B}\to1$ at $O$. Existence follows from the elliptic divisor criterion: a preimage $R$ of $B$ gives group sum difference $n^2R=nB=0$. All zeros and poles are simple, and normalization gives uniqueness. Use the Weil pairing convention $F_{n,B}(P+T)/F_{n,B}(P)=e_n(T,B)^{-1}$ for $T\in E[n]$, the standard division-function construction with one inverse convention (R1 is independent of that convention).

Fix $M=4\cdot137\cdot219$, divisible by the old support orders, with $p,q$ prime to $M$. For $A\in E[M]\setminus\{O\}$ and $B\in E[q]\setminus\{O\}$,
$$\boxed{M F_{q,[M]B}(A)=-q F_{M,[q]A}(B).}$$
Indeed the divisors of $F_{q,B}$ and $F_{M,A}$ have disjoint supports except $O$ (orders divide $q^2$ and $M^2$ respectively). At $O$ the tame symbol is $-1$ (simple poles with leading coefficient 1). The norm of $F_{q,B}$ under $[M]$ is
$$M\prod_{S\in E[M]\setminus\{O\}}F_{q,B}(S)\cdot F_{q,[M]B}.$$
For its divisor, $[M]$ maps each $[q]$ fiber bijectively onto the corresponding $[q]$ fiber. The constant follows by taking leading term at $O$, using $t([M]P)=Mt(P)+O(t^2)$ and the other preimages regular and nonzero. The analogous identity holds with $q,M$ exchanged. Thus in the product of tame symbols the ratio of the two divisor evaluations excluding $O$ is $M F_{q,[M]B}(A)/(q F_{M,[q]A}(B))$. Weil reciprocity makes it $-1$, proving the exact formula without any root ambiguity.

For generic $X,Y$ put $s(X,Y)=(y_X-y_Y)/(x_X-x_Y)$ and $\ell_{X,Y}(P)=s(X,Y)-s(P,-X-Y)$. It is the chord divided by the vertical line at $X+Y$ with the indicated sign and normalization; its divisor is $[X]+[Y]-[X+Y]-[O]$ and leading term at $O$ is $1/t$. The same reciprocity calculation gives
$$\frac{F_{q,B}(X)F_{q,B}(Y)}{F_{q,B}(X+Y)}=-q\ell_{[q]X,[q]Y}(B).$$
Here the norm of the chord under $[q]$ has divisor of the chord at $[q]X,[q]Y$ and constant $q\prod_{T\in E[q]\setminus\{O\}}\ell(T)$ by leading term at $O$. Generic arguments suffice as an equality of rational functions. Also by divisor comparison and leading terms,
$$F_{q,B}(Z)F_{q,B}(-Z)=-q^2(x([q]Z)-x(B));$$
the minus sign comes from $t(-Z)=-t(Z)$.

## 2. The full actual cell in a fixed old rational function and a universal germ

Impose $q\equiv-1\pmod M$, $q\equiv1\pmod{p^2}$, with $c=\lambda_q(p)\ne0$. These are compatible for each fixed $p$ by 756ebc0c §5 and 87c62424 §4; we use that prior compatibility, not a new supply of nonvanishing. For nonzero $B\in E[q]$ let $B'=[M]^{-1}B\in E[q]$. The first reciprocity identity at $-A,B'$ gives $F_{q,B}(-A)=-(q/M)F_{M,A}(B')$.

For each original $d$ take the actual R47 rational source $g_d$ with simple old poles $A$, residues $r_{d,A}=\operatorname{res}_A(g_d\omega)$. Its complete additive cell is
$$G_{B,d}(Z)=\sum_{u\in\mathbf F_{q^2}} e_q(C_u,B)g_d(Z+C_u)
=\sum_A r_{d,A} F_{q,B}(Z-A).$$
Indeed the poles at all $A-C_u$ are disjoint for different old $A$, and residues match by the pairing eigencharacter. The difference is regular on the projective curve, hence constant; it is also in the nontrivial translation eigenspace, so zero.

Define fixed rational functions on $E\times E$ over the old support field:
$$H_d(V,Z)=\sum_A r_{d,A} F_{M,A}(V)\{s(A+Z,-Z)-s([M]V,-A)\},\qquad
R_d(V,Z)=\frac{H_d(V,Z)}{x(Z)-x([M]V)}.$$
They are defined over characteristic zero with the same normalization and reduced at good primes, requiring at most a fixed finite exclusion. For $V=B'$ the denominator has a double pole at $Z=O$ and $H_d$ at most simple pole there, so $R_d(B',Z)$ vanishes to order at least one. Evaluations in $V$ are defined at $B'$ because its nonzero $q$-order is coprime to the old $M$-orders; in particular $x([M]B')\ne x(A)$. Applying the chord identity at $X=Z-A,Y=-Z$ with $[q]A=-A$, and the product identity, gives
$$\boxed{G_{B,d}(Z)=\frac{q^2 H_d(B',[q]Z)}{M F_{q,B}(-Z)}
=-\frac1M F_{q,B}(Z)R_d(B',[q]Z).}$$
This retains all old signed residues. On the ordinary formal disk the multiplicative coordinate gives $[q]Z=Z\bmod t^{p^2}$. Substitution into regular $R_d$ followed by the simple pole of $F_{q,B}$ proves
$$G_{B,d}(Z)\equiv-\frac1M F_{q,B}(Z)R_d(B',Z)\pmod{t^{p^2-1}}.$$
In particular all coefficients through degree $2p-2$ are retained.

## 3. Two true scalars and characteristic-p resonance

Let $J_B$ have divisor $q([B]-[O])$ and leading term $t^{-q}$ at $O$; it exists because $qB=0$. Divisor and leading-term comparison give $F_{q,B}^q=q^q J_B\circ[q]$. The rational function $h_B=(1/q)D\log J_B$ has poles at $B,O$ with residues $+1,-1$ against $\omega$. The chord function $s(Z,-B)$ has those poles and residues: at $B$ its residue is $2y(B)/(Dx(B))=1$, and its leading term at $O$ is $-1/t$ with zero constant. The potential pole at $-B$ is removable. Thus $h_B=s(Z,-B)+\kappa_B$ for a uniquely specified scalar $\kappa_B$. Logarithmic differentiation gives $D\log F_{q,B}=q h_B\circ[q]$. With $q\equiv1\pmod{p^2}$, this equals $h_B+O(t^{p^2-2})$, since substituting a coordinate change of order $p^2$ into a function with simple pole changes it by order at least $p^2-2$.

Write $U_B=tF_{q,B}$, $U_B(0)=1$. The regularized differential equation through degree $2p-3$ is
$$\partial_t U_B=b_B(t)U_B,\qquad b_B(t)=1/t+(Dt)^{-1}(s(Z,-B)+\kappa_B).$$
Here $b_B$ is regular since $Dt=1+O(t^4)$ and the polar terms cancel. Given $B$ and the actual $\kappa_B$, its coefficients are fixed. There is a unique truncated solution $\widetilde U_B\bmod t^{2p-1}$ with constant 1 and $[t^p]\widetilde U_B=0$: solve coefficient recursion through degree $2p-2$ dividing by the index except at $p$. Compatibility at $p$ holds because the actual solution exists and agrees below $p$. Equivalently divide that solution by $1+a_Bt^p$ with $a_B=[t^p]U_B$; the divisor factor has zero derivative. Therefore $U_B\equiv(1+a_Bt^p)\widetilde U_B\bmod t^{2p-1}$. One cannot delete the actual resonant scalar.

Set $\widetilde G_{B,d}=-M^{-1}\widetilde U_B R_d(B',Z)/t$, a regular germ. Then $G_{B,d}\equiv(1+a_Bt^p)\widetilde G_{B,d}\bmod t^{2p-1}$. R41 proves $\bar U_p=\Delta_p+c'D$ for the actual reduced operator of R47, where $\Delta_p$ takes the $p$th translation coefficient in a coordinate whose linear term is normalized by $\omega$. Thus $\bar U_p(t^p f)(O)=f(O)$ for regular $f$, since $D(t^p)=0$ and the translation degree-$p$ coefficient is exactly the original degree-$p$ coefficient. The composition $\bar U_pD^{p-2}$ uses only degrees through $2p-2$ and is translation equivariant. Consequently the actual cell of $K_{d,p}=\bar U_pD^{p-2}\bar g_d$ is
$$\boxed{\widehat K_{d,p}(B)=(\bar U_pD^{p-2}\widetilde G_{B,d})(O)+a_B(D^{p-2}\widetilde G_{B,d})(O).}$$
Here $D^{p-2}$ acts through $t^p$; the preceding Hasse identity gives the second term. Errors of degree $2p-1$ do not contribute. R1 yields exactly
$$W_d/c=\sum_{B\in E[q]\setminus\{O\}}w(B)\widehat K_{d,p}(B).$$
Both original curves share the true scalars $\kappa_B,a_B$ and kernel $w$, retaining their own old $R_d$. No auxiliary curve or modified local condition is introduced. Neither scalar may be chosen independently. These identities do not give the nonvanishing of either complete weighted sum.
