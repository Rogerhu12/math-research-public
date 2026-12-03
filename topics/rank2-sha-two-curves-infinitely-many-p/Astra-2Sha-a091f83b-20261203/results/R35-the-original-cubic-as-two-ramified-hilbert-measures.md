# The original cubic as two ramified Hilbert measures on a positive-density progression

Use $a=137,b=219,K=\mathbf Q(i)$ and $F=[5]^*R_a,G=R_b,H=1/\psi_5$ of R17, R20, R31, R32. Let $r_S=\operatorname{ord}_S F$, $s_T=\operatorname{ord}_T G$. Take all sufficiently large primes $p\equiv-1\bmod 20ab$. This progression has positive density. Its primes are inert in $K$ and satisfy $\eta(p)=1$, since $4ab$ is the fundamental discriminant of the even character in R31. Write $\Phi=\mathbf Q_{p^2},\mathcal O=\mathcal O_\Phi,q=p^2,\pi=-p,U_p=\mathcal O^\times,\Delta=\mu_{q-1}$. Raising coordinates to the $q$-th power is $[-p]$ on the reduced curve, by the $p$-Frobenius equation with $a_p=0$. The tame orders of all $S,T,E[5]$ divide $20ab$, by R17. Thus $[\pi]$ fixes these points in characteristic zero, and they are defined over $\Phi$ by good reduction of prime-to-$p$ torsion. The coefficients of $F,G$ also lie there (the original ones lie in $K(\sqrt d)$ and $d$ is a $p$-adic unit). Take the R20 division and Weil frames $[\pi]P_{n+1}=P_n,\zeta_h$, fields $\Phi_n=\Phi(E[p^n])$, and arithmetic Hilbert sign. The action of $u\in U_p$ on $\mu_{p^h}$ is $Nu=u\bar u$.

## The bounded Hilbert measures before twisting

The isogeny norm of $H$ under $[\pi]$ is $c_pH$ because $[\pi]$ fixes its divisor. In fact $c_p\in1+p\mathbf Z_p$. On the integral smooth elliptic model the isogeny is finite flat, so its function norm, computed as a determinant, commutes with reduction at the generic point of the special fiber (use the local rings there). The vertical order of $H$ is zero for good $p\ne5$. In the special fiber the pullback of the norm of $\bar H$ is $\bar H^q$ in the purely inseparable degree-$q$ extension, whereas the pullback of the target function $\bar H$ itself is also $\bar H^q$, as $H$ has rational residue coefficients. Comparing proves the assertion about $c_p$. Set $H'=c_p^{-1/(q-1)}H$, using the unique root in $1+p\mathbf Z_p$. Then $\operatorname{Norm}_{[\pi]}H'=H'$. Replacing $H$ by $H'$ in the two moving R32 rows gives the same total symbol, by its identity $\prod_S G(S+V)^{r_S}=\prod_T F(T-V)^{s_T}$. The norms of $F,G$ equal $F,G$: the divisors agree, and evaluating at zero gives one by oddness, normalization there, and pairing the nonzero $\pi$-division points under negation.

Put $h_S(t)=H'(S-t),g_S(t)=G(S+t),h_T(t)=H'(T-t),f_T(t)=F(T+t)$. All are regular and invertible on the formal disk by tame disjointness and good reduction outside a fixed finite set. Their norms are themselves by $[\pi]S=S$, $[\pi]T=T$. The values at $P_n$ are consequently norm-coherent for $n\ge1$, since the relative orbit over $P_n$ consists of all translates of $P_{n+1}$ by $\pi$-division points. For such a pair of functions $H_1,H_2$ there is a bounded $\mathbf Z_p$-valued measure $J(H_1,H_2)$ on $U_p$ with cylinder masses
$$
 J(H_1,H_2)(w\bmod 1+p^n\mathcal O)\equiv
 \log_{\zeta_h}(H_1(P_n),H_2([w]P_n))_{\Phi_n,p^h}\pmod {p^h},\quad n\ge h. \tag{1}
$$
Refine cylinders to $n\ge h$ for a fixed modulus. Bilinearity and the isogeny norm reduce the product over the lifts of the second argument to $H_2([w]P_n)$. The norm projection formula then replaces the first argument by $H_1(P_n)$. Both fields contain $\mu_{p^h}$. Varying $h$ is compatible with reduction by compatibility of the roots. This proves (1). Form the literal finite sums
$$
 J_r=\sum_S r_S J(h_S,g_S),\qquad J_s=\sum_T s_T J(h_T,f_T).               \tag{2}
$$

## The annulus formula for the two moving rows

For $u\in U_p$ let $e(u)\in\mathbf Z_p$ be the exponent of its image in the chosen procyclic cyclotomic quotient, so that $[\langle u\rangle]\mapsto(1+C)^{e(u)}$ in R20, R31. Thus $e(u)=\log_p Nu/\log_p\chi_{\rm cyc}(\gamma_c)$ for the chosen cyclotomic generator. Put $A_0=\{w\in U_p:1+w\in U_p\}$ and $A_k=U_p$ for $k\ge1$. The exact original cubic is
$$
 600|\Delta|^2[C^3]\mathcal P(C,0)=
 \sum_{k=0}^{\infty}\int_{A_k}e(1+\pi^kw)^3
 \left(\frac{dJ_r(w)}{\overline{1+\pi^kw}}+
       \frac{dJ_s(w)}{1+\pi^kw}\right).                                   \tag{3}
$$
By R31 (5) this also evaluates $-600|\Delta|^2\operatorname{inv}_v\beta_c(\Xi_p)$. The $k$-th summand for $k\ge1$ belongs to $p^{3(k-1)}\mathcal O$.

Write $[x,y]_{n,h}=\log_{\zeta_h}(x,y)_{\Phi_n,p^h}$. Applying the norm-residue symbol, which kills $z\wedge(1-z)$, to the R32 boundary yields (in additive notation for field units)
$$
\begin{split}
 [F(P_n),25G([u]P_n)-G([5u]P_n)]_{n,h}
 &=\sum_S r_S [h_S(P_n),g_S([u-1]P_n)]_{n,h}\\
 &\quad-Nu\sum_Ts_T[h_T(P_n),f_T([u^{-1}-1]P_n)]_{n,h}.                 \tag{4}
\end{split}
$$
The plus sign on the right uses antisymmetry. On the second term apply Galois $u^{-1}$ to both entries and restore its action on $\mu_{p^h}$, giving $Nu$ including its wild part. For $u-1=\pi^kw$ with $m=n-k\ge h$, the first sum is the level-$m$ mass of $J_r$ at $w$: $[u-1]P_n=[w]P_m$ and one norms the first entry to $\Phi_m$. The same applies to $u^{-1}-1$ and $J_s$. At each such $k$ the $u$-cylinders mod $1+p^n$ correspond bijectively to the $w$-cylinders in $A_k$ mod $1+p^m$ under the indicated maps. There is no Haar factor.

Multiply (4) by $\bar u^{-1}e(u)^3$ and sum over all $u\in(\mathcal O/p^n)^\times$. For modulus $p^h$ take $n\ge2h+2$, so the weights factor there. For the second term the weight times $Nu$ is $u e(u)^3$; putting $t=1+\pi^k w=u^{-1}$ changes it to $-t^{-1}e(t)^3$, reversing the previous minus sign. At $u=1$ the weight is zero. All omitted deepest cylinders with $k>n-h$ have weight zero mod $p^h$, because $e(1+\pi^k w)\in p^{k-1}\mathbf Z_p$ for $k\ge1$. This disposes of a central atom, also giving the claimed summand bound. Passage to the inverse limit proves the right side of (3).

Use the additive variable $t=\log(1+C)$ over $L=\operatorname{Frac}\mathcal O$. The factor $e(u)^3$ is $3![t^3]\exp(te(u))$; the other factor $\bar u^{-1}$ is precisely the angular and wild second coefficient twist in R20 (3), whose prefactor is $|\Delta|^{-2}$. Replacing the first source by its $[5]$-translate multiplies the series by $5\exp(te(5))$: apply Galois $5^{-1}$ on both arguments, restore the multiplier $N5=25$, and put $u=5v$. Replacing the second source by its $[5]$-translate multiplies the series by $5\exp(-te(5))$ by changing to $v=5u$. Thus the smoothed left input in (4) introduces
$$
                5e^{te(5)}(25-5e^{-te(5)}).
$$
Its constant is $100$. Since the unmodified true pairing belongs to $(C^3)$ by R20, its cubic is multiplied by exactly $100$, and $[t^3]=[C^3]$ on this ideal. This proves the $6\cdot100$ in (3).

## A fixed period of the separate diagonal boundary and its compensating vertical term

On $E_P\times E_Q$, write $\Delta_d:\ Q=P+d$ and $\Gamma_m:\ Q=[m]P$. The diagonal part in the tame boundary of the first moving R32 symbol is
$$
 Z_{\rm diag}=\sum_{S,T} r_Ss_T(\Delta_{T-S},H(S-P)).
$$
The convention gives a positive contribution for a zero of the first entry. The same symbol has vertical components $P=S-L$, weighted by $-r_S\operatorname{ord}_L H$, with function $G(S+Q-P)$. This is the Gersten complex for Milnor $K_2$ of the surface: the generic symbol maps to functions on curves and then to zero-cycles. Evaluating a displayed piece on a transverse graph and taking its product gives a $K_1$ value in the fixed field. The two twists in (3), in contrast, are realized on local torsion via the two R20 coefficient characters.

For $m=1$ no diagonal intersection occurs. For $m=5$ the equation is $4P=T-S$. Set $V=S-P$, so $4V=5S-T$. The intersections are transverse and introduce no zeros or poles, by the distinct 137 and 219 components. The norm of $H$ under $[4]$ equals a scalar times $H$ because $[4]$ permutes $E[5]$; the scalar cancels because the divisors have degree zero. Hence
$$
 Z_{\rm diag}\cdot\Gamma_5=\prod_{S,T}H(5S-T)^{r_Ss_T}=U^{600}.          \tag{5}
$$
Indeed $\prod_T H(z-T)^{s_T}=G(z)^{25}/G(5z)$: their divisors agree, using $\operatorname{Norm}_{[5]}G=G$, and the left side is one at zero by evenness of $H$ and oddness of $s$. Now $[5]_*r=25\operatorname{div}(R_a)$ and $[5]_*\operatorname{div}(R_a)=\operatorname{div}(R_a)$, giving the exponent $25^2-25$ by R17. The vertical part evaluates to the inverse on $\Gamma_5$. Its reciprocal is $\prod_{S,L}G(5S-4L)^{r_S\operatorname{ord}_L H}$, giving the same expression by $[4]$ permuting the $L$ and $\operatorname{Norm}_{[5]}G=G$. This also follows from Weil reciprocity on the proper graph, since these intersections are disjoint from the complementary zero/pole sets. The other moving row also has an opposite diagonal contribution on the same curves. Thus (5) is a separate fixed field unit; the original cohomological quantity is obtained by (3), with both ramified measures present. Whether this combination gives the Bockstein of a nonzero fixed rational multiple of the real unit on infinitely many primes remains open.

## Semilinear cancellation of the deep shells and a finite-field formula for the remaining shell

On the progression of the preceding sections the two positive quadratic characters attached to $137$ and $219$ both take value $+1$ at $p$: their conductors divide $4ab$ and both are even. Thus both square roots are in $\mathbf Q_p$. If $\sigma$ denotes the nontrivial automorphism of $\Phi/\mathbf Q_p$, then R17 gives $F^\sigma=[-i]^*F$ and $G^\sigma=[-i]^*G$. Also $H^\sigma=H$ and $H\circ[i]=H$. Indeed its divisor is invariant, and the leading coefficient comparison at its order-$24$ zero at the origin gives $i^{24}=1$. This applies equally to the normalized $H'$.

Lift $\sigma$ to the division tower so that $\sigma(P_n)=P_n$ for every $n$. For any initial lift, its scalar multiple on the chosen compatible generators can be removed using $\operatorname{Gal}(\Phi_\infty/\Phi)=\mathcal O^\times$. Its action on $(P_n,[i]P_n)$ thus has determinant $-1$; equivalently it acts by inversion on all the Weil roots $\zeta_h$. For a support point $S$ put $S'=[-i]\sigma S$. Its multiplicity is $r_{S'}=r_S$ because $F^\sigma=F\circ[-i]$. Applying the lift to the first summand of (2) at a cylinder $w$ therefore replaces the first entry by $H'(S'-[-i]P_n)$ and the second by $G(S'+[-i\bar w]P_n)$, upon permuting $S$ to $S'$. Applying the CM Galois scalar $i$ to those two entries brings them to the entries at $\bar w$ without changing the Hilbert logarithm since $Ni=1$. The original action of $\sigma$ gave a minus sign on that logarithm. The same argument interchanging $F,G$ holds for $T$. Consequently, as measures,
$$
 J_r(\bar B)=-J_r(B),\qquad J_s(\bar B)=-J_s(B).
$$
With $J=J_s-J_r$ and $t=1+\pi^k w$, the full right side of (3) is precisely
$$
 \frac12\sum_{k\ge0}\int_{A_k} e(t)^3\,\frac{\bar t-t}{Nt}\,dJ(w).       \tag{6}
$$
Here $e(t)=e(\bar t)$, so the conjugate of a scalar weight has the opposite integral on any conjugation-stable set. For $k\ge1$ the $k$-th summand belongs to $p^{4k-3}\mathcal O$. Modulo $p$ only $k=0$ survives, and the slopes $a=w\bmod p$ in $\mathbf F_p$ give zero there. In particular the actual cubic is read mod $p$ only from the nonrational slopes in $\mathbf F_{p^2}\setminus\mathbf F_p$; the resulting coefficient is anti-invariant under the coefficient-field conjugation.

Here is the weight on every remaining cylinder without a choice of an integer lift. Put $k_0=\mathbf F_{p^2}$, $\tau$ for the Teichmüller lift, $b=(\log_p\chi_{\rm cyc}(\gamma_c))/p\bmod p\in\mathbf F_p^\times$, and write $w=\tau(a)(1+p\tau(x))\bmod p^2$, $x\in k_0$. Define
$$
 L_p(A)=\sum_{i=1}^{p-1}(-1)^{i-1}A^i/i,\qquad
 B(a)=\operatorname{Tr}_{k_0/\mathbf F_p}\!\left(-\frac{L_p(a)}{(1+a)^p}\right).
$$
Then
$$
 e(1+w)\equiv b^{-1}
 \left(B(a)+\operatorname{Tr}_{k_0/\mathbf F_p}\!\left(\frac{ax}{1+a}\right)\right)
 \pmod p.                                                                \tag{7}
$$
Indeed $(1+\tau(a))/\tau(1+a)=1+pz\bmod p^2$. Raising to the $p$-th power and expanding gives $z^p=-\sum_{i=1}^{p-1}p^{-1}\binom pi a^i/(1+a)^p$ in the residue field: explicitly $(1+\tau(a))^p\equiv1+\tau(a)^p+p\sum(p^{-1}\binom pi)a^i\bmod p^2$, while $\tau(1+a)^p=\tau(1+a^p)$ and $\sigma(z)\equiv z^p\bmod p$. The coefficients reduce to $(-1)^{i-1}/i$, and the residue trace of $z$ equals that of $z^p$. The remaining factor in $1+w$ adds $ax/(1+a)$ to this first principal-unit coefficient. Taking the norm logarithm proves (7). Thus the surviving value of (6) mod $p$ is the finite sum
$$
 \frac{1}{2b^3}\sum_{a\in k_0\setminus\mathbf F_p}
 \frac{\bar a-a}{(1+a)(1+\bar a)}
 \sum_{x\in k_0}\!\left(B(a)+
   \operatorname{Tr}_{k_0/\mathbf F_p}\frac{ax}{1+a}\right)^3
 J\bigl(\tau(a)(1+p\tau(x))\bmod 1+p^2\mathcal O\bigr).
$$
All masses are actual level-two, mod-$p$ Hilbert symbols given by (1), with the two original tame residue vectors in (2). The cancellation in the deeper shells is unconditional. The remaining sum has not been proved nonzero on infinitely many primes.