# Positive integral circulants for the original anticyclotomic quadratic coefficient

Fix \(d=137\) or \(219\), a sufficiently large ordinary study prime \(p=\pi\bar\pi\), and the chosen place \((\pi)\). Retain the period, frame, \(s_d=\bar\lambda\sqrt d\), \(r=(p/d)/\bar\pi\), the rational function \(g=g_d\) on \(E_1\), and the integral two-variable measure of R32. Push its restriction to the unit square forward by \((a,v)\mapsto\ell(a)+\ell(v)\), where \(\ell(z)=\log\langle z\rangle/\log(1+p)\). Denote this measure by \(F\). For \(h\ge1\), \(m=h+1\), let \(F_m\) be its image in the group algebra of \(G_m=\mathbf Z/p^{m-1}\mathbf Z\). Write \(\iota\) for group inversion, acting trivially on coefficients, and put
\[
             C_m=F_m\,\iota(F_m).
\]
For each \(p,h\) there is a symmetric element \(A_{m,d,p}\in\mathbf Z[G_m]\) whose complex circulant is positive semidefinite. Its fourth coefficient at the augmentation satisfies
\[
 [T^4]A_{m,d,p}\equiv
 B_d^2\bar\pi^{2m}\left(\frac{1-r}{(p-1)s_d}\right)^2
                {\rm CW}_d(\nu_d^-)^2\pmod {p^h},                 \tag{1}
\]
where \(T\) is the positive principal generator minus one and \(B_d\) is a fixed positive integer. All displayed factors multiplying \({\rm CW}_d(\nu_d^-)^2\) are units at the chosen place. For \(m=2\) take the exact element \(B_d^2\bar\pi^4C_2\). We give the coefficients' uniform archimedean budget below.

## Descent of the actual autocorrelation

Write \(L=p^m\), and use the full R32 table \(B_m(a,w)=L^{-1}\sum_t\zeta_L^{-at}g(tP_m+wQ_m)\). If \(\sigma\in G_{\mathbf Q(i)}\) acts by \(u,v\) on \(P_m,Q_m\), respectively, the Weil pairing forces \(\zeta_L^\sigma=\zeta_L^{uv}\). The rationality of the complete projected source gives
\[
 \sigma B_m(a,w)=B_m(va,vw),\qquad
 \sigma F_m=[-2\ell(v)]F_m,\qquad C_m\in\mathbf Q(i)[G_m].       \tag{2}
\]
The second identity includes both complete tame sums and the factor \(r^m\). The translations in the two factors of the autocorrelation cancel even when their individual coefficients have large fields of definition.

Write \(J_j(\chi)=L(1,\bar\psi_d\,\bar\chi_{\rm ac})/\Omega_d\) for a nontrivial principal character of minimal conductor \(p^j\), \(2\le j\le m\). Here \(\chi_{\rm ac}(k)=\chi(k_+/k_-)\), and \(\Omega_d\) is the fixed positive real period used in the R32 ring-class formula. Projection compatibility permits computation in level \(j\). The actual complex Mellin formula there is \(-4r^j\tau_{p^j}(\chi)\chi(\eta_j)J_j(\chi)\), with the fixed-frame unit \(\eta_j\) of that formula. The inverse character has the inverse frame phase. The primitive Gauss product is \(p^j\), since all principal characters are even. Both \(p\)-Euler factors are absent from the primitive Hecke series because it is ramified at both places over \(p\). Consequently
\[
       \bar\pi^{2j}\widehat C_m(\chi)=
                 16p^j J_j(\chi)J_j(\chi^{-1})\ \ge 0 .            \tag{3}
\]
Each central value is nonnegative by Lapid–Rallis, Theorem 1: its unitary induction to \({\rm GL}_2/\mathbf Q\) is cuspidal by the infinity type and has trivial central character, as \(\chi_{\rm ac}\) is trivial on rational ideles. The normalization in (3) is positive real. The trivial spectrum vanishes by R32. The characters of conductor exactly \(p^j\) are stable under inversion and Galois. Their block of \(\bar\pi^{2j}C_m\) thus has coefficients in \(\mathbf Q(i)\) by (2), and it is real by (3) and the equality of inverse-character eigenvalues. Its coefficients are rational.

There is a single \(B_d\) clearing all denominators of \(g(Z)\) away from \(p\) for nonzero \(p\)-power division points \(Z\). Indeed all poles are nonzero torsion points of a fixed order dividing \(4d\). At every residue characteristic \(q\ne p\), use good reduction, passing at the finitely many bad primes to fixed extensions giving good reduction and splitting the old marks. Such extensions exist since \(j(E_1)=1728\) is integral. The reduction of \(Z\) retains its nontrivial \(p\)-power order, whereas the reduction of each old pole has order dividing \(4d\), prime to \(p\). Their sections do not meet. A fixed integer kills the vertical polar multiplicities of the rational function on these smooth models. It follows that \(B_dg(Z)\) is integral there. At \(O\) use \(g(O)=0\). The Fourier denominator, \(r\), and all the subsequent group projectors have denominators supported only at \(p\). Hence \(B_d^2 C_m\), and all its rationally normalized blocks in (3), are integral away from \(p\).

## Positive rational normalization at every precision

Let \(P_{\le j}\) denote averaging over the kernel of \(G_m\to G_j\), with its order \(p^{m-j}\) in the denominator. Put \(E_j=P_{\le j}-P_{\le j-1}\) for \(2\le j\le m\), so \(P_{\le1}C_m=0\) and \(\sum E_jC_m=C_m\). Set \(q_m=1\). Going downward, choose the unique positive representative
\[
  1\le q_j\le p^{h+m-j},\qquad
       q_j\equiv\bar\pi^2q_{j+1}\pmod {p^{h+m-j}}
       \quad(2\le j<m)
\]
using \(\mathbf Z_p=\mathcal O_{K,(\pi)}^{\wedge}\). Define
\[
             A_{m,d,p}=B_d^2\sum_{j=2}^m q_j\bar\pi^{2j}E_jC_m.    \tag{4}
\]
Equations (2)–(3) give rational coefficients and nonnegative spectrum in every block. Telescoping (4) gives
\[
 \frac{A_{m,d,p}}{B_d^2}-\bar\pi^{2m}C_m
  =\sum_{j=2}^{m-1}
    (q_j\bar\pi^{2j}-q_{j+1}\bar\pi^{2j+2})P_{\le j}C_m
  \in p^h\mathcal O_{(\pi)}^{\wedge}[G_m] .
\]
This uses the integral native masses of \(F_m\) at the selected place and exactly the denominator \(p^{m-j}\). The rational coefficients are therefore also integral at \(p\); the fixed denominator argument gives the asserted ordinary integer coefficients. The scalar choices at different \(h\) need not form a compatible rational measure.

The zeroth and first moments of \(F\) vanish by R32. Writing \(k\) for the additive principal coordinate gives \([T^2]F=\frac12\int k^2\,dF=(1-r){\rm CW}_d(\nu_d^-)/((p-1)s_d)\). The fourth coefficient of \(F\,\iota F\) is its square because \(\iota(T)=(1+T)^{-1}-1\). For \(p>5\), the coefficients of \(T,\ldots,T^4\) in \((1+T)^{p^h}-1\) are all divisible by \(p^h\). Thus fourth-coefficient extraction after reduction is well defined and gives (1). The integer positive kernel detects the true characteristic-zero coefficient at some finite \(h\) exactly when that coefficient is nonzero.

## Size and the remaining nonvanishing

Uniformly in a primitive character of conductor \(p^j\),
\(\lvert J_j(\chi)\rvert\ll_d p^{j/2}\). For completeness, the completed Hecke series has one factor \(\Gamma(s)\), conductor scale \(Y=\sqrt{|D_K|\,N\mathfrak f}/(2\pi)\asymp_d p^j\), and functional equation centered at 1. Splitting its Mellin integral at the reciprocal-conductor symmetry point expresses \(L(1)\) as two sums of coefficients \(\lambda(\mathfrak a)/N\mathfrak a\) and their duals with weight \(\exp(-N\mathfrak a/Y)\), the dual sum multiplied by a root number of modulus one. Their absolute values are bounded by \(\sum_{\mathfrak a} (N\mathfrak a)^{-1/2}\exp(-N\mathfrak a/Y)\ll\sqrt Y\), since the number of Gaussian ideals of norm at most \(x\) is \(O(x)\). The period is fixed. By (3) the spectrum in block \(j\) is \(O_d(q_jp^{2j})\). Fourier inversion with its \(1/|G_m|\) shows that each ordinary coefficient has the same upper bound after taking the maximum over the blocks. This gives
\[
      \|A_{2,d,p}\|_\infty\ll_d p^4,\qquad
      \|A_{h+1,d,p}\|_\infty\ll_d p^{3h+1}\quad(h\ge2).
\]
The same bounds hold for the maximum eigenvalue. In high layers for each fixed \(p\), the published ordinary comparison (5) in the [R32 integral-regulator supplement](R32-supplement-integral-anticyclotomic-regulator-and-published-mu-zero.md) also gives \(v_p(\widehat A_{m,d,p}(\chi))=2\lambda(F)/\varphi(p^h)<1\) for primitive \(\chi\), once \(p\) is beyond the fixed exclusions. Hence some ordinary integer coefficient is then prime to \(p\). This controls the full vector. For example the integral positive circulant \((2-\gamma-\gamma^{-1})^3\) already has zero fourth coefficient, is nonzero at every nontrivial character, and has a unit coefficient for large \(p\). The particular fourth coefficient (1) still requires arithmetic input for infinitely many study primes.

Sources: the R32 full-cell formula, ring-class Mellin supplement and [integral-regulator supplement](R32-supplement-integral-anticyclotomic-regulator-and-published-mu-zero.md); Lapid–Rallis, [Theorem 1 and its GL2 case, pp. 891–892](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf); Hsieh, Theorem A and Proposition 4.9, J. Reine Angew. Math. 688 (2014), 67–100. The latter normalization is fully compared in the integral-regulator supplement.


The large-conductor size at the chosen \(p\)-adic place also imposes an exact lower cost on a different normalization. Removing only the complex unit phase from \(\widehat C_m(\chi)\) gives \(16J_j(\chi)J_j(\chi^{-1})\). For fixed \(p\) and sufficiently large \(j\), the integral-regulator formula gives its valuation
\[
                 -j+\frac{2\lambda(F)}{\varphi(p^{j-1})}.
\]
Once the last fraction is less than one, any rational scalar that makes this primitive spectrum integral must have \(p\)-adic valuation at least \(j\). Multiplication by \(p^j\) has exactly the required valuation; thus the \(p^j\) in (3) is minimal in this precise rational-scaling sense. This assertion concerns the actual spectrum at high conductor and gives no nonvanishing of its fourth augmentation coefficient.
