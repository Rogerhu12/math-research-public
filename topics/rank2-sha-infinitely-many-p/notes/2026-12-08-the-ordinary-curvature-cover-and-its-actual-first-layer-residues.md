# The ordinary curvature cover and its actual first-layer residues

We use the [full logarithmic moment](2026-12-08-the-entire-physical-logarithmic-moment-on-the-first-etale-kernel.md) and the fixed normalization of [the first-layer division function](2026-12-08-the-physical-first-derivative-on-one-etale-kernel-and-the-two-old-residue-points.md). Thus \(E:y^2=x^3+1,\ Z=(-1,0),\ d=288,\ f(P)=P_1(Z+P),\ s_1=S^d f\). The positive-density old ray is \(p=\pi V,\ V=\bar\pi,\ \pi,V\equiv1\bmod576\). Reduction is always at the physical prime \((\pi)\), where \([\pi]\) is Frobenius and \([V]\) is étale. A finite number of primes in the denominators of the old frame is omitted. Write \(H\) for the Hasse invariant in the fixed Néron frame, and \(\alpha=V\bmod\pi\in\mathbf F_p^\times\). Then \(D^p=H D,\ H=\alpha\). Indeed the ordinary Cartier–Manin trace on the good elliptic curve over \(\mathbf F_p\) gives \(H\equiv a_p\bmod p\), and its Frobenius is \(\pi\), with \(a_p=\pi+V\). Alternatively the ordinary multiplicative coordinate \(P(T)\) of the two original measures has \(H=\bar\Omega_*^{\,1-p}\). The distinction between the variable \(y\) below and the Weierstrass \(y\)-coordinate is important: we write \(Y\) for the extra affine variable.

Let \(B(P)=D^{p-2}x(P+Z)\) in the special fiber. One has \(DB=Hx(P+Z)\). Indeed \(D(D^{p-1}x-Hx)=0\), and the pole order of \(D^{p-1}x-Hx\) at the origin is at most \(p+1<2p\). This function is a \(p\)-th power over the perfect constant field. A nonconstant rational function on an elliptic curve with just one pole has order at least two there, so this \(p\)-th power must be constant. The nontrivial \(\mu_6\)-weight of \(x\) when \(p\equiv1\bmod6\) kills the constant. Translation gives the stated identity. The principal term of \(D^{p-2}x\) has order \(p\) and nonzero coefficient, since its factorial is \((p-1)!\).

## The curvature divisor is the original étale isogeny

Set \(\partial=D-x(P+Z)\partial_Y,\ \nabla=\partial+dY\). Then
\[
 \partial^p=H\partial,\qquad
 \nabla^p-H\nabla=d\,K(P,Y),\qquad K=Y^p-HY-B(P).
 \tag{1}
\]
The first equality follows on base functions from \(D^p=HD\), and on \(Y\) from the identity for \(DB\). The characteristic-\(p\) rank-one connection formula
\((\partial+a)^p=\partial^p+a^p+\partial^{p-1}a\) with \(a=dY\) proves the second equality. In particular \(\partial K=0\). Reducing the fixed Euler resolvent of the preceding note coefficient by coefficient at \(Y=\infty\) now gives
\[
        \overline{R_f}(P,Y)=\frac{N(P,Y)}{K(P,Y)},\qquad
        N=(\nabla^{p-1}-H)f .
 \tag{2}
\]
Indeed \(\nabla R_f=df\) is solved by the displayed expression since \(K\) is horizontal, and this equation determines the formal inverse uniquely among series starting at order \(Y^{-1}\). Its integral coefficients follow independently from the fixed recurrence of the preceding note. No division by the characteristic in the logarithmic primitive is used in (2).

The normalization of the curve \(K=0\) maps to \(E\) by exactly the original Verschiebung. More precisely, let \(G(Q)=g_V(Q+Z)\), \(g_V=D\log(\sigma(Vz)/\sigma(z)^p)\). In the following function-field description \(G\) denotes its good reduction. The parametrization is
\[
              Q\longmapsto \big([V]Q,\ G(Q)/\alpha\big).
 \tag{3}
\]
To check it, \(DG=-\alpha^2 x([V]Q+Z)\), by differentiating the division identity before reduction. Translation by any \(T\in\ker[V]\) sends \(G\) to \(G+\bar h_T\), where \(h_T=-p\,a(T)\) at \(T\ne O\), \(h_O=0\). As proved in the [finite residue formula](2026-12-08-the-physical-first-derivative-on-one-etale-kernel-and-the-two-old-residue-points.md), \(T\mapsto\bar h_T\) is a nonzero additive character and \(\bar h_T^p=H\bar h_T\). These last identities also follow from the étale degree \(p\), the addition formula for reduced zeta, and Frobenius acting as \([\pi]\) on \(T\), where the scalar on the opposite étale component is \(\pi\bmod V\); its rational residue is \(\alpha\) by conjugation.

Pull \(K\) back by (3). It is invariant under all translations by \(\ker[V]\) and has derivative zero. On the quotient \(E\) it has no possible pole except at \(Z\), of order at most \(p\), because the simple poles of \(G\) are at \(Z+\ker[V]\) and \(B\) has a single pole of order \(p\). Since \([V]\) is étale, the descended function also has derivative zero. Its \(p\)-th root would have at most one simple pole, so it is constant. Both \(G\) and \(B\) are odd in their point variable (translation by the two-torsion \(Z\) preserves oddness); thus this constant is zero. Finally \(\bar h_T/\alpha\) runs over all \(p\) distinct translations of the root \(G/\alpha\), proving that it generates the entire degree-\(p\) function-field extension of \([V]\). This proves (3), including connectedness and the behavior at infinity after normalization. In particular the total curvature divisor here is an everywhere étale elliptic cover even though its displayed affine equation has a pole over \(Z\).

## The numerator and the residues, with the old section retained

For \(a=\pi,V\), put \(G_a(Q)=S(aq)^d/S(q)^{dp}\) as in the division formula. Its divisor is \(d[a]^*[Z]-dp[Z]\), its value at \(O\) is 1, and \(D\log G_V=dG\). At either horizontal or vertical point these are statements about the original algebraic rational function with its given rigidification. The vertical order on the unique component of the good model is zero, since near \(O\) there are no horizontal zeros or poles and its value there is 1. Consequently \(\bar G_\pi=1\): the special-fiber divisor is zero since \([\pi]\) is Frobenius and \(Z\) is fixed, and \(O\) sets the constant. The special-fiber \(G_V\) is generally nonconstant.

On (3) the derivation \(\partial\) becomes \(\alpha^{-1}D\), and \(\nabla\) becomes \(\alpha^{-1}\bar G_V^{-1}D\bar G_V\) acting by conjugation. Hence
\[
 N\big([V]Q,G(Q)/\alpha\big)
       =\bar G_V(Q)^{-1}(D^{p-1}-H)
                        \big(\bar G_V(Q) f([V]Q)\big)
       =-\frac{f(Q)^p}{\bar G_V(Q)} .
 \tag{4}
\]
Here is the proof of the last equality, including its scalar. Multiply in the origin formal disk by the unit \(S(q)^{dp}\). Its reduction is a \(p\)-th power and has derivative zero, and it converts the function in the middle into the complete old theta section \(s_1(Vq)\). In the physical multiplicative coordinate \(D=\bar\Omega_*^{-1}(1+T)\,d/dT\). On a bounded Amice transform, \(H^{-1}D^{p-1}\) is reduction of the projection to \(\mathbf Z_p^\times\): this follows by integrating \(x^{p-1}\), and \(V\) is a unit so scaling by \(V\) preserves this partition. The nonunit part of \(s_1(Vq)\) is **exactly** \(V^{-1}s_1(\pi q)\) in characteristic zero by the unshifted full-germ Euler identity (8) of the [Fourier duality theorem](2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md). Thus \(D^{p-1}-H\) gives \(-H\alpha^{-1}\bar s_1(\pi q)\). Divide back by \(S(q)^{dp}\) and use \(H=\alpha,\bar G_\pi=1,\ f([\pi]Q)=f(Q)^p\); the last identity uses the original rational real row with the rational old \(Z\) and Frobenius. These formal equalities at the nonsingular origin imply (4) in the rational function field.

It follows that the vertical residue of the **fixed** differential \(\bar R_f(P,Y)\,dY\), along the irreducible divisor \(K=0\) with \(P\) held fixed, is the nonzero rational function
\[
             {\rm Res}_{K=0}(\bar R_f\,dY)
                   ={f(Q)^p\over H\,\bar G_V(Q)} .
 \tag{5}
\]
Indeed \(K_Y=-H\). At \(P=O\) the sheets are \(Q\in E[V]\), with \(Y_Q=G(Q)/\alpha\). For \(Q\ne O\), (5) equals \(\bar b_Q^p\) exactly. To see the rigidification, write \(b_Q=V^{-1}s_{\rm rig}(Q)f(Q)\). The torsion multiplication formula gives \(s_{\rm rig}(Q)^p=1/G_V(Q)\) in characteristic zero. At \(O\), (5) gives zero, as does \(b_O\). Thus as a rational differential on this actual \(Y\)-line one has the full partial fraction identity
\[
       \bar R_f(O,Y)\,dY =
         \sum_{Q\in E[V]-\{O\}}\bar b_Q^p\,
                         {dY\over Y-G(Q)/\alpha}.
 \tag{6}
\]
There is no polynomial part: the numerator of (2) has degree at most \(p-1\), and the denominator has degree \(p\). The section is regular at \(O\), the fiber is reduced, and its \(p-1\) indicated residues are individually nonzero. Their sum is zero by the original exact mass relation. In the function field, (5) has a zero of order \(6p\) at \(Q=O\) since \(f\) has order six and \(G_V(O)=1\).

## The trace as a difference of one fixed Laurent germ

In characteristic zero set \(F(Y)=\mathcal L_f(O,Y)\), using (6) of the [full logarithmic moment](2026-12-08-the-entire-physical-logarithmic-moment-on-the-first-etale-kernel.md). Since \(f(O)=0\) it has no logarithmic term, and belongs to \(Y^{-1}K[[Y^{-1}]]\). For every \(Q\in E[V]\) let \(e_Q=s_{\rm rig}(Q)/V\), in particular \(e_O=V^{-1}\). The division formula \(G(Q)=V a([V]Q+Z)-p a(Q+Z)\) gives the induced change of enhanced coordinate at the entire fiber:
\[
       Y_Q^{\rm lift}=\big(Y-G(Q)/V\big)/\pi .
\]
At \(Y=0\) this is the original value \(a(Q+Z)\). Since \(G(O)=0\), the origin maps to \(Y/\pi\).

The complete nonzero-cell trace is the following Frobenius difference as a germ at infinity:
\[
 \mathcal A(Y)=\sum_{Q\ne O}e_Q\,\mathcal L_f(Q,Y_Q^{\rm lift})
          = F(Y/V)-V^{-1}F(Y/\pi).
 \tag{7}
\]
For a proof put \(c=d\Omega_*Y/V\). Integrate \(\log_p(c+x)\) against the original bounded measure for \(|Y|_p>1\). Its expansion at each coset about the mean-frame point \(c+t_Q=(d\pi\Omega_*/V)Y_Q^{\rm lift}\) is uniform. The centered moments (3) of the logarithmic-moment note apply there, in their undivided form \(e_Q C_j(Q)\epsilon^j\), also when \(Q=O\) and \(f(O)=0\). The integral over the full measure is \(F(Y/V)\), since its original moments are \(\Omega_*^j C_j(O)\) and its mass is zero. Its contribution over the zero coset is \(V^{-1}F(Y/\pi)\) by the complete Euler identity, or by its centered moments just given. The constants from \(\log_p(d\pi\Omega_*/V)\) sum to zero on the nonzero cosets. These expansions prove (7) at infinity, including the intact zero-coset germ although its mass was zero.

For \(|Y|_p<1\), every \(Q\ne O\) has \(v_p(Y_Q^{\rm lift})=-1\); the left side of (7) is well defined there with the unit logarithm extended by \(\log_p p=0\). It is the integral of \(\log_p(c+x)\) against the unit restriction, by the same expansion uniformly on each coset. A different branch only adds a constant times its zero mass. Its value is
\[
               \mathcal A(0)=\log_p(1+p)\,H_1'(0).
 \tag{8}
\]
Equations (7)–(8) specify both disks by one integral. They do not assert convergence of the two Laurent series on the right of (7) at \(Y=0\). Even the fixed specialized characteristic-zero series \(F(Y)\) is nonalgebraic over \(\mathbf C(Y)\). Otherwise its Laurent expansion at infinity would converge complex analytically on some exterior disk, so \(|C_j(O)|\le A^{j+1}\) for some fixed \(A\) after absorbing \(j d^j\). Its exponential generating series is \(s_1(z)\) since the old centered \(a(Z)\) vanishes. This would make \(s_1\) of exponential type. The nonzero degree-\(288\) theta section instead has positively many zeros per lattice cell, giving a quadratic lower bound for the number of zeros in complex disks. Jensen's formula for an entire function of exponential type gives a linear upper bound (factor off the fixed origin zero first), a contradiction.

At first-digit precision it is also possible to combine both terms of (5) of the logarithmic-moment note into logarithms of algebraic units alone. Define
\[
 B_Q=G(Q)-\frac p d D\log f(Q),\qquad
 \overline{H'_1(0)}=\sum_{Q\ne O}\bar b_Q\,
                           \overline{\log_p B_Q/p}.
 \tag{9}
\]
Here \(B_Q/G(Q)\in1+p\mathcal O\), so the logarithm expansion proves (9) without changing any coefficient. There is a direct origin for this unit. The true six-kernel factorization of the degree-\(72\) row in the [division-function supplement](2026-12-08-the-six-cm-kernels-of-the-complete-rank-two-section-and-the-norm-of-the-physical-cell-ratios.md) pulls back by \([2]\) to the common row \(s_1\) on degree \(288\). Thus its six factors have arguments \(\gamma z\) with \(\gamma\) twice each of \(\delta,2\delta,4,\delta^3,2+\delta,2-\delta\), and \(\sum_\gamma N\gamma=d\). Taking the reduced logarithmic derivative of the original product gives the exact identity
\[
 B_Q=\frac1d\sum_\gamma \gamma\,h_{[\gamma]Q},
                \qquad  h_T=-p\,a(T).
 \tag{10}
\]
Indeed \(D\log f(Q)+d a(Q+Z)\) is \(\sum_\gamma\gamma a(\gamma Q)\): the linear terms in \(\bar Q/A_\Lambda\) cancel because the norms add to \(d\), and the shift by \(Z\) in \(S\) was rigidified. All \(\gamma\) are units on the selected \(p\)-kernels, so these are the six honest division constants from the main note; \(B_{uQ}=u^{-1}B_Q\) for \(u\in\mu_6\). In particular the rational numerator in (5) yields the original weight vector in (9), now paired with a fixed-six-multiplier construction on that same étale kernel. Equation (9) determines a reduction, not the valuation of its possible cancellation. Formula (8) keeps the full higher characteristic-zero correction. The one specified arithmetic pairing has not been shown nonzero at infinitely many physical places.

## A genuine nonzero algebraic logarithmic form for the first physical digit

There is a characteristic-zero nonvanishing statement for the finite linear form in (9). For every sufficiently large study prime,
\[
                 \mathcal B_p=\sum_{Q\in E[V]-\{O\}} b_Q\log_\pi B_Q
                         \ \ne 0,\qquad
                 \log_p(1+p)H_1'(0)\equiv\mathcal B_p\pmod {p^2}.
 \tag{11}
\]
All the logarithms in the nonvanishing assertion use the *physical* place. The opposite place enters only to prove that a global tensor is nonzero. In particular (11) by itself does not exclude \(\mathcal B_p\in p^2\).

Here are the integral opposite-place computations. Put \(e=p-1\), let \(q\) be a generator of \(E[V]\), and for this paragraph take the completion at \(V\). At this place the entire subgroup is connected. Its primitive division parameter has valuation \(1/e\). The extension it generates has tame inertia of order \(e\), by the height-one Lubin–Tate description, or the Eisenstein equation of degree \(e\) for any unit multiple of the Lubin–Tate uniformizer. Consequently \({\rm Gal}(K(E[V])/K)=\mathbf F_p^\times\), since the full possible scalar group already occurs on this inertia. Write \(s\) for any integral parameter with \(ds(O)=\omega(O)\), and choose
\[
        w(s)=e^{-1}\sum_{\lambda\in\mu_e}\lambda^{-1}[\lambda](s).
\]
The \(\mathbf Z_p\)-action on the height-one formal group defines the terms, including Teichmüller scalars \(\lambda\); the displayed sum means the ordinary sum of their parameter power series. The resulting series is integral, has derivative 1 and satisfies \(w([\lambda]P)=\lambda w(P)\). The elliptic logarithm in this coordinate is \(z=w+O(w^p)\) as a characteristic-zero series, since its \(\mu_e\)-weight is one. As usual, this truncated comparison is not an assertion that the elliptic logarithm of \(q\) is a nonzero number. Setting \(w_q=w(q)\), one has \(w([u]q)=\omega(u)w_q\) for every \(u\in\mathbf F_p^\times\), because \([u]\) and its \(\mathbf Z_p\)-Teichmüller lift act identically on \(E[V]\).

Use the **opposite** integral theta germ \(S_{V}^d f\), whose logarithmic-coordinate Taylor coefficients are the given characteristic-zero coefficients of \(s_1\). Its first two nonzero homogeneous terms are
\[
            s_1(z)=c_6 z^6(1+c z^6+O(z^{12})),\qquad c_6 c\ne0 .
\]
Here the six-kernel factorization gives the exact order six, and the nonzero twelfth coefficient follows from the [calibrated value at twelve](../results/R1376-an-exact-weight-twenty-six-central-value-and-the-usual-thirteen-primary-group.md) together with the fixed unary square formula of R1397. Equivalently the source and normalization are the same low absolute nonzero rows used in R1398 and R1401. These are fixed algebraic constants; their nonunit primes may be omitted. For \(p>13\) sufficiently large, switching between \(z\) and \(w\) does not change these two displayed terms. The integral series itself, not an evaluation of its logarithmic-coordinate series, is evaluated at \(q\).

At this place the opposite rigidifier is the actual value of this integral theta series on the connected kernel: \(b_{[u]q}=V^{-1}s_{1,V}([u]q)\). The full Weyl-germ comparison giving (3) of the preceding note, now on this connected side, also identifies the *logarithmic derivative*:
\[
           B_{[u]q}=-\frac p d D\log s_{1,V}([u]q).
 \tag{12}
\]
Indeed the linear term of the reduced Weyl translate equals \(D\log f+d a(Q+Z)\), and the two terms are \(-d B_Q/p\) by (1),(9). This deals with both the actual reduced linear phase and the ordinary sigma normalization. The invariant derivative in the \(w\)-parameter has unit multiplier \(1+O(w^{p-1})\) with integral coefficients. Using \(s_{1,V}(w)=c_6w^6\) times an integral unit therefore gives
\[
     \frac{B_{[u]q}w([u]q)}{-6p/d}
          =1+c\,\omega(u)^6w_q^6+O(w_q^7)
\]
where the power-series remainder is integral before evaluation. For the \(V\)-adic logarithm this same leading term survives: for \(j\ge2\) one has \(6j/e-v_p(j)>6/e\), since \(v_p(j)\le(j-1)/(p-1)\). In the sum against \(\omega(u)^{-6}\), the logarithms of the common scalar \(-6p/d\) and of \(w([u]q)=\omega(u)w_q\) cancel independently of the uniformizer branch. Orthogonality and \(e\) being a unit give
\[
 \sum_{u}\omega(u)^{-6}b_{[u]q}\ne0,\qquad
 \sum_{u}\omega(u)^{-6}\log_V B_{[u]q}\ne0 .                         \tag{13}
\]
Their leading terms are \(e c_6w_q^6/V\) and \(e c w_q^6\), respectively. The identity (10) sends a rotation \(u_0\in\mu_6\) to \(B_{[u_0]Q}=u_0^{-1}B_Q\); in the multiplicative group tensored with \(\mathbf Q\) this is the same class. The cell \(b_{[u_0]Q}=b_Q\) since the whole old section is \(\mu_6\)-invariant and the opposite connected evaluation is equivariant. Thus (13) detects a faithful character of the cyclic quotient \(C=\mathbf F_p^\times/\mu_6\), of order \(e/6>1\).

To relate the two Fourier orientations, consider the finite-dimensional **abstract rational** \(C\)-module \(M\) spanned by the classes \([B_{[u]q}]\) in \(K(E[V])^\times\otimes_\mathbf Z\mathbf Q\). The second inequality of (13) implies the faithful rational character summand of \([B_q]\) is nonzero: otherwise every evaluation of its faithful Fourier vectors, in particular its independent \(V\)-adic logarithm, would vanish. A cyclic rational module for a cyclic group of order \(m\) has only one rational irreducible representation on which the characters have order \(m\), namely \(\mathbf Q(\mu_m)\). In that summand the cyclic vector has nonzero projection to **every** primitive complex character, by extending scalars from \(\mathbf Q\). This argument does not assert that a chosen place of \(K\) is fixed under a cyclotomic automorphism. The first inequality of (13) gives a nonzero algebraic Fourier scalar of the original cell at one such character. Taking the inverse character component on \(M\) therefore shows that
\[
              \sum_{Q\ne O} b_Q\otimes[B_Q]
                    \ \ne0\quad\hbox{in }\overline{\mathbf Q}
                               \otimes_\mathbf Q M .
\]
Finally each \(B_Q\) is a unit at the *physical* place \(\pi\), by (9). On \(M\) the physical logarithm is injective over \(\mathbf Q\): any multiplicative relation with zero logarithm can be cleared of rational exponents, and the kernel of the logarithm on the units of a finite extension of \(\mathbf Q_p\) is its torsion. Baker–Brumer applied to a multiplicative basis then gives linear independence of its physical logarithms over the embedded algebraic numbers. It does not require that the \(B_Q\) be units at every other place. The tensor inequality proves the first assertion of (11); its congruence is exactly (9) and the integral tail bound. A uniform upper bound of one on \(v_\pi(\mathcal B_p)\) for infinitely many \(p\), or control of cancellation with the full second and higher terms when that valuation is larger, remains an arithmetic question.