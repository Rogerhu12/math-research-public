# The ordinary Artin–Schreier spectral curve and the exact factorial content of the original theta Hankel determinants

Let \(E:y^2=x^3+1,\ D=d/dz,\ dz=dx/(2y)\), and \(C=\sigma^{90}P_{225}(x^3)\). Put \(h_n=D^nC(0)\). Take a sufficiently large split prime \(q\), a place \(\pi\mid q\) of \(K=\mathbf Q(\sqrt{-3})\), and \(k=\overline{\mathbf F}_q\). All finite algebra calculations here take place at the good ordinary fibre. The additive moment is the one for the entire section \(C\), including the connected Euler term. We first identify its first spectral cover intrinsically and then compute a characteristic-zero determinant at every depth.

## The connected unramified spectral cover

Put \(B=(-1,0),\ x_*(z)=x(z+B)\).
In the reduced frame \(\Sigma=S_B\) of [the integral Toda sections](2026-12-10-the-integral-toda-sections-their-full-inert-frobenius-return-and-the-centered-smith-form.md) one has
\[
      P_*=C/\Sigma^{90}=P_{225}(x^3)/(x+1)^{45}.
\]
Thus \(P_*\) is a section of \(\mathcal O(90[-B])\) in the rational-function convention. To compute centered moments at a point use the formal symbol \(u\) with \(Du=-90x_*\), set \(A=D+u\), and put \(L(T^n)=(A^nP_*)|_{u=0}\). At \(O\) this gives \(h_n\bmod q\), since \(\Sigma(0)=1,\ D\Sigma(0)=0\).

Write \(a\in\mathbf F_q^\times\) for the constant defined by \(D^q=aD\) on \(k(E)\). Indeed \(D^q\) is a translation-invariant derivation and its coefficient is nonzero by ordinarity. One has
\[
    D^{q-1}x_*=a x_*.
\]
The derivative of the difference vanishes, so it is a \(q\)-th power in the function field. Its sole possible pole, at \(-B\), has order at most \(q+1\); a \(q\)-th root with a single pole of order one is impossible on an elliptic curve. The difference is therefore constant. In the coordinate centered at \(-B\), rotation by a primitive sixth root scales both terms with the same nontrivial weight since \(6\mid q-1\). The constant vanishes.

Let \(\eta=-90D^{q-2}x_*\). The equation
\[
                     X^q-aX=\eta                                      \tag{1}
\]
defines a connected unramified cover \(\pi_1:E'\to E\) of degree \(q\). To verify the claim at the only possible pole, use the parameter \(t=-x_*/y_*\) at \(-B\). Its leading term is \(z+B\) in a local additive coordinate, and \(Dt=1+O(t^6),\ x_*=t^{-2}+O(t^4)\). The leading coefficient of \(D^{q-2}x_*\) at order \(-q\) is \((-1)^{q-2}(q-1)!=1\) modulo \(q\). Since \(D\eta=-90a x_*\), its principal part is exactly
\[
               -90t^{-q}+90a t^{-1}=(-90/t)^q-a(-90/t).
\]
In fact subtracting the displayed principal part removes the term of order \(-q\) and leaves a function whose derivative is regular. No negative order strictly smaller than \(q\) can survive. Thus changing \(X\) by \(90/t\) gives a regular Artin–Schreier equation with unit derivative. Conversely a rational solution of (1) would have one simple pole at \(-B\), which is impossible. Over \(k\) the group of translations of a geometric fibre is the constant group \(\lambda\mathbf F_q,\ \lambda^{q-1}=a\). Its prime order proves connectedness. The projective smooth cover has genus one. With the lift \((O,0)\) as origin it is an étale isogeny; here \(\eta(O)=0\) by evenness of \(x_*\) at \(O\).

On \(E'\) one has \(DX=90x_*\). The twisted derivative \(\nabla=D-X\) acts regularly on \(\pi_1^*\mathcal O(90[-B])\): the polar term of \(-X\) is \(90/t\), which cancels the logarithmic derivative of the local generator \(t^{-90}\). On all rational sections
\[
                          \nabla^q=a\nabla .                           \tag{2}
\]
Indeed \(D^q=aD\) extends over the separable function-field extension, and in the \(q\)-th power of \(D-X\) the multiplication part is \((-X)^q+D^{q-1}(-X)\). The last derivative is \(\eta\); (1) gives (2).

The following is a nonzero global horizontal section:
\[
              f=\left(1-a^{-1}\nabla^{q-1}\right)\pi_1^*P_* .         \tag{3}
\]
The \(q\) deck translates of \(f\) sum to \(\pi_1^*P_*\), by the polynomial identity \(\sum_{j\in\mathbf F_q}(1-(Z-j\lambda)^{q-1}/a)=1\). Each zero of \(f\), including in the chart of \(-B\), has multiplicity divisible by \(q\): in a regular line frame a horizontal scalar satisfies \(Df_0=c f_0\) with \(c\) regular and \(D\) a nowhere-zero vector field. Thus (3) has at most ninety distinct geometric zeros on the *entire* cover. On a geometric fibre, the spectral mass at a label \(X_0\) is \(f(P,X_0)\). In fact \(D(-X)=-90x_*\) is exactly the centered-symbol rule. Translation of the starting symbol to \(-X_0\) gives the idempotent with the other \(q-1\) labels as roots. Alternatively, on symbols \(A^q-aA\) is multiplication by \(u^q-au+\eta\), which is horizontal because \(D\eta=-90a x_*\); evaluating powers at \(u=0\) proves that \(L\) factors through (1). At \(O\) the idempotents have the familiar form \(1-(T-j\lambda)^{q-1}/a\). This realizes the finite differential calculation on a proper spectral curve.

## All additive cylinders for the original numerator

For the full ordinary measure \(\mu_C\) use its integral Igusa normalization, so that \(\int x^n\,d\mu_C=\Omega_q^n h_n\) with \(\Omega_q\) a unit. For \(N=q^s,\ s\ge1\), the [opposite-ray Fourier transform, (2), (9), and the model norm calculation](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) gives
\[
             \mu_C(j+N\mathbf Z_q)
                = (\eta_C/\bar\pi)^s C_{\bar\pi}(Q'_{s,j}).
\]
The marking \(j\mapsto Q'_{s,j}\) is an isomorphism of finite groups onto \(E[\bar\pi^s]\), and the right side is a unit exactly when the reduced section is nonzero at this étale point. For this target the exceptional residue class can be determined exactly. Its [six-factor divisor, (2)](2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md) is
\[
 E[3\delta]+2E[2\delta]+E[5]+E[2+3\omega]+E[2+3\omega^2].
\]
Every one of these is a prime-to-\(q\) subgroup, whereas the \(Q'_{s,j}\) have \(q\)-power order, preserved by reduction. Thus precisely the class \(j=0\) has zero mass, with equality already in characteristic zero. Every other class has unit mass, including nonzero labels divisible by \(q\). This determines the original fibre of (3) at depth one after rescaling its moment variable by the Igusa unit.

## A prescribed nonzero minor with an exact local valuation

Put \(m=N-1\). For the *same* characteristic-zero principal Hankel determinant of the original \(h_n\) one has
\[
 \boxed{\displaystyle
 v_q\det(h_{i+j})_{0\le i,j<m}
       =2\sum_{i=0}^{m-1}v_q(i!).}                                  \tag{4}
\]
The normalized Gram array pairs \(\binom{x}{i}\) with \(\binom{x}{j}\) under \(\mu_C\). It is integral. For \(i<N\), the binomial polynomial reduced modulo \(q\) depends only on the input modulo \(N\), by \((1+T)^N\equiv1+T^N\bmod q\) and continuity. Restricting this evaluation matrix to the representatives \(1,\ldots,N-1\) gives a square matrix with determinant one: the determinant in consecutive integer arguments is the Vandermonde divided by \(\prod_{i<m}i!\). All masses on these representatives are units and the excluded mass is zero. Hence the normalized Gram determinant is a unit. The leading coefficients of the binomial polynomials are \(1/i!\), and the Igusa factors on the rows and columns are units, proving (4). With \(N\) rows and columns the normalized Gram array instead has residue rank exactly \(N-1\), by the full triangular Pascal evaluation at \(0,\ldots,N-1\).

For the six-step arrays \(H_k(b)=\det(h_{6(i+j+b)})_{0\le i,j<k}\), take \(k=(q^s-1)/6\). Equation (2) of the integral Toda calculation gives
\[
        v_q H_k(0)+5v_q H_k(1)=2\sum_{i<6k}v_q(i!).
\]
In particular both blocks are characteristic-zero nonzero for every such \(q,s\). At \(s=1\) both are \(q\)-units. This computes the factorial contribution at one place of the actual rational minors. The unit additive masses are summed with further weights in the native logarithmic derivative; (4) does not determine that weighted sum.