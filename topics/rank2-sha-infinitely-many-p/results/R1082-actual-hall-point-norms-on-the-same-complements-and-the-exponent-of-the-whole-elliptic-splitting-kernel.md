# Actual Hall point norms on the same complements and the exponent of the whole splitting kernel

Fix the original \(C/K\), \(B=A_C\), \(t\), \(z=z_g=g^{1/2}-g^{-1/2}\), \(w=w_C\) and a finite pure regular \(F\) as in [the maximum-block finite corestriction theorem](R1082-genuine-finite-corestriction-vanishes-through-the-maximum-original-faithful-block-on-every-complement.md). Put \(U=CF\), \(\Gamma=\operatorname{Gal}(F/K)\), \(p^m=|\Gamma|\), \(G=\langle g\rangle\times\Gamma\), \(H_h=\langle gh\rangle\) and \(D_h=U^{H_h}\). Write \(N_J\) for the actual sum of a subgroup \(J\), and \(N_x\) for the sum of the powers of an order-\(p\) element. At a nonzero original finite group put \(b\) equal to its largest faithful block. The [proved lower bound](R1082-genuine-finite-corestriction-vanishes-through-the-maximum-original-faithful-block-on-every-complement.md) says \(N_{D_h/K}^B B(D_h)_p\subset z^b B(K)_p\). Here \(B(K)_p=OT\). We give true same-complement upper bounds, the precise cost inside the integral orbit of the full marked point, and a consequence for the entire relative elliptic Weil–Châtelet group.

## The physical trace into the original circle

Let \(W\in E(U)_p\) be the complete Hall point at the original inert mark \(t\) and the union of the regular supports used for \(F\). Use the same genus \(137\) projection and both level-\(32\) flags as for \(Y_C\). At the full product ring class field, project to the specified \(U\) by the **actual integral trace** of the omitted Artin kernel, including any \(p\)-power part. Normalize any original prime-to-\(p\) Hall units consistently. The ring class product, \(a_t=0\), and splitting of \(t\) in the field of the regular marks show \(N_g W=0\). Indeed the composite of the omitted-kernel trace with this last inert trace is the full old inert distribution, and no prime-to-\(p\) or \(p\)-power kernel degree has to be cancelled. The trace down the other side is
\[
                       N_\Gamma W=\mathcal U Y_C,\qquad \mathcal U\in O^\times .
\]
By transitivity this is the full trace removing the union of the extra regular conductor primes, one at a time. Each step gives its genuine operator \(a_q(E)-F_{\mathfrak q}-F_{\mathfrak q}^{-1}\), with the same retained Artin labels and twisting as in the mixed grid. Its augmentation is a unit at the regular primes (the imposed order-two residual scalar, hence the regular Euler unit); the group rings of the abelian \(p\)-labels are local at augmentation. Thus their product on the original faithful label is a unit. The original two-flag and genus projections commute with these true traces. This uses no inversion of the degree of \(U\) in the full conductor field. In particular \(\operatorname{ord}_z N_\Gamma W=w\).

For every complement \(B(D_h)_p=\ker(N_{gh}:E(U)_p\to E(D_h)_p)\); \(z\) acts there as \(z_{gh}\). The trace to \(B(K)_p\) in this identity is \(N_\Gamma\): the representatives for \(G/H_h\) fixing the original \(C\) are precisely \(\Gamma\). At \(h=1\), \(W\) itself gives depth \(w\). For any \(h\ne1\), the point \(z_{gh}W\) is integral, has zero \(H_h\)-norm, and
\[
                  N_\Gamma(z_{gh}W)=z_g N_\Gamma W .
\]
It gives exact depth \(w+1\) on **this very** \(D_h\). If \(N_{gh}W=0\) one may simply use \(W\), giving \(w\).

There is an exact criterion inside the single integral orbit. The action on \(O[\Gamma]W\) uses \(N_gW=0\), with \(g\) acting as \(\zeta_p\). If \(N_{gh}W\ne0\), at least one rational character \(\psi:\Gamma\to\mu_p\) over \(\operatorname{Frac}O\) with \(\psi(h)=\zeta_p^{-1}\) has nonzero \(W_\psi\). For \(\Theta W\in\ker N_{gh}\), \(\Theta\in O[\Gamma]\), this requires \(\Theta(\psi)=0\). Since all values of \(\psi\) are one modulo \(z\), \(z\mid\Theta(1)\) and \(N_\Gamma(\Theta W)=\Theta(1)N_\Gamma W\). The point \(z_{gh}W\) realizes the depth \(w+1\). Thus the trace of the \(H_h\)-norm-zero part of this orbit is exactly \(z^{w+1}OT\), or exactly \(z^wOT\) if \(N_{gh}W=0\). This equality is restricted to the actual orbit; rational character projections are only used to test vanishing.

A sufficient integral condition outside that orbit is
\[
                     (h-1)W\in z_g B(F)_p .
\]
It means precisely that the genuine \(z\)-Kummer of \(W\) on \(F\) is fixed by \(h\). Since \((g-1)W\in z_gB(F)_p\), this implies \((gh-1)W\in z_g B(F)_p\). Consequently \(R=z_{gh}W/z_g\) is an actual integral point in the old rational \(g\)-norm-zero subspace, using that \(z_{gh}\) is an integral unit times \(gh-1\). It satisfies \(N_{gh}R=0\) there and \(N_\Gamma R=N_\Gamma W\), giving the depth \(w\) on the same \(D_h\). This condition need not follow from a small value of \(w\).

## A maximal-order relative class would give a true primitive point norm on every complement

Let \(\Xi\in\ker(H^1(K,E)[p^\infty]\to H^1(U,E))\). Inflation–restriction represents it by a crossed homomorphism \(c:G\to E(U)_p\); for a finite group, the \(p\)-part of cohomology of the finitely generated point group is its completed cohomology. The genuine cocycle identity gives \(N_{gh}c(gh)=0\). Thus each \(c(gh)\) is itself an actual \(B(D_h)_p\) point. Moreover
\[
                    N_\Gamma c(gh)=N_\Gamma c(g)
\]
because \(c(gh)=c(g)+g c(h)\) and \(N_\Gamma c(h)=0\). Restrict \(c\) to \(\langle g\rangle\) and transfer back to \(G\). The transfer with coset representatives \(\Gamma\) has value \(N_\Gamma c(g)\) at \(g\) and zero on \(\Gamma\). Its class is \(p^m\Xi\). The proved point-norm inclusion gives \(N_\Gamma c(g)\in z^b B(K)_p\subset(g-1)E(C)_p\). Choose an actual point in \(E(C)_p\) with that \(g-1\) difference. It is fixed by \(\Gamma\), so its coboundary is the entire indicated transfer cocycle. We conclude
\[
            p^m\ker(H^1(K,E)[p^\infty]\longrightarrow H^1(U,E))=0 .
\]
This concerns the whole relative elliptic \(p\)-primary Weil–Châtelet group, without assuming that \(\Xi\) or a chosen higher root is globally usual or divisible. Concretely, a relative class of naive full order \([U:K]=p^{m+1}\) would force \(N_\Gamma c(g)\notin(g-1)E(C)_p\), hence a primitive point norm from every \(B(D_h)_p\), already contradicting the order-one vanishing.

One can also see the obstruction from the ordinary mixed source. At \(h\ne1\), \(\operatorname{res}_{D_h}\Xi\) is killed by \(p=[U:D_h]\). Its possible old inert defect disappears because the further extension is locally split at \(t\); at unramified good places unramified point norms are surjective, and at the fixed bad and ramified regular supports the usual prime-to-\(p\) component and zero-residual-target checks apply. Thus it is a genuine usual elliptic \(p\)-class on \(D_h\), whose corestriction is \(p^m\Xi\). The vanishing of the entire ordinary finite corestriction gives the same conclusion. The raw marked point alone supplies depth \(w\) or \(w+1\); since \(b\le w\), this does not contradict the actual norm bounds or give an original divisible class of the forbidden high splitting order.