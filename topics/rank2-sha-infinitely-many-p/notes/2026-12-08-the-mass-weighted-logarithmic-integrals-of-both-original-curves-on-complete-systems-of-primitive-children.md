# The mass-weighted logarithmic integrals of both original curves on complete systems of primitive children

On \(E:y^2=x^3+1\) take the two physical sections
\[
 s_A=-27s_{225}(2z)/64,\qquad s_B=h_{-200}(\delta z),\qquad
 d=360,\quad s_A=\mathcal U s_B .
\]
Use the [complete division formulas](2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md) and the [common ordinary Fourier normalization](2026-12-08-both-rank-two-measures-at-the-same-primitive-label-and-the-exact-norm-of-their-elliptic-unit.md). This calculation uses the original two rows \(A,B\) and their two integrals of \(\log_p x\). The parent has positive division level throughout.

Take a sufficiently large split prime \(p=\pi V\) of that ordinary split ray, with \(\pi\) nonunit in the physical completion. We further impose \(\pi,V\equiv1\) modulo twice the fixed old torsion exponent and modulo \(2d\), by a fixed ray condition of positive density. Enlarge the unramified coefficient field to contain the fixed algebraic data. Denote by \(b^i_{h,c}\) the actual mass of \(c+p^h\mathbf Z_p\) in \(\mu_i\), \(h\ge1,\ p\nmid c\). Both masses are units in the physical completion, since their complete divisors are supported at prime-to-\(p\) torsion, disjoint in reduction from the primitive étale mark and the common half-period rigidification is a unit there. Put
\[
 t^i_{h,c}=(b^i_{h,c})^{-1}\int_{c+p^h\mathbf Z_p} x\,d\mu_i,\qquad
 L_i(h,c)=(b^i_{h,c})^{-1}\int_{c+p^h\mathbf Z_p}\log_p x\,d\mu_i .
\]
Thus \(t^i_{h,c}\equiv c\bmod p^h\). If \(P=Q_{h,c}\) is the ordinary opposite-division label, the original derivative identity is
\[
 t^i_{h,c}=\eta_h B^i_{h,P},\qquad
 B^A_{h,P}-B^B_{h,P}=-\frac{p^h}{d}f(P),\qquad f=D\log\mathcal U,
                                                               \tag{1}
\]
where \(D=d/dz\) and \(\eta_h\) is independent of \(i,c\) and a unit. For clarity the full cell germ is \(V^{-h}(T_P^d s_i)((\pi/V)^hz(T))\); its logarithmic derivative at \(T=0\) is \(\Omega_* d(\pi/V)^h A_i(P)\), for \(A_i=d^{-1}D\log s_i-\bar P/A_\Lambda\). Since \(B^i=-p^h A_i\), the common factor is exactly \(\eta_h=-d\Omega_*V^{-2h}\), a unit by the chosen ordinary formal-group frame. The \(p\)-adic logarithm uses its branch zero on roots of unity.

## The true mass in a child is an algebraic isogeny ratio

Fix \(k\ge0\), \(a=\pi^k,\ \bar a=V^k,\ N=p^k\), and define the rational functions
\[
 q_a(L)=\frac{s_B(aL)}{s_B(\bar a L)},\qquad
 K_k=\operatorname{Tr}_{[\bar a]}\!\left(q_a\,[a]^* f\right).       \tag{2}
\]
The first ratio uses matching reduced theta coordinates. Both pullbacks have the same degree and multiplier, so their ratio is elliptic. Its divisor is \(([a]^*-[\bar a]^*){\rm div}(s_B)\), defined over \(K\). At \(O\) its value is the ratio of the leading terms, \((a/\bar a)^6\). Thus it is rational over \(K\), including the scalar. The trace in (2) is the additive trace of rational functions of the indicated finite isogeny.

For each \(L\) with \([\bar a]L=P\), \(Q'=[a]L\) gives a distinct true descendant. All \(N\) points are obtained, with \([\bar a]Q'=[a]P\). The exact individual weight is
\[
           \frac{b^B_{h+k,c'}}{b^B_{h,c}}=V^{-k}q_a(L).              \tag{3}
\]
Here is a check of the phase at a nonzero parent. Write \(b=\pi^h,\ \bar b=V^h\). Take a lift \(\widetilde P=bB/\bar b,\ B\in\Lambda\), one of the allowed lifts in the coprime-power rigidification of the same-label comparison. Use \(\widetilde L=(\widetilde P+b\lambda)/\bar a\), with \(\lambda\) running over \(\Lambda/\bar a\Lambda\); \(b\) is invertible modulo \(\bar a\). Then \(a\widetilde L=ab(B+\bar b\lambda)/(\bar a\bar b)\) is an allowed lift of the actual child. In the two reduced values at \(a\widetilde L,\bar a\widetilde L\) the Gaussian norms cancel since \(N(a)=N(\bar a)\). Replacing \(\bar a\widetilde L=\widetilde P+b\lambda\) by \(\widetilde P\) changes its phase by
\[
       \exp\{d(b\bar\lambda B-\bar b\lambda\bar B)/(2A_\Lambda)\}=1.
\]
Indeed the alternating form on two periods is integral in the normalization \(1/(2\pi i A_\Lambda)\) and \(d\) is even; the semicharacter is trivial. The Fourier identity for the two reduced values, with factors \(V^{h+k}\) and \(V^h\), now gives (3). The calculation uses complex representatives only to fix a root of unity. All values in (3) are the algebraic values in their original physical embedding. It follows that
\[
 \sum_{c'\equiv c\bmod p^h}\frac{b^B_{h+k,c'}}{b^B_{h,c}}f(Q_{h+k,c'})
                    = V^{-k}K_k(P).                                 \tag{4}
\]
The residues on the left are taken modulo \(p^{h+k}\). The weights in (4) are the full original masses, including their old factors.

## Nonvanishing of this trace after physical reduction

The polar degree of \(K_k\) over \(K\) is at most \((360+408)p^k\): \(q_a\) has polar degree at most \(360p^k\), while \(f\) has at most 408 simple poles from the balanced division function. Under a finite map the polar divisor of the additive trace is bounded by pushforward of the pole divisor. Locally this last assertion follows by multiplying with a power of a uniformizer of the target which clears all source poles, or from the valuation bound on the conjugate terms. No bound on the order of a theta derivative is used in this degree estimate.

In fact \(K_k\) is integral at the generic point of the good special fiber and its reduction is nonzero, for every \(k\). To see the normalization of \(q_a\), fix a point \(T_*\) of exact annihilator 10. The complete divisors show that \(\mathcal U\) has a simple zero there and \(s_B(T_*)\ne0\). On the chosen ray \([a]T_*=[\bar a]T_*=T_*\). The scalar \(q_a(T_*)\) is a unit: its numerator and denominator can be compared using the reduced metric on the two equal-norm arguments; their lifts differ from the same torsion lift by periods, with phases roots of unity of fixed old order. This also follows by taking large powers in the algebraic rigidification. Neither horizontal divisor of \(q_a\) meets this section in reduction because \(s_B\) is nonzero there in the fixed good model. Thus the vertical multiplicity of \(q_a\) is zero. Likewise \(f\) is integral generically with a simple pole of nonzero residue in \(f\,dz\) at \(T_*\); at good primes this follows from the disjoint old points in the divisor and the multiplicity one.

On this ordinary special fiber \([a]\) is radicial of degree \(p^k\), and \([\bar a]\) is étale of degree \(p^k\). The latter isogeny gives a separable trace on the special fiber, even though its degree is a multiple of \(p\) when \(k>0\). The trace commutes with reduction where the displayed input is regular, by finite locally free base change. At the special point \(T_*\) in the target, the source point \(L=T_*\) is the unique branch where \([a]L\) belongs to \({\rm div}\mathcal U\). Indeed all other branches add a nonzero point of the étale \(V^k\)-kernel and \([a]\) permutes that kernel. Their images under \([a]\) have a nonzero \(p\)-primary component, disjoint from all the old supports. Also \(q_a\) is regular on every such branch because \([\bar a]L=T_*\), and is a unit on the distinguished branch. Thus \(\bar q_a[a]^*\bar f\) has a pole of order \(p^k\) on precisely that branch. The étale trace preserves it. In particular \(\bar K_k\ne0\); both at \(k=0\) and at every higher depth the trace has vertical valuation zero. Its polar degree in the special fiber is at most \(768p^k\), by the same argument with the specialized divisors or intersection with a generic horizontal divisor. On primitive parents \(P\), the trace has no pole in reduction since every \([a]L\) in (4) is primitive étale and all fixed poles are old. Consequently at most \(768p^k\) of the primitive level-\(h\) parents can have \(K_k(P)\) a nonunit. For fixed \(p,k\) all sufficiently deep primitive parents give units: the finite zero set of \(\bar K_k\) on the elliptic special fiber contains points of only finitely many possible exact \(V\)-power orders.

## The actual logarithmic test on every child of a parent

For \(m\ge1\) on a primitive cell, Taylor's formula for \(\log_p x\) at \(t^i_{m,c'}\) has identically zero integrated linear term. Bounded integrality and \(b^i_{m,c'}\) a unit therefore give
\[
             L_i(m,c')=\log_p t^i_{m,c'}+O(p^{2m}).                 \tag{5}
\]
The error is uniform in the primitive labels: \(x-t^i_{m,c'}\in p^m\mathcal O\), and \(jm-v_p(j)\ge2m\) for \(j\ge2\), \(p\ge5\). The function \(f\) is integral at every opposite primitive point because its poles are old. Equations (1) and (5) then imply, with \(m=h+k\) and \(c'\equiv c\bmod p^h\),
\[
           L_A(m,c')-L_B(m,c')
            =-\frac{p^m\eta_m}{dc} f(Q_{m,c'})+O(p^{m+h}).           \tag{6}
\]
Indeed \(t^A-t^B=-(p^m\eta_m/d)f(Q_{m,c'})\), and \(1/t^B\equiv1/c\bmod p^h\). The quadratic logarithmic Taylor remainder is \(O(p^{2m})\), including when \(k=0\). Any unit representative of the parent residue \(c\bmod p^h\) can be used in (6).

Weighting (6) by the original integral ratios (3) and taking the complete sum gives
\[
 \sum_{c'\equiv c\bmod p^h}\frac{b^B_{m,c'}}{b^B_{h,c}}
                   \big(L_A(m,c')-L_B(m,c')\big)
       =-\frac{p^m\eta_m}{dcV^k}K_k(Q_{h,c})+O(p^{m+h}).            \tag{7}
\]
Whenever \(\bar K_k(Q_{h,c})\ne0\) the left hand side of (7) has valuation **exactly \(h+k\)**. For every \(k\), this holds on all but at most \(768p^k\) of the \((p-1)p^{h-1}\) primitive parents. No loss in the error comes from summing over the \(p^k\) children. These are original cell integrals of the logarithm itself, weighted by the true conditional masses. In particular the Euler factors and the common zero-mass center have not been replaced by a constant reference central value.

One can also keep the difference between the two systems of weights. Write \(w_i(c')=b^i_{m,c'}/b^i_{h,c}\). The exact tower identity and \(b^A_{m,c'}/b^B_{m,c'}=\mathcal U(Q_{m,c'})\) give
\[
 \begin{split}
 L_A(h,c)-L_B(h,c)
 &=\sum_{c'}w_B(c')\big(L_A(m,c')-L_B(m,c')\big)\\
 &\quad+\sum_{c'}w_B(c')
   \left(\frac{\mathcal U(Q_{m,c'})}{\mathcal U(Q_{h,c})}-1\right)
                    L_A(m,c').                                      \tag{8}
 \end{split}
\]
Every sum is over the same actual children. For \(k\ge1\), the first term has valuation at least \(h+k\), whereas the left side has valuation exactly \(h\) whenever \(\bar f(Q_{h,c})\ne0\), by (6) applied to the parent itself. On each such parent the second term in (8) has valuation exactly \(h\). The two complete logarithmic tests on \(\mathbf Z_p^\times\) sum the parent integrals with *their respective original masses*. Both total masses are zero, so there is no normalized parent at level zero to which (7) or (8) could simply be applied. The formulas do not bound the cancellation in those two final sums, which is still needed for the usual-group criterion at infinitely many primes.


More explicitly, for any fixed \(h\ge1\) and any scalar \(C\) one has the characteristic-zero equality
\[
 \mathcal M_A-C\mathcal M_B
   =\sum_{c\ {\rm primitive}} b^B_{h,c}
      \left[(\mathcal U(P)-C)L_B(h,c)
                   +\mathcal U(P)\{L_A(h,c)-L_B(h,c)\}\right].       \tag{9}
\]
The braces in (9) are exactly the two terms of (8); the first summand in brackets retains the complete varying weight even when \(C=1\). Both \(\sum_c b^B_{h,c}\) and \(\sum_c b^B_{h,c}\mathcal U(P)\) vanish, by the zero centers and the original nonunit Euler factor. Thus any constant added to the logarithmic test cancels from (9) exactly. For \(h=1\) each \(L_B(1,c)\) lies in \(p\mathcal O\) because its unit residue may be lifted by its Teichmüller representative; the braces also lie in \(p\mathcal O\) by (6). The two bracketed terms can therefore contribute at the same first physical digit. Their finite sum in (9) is required even when (7) has its exact nonzero valuation on many parents.


There is a second exact cancellation in a proposed specialization to \(O\). On each complete primitive level both \(b^B_{m,c}\) and the old section \(s_B\) are invariant under simultaneous \(\mu_6\)-rotation of the mark and its physical label. On the other hand \(f(\epsilon P)=\epsilon^{-1}f(P)\), since \(\mathcal U\) is rotation-invariant and \(D\) uses its Néron coordinate. The unprojected sum \(\sum_c b^B_{m,c} f(Q_{m,c})\) over units is consequently exactly zero by orbit summation. The true term in (6) includes \(1/c\); on labels rotation acts by the opposite local embedding of \(\epsilon\), so its inverse supplies the compensating character in the physical residue formula. The zero of the unprojected sum is fully compatible with (7)–(9).

One can normalize a level-zero comparison by adding the same measure of nonzero mass to both rows. Concretely take the fixed same-degree rotation-invariant section \((-y\sigma^3)^{120}\), of value one at \(O\); the original Euler identity gives its nonzero mass \(M_R=1-V^{-1}\) on the units. One can instead use a physical rank-zero reference on the same chart with nonzero center, multiplying its mass by that fixed center. The two augmented measures have equal mass \(M_R\). Their conditional means of \(x\) on the units are zero by \(-1\) symmetry, so the expansion (5) at that mean does not apply. For the principal-unit variable \(y=x^{p-1}\) there is a legitimate expansion near one on each unit. The difference of its normalized first moments on the two augmented measures is exactly
\[
 \frac{\big(1-V^{-1}(\pi/V)^{p-1}\big)\Omega_*^{p-1}}{M_R}
       \left(s_A^{(p-1)}(0)-s_B^{(p-1)}(0)\right).
\]
Thus normalization with nonzero common reference recovers the original unknown high physical jet difference. The nonzero child estimates do not evaluate that difference.
