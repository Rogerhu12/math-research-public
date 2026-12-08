# The absolute primitive central values in the supersingular Newton formula

This supplements [the exact Newton weights](2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md), (4)–(5). Let \(E_C:y^2=x^3+C\) run through \(C=225,5625,-200,25\). Use the fixed common degree-360 sections respectively proportional to \(s_{225}(2z), a_{5625}(2z), h_{-200}(\delta z),G_{25}(2\delta z)\) and write \(u_{C,n}=s_C^{(n)}(0)\) in the fixed Néron Lie variable on \(E_1\). Normalize each reference to have value one at zero. All rescalings of these sections are the fixed algebraic rescalings of the two physical pairs. Fix the same complex embedding, period generator and primitive conductor generator \(f_C\) as in the diagonal normalization
\[
 H_C(n)=6\,n!\left(\frac{2\pi}{\sqrt3}\right)^n
       \frac{(f_C/\Omega_C)^{2n+1}}{N(f_C)^n}
       L_K(\bar\varphi_C^{\,2n+1},n+1).
\]
The choice of the complex conjugate Hecke character here has no effect on the primitive value because conjugating the ideal permutes the whole ideal sum. This concerns the Euler-complete finite \(L\)-function. The \(H_C(n)\) are algebraic in the fixed torsion-field normalization of the diagonal Eisenstein–Kronecker values. [Primitive diagonal normalization](2026-12-08-the-exact-valuation-of-one-rank-two-central-value-in-the-original-first-toric-moment.md), [algebraic two-slot formula on the marked curve](2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md).

For each of the four rows there are constants \(A_C,B_C\in\overline{\mathbf Q}^{\times}\), independent of \(n\), such that
\[
                 H_C(n)=A_C B_C^n\,u_{C,n}^{\,2}
                    \qquad(6\mid n,\ n\ge0).                         \tag{1}
\]
Here the square includes the fixed real structure on the original Hermite lattice sum. To verify that the constant does not vary with the second class modulo twelve, use the original scalar-five Schrödinger row of the given curve. The finite Schwartz vector, its norm, the local dichotomy constants and the torus volume are independent of \(n\) for \(6\mid n\). In particular the three-adic uniformizer factor satisfies \(\chi_3(\delta)^{2n}=1\); all good split Euler factors belong to the primitive \(L\)-value. The real oscillator contribution in the unit-norm Hermite basis gives the finite \(L\)-value as a fixed nonzero constant times \((4\pi)^n F_C^{(n)}(0)^2/n!\), where the lattice sum \(F_C^{(n)}(0)\) is real in the chosen real model. Each \(F_C(a_Cz)\) is a fixed nonzero complex multiple of the specified \(s_C(z)\), for a fixed nonzero complex \(a_C\) determined by the indicated lattice cover. Thus \(F_C^{(n)}(0)\) is a fixed multiple of \(a_C^{-n}u_{C,n}\). The displayed \(n!\) cancels exactly, and all remaining normalization factors in \(H_C(n)\) are fixed constants or \(n\)-th powers of fixed numbers. This proves (1) first with complex nonzero \(A_C,B_C\). [Absolute Hermite norm, Yang Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf), [absolute Hermite lattice-sum formula](2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md), [physical test in every six-divisible weight](2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md).

For clarity, both constants in (1) can be taken algebraic without assigning an algebraic value to a single transcendental period. The \(u_{C,n}\) are algebraic in the fixed sigma and Néron frame; for example the sigma quotients are rational elliptic functions times fixed powers of sigma and their formal expansions have algebraic coefficients. Each \(s_C(z)\) has infinitely many nonzero derivatives: a nonzero polynomial cannot satisfy the positive-degree theta transformation under a nonzero period since the quotient of its two translates would equal a nonconstant exponential. The sixth-root symmetry puts every one of these derivatives in a six-divisible weight. Choose two distinct such weights \(n_0,n_1\), using zero for a reference if desired. The ratio of (1) at the two weights makes \(B_C^{n_1-n_0}\) nonzero algebraic. Hence \(B_C\) is algebraic, and (1) then gives the algebraicity of \(A_C\). This argument is about the complete squares and requires no coherent choice of a square root as \(n\) varies. For the four fixed rows all these constants are units at every place outside a single fixed finite set of rational primes.

Take any sufficiently large inert prime \(p\), \(e=p+1\), and \(k\ge0\). In the gauge of the Newton formula put
\[
 {\mathscr D}_C(k)=\frac{p^k k!\,u_{C,ek}}{(ek)!\,\beta^k},\qquad
              \beta=p[z^e]\log S_Z(z)^{360},\qquad v_p(\beta)=0 .
\]
For every \(k\), including integers giving arbitrarily many base-\(p\) carries, the resulting absolute primitive valuation is
\[
 v_p H_C(ek)
   =2v_p(k!)+2v_p{\binom{ek}k}+2v_p{\mathscr D}_C(k).                 \tag{2}
\]
Indeed \(v_p((pk)!)=k+v_p(k!)\), so the definition of the Mahler transform gives \(v_p u_{C,ek}=v_p{\mathscr D}_C(k)+v_p(k!)+v_p{\binom{ek}k}\). Equation (1) transfers exactly this valuation to the primitive value. On both original references \({\mathscr D}_C(k)\in1+p\mathcal O\) for every \(k\) in the stated normalization. Consequently the absolute reference valuation is precisely the first two terms on the right of (2). At a zero of a physical target the valuation is understood to be infinite. In each actual rank-two row the remaining term still depends on its original \({\mathscr D}_C\); this identifies the entire reference scale, including every factorial carry.
