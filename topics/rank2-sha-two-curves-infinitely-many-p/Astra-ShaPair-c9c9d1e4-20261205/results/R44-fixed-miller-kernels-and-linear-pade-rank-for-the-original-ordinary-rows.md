# R44 — Fixed Miller kernels and linear Padé rank for the original ordinary rows

Priority: [a091 R7](../../Astra-2Sha-a091f83b-20261203/results/R7-fixed-dual-functions-for-every-original-additive-division-packet.md), immutable blob `a3285eb0021673f98d2516ee652c7b167aeab152`, already expresses the complete characteristic-zero division-grid additive packets by fixed dual rational functions; its algebraic identity applies to every division integer coprime to the old marking order. This note does not claim the first such fixed-function description. The mother topic's [raw Hankel note](../../../rank2-sha-infinitely-many-p/notes/2026-12-05-raw-original-hankel-operations-and-their-conditional-blocks.md), commit `58b0708cce72f519203d4809f61c4015ec08ec2f`, already gives the trace-order count and relative-density-one first raw Gram rank for its j=0 curve. We use that counting argument below. The additional statements here are the ordinary characteristic-p Miller identity on one fixed cover for the actual Gaussian curves, and the joint linear Padé rank of their original derivative rows.

This note gives whole-period residual Hankel ranks for the two original marked functions. The Miller eigenspace resolution and the expression of the first digit are from this session's R41. R36 already has fixed Kronecker kernels and Mellin identities. The identity here pulls each individual nonzero **additive** Miller component back to a single fixed prime-to-study-prime division cover. The norm-five evaluation of the two original curves at a five-division translate is from 421 R14, and a091 R46 already has a fixed rational source for the ordinary etale quadratic test.

Use the notation of R41, including $E:y^2=x^3-x$, $D=d/\omega$, $t=-x/y$, $p=\pi\bar\pi$ ordinary, $H=E[\bar\pi]$ etale, $D^p=\alpha D$ and $\lambda_W=Db_W/b_W$ for the normalized function with divisor $p[W]-p[O]$. The additive map $W\mapsto\lambda_W$ identifies $H$ with the roots of $X^p-\alpha X$ over the algebraic closure $k$ of the residue field. Fix an integer $N$ divisible by the orders of every prime-to-study-prime pole or marked point below, and omit a finite set of primes, including the divisors of $N$. All fixed characteristic-zero functions below and their divisors have good reduction after a further finite exclusion. Put $m=(p-1)/4$.

### One fixed cover realizes every additive Miller weight

For a fixed nonzero $P\in E[N]$ use the Miller function $M_{N,B}(X)$ of divisor $N[B]-[[N]B]-(N-1)[O]$, with leading coefficient 1 at $O$ in $t_X$, for $B=P$ or for a variable generic $B=Z$. For $B=P$ the pole at $O$ has order $N$. Define the rational function on $E$ over the fixed marking field
$$
 K_P(Z)=(-1)^N\frac{M_{N,P}(Z)}{M_{N,Z}(P)} .
$$
The variable Miller function exists rationally over the function field of $E_Z$ by the chord construction (or the principal divisor on $E$ over that function field), with the indicated normalization. In $E_X\times E_Z$ its divisor is
$$
 N\Delta-\Gamma_{[N]}-(N-1)(\{O\}\times E)+E\times C,
 \qquad C=[N]^*[O]-N[O].
$$
Indeed the generic-fiber divisor leaves just the vertical divisor $C$ to determine. Multiply locally by $t_X^{N-1}$ along the zero section and restrict. This restriction is identically 1 by normalization, the diagonal meets the section at $[O]$, and the graph meets it at $[N]^*[O]$. This proves the formula also at the vertical fibers. Restriction to $X=P$ gives
$$
             \operatorname{div}K_P=[N]^*([P]-[O]).                    \tag{1}
$$
For $S\in E[N]$ the ratio $K_P(Z+S)/K_P(Z)$ is a constant character of $S$. Distinct $P$ have distinct characters: if the ratio $K_P/K_{P'}$ were invariant under $E[N]$, it would descend along $[N]$ to a rational function of divisor $[P]-[P']$, forcing $P=P'$. Thus the $K_P$ for distinct labels are linearly independent. This proof works in every good residual characteristic prime to $N$.

For every $Z\in H-\{O\}$, Weil reciprocity for $b_Z$ and $M_{N,P}$ gives $b_Z(P)^N=(-1)^{pN} M_{N,P}(Z)^p$. The only common divisor point is $O$, where the tame sign is $(-1)^{pN}$ and the two leading units are 1. Also $b_Z^N/b_{[N]Z}=M_{N,Z}^p$, by the divisors and leading coefficients as functions of $X$. The generic variable Miller normalization specializes to the stated one here, since $[N]Z\ne O$. Consequently
$$
                       b_{[N]Z}(P)=K_P(Z)^p .                          \tag{2}
$$

Let $g$ have only simple poles, supported on nonzero $P\in E[N]$, with residues $r_P=\operatorname{Res}_{P}g\omega$. For $W\ne O$ the R41 projector satisfies
$$
              (\Pi_W g)(O)=\alpha^{-1}\sum_P r_P b_W(-P).             \tag{3}
$$
In fact $v=-\alpha^{-1}D^{p-2}x$ has principal part $-\alpha^{-1}t^{-p}+t^{-1}$, and $\Pi_W v=\alpha^{-1}b_W$. The difference $g(X)-\sum_P r_Pv(X-P)$ has at each pole only its term of degree $-p$. Its derivative is everywhere regular and hence constant. By $D^p=\alpha D$, a function whose second derivative vanishes has zero first derivative. The difference thus lies in $k(E)^p$ and every nonzero projector kills it. Translation commutes with the projector. This proves (3), including the sign of its argument.

Take now the two fixed rational functions in R41,
$$
   g_d=(f_d+f_d\circ[i])/(2\bar\lambda\sqrt d),
   \qquad f_d=D\log R_d,\qquad d=137,219 .
$$
Their actual simple-pole residues are $r_{P,d}=(n_{P,d}+i^{-1}n_{[i]P,d})/(2\bar\lambda\sqrt d)$, with $n_{P,d}=\operatorname{ord}_P R_d$ and missing labels given multiplicity zero. The two pole supports are nonempty and disjoint: the odd part of the order is exactly $d$ on every old marked divisor of that curve, and $[i]$ does not change it. The projected residues at any old pole cannot cancel because $n_{P,d}$ and $n_{[i]P,d}$ are integers and $i\notin\mathbf R$. In the ordinary residue field $r_{P,d}^{\,1/p}=(p/d)r_{P,d}$, by the quadratic coefficient and the fact that rational $p$ splits in $\mathbf Q(i)$. Define once and for all
$$
              H_d(Z)=\sum_P r_{P,d}K_{-P}(Z).
$$
These functions descend to $\mathbf Q(E)$. Indeed the integer $N$, the curve, the parameter $t$, the leading coefficient 1 and the sign $(-1)^N$ in the definition of $K_P$ are rationally defined. Hence for every characteristic-zero Galois automorphism $\sigma$ one has $\sigma K_P=K_{\sigma P}$. Since $g_d$ and $\omega$ are rational, its residues satisfy $\sigma r_{P,d}=r_{\sigma P,d}$. Reindexing the finite sum proves $\sigma H_d=H_d$. This descent is compatible with the displayed residual factor $r_{P,d}^{1/p}=(p/d)r_{P,d}$; it does not assert that each individual residue is rational.

The character independence (1), including in good reduction, gives two linearly independent functions. In particular $h=H_{137}/H_{219}$ is nonconstant. All poles of $H_d$ lie in $E[N]$, with order at most one. Equations (2)–(3) give the entire nonzero additive spectrum
$$
             (\Pi_{[N]Z}g_d)(O)=\alpha^{-1}(p/d)\,H_d(Z)^p
             \qquad (0\ne Z\in H).                                     \tag{4}
$$

### The complete single row

Choose $A$ generating $H$, and write $\xi=\lambda_{[N]A}$. For $k\ge1$ we have
$$
        (D^{4k}g_d)(O)=\alpha^{-1}(p/d)
                 \sum_{s\in\mathbf F_p^\times} (\xi s)^{4k}H_d(sA)^p.   \tag{5}
$$
The positive derivative kills the zero eigenspace. The four weights over each value of $s^4$ are equal. Indeed $[i]^*g_d=g_d$, the derivative intertwines $[i]^*$ with scalar $i$, and evaluation at $O$ is fixed. Hence the four nonzero eigenprojectors in each fourth-root orbit have equal evaluations; (4) transfers that equality to $H_d(sA)^p$. Thus for any shift $u\ge1$ the $m\times m$ Hankel matrix with entries $D^{4(u+i+j)}g_d(O)$, $0\le i,j<m$, has exact residual rank
$$
             m-\tfrac14\#\{Z\in H-\{O\}: H_d(Z)=0\}.                  \tag{6}
$$
Use the Vandermonde matrix on the distinct nonzero eigenvalues $\xi^4 s^4$ after taking one representative per fourth-power fiber; the middle diagonal is $4\alpha^{-1}(p/d)H_d(sA)^p(\xi^4 s^4)^u$. In particular the rank defect is bounded independently of $p$.

In fact (6) equals $m$ on a relative-density-one set of split primes, simultaneously for both curves. Fix a number field containing all geometric zeros of the two $H_d$ and all coefficients, and let $F$ be its degree. After finitely many exclusions reduction creates no other zeros. If a nonzero point in $H$ is a zero, it is defined over some $\mathbf F_{p^e}$, $e\le F$. Arithmetic Frobenius acts on $H$ by multiplication by $a_p(E_1)\bmod p$: its polynomial is $X^2-a_pX+p$ and it acts invertibly on the etale $p$-line. Thus $a_p^e=1\bmod p$ for some $e\le F$. Here $a_p$ is even (indeed $E_1$ has full rational two-torsion), nonzero for each sufficiently large ordinary prime, and $|a_p|\le2\sqrt p$. For $X/2<p\le X$, each possible trace $a$ thus has $a^e-1\ne0$, of absolute size $O_F(X^{F/2}+1)$, and so contributes only $O_F(1)$ possible primes for each $e$. There are $O(\sqrt X)$ traces; summing dyadic ranges proves the bound $O_F(\sqrt X)$ through $X$. This conclusion concerns the actual ranks (6) regardless of the original usual coranks.

### Low-degree relations between the two actual rows

Fix $D_0=\deg(h)\ge2$: a nonconstant degree-one morphism from the smooth elliptic curve to $\mathbf P^1$ would be an isomorphism, contradicting their different genera. In particular (7) below implies $2L\le m$ for all sufficiently large $p$. After a finite exclusion its degree is preserved. Fix $B$ bounding $1+\#\{\text{common zeros of }H_{137},H_{219}\}$; it can be chosen in characteristic zero once and enlarged at a finite set. For $u\ge1$, take the $m$ rows indexed by $i=0,\ldots,m-1$ and, in each of two curve blocks, $L$ columns $j=0,\ldots,L-1$ with entries $D^{4(u+i+j)}g_d(O)$. This matrix has column rank $2L$ whenever $p>D_0^2$, $p$ is sufficiently large in terms of the fixed data, and
$$
                    8D_0(L-1)<p-2B.                                   \tag{7}
$$
The expansion (5) and the invertible row Vandermonde show that a dependence gives polynomials $U,V$ in $s$ of degree at most $M=4(L-1)$, not both zero, with
$$
                  U(s)H_{137}(sA)+V(s)H_{219}(sA)=0
                  \quad(s\in\mathbf F_p^\times).
$$
Here one takes a $p$th root of the relation after the row Vandermonde; $\xi$, the constants in (5) and the unknown column coefficients are absorbed into the new coefficients, and $s^{1/p}=s$. Equal weights on each fourth-power fiber give the equation for *all* such $s$. If either polynomial vanishes identically, the other term and the fixed zero bound rule out a relation in (7) for sufficiently large $p$ (enlarge the fixed exclusions as needed). If their ratio is constant, the same argument uses the degree $D_0$ of $h$: after removing a gcd of degree $\le M$, the constant can match at most $D_0$ further points outside the fixed exceptions; (7) precludes this for large $p$.

For nonconstant ratio let $e$ be the degree of their gcd. The reduced map $R=-V/U:\mathbf P^1\to\mathbf P^1$ has degree at most $M-e$. In $E\times\mathbf P^1$ the fiber product $C=\{(X,z):h(X)=R(z)\}$ contains all but $\le B+e$ of the subgroup $\Gamma=\{(sA,s):s\in\mathbf F_p\}$. Here the possible common zeros of $H_d$, $s=0$ and canceled denominator points have all been counted; poles are interpreted projectively. All irreducible components of $C$ project finitely and surjectively to each factor since both maps are nonconstant finite maps. The degree of $C$ over the $z$-line is $D_0$ counted with multiplicity, so it has at most $D_0$ geometric components. For every $\tau\in\Gamma$, $C$ and $C+\tau$ have at least $p-2B-2e$ common geometric points. In the absence of shared components their intersection number is $2D_0\deg R\le2D_0(M-e)$, by the two ruling degrees (the divisor is the pullback of the diagonal on $\mathbf P^1\times\mathbf P^1$). This contradicts (7).

Each $\tau$ therefore matches a pair of components. If a pair matched for two different translations, their difference would stabilize one component. Every nonzero translation generates $\Gamma$. The fiber of this component over $z=\infty$ is nonempty of degree at most $D_0$, but $\Gamma$ fixes $\infty$ on the second factor and acts freely by translation on the first. This is impossible for $p>D_0$. Thus each ordered pair of components matches for at most one $\tau$, which gives $p\le D_0^2$, a contradiction proving (7). This intersection argument is due to the session's global reviewer.

### Keeping all three weights in the first CLS digit

For the actual R41 old signed list $P,\gamma_P$ (including all original multiplicities) define three fixed rational functions
$$
\begin{split}
 B_{d,0}(Z)&=\sum_P\gamma_P K_P(Z),\\
 B_{d,1}(Z)&=\sum_P\gamma_P K_P(Z)h_{[N]Z}(P),\\
 B_{d,2}(Z)&=\sum_P\gamma_P K_P(Z)
       (h_{[N]Z}(P)^2+x(P)-x(P-[N]Z)).
\end{split}
$$
Use precisely the old-list option in R41 (1), carrying $(p/d)$ outside the sum. Its $h_W(P)=(y(P)+y(W))/(x(P)-x(W))$ is regular for these evaluations because $W$ has order $p$ and $\pm P$ has order dividing $N$. Write $\ell_Z=\lambda_{[N]Z}L(\lambda_{[N]Z}^4)$. By (2), R41 (1) gives the full original first digit
$$
 \mathcal C_{d,p}= A_2(p/d)\sum_{0\ne Z\in H}\lambda_{[N]Z}^{-2}
       \left(\ell_Z^2 B_{d,0}(Z)^p-2\ell_Z B_{d,1}(Z)^p+
                         B_{d,2}(Z)^p\right).
$$
The joint ordinary rank bounds prove independence in a growing set of columns of the actual full-spectrum matrix. The low-logarithmic moments of the complete elliptic measures under the usual-infinite hypothesis concern a different linear functional. The displayed weighted sum still admits cancellation, so these bounds do not establish the required infinitude of study primes.