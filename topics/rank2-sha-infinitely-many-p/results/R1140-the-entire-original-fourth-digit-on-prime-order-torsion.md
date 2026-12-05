# R1140 — Both remaining digits of the actual CLS derivative on prime-order étale torsion

Let \(E:y^2=x^3+17\), with its original Néron differential \(\omega\). Retain \(g,S,\mu,\delta,b,Q_m,f,\pi,\bar\pi\) from R1136 and [R1138](R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md). Write \(e=p-1\) and exclude the fixed finite set consisting of primes below fixed denominators, ramification and conductor support, as well as \(p\le 5\). We work at a good split prime and in the unramified completion \(W\) at its selected place. For a unit \(t\) put
\[
 \lambda(t)=\frac{e}{p}\log\bigl(t/[\bar t]\bigr),
\]
where \([\bar t]\) is the Teichmüller lift of the residue. For \(j=0,1,2,3\), define fixed elliptic functions
\[
  H_j(z)=\sum_A c_A\,Z(A)^j Z(z-A),\qquad Z(z)=E_1^*(z).
\]
Here \(A,c_A\) are precisely the simple poles and residues of \(g\omega\) in R1138, and \(H_0=g\).

The following single algebraic number over the fixed CM field gives the full valuation test. Let \(u\) run over the nonidentity points in the opposite prime-order kernel \(E[\bar\pi]\), and set
\[
 \ell(u)=-p Z(u)=
 \frac{D_\omega^2\psi_{\bar\pi}(u)}{2D_\omega\psi_{\bar\pi}(u)},\qquad
 T_p=\sum_{u\in E[\bar\pi]\setminus O}\sum_{j=0}^3
       \binom ej p^j\ell(u)^{e-j}H_j(u).
 \tag{A}
\]
Here \(\operatorname{div}\psi_{\bar\pi}=[\bar\pi]^*[O]-p[O]\); each \(u\) is a simple zero. Then \(T_p\in K\) is integral at \(\mathfrak p\). For \(P'=Q_4/f\), \(v'=\bar\pi^3\) and \(\ell_4(P')=-p^4 Z(P')\), one has
\[
 D_\omega^{p-2}S(O)\equiv
 \frac{\delta b^e(v')^{e+1}}{\bar\pi^4\ell_4(P')^e}\ T_p\pmod {p^4W}.
 \tag{B}
\]
The prefactor is a unit. In particular the entire original fourth-digit test is \(v_{\mathfrak p}(T_p)<4\); its nonvanishing in characteristic zero is not sufficient. The formula is an identity at good split primes and does not assert its required valuation at infinitely many primes.

**Proof of (A)–(B).** We give the direct argument first. For completeness, the fixed-function, local-integrality and trace details used here are proved in the subsections below. The central vanishing used in R1138 gives \(g(z)=\sum_A c_A Z(z-A)\) with no additive constant and \(\operatorname{Tr}_{[\alpha]}g=\alpha g\) for \(\alpha=\pi,\bar\pi\). Each \(H_j\) is rational over \(\mathbb Q\) and has \(\mu_6\)-weight \(-j\). For any \(\alpha=\bar\pi^s\) set \(Y_\alpha=D\log\psi_\alpha=\alpha Z(\alpha z)-p^s Z(z)\), with \(\operatorname{div}\psi_\alpha=[\alpha]^*[O]-p^s[O]\). The finite term of \(Y_{\bar\pi}\) at \(u\) gives the expression for \(\ell(u)\) in (A). On the special fibre its residues at all \(p\) poles are one. Translation by \(u\) changes it by an additive character of \(E[\bar\pi]\), whose value is \(\ell(u)\bmod p\). The character is injective: otherwise \(Y_{\bar\pi}\) descends to the étale quotient and has just one simple pole, impossible in genus one. This proves that all \(\ell(u)\) are units.

Take \(\Phi=[v']\), \(z=aP'\) with \(p\nmid a\), and \(u=\Phi z\). Then
\[
 \ell_4(z)=v'\ell(u)+pY_{v'}(z).
\]
The last function is integral at \(z\), so \(\ell_4(z)\) is a unit. Since \(R_a=D\log\psi_a=aZ(az)-a^2Z(z)\) is integral at \(P'\), the exact quotient is
\[
 \ell_4(aP')/(a\ell_4(P'))=1-p^4 R_a(P')/(a^2\ell_4(P'))\equiv1\bmod p^4 .
\]
Thus the weight \(a^e\) in R1138 may be replaced by \(\ell_4(z)^e/\ell_4(P')^e\). Expand the numerator binomially modulo \(p^4\); only \(j=0,1,2,3\) survive.

For \(B_j=\operatorname{Tr}_\Phi(Y_{v'}^j g)\) one has \(B_0=v'g\) exactly and
\[
 B_j\equiv(v')^{j+1}H_j\bmod p^3,\qquad 1\le j\le3 .
\]
Indeed at \(B=\Phi A\) the sole pole in the fibre contributes residue \(v' c_A Y_{v'}(A)^j\), and \(Y_{v'}(A)=v'Z(\Phi A)-p^3 Z(A)\). At \(O\) the order-\(j\) term disappears modulo \(p^3\): the residues of \(Y_{v'}\) along the kernel are one there, including the exceptional \(1-p^3\), and the common leading term is multiplied by \(\sum_{\ker\Phi}g=v'g(O)=0\). The \(\mu_6\)-weight \(-j\) rules out the remaining lower positive orders and the constant. This comparison is on the smooth proper integral model over the unramified ring where the relevant torsion sections are disjoint. On the fibres \(u\ne O\) all functions being evaluated are regular. The \(j\)-th summand in the binomial expansion has factor \(p^j\), so \(B_j\bmod p^3\) suffices for \(j\ge1\). All powers of \(v'\) combine as \((v')^{e-j}(v')^{j+1}=(v')^{e+1}\). All primitive order-\(p^4\) points in R1138 comprise the whole fibres above \(E[\bar\pi]\setminus O\). This proves (B). Galois over \(K\) permutes these prime-order points and preserves the rational functions and the intrinsic finite terms of the division functions. Therefore \(T_p\in K\). Integrality follows term by term. The additional Mellin multiplicity used in the following normalized corollary plays no role in (A)–(B).

## Rank-two normalized corollary

For \(u\in E[\bar\pi]\setminus O\) (its canonical unramified lift) put
\(\ell(u)=-pZ(u)\) and \(h(u)=\lambda(\ell(u))\). These use only the first three digits of an unramified algebraic unit:
\[
 \ell(u)=\frac{D_\omega^2\psi_{\bar\pi}(u)}
                  {2D_\omega\psi_{\bar\pi}(u)} ,
 \qquad \operatorname{div}\psi_{\bar\pi}=[\bar\pi]^*[O]-p[O].
\]
Define, for an indeterminate \(h\),
\[
 d_0=\tfrac12h^2+\tfrac p6h^3,\qquad
 d_1=e h+\tfrac{pe}2h^2,\qquad
 d_2=\tfrac12e^2+\tfrac p2(e^2-e)h,\qquad
 d_3=p(e^3/6-e^2/2).
\]
The complete residual criterion is the single ordinary trace
\[
 C_p=\sum_{u\in E[\bar\pi]\setminus O}\sum_{j=0}^3
        d_j(h(u))\frac{H_j(u)}{\ell(u)^j}\pmod {p^2}.
 \tag{1}
\]
The sum is fixed by unramified Galois and lies in \(\mathbb Z_p/p^2\). The original fourth-digit congruence \(p^4\mid D_\omega^{p-2}S(O)\) holds if and only if \(C_p=0\). With \(P=Q_3/f\), \(v=\bar\pi^2\), define \(\ell_3(P)=-p^3 Z(P)\), and
\[
 c_0=\lambda(v)-\lambda(\ell_3(P))\pmod p .
\]
For the fixed choices of R1138 the numerical comparison including the unit is
\[
 \boxed{\ \frac{D_\omega^{p-2}S(O)}{p^2}\equiv
       \frac{\delta b^{p-1}}{\bar\pi}(1+p c_0) C_p\pmod {p^2}. \ } \tag{2}
\]
Only the unit converting to that specific differential/trivialization uses \(P\); the entire valuation test (1) uses only prime-order points.

## Rank-two Mellin cancellation

Since \(Z(z)=\zeta(z)-\eta_\Lambda(z)\) is odd, periodic and has constant antiholomorphic derivative, its isogeny distribution is
\(\sum_{h\in E[\alpha]}Z(z+h)=\alpha Z(\alpha z)\) for every CM endomorphism \(\alpha\ne0\). The poles and residues of both sides agree, their antiholomorphic derivatives agree, and the resulting holomorphic constant is zero by oddness. R1138 gives \(\sum c_A Z(A)=0,\ \sum c_A=0\). Hence \(H_0=g\) by comparing poles and evaluation at \(O\). For \(\alpha=\pi,\bar\pi\), either conjugate split-prime Frobenius permutes \(\mathcal A\) preserving \(c_A\in K\). This proves \(\operatorname{Tr}_{[\alpha]}g=\alpha g\), where the trace is additive on fibres.

Write \(\mathcal M(k)=\int_{\mathbb Z_p^\times}\langle t\rangle^k\,d\mu(t)\). For \(k>0\) a multiple of \(p-1\), Fourier projection onto \(p\mathbb Z_p\), the preceding trace, and the definition of \(b\) give
\[
 \mathcal M(k)=b^{-k}(1-\pi^{k+1}/p)D_\omega^k g(O).
\]
CLS (23)–(24) identify the derivative here with
\(C f^{k+1}k!\Omega_\infty^{-k-1}L_{\mathfrak f}(\bar\psi^{k+1},k+1)\) for fixed nonzero \(C\) (the sign is fixed since \(k+1\) is odd). Taking the formal trivialization of CLS, so \(b=\Omega_p^{-1}\), their (28) now identifies \(\mathcal M(k)\) with
\(C f^{k+1}\Omega_p^{-1} H_p((1+p)^{k+1}-1)\).
Both sides extend analytically from this tame branch in \(k\); \(f^k\) has a nowhere-vanishing analytic extension since \(f\) is a local unit in \(\mathbb Q_p\). Changing the formal trivialization changes that prefactor by a nowhere-vanishing analytic unit. Positive integral weights on the branch accumulate at zero. CLS Theorem 2.5 and equation (32) give multiplicity at least \(\mathrm{rank}\,E(\mathbb Q)\ge2\). Thus
\[
 \int_{\mathbb Z_p^\times}1\,d\mu=
 \int_{\mathbb Z_p^\times}\lambda(t)\,d\mu=0 .
 \tag{3}
\]
This uses no regulator nondegeneracy. Put \(W_p(t)=t^2/2+pt^3/6\). For \(t\in\mathbb Z_p^\times\), \(t^{p-1}=\exp(p\lambda(t))\), so after (3) the normalized unit moment equals \(\int W_p(\lambda(t))\,d\mu(t)\bmod p^2\). Nonunits contribute zero mod \(p^4\) before normalization. The value of \(\lambda(t)\bmod p^2\) depends only on \(t\bmod p^3\). R1138 therefore gives
\[
 \frac{D_\omega^{p-2}S(O)}{p^2}\equiv
 \frac{\delta b^{p-1}}{\bar\pi^3}\!
 \sum_{a\in(\mathbb Z/p^3)^\times}W_p(\lambda(a))g(aP)\pmod{p^2}.
 \tag{4}
\]
Also \(\sum_a g(aP)=0\) exactly and \(\sum_a\lambda(a)g(aP)\equiv0\bmod p^2\), by the same mass identity and (3). In particular a common shift of all \(\lambda(a)\) preserves the latter congruence.

## Fixed functions and integral torsion coordinates

The completed zeta values at nonzero torsion points are algebraic and Galois-equivariant here. For any integer \(n\) killing \(A\), the rational division function has
\[
 D\log\psi_n(z)=n Z(nz)-n^2Z(z).
\]
Both sides are odd meromorphic elliptic functions with the prescribed simple-pole residues. Their common finite term at \(A\) is \(-n^2 Z(A)\), equivalently \(D^2\psi_n(A)/(2D\psi_n(A))\). The odd parameter \(-x_E/y_E\) translated to the point agrees with the additive coordinate to second order. This makes the finite-term statement algebraically intrinsic. For \(j=2,3\), \(\sum_A c_A Z(A)^j=0\) by the \(\mu_6\)-character \(u^{1-j}\); for \(j=1\) use R1138 as above. Thus all \(H_j\) are meromorphic elliptic with simple poles only in \(\mathcal A\), and their principal parts and their regular values at \(O\) are algebraic and Galois-equivariant. It follows that \(H_j\in\mathbb Q(E)\). For \(\xi\in\mu_6\),
\(H_j(\xi z)=\xi^{-j}H_j(z)\). Indeed \(c_{\xi A}=\xi c_A\) and \(Z(\xi z)=\xi^{-1}Z(z)\).

For \(\alpha=\bar\pi^s\), put \(Y_\alpha=D\log\psi_\alpha\) with divisor of \(\psi_\alpha\) equal to \([\alpha]^*[O]-p^s[O]\). One may take a scalar multiple of \(\prod_{h\in(E[\alpha]\setminus O)/\{\pm1\}}(x_E-x_E(h))\). Its logarithmic derivative is integral at points whose reductions lie outside \(E[\alpha]\). Its poles on the integral étale subgroup have residues one except at \(O\), where the residue is \(1-p^s\). Again by comparing poles, antiholomorphic derivatives and oddness,
\[
 Y_\alpha(z)=\alpha Z(\alpha z)-p^s Z(z). \tag{5}
\]
This also gives the displayed formula for \(\ell(u)\). For \(\alpha=\bar\pi\), the mod-\(p\) differences \(Y_\alpha(z+u)-Y_\alpha(z)\) for \(u\in E[\bar\pi]\) are constants, since their simple poles cancel. These constants define an additive character. It is nonzero at every \(u\ne O\); otherwise the function descends through the étale quotient and has exactly one simple pole there, impossible on a genus-one curve. Its value is the reduction of the finite term at \(u\) minus that at \(O\), thus \(\ell(u)\bmod p\); the latter finite term at \(O\) is zero by oddness. Hence \(\ell(u)\) is a unit for all these \(u\).

Take \(\varphi=[v]=[\bar\pi^2]\) and \(Y=Y_v\). For each point \(z=aP\) of exact order \(p^3\) in the opposite étale group, \(u=\varphi z\) has order \(p\); \(Y(z)\) is integral. Equation (5) gives the exact identity
\[
 \ell_3(z)=-p^3 Z(z)=v\ell(u)+pY(z).
 \tag{6}
\]
Thus \(\ell_3(z)\) is likewise a unit. For any integer \(a\) prime to \(p\), \(R_a=D\log\psi_a\) is integral at \(P\), since the reduction of \(P\) is nonzero of \(p\)-power order. The multiplication identity above shows
\[
 \frac{\ell_3(aP)}{a\ell_3(P)}
   =1-\frac{p^3 R_a(P)}{a^2\ell_3(P)}\equiv1\bmod p^3.
\]
It follows that \(\lambda(a)\equiv\lambda(\ell_3(aP))-\lambda(\ell_3(P))\bmod p^2\).

## Descending the complete two-digit expression

Set \(A(z)=Y(z)/(v\ell(u))\) for \(u=\varphi z\). Applying \(\lambda\) to (6) and expanding the convergent logarithm gives
\[
 \lambda(a)\equiv k'(z)+c_0,\qquad
 k'(z)=h(u)+e A(z)-peA(z)^2/2 \pmod {p^2}.
 \tag{7}
\]
For (7) one can initially take \(c_0=\lambda(v)-\lambda(\ell_3(P))\bmod p^2\); its final occurrence in (2) only needs its residue. By (3) and the remarks after (4), the sums of \(g\) and of \(k'g\) vanish modulo \(p^2\). Expanding \(W_p(k'+c_0)\) in \(\sum_a W_p(k'+c_0)g(aP)\) leaves \(\sum_a (W_p(k')+pc_0 k'^2/2)g(aP)\), hence precisely \((1+p c_0)\sum_a W_p(k')g(aP)\bmod p^2\). In particular the sign of this unit correction is positive.

Writing \(h=h(u)\), we have
\[
 W_p(k')\equiv
 \tfrac12(h+eA)^2-\tfrac{pe}{2}(h+eA)A^2+
 \tfrac p6(h+eA)^3
 =\sum_{j=0}^3 d_j(h)A^j \pmod{p^2}.
\]
It remains to sum the powers of \(Y\) over the \(\varphi\)-fibres. As rational functions modulo \(p^2\), put \(B_j=\operatorname{Tr}_\varphi(Y^j g)\). For \(j=0\), \(B_0=vg\) by distribution. For \(1\le j\le3\), the poles off \(O\) are at most simple at \(B=\varphi A\), with residue \(v c_A Y(A)^j\). Indeed only the point \(A\) in that fibre is a pole of \(g\); and \(\varphi^*\omega=v\omega\). By (5), \(Y(A)=vZ(\varphi A)-p^2 Z(A)\), so the residue is \(v^{j+1}c_B Z(B)^j\bmod p^2\). At \(O\) the possible order is at most \(j\). Mod \(p^2\) the order-\(j\) coefficient is proportional to \(\sum_{h_0\in E[v]}g(h_0)=v g(O)=0\), since \(Y\) has uniform residue one modulo \(p^2\) at those points. The remaining pole order is at most \(j-1\). Weights exclude all these lower poles: for \(\xi\in\mu_6\), \(Y(\xi z)=\xi^{-1}Y(z)\) and \(B_j(\xi z)=\xi^{-j}B_j(z)\). In the odd standard parameter \(-x_E/y_E\), which transforms exactly by \(\xi\), each pole order must be \(j\bmod6\); the character differences are units for \(p>3\). No positive order at most \(j-1\) qualifies. Thus \(B_j-v^{j+1}H_j\) is a global regular function modulo \(p^2\), and is constant. Its nontrivial \(\mu_6\)-weight makes the constant zero. These integral comparisons can be made over the unramified ring where all points in the fibres above \(O\) and above \(\mathcal A\) become disjoint sections; reduction of holomorphic constants on the proper connected genus-one model gives the same conclusion over \(W/p^2\).

The primitive points in the \(aP\) sum are the union of the entire fibres over \(u\in E[\bar\pi]\setminus O\). On each fibre the trace of \(g A^j\) is \(v H_j(u)/\ell(u)^j\bmod p^2\). Insert this in (4) and use \(v/\bar\pi^3=\bar\pi^{-1}\) to obtain (2). The factor there is a unit. No claim of nonvanishing of the full trace (1) for infinitely many primes is made.

**Primary source.** J. Coates, Z. Liang and R. Sujatha, *The Tate–Shafarevich group for elliptic curves with complex multiplication*, §2, Theorem 2.3, Proposition 2.4, Theorem 2.5, and equations (23)–(24), (28), (32). [arXiv:0901.3832](https://arxiv.org/abs/0901.3832)
