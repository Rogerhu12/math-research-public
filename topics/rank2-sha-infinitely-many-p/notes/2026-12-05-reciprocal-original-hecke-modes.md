# Reciprocal noncentral Mellin modes in the original discrete Eisenstein spectrum

Use the notation of R1138–R1139 on $E:y^2=x^3+17$ and $K=\mathbf Q(\sqrt{-3})$. Let $Q$ generate the opposite étale kernel of $[\bar\pi]$. Outside a finite set, at each good split $\mathfrak p\mid p$ define
$$
 F_k=\sum_{a\in\mathbf F_p^\times}a^k\,g(aQ)\pmod{\mathfrak p}.
$$
All $g(aQ)$ are integral, and the evaluation of $a$ in coefficients is in the residue field. R1138 identifies $F_k$ for $k>0$ with the reduction of the original moment $D^kg(O)$ up to a nonzero common normalization and nonzero character scalars, using the choice $Q\mapsto Q/f$; $F_0=0$ in this setting. Only $6\mid k$ can occur by the sixfold invariance. Put $e=p-1$ and $L=e/6$. For each fixed $s$, outside a relative density zero set of good split primes there are at least $s$ **ordered indices** $d\bmod L$ with
$$
                      F_{6d}F_{-6d}\ne0.
$$
In fact their number is $\gg\log p$ outside a relative density zero set. This concerns noncentral spectrum and does not bound the original central order of vanishing.

## A nonzero original second-order pole coefficient

Write $P_b=-[b]T$ and $r_b=\operatorname{Res}_{P_b}(g\varpi)=-\lambda\chi(b)^{-1}/6$ as in R1139. In the normalization $Z_2=-D E_1^*=\wp$ for the equianharmonic lattice, put $C_2=\sum_b r_b^2 Z_2(-P_b)$. The normalized second Eisenstein–Kronecker value is $Z_2$ here: differentiation of the normalized first value removes its antiholomorphic part, and the weight-two lattice constant vanishes by the unit rotation. Writing each conductor unit as $b=u a$ with $u\in\mu_6$ and $a\in\ker\chi$, the two factors $u^2$ and $u^{-2}$ cancel. Thus
$$
 C_2=\frac{\lambda^2}{6}\sum_{a\in\ker\chi}E_2^*([a]T).
$$
The sum over $\ker\chi$ is the torsion trace in Coates–Liang–Sujatha (2009), Theorem 2.3, equation (24). That trace is a nonzero scalar multiple of $L_{\mathfrak f}(\bar\psi^2,2)$, which is all that is required here. The following verifies nonvanishing on the line of convergence. Write $\lambda_1(\mathfrak a)=\bar\psi(\mathfrak a)^2/N\mathfrak a$ on ideals prime to $\mathfrak f$. Then the value is $L_{\mathfrak f}(\lambda_1,1)$. For $j=1,2$, $L_{\mathfrak f}(\lambda_1^j,s)$ is regular at $s=1$. Indeed class number one expresses it, up to the unit-associate factor, as a lattice series of $\bar a^{2j}|a|^{-2(s+j)}$ times a periodic coefficient, zero on nonunits modulo the conductor. The weighted Gaussian sum with weight $\bar a^{2j}$ decays exponentially at infinity, and at zero Poisson summation in each lattice coset gives a rapidly decreasing expression because the Fourier transform of the Gaussian times this positive-degree harmonic polynomial vanishes at frequency zero. Mellin transformation proves the claimed regularity. For real $\sigma>1$ the Euler product shows
$$
 \zeta_{K,\mathfrak f}(\sigma)^3
 |L_{\mathfrak f}(\lambda_1,\sigma)|^4
 |L_{\mathfrak f}(\lambda_1^2,\sigma)|\ge1
$$
by $3+4\cos t+\cos(2t)\ge0$ applied at each prime power. The first factor has a pole of order three in this expression; a zero of $L_{\mathfrak f}(\lambda_1,s)$ at one would give a contradiction. These partial Euler products already omit all conductor primes. Further omission of Euler factors when passing from primitive conductor to $\mathfrak f$ would only multiply by factors $1-\lambda_1(\mathfrak l)/N\mathfrak l\ne0$. This proves $C_2\in K^\times$. Its algebraicity and Galois invariance also follow from its torsion expression.

## Separate pole supports and the étale trace

Fix an integer $n>1$ with $n\equiv1\bmod\mathfrak f$, for example $n=103$. Denote the original support by $\mathcal A$. Put $X_i=[n^i]^{-1}\mathcal A$ for $i\ge0$ and
$$
           g_i(Z)=n g([n^i]Z)-g([n^{i-1}]Z)\qquad (1\le i\le s).
$$
The sets $X_i$ are increasing. On $X_{i-1}$ the two leading residues agree, since $[n]$ fixes the old points. On $X_i\setminus X_{i-1}$ the residue at $B$, with $[n^i]B=A$, is $r_A/n^{i-1}$. Thus the nonempty pole supports of the $g_i$ are pairwise disjoint. All satisfy $g_i(O)=0$.

Form the symmetric $s$ by $s$ matrix $S_{ij}=\sum_{a\in\mathbf F_p^\times}g_i(aQ)g_j(aQ)$. For $p\nmid n$ sufficiently large outside the fixed bad-model primes the sum is integral at $\mathfrak p$. The term $a=0$ vanishes. Expand $g_i g_j$ in normalized Eisenstein principal parts, including its constant. Off the diagonal all poles are simple; on the diagonal their double coefficients are the squares of the residues. Taking the complete $[\bar\pi]$ trace multiplies the constant by $p$ and the pole term of order $k$ by $\bar\pi^k$, and evaluates at $-[\bar\pi]B$. This is the exact distribution of the fixed-support Hecke trace note, here on the opposite axis. Modulo $\mathfrak p$,
$$
 S_{ij}\equiv\bar\pi\left(C_{ij,\rho}+\bar\pi D\,\delta_{ij}\right),
       \qquad D=(n^2-1)C_2 .
$$
Here $\rho$ denotes the action of $\bar\pi$ on the fixed level $\mathfrak f n^s$. To compute the double coefficient, first sum over $X_i$ with weight $r_{[n^i]B}^2/n^{2i-2}$, then subtract the sum over $X_{i-1}$. The two normalized $Z_2$ distributions give $n^2 C_2$ and $C_2$. Multiplication by $\bar\pi$ permutes each fibre as necessary and preserves $r_A$ on $\mathcal A$ because $\chi(\bar\pi)=1$. This proves the formula on every ray. $C_{ij,\rho}$ and the omitted constant are algebraic and Galois-invariant over $K$ by their principal-part expressions at torsion; $E_1^*$ at nonzero torsion is algebraic and covariant, e.g. by the constant term of $E_1^*(nZ)-nE_1^*(Z)=(D\log\psi_n)/n$ at a division point, using an integer annihilator.

The polynomial $P_\rho(Y)=\det(C_{ij,\rho}+YD\,\delta_{ij})$ has nonzero leading coefficient $D^s$. If its evaluation at $\bar\pi$ vanishes mod $\mathfrak p$, then $p$ divides the rational integer norm of a denominator-cleared $P_\rho(a_p)$, where $a_p=\pi+\bar\pi\in\mathbf Z$ and $|a_p|\le2\sqrt p$. For fixed $s$ and $\rho$ there are $O(\sqrt X)$ possible traces in $[X,2X]$, and each nonzero integer value of size $X^{O_s(1)}$ has only $O_s(1)$ primes in the window. A fixed trace with $P_\rho(a_p)=0$ contributes $O(\sqrt X)$ lattice points $\pi$. There are finitely many $\rho$ for fixed $s$. This proves full rank except at $O_s(\sqrt X)$ primes per dyadic interval.

Multiplicative Fourier inversion on the finite group gives $S$ as $(p-1)^{-1}$ times a sum of rank-one matrices indexed by the characters $a^k$. For the $i$th function its $k$th coefficient is exactly
$$
 F_k\left(n\,(n^i)^{-k}-(n^{i-1})^{-k}\right)
$$
by reindexing the nonzero residues. Thus only indices for which $F_kF_{-k}\ne0$ contribute, proving the stated lower bound. Counting unordered pairs identifies $k$ with $-k$ and gives at least $\lceil s/2\rceil$.

## Uniformity when the number of functions grows

All poles used above have order dividing a fixed integer times $n^s$. Their archimedean distance to any distinct fixed torsion point or period is $\gg n^{-s}$ in the fixed period lattice. Values of $g$ or $E_1^*$ away from their poles are therefore $\exp(O(s))$ there. At a cancelled pole of $g_i$ the constant is a fixed old Laurent constant times a bounded power of $n$. The number of summands is $O(n^{2s})$. This bounds each archimedean $|C_{ij,\rho}|$ by $\exp(O(s))$.

At finite primes outside a fixed set dividing $6\cdot17n$ and the model constants, all torsion differences have order prime to the residue characteristic, so distinct poles and evaluations remain disjoint. At each excluded finite prime work on a potential good model. The valuation of a formal parameter of a nonzero torsion difference reducing to $O$ is uniformly bounded: it has prime-power order, and successive multiplication by the residue characteristic strictly increases its valuation until the last nonzero point of that prime order. There are only finitely many such last points. Consequently evaluation of any one fixed rational function with fixed torsion poles away from those poles has valuation bounded below independently of $s$; regular Laurent values at its finitely many poles are fixed. This applies to $g$ and the fixed rational function $\Xi_n(Z)=E_1^*(nZ)-nE_1^*(Z)$. For $B\in X_i$, iteration gives
$$
 n^i E_1^*(B)=E_1^*([n^i]B)
       -\sum_{k=0}^{i-1} n^{i-1-k}\Xi_n([n^k]B).
$$
The terminal value is at old nonzero torsion. Intermediate points have a nonzero conductor component and avoid the poles of $\Xi_n$. The same argument applies to $\rho B$. These estimates bound the finite denominator valuations of the entries by $O(s)$ at the fixed excluded places; the constant term eliminated by $p$ is also integral at every other sufficiently large prime by evaluating the expansion at $O$. A common fixed integer to an $O(s)$ power clears all entry denominators. After clearing the determinant denominators, the logarithmic size of both integer-norm conjugates together is $O(s^2+s\log X)$ when $|a_p|\ll\sqrt X$. Thus a nonzero norm value has at most $O(s+s^2/\log X)$ prime factors in $[X,2X]$. The number of possible $\rho$ is $O(n^{2s})$. Zero polynomial evaluations have at most $s$ distinct traces per $\rho$. The exceptional count is consequently $O(n^{2s}\sqrt X\,(s+s^2/\log X))$ for $s\ge1$. Choosing $s=\lfloor c\log X\rfloor$, with any fixed $0<c<1/(4\log n)$, makes this $o(X/\log X)$. This proves the growing lower bound.

Sources: [Coates–Liang–Sujatha, *The Tate-Shafarevich group for elliptic curves with complex multiplication* (2009), Theorem 2.3 and equation (24)](https://arxiv.org/abs/0901.3832), and the original [R1138](../results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md), [R1139](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md), and [fixed-support trace](2026-12-05-fixed-torsion-support-for-the-full-window-hecke-trace.md).
