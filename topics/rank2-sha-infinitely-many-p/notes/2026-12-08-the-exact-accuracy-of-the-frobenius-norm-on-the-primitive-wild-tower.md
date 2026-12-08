# The exact accuracy of the Frobenius norm on the primitive wild tower

Use (1)–(7) of [the pure wild norm](2026-12-08-the-pure-wild-logarithms-and-their-exact-ordinary-isogeny-norm.md), including its given generators, old theta section and physical prime. We determine the error in (6) there. At each fixed sufficiently large study prime, for all sufficiently large \(k\) and **every** primitive label \(v\), the valuation of this error is exactly \(2k+1\). This applies after the complete tame norm. The proof identifies its leading term as a nonzero rational function on the actual characteristic-\(p\) abelian variety of the tame labels. Its nonvanishing controls a norm defect on individual orbits; it does not assess the original derivative's sum against the zero-mass toric row.

Set \(P=[V]L,\ U=[\pi]L,\ w_T=W(L+T)/(dV)\) for \(T\in E[V]\), \(w_*=p^{-1}\sum_Tw_T\). The first coefficient of the norm polynomial gives \(w_*=D\log g_{\pi,s}(P)/(pd)\). At the physical place it is integral at all primitive \(P\). One direct verification, valid on the complement of the old pole locus as a function of the special fiber, uses
\[
       g_{\pi,s}=\frac{s(\pi P)}{s(P)^p}
                   =G_\pi(P)\frac{f([\pi]P)}{f(P)^p}\equiv1\bmod p.
\]
Here \(G_\pi\equiv1\) and \([\pi]\) is the original Frobenius on the rational old function \(f\). Clearing the horizontal poles on the smooth model therefore makes the logarithmic derivative divisible by \(p\). At a primitive \(P\) all the relevant denominators reduce to units.

The centered second trace is the rational function
\[
       C_p(P)=\frac1p\sum_{T\in E[V]}(w_T-w_*)^2.
 \tag{1}
\]
To reduce it integrally, use \(t=[\pi]T,\ h_t=-p a(t)\), with \(h_O=0\), and
\[
       l_t(U)=A(U+t)-A(U)-a(t),\qquad l_O=0 .
\]
For \(t\ne O\) these are good rational functions on the elliptic curve, of at most simple poles after reduction. Indeed for every old CM multiplier \(\gamma\) apply the reduced zeta addition formula to \(\gamma U,\gamma t\), then use \(A(t)-a(t)=d^{-1}D\log(s/\sigma^d)(t)\), a fixed rational function integral at the nonzero étale point \(t\). The usual addition rational function has simple poles at \(O,-[\gamma]t\), which remain distinct when reduced. Pullback by the good étale \(\gamma\)'s preserves this assertion. The multiples of \(t\) do not meet the fixed old torsion in the special fiber.

The identity defining \(W\) gives
\[
      w_T-w_O=\frac{-h_t+p l_t(U)}{V^2}.
\]
The sums of \(h_t\) and of \(h_t^2\) over the complete kernel vanish exactly by their respective \(\mu_6\)-weights \(-1,-2\). Hence (1) is integral on the indicated ordinary open, with reduction given by
\[
       \overline{V^4 C_p(P)}
         =-2\sum_t\bar h_t\,\bar l_t(U)
                       -\Big(\sum_t\bar l_t(U)\Big)^2 .
 \tag{2}
\]
Here the \(t\)'s are the whole original étale kernel on the special fiber. To see why the last term survives, one has the exact distribution
\[
     \sum_t l_t(U)=V A([V]U)-p A(U)
            =\frac1d D\log\frac{s(VU)}{s(U)^p}.
 \tag{3}
\]
For the first equality \(\sum_t a(t)=0\) by oddness. The functions \(\sum_t A(U+t)\) and \(V A([V]U)\) have the same antiholomorphic linear term and the same simple polar divisor with residues, since \(V\) permutes the fixed old kernels. Their difference is elliptic holomorphic and is odd, hence zero. The last identity follows from the logarithmic derivative of the true section.

At \(U=t_0\in E[V]-\{O\}\), the quotient in (3) has a zero of order six, because \(s\) has that multiplicity at \(O\), \([V]\) is étale, and the section is nonzero at \(t_0\). The reductions of the horizontal divisors retain these properties. Thus (3) has a simple pole of nonzero residue \(6/d\) there. The first term in (2) has only simple poles in \(U\), while the square of (3) has an actual double pole. In particular \(\bar C_p\) is a nonconstant rational function on the base curve. Pullback by the purely inseparable \([\pi]\) in the \(U\) argument multiplies both pole orders by \(p\), preserving the distinction. Its pole lies over \(P=O\), since \(Vt_0=O\) and \([\pi]\) is bijective on geometric points in the special fiber.

For every primitive \(P\) of depth \(k\), write
\[
       {\cal E}_k(P)=\log_\pi \Xi_p(P,A(P))
                 -p\log_\pi\left(\frac{\phi B_{k,P}}{V B_{k,P}}\right).
\]
The second logarithm has argument \(1+w_*/A(P)\) by the exact first-coefficient formula. Expand each logarithm around 1. The linear parts cancel. For \(k\ge2\) all the terms of degree \(j\ge3\) have valuation at least \(jk-v_p(j)\ge2k+2\), since both the individual \(w_T\)'s and their mean are integral. Using \(A(P)=-B_{k,P}/p^k\), one obtains the entire next digit
\[
          \overline{p^{-2k-1}{\cal E}_k(P)}
                     =-\frac{\bar C_p(P)}{2\bar B_{k,P}^{\,2}}.
 \tag{4}
\]
Summing (4) over the original tame orbit and recalling \(B_{k,[\lambda]P}/B_{k,P}\equiv\lambda\bmod p\) gives
\[
 \overline{\frac{\log_\pi{\rm Nm}_{M_{k+1}/M_k}\Delta_{k+1,v'}
                  -p\phi\log_\pi\Delta_{k,v}-pe\log_\pi V}{p^{2k+1}}}
   =-\frac{1}{2\bar B_{k,P}^{\,2}}\sum_{\lambda\in\mu_e}
                    \bar\lambda^{-2}\bar C_p([\lambda]P).
 \tag{5}
\]
The scalar \(\lambda\) is a Teichmüller **label** in the physical residue. In particular for \(u\in\mu_6(K)\) acting on the étale curve it is the scalar of \(u\) in the opposite embedding, namely the physical reduction of \(u^{-1}\). Since \(W(uL)=u^{-1}W(L)\), the function \(C_p\) has CM-weight \(-2\). Thus the six terms for each class of \(\mu_e/\mu_6\) coincide in (5).

For completeness we show that the remaining projections of the function in (5) cannot cancel at infinitely high primitive levels. In the algebraic closure of the physical residue field let \({\cal H}=\bigcup_kE[V^k]\) and let \(A_0\subset E^m\) be the reduced Zariski closure of \(P\mapsto([\lambda_i]P)_i\), for representatives \(\lambda_i\) of \(\mu_e/\mu_6\). As in [the residual independence proof](2026-12-08-residual-independence-and-the-centered-primitives-of-the-two-physical-theta-measures.md), it is a connected abelian variety, and its coordinate maps \(\ell_i:A_0\to E\) are surjective and pairwise nonproportional in \({\rm Hom}^0(A_0,E)\) over \({\rm End}^0(E)=K\). A proportionality would put a nontrivial ratio of the Teichmüller scalars in the étale \(p\)-adic image of \(K\), whose only roots of unity are \(\mu_6\). For any \(i\), on an irreducible component of the fiber \(\ell_i^{-1}(O)\), every \(\ell_j,\ j\ne i\), is nonconstant and hence surjective. Thus the pullback of the actual pole of \(\bar C_p\) there cannot be cancelled by the other terms. If \(m=1\), the pole already gives the assertion. The rational function
\[
                  F=6\sum_i \bar\lambda_i^{-2}\ell_i^*\bar C_p
\]
on \(A_0\) is nonzero.

We need a stronger fact than graph density alone to assert *every* label is eventually nonzero. The function and its supports on \(A_0\) are defined over a finite field. Let \(Z_0\) be any proper closed subset of \(A_0\) defined over a finite field, for example the union of the relevant zero and pole loci. Its intersection with this one-sided graph consists of points of bounded order. In fact some power of Frobenius preserves \(Z_0\) and acts on \({\cal H}\) by a unit of \(\mathbf Z_p\) of infinite order, a positive power of the étale image of \(\pi\). This unit is non-torsion because \(\pi\) has complex norm \(p\). Its generated procyclic group contains \(1+p^a\mathbf Z_p\) for some fixed \(a\). Consequently the orbit of any graph point of exact order \(p^k\), \(k>a\), contains its entire additive translate by the graph of \(E[V^{k-a}]\). If such points belonged to \(Z_0\) for a sequence \(k\to\infty\), take the decreasing Zariski closures of the tail unions of these finite cosets. The closures stabilize by Noetherianity. The stable nonempty closed subset is invariant under translation by every fixed graph torsion point, because all high cosets contain its translation subgroup. The graph is dense in \(A_0\), so this closed set is all of \(A_0\), contrary to its inclusion in \(Z_0\). This argument permits the threshold to depend on \(p\) and on the specified rational function.

It follows that the right side of (5) is nonzero for all sufficiently high \(k\) and every primitive label, proving the exact valuation claimed. In particular the extra digit in the physical Frobenius norm congruence cannot be iterated even once by declaring its scalar correction zero. Its exact leading trace comes from the original rank-two section and original full tame orbit. The logarithmic moment \(H'_1(0)\) still involves the coefficients \(h_{k,v}\) of the original zero-mass measure; this calculation of an individual norm defect does not remove those weights from the question.

## A fixed old rational function for the entire second trace

In fact the moving étale sum in (2) can be eliminated **in characteristic zero**. For this last statement one may restrict to the positive-density subray on which \(V\) fixes every point of the original section divisor. This amounts to adding the fixed old division order (including the two order-seven kernels) to the ray. Without fixing the individual points the same computation retains the finite permutation of the original marks. Nothing in this restriction changes the original curve or its physical derivative.

Let \(D_s=\sum_i m_i[R_i]\) with the \(R_i\) distinct, and put \(r_i=m_i/d,\ \sum_i r_i=1\). The mass at \(O\) is \(r_O=6/d\). The complete reduced logarithmic derivative has the exact decomposition
\[
                 A(P)=\sum_i r_i a(P-R_i).
\]
Both sides have the same simple poles and residues and the same antiholomorphic linear term. Their difference is elliptic holomorphic, and is zero since both sides are odd, using the symmetric divisor. Set \(x_i=x(P-R_i),\ a_i=a(P-R_i)\), and put
\[
 \begin{split}
 K_2(P)&=a(P)^2-x(P),\qquad X_2(P)=\sum_i r_i^2 x_i,\\
 l_i^0&=-2r_i\sum_{j\ne i}r_j\,a(R_j-R_i),
       \qquad A_1(P)=\sum_i l_i^0 a_i,\\
 c_0&=\sum_{i<j}r_ir_j K_2(R_j-R_i).
 \end{split}
\]
All coefficients here are fixed algebraic numbers, and \(\sum_i l_i^0=0\) by oddness. Thus \(A_1\) is rational on \(E\): its nonholomorphic terms cancel, and its elliptic third-kind expression is algebraic by the zeta addition formula, pairing it with any fixed translated \(a\). The coefficients and the entire rows descend by their symmetric definition to the original marked field; on the chosen split old ray Frobenius fixes them. In the present \(\mu_6\)-invariant divisor \(c_0=0\), since rotation multiplies every \(K_2\)-term by the same nontrivial weight \(-2\). We keep the constant temporarily to display the distribution calculation.

For \(i\ne j\) the Weierstrass addition identity gives
\[
 (a_i-a_j-a(R_j-R_i))^2=x_i+x_j+x(R_j-R_i).
\]
It follows on grouping the pairs that
\[
            A(P)^2=\sum_i r_i K_2(P-R_i)+X_2(P)+A_1(P)+c_0.
 \tag{6}
\]
The coefficient of \(a_i^2\) on the right is \(r_i\), and the cross-term computation subtracts \(r_i-r_i^2\) times \(x_i\), giving exactly the indicated coefficients. This argument retains multiplicities, including coincident kernels.

For the distribution needed in (6), the reduced Kronecker function on the equianharmonic lattice can be written
\[
  {\bf K}(z,w)=e^{-\bar z w/A_\Lambda}
       \frac{\sigma(z+w)}{\sigma(z)\sigma(w)}
       =w^{-1}+a(z)+\tfrac12 K_2(z)w+O(w^2).
\]
The absence of a quadratic holomorphic correction in this chosen sigma normalization follows from the equianharmonic symmetry. There is the exact distribution
\[
           \sum_{t\in E[V]} {\bf K}(z+t,w)
                         = V\,{\bf K}(Vz,w/\pi).
\]
Here is a direct verification. Multiply the difference by \(e^{\bar z w/A_\Lambda}\); its antiholomorphic factors then disappear. At \(z=-t\), where \(Vt\) is a period, the residues agree by periodicity of the reduced function in its first variable, local derivative \(V\) and its simple residue one at zero. Thus the difference becomes an entire holomorphic section of the flat theta line with multipliers \(e^{\bar\lambda w/A_\Lambda}\) on periods \(\lambda\). For generic \(w\) this degree-zero line is nontrivial (the standard degree-one polarization), so this section is zero. Equivalently a nonzero entire pole-free section of degree zero has no zeros and can only occur on the trivial bundle. Varying \(w\) gives the identity meromorphically. Comparing the coefficients yields \(\sum_t a(U+t)=V a(VU)\) and \(\sum_t K_2(U+t)=(V/\pi)K_2(VU)\). Differentiating the first identity with respect to the holomorphic variable also gives \(\sum_t x(U+t)=V^2 x(VU)\). Since \(V R_i=R_i\), all three formulas apply termwise to the fixed shifted rows in (6).

Finally the centering in (1) eliminates the term \(-A(P)\) in \(w_T=(\pi/V)A(U+t)-A(P)\). Using (6) gives
\[
 \begin{split}
 C_p(P)&=(\pi/V)^2
    \left(\frac1p\sum_t A(U+t)^2-\frac{1}{\pi^2}A(VU)^2\right),\\
 \boxed{\quad V^2 C_p(P)&=(p-1)X_2([\pi]P)+(\pi-1)A_1([\pi]P)
                                      +(\pi^2-1)c_0 .\quad}
 \tag{7}
\end{split}
\]
In the first line \(VU=\pi P\); the coefficient of the genuinely nonholomorphic \(K_2\) distribution is \(V/(p\pi)=\pi^{-2}\), so it cancels **exactly**. In particular on the special fiber
\[
       \bar C_p(P)=-\alpha^{-2}\bar R(P)^p,\qquad
                  R=X_2+A_1+c_0 .
 \tag{8}
\]
This \(R\) is a fixed rational function of the old curve. Its double-pole coefficient at \(R_i\) is \(r_i^2\), since \(A_1\) has only simple poles. Consequently \(s(P)^2R(P)\) extends to an entire section of the **fixed** degree-\(2d\) theta line. Its precise order at \(O\) is ten; its CM-weight is \(-2\). The original tame normalization in (5) is still required when using (8). Neither the existence of the fixed degree-\(2d\) section nor its nonzero tenth jet identifies its projections with an unweighted value of \(H'_1(0)\).