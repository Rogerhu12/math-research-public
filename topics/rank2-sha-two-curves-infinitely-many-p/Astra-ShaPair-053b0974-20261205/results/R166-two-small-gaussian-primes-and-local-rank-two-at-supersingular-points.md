# Two small Gaussian primes and local rank two for the original supersingular residues

Let \(d_1=137,d_2=219\), let \(\ell_1=137,\ell_2=73\), and let \(\eta_i=\eta_{\delta_i}\) be the two quadratic Gaussian ray characters in R165. Their values at \((w)\) are the quadratic residue symbols of \(w\bmod\delta_i\). Both are trivial on the Gaussian units. Write \(G_i=\theta_{\eta_i}\), of primitive level \(4\ell_i\) and nebentype \(\chi_i=\chi_{-4}\chi_{\ell_i}\). At simultaneous irregular split study primes this proof concerns the actual residues whose signed sums give the two original \(M'_{d_i}(0)\).

## Two small prime tests for the same first logarithmic digit

For every sufficiently large split prime \(p\), fix a study embedding \(\mathbf Q(i)\hookrightarrow\mathbf Q_p\). Put \(Y=10^6(\log p)^2\). There exist two distinct split rational primes \(q_+,q_-\in[Y,2Y]\), different from \(p\) and the fixed bad primes, and Gaussian generators \(w_\sigma\) above them, such that
\[
\begin{gathered}
 \eta_1(w_\sigma)=1,\quad \eta_1(\bar w_\sigma)=-1,\qquad
 \eta_2(w_\sigma)=\sigma,\quad \eta_2(\bar w_\sigma)=-\sigma,\\
 c_\sigma=\frac{\log_p\langle\bar w_\sigma/w_\sigma\rangle}{\log_p(1+p)}
             \in\mathbf Z_p^\times,\qquad \sigma\in\{1,-1\}.
\end{gathered}                                                     \tag{1}
\]
In fact a positive proportion of the primes in each of the two specified ray classes work. This is a short-product argument of the kind used in least nonzero Fermat quotient bounds; the two old characters and the Gaussian quotient in (1) are retained.

First impose \(q=1\bmod4\) and \((q|\ell_1)=(q|\ell_2)=-1\); this has prime density \(1/8\) by CRT and the prime number theorem in arithmetic progressions for the fixed modulus. For either \(\sigma\), prescribe the ordered four signs \(+,-,\sigma,-\sigma\) at \(\delta_1,\bar\delta_1,\delta_2,\bar\delta_2\) on a Gaussian prime generator. The four primes are different, CRT gives all sign assignments, and the four characters are trivial on every Gaussian unit. The prime ideal theorem in fixed ray classes gives \((1/16+o(1))Y/\log Y\) such prime ideals in the interval of norms. The degree-two prime ideals contribute \(O(\sqrt Y)\). The two orientations of each eligible rational prime give opposite signs at \(\delta_1\), so exactly one ideal is counted for its prescribed \(\sigma\). A choice of unit multiple does not change either normalized logarithm.

Among the primes of either class let \(Z\) be the number for which the logarithm in (1) is zero modulo \(p\). For such a prime \(w/\bar w\bmod p^2\) belongs to the Teichmüller subgroup of \((\mathbf Z/p^2)^\times\), which has order \(p-1\). Set \(k=\lfloor(2\log p-1)/\log(2Y)\rfloor\). For any subset of \(k\) distinct bad primes let \(W\) be the product of their oriented Gaussian generators. All \(W/\bar W\) belong to that subgroup modulo the square of the study prime. If two products have the same reduction, then
\[
       W\bar W'-\bar W W'=2i\,\operatorname{Im}(W\bar W')\equiv0\bmod\pi^2 .
\]
Here \((\pi^2)\cap\mathbf Z=(p^2)\). Also \(|\operatorname{Im}(W\bar W')|\le(2Y)^k<p^2\). Consequently \(W/W'\in\mathbf Q^\times\). Comparing valuations at every chosen Gaussian prime and its conjugate shows that the subsets are identical. Thus \(\binom Zk\le p-1\). For \(Z\ge k\), the elementary inequality \(\binom Zk\ge(Z/k)^k\) gives \(Z\le k p^{1/k}\), a bound also valid if \(Z<k\). Since \(p^{1/k}=(1+o(1))\sqrt{2Y}\),
\[
 Z\le(2\sqrt2+o(1))\frac{\log p\,\sqrt Y}{\log Y}.
\]
The last expression is less than \(Y/(32\log Y)\) for sufficiently large \(p\). This proves (1) simultaneously. Only the elementary Gaussian injection and fixed-modulus prime counting have been used. For related integer Fermat quotient estimates see Bourgain–Ford–Konyagin–Shparlinski, [*On the divisibility of Fermat quotients*](https://doi.org/10.1307/mmj/1281531459).

## One fixed differential factor for both signed sums

Now assume \(\chi_{\ell_i}(p)=1\) for both \(i\), along with the split and good reduction conditions of R165. This contains, for example, the cofinal prime progression \(p=1\bmod 8\cdot3\cdot73\cdot137\). Use the common smooth fine curve \(X=X_1(4\ell_1\ell_2)\) and its two forgetful maps \(t_i:X\longrightarrow X_i=X_1(4\ell_i)\). All degrees and all fixed scalars below are independent of \(p\). Enlarge the fixed coefficient field to contain the original marked points and their fixed differentials; choose the same study embedding for both.

On \(X_i\) take the fixed meromorphic weight-one section \(h_i^0\) of the R165 meromorphic-test formula. The ordinary poles are above fixed CM points isogenous to the Gaussian curve. At precision \(a\ge1\) put \(s_a=(p-1)p^{a-1}, e_a=p^{a-1}, T_a=(1+p)^{s_a}-1\), and
\[
 R_{i,a}=\frac{H_{i,-,s_a}-H_{i,+,s_a}}{T_a E_{p-1}^{\,e_a}} .
\]
Its geometric supersingular disk residues against \(h_i^0\) sum to \(-M'_{d_i}(0)/b\bmod p^a\), with the same \(b=1/(2\sqrt2 i)\). This formula uses the algebraic differential on the marked curve. The numerator is cuspidal. We use the same symbols for pullbacks of \(R_{i,a}\) and \(G_i\) to \(X\). Replace \(t_i^*h_i^0/\deg t_i\) by its diamond projection \(h_i\) to character \(\chi_i^{-1}\) for the full diamond group of \(X\). Define \(h=h_1+h_2\); choose a nonzero such meromorphic section, adding a holomorphic section of the same character if necessary (one can add \(G_i\), since the characters are quadratic).

Indeed forgetting a level mark preserves the differential; the corresponding Kodaira–Spencer forms pull back on the smooth noncuspidal locus. Summing their pullback residues multiplies each total by \(\deg t_i\), also disk by disk at the good primes. Diamond operators permute the disks, with the original numerator in character \(\chi_i\) and \(E_{p-1}\) of trivial character. The \(\chi_i^{-1}\)-projection therefore preserves its total sum, and the other projection pairs to sum zero, since \(\chi_1\ne\chi_2\) on the common group. These are change-of-variable identities before reduction, with only fixed degrees and diamond-group orders to invert. Adding a holomorphic section makes zero contribution to a full sum by the residue theorem, as \(R_{i,a}\) is cuspidal. Thus the same \(h\) gives *both* congruences at every precision. Sums over geometric disks can equivalently be written as sums of residue-field traces. Individual geometric residues, rather than the trace of each closed point, are used below.

Write \(A\) for the mod-\(p\) Hasse invariant. Put \(N_i=(H_{i,-,p-1}-H_{i,+,p-1})/T_1\bmod p\), a cusp form of weight \(p\) by R165. The two actual first-digit residue arrays on the common supersingular set \(S_p\) are
\[
       V_i(y)=\operatorname{Res}_y\mathrm{KS}(h N_i/A).
                                                                    \tag{2}
\]
All but a bounded number of \(y\) have \(h(y)\ne0\), by the fixed divisor; its poles are ordinary. At these points the simple zero of \(A\) identifies \(V_i(y)\) with \(N_i(y)\) by one and the same nonzero linear map of lines for \(i=1,2\).

## Two independent local responses and many nonzero minors

Let \(\epsilon_i=\eta_i(\pi)=\eta_i(\bar\pi)\). At \(y\in S_p\), for each of the two primes in (1), the usual weight-\(p\) Hecke correspondence gives
\[
    (T_{q_\sigma} N_1,T_{q_\sigma} N_2)(y)
      =-2\bar c_\sigma\big(\epsilon_1G_1(y)^p,\,
                           \sigma\epsilon_2G_2(y)^p\big).
                                                                    \tag{3}
\]
The bar on \(c_\sigma\) means reduction, not complex conjugation. In fact the rational-prime eigenvalues of the two harmonic theta forms are
\[
 a_q^-=\eta_i(w)\bar w^{p-1}+\eta_i(\bar w)w^{p-1},\qquad
 a_q^+=\eta_i(w)w^{p-1}+\eta_i(\bar w)\bar w^{p-1}.
\]
Both reduce to zero. Their difference divided by \(T_1\) reduces to \((\eta_i(w)-\eta_i(\bar w))\bar c_\sigma\). This follows by writing \(\bar w/w\) as its Teichmüller part times its principal unit and using \(T_1=(1+p)^{p-1}-1\). The common reduction of \(H_{i,\pm,p-1}\) is \(A G_i-\epsilon_iG_i^p\); it comes from the same ordinary stabilization, or directly from its two Gaussian Euler factors. Applying \(T_q-a_q^+\) before reduction proves (3). The two nebentypes are realized on the same fine curve. The Hecke operator on weight \(p\) sections there is the same sum of \(q+1\) weighted pullbacks for both forms; a diamond action appearing in a Fourier formula is already part of the level correspondence.

Both \(G_i\) are fixed nonzero sections, so outside \(O(1)\) vertices (3) has two linearly independent rows for \(\sigma=+,-\). Remove also the source vertices having any \(q_+\) or \(q_-\) target among the boundedly many zeros of \(h\). This costs \(O(q_++q_-)\) source vertices, since the transpose of either correspondence has degree \(q_\sigma+1\). At every remaining \(y\) the actual pairs \((V_1(z),V_2(z))\) on the combined two stars contain two independent target rows: otherwise every sum of transported rows would be in the same line, contradicting (3). The passage from values in the Hodge fiber to scalars via (2), and the prime-to-\(p\) isogeny pullbacks in (3), each multiplies the two coordinates by the same scalar. The two primes in (1) work at every vertex.

There are \(|S_p|=(p-1)\deg_X\omega\) geometric vertices since the Hasse zeros on this fine curve are simple. Greedily choose the two independent target vertices at one remaining source, discard all sources incident to either of those two targets, and repeat. Each chosen pair discards at most \(2(q_++q_-+2)\) sources. Thus at least \(\gg p/(\log p)^2\) pairwise target-disjoint nonzero two-by-two minors of the actual pair of residue arrays occur on such local stars. Consequently, for every nonzero \((a,b')\in\overline{\mathbf F}_p^2\), the support of \(aV_1+b'V_2\) has size \(\gg p/(\log p)^2\), uniformly in the coefficients. The converse implication from an abstract support bound to this local-star assertion is not needed.

For an additional count using just one star response, \(G_1/G_2\) is a nonconstant fixed rational function on \(X\): both first Fourier coefficients are 1, whereas their second coefficients are \(+1,-1\). Its degree stays bounded after good reduction, and Frobenius is injective on geometric scalars. Hence the \(q_+\)-responses in (3) alone exhibit \(\gg p\) distinct projective directions as \(y\) varies. These are local computations on the original two arrays under the common test. Their signed sums in (2) may both vanish; a lower bound for their supports or their minors does not bound the separate supersingular traces away from zero.
