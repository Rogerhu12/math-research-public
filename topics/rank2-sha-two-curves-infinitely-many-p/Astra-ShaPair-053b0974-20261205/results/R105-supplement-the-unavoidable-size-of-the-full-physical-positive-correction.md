# A lower bound on the complete physical contribution to the original middle Gram determinant

**Proved scope result for the stated matrix.** The bound concerns its complete positive correction, not all possible original-source matrices and not the research goal itself.

Use the original curves, second-derivative Robert function \(b=\partial^2\log f_d\), its fixed positive integer smoothing parameter \(v>1\), and the trace function \(\tau=-x/y\) as in [the original second-layer matrix](R105-the-original-gaussian-group-matrix-at-the-second-division-level.md). Set \(N=p^2,\ q=p^2,\ m=p^2-1\), where \(p\) is a sufficiently large good inert prime. Write \(\mathcal A=(\mathbf Z[i]/N)^\times=\Delta H\), \(|\Delta|=m,\ H\simeq\mathbf F_p^2\). Keep the original Gaussian arrays \(B_\delta(h)=D_0 C_2(\delta h)/N\), including the first division orbit, and the positive Gaussian operator
\[
 K=M(c)^*M(c)+p^2\sum_{\delta\in\Delta}M(B_\delta)^*M(B_\delta)
\]
of [the positive middle Gram](R105-a-positive-middle-gram-matrix-for-both-original-curves.md). Its first summand can use any of the allowed lifts. For any \(s=p-2\) Gaussian-integer input columns \(V\) whose reductions start in degree \(p-3\) and give a basis of that homogeneous space in \(\mathbf F_{p^2}[H]\), one has
\[
                \log\det(V^* K V)
              \ge s\big(8\log p-16\log\log p-O_d(1)\big).               \tag{1}
\]
The second, complete physical summand alone supplies (1). This covers both the line and the four-line Radon inputs, including their allowed basis changes. The upper bound for this same positive determinant cannot approach the presently proved bad-prime contribution \(s\log p\).

**The uniform Hecke bound with the actual character.** Use unnormalized Fourier sums. On the primitive \(N\)-orbit put \(\widehat b(\psi)=\sum_{a\in\mathcal A}\psi(a)b(T_a)\), with \(\psi=\chi\nu\) its tame and wild characters. For every odd \(\psi\) nontrivial on \(H\), the old CRT calculation for the original second-layer matrix gives
\[
 |\widehat b(\psi)|=c_d N^2 |1-\psi(v)^{-1}|\,|L^{(pF_d)}(1,\eta)|,
 \quad \eta(\mathfrak a)=\psi(\Psi_d(\mathfrak a)\bmod N)
                  \frac{\overline{\Psi_d(\mathfrak a)}^2}{N\mathfrak a}
\]
with a fixed \(c_d>0\). In fact the positive old packet has numerators \(NF_d\ell+Nh_0+F_d a c_0\), with \(h_0\) in the original ray kernel and \(a\) a unit. These are \(\kappa\Psi_d(\mathfrak a)\), one per ideal prime to \(pF_d\), with \(\kappa=N/\Psi_d((N))\) a Gaussian unit. The old twelfth power, the two odd packets and smoothing supply the same \(-24v^2(1-\psi(v)^{-1})\) as in that calculation. The phase \(\psi(\kappa/(F_dc_0))\kappa^{-2}\) has complex absolute value one. The argument uses the full finite character, and applies even when its smoothing factor vanishes. Every character in use here is primitive at the new \(p^2\) modulus. The old omitted factors remain omitted below.

Uniformly in these characters, for \(j=1,2\) and \(1\le \sigma\le2\),
\[
        |L^{(pF_d)}(\sigma,\eta^j)|\ll_d\log p,\qquad
        |\partial_\sigma L^{(pF_d)}(\sigma,\eta^j)|\ll_d(\log p)^2 .
\]
Indeed the ideal sums, written on Gaussian generators modulo units, consist of angular weights of nonzero order \(-2j\) times bounded coefficients periodic modulo a Gaussian lattice of mesh \(O_d(N)\). The sum over each residue class in a disk of radius \(R\) is \(O_d(1+R/N)\): compare with its normalized disk integral, zero for the angular weight, by tiling into squares, bounding boundary cells and integrating the \(O(1/|z|)\) angular derivative outside the central cells. One may use a rational modulus equal to a fixed old integer times \(N\). The total partial sum through norm \(X\) is \(O_d(N^2+N\sqrt X)\). Partial summation beyond \(X=(N+2)^8\), including the logarithmic derivative weight, costs \(O_d(1)\). Below that cutoff the trivial ideal count \(O(X)\) gives the two bounds. In particular these series give the stated analytic continuation to \(\sigma=1\).

For \(t=(\log p)^{-10}\), at \(\sigma=1+t\) the original Euler inequality
\[
 (\zeta_{\mathbf Q(i)}^{(pF_d)}(\sigma))^3
      |L^{(pF_d)}(\sigma,\eta)|^4 |L^{(pF_d)}(\sigma,\eta^2)|\ge1
\]
uses \(3+4\cos\theta+\cos2\theta\ge0\). Since the zeta factor is \(O(1/t)\), the lower bound for \(|L^{(pF_d)}(1+t,\eta)|\) is \(\gg_d(\log p)^{-31/4}\); the change to 1 is \(O_d((\log p)^{-8})\). We may consequently use \(|L^{(pF_d)}(1,\eta)|\gg_d(\log p)^{-8}\).

**A whole line of true wild frequencies.** For nonzero \(\lambda\in H^\vee\) write \(\nu(h)=\zeta_p^{\lambda(h)}\). Put \(g(P)=\tau([v]P)-\tau(P)\) and \(T_\delta=[\delta]T_2\). Write
\[
        t_\delta(k)=\sum_{h\in H}\nu(h)^k g([h]T_\delta),
                    \qquad k\in\mathbf F_p^\times .
\]
All these values have a common fixed integer denominator. For \(\tau\), its poles are the two old half-periods and its reduction is regular at zero. At prime-to-\(p\) places of good reduction the primitive \(p^2\)-points preserve their order and avoid these poles; at the supersingular study prime they reduce to zero. At each of finitely many old places use a fixed potentially good model and clear the fixed vertical denominators of \(\tau\). For large \(p\), \([v]T\) still has order \(p^2\), so the same clearing works for \(g\).

At least one \(t_\delta(1)\) is nonzero. Its \(\omega\)-weighted or inverse-weighted tame sum, with orientation chosen to project onto \(e_1\tau(T_2)\), uses the nonzero wild resolvent of that same dual from the second-layer theorem. Applying the difference at \(v\) multiplies it by a unit in characteristic zero: the tame value on \(v\) is nontrivial for \(p>v+1\), and a \(p\)-power wild value cannot cancel it. Fix one such \(\delta_0\). Over \(K_0=\mathbf Q(i)\) the actual field \(K_0(E_d[p^2])\) has Galois group \(\mathcal A\): CM bounds the image by \(\mathcal A\), and the strict local Lubin–Tate action at \(p\) already has this full image. This field contains \(\zeta_p\) by the Weil pairing. An automorphism labeled by \(\delta' h'\) acts on \(\zeta_p\) via the determinant \(\operatorname{Nm}_{\mathbf F_{p^2}/\mathbf F_p}(\delta')\). Hence the absolute values of all conjugates of \(t_{\delta_0}(1)\) over \(K_0\) are
\[
          |t_{\delta_0\delta'}(\operatorname{Nm}\delta')|,
                     \qquad\delta'\in\Delta,
\]
each with multiplicity \(q\); the wild translation contributes only a root of unity. The absolute value of the norm of a nonzero Gaussian integer is at least one, so the geometric mean of this list is bounded below by a fixed positive constant after the stated clearing. The norm map has \(p+1\) elements in every fiber. Applying arithmetic–geometric mean separately in each fiber, then multiplying over \(k\), gives
\[
   \left(\prod_{k=1}^{p-1}\sum_{\delta\in\Delta}|t_\delta(k)|^2
          \right)^{1/(p-1)}\gg_d p+1 .                                \tag{2}
\]

For a nontrivial wild frequency the lower \(E[p]\) orbit is constant on \(H\) and vanishes on projection. The Fourier transform of \(B\) on \(\mathcal A\) is therefore \(D_0N^{-1}\widehat\tau(\psi^{-1})\widehat b(\psi)\). Whenever \(\psi\) is even the \(\tau\) term vanishes, since \(\tau\) is odd. On all the remaining characters, the absolute value of the smoothing factor times \(\widehat\tau(\psi^{-1})\) is \(|\widehat g(\psi^{-1})|\), by changing the summation variable by \(v\). Apply the preceding Hecke bound and Parseval over \(\Delta\) alone. For every \(k\ne0\) we obtain
\[
 \sum_{\delta\in\Delta}|\widehat B_\delta(k\lambda)|^2
    \gg_d \frac{N^2}{(\log p)^{16}}\sum_{\delta\in\Delta}|t_\delta(-k)|^2.
\]
It follows from (2) that the geometric mean on the \(p-1\) frequencies of this line of the eigenvalues of \(p^2\sum_\delta M(B_\delta)^*M(B_\delta)\) is at least \(c_d p^7/(\log p)^{16}\).

**The physical Fourier minor.** Select \(s=p-2\) distinct projective forms \(\lambda_1,\ldots,\lambda_s\). Evaluation of binary forms of degree \(p-3\) on these directions is invertible. For any tuple \(\mathbf k\in(\mathbf F_p^\times)^s\) form the determinant \(D(\mathbf k)=(\det(\widehat V_j(k_i\lambda_i))_{i,j})\), using the unnormalized additive transform. At \(\pi=\zeta_p-1\) it has exact valuation \((p-3)s\) with \(v_\pi(\pi)=1\). Indeed substitution of the group generators gives \(X\mapsto k_i\lambda_i(1,0)\pi+O(\pi^2)\), \(Y\mapsto k_i\lambda_i(0,1)\pi+O(\pi^2)\). All terms below degree \(p-3\) in the integral monomial expansion have coefficients divisible by \(p\), of \(\pi\)-valuation \(p-1\). After factoring \(\pi^{p-3}\) in each row, the residue determinant is the nonzero evaluation determinant of the initial forms times \(\prod_i k_i^{p-3}\). 

The entries are in \(\mathbf Z[i,\zeta_p]\), and simultaneous scaling \(\mathbf k\mapsto a\mathbf k\) runs through all embeddings over \(K_0\). Their relative norm lies in \(p^{(p-3)s}\mathbf Z[i]\) and is nonzero, as \(p\) is inert in \(K_0\) and totally ramified in \(K_0(\zeta_p)/K_0\). Consequently the geometric mean of \(|D(\mathbf k)|^2\) over all tuples is at least \(p^{2(p-3)s/(p-1)}\).

Finally apply Cauchy–Binet in the unitary Fourier basis, retaining all minors with one nontrivial frequency on each selected line. All summands are nonnegative, and there are \((p-1)^s\) such minors. Their geometric mean factors into the determinant mean just obtained and the separate line-by-line eigenvalue means. With Fourier normalization \(q^{-s}\) this gives
\[
 \det(V^*KV)\ge
  \left(\frac{p-1}{q}\,\frac{c_d p^7}{(\log p)^{16}}\,
                p^{2(p-3)/(p-1)}\right)^s .
\]
This is (1). Subtracting any term constant on \(H\) before forming the correction leaves every frequency in this lower bound unchanged. Replacing its factor \(p^2\) by \(p\) lowers the proved leading constant from 8 to 7. Removing that term entirely requires a separate argument for the single weighted physical row.

For the coupled matrix \(\mathcal G_{137}+\mathcal G_{219}\), positivity gives the same lower bound with either fixed curve: if \(A,B\) are positive definite, \(\det(A+B)=\det(A)\det(1+A^{-1/2}BA^{-1/2})\ge\det A\). Consequently this coupled completion has the same obstruction. This does not apply to a construction which proves the nonvanishing of a single weighted physical row and omits the complete positive correction.
