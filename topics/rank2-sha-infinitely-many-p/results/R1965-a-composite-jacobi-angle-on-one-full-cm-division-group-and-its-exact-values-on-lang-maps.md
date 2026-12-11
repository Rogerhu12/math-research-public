# R1965 — A composite Jacobi angle on one full CM division group and its exact values on Lang maps

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-composite-jacobi-angle-on-one-full-cm-division-group-and-its-exact-values-on-lang-maps.md)。以下保留全部证明正文。

# A composite Jacobi angle on one full CM division group and its exact values on Lang maps

Write \(K=\mathbf Q(\omega)\), \(\omega^2+\omega+1=0\). Let \(p>3\), \(\zeta=\zeta_p\), \(L=K(\zeta)\), and set
\[
 u=-p\omega,\qquad \gamma=\Phi_p(u),\qquad \beta=\zeta-u.
\]
There is an order-\(p\) character of the whole finite ring of units
\[
       \kappa(a)=\left(\frac{a}{(\beta)}\right)_p:
       (\mathcal O_K/\gamma)^\times\longrightarrow\mu_p .              \tag{1}
\]
At each prime ideal in the denominator the power residue symbol uses the indicated global \(\zeta\), with the exponent of that prime retained. Write \(\kappa(a)=\zeta^{\lambda(a)}\). For any fixed product of powers of \(X\) and monic cyclotomic polynomials \(f\in\mathbf Z[X]\), put
\[
 x=-\omega^2,\quad h=\operatorname{ord}_{x} f,\quad f_0(X)=f(X)/(X-x)^h .
\]
Then for every sufficiently large \(p\),
\[
 \lambda(f(p))=
 -\frac h2-\operatorname{Tr}_{K/\mathbf Q}
              \left(\omega x\,\frac{f_0'(x)}{f_0(x)}\right)
                                  \quad\text{in }\mathbf F_p.           \tag{2}
\]
It suffices that \(p>3\) does not divide the orders of the roots of unity used by \(f\) or the denominators in the formula. In particular, uniformly for **every** \(r\ge1\) coprime to \(p\), the exponents of \(p^r-1\) are
\[
\begin{array}{c|rrrrrr}
 r\bmod6&0&1&2&3&4&5\\ \hline
 \lambda(p^r-1)&(r-2)/2&-r&0&r/2&r&2r .
\end{array}                                                           \tag{3}
\]

## The full conductor and its Frobenius direction

The rings \(\mathcal O_K\) and \(\mathbf Z[\zeta]\) have coprime discriminants. Hence \(\mathcal O_L=\mathcal O_K[\zeta]\), and reduction at \((\beta)\) gives precisely \(\mathcal O_K/(\gamma)\) with \(\zeta\mapsto u\). Write \(n=N_{K/\mathbf Q}\gamma=\Phi_{3p}(-p)\); the equality follows by multiplying \(\Phi_p(X\omega)\) and \(\Phi_p(X\omega^2)\). The ideals \(\gamma\) and \(\bar\gamma\) are coprime: a common prime would give \((u/\bar u)^p=1\), hence lie over \(3\), and evaluating modulo the prime over \(3\) excludes it (at \(X=-p\) the value of \(\Phi_p\) at \(1\) or \(-1\) is nonzero). The prime \(p\) is also absent. Each prime divisor of \(n\) therefore splits in \(K\) and has only one orientation in \(\gamma\). Equivalently, because it is prime to \(3p\), the order of \(-p\) modulo the prime is \(3p\). Each residue field at \((\beta)\) has prime order \(\ell\) and \(u\bmod\ell\) has exact order \(p\). This includes the case of repeated factors in \(\gamma\).

Writing \(n=\prod\ell^{e_\ell}\), one obtains
\[
 \lambda(u)=\sum_{\ell\mid n} e_\ell\,\frac{\ell-1}{p}
     \equiv \frac{n-1}{p}\equiv1\bmod p .
\]
The last congruence follows from
\(\Phi_{3p}(-p)=\Phi_3((-p)^p)/\Phi_3(-p)\equiv1+p\bmod p^2\).
Thus (1) is onto and \(\lambda(p)=1\), since the sixth roots of unity have trivial image. On the CM curve \(y^2=x^3+225\), at an inert study prime the quadratic Frobenius is precisely \([-p]\). The rotation by \(\omega\) gives \([u]\), which has order \(p\) on the full \(\gamma\)-kernel. The cubic power of this operator is the sixth-power absolute Frobenius. At split study primes write the arithmetic CM Frobenius endomorphisms at the two places of \(K\) as \(\pi_p,\bar\pi_p\), using the same fixed CM action and the same ideal \((\gamma)\) at both places. Their product is \(p\). The two actions on the angular quotient are translations by \(\lambda(\pi_p)\) and \(\lambda(\bar\pi_p)\); hence their sum is \(1\). At least one therefore acts with order \(p\) on this same quotient. The conclusion survives any fixed old base change of residue degree prime to \(p\) at that place, since its Frobenius translation is multiplied by the residue degree. This statement concerns the degree-\(p\) quotient. The orbit of an individual point of the full kernel can be longer. An alternative choice of a local generator by a sixth root of unity gives the same translation.

## The local symbol, including the uniformizer

The residue of \(f(p)\) at \(\beta\) is \(a=f(x\zeta)\). First suppose \(h=0\). This \(a\) is a global unit: a nonconstant factor at a fixed root of unity \(\xi\) contributes a root of unity times \(1-x\zeta/\xi\). Its order is divisible by \(p\) and by a nontrivial integer prime to \(p\), so the latter difference is a cyclotomic unit. This argument may be made in a compositum containing the roots of \(f\) and then gives the unit already in \(L\). Monomial factors are units as well. Use the Hilbert symbol \((a,b)_v=\mathrm{Art}_v(a)(b^{1/p})/b^{1/p}\), arithmetic Frobenius for a uniformizer at unramified extensions. Hilbert reciprocity and the tame formula at \(\beta\) now give
\[
          (a/(\beta))_p=\prod_{v\mid p}(a,\beta)_v.
\]
The product of \((a,\zeta)_v\) at those places is one: cyclotomic local reciprocity is through the rational local norm, and the product of the local norms to \(\mathbf Q_p\) is the global norm \(N_{L/\mathbf Q}(a)=1\). The latter norm is positive since \(L\) is totally imaginary.

For completeness, at any \(v\mid p\) write \(\pi=\zeta-1\), \(F\) for its residue field, and normalize \(v(\pi)=1\). In \(\mu_p\) the top-unit calculation is
\[
         (1+A\pi,1+Bp)_v=\zeta^{-\operatorname{Tr}_{F/\mathbf F_p}(\bar A\bar B)}.
                                                                    \tag{4}
\]
Indeed in additive notation for norm residue symbols, the two Steinberg relations for \(1+z(1+w)\) and \(1+z\) give
\[
 \{1+z,1+w\}=-\{1+zw/(1+z),-z(1+w)\}.
\]
Terms whose first entry is \(1\bmod\pi^{p+1}\) are trivial by the convergent logarithm and exponential for \(p\)-th roots at this depth. With \(z=A\pi,w=Bp\), the remaining first entry reduces to \(1+ABp\pi\) modulo this depth. Its \(p\)-th root has form \(1+\pi s\) in an unramified extension, with residual equation \(s-s^p=\bar A\bar B\); this follows by dividing the binomial equation by \(p\pi\), using \(\pi^{p-1}/p\equiv-1\) and applying Hensel's lemma. The ratio of arithmetic Frobenius on this root has exponent \(-\operatorname{Tr}_{F/\mathbf F_p}(\bar A\bar B)\). Bilinearity, skew symmetry and the fact that units act trivially on this unramified root give (4) (if \(\bar A=0\) the symbol is already trivial). The same Steinberg identity shows that a unit \(1\bmod\pi^2\) pairs trivially with every unit \(1\bmod p\).

Since \(\beta/\zeta=1+p\omega/\zeta\) and \(f(x)\) is a \(p\)-unit in the unramified field \(K_v\), the latter constant is a Teichmüller unit times \(1\bmod p\); both parts pair trivially with \(\beta/\zeta\). The term of \(a/f(x)\) of degree one in \(\pi\) is \(xf'(x)/f(x)\). Apply (4) and sum over the places \(v\mid p\). At an inert prime there is one trace of residue degree two, at a split prime there are two traces of degree one. This proves (2) for \(h=0\).

To treat \(h>0\) one must evaluate \((\pi/(\beta))_p\). This is defined since \(\beta\) is prime to \(p\). For \(1\le j<p\), the global unit \((\zeta^j-1)/(\zeta-1)\) has degree-one coefficient relative to its value \(j\) equal to \((j-1)/2\). The same argument gives its \((\beta)\)-symbol exponent \((j-1)/2\), because \(\operatorname{Tr}_{K/\mathbf Q}\omega=-1\). The product of the \(p-1\) numerators \(\zeta^j-1\) is \(p\). Consequently
\[
 1=(p-1)\log_\zeta(\pi/(\beta))_p+(p-1)(p-2)/4\bmod p,
 \qquad \log_\zeta(\pi/(\beta))_p=-1/2.
\]
In \(a=f(x\zeta)\) the factors with root equal to \(x\) contribute \(x^h\pi^h\). The remaining factor \(f_0(x\zeta)\) is a global unit by the preceding argument. This proves (2) including its \(h\)-term. Substitution of \(X^r-1\) gives (3). For \(6\mid r\), one has \(h=1\) and the normalized coefficient of \(f_0(x\zeta)\) is \((r-1)/2\); the uniformizer contributes the separate \(-1/2\). At \(r\not\equiv0\bmod6\) the coefficient is \(r x^r/(x^r-1)\), giving the other five entries.

## The same character on fixed rational factors

For any \(a\in\mathbf Q^\times\) supported on the prime divisors of \(p^2-1\),
\[
            \lambda(a)=-q_p(a),\qquad q_p(a)=(a^{p-1}-1)/p\bmod p.    \tag{4a}
\]
In particular this holds for \(a=2,3\) at every \(p>3\), with no splitting restriction at the study prime. It suffices to prove (4a) for a prime \(a\) at which \(p\equiv t\bmod a\), \(t=1\) or \(-1\). The element \(\beta_0=\zeta+t\omega\) is a global cyclotomic unit and has the same residue as \(\beta\) at every place above \(a\). Therefore \((a,\beta/\beta_0)\) is trivial at all these places, by the tame formula. The only other local symbols occur at \(\beta\) and at \(p\), and Hilbert reciprocity gives \(\kappa(a)=\prod_{v\mid p}(a,\beta/\beta_0)_v\). Since \(a\) is rational, the norm compatibility for local symbols makes this a single symbol over \(\mathbf Q_p(\zeta)\) with second argument
\[
 \frac{\zeta^2-p\zeta+p^2}{\zeta^2-t\zeta+1}
              \equiv (2-t)^{-1}\zeta\pmod{(\zeta-1)^2}.
\]
The constant is a rational \(p\)-unit and its Teichmüller and \(1\bmod p\) parts pair trivially with \(a\); higher terms pair trivially by the Steinberg calculation above. In the remaining symbol \((a,\zeta)\), the cyclotomic action on \(\zeta_{p^2}\) is by the inverse of the norm \(a^{p-1}\), since the chosen unramified uniformizer acts by arithmetic Frobenius. This gives (4a) with the indicated sign. Thus the true scalar \([2]\) acts nontrivially on this specific degree-\(p\) ray quotient at every non-Wieferich prime to base two. The nontriviality of a translation on this ray group alone does not determine the order of its marked theta element.

## Chords and partial sums in the same primitive orbit

For \(P\) a primitive point of \(E[\gamma]\) put \(P_i=[u]^iP\) with indices modulo \(p\), and use \(P\) as zero of the angular labeling. For \(s\ne t\),
\[
 \lambda(P_s-P_t)=\frac{s+t}{2}-1 .
\]
The difference multiplier has residue \(\zeta^t(\zeta^{s-t}-1)\) at \(\beta\). Its only possible prime divisor as an algebraic integer in \(L\) lies over \(p\), so \(P_s-P_t\) remains primitive even at every repeated factor of \(\gamma\). The uniformizer and unit computations give the displayed value. Likewise, for \(h\ne0\bmod p\) and \(1\le d<p\),
\[
 \lambda\!\left(\sum_{j=0}^{d-1}P_{s+jh}\right)
       =s+\frac{h(d-1)}2 .
\]
Here the multiplier reduces to \(\zeta^s(\zeta^{hd}-1)/(\zeta^h-1)\), a unit at every prime of \(\beta\). Changing the initial labeling adds the label of \(P\) to each formula. In characteristic \(p\) inert in \(K\), the subsequence \(P_{3i}\) is an arithmetic Frobenius orbit over \(\mathbf F_{p^6}\); multiplication by three permutes the indices. In particular these formulas label actual differences and sums in a single orbit over that field.

## An old-mark-preserving Lang quotient

Fix now an inert \(p\equiv-1\bmod90\), large enough for good reduction, and fix a generator \(P\) of the cyclic \(\mathcal O_K/(\gamma)\)-module \(E[\gamma]\). Put \(b=p^2+p+1\). Then \(b\equiv1\bmod90\), \(b\equiv1\bmod p\), \((b,\gamma)=1\), and (3) at \(r=3,1\) gives
\[
                  \lambda(b)=5/2\quad\bmod p.                       \tag{5}
\]
For the coprimality, any common prime would make \(p^3=1\) while \(-p\) has order \(3p\), impossible for \(p>3\). The full kernel \(E[b]\) is defined pointwise over \(\mathbf F_{p^{12}}\) after reduction, since \((-p)^6\equiv1\bmod b\).

Let \(G(Z)=\sum_{A\in\mathcal A}E_1^*(A+Z)\) be the complete sum of the original 648 markings at denominator \(90\), with their original orientation. The equality below can first be read on complex torsion with the fixed CM differential, and then in the algebraic marking. Write
\[
 \Theta_\gamma(H)=
       \sum_{s\in(\mathcal O_K/\gamma)^\times}H([s]P)X^{\lambda(s)},
               \qquad X^p=1 .
\]
For sufficiently large \(p\), \(\gamma\) is prime to \(90\). With a primitive old point \(A_*\), one may take \(A_*+P\) as the generator at the full conductor. Each unit-quotient ray label modulo \(90\gamma\) has exactly one lift whose old \(90\)-component belongs to \(\Delta=\ker\eta\): on \(\mu_6\) the finite old character is an isomorphism. The Chinese remainder theorem then leaves the other component free over \((\mathcal O_K/\gamma)^\times\). Thus the displayed sum is the original 648-element old marking times the full new primitive orbit. The period and conductor scalars in the algebraic tuple are units at the study places after the original Néron normalization, just as in the marked-orbit comparison. The same labeling applies to \(\gamma\mathfrak d\) below. Every prime in \(b\) is split: it is prime to \(3\), and the order of \(p\) at such a prime is \(3\). A fixed original smoothing using a division endomorphism prime to the moduli commutes with the equality. The degree-one Eisenstein distribution for the full \(b\)-kernel is \(\sum_{T\in E[b]} E_1^*(Z+T)=b E_1^*([b]Z)\). It also follows by comparing principal parts and antiholomorphic derivatives on the elliptic curve; the constant is zero by oddness. Here \([b]A=A\) for every one of the old markings. Thus the exact group-ring identity in characteristic zero is
\[
 \Theta_\gamma\!\left(\sum_{0\ne T\in E[b]}G(\,\cdot+T)\right)
                 =\bigl(bX^{-5/2}-1\bigr)\Theta_\gamma(G).           \tag{6}
\]
All exponents in (6) are residues modulo \(p\). The sign comes from reindexing \(s\) by \(bs\).

On the left, partition the summation by the exact \(\mathcal O_K\)-annihilator \(\mathfrak d\) of \(T\), over the nonunit ideal divisors of \(b\mathcal O_K\). For each such divisor, the map \(([s]P,T)\mapsto[s]P+T\) is a bijection onto all points of exact annihilator \((\gamma)\mathfrak d\) by the Chinese remainder theorem. The character at these points uses their \(\gamma\)-component, exactly as in the displayed sum. This accounts for both axes, one-sided strata, and powers of every prime occurring in \(b\); the source retains all original \(A\). If ray classes are taken modulo the six global units, the unit orbit is to be grouped with its actual old translates. Equation (6) is in the full torsion labeling before this grouping. No substitution of an unweighted norm for a primitive marked orbit is needed.

In reduction modulo \(p\), the factor in (6) is \(X^{-5/2}-1\), of exact augmentation order one in \(\mathbf F_p[X]/(X^p-1)\) for \(p>5\). If \(\Theta_\gamma(G)\) has known augmentation order \(j<p-1\), the left side has order \(j+1\); orders at the zero end of this truncated ring are interpreted separately. Equation (6) determines the multiplier and its first coefficient. It leaves the original leading coefficient of \(\Theta_\gamma(G)\) to be determined.

The direct check in [the residue-field script](../scripts/check_jacobi_lang.py) factors the entire conductor norm and reads each local symbol from its definition. At \(p=5,7\) it verifies the uniformizer and all six classes in (3) for \(1\le r\le12p\) prime to \(p\), as well as every chord and every indicated arithmetic-progression interval in the primitive orbit. In these two cases the tested values on \(p-1,p+1\) also determine the values on 2 and 3 multiplicatively: \(4=2^2,6=2\cdot3\) give \((\lambda(2),\lambda(3))=(2,4)\) at 5, and \(6=2\cdot3,8=2^3\) give \((5,1)\) at 7. They agree with (4a). These finite sign and orientation checks are independent of the proof above.