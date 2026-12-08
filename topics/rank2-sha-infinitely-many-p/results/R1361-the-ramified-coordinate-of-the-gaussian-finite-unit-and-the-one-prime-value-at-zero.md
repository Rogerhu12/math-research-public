# R1361 — 高斯有限单位的分歧坐标与原单素函数零点值

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-ramified-coordinate-of-the-gaussian-finite-unit-and-the-one-prime-value-at-zero.md)。以下保留全部证明正文。

# The ramified coordinate of the Gaussian finite elliptic unit is the ordinary one-prime value at zero

Use the Gaussian elliptic curve \(E=C_{34}\), \(K=\mathbf Q(i)\), \(p=P\bar P\) sufficiently large and completely split in the fixed quartic field of the [finite-weight cup](../notes/2026-12-08-a-fixed-real-quadratic-brauer-target-for-the-two-gaussian-elliptic-unit-families.md). The physical point here is \(P\), where the finite Hecke character \(\omega_E\) is ramified. The embedding of its coefficients is the same \(P\)-adic embedding. Write \(\pi=\psi_E(P)\), \(c=\bar\pi\bmod\pi=a_p(E)\bmod p\), \(M=p-1\). Thus \(\pi\) is a uniformizer, \(\pi\bar\pi=p\), and \(c\ne0,1\) for all sufficiently large primes in question: the curve has rational 2-torsion, and the Hasse bound excludes \(a_p\equiv1\bmod p\). Fix \(\mathfrak f=(f)\), the conductor of the Grössencharacter, the Néron differential \(\omega\), the period \(\Omega_\infty\) with lattice \(\Omega_\infty\mathcal O_K\), and \(T=\Omega_\infty/f\) in the resulting uniformization. For \(b\bmod\mathfrak f\) a unit put \(T_b=[b]T\), \(\psi_E((b))=\epsilon(b)b\). Use Kato's integer smoothed theta function with divisor \(25(O)-\sum_{U\in E[5]}(U)\); a reciprocal convention changes the common sign. The raw old sum as a logarithmic germ is
\[
                 \mathcal F(Q)=\sum_b\epsilon(b)^{-1}
                          \log_p\theta_5(T_b+Q).
\]
All fixed multiplicities in passing to the standard ray projector are prime to \(p\), as in the étale-coordinate calculation on the same unit. The complete old sum, including its coefficients in \(\mu_4\), is used below.

Let \(H_P(T_0)\in I[[T_0]]\) denote the one-prime integral series of Coates–Liang–Sujatha, Proposition 2.4 of [their first paper](https://arxiv.org/pdf/0901.3832). Here \(I\) is the integer ring of the completed maximal unramified extension of \(\mathbf Q_p\). Then the **integral depth** of the ramified local Kummer specialization \(U_E\) at weight \((1,0)\) is
\[
               \operatorname{depth}\operatorname{loc}_P(U_E)
                         =v_p(H_P(0)).
                                                                         \tag{1}
\]
The right side is at the argument \(0\) of that particular power series. Its center for ordinary descent is \(T_0=p\), as is important below. If \(s\) is the ordinary usual Selmer corank (over \(\mathbf Q\)) then \(v_p(H_P(0))\ge s\). Consequently depth \(<4\) on this original ramified side suffices for full usual finiteness on the rank-two curve. The unramified side in the companion calculation has a different depth bound from the global elliptic-unit complex.

## The actual ramified integral lattice and its local three terms

Choose the strict Lubin–Tate parameter with \([\pi]Y=\pi Y+Y^p\). Pick \(S\in E[\pi]\setminus O\) with parameter \(\rho\), so \(\rho^M=-\pi\). The completion of the division field at \(P\) is \(J=\mathbf Q_p(\rho)\), totally tamely ramified of degree \(M\); \([a]S\) has parameter \(\omega(a)\rho\). The old division points used to define the theta individual terms are unramified. Unramified Frobenius acts on them by \([\pi]\) and \(\epsilon(\pi)=1\); the old weighted positive coefficients, and its constant with any compatible logarithm, descend to \(\mathbf Q_p\). The ramified primitive finite character is the original \(\omega_E\), whose value on \(((b\bmod\mathfrak f),(a\bmod P))\) is \(\epsilon(b)\omega(a)\). The diagonal \(\mu_4\) is in its kernel and theta is invariant under that diagonal. The Kummer projection at \(P\) is explicitly obtained by summing \(\omega(a)^{-1}\mathcal F([a]S)\) and dividing by \(M\#(\mathcal O_K/\mathfrak f)^\times\). Changing the generator and the finite norm and smoothing conventions alters only the indicated \(p\)-units.

Precisely, the logarithms of units in the \(\omega\)-isotypic integral group of \(J\) form \(\rho\mathbf Z_p\). For a principal unit \(1+y\rho+O(\rho^2)\) with \(y\in\mathbf Z_p\), the first coefficient of the logarithm divided by \(\rho\) reduces to \(y-c^{-1}y^p\bmod p\); of the terms in the logarithm only powers \(1,p\) contribute at valuation \(1/M\). For a general element of \(1+\mathfrak m_J\) all terms have valuation at least \(1/M\). The eigenspace of this level in \(J\) is \(\rho\mathbf Z_p\). Because \(c\ne1\), projection of a unit with \(y=1\) already gives an integral generator of \(\rho\mathbf Z_p\). There is no lost \(p\)-torsion on passage to logs: \(\mathbf Q_p(\zeta_p)\) is distinct from \(J\). For example if it were the same, a primitive \(p\)-th root of unity with first coefficient \(y\ne0\) in that residue field would have zero logarithm contrary to the calculation. Nontriviality of \(\omega\) on inertia also removes the valuation summand. Thus with \(f_n=[Y^n]\mathcal F(Q(Y))\) the normalized raw reader
\[
  L_{\rm ram}=\frac{1}{M\rho}
       \sum_{a\in\mathbf F_p^\times}\omega(a)^{-1}\mathcal F([a]S)
        =\sum_{k\ge0}(-\pi)^k f_{1+kM}                               \tag{2}
\]
has exactly that integral depth. This uses the local Kummer lattice of the finite character, via the prime-to-\(p\) projector and the chosen trivialization over \(J\).

The positive coefficients of each logarithm satisfy \(v_p(f_n)\ge-v_p(n)\) by the integral logarithmic derivative. In (2) every \(k\ge3\) has \(k-v_p(1+kM)\ge3\) for \(p\ge7\) (for \(k=3\) the index is a unit; for \(k\ge4\), \(1+kM<p^{k-2}\)). In particular
\[
 L_{\rm ram}\equiv f_1-\pi f_p+\pi^2 f_{2p-1}\pmod {p^3}.           \tag{3}
\]
The coefficient \(f_p\) can have a \(p\)-denominator. Write \(g=D_\omega\mathcal F,\ D_\omega=d/\omega\), viewed as the fixed algebraic logarithmic derivative on the curve. If \(a=(\pi-\pi^p)^{-1}\) and \(b=p\pi^{p-1}a/(\pi-\pi^{2p-1})\), the normalized invariant logarithm of \(Y\) starts \(Y+aY^p+bY^{2p-1}\). Consequently \(f_p=D_\omega^{p-1}g(O)/p!+a g(O)\) and \(f_{2p-1}=D_\omega^{2p-2}g(O)/(2p-1)!+paD_\omega^{p-1}g(O)/p!+b g(O)\). The coefficient of \(g(O)\) in (3) is zero modulo \(p^3\), and the other two give
\[
 L_{\rm ram}\equiv
 \frac{(p-1)\pi}{p!}D_\omega^{p-1}g(O)+
             \frac{\pi^2}{(2p-1)!}D_\omega^{2p-2}g(O)\pmod{p^3}.     \tag{4}
\]
This holds before using any lower bound on the Selmer corank or on the second critical value.

## The bounded measure, the finite Gauss factor and the exact one-prime function

Take \(\delta_P:\widehat{\mathbf G}_m\longrightarrow\widehat E\) over \(I\), with linear term \(\Omega_P\in I^\times\), as in Coates–Liang–Sujatha (26)–(28). Define \(\mu\) by its Amice transform
\[
 \int_{\mathbf Z_p}(1+z)^u\,d\mu(u)
 =\mathcal F(\delta_P(z))-\frac1p\mathcal F([\pi]\delta_P(z)).       \tag{5}
\]
This is a bounded *integral* measure. Before the old sum, write each difference as \(p^{-1}\log(U_b(Q)^p/U_{\pi b}([\pi]Q))\). The ratio is 1 modulo \(p\) as an integral power series, since \([\pi]\) is geometric Frobenius on the special elliptic curve and physical arithmetic Frobenius takes \(T_b\) to \(T_{\pi b}\). The positive logarithm divided by \(p\), including its constant, is then integral. Reindexing old terms uses \(\epsilon(\pi)=1\). Composing with the integral \(\delta_P\) preserves boundedness. Moreover \(\mu\) is supported on \(\mathbf Z_p^\times\): sum (5) over the translates by \(\mu_p\). The first term sums to \(\mathcal F([\pi]Q)\) by Kato's full norm on \(\theta_5\), again after permuting the old indices. Each occurrence in the second term equals \(p^{-1}\mathcal F([\pi]Q)\). On the measure side this sum is \(p\) times the Amice transform of its restriction to \(p\mathbf Z_p\).

Choose \(\zeta_p\) so that \(\delta_P(\zeta_p-1)=S\). The second term of (5) is constant on \(E[\pi]\), so its finite character projection vanishes there. Applying finite additive Fourier transformation of (5) and using its actual support gives exactly
\[
 L_{\rm ram}
   =\frac{\tau(\omega^{-1})}{M\rho}
                    \int_{\mathbf Z_p^\times}\omega(u)\,d\mu(u),
 \qquad \tau(\omega^{-1})=\sum_{a=1}^{p-1}\omega(a)^{-1}\zeta_p^a.
                                                                         \tag{6}
\]
Indeed reindex \(a\) by \(au\). The constant in the Gauss sum is zero and its coefficient of \(\zeta_p-1\) is \(\sum_a a\omega(a)^{-1}\equiv-1\bmod p\). All remaining terms are divisible by \((\zeta_p-1)^2\). Thus the displayed multiplier is a unit, not an unspecified possibly nonintegral period.

Here is the exact identification of the moment in (6). For \(n\ge3,\ n\equiv1\bmod M\), and for our choice of primitive old \(T\), direct differentiation of (5) gives
\[
 \int_{\mathbf Z_p^\times}u^n\,d\mu(u)
        =4 f^n(25-5^n)H_P((1+p)^n-1).                              \tag{7}
\]
To see all the fixed factors, the invariant \(n\)-th derivative of \(\log\theta_5\) at \(T_b\) is
\[
 (-1)^{n-1}(n-1)!
 \left(25 E_n^*(T_b)-5^n E_n^*(5T_b)\right).
\]
This follows from its divisor and the reduced theta formula; equivalently see Coates–Liang–Sujatha II, [Prop. 2.2, (17)–(21)](https://arxiv.org/pdf/1005.4206). The complete sum over \(b\) of the first Eisenstein value with the weight \(\epsilon(b)^{-1}\) is
\(4(f/\Omega_\infty)^n L(\bar\psi_E^n,n)\). Indeed group the absolutely convergent sum by principal ideals with generator \(b\bmod\mathfrak f\). Its four associates supply the factor 4 and \(\epsilon(b)^{-1}=\epsilon(b)^{-n}\). The second old sum has the same value since \(\epsilon(5)=1\). Here \(n\) is odd, and \(\psi_E^n\) has its original tame conductor, so no local factor is being removed silently. The chain rule in the multiplicative logarithm contributes \(\Omega_P^n(1-\pi^n/p)\). These are precisely the period and the \(P\)-Euler of (28); this proves (7).

Let \(n=p^h\to0\) in \(\mathbf Z_p\). On \(\mathbf Z_p^\times\), \(u^{p^h}\to\omega(u)\) uniformly. In the same limit \(f^{p^h}\to[f\bmod P]\), and \(5^{p^h}\to[5]\). Thus by boundedness and (7),
\[
           \int\omega\,d\mu
               =4[f\bmod P](../notes/25-[5])H_P(0).                         \tag{8}
\]
All indicated multipliers in (6) and (8) are units for sufficiently large \(p\). Equations (6)–(8) prove (1) in the actual local integral lattice, without evaluating the rational completed comparison of two Beilinson–Flach branches off its center.

## Corank and the classical critical values

By Coates–Liang–Sujatha, [Theorem 2.5 and (31)–(33)](https://arxiv.org/pdf/0901.3832), \(H_P((1+p)(1+T)-1)\) has the integral factor \(T^s\). Here the surjection of the one-prime Iwasawa dual onto the base Selmer dual gives the factor, and their Propositions 2.6 and (37) identify the \(\mathcal O_K\)-rank plus the \(P\)-corank with the usual rational \(p^\infty\)-Selmer corank when \(E/\mathbf Q\). In particular \(H_P(T_0)=(T_0-p)^s h(T_0)\) with \(h\in I[[T_0]]\). Evaluation at zero now proves the stated lower bound. The curve has exact rational rank two and positive sign, so infinite usual \(p\)-primary Sha would give \(s\ge4\) by parity. For any \(r\ge1\), \((1+p)^{p^r}-1\in p^{r+1}I\). The divided difference of \(H_P\) between that point and zero is in \(p^{s-1}I\) if \(s\ge1\), by the last factorization. Thus
\[
 H_P(0)\equiv H_P((1+p)^{p^r}-1)\pmod{p^{s+r}}.                    \tag{9}
\]
Taking \(r=1\) compares the ramified finite unit to the normalized critical \((p-1)!\Omega_\infty^{-p}L(\bar\psi_E^p,p)\) with the actual unit period \(\Omega_P^p\) and Euler \(1-\pi^p/p\) of (28). In particular the known lowest allowed digit for the classical one-prime value and for the ramified Kummer unit agrees after these unit normalizations. The argument is unchanged for the companion \(B=C_3\) with its primitive old conductor. Since \(L(B,1)\ne0\), (28) at \(n=1\) makes \(H_{P,B}(p)\) a unit for all sufficiently large \(p\) under consideration: its normalized algebraic critical value is fixed nonzero, and \(1-\pi_B/p\equiv1-c^{-1}\) is a unit. Hence \(H_{P,B}(0)\) is a unit and the ramified local Kummer unit of \(B\) is primitive, in its own integral line. This gives a fixed companion normalization for the two logarithmic coordinates in the finite-weight cup. The ramified \(E\)-coordinate is nonzero at every prime under consideration, since it is a logarithm of the nontrivial algebraic finite-character unit and Baker–Brumer applies. Its depth, and the depth of the distinct étale reader of the same unit, have not been bounded above for infinitely many primes.
