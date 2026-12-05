# One fixed elliptic determinant and its complete confluent first-division factors in a whole window

**Proved intermediate result.** In each growing window a single nonzero rational function on the original elliptic curve has exact confluent leading jets at every ordinary connected division fibre in the window. Their complete angular factors include actual usual-branch Mellin readings. The final section gives the separate global divisor and Taylor costs.

Fix \(d=137\) or \(219\), \(J\ge3\), and put \(f=f_d^0/h_{5,d}\) with the complete marked row of [R27](R27-original-negative-moments-from-three-lemniscatic-coefficients.md). Write \(D=d/dz\). Given nonzero Gaussian labels \(a_1,\ldots,a_M\) distinct modulo \(\mu_4\), and similarly \(b_i\), define the characteristic-zero rational function on \(E_1\)
\[
 {\cal H}_{A,B}(P)=\det_{1\le i,j\le M} (D^J f)([a_i b_j]P).            \tag{1}
\]
It is nonzero: at \(O\) write \(f(z)=\sum_{\ell\ge1}(h_{4\ell+1,d}/h_{5,d})z^{4\ell}\). All these coefficients are nonzero by [R19](R19-complete-dyadic-polynomial-and-fixed-original-robert-residues.md) and [R6](R6-first-division-moment-formula.md). Let \(\ell_0=\max(1,\lceil J/4\rceil)\). The lowest nonzero coefficient in the invariant parameter \(z\) comes from the \(M\) distinct indices \(\ell_0,\ldots,\ell_0+M-1\), by Cauchy–Binet applied to the rank-one Taylor terms. It is
\[
 \prod_{\ell=\ell_0}^{\ell_0+M-1}
 \frac{(4\ell)!h_{4\ell+1,d}}{(4\ell-J)!\,h_{5,d}}\,
 \prod_i(a_i b_i)^{4\ell_0-J}
 \prod_{i<j}(a_j^4-a_i^4)(b_j^4-b_i^4).
\]
The order is \(\sum_{\ell}(4\ell-J)\). An unconditional pole divisor bound is \(\sum_{i,j}[a_i b_j]^*\operatorname{div}_\infty D^J f\). Bounding the degrees of individual permutation products does not give this simultaneous bound.

### All angular blocks on the true division field

Fix a good ordinary \(p=\pi\bar\pi\), \(m=p-1=4n\), a nonzero connected point \(T\) and \(G=(\mathbf Z[i]/\pi)^\times/\mu_4\). Choose a representative \(u\) of each class. Put \(g_r=D^r f\), with \(r=J+h\). Thus \(g_r([\epsilon]P)=\epsilon^{-r}g_r(P)\). When zero is not included, the \(h\)-th angular kernel is the \(n\)-square matrix \(C_h(u,v)=g_r([uv]T)\). A change of representatives only multiplies rows and columns by fourth-root units. Choose one character of the full residue units with fourth-root restriction \(\epsilon\mapsto\epsilon^{-r}\) to trivialize these phases. The multiplicative Fourier expansion then gives exactly \(n\) rank-one features, indexed by the characters \(\chi\) with \(\chi|_{\mu_4}=\epsilon^{-r}\). Their scalar eigenvalues, after inverting the column classes, are
\[
 \frac14 \sum_{t\ne0}\chi(t)^{-1}g_r([t]T).                            \tag{2}
\]
All are nonzero. In fact the fourth-root projection on \(f\) can be removed inside (2), since the reindexing exactly cancels its factors. In the proof of R6 (6)–(7), replace its exponent character by \(\chi^{-1}\) and its Hecke weight by \(r+1\). The two dyadic halves still agree because \(\chi(-1)=(-1)^r\). Under a fixed complex embedding \(T=\beta u_*/\pi\), the resulting full sum is
\[
 -\frac{4(-1)^r r!}{h_{5,d}}
 \left(\frac{d\bar\lambda\pi}{\beta}\right)^{r+1}
 (p/d)\chi(d\bar\lambda u_*)
 \sum_{\alpha\ {\rm primary},\,(\alpha,2d\pi)=1}
        (N\alpha/d)\chi(\alpha)^{-1}\alpha^{-r-1}.
\]
The Euler product is absolutely convergent and nonzero for \(r\ge2\). All other factors are nonzero.

In particular for \(1\le r<m\) one of (2) is exactly
\[
    \frac{p}{4h_{5,d}\Omega_1^r\,g_{-r}}M_d(r),\qquad
 g_{-r}=\sum_{b\ne0}\omega(b)^{-r}\zeta^{-b},\qquad v_p(g_{-r})=r/m.   \tag{3}
\]
Use \(\chi=\omega^{-r}\), the finite additive projector of R6, and \(D\) in the invariant coordinate. The Gauss valuation follows by expanding \((1+\varpi)^{[-b]_p}\): the first residue moment surviving mod \(p\) is at degree \(r\). For a general feature \(\chi=\omega^e\), \(0\le e<m\), its valuation is at least \(e/m\). In the integral shell parameter of R27, \(t/h(X)=\omega(t_{\rm label})\lambda_p\), and \(g_r\) regular and integral at zero has an integral expansion in that parameter. Its character projection retains only exponents congruent to \(e\). The designated feature in (3) therefore has valuation at least \(1-r/m+2\) in general and at least \(1-r/m+4\) if the original usual primary group is infinite, by the genuine Mellin divisibilities \(T_s^2\) and \(T_s^4\). Factors fixed outside finitely many primes are units.

When residue zero appears, \(g_r(O)=0\) unless \(4\mid r\). In the latter case \(w_0=g_r(O)\ne0\). The positive-index nontrivial characters still give the same lines (2). The zero point and the constant function on the unit classes yield the block
\[
    \begin{pmatrix} B&w_0\\ n w_0&w_0\end{pmatrix},\qquad
    B=\tfrac14\sum_{t\ne0}g_r([t]T).
\]
Its determinant is \(w_0^2((p/d)\pi^{r+1}-p)/4\ne0\). For the distribution identity, \(\sum_{T'\in E[\pi]}q(P+T')=\pi q([\pi]P)\) by the two original poles \(O,T_0\), their residues, and oddness; \(\pi\) fixes \(T_0\). Differentiate \(r\) times, apply the entire signed old list, and use its original \([\pi]\)-permutation with multiplier \((p/d)\) and its commuting fourth-root projection. Thus the complete block has rank \(n+\mathbf1_{4\mid r}\) when zero is present.

### The actual leading jet, including unequal populations

At \(T\) use the invariant Taylor variable \(v\) for the displacement from \(T\) in characteristic zero. On this neighborhood the term of degree \(h\) in an entry of (1) is \((a_i b_j)^h g_{J+h}([a_i b_j]T)/h!\). For a nonzero class \(u\) choose \(\epsilon_i\in\mu_4\) with \(a_i\equiv\epsilon_i u\bmod\pi\), and write \(a_i'=a_i/\epsilon_i\), and likewise for the columns. The entire matrix factors formally as \(U\operatorname{diag}_h(v^h C_h/h!)V^\top\), with row entries \(1_{[a_i]=u}\epsilon_i^{-J}(a_i')^h\) and analogous column entries. The zero class has no \(\epsilon_i\), and is included only for \(h\equiv-J\bmod4\), precisely when the kernel can see it. These statements remain valid for zero/nonzero pairs.

Suppose first that the row and column multiplicities agree under identification or inversion of classes. Write \(r_u\) for these multiplicities on the nonzero classes, and \(l\) on zero. Let \(h_0\in\{0,1,2,3\}\) be congruent to \(-J\bmod4\). Group-supported columns in \(U\) must supply exactly the population of that row class in a contributing determinant. The unique lowest-cost choice for nonzero \(u\) uses \(h=0,\ldots,r_u-1\); at zero it uses \(h=h_0+4j,\ 0\le j<l\). The column minimizer is its corresponding class list, as the populations agree. Consequently the coefficient of the precise order
\[
 s_*=\sum_{u\ne0}\binom{r_u}{2}+l h_0+2l(l-1)                         \tag{4}
\]
is, up to ordering signs,
\[
 (\det U_{\min})(\det V_{\min})
       \prod_h\frac{\det(C_h)_{I_h,J_h}}{(h!)^{|I_h|}}.                \tag{5}
\]
Lower coefficients vanish. Here \(I_h,J_h\) are the exact selected class sets at \(h\); the two side determinants are products of the ordinary within-class Vandermondes in \(a_i',b_i'\), times the displayed fourth-root factors; the zero class uses \(a_i^{h_0}\) times the Vandermonde in \(a_i^4\). All these factors are nonzero if the original labels have distinct fourth powers. The Cauchy–Binet expansion is finite at each degree. For \(A=B=\{1,\dots,M\}\), write \(M=lp+s\) with \(0\le s<p\); then \(4l\le r_u\le4l+4\) and the zero class has \(l\) labels. Each layer \(h<4l\) in (5) is the complete block, with its original scalar (3) when \(J+h<m\); at most four subsequent partial minors occur.

### One common choice in every prime of a whole window, with all partial minors nonzero

For a large real number \(P_0\), choose one representative of each fourth-root orbit in \(0<N(u)<P_0\). At each split study prime \(P_0\le p<2P_0\), these are all units and their residues cover \(G\): in a square fundamental domain of \(\pi\mathbf Z[i]\) the norm of the nearest representative is at most \(p/2<P_0\). Take \(q\) distinct rational primes \(\ell>2P_0\), and let \(A\) comprise all \(\ell u\). These copies have distinct fourth powers: if \(\ell_1u_1=\epsilon\ell_2u_2\) with distinct rational primes, \(\ell_1\) divides \(u_2\) in the Gaussian ring, impossible by the norm bound. Every window-prime angular class then has population at least \(q\). Let \(L\) be a positive rational integer divisible by each \(a\) in the Gaussian ring, with no prime factors beyond those in the norms (the lcm of all the norms is one option), and take \(b_j=L/a_j\). Each \(b_j\) is a Gaussian integer and \(p\nmid L\) for every prime in the window. Thus (1) is a single rational function throughout the window, and every such prime has corresponding inverse row/column class populations.

Choose the label of \(T\) so that in one complex embedding \(d\bar\lambda u_*\equiv L^{-1}\pmod\pi\). The row class \(a_i\) and its corresponding column \(L/a_i\) then receive the identity-ideal term of the last Euler sum in (2). More explicitly, take a fixed character \(\chi_0|_{\mu_4}=\epsilon^{-r}\) and write \(\chi=\chi_0\eta\) for \(\eta\in\widehat G\). In the gauge \(D_{ij}=\chi_0(a_i/a_j)^{-1}g_r([La_i/a_j]T)\), the Fourier eigenvalue indexed by \(\eta\) is the fixed common nonzero scalar times the displayed \(L\)-series for \(\chi_0\eta\); changing representatives only rescales rows and columns by units of modulus one. This follows also from (2) by substituting \(t=L a_i/a_j\); the phase \(\chi(Ld\bar\lambda u_*)\) is exactly one. After dividing by the common scalar the matrix is \(1+E\), with
\[
    \|E\|_2\le\sum_{\alpha\ \mathrm{primary},\,N\alpha>1}
                          |\alpha|^{-r-1}
             \le\zeta_{\mathbf Q(i)}(2)-1<1 \quad(r\ge3).
\]
Indeed the finite Fourier transform is unitary and gives the stated bound for the operator norm of the difference from the identity. The last inequality follows from \(\zeta_{\mathbf Q(i)}(2)=\zeta(2)L(2,\chi_{-4})<\zeta(2)<2\). Every principal compression therefore has singular values between \(1-\|E\|\) and \(1+\|E\|\), so all the matching partial determinants of (5) are nonzero. In particular (4) is now the exact characteristic-zero order on every selected division fibre, and (5) genuinely includes at least \(q\) full determinant factors, with one designated factor (3) per layer \(h<q\) if \(J+q\le m\). One can make this last choice for a growing window and \(q\). The other factors and denominators in (5) remain part of the exact equality; no independence of the several evaluations of the one original Mellin function is required.

The same row constraints bound neighboring jets in the units-only window, including unequal populations. Put \(H=\min r_u\), and write \(s_*+t\) for the degree. After the raw row/class selections, expand each minor of \(C_h\) in its \(n\) rank-one Fourier features. If a specified native feature at a layer \(h<H\) is omitted in a contributing term, the raw rows selected at that \(h\) cannot include every class: selecting all \(n\) requires the whole \(n\)-column Fourier basis. Assign one missing raw class \(u\) to each such \(h\). Compared with the unique minimum in that class, omitting an index \(h<r_u\) requires a distinct replacement at least \(r_u\), incurring at least \(r_u-h\ge H-h\) units of degree. For \(w\) distinct omitted native layers the total therefore satisfies \(t\ge1+2+\cdots+w\). Of any \(q\le H\) initial layers with \(J+q\le m\), at least \(q-\lfloor(\sqrt{8t+1}-1)/2\rfloor\) of the designated native factors remain. More generally all generalized Vandermondes within the class have the minimum ordinary Vandermonde as a factor, with integral Schur quotient. Each \(C_h\) Fourier normalization divides by at most \(p-1\), a local unit. The displayed factors \(h!\) must still be included. Every contributing \(h\) satisfies \(h\le \max r_u-1+t\), by the row-class degree bound. In the ball construction \(\max r_u\le9q\): in any one lattice coset modulo \(\pi\), a disk of radius \(\sqrt{P_0}\le\sqrt p\) fits inside a lattice-aligned square with side \(2\sqrt p\) and contains at most nine points; taking fourth-root orbits does not increase the number for a nonzero angular class. Thus \(9q+t\le p\) suffices to make all the displayed factorials units. The valuation gains are products of actual factors in one expansion and require no independence hypothesis on the moments.

### The common multiplication cost and all coefficients at the origin

For a quantitative family take the \(q\) rational primes \(\ell\) to be inert, with \(2P_0<\ell<4P_0\), e.g. \(q=o(P_0/\log P_0)\). Infinitely many such choices in growing windows follow from the prime number theorem in the fixed class \(3\bmod4\). No uniform prime theorem in growing moduli is used for the prior coverage. Write \(m_0=|A_0|=\pi_{\rm real}P_0/4+O(\sqrt{P_0})\) where \(\pi_{\rm real}\) is the circle constant, so \(M=q m_0\). Use the smaller valid common multiple \(L=\bigl(\prod\ell\bigr)\operatorname{lcm}_{u\in A_0}Nu\). Then
\[
 \log L=\sum_\ell\log\ell+(1/2+o(1))P_0 .
\]
In fact each rational prime power \(r^j<P_0\) for \(r\equiv1\bmod4\) is a Gaussian norm and hence contributes its usual lcm exponent. At inert primes, the lcm of norms contains only the powers \(r^{2j}<P_0\), contributing \(O(\sqrt{P_0}\log P_0)\) in total. Powers of 2 contribute \(O(\log P_0)\). The fixed-class prime number theorem gives the displayed asymptotic. Moreover any positive integer \(L\) with \(a\mid L\) in the Gaussian integers for every \(a\in A\) must contain every rational split prime below \(P_0\) and every selected \(\ell\). Summing the actual poles entrywise in (1) gives the unconditional estimate
\[
 \deg\operatorname{div}_\infty{\cal H}_{A,B}
 \ \le (\deg\operatorname{div}_\infty g_J)
 L^2\left(\sum_{a\in A}Na\right)\left(\sum_{a\in A}(Na)^{-1}\right)
 \ \ll_J (\deg\operatorname{div}_\infty g_J)L^2 M^2\log(2P_0).
\]
Here \(\sum_{u\in A_0}Nu=O(P_0^2)\) and \(\sum_{u\in A_0}1/Nu=O(\log(2P_0))\) by the elementary Gaussian lattice point count. This is an upper bound for the pole degree and is not an assertion of exact order in \(L\).

At the origin there is an exact cancellation of the common \(L\) after the characteristic-zero local substitution \(z\mapsto z/L\). This substitution is a unit operation at all primes of the chosen window. It replaces every entry by \(g_J((a_i/a_j)z)\) in the invariant analytic parameter. Set \(x_i=a_i^4,\ c_\ell=(4\ell)!h_{4\ell+1,d}/((4\ell-J)!h_{5,d})\), and \(s_O=\sum_{j=1}^M(4(\ell_0+j-1)-J)\). With \(V(x)=\prod_{i<j}(x_j-x_i)\), every coefficient at zero is given by the *same* global Taylor matrix:
\[
 \frac{[z^{s_O+4e}]{\cal H}_{A,B}(\exp_E(z/L))}{V(x)V(x^{-1})}
 =\sum_{\substack{\kappa\vdash e\\\ell(\kappa)\le M}}
     s_\kappa(x)s_\kappa(x^{-1})
     \prod_{j=1}^M c_{\ell_0+j-1+\kappa_{M-j+1}} .                    \tag{6}
\]
The \(s_\kappa\) are ordinary Schur polynomials, and \(\kappa\) is padded by zeros to length \(M\). Indeed apply Cauchy–Binet to the increasing Taylor index sets \(\ell_1<\cdots<\ell_M\); their shifted indices are precisely the indicated reversed partitions. The two determinant quotients are the defining alternant formulas for \(s_\kappa\), and the prefactors \(\prod(a_i/a_i)^{4\ell_0-J}\) cancel. Other degrees vanish. In particular the normalized first coefficient is exactly \(\prod_{j=1}^M c_{\ell_0+j-1}\).

The scalar removed on the left of (6) has genuine finite-place cost before normalization. It equals \(\pm V(a^4)^2/\prod a_i^{4(M-1)}\). At a selected inert \(\ell\), exactly \(m_0\) labels have \(\ell\)-valuation one. Within that block every pair gives \(v_\ell(a_i^4-a_j^4)=4\), because two different \(u\)'s are distinct modulo fourth roots at \(\ell\) (their mutual rotated difference has absolute value \(<2\sqrt{P_0}<\ell\)). Between this and the other blocks all differences are units. Among the unit blocks each class modulo fourth roots modulo \(\ell\) has at most one point per block, by the same bound after canceling that block's rational prime. For a pair in such a class exactly one of the four differences \(a_i-\epsilon a_j\) can be divisible by \(\ell\); its valuation is at most one since \(|a_i-\epsilon a_j|<8P_0^{3/2}<\ell^2\) for large \(P_0\). Hence
\[
 v_\ell\big(V(x)V(x^{-1})\big)
       =-4m_0^2(q-1)+O(m_0q^2).
\]
For \(2\le q=o(P_0)\) this is a negative valuation of order \(m_0^2(q-1)\) at each of the \(q\) distinct inert primes. Formula (6) removes this known scalar exactly; it does not charge it against the normalized determinant again.

The coefficients in (5) are evaluated at different division points for different primes, whereas a coefficient in (6) is one actual global number. The fixed elliptic function, all local nonzero leading minors, and their common-window coverage do not by themselves transfer their extra valuation to a chosen coefficient of (6). In particular the normalized first coefficient in (6) already has the original positive weight factors visibly, and counting those valuations also as an independent consequence of (5) would double count. The estimates here supply no positive net comparison across primes.