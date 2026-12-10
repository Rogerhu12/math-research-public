# The common dyadic edge and the two specified fourth-digit remainders

**R57 Supplement 315. A common integral remainder for the four marked sums. Both completion standards remain open.** Use [R308](R57-three-hundred-eighth-supplement-two-original-mellin-positions-in-one-integral-level-32-symbol.md), [R310](R57-three-hundred-tenth-supplement-the-scalar-modular-curve-for-both-original-betti-tests.md), and [R311](R57-three-hundred-eleventh-supplement-the-complete-first-divided-mellin-polynomial-at-fixed-tame-level.md). Here the full polynomial uses both parities before projection: the even part in the higher weight and the odd part in the lower are the earlier actual tests. Root checked the complete 8466-byte draft (SHA256 169ee3998f609890a7d82f888f15983b32a12a4b5ec61b07f2aa3f030dcc165b). We give an additional direct center check using the integral orbit lattice.

Work on the level-32 forms, periods and complete positive-discriminant twists of R308. This note keeps the edge before projecting to individual cusp sums. Set \(w=2p+2,\ w'=p+1\), \(p\equiv3\bmod4\) sufficiently large. The four conductors \(q_s\) of the even rational characters are \(1,12,137,876\); the newform levels after twisting are \(N_s=32s^2\). Write \(P_s,P'_s\) for their full polynomial integrals, using one period in each weight. Choose that period in the high even, respectively low odd, moment sign. For any integer \(m\) from zero to the indicated degree the coefficient of \(X^mY^{w-m}\) in \(P_s\) is the normalized integral of \(\binom wm(z-a/q_s)^m\), summed with weight \(\chi_s(a)\). The same convention applies to the second weight. Retain the definitions and signs of \(\beta,C,C',u,b,T\) of R308 and its complete first-quotient calculation. Thus \(C^\circ=p^2C,\ \beta^{p-1}=-b,\ \gamma=b/T\equiv1\bmod p,\ \gamma^2=N_s^{p-1}\).

## Both signs on the untwisted edge

Translation by \(1/4\) normalizes \(\Gamma_0(32)\). In fact \(c\equiv0\bmod32\), \(a-d\equiv0\bmod8\) for its matrices. All nonzero Fourier coefficients of both Gaussian forms have index \(1\bmod4\), as the represented odd Gaussian norms are \(1\bmod4\). Thus the positive holomorphic line has translation eigenvalue \(i\). Complex reflection carries this rational translation to its inverse, and the square of the translation is \(-1\) on the two-dimensional Betti eigenspace, by the holomorphic line and its complex conjugate. Translation consequently gives an integral isomorphism between the two primitive sign lattices at every odd \(p\). Their ratio of periods is \(i\) times a rational study-unit, with the sign absorbed in the choice of primitive generator. Hence a single complex period in each weight gives an integral edge in both parities. The full algebraic formula \(c_{m,w-m}=C\beta^m P_{s,m}\) uses that single period, and has the identical proof by Gauss inversion for odd \(m\); the lower formula \(c_{m,w'-m}=C'\beta^mP'_{s,m}\) similarly applies to even \(m\). The valuations remain \(-2\) and \(-1\). Reduction of an individual full edge lands on the Dickson line \(D^2\) or \(D\), respectively, by R308 in both signs. Equivalently the scalar weight-two minus symbol vanishes on the full even-character edge after the parity projection: its reflected summands with indices \(a\) and \(-a\) have opposite signs. This includes the untwisted edge \(\{0,\infty\}\).

## The full base polynomial through two digits

Put
\[
 D_\gamma=X^pY-\gamma XY^p,\quad
 \mu=\frac{u pC'}{C^\circ\beta^p},\qquad
 \nu=\frac{u^2}{2C^\circ\beta^{2p}},\qquad c_0=c_{0,0;s}.
\]
With the quantities in this equation taken at the specified label one has
\[
 R_s=P_s-\mu D_\gamma P'_s+\nu c_0D_\gamma^2\in p^2V.
 \tag{1}
\]
This proves the statement on the two references as well as the two targets, before either parity projection.

Indeed, \(P_s\in B_2\), \(P'_s\in B_1\), and \(D_\gamma\in B_1\), where \(B_j\) is the lattice of polynomials with primitive-vector values divisible by \(p^j\). Thus \(R_s\in B_2\). The coefficient at \(2p\) is exactly \(p^2\kappa_{2p,2}/(C^\circ\beta^{2p})\), by expanding the Gaussian through degree two, including its ground square. R308 gives integrality also for the references. Since the reduction of \(B_2\) in \(V/pV\) is the line \(D^2\), this coefficient forces \(R_s\in pV\). Now \(R_s/p\bmod p=DQ\) with \(\deg Q=p+1\).

For an integral verification that does not require an independent central-value estimate, the Fricke relations below give \(R_{s,2}=N_s^{p-1}R_{s,2p}\), also in \(p^2O\). Since \(R_s\in B_2\), averaging \(R_s(\xi,1)\xi^{-2}\) over the Teichmüller units \(\xi\in\mu_{p-1}\) gives \(R_{s,2}+R_{s,p+1}+R_{s,2p}\in p^2 O\). Thus the center also belongs to \(p^2O\), including for the two references.

The centered coefficient at \(p+1\) in \(R_s\) is
\[
 \frac{p^2\kappa_{p+1,p+1}}{C^\circ\beta^{p+1}}
       +(b-\gamma)(2\nu c_0-\mu P'_{s,p}).
\]
Here \(2\nu c_0-\mu P'_{s,p}=-p u\,\kappa_{p,1}/(C^\circ\beta^{2p})\) and \(b-\gamma\in pO\). All three exceptional coefficients at \(2, p+1, 2p\) thus vanish modulo \(p^2\), with the lower endpoint obtained by the exact functional equation. The computations apply even if \(c_0\ne0\).

For every \(4\le m\le p+1\) with \(m\ne p\), the component at \(i=p+m,\ j=p+2-m\) otherwise satisfies
\[
 p\,c_{p+m,p+2-m}\equiv u\,c_{m,p+1-m}\pmod p.
\]
For \(m=p\) use the already treated exceptional coefficient instead. For all remaining \(m\) at most one Gaussian term contributes, including \(m=p+1\) where \(j=1\). When \(m=p+1\) the lower coefficient has \(Y\)-degree zero; a possible contribution from the unmarked \(Y^{-1}\) term cancels in the complete sum. The regularized \(Y\)-linear logarithmic jet and the old rational chord terms are integral through \(z^{2p+1}\), since the first possible \(p\)-denominator of the inverse elliptic parameter is at \(3p\). For \(\zeta_c(z)\) the only earlier nonintegral term is its removed \(uz^p/p\), as follows from the binomial formula in R305: the next denominator from \(4n-1\) divisible by \(p\) is in fact \(5p\) since \(p\equiv3\bmod4\). Through \(Y^{j+1}\) every logarithmic factorial is a unit, even at \(m=4\), where \(j+1=p-1\). This extends the argument for the odd interior moments of the complete first divided polynomial to the other parity. It forces \(Q_m=0\) for \(4\le m\le p+1\) with \(m\ne p\), and the upper and centered exceptional equations give \(Q_p=Q_1=0\). Finally both terms \(D_\gamma P'_s\) and \(D_\gamma^2\) obey exactly the same high-weight reflection as \(P_s\). Indeed \(P_{s,i}=(-1)^iN_s^{w/2-i}P_{s,w-i}\) and \(P'_{s,m}=(-1)^m\gamma N_s^{1-m}P'_{s,w'-m}\), and \(\gamma^2=N_s^{p-1}\). At the missing \(m=0,2,3\) compare the coefficients \(i=1,3,4\) with their reflected positions, already zero. This proves (1).

## One finite set of dyadic words for the original tests

Take \(\tau=4z\) and \(G(\tau)=g(\tau/4)\). The matrices \(T:\tau\mapsto\tau+1\) and \(S:\tau\mapsto-1/(2\tau)\) act with the actual eigenvalues \(i,\epsilon\), respectively, for the normalized even-weight slash operator. Here \(S\) is the level-32 Fricke involution in \(z\), and \(\epsilon=-1\) for the higher form by its untwisted root number. The lower form uses its own Fricke eigenvalue. They share all the rational paths. At a cusp \(t=4a/q_s\), choose \(j=\lfloor t+1/2\rfloor\) and, while \(t\ne j\), replace \(t\) by \(-1/(2(t-j))\). The denominator of the new reduced fraction is strictly smaller: a tie in \(2|\operatorname{num}(t-j)|\le\operatorname{den}(t)\) can occur only with even denominator and contracts by a factor two. Recompute the nearest integer after each replacement. For the terminal integer \(j\), use \(T^j S\), and prepend each earlier \(T^j S\) in reverse order. The resulting word of translations and involutions sends \(\infty\) to the original \(t\). Its prefixes \(E\) just before occurrences of \(S\) telescope the oriented path to the sum of oriented edges \(\{E0,E\infty\}\). Repeated \(T\)'s alone do not move \(\infty\). Keeping the original \(\chi_s(a)\) on each prefix, the exact linear operator \(A_s^{(w)}\) on the unprojected base polynomial is the sum of the substitutions
\[
 P(X,Y)\longmapsto
 \chi_s(a)\nu(E)(\det E)^{-w/2}
 P\left((A-4Ca/q_s)X+4CY,\ (B/4-Da/q_s)X+DY\right),
 \quad E=\begin{pmatrix}A&B\\ C&D\end{pmatrix},
 \tag{2}
\]
where \(\nu(E)\) is the product of the indicated eigenvalues. This follows by substituting the corresponding \(z\)-matrix \((A,B/4;4C,D)\) in \(\int g(z)((z-a/q_s)X+Y)^w dz\): the differential cancels two automorphy factors, the determinant factor is \((\det E)^{-w/2}\), and the other factors go into the displayed polynomial. The formula is invariant under a positive central rescaling of \(E\) and integral outside \(2q_s\). Summing the paths is an identity of absolute characteristic-zero integrals; it holds before and after the chosen Betti normalization. In particular
\[
 P_s=A_s^{(w)}\bigl(\mu_1D_{\gamma_1}P'_1-\nu_1 c_{0,0;1}D_{\gamma_1}^2\bigr)
       +p^2A_s^{(w)}R,\qquad R=R_1/p^2.
 \tag{3}
\]
Both targets at their actual conductors use the **same** integral \(R\). This is an exact relation in the full polynomial lattice. It replaces four independent formal remainders by two fixed finite word evaluations on a single true edge. The fractional translations inside (2) depend on the character conductor and cannot be dropped. Neither the known lower edge nor the rank-zero term may be omitted.

The fixed words do not by themselves prescribe the two evaluations of \(R\). Formula (3) concerns the particular Hecke class and retains all constraints from its full cuspidal period symbol. Its two actual arithmetic values on that class remain to be determined.
