# The complete ordinary Frobenius return of the original Toda section on the whole elliptic curve

Keep the original degree-ninety section \(C=\sigma^{90}P_{225}(x^3)\) on \(E:y^2=x^3+1\), \(F_m=\det(D^{i+j}C)_{i,j<m}/\sigma^{90m}\), \(B=(-1,0)\), \(\Sigma=S_B\), \(x_*(z)=x(z+B)\), and \(P_*=C/\Sigma^{90}\). Let \(q=\pi b\) be a sufficiently large split prime, \(b=\bar\pi\), choosing \(\pi\) as the arithmetic CM Frobenius. Reduce at the connected prime \((\pi)\). Define \(\eta_C(b)\) by the actual normalized connected trace \(W_{90}(b)C=\eta_C(b)C\); it is the scalar in the cylinder formula \(\kappa=\eta_C(b)/b\). Over the entire good special fibre one has the rational-function identity
\[
       F_q=(-1)^{(q+1)/2}\,\bar a\,\bar\kappa\, P_{225}(x^3)^q,\qquad
       F_m=0\quad(m>q),                                                \tag{1}
\]
where \(D^q=\bar aD\) and bars mean specialization at \((\pi)\). In this Frobenius normalization the Hasse coefficient \(\bar a\) is \(b\bmod\pi\). Thus the scalar is the signed reduction of the true old eigenvalue. Together with the [inert return at \(q^2\)](2026-12-10-the-integral-toda-sections-their-full-inert-frobenius-return-and-the-centered-smith-form.md) this computes the maximal generically nonsingular Toda determinant at both reduction types.

## The original horizontal projection

Use the [ordinary spectral equation](2026-12-10-the-ordinary-artin-schreier-spectral-curve-and-the-exact-factorial-content-of-the-original-theta-hankel-determinants.md)
\[
 X^q-\bar a X=\eta,\qquad \eta=-90D^{q-2}x_* .
\]
Its cover is connected, unramified and of prime degree. Write \(w\) for the coordinate on another copy of \(E\), set \(z=[b]w\), and define the following actual rational section in characteristic zero:
\[
 H(w)=\frac{C(\pi w)}{\Sigma(bw)^{90}}
      =\left(\frac{\psi_\pi(w)}{\psi_b(w)}\right)^{90}
        \frac{P_{225}(x([\pi]w)^3)}{(x([b]w)+1)^{45}} .               \tag{2}
\]
The second equality accounts for the equal-norm pullback rigidification, using \(\Sigma^2=\sigma^2(x+1)\). In the special fibre \(\psi_b\) is primitive with its indicated étale kernel. The function \(\psi_\pi=\pi\prod_{T/\{\pm1\}}(x-x_T)\) reduces to a nonzero constant \(c_\pi\): in the connected kernel each nonzero point has \(v_\pi(x_T)=-2/(q-1)\) by height one, so after multiplication by \(\pi\) just the constant term is a unit. Moreover \(c_\pi^6=1\). Indeed at \(P=(0,1)\), the two compositions for \(\psi_{2\pi}(P)\) in [the complete mass product](2026-12-10-the-exact-product-of-the-original-additive-masses-and-a-block-law-for-the-same-hankel-determinants.md) give \(\psi_\pi(P)^6=2^{2(q-1)}\). These calculations show directly that (2) reduces to a nonzero rational section.

Put \(X=D_z\log\bar H\), with \(D_z=b^{-1}D_w\). One has \(D_zX=90x_*(z)\). Indeed in characteristic zero there is a second term \((\pi/b)^2(D^2\log C)(\pi w)\). The rational function \(D^2\log C=D^2\log P_{225}(x^3)-90x\) has integral generic reduction, and \([\pi]\) reduces to a dominant morphism. Thus this second term vanishes in the residue function field. Since \((D_z-X)\bar H=0\) and \(D_z^q=\bar aD_z\), its \(q\)-th iterate gives \(X^q-\bar aX=-90D^{q-2}x_*\). This identifies \([b]\) with the spectral cover. Its \(q\) deck translates of \(X\) differ by the complete group \(\lambda\mathbf F_q,\ \lambda^{q-1}=\bar a\). The lift at \(w=O\) is the one with \(X=0\), since \(H\) is even and \(X\) is regular there by the spectral equation.

In characteristic zero the opposite norm-one operator gives
\[
            \operatorname{Tr}_{[b]} H
                       =b\,\eta_C(\pi)\,P_* .
\]
In the rational-function frame this follows by taking the trace of (2) over \(z\); multiplication by \(\Sigma(z)^{90}\) is the equal-norm trace on the fixed line. The normalized operators for the two opposite norm-one elements act on the physical line by inverse scalars. Equivalently, their composition on sections is the identity: the two complementary order-\(q\) kernels on the common degree-\(90q\) pullback have perfect commutator pairing; averaging over the first, the second, then the first equals \(1/q\) times the first projection, and the two trace normalizations have product \(q\). Thus \(\eta_C(\pi)=\eta_C(b)^{-1}\). The trace reduction is valid since the map \([b]\) is étale on the special fibre and \(b\) is a unit at the study place.

On the cover the translated summands \(\bar H(w+T)\), \(T\in E[b]\), are killed by \(D_z-X(w+T)\). Apply \(1-\bar a^{-1}(D_z-X(w))^{q-1}\) to the reduced trace. It keeps only the term \(T=O\). Consequently the horizontal fibre weight of the original centered spectral functional is precisely
\[
                   f=\bar\kappa\,\bar H .                             \tag{3}
\]
There is no unspecified change of the old theta section.

## Norm and discriminant

As a meromorphic function the divisor of \(\bar H\) is the pullback of the original zero divisor of \(C\) by \([\pi]\), minus \(90[b]^*[-B]\). This also follows from the divisors of the two division functions in (2), including the point \(w=O\). Arithmetic Frobenius pulls each rational old kernel divisor back to \(q\) times itself. The étale isogeny \([b]\) permutes each of the six old kernel sets of \(C\), since it is prime to their orders. Its pushforward of its own pullback of \([-B]\) is \(q[-B]\). Therefore
\[
              \operatorname{div}\operatorname{Norm}_{[b]} f
                              =q\,\operatorname{div}P_* .
\]
To determine the constant use \(t=-x/y\) at the origin on both curves. On the central sheet (2) has leading term \(35c_\pi^{90}t_w^{6q}=35t_w^{6q}\): \([\pi]\) is arithmetic Frobenius, \(\psi_b\) has leading coefficient \(b\) in pole order \(q-1\), and \(x([b]w)+1\) has leading coefficient \(b^{-2}\) in pole order two. Thus (3) has first coefficient \(35\bar\kappa b^{-6q}\) in \(t_z\). On each other sheet the centred Fourier weights are the physical additive masses up to a common permutation of the labels, by comparing \(L(T^n)=h_n\bmod q\) with the Igusa moments \(\Omega^n h_n\) on the first residue grid. More explicitly \(\lambda=\Omega^{-1}\) up to \(\mathbf F_q^\times\): the Igusa identification on invariant derivations gives \(\bar a=\bar\Omega^{1-q}\), since \(((1+T)\partial_T)^q=(1+T)\partial_T\). Hence the first \(q\) moments identify the weights by Vandermonde inversion. The product (1) of the complete mass formula specializes to \(b^6\) at this layer. Comparing with \(P_*^q=35t_z^{6q}+\cdots\) proves
\[
                        \operatorname{Norm}_{[b]} f
                                           =\bar\kappa\,P_*^q.
\]

Finally the monomial Hankel matrix is the Vandermonde matrix at the \(q\) distinct roots, times the diagonal matrix of horizontal weights, times the transposed Vandermonde. The square Vandermonde is the discriminant of \(T^q-\bar aT-\eta\), equal to \((-1)^{(q+1)/2}\bar a\). This proves (1) in the \(\Sigma\)-frame; multiplying by \((\Sigma/\sigma)^{90q}=(x+1)^{45q}\) gives the displayed original normalization. The coefficient \(\bar a=b\bmod\pi\) follows equivalently from the Cartier operator on the invariant differential: the coefficient for \(D^q\) is its \(q\)-th power, and the pullback by the Verschiebung \([b]\) is \(b\,dz\); the curve and differential are defined over \(\mathbf F_q\). The assertion about larger determinants follows from the degree-\(q\) spectral equation. Equation (1) is an identity of rational sections before evaluation at any torsion point; the next arithmetic digit of a tame-projected tangent is a further constraint.