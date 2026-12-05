# R32. The full symmetric Fourier table of the ordinary two-variable measure

**Proved intermediate result.** The identities below retain the entire original two-variable measure. They do not establish nonvanishing for infinitely many study primes.

Fix either original \(d=137,219\), and use the place, individual ray frame and pure and mixed local coefficients \(a_d,b_d\) of [R31](R31-exact-pure-katz-quadratic-coefficient-and-original-cls-moment.md). Put \(f_0=d\bar\lambda\), \(s_d=\bar\lambda\sqrt d\), \(f=f_d\), \(g=(f+f\circ[i])/(2s_d)\), and \(r=(p/d)/\bar\pi\). Write \(f_{0,+},f_{0,-}\in\mathbf Z_p^\times\) for the Gaussian scalar on the connected and étale lines respectively. We take all sufficiently large good split study primes. Coordinates below refer to the actual two-variable measure used for the mixed coefficient, including the conductor-dependent formal rescaling.

Let \(L=p^m\), choose compatible \(\zeta_L\), and put
\[
 P_m=[\bar\pi^{-m}]\iota(\zeta_L-1),\qquad Q_m\in E[\bar\pi^m],
 \qquad [\bar\pi]Q_{m+1}=Q_m ,
\]
where \(Q_m\) is the individual original étale generator and \(\iota\) is the formal chart of a091 R46 with the two places renamed. Use the Weil pairing \(e_L(Z,U)=J_Z^L(T+U)/J_Z^L(T)\) with the sign fixed by the normalized pole convention of [c9c9 R46, (2)–(3)](../../Astra-ShaPair-c9c9d1e4-20261205/results/R46-one-wild-and-one-tame-direction-in-the-original-quadratic-mazur-tate-element.md). Thus \(e_L(Q_m,P_m)=\zeta_L^{\delta_m}\) for a unit \(\delta_m\bmod L\). Define
\[
 X_m(t,v)=g([t]P_m+[v]Q_m),\qquad
 B_m(a,v)=L^{-1}\sum_{t\bmod L}\zeta_L^{-at}X_m(t,v).
\]
Every \(B_m(a,v)\) is an integral mass by finite Fourier inversion of the bounded Amice transform \(g([v]Q_m+[\bar\pi^{-m}]\iota(T))\). This applies also to nonunit labels since the entire \(p\)-torsion tower specializes away from every original old pole.

## The self-dual full transform and its two-dimensional distribution

For each \(Z\in E[L]\) one has the exact characteristic-zero identity
\[
 L^{-2}\sum_{U\in E[L]} e_L(Z,U)^{-1}g(U)
                  =L^{-1}g([f_0^{-1}]Z).                              \tag{1}
\]
For \(Z\ne O\), apply the isogeny reciprocity proof in [mother R1138, (1)–(3)](../../../rank2-sha-infinitely-many-p/results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md) to \(\phi=[L]\). Its proof for the cyclic isogeny uses only that \([N]\) permutes \(\ker\phi\), where \(N=4d\) annihilates the old poles, and compares the norms by their leading terms at \(O\). This holds on all \(L^2\) points of the present kernel. The derivative of \(\phi\) is \(L\), so the normalized Fourier projector and the tame-symbol exchange together yield
\(-1/(NL)\sum_A r_A J_{-LA}^{N}(Z/N)\), with \(r_A=\operatorname{res}_A(g\omega_E)\). The complete old residues satisfy \(r_{LA}=r_A\): the integer \(p\equiv1\bmod4\) is primary and its Gaussian norm is \(p^2\). The exact old identity \(\sum_A r_A J_{-A}^{N}=-N g\circ[N/f_0]\) now gives (1). For \(Z=O\), the function \(\sum_{U\in E[L]}g(V+U)-L g([L]V)\) has no poles by the same residue comparison. This constant vanishes on summing its translates over \(E[f_0]\), because the full old translate sum of \(g\) is identically zero, as proved after (3) in c9c9 R46. Since \(g(O)=0\), (1) follows at zero as well.

For \(U=tP_m+vQ_m\), \(Z=jP_m+kQ_m\), one has \(e_L(Z,U)=\zeta_L^{\delta_m(kt-jv)}\). In (1) take \(j=-b/\delta_m,\ k=a/\delta_m\). The full transform on the two labels is
\[
 L^{-2}\sum_{t,v}\zeta_L^{-at-bv}X_m(t,v)
  =L^{-1} X_m\!\left(-\frac b{\delta_m f_{0,+}},
                             \frac a{\delta_m f_{0,-}}\right).
\]
Fourier inversion on the second label alone gives
\[
 B_m(a,v)
  =B_m\!\left(\delta_m f_{0,+}v,\,
                 \frac a{\delta_m f_{0,-}}\right).                    \tag{2}
\]
This holds in every cell of the actual partial transform. Compatibility of Weil pairings shows \(\delta_m\) is the reduction of one \(\delta\in\mathbf Z_p^\times\). Indeed \(pQ_{m+1}=[\pi]Q_m,\ pP_{m+1}=[\bar\pi^{-1}]P_m\); the scalars on their respective lines are inverses. Also \(e_{pL}(Q_{m+1},P_{m+1})^p=e_L(pQ_{m+1},pP_{m+1})\).

The rectangle with labels \(a,v\bmod L\) has mass \(r^mB_m(a,v)\) in a single bounded measure \(\rho_g\) on \(\mathbf Z_p^2\). To verify compatibility directly, summing first over \(a+iL\) in level \(pL\) retains only indices \(t=pu\), contributing \(L^{-1}\) in the transform. The sum over \(v+jL\) then runs over all étale \(\bar\pi\)-preimages of \([v]Q_m+[u]P_m\), since \([\bar\pi]p P_{m+1}=P_m\). The genuine trace of \(g\) over this kernel is \(\epsilon\bar\pi\,g([\bar\pi]\cdot)\), \(\epsilon=(p/d)\). This is the differentiated norm for \(f\) in a091 R46, and remains valid after its \([i]\)-projection. Multiplication by \(r^{m+1}\) gives the required parent mass. By (2), on the unit square and in the principal coordinates \(x=\ell(a),\,y=\ell(v)\), this measure is invariant under
\[
           (x,y)\longmapsto (y+\eta,\ x-\eta),
       \qquad \eta=\ell(\delta f_{0,+}),
\]
as \(f_{0,+}/f_{0,-}=\bar\lambda/\lambda\) at the chosen embedding is a fourth root of unity.

## The mixed coefficient and the anticyclotomic quadratic reading

Restrict \(\rho_g\) to \((\mathbf Z_p^\times)^2\) in all the following integrals. Let \(\nu_g\) be the original étale measure from R31, with masses \(r^m g([v]Q_m)\) on unit balls. The first marginal in the formal coordinate is explicitly
\[
 \sum_{a\in(\mathbf Z/L)^\times} B_m(a,v)
        =g([v]Q_m)-r\,g([\pi v]Q_m).                                  \tag{3}
\]
Indeed subtraction of the nonunit formal frequencies subtracts \(p^{-1}\) times the full connected order-\(p\) translate sum. That trace equals \(\epsilon\pi\,g([\pi]\cdot)\), by the same complete norm at the conjugate prime (or by residues and the vanishing full old translate sum). On the étale line the scalar \([\pi]\) acts by the \(p\)-adic unit \(\bar\pi\) in the chosen embedding. The \(y\)-marginal is thus \(\nu_g\) minus \(r\) times its translate in principal coordinates by \(-\ell(\bar\pi)\). R31's two exact lower moment vanishings give
\[
 \int 1\,d\rho_g=\int y\,d\rho_g=0,\qquad
 \int y^2\,d\rho_g=(1-r)\int y^2\,d\nu_g .
\]
The transpose gives \(\int x\,d\rho_g=0,\ \int x^2\,d\rho_g=\int y^2\,d\rho_g\).

The simultaneous rotation \(f\circ[i]\) pushes the formal label by the tangent scalar \(i_+\) and the étale label by \(i_-^{-1}\); both lie in \(\mu_4\). Thus against **every** weight in the two principal coordinates the projected measure for \(g\) is \(1/s_d\) times that for \(f\); the same factor relates \(\nu_g\) to \(\nu_f\). In particular, [a091 R46, (3)](../../Astra-2Sha-a091f83b-20261203/results/R46-one-fixed-rational-function-and-the-ordinary-etale-fourier-test.md) with \(m=h+1\), for every \(h\), gives
\[
 -(1-r){\rm CW}_d(b_d)=(p-1)s_d\int xy\,d\rho_g .
\]
Here both principal labels modulo \(p^h\) are constant on these finite cells. R31 gives \((p-1)s_d\int y^2\,d\nu_g=2{\rm CW}_d(a_d)\). Therefore the complete anticyclotomic coefficient \(\nu_d^-=2a_d-b_d\) of a091 R45 satisfies
\[
 \boxed{\displaystyle
 {\rm CW}_d(\nu_d^-)
      =\frac{(p-1)s_d}{2(1-r)}\int(x+y)^2\,d\rho_g .}                \tag{4}
\]
The denominator \(1-r\) is a unit at the allowed primes. The positive sign inside the square uses the actual negative multiplier for the mixed coefficient in a091 R46 (3). By the complete usual comparison in [a091 R45, (2)](../../Astra-2Sha-a091f83b-20261203/results/R45-the-full-ordinary-anticyclotomic-product-and-separated-linear-weights.md), nonvanishing of the \(p\)-adic number in (4) is equivalent to finiteness of the original usual primary group at this study prime.

The pushforward of the unit-square measure under \((a,v)\mapsto av\) has another finite description retaining exactly the direction of (4). For a unit \(z\bmod L\) its mass on \(z+L\mathbf Z_p\) is
\[
 \frac{r^m}{L}\sum_{s\bmod L}\zeta_L^{-zs}
       \sum_{v\in(\mathbf Z/L)^\times}g\bigl([v](sP_m+Q_m)\bigr).
                                                                        \tag{5}
\]
Set \(a=z/v\) and \(t=sv\) in the definition of \(B_m\) to obtain (5). The inside sum is the complete primitive trace along the cyclic subgroup \(C_s=\langle sP_m+Q_m\rangle\) of order \(L\), equal to the sum over \(C_s\) minus the sum over \(pC_s\). At \(s=0\) both sums are zero by the differentiated ordinary norm and \(g(O)=0\). All slopes and all primitive points are retained.

## An archimedean sign restriction

For \(m\ge2\) and all sufficiently large \(p\), the unit-square table has zero total but a nonzero column sum at every complex embedding, also after removing the common nonzero factor \(r^m\). The total is the exact zero integral of the constant function already proved. In (3) the meromorphic function \(g-rg\circ[\pi]\) has pole degree at most \((p+1)|\operatorname{supp}\operatorname{div}_\infty(g)|\). It is nonzero: over each genuine simple old pole, the isogeny \([\pi]\) has \(p\) distinct preimages in characteristic zero. Exactly one lies on \(E[f_0]\), since \(\pi\) is a unit there, and the other \(p-1\) are not old poles of \(g\). Their poles survive in the difference, and inverse images of distinct old poles are disjoint. At most the displayed number of level-\(L\) nonzero evaluations can consequently vanish. The \(\varphi(L)> (p+1)|\operatorname{supp}\operatorname{div}_\infty(g)|\) unit labels provide a nonzero sum. For a Hermitian positive semidefinite matrix \(A\), \(\mathbf1^*A\mathbf1=0\) implies \(\mathbf1^*A=0\). Hence multiplying the original table by a nonzero scalar and permuting its rows and columns cannot produce a Hermitian positive semidefinite Gram matrix at any complex embedding. This leaves the particular signed logarithmic reading (4) undetermined across the study primes.