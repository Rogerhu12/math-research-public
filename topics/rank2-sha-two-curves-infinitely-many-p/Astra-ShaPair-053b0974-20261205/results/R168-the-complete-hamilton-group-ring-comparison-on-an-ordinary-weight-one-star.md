# The complete Gaussian Hamilton group-ring comparison on an ordinary weight-one Hecke star

Use the two rows of R132 and R134 and the actual weight-one forms \({\cal G}_d\) of R165. Write \(h=1,3\), \(d=137,219\) respectively, and let \(b_0=1/(2\sqrt2 i)\). Fix a sufficiently large split auxiliary prime \(Q=\pi\bar\pi=1\bmod8\), using the R87 study embedding for \(\pi\). The study primes at which the resulting algebraic array is to be reduced may be different from \(Q\). For the R132 and R134 normalization put \(k=4\delta\) in \(\mathbf F_Q^\times\) using the R165 embedding and \(\rho=i_Q/\delta_X\) using the R132 or R134 opposite mark. They need not be identified. Write \(A=A_d\), \(e=e_Q\), and \(s=s_Q\) as in the respective absolute comparison. Keep the actual R87 scalars \(c_d=c_{d,Q,1}\), \(c_h=c_{h,Q,1}\). Here \(c_1=1\) and \(c_3=(Q/3)\). In particular the full four-neighbour projection at 3 is included for \(d=219\).

## The marked ordinary star and its algebraic differential

Start at the original R165 marked canonical lift \((E_0,\omega_0,\iota_0)\) at \(Q\), with \(\omega_0\) pulling back to \(dz\) on the fixed Gaussian curve. Select its full tame level as in R165; \({\cal G}_d\) already includes the additive translate, the classical old degeneracies and the fixed prefactor. Form \(E_*=E_0/E_0[Q]^{\rm conn}\) and the dual \(V_0:E_*\to E_0\). Transfer the tame level to \(E_*\) by the inverse of \(V_0\) on prime-to-\(Q\) torsion. Put \(\omega_*=V_0^*\omega_0\).

The canonical lift has split \(Q\)-divisible group. Over a field defining the required points, choose compatible generators for its étale and multiplicative factors, and a primitive \(Q\)-th root \(\zeta\). On \(E_*\) there are \(Q\) cyclic subgroups whose projection to the étale \(Q\)-kernel is an isomorphism. Write \(C_v\) for the graph of an étale generator going to \(\zeta^v\) on the connected factor, \(v\in\mathbf F_Q\); \(C_0=\ker V_0\). Let \(V_v:E_*\to E_v=E_*/C_v\) be the quotient, with the induced level and unique differential \(\omega_v\) satisfying \(V_v^*\omega_v=\omega_*\). The one remaining subgroup, the connected one, is outside this list.

All these graphs are finite étale over the valuation ring after base extension (projection to the étale factor is an isomorphism), and all have the same special fibre. Their quotients give deformations of the same marked ordinary curve. On formal multiplicative groups transport the chosen frame through \(V_vV_0^{-1}\), where the inverse denotes the formal-group inverse of the étale isogeny. The resulting frame has invariant canonical differential \(\Omega_Q^{-1}\omega_v\), with *one* \(\Omega_Q\) for every \(v\).

In multiplicative Serre–Tate coordinates the resulting parameter is \(\zeta^{u v}\) with \(u\in\mathbf F_Q^\times\) independent of \(v\). One explicit way to see the labeling is to model the split ordinary group by the extension of \(\mathbf Q_Q/\mathbf Z_Q\) by \(\mu_{Q^\infty}\) with multiplicative extension parameter 1. In the graph quotient the lift of the new étale generator at level \(Q^n\) comes from a lift of the old generator at \(Q^{n+1}\); its \(Q^n\)-multiple has connected value \(\zeta^{-v}\) since \((\zeta^v,1/Q)\) was divided out. Equivalently, in the usual Kummer extension with parameter \(t\), this is the relation \(Q^n e_n=t^{\pm1}\) in a multiplicative lift. Passing between generator and polarization conventions raises \(t\) to one fixed unit power, giving the asserted indexing. Relabel \(v\) by \(uv\) below so that \(t=\zeta^v\). This chooses a literal finite-group indexing; an alternative scaling has only the group shift specified by that change. At \(v=0\) the marked differential and point are the original ones. All \(E_v,\omega_v\) are algebraic: quotient isogenies, their kernels, the original level and \(\omega_0\) are algebraic.

Put \(F_v={\cal G}_d(E_v,\omega_v)\). At every finite place away from \(Q\) and a fixed set these are integral. Indeed the original curve and differential have good integral models after one fixed extension and fixed clearing. The quotient isogenies there have invertible degree, so the level and the two pullback definitions give good models with integral generating differentials. Use the fixed tame integral model of \({\cal G}_d\) and its fixed scalar. This argument is independent of a \(Q\)-adic bound. The R87 cells below are likewise algebraic and integral away from \(Q\) and the fixed exceptional set by the opposite torsion comparison.

## Additive Fourier transform versus the original angular quotient

Let \(G=\mathbf F_Q^\times\), let superscript \(\#\) send \([a]\) to \([a^{-1}]\), and work in its group algebra over the algebraic field containing these values and \(\zeta\). Define
\[
 \begin{split}
 P&=\sum_{a\in G}\mu_d(a+Q\mathbf Z_Q)[a],\qquad
 R=\sum_{a\in G}\mu_h(a+Q\mathbf Z_Q)[a],\\
 X&=\sum_{x\in G}H_Q(\bar x)[x],\qquad
 Y=\sum_{v\in G} b_0 F_v[v],\qquad
 Z=\sum_{t\in G}\zeta^t[t],\\
 C&=2\bar\pi/(A e s c_dc_h).
 \end{split}
\]
Here \(\bar x\) denotes the angular class in \(G/\mu_4\). The complete identities are
\[
    X=C[\rho]P R^\#,\qquad
    Y=Z[k]^{-1}P^\# R^\#,\qquad
    Z^\#[k]R X=C[\rho] R^\#Y^\#.                                  \tag{1}
\]
Only multiplication and inversion of group *labels* are needed in these identities.

For the first formula replace the two genuine opposite unary evaluations in R132(1) or R134(1) by \((\bar\pi/c_i)\mu_i\) on each nonzero cell. The second argument of that formula is \(\rho a/x\). For the other formula R165(5) says that the ordinary Serre–Tate measure is \(b_0^{-1}\Omega_Q[k]_*(\mu_d*_\times\mu_h)\). In the finite unit cells its algebraically normalized array is consequently \(D=[k]P R\). Its zero cell has mass zero: its total mass and its mass on all unit cells are both zero because these two masses are zero on the \(d\) row. The weight-one Serre–Tate expansion at the root \(\zeta^v\) reads
\[
          b_0F_v=\sum_{n\in G}D(n)\zeta^{nv}
\]
by the common differential calculation above. Amice evaluation is finite Fourier evaluation on these cells; the period has cancelled. The equality holds between algebraic numbers, so is available at the separate study places. In particular \(F_0=0\), \(\sum_{v\ne0}F_v=0\), and \(F_v\) is invariant under multiplication of \(v\) by \(\mu_4\), from the corresponding cell symmetry separately on either unary. This proves (1).

The element \(Z\) is invertible after inverting only \(Q\):
\[
 Z Z^\#=Q[-1]-\mathrm{Norm}_G,\quad
 Z^{-1}=\big([-1]Z^\#-\mathrm{Norm}_G\big)/Q,\qquad
 \mathrm{Norm}_G=\sum_{a\in G}[a].
\]
This follows by summing \(\zeta^{t(1+x)}\) over \(t\ne0\). The uniform finite-ambiguity theorem at the end of R87 proves that all \(c_{d,Q,j}\) lie in one fixed finite subset of \(K^\times\), independently of \(Q,j\). In particular they are units outside a fixed set. This uses its norm-one identity and all finite-place bounds, not just integrality of the cells. Consequently \(C\) is a unit away from \(Q\) and that fixed set.

Push (1) to \(U=G/\mu_4\); the pushes of \(X,Y\) are four times their single-angle arrays, while the push of \(Z\) uses the full four-term Gaussian periods. All equations retain these multiplicities. At an odd study prime \(p\ne Q\) outside the fixed exclusions, project further to the \(p\)-primary quotient \(U_p\). If \(1-\epsilon_h/\bar\pi\) is a unit at the chosen study place, then \(R\) is a unit in the full integral \(U_p\)-group algebra: its augmentation is that value by R132/R134, and the group algebra of a finite \(p\)-group over a complete DVR of residue characteristic \(p\) is local. Thus the genuine single-angle Hamilton array and the \(\#\)-reflection of the genuine single-angle weight-one star array differ by an explicit group-ring unit and a label shift. In particular their membership in every augmentation power, also after reduction by an arbitrary power of the study uniformizer, is equivalent. In general the undivided identity (1) still applies.

For any group logarithm \(j:U\to\mathbf Z/m\) use arbitrary integral lifts, with \(m\) away from \(Q\) and the fixed exclusions. At the actual reduction modulo \(m\) the exact first-moment comparison holds even without the augmentation-unit assumption:
\[
 \sum_{x\in U} j(x)H_Q(x)
 \equiv \frac{b_0\bar\pi}{2Q A e s c_dc_h}
              \sum_{v\in\mathbf F_Q^\times}j(v)F_v \pmod m .        \tag{2}
\]
Indeed R132/R134's quotient convolution reads \(j(\rho a/b')\), whereas the Serre–Tate product reads \(j(kab')\); after summation both reduce to the \(j(a)\) term, since \(\operatorname{aug}P=0\). Replacing the full angular sum by the single-angle sum contributes \(1/4\). Additive Fourier inversion supplies \(1/Q\). For \(v\ne0\), its remaining mask is
\(\sum_{n\ne0}j(n)\zeta^{-nv}=\sum_{n\ne0}j(n)\zeta^{-n}+j(v)\bmod m\), since the nonzero powers sum to \(-1\). Its constant contribution vanishes by the exact mass on \(F_v\); the \(v=0\) term is zero as well. This proves (2). It is unchanged by scaling the graph coordinate by a fixed nonzero element, again by the zero mass. The two original \(j\) tests are thus the marked angular evaluations on these ordinary stars. The unweighted Hecke trace and the supersingular responses of R166 do not evaluate this angular sum.
