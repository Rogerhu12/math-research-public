# R21 supplement. The same-auxiliary torus kernel and relative multiplicative integral

**Proved intermediate identities.** Use the fixed old vector and the full word of [the R18 four-square supplement](R18-supplement-the-same-first-residue-as-a-four-square-product.md), commits 42b4d19b885ebd777d579959e9d1cb456b27f86e and a110e8940998dd94c7f04529bf6fd145ec53d6b9. Its complete Hecke identity is [R21](R21-complete-two-row-hecke-identity-for-the-original-four-square-word.md), commit b714e83a596198ac22813b989865430447a2c5d2. The first section keeps every auxiliary depth \(p^a\); the scalar-tree section is a mod-\(p\) assertion, with a separate integral defect calculation.

## The nonsplit-torus kernel at the same auxiliary

Use the same original vector. Put \(F=\mathbb Q(\sqrt{-73})\) in Hamilton's algebra by \(J=\lambda j,\ N\lambda=73,\ J^2=-73\), with a Gaussian generator \(\lambda\) of norm \(73\) for the branch in R21. At our split Gaussian \(Q\), choose \(D=\sqrt{-73}\) in \(\mathbb F_{Q^2}\). The original condition \((73/Q)=-1,\ Q\equiv1\bmod8\) gives \(D^Q=-D\). The two eigen-slopes of \(J=\left(\begin{smallmatrix}0&\lambda\\-\bar\lambda&0\end{smallmatrix}\right)\) are \(u,-u\), with \(u=\lambda_\pi/D,\ u^Q=-u\). No fixed nonsplit-torus value is being substituted for the original word.

For the actual neighbor of split slope \(v\in\mathbb P^1(\mathbb F_Q)\) put \(s=(v-u)/(v+u)\); this parametrizes exactly \(\mathcal T=\mu_{Q+1}\subset\mathbb F_{Q^2}^\times\). The two omitted split axes \(\infty,0\) correspond to \(s=1,-1\). Write \(\phi_Q(s)\) for the value of \(\Phi\) at the corresponding neighbor with the original old \(g_3\). It can be defined at the axes by the same adelic formula. The first moment equals \(2\sum_{s\ne\pm1}\phi_Q(s)\ell_Q(v(s))\), since the split origin \(i_\pi\) has zero log. Fix odd \(n=p^a\mid Q-1\) and take all following equalities in \(\mathbb Z/n\) (extended by the Gaussian coefficients as necessary). On the quadratic residue field the unique extension of the log is \(L(x)=\frac12\ell_Q(x^{Q+1})\). It kills all of \(\mathcal T\).

Since \(v(s)=u(1+s)/(1-s)\), the explicit scalar term is
\[
        L(u)=\tfrac12\ell_Q(\lambda/\bar\lambda).
\]
Indeed \(N_{\mathbb F_{Q^2}/\mathbb F_Q}u=-u^2=\lambda_\pi^2/73\). Its coefficient in the complete word is \(\sum_{s\ne\pm1}\phi_Q(s)=H_Q(1)/2=0\). Thus this occurrence of the old Gaussian \(73\)-unit vanishes exactly at the same auxiliary and at every \(p\)-depth. This calculation does not claim that no indirect identity with a unit can exist.

Define \(h(s)=L(1-s)\) for \(s\ne1\), \(h(1)=0\). Let \(\delta_x\) denote the singleton indicator and \(\tau_{-1}f(s)=f(-s)\). The residual kernel is
\[
 k(s)=(\tau_{-1}-1)\{h(s)+\ell_Q(2)\delta_1(s)\}.
\]
For \(s\ne\pm1\) this is \(L((1+s)/(1-s))\). At \(s=1,-1\) the endpoint corrections give zero, since \(h(-1)=\ell_Q(2)\). The original identity is consequently \(m_{1,n}(H_Q)=2\sum_{s\in\mathcal T}\phi_Q(s)k(s)\). This involves all original terms. The element \(-1\) here is the action of the rational \(J\) on the nonsplit-torus parameter. The kernel kills every angular character trivial on \(-1\). Moreover \(h(s^{-1})=h(s)\).

For example the unique quadratic character \(\nu_2\) of \(\mathcal T\) satisfies \(\nu_2(-1)=-1\). Set \(M=(Q+1)/2\), which is odd. The product of \(1-s\) over nonidentity squares is \(M\), while the product over nonsquares is 2. Hence \(\sum_s\nu_2(s)h(s)=\ell_Q(M/2)=-2\ell_Q(2)\). The unnormalized transform of the true corrected kernel at \(\nu_2\) is exactly \(2\ell_Q(2)\). In the Fourier inversion an additional factor \(1/(Q+1)\) occurs; it is an \(n\)-unit.

More generally let \(d\mid Q+1\) and push functions by summing each fiber of the power map \(s\mapsto s^{(Q+1)/d}\) to \(\mu_d\). The pushforward of \(h\) has value \(L(1-\zeta)\) at \(\zeta\ne1\), using \(\prod_{s^{(Q+1)/d}=\zeta}(1-s)=1-\zeta\). Its value at 1 is \(\ell_Q((Q+1)/d)=-\ell_Q(d)\), by taking a derivative after removing \(s=1\). The push of \(k\) is zero for odd \(d\), and for even \(d\) is \((\tau_{-1}-1)\) applied to the push of \(h\) plus \(\ell_Q(2)\delta_1\) inside the parentheses. Thus for every fixed \(d\) its genuine coefficients are same-place reductions of fixed cyclotomic numbers; the weights \(\phi_Q\) and all other surviving components have not been removed.

In particular, unramified-at-\(Q\) ring-class characters over \(F\), including the fixed conductor-two character in the level-1168 candidate, are trivial on the local residue torus and have zero projection in this direct contraction. The quadratic coefficient alone can be nonzero when \(\ell_Q(2)\ne0\), but its pairing with the actual word and the sum of the higher odd angular contributions are not controlled by this identity.


## Direct harmonic calculation on the scalar auxiliary subray

The coincident-root scalar subray, the genuine harmonic edge function with all original old factors, and its first-star evaluation are established in [#84 R26](../../Astra-ShaPair-93e06dda-20261205/results/R26-all-integral-auxiliary-local-tests-preserve-the-original-first-residue-ideal.md), commit 583c47af25bab03d650f97e3f6b2b1f1f8f7240c, section “The scalar subfamily on the original tree”. Its \(V'\) is four times our averaged old vector. Its theorem (4) proves the entire saturated auxiliary-local testing ideal equals \((H_Q)\), also at coincident Satake roots. The first paragraphs recall that common starting point in our normalization. The axis monodromy, integral defect, and relative divisor comparisons below read the original single moment. They do not enlarge that testing ideal; the individual relative integrations need not be toric test periods.

We retain the two old toric lines at 2 and 73, and use the old 3-unit projection \(\phi^{(3)}=\frac14\sum_s\Pi_3(sg_3)\phi\) of the four-square calculation. At every old place it has the required \(\eta^{-1}\) action on Gaussian units, and the full angular sum is still \(H_Q/2\) when the \(Q-1\) off-axis neighbors are counted singly. Write \(\phi(g)\) for its value with variable \(Q\)-component \(g\) and other components equal to the fixed choices. Work in the residue field at a sufficiently large split study prime. We restrict to the already identified eligible subray with original \(E_1\)-Frobenius roots \(r,-r\), \(r^2=-1\); no new global level-raising or density theorem is invoked. In the split \(\Pi_Q\) the residual eigenvalues are now both \(\alpha=a_Q(\Pi)/2\), with \(\alpha^2=\chi_{73}(Q)=-1\).

Identify a vertex of the Bruhat–Tits tree with a homothety class of lattices, written \([g]\). Set
\[
             w([g])=\alpha^{-v_Q(\det g)}\phi(g).
\]
Local spherical invariance and the central character give independence of representatives: multiplying by a scalar of valuation \(k\) changes the determinant exponent by \(2k\) and the form value by \(\chi_{73}(Q)^k\). The adjacency sum is \(\alpha^{-1}a_Q(\Pi)w=2w=(Q+1)w\) in the residue field. Hence \(c(x\to y)=w(y)-w(x)\) is alternating and harmonic at every vertex. This constructs the actual old residual harmonic cochain on the tree, with exactly the original external compact type. Descending by a rational arithmetic subgroup requires its displayed orientation character; we do not assert an integral \(Q\)-new characteristic-zero Hecke eigenclass. Put \(\mu\) for the finitely additive measure on \(\mathbb P^1(\mathbb Q_Q)\) defined by the oriented edge values. Existence follows by subdividing an edge cylinder at its target and using harmonicity; its total mass is zero.

Write \(o\) for the standard vertex, \(c_v\) for the outgoing value towards \(v\in\mathbb P^1(\mathbb F_Q)\), and \(\ell\) for the original mod-\(p\) residue log. Then
\[
 M:=\sum_{v\in\mathbb F_Q^\times}\ell(v)c_v=m_{1,p}(H_Q)/(2\alpha).
\]
Indeed the constant \(w(o)\) contributes zero, since \(\ell(\prod_{v\ne0}v)=\ell(-1)=0\); the off-axis neighbors have determinant valuation one. Also \(\sum_{v\ne0}c_v=0\) by \(H_Q(1)=0\) and \(Q-1=0\bmod p\).

Use the rational Gaussian generator \(\pi\) with \(v_\pi(\pi)=1\) and the split-axis translation \(\gamma=\pi/\bar\pi\in\mathbb Q_Q^\times\), acting on slopes by \(t\mapsto\gamma t\). Left rational invariance transfers the \(Q\)-component of \(\pi\) to its inverse at the other places. The two old torus lines and the averaged third line give the scalar \(\prod_{v\ne Q}\eta_v(\pi)=\eta_Q(\pi)^{-1}=\eta_Q(\pi)\); at spherical places the components are units. The orientation exponent changes by one. Therefore
\[
        c(\gamma e)=\delta c(e),\qquad w(\gamma x)=\delta w(x),\qquad
        \delta=\alpha^{-1}\eta_Q(\pi),\qquad\delta^2=-1.
\]
Harmonicity gives \(c_0=-c_\infty\), since the off-axis mass is zero. The image under \(\gamma\) of the edge from \(o\) towards \(\infty\) is the opposite of the edge from \(o\) towards 0. Thus \(c_0=-\delta c_\infty\). Both are zero and \(w(o)=0\) follows from \(w(\gamma o)=\delta w(o)\). The value and edge derivative vanish along the entire Gaussian apartment. Ordinary untwisted integration over the four successive fundamental annuli has the multiplier \(1+\delta+\delta^2+\delta^3=0\); their individual angular-coordinate shifts change the log by a constant times the zero annulus mass.

There is a comparison with explicit relative multiplicative integrals at the same auxiliary. Let \(\tau\in\mathcal O_{\mathbb Q_{Q^2}}\) have residue \(\tau_0\notin\mathbb F_Q\), where the extension is unramified quadratic. Define \(L(x)=\tfrac12\ell(N_{\mathbb F_{Q^2}/\mathbb F_Q}x)\) and \(L^{\rm ac}(x)=L(\overline{Q^{-v_Q(x)}x})\). For \(x\ne0\) this is a homomorphism, trivial on the uniformizer and principal units. For such \(\tau\) set
\[
 B_\tau=\int_{\mathbb P^1(\mathbb Q_Q)}
          L^{\rm ac}\!\left(\frac{t-\gamma\tau}{t-\tau}\right)d\mu(t),\qquad
 J_\tau=\sum_{v\in\mathbb F_Q^\times}L(v-\tau_0)c_v .
\]
The rational function has neither zero nor pole on this boundary, so the integral is a finite sum of residue-cylinder values; no \(p\)-adic analytic integration result is needed. For \(v_Q(t)<0\), including infinity, the residue of the ratio is one. On \(t\bmod Q=v\ne0\) the angular log is \(\ell(v)-L(v-\tau_0)\). On \(Q\mathbb Z_Q=\gamma\mathbb Z_Q\) write \(t=\gamma y\). The integrand becomes the constant \(L^{\rm ac}(\gamma)-L(-\tau_0)\) plus \(L(\bar y-\tau_0)\). This disk has mass \(c_0=0\) and \(\mu(\gamma A)=\delta\mu(A)\). Since its subdisk in \(\bar y=0\) also contributes a multiple of \(c_0\) after the substitution, one obtains exactly
\[
                    B_\tau=M+(\delta-1)J_\tau.
\]
In particular the conventional basepoint-independence of an invariant period cannot be imposed; \(\delta-1\) is a unit. For a full four-step translate the relative log is a sum of the four consecutive step logs and change of variable gives \(B_{\gamma^4,\tau}=(1+\delta+\delta^2+\delta^3)B_\tau=0\). Equivalently \(H^1(\langle\gamma\rangle,\mathbf F_p(\delta))=0\).

The extra term can be removed by an actual finite relative divisor with unit normalization:
\[
               M=\frac1Q\sum_{k\in\mathbb F_Q}B_{\tau+k}.
\]
Choose any integral lifts of the \(k\)'s. Indeed for every \(v\in\mathbb F_Q\) the product \(\prod_k(v-\tau_0-k)=\tau_0-\tau_0^Q\) is independent of \(v\), so \(\sum_kJ_{\tau+k}=0\) by zero off-axis mass. The distinct endpoint residues in this formula number \(Q\). For the two actual eigenpoints \(\tau_0=u,-u\) of \(J=\lambda j\), Frobenius interchanges them; \(L(v-u)=L(v+u)\), so their individual \(B\)-values agree. This pair of fixed CM endpoints does not effect the preceding additive average. The calculation identifies the extra term and its exact relative cancellation. It neither proves nonvanishing of the full relative integral nor realizes it as the reduction of a fixed-conductor Stark unit.

There is also an exact integral defect behind this residual construction. Write the original primary Gaussian Frobenius as \(\pi=x+iy\), \(Q=x^2+y^2\). The old signs on our ray give \(\xi(\pi)=-\xi(\bar\pi)=s\in\{1,-1\}\), hence \(a_Q(\Pi)=2si y\). On the scalar subray \(x=0\bmod p\), \(y=\sigma\bmod p\) for a unique \(\sigma\in\{1,-1\}\). Choose the honest Gaussian unit \(\alpha_0=s\sigma i\), lifting the residual \(\alpha\). It satisfies \(\alpha_0^2=\chi_{73}(Q)\) identically. The centrally normalized integral vertex function then satisfies
\[
       (Q+1-A)w=D_Q w,\qquad D_Q=Q+1-2\sigma y=N(\pi-\sigma i).
\]
Consequently its gradient is harmonic integrally modulo the rational integer \(D_Q\). Already \(p^2\mid D_Q\), and more generally \(\pi\equiv\sigma i\bmod p^a\mathbb Z[i]\) gives \(p^{2a}\mid D_Q\). This integral assertion does not extend the group logarithm past the exponent supplied by \(Q-1\). The four-step cancellation remains exact, since the orientation character still has square \(-1\).

There is an explicit single rational function with the complete mean. Put \(P_Q(X)=(X^Q-X)^2+73\in\mathbb Z[X]\) and \(R_Q(X)=\gamma^{2Q}P_Q(X/\gamma)/P_Q(X)\in K(X)\). The polynomial has no zero on the rational \(Q\)-adic boundary: its reduction is 73 at every rational residue, and its leading term dominates at infinity. Its \(2Q\) roots have simple residues in \(\mathbb F_{Q^2}\); indeed \(X^Q-X=\pm\sqrt{-73}\) gives two distinct trace-zero additive fibers. For boundary residue valuation \(<0\), \(R_Q\) has angular residue one. For valuation zero this residue is \(v^{2Q}/73\); the constant has zero total off-axis mass. For \(t=\gamma y\), \(y\in\mathbb Z_Q\), both \(P_Q(y)\) and \(P_Q(\gamma y)\) reduce to 73, so the logarithm is constant on that zero-mass disk. Thus
\[
           \int L^{\rm ac}(R_Q(t))\,d\mu(t)=2QM.
\]
The divisor is principal over \(K\) and employs the same \(Q\) at every stage. Its degree depends on \(Q\); no comparison to a fixed global unit, or to a local test outside the ideal of #84 R26, follows.
