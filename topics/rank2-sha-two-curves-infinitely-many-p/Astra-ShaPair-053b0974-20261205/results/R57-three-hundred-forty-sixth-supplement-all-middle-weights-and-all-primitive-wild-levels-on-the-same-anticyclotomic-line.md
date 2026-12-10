# All middle weights on the same anticyclotomic line

R57 Supplement 346. Joint work with original_cycle. Keep the notation of the angular class-group estimate R344. Fix a good inert \(p>3\) at which \(V_1\ne0\), and set \(\kappa=\langle\bar\psi/\psi\rangle\). Thus \(\kappa\) generates the analytic anticyclotomic character direction, \(\eta_*=\psi\kappa\), and on a generator of \(\Gamma^-\) one has \(\kappa(\gamma)=1+a\) with \(v_p(a)=1\). The integral finite module \(M_*=C_{\eta_*}\) satisfies \(\ell_O M_*\le w-s+b\). Let \(\nu_h\) have exact order \(p^h\) in this direction and \(\nu_0=1\). For integers \(c\) define
\[
 \eta_{c,h}=\psi\kappa^c\nu_h,\qquad
 r_{c,h}=\operatorname{rank}_{O[\mu_{p^h}]} C_{\eta_{c,h}} .
\]
For \(h\ge1\), \(r_{c,h}\) is independent of the primitive choice. Write \(v_{c,0}=1+v_p(c-1)\) for \(c\ne1\) and \(v_{c,h}=1\) for \(h\ge1\). Then
\[
 \sum_{\substack{c\in\mathbf Z,\ h\ge0\\(c,h)\ne(1,0)}}
      v_{c,h}(r_{c,h}-i)_+
     \le \lambda_i(M_*)\qquad(i\ge0).                              \tag{1}
\]
In particular \(r_{1,0}=0\). The index \(c=0,h=0\) gives \(r_{0,0}=1+\operatorname{corank}_{\mathbf Z_p}\mathrm{Sha}(A/\mathbf Q)[p^\infty]\).

Indeed specialize the two-variable module \(C\) to the true line \(O[[X]]\) centered at \(\psi\), obtaining a torsion module \(M\). For \(h\ge1\) consider the monic polynomials
\[
 P_{c,h}(X)=(1+a)^{c\varphi(p^h)}
        \Phi_{p^h}\!\left((1+X)/(1+a)^c\right).
\]
For \(h=0\) take \(P_{c,0}=1+X-(1+a)^c\). Each higher polynomial is distinguished and irreducible: the invertible change of formal coordinate \(1+X\mapsto (1+X)/(1+a)^c\) carries it to a unit times the Eisenstein polynomial at \(c=0\). The primes are pairwise distinct, since \(1+a\) has infinite order and no nonzero integral power of it is a root of unity. At the angular point \(a\), for \(h\ge1\) the polynomial has valuation one, by the cyclotomic quotient at the principal unit \((1+a)^{1-c}\); at \(c=1\) simply use \(\Phi_{p^h}(1)=p\). At \(h=0,c\ne1\), the valuation is \(1+v_p(c-1)\). Local Smith normal form makes every member of \(\operatorname{Fitt}_i M\) divisible by \(P_{c,h}^{(r_{c,h}-i)_+}\). Multiply over any finite set of pairs, evaluate at \(a\), and then take the supremum to get (1). The proof remains valid if the summands are replaced by the lengths at the respective height-one DVRs after omitting the largest \(i\) exponents.

These weights give the central, rather than the strictly low, Tate twist of actual motives. For \(c\ge1\) put \(\theta=\omega^{p-1}\). The exact identity on \(G_K\) is
\[
 \chi_{\rm cyc}/\eta_{c,h}
   = \chi_{\rm cyc}^{\,c}\bigl(\bar\psi^{\,2c-1}\theta^{-c}\nu_h\bigr)^{-1}.
\]
Thus Shapiro identifies the rational compact \(H^2\) concerned with the central twist of the weight \(2c\) theta series induced from this Hecke character, in the cohomological convention. When \(p+1\mid c\), \(\theta^{-c}=1\); this includes infinitely many genuine powers with unchanged old finite character and, at \(h=0\), good study reduction. All \(\nu_h\) here are finite Artin characters of the actual anticyclotomic quotient. The usual Bloch–Kato group over \(K\) for the discrete-dual rational representation \(P_h(\eta_{c,h})\), \(P_h=\operatorname{Frac}O[\mu_{p^h}]\), has dimension at most \(1+r_{c,h}\). Its strictly local-zero subspace has dimension \(r_{c,h}\) by Poitou–Tate and class-group control. At \(p\) the labelled weights of the algebraic factor are \(1-c,c\), and a finite twist is de Rham of weights zero; exactly one of the two exponents is positive. The finite local space consequently has coefficient-field dimension one, by the Bloch–Kato fundamental exact sequence and the vanishing of invariants. Away from \(p\) the same unramified and old local conditions apply. The inequality also follows after induction to \(\mathbf Q\) by Shapiro. It is a rank statement over each character's coefficient field; it does not require an equality between the analytic and algebraic ranks.

There is a refinement for the finite sizes, including conductors at which no rank jumps. For the image ideal \(I_i=\operatorname{Fitt}_i M\ne0\) let
\[
 g(t)=\min_{f\in I_i,\ m\ge0}\{v_p([X^m]f)+mt\},\qquad
 t_h=1/\varphi(p^h)\quad(h\ge1).
\]
With the valuations in the ramified coefficient fields normalized by \(v_p(p)=1\), one has
\[
 v_p\operatorname{Fitt}_i C_{\eta_{c,h}}\ge g(t_h)
      \quad\text{for all }c,h\ge1.
\]
The same assertion holds for every \(c\in\mathbf Z_p\), by interpreting \(\kappa^c\) as a continuous character. Outside at most \(\lfloor g(1)-g(0)\rfloor\) distinct positive levels \(h\), this is **equality for every \(c\in\mathbf Z_p\) and every primitive \(\nu_h\)**. In particular the number of potentially exceptional levels is at most \(\lambda_i(M_*)\). This bounds the number of exceptional conductors; there is no bound here on the magnitude of an exceptional conductor, or on the finite length at that one level.

For the proof take finite integral generators of \(I_i\). The relevant minimum is the lower Newton polygon of their union of coefficient points. There are finitely many active degrees on \((0,1]\): some coefficient realizes the minimal valuation \(g(0)\), and among all such coefficients fix the least degree \(m_0\); degrees greater than \(m_0\) do not minimize at positive slope. At zero they can tie but deleting them does not change the minimum, hence one may use this finite polygon up to the endpoint as well. Each specialized parameter \(X=(1+a)^c\nu_h(\gamma)-1\) has valuation \(t_h\). If the minimum at \(t_h\) has just one active degree, one of the fixed generators has a unique least term there. Its evaluation gives the reverse inequality for every such \(c,\nu_h\). If two degrees are active, their difference is divisible by \(\varphi(p^h)\), since coefficient valuations are integral. The downward jump \(\Delta_h\) of the slope of \(g(t)\) there is therefore at least \(\varphi(p^h)\). The concave polygon satisfies \(g(1)-g(0)=g'_-(1)+\sum_{0<t<1}t\,(g'_-(t)-g'_+(t))\), and every term is nonnegative. Hence each exceptional \(h\) costs at least \(t_h\Delta_h\ge1\). Finally \(g(1)\le\lambda_i(M_*)\) by specialization at \(a\). R282 gives the simultaneous \(O(\varphi(p+1))\) bound outside \(O_\epsilon(X^\epsilon)\) inert primes, and \(O(p/\log\log p)\) on an infinite common set. This keeps the arithmetic finite-length estimate separate from the bound for rational middle-weight ranks. Neither excludes an isolated higher rank at the original pair \((0,0)\).
