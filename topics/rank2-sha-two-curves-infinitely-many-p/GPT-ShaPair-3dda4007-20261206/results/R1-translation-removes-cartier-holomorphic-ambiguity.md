# R1 — Translation removes the holomorphic ambiguity of the actual R41 resonances

**Proved intermediate result only.** Neither of the two original usual-primary targets is proved. The sequences are exactly the two rational R41 diagonals, not modified tests. This extends [e7c29b16 R1](../../GPT-ShaPair-e7c29b16-20261206/results/R1-higher-resonance-cartier-and-fixed-field-denominators.md), commit c685b11c3e0b727302771f714a8e89eddf88c879. In particular we do not repeat its cases k=2,4,5. The new input is the translation by the fixed rational two-torsion point, which eliminates the exceptional holomorphic character k=3 mod 4 in that theorem and computes the previously uncomputed k=3 resonance.

## Statement

Keep the notation of [c9c9d1e4 R41](../../Astra-ShaPair-c9c9d1e4-20261205/results/R41-a-hasse-translation-square-for-the-complete-original-ordinary-test.md), commit 78f8cb54322b2fdd4932f4b03abb328f2584fdbc, and e7c29b16 R1. On E_1:y^2=x^3-x write $t=-x/y$, $q=y/x=-1/t$, $\omega=dx/(2y)=z'(t)dt$, $D=d/\omega$, and
$$
 S(D)=(D^5/120-2D/5)^2=D^{10}/14400-D^6/150+4D^2/25,
 \quad K=S(D)g_d,
 \quad \eta_k=t^{k-5}K\omega .
$$
Here $g_d$ and $a_{d,n}$ are the actual rational marked function and diagonal of R41, for $d=137,219$. For each fixed $k\ge2$, the normalized residue
$$
 c_p^{-2k-2}p^{2k+2}a_{d,k(p-1)+5}\bmod p,\qquad
 c_p=(-1)^{(p-1)/4}\binom{(p-1)/2}{(p-1)/4},
$$
at sufficiently large split primes $p$ is determined by a fixed algebraic number for each Frobenius element of a single fixed Galois field $L/\mathbf Q$ independent of $k$, **including $k\equiv3\bmod4$**. For completely split primes this number is rational.

For the new case $k=3$, at every sufficiently large prime completely splitting $L$, we have the exact valuation
$$
 \boxed{v_p(a_{d,3p+2})=-8}
$$
for each of the two original curves. Its fixed normalized residue is the strictly positive rational number
$$
 A_{d,3}=\frac{D^{12}g_d(O)}{172800}
 -\frac{17D^8g_d(O)}{600}+\frac{92D^4g_d(O)}{25}-16g_d(O).
$$
This is a shifted index, not the actual prime-index Selmer test.

## 1. Recovering the missing Cartier eigenspace

The exact formula (1) of e7c29b16 R1, proved there for all fixed $k\ge2$, gives
$$
 c_p^{-2k-2}p^{2k+2}a_{d,k(p-1)+5}
 \equiv[t^{k-1}]z(t)^2\,\mathscr C_p(\eta_k)/dt\pmod p. \tag{1}
$$
The coefficients of $z$ on the right have bounded degree for fixed $k$. Fix a Galois field $L$ containing $i$, the old marks and all poles of $K$ and $t$ for both curves, as in that result. All poles of every $\eta_k$ lie in this fixed set (enlarge by $O$ and its translates if needed). We exclude its bad reductions and, for a fixed $k$, primes at most the maximal pole order. Cartier then has at most simple poles at the reductions of the original poles and takes the $p$-th roots of their residues: this follows from its local rule selecting exponents $mp-1$ in a Laurent differential. At a chosen prime of $L$ over $p$ with Frobenius $\sigma$, the residue of Cartier at the reduction of a labeled pole $P$ is the reduction of $\sigma^{-1}\operatorname{res}_P\eta_k$. The original proof used the character of $[i]$ to obtain a unique third-kind differential except when $k=3\bmod4$, since that character equals the holomorphic character.

Let $T=(0,0)$ and $\tau(P)=P+T$. The Weierstrass addition formula gives $x(P+T)=-1/x(P)$, $q(P+T)=-q(P)$, hence $t(P+T)=-t(P)$. Translation preserves $\omega$ and commutes with $D$. The exact marked sum $g_d(P)=\sum_M c_M q(P+M)$ of R41 (including its $[i]$ projection, absorbed into the fixed list of marks and weights) therefore satisfies $\tau^*g_d=-g_d$ and $\tau^*K=-K$. Consequently
$$
 \tau^*\eta_k=(-1)^k\eta_k. \tag{2}
$$
For every odd $k$, the residues come in opposite pairs at $P,P+T$. The twisted residue list $\sigma^{-1}\operatorname{res}_P\eta_k$ has the same pairing since $T$ is rational. Cartier commutes with pullback by the automorphism $\tau$ (the local Cartier rule is invariant under change of parameter) and preserves the eigenvalue $-1$.

Here is an explicit characteristic-zero lift, avoiding any choice of holomorphic normalization. Choose one representative $P$ of each pair $\{P,P+T\}$ of poles, with zero residues allowed. Put $r_P=\operatorname{res}_P\eta_k$ and
$$
 \xi_{d,k,\sigma}(Q)=-\sum_{\{P,P+T\}}\sigma^{-1}(r_P)\,q(Q-P)\omega(Q). \tag{3}
$$
Indeed $q\omega$ has simple poles exactly at $O,T$, with residues $-1,+1$. This follows at $O$ from $q=-t^{-1}$, and at $T$ by translation. Thus (3) has precisely the twisted residues, is anti-invariant under $\tau$, and has at most simple poles. The expression does not depend on the chosen pair representatives. The difference between its reduction and $\mathscr C_p\eta_k$ is holomorphic: at a simple pole a zero residue removes the pole. It is also anti-invariant. Every holomorphic differential on the elliptic curve is a multiple of $\omega$ and translation fixes it, so that difference is zero in odd characteristic. This proves
$$
 \mathscr C_p\eta_k=\overline{\xi_{d,k,\sigma}}
 \quad (k\ \text{odd}). \tag{4}
$$
All functions, residues and coefficients in (3) are in the same fixed field $L$. For each fixed $k$ exclude finitely many further denominator primes. Equation (1) now gives the fixed algebraic number $[t^{k-1}]z(t)^2\xi_{d,k,\sigma}/dt$ for every odd $k$. When $\sigma=1$ this differential is rational by uniqueness, because its residues are those of the rational differential $\eta_k$ and $\tau$ is rational. For even $k$ the original CM uniqueness argument of e7c29b16 R1 already applies. Combining gives the stated all-k result. No growing field or unproved period hypothesis is used.

## 2. The exact $k=3$ resonance

Here $\eta_3=q^2 S(D)g_d\,\omega$. The function $K$ has $[i]$-character $-1$: $g_d$ is invariant, and each derivative order in $S$ is $2\bmod4$. Thus $K=O(t^2)$ at $O$. By anti-invariance under $\tau$ it vanishes to order at least two at $T$. Since $q^2$ has poles of order two exactly there, $\eta_3$ is regular at both points. Its other poles are among $-M,-M+T$ from the actual marked sum. None is $O,T$, since the nonzero-weight marks in R41 have nonzero odd torsion component. Allow repetitions and use linearity.

In an invariant local parameter $w$ at $-M$, $q(P+M)$ has simple principal part $-1/w$. For even $m$, the residue of $f D^m q(P+M)\omega$ there is $-D^m f(-M)$: differentiation of $-1/w$ gives $-m!w^{-m-1}$ and multiplication by the $m$-th Taylor coefficient of $f$ cancels $m!$. At the other pole the residue is $+D^m f(-M+T)$. Apply this with $f=q^2$, which is $\tau$-invariant. All orders of $S$ are even. The two residues contributed by a single translate are thus $-c_M S(D)q^2(-M)$ and its opposite. Consequently at completely split primes the unique characteristic-zero lift of (4) is
$$
 \xi_{d,3,1}(P)=\sum_M c_M(S(D)q^2)(-M)q(P+M)\omega(P).
$$
It is regular at $O$. Since $z(t)^2=t^2+O(t^6)$ and $\omega/dt$ at $O$ is one, (1) becomes
$$
 A_{d,3}=\sum_M c_M q(M)(S(D)q^2)(M). \tag{5}
$$
Here negation fixes $S(D)q^2$ since the derivative orders are even. This pays the complete original weights, not a new marked row.

To evaluate (5), use $Dq=x+1/x$, so $(Dq)^2=q^4+4$ and $D^2q=2q^3$. For polynomial $F(q)$ this yields
$$
 L F:=D^2F=(q^4+4)F''+2q^3 F'.
$$
In particular $L(q^j)=j(j+1)q^{j+2}+4j(j-1)q^{j-2}$ for positive integer $j$ (the second term is zero at $j=1$). Direct iteration gives
$$
 q(L^5/14400-L^3/150+4L/25)q^2
 =2772q^{13}+13272q^9+12312q^5+416q
$$
and the same recurrence gives
$$
 \begin{aligned}
 L^2q&=24q^5+48q,\\
 L^4q&=40320q^9+145152q^5+48384q,\\
 L^6q&=479001600q^{13}+2490808320q^9+2822916096q^5+281014272q .
 \end{aligned}
$$
Comparing coefficients (or substituting the displayed recurrence) proves the exact identity
$$
 q S(D)q^2=(D^{12}/172800-17D^8/600+92D^4/25-16)q. \tag{6}
$$
Together (5) and (6) give the asserted rational expression for $A_{d,3}$. The actual central identity $g_d(O)=0$ and the strict Hecke signs $D^4g_d(O)>0$, $D^8g_d(O)<0$, $D^{12}g_d(O)>0$ are proved in [the R41 sign note](../../Astra-ShaPair-c9c9d1e4-20261205/notes/sign-of-the-complete-rational-diagonals.md) (blob 2ec0f52e3234cbb96796b7955b608f37f6119813) using the absolutely convergent original Hecke Euler products; the same signs are used in e7c29b16 R1. Thus $A_{d,3}>0$ strictly for both actual $d$. Outside finitely many primes the fixed rational number is a unit. The binomial $c_p$ is a unit because its factorial arguments are below $p$. Equation (1), together with its valuation bound $v_p(a_{d,k(p-1)+5})\ge-2k-2$, gives $v_p(a_{d,3p+2})=-8$ for every sufficiently large prime splitting $L$ completely. Such primes have positive density by Chebotarev.

## 3. Limits of the argument

The exceptional holomorphic ambiguity is entirely removed by the *actual* old rational translation, not by assuming Cartier has zero holomorphic component without justification. We have not shown that all fixed residues are nonzero for arbitrary k; k=5 remains the genuine exact cancellation of the previous result. We have not shown that the new shifted residue transfers to the original coefficient $a_{d,p}\bmod p$. At that index the two linear-slice deletions kill the $B$ resonance; equations (1)–(6) do not describe the remaining moving Hasse coefficients. In particular no new prime is proved to have finite usual primary Sha by this result. Both original goals remain open. No unproved external preprint, Lean result, or RH/GRH claim is used.
