# The faithful angular estimate for the original two-variable class group and all wild anticyclotomic ranks

R57 Supplement 344. Joint work with original_cycle. This is an intermediate result for the original local conditions.

Let \(A:y^2=x^3-d^2 x\), \(d=137,219\), \(K=\mathbf Q(i)\), and \(\psi\) be the covariant Gaussian character on \(T_p A\), with \(\psi\bar\psi=\chi_{\rm cyc}\). Fix a sufficiently large prime \(p\equiv3\bmod4\) of good reduction. Put \(O=\mathbf Z_{p^2}\), \(k=O/p\), \(P=\operatorname{Frac}O\), \(N=p+1\), \(Q=p^2-1\), \(\omega=\operatorname{Teich}(\psi\bmod p)\) and \(\langle\psi\rangle=\psi/\omega\). Let \(e\) select the \(\omega\)-isotype, \(\Gamma=\operatorname{Gal}(K(A[p^\infty])/K(A[p]))\), \(\Lambda=O[[\Gamma]]\), and \(C=e\varprojlim_n (O\otimes_{\mathbf Z}\mathrm{Cl}(K(A[p^n])))\) with norm transitions, as in R333. For a character \(\eta\) on this component use \(C_\eta=C\otimes_{\Lambda,\eta}O_\eta\), where evaluation on \(\Gamma\) is its actual wild character. Use coordinates \(Z_i=\psi(\gamma_i)^{-1}\gamma_i-1\) at the original Tate point. Write \(b=\dim_k C/(p,Z_1,Z_2)C\) and \(s=\dim_{\mathbf F_p}\mathrm{Sel}_p(A/\mathbf Q)\), with all the usual local conditions.

The angular character in R282 is \(\theta=\omega^{p-1}\). Put \(\phi=\psi\theta\) and let \(\sigma\) be the nontrivial automorphism of \(O\). The point on the original tame component is
\[
                \eta_*=\sigma\phi=\omega\langle\bar\psi\rangle,\qquad
                \chi_{\rm cyc}\eta_*^{-1}=\phi .
\]
Retain R282's old conductor, differential, period, primitive Honda point \(w_1\), and fixed rational smoother \(c\). In particular its angular local reading is the integer
\[
 w=v_p L_\theta(R_c)=v_p(V_1)-1/N,\quad
 V_1=\sum_{a\in\mathbf F_{p^2}^{\times}}\omega(a)^{1-p}
             (D\log R_c)([a](-\Omega/p)).
\]
Only \(V_1\ne0\) is assumed in the algebraic conclusions below. The asymptotic hypotheses ensuring this condition appear at the end.

## Integral angular specialization

There is an equality of lengths and an upper bound
\[
 \ell_O H^2(G_{K,S},O(\phi))=\ell_O C_{\eta_*}\le w-s+b,       \tag{1}
\]
where \(S\) contains the places over \(p\), the conductor of \(\psi\), and infinity. Here and below take the minimal such \(S\), or remove the local Euler corrections of any enlarged \(S\). Consequently \(C_{\eta_*}\) is finite. If its elementary exponents are \(a_1\ge\cdots\ge a_b>0\), then \(\sum_j(a_j-1)\le w-s\). In particular \(a_1\le w-s+1\) when \(b>0\).

To see which group the Euler bound controls, apply R282 §1 with the integral compact lattice \(T=O(\chi_{\rm cyc}\phi^{-1})\), discrete Cartier dual \(D_\phi=(P/O)(\phi)\), and rational compact local condition equal to the kernel of \(L_\theta\) at \(p\). Its singular integral quotient is \(O\). Indeed the actual compatible Coleman unit \(\beta-w_{\rm Honda}\) of R282 has unit logarithm there. The Tate-orthogonal local condition on \(D_\phi\), with the finite conditions away from \(p\), defines \(S_\phi\). R282 uses the full \(\phi^{-1}\)-twist of the R280 elliptic-unit Euler system with all auxiliary corestrictions. The bottom singular value is \(L_\theta(R_c)\); the fixed frame and smoothing comparisons are units. For this rank-one lattice Rubin's rank-one quotient condition uses the identity element. The coefficient and dual error groups vanish by the tame scalar \(-1\), which acts as minus on both lattices and fixes the cyclotomic character. Rubin, *Euler Systems*, Theorem 2.2.10(ii), printed p. 38, with proof on p. 39, therefore gives \(\ell_O S_\phi\le w\). It bounds the full discrete group. [Primary source](https://www.wstein.org/people/rubin/book/hEulerSystems.pdf#page=50)

For precision identify the strict discrete group \(S_{\rm str}(\eta)\) at \(\eta=\eta_*\). At level \(n\), \(\eta\bmod p^n\) factors through \(F_n=K(A[p^n])\). Over \(K\) a continuous cocycle with these coefficients is an equivariant homomorphism after restriction to \(F_n\): the central scalar \(-1\) kills both finite inflation and transgression. At the unique study prime, the full division group is inertia by Lubin–Tate. The same scalar kills local inflation, and an equivariant unramified homomorphism over \(F_n\) vanishes on that prime's Frobenius because its ideal class is fixed by the full division group. This proves both directions of the strict-zero condition. At every old prime the inertia on \(\eta_*\) is the same nontrivial prime-to-\(p\) scalar character as on the original \(\psi\). The principal character is unramified there, so this is literal equality on inertia. The local cohomology vanishes: if wild inertia acts nontrivially, its invariants vanish and its positive \(p\)-cohomology vanishes; otherwise the tame inertia is procyclic and contains a scalar with unit difference from one. At all good primes outside \(S\), unramified descent is unchanged. Hence strict classes at level \(n\) are
\[
 \operatorname{Hom}_{O/p^n}\bigl(
       (O\otimes\mathrm{Cl}(F_n))\otimes_{O[\operatorname{Gal}(F_n/K)],\,\eta}
                    O/p^n,\ O/p^n\bigr).
\]
There is no coefficient-ring semisimplification at wild level. R333's exact norm coinvariants identify the module in parentheses with \(C_\eta/p^n\). Global and study \(H^0\) vanish, so the finite strict groups inject into the discrete one and exhaust it; at old places the local groups are zero. Dualizing with the unramified trace identifies the strict dual with \(C_\eta\). Equivalently Poitou–Tate identifies it with the localization kernel on \(H^2(G_{K,S},O(\chi_{\rm cyc}\eta^{-1}))\), which is the full group because every local \(H^2\) at \(S\) vanishes by local Tate duality. These arguments also apply to finite extensions of the coefficient DVR with the trace-dual lattice, and over the coefficient field without a choice of lattice.

The coefficient automorphism \(\sigma\) identifies the strict groups for \(\phi\) and \(\eta_*\) semilinearly. Its application here does not change places. R282 §1 gives a \(k\)-semilinear injection of the original usual residual group over \(K\), of \(k\)-dimension \(s\) by CM descent, into \(S_\phi[p]\). Its strictly local-zero part has dimension \(b\): residual Frobenius intertwines the actual residual representations and Kummer line, and global and study \(H^0\) vanish. The residual strict group is the level-one class group specialization just proved, and is contained in the usual residual group. Thus \(S_\phi/S_{\rm str}(\phi)\) contains a subgroup of length \(s-b\). This proves (1). Nakayama gives exactly \(b\) nonzero exponents, since \(\eta_*\equiv\psi\bmod p\).

## Angular cost for the two-variable minors

Set \(J_i=\operatorname{Fitt}_{\Lambda,i}(C)\), \(G_i(t)=\min_{f\in J_i,\nu}\{v_p([Z^\nu]f)+t|\nu|\}\), and \(\lambda_i(M)=v_p\operatorname{Fitt}_{O,i}(M)\) for a finite module \(M\). The angular coordinates all belong to \(pO\). Exact Fitting base change gives, for \(0\le i\le b\), \(b>0\),
\[
    G_i(1)\le\lambda_i(C_{\eta_*})
       =\sum_{j>i}a_j
       \le\left\lfloor\frac{b-i}{b}(w-s+b)\right\rfloor .       \tag{2}
\]
The final inequality compares the mean of the smallest \(b-i\) exponents to the overall mean. If \(i\ge b\) or \(b=0\) the relevant ideal is the unit ideal. Any active total degree at any \(t\ge1\) is at most \(G_i(1)\): this is immediate at \(1\) by integrality, and the active degrees only decrease with \(t\). In particular R338's residual hyperplane count for \(J_1\) costs at most \(G_1(1)+1\) hyperplanes, plus its one prescribed primitive test. Each has density \(p^{-2}\) on the residual \(k\)-space. R338's independence and preservation in the totally ramified towers apply to the same conditioning on splitting. Thus, for one auxiliary prime shared by the two curves, the conditional proportion giving their complete Newton profiles for all \(t\ge1\) and their prescribed primitive tests is
\[
        \ge 1-\frac{G_{137,1}(1)+G_{219,1}(1)+4}{p^2}.
\]
These are active Gauss degrees; \(\max a_j\) and the index in a possibly exceptional specialized direction have distinct meanings.

There are positive crystalline specializations of the *same whole module* with the exact angular elementary exponents. For example on the integral critical cone
\[
 \eta_{A,B}=\omega\langle\psi\rangle^{\,1+QA+pB}
                         \langle\bar\psi\rangle^{-B}
\]
take any sufficiently large positive integers \(A,B\) with \(1+QA+pB>B+2\). These characters equal \(\psi^{1+QA+pB}\bar\psi^{-B}\). The angular point has \(A=1/(p+1), B=-1\). If both parameters are congruent to these values modulo \(p^{a_1}\), the characters are congruent modulo \(p^{a_1+1}\). Hence the integral modules agree at depth \(a_1+1\) by exact base change. For the angular module this reduction is already killed by \(p^{a_1}\), forcing \(p^{a_1}C_{\eta_{A,B}}=0\) by Nakayama. Their entire elementary-divisor lists therefore agree. When \(b=0\) the statement follows directly by Nakayama. These arithmetic points are separated from the original center by their angular coordinate. 

## One unit of the bound for each wild anticyclotomic rank

The angular point and the Tate point lie on one *actual* anticyclotomic line. Indeed \(\eta_*/\psi=\langle\bar\psi/\psi\rangle\) has image the full norm-one principal units. Under logarithm this follows from \((\sigma-1)pO=pO^{-}\) for odd \(p\). Its kernel in \(\Gamma\) is the rational principal subgroup. Let \(\Gamma^-\) be that quotient and choose its topological generator. Use \(X\) in \(O[[\Gamma^-]]=O[[X]]\) centered at \(\psi\); \(\eta_*\) is \(X=a\) with \(v_p(a)=1\). Specialize \(C\) along this line to \(M\). Since \(M/(X-a)M\) is finite, \(M\) is torsion over \(O[[X]]\). For \(h\ge1\) let \(\nu_h\) be a primitive character of conductor level \(h\) on \(\Gamma^-\), meaning exact order \(p^h\), and put \(\nu_0=1\). Let \(r_h\) be the rank of \(C_{\psi\nu_h}\) over \(O[\mu_{p^h}]\). These are the full strict dual ranks, equivalently the dimensions of the compact \(H^2\) after tensoring with the corresponding coefficient field. For \(h=0\), R325 and R333 give \(r_0=1+\operatorname{corank}_{\mathbf Z_p}\mathrm{Sha}(A/\mathbf Q)[p^\infty]\).

Put \(P_0=X\) and \(P_h=\Phi_{p^h}(1+X)\) for \(h\ge1\). Each \(P_h\) is irreducible over \(O\) by Eisenstein, so one \(r_h\) covers all primitive characters of that exact order. Localizing the torsion module \(M\) at the height-one prime \((P_h)\) gives a finite torsion module over a DVR, with precisely \(r_h\) nonzero cyclic factors. Hence every member of \(\operatorname{Fitt}_i(M)\) is divisible by \(P_h^{(r_h-i)_+}\). Distinct \(P_h\)'s are nonassociate primes, so their products have the same divisibility. For every \(h\), \(v_p P_h(a)=1\): for \(h\ge1\) use the quotient of \((1+a)^{p^h}-1\) by \((1+a)^{p^{h-1}}-1\), whose valuations differ by one, and for \(h=0\) use \(v_p(a)=1\). Evaluating at \(a\) now gives
\[
       \sum_{h\ge0}(r_h-i)_+
             \ \le\lambda_i(C_{\eta_*})
             \ \le\left\lfloor\frac{b-i}{b}(w-s+b)\right\rfloor .         \tag{3}
\]
For \(i=0\) use (1) including the case \(b=0\); for \(i\ge b\) the sum is zero. One may retain the full lengths of the localized DVR modules after discarding the largest \(i\) elementary exponents in place of the summands on the left. The estimate counts each primitive orbit once. The dimension over the base coefficient field at a whole finite extension would count that orbit with multiplicity \(\varphi(p^h)\).

## Prime supply and remaining size

R282 (6) expresses \(V_u\) using the old- and study-depleted Hecke value \(L_{fp}(\overline{\psi\theta^u},1)\), with the original dyadic type and the full multiplier \(-fp(c^2-c)\rho(f)^u/\Omega\). Here the study character is ramified. The faithful exponents over \(K\) are \({\cal U}=\{1\le u<N:(u,N)=1,\ u\equiv1\bmod4\}\), of size \(\varphi(N)/2\). By R282 (11), for any fixed \(\epsilon>0\), outside \(O_\epsilon(X^\epsilon)\) inert primes up to \(X\), \(V_1\ne0\) for both curves. In (7),(12),(13) keep its actual valuation \(1/N+w\) before applying the lower bounds \(v_p(V_u)\ge u/N\) to the remaining factors, all at the same study place. This gives
\[
 w+\sum_{{\cal U}}u/N\ \le |{\cal U}|\bigl(1+O_d(\log\log p/\log p)\bigr),
 \qquad
 w\le\bigl(\tfrac14+O_d(\log\log p/\log p)\bigr)\varphi(p+1)
                              +O(2^{\omega_{\rm ar}(p+1)}),
\]
where \(\omega_{\rm ar}\) counts the distinct prime divisors. The same argument at the end of R282 supplies infinitely many common inert primes with \(\max_d w_d\ll p/\log\log p\). Only the single orbit coordinate \(u=1\) supplies the extra angular \(w\). In particular (2) gives conditional proportion \(1-O(1/p)\) on the indicated almost-all set and \(1-O(1/(p\log\log p))\) along the common subsequence. Equation (3) bounds the original rank jointly with rank jumps in its actual wild tower. The right side still grows with \(p\). Neither the angular estimate nor finiteness of the nearby crystalline groups proves an infinite set with original corank zero or vanishing original \(\mathrm{Sha}[p]\).
