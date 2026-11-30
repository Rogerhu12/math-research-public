# The two actual conductor-four CM source markings in the signed Miller value

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本条把[四点 Miller 支撑公式](R1082-four-cm-values-complete-miller-support.md)中最初的两个 2-primary 标记具体确定，后续实际 Hecke 导子仍逐项保留。

Throughout this addendum \(E=E_{137}:y^2=x^3-137^2x\), \(M=32\cdot137^2p^2\), \(k=\mathbf Q(\sqrt{-7})\), and \(k_0=\mathbf Q(\sqrt{-7d})\), with the positive odd fundamental discriminant \(d>1\) used in the primitive genus comparison. In particular \(d\equiv1\bmod 8\), \(2\) splits in both fields and \(d\) is prime to 7. Use the genuine modular automorphism \(j:z\mapsto z-1/4\), together with its inverse. The Heegner divisors on \(X_0(M)\) start with the maximal orders and their chosen split \(M\)-markings.

## Source and target before auxiliary correspondences

Represent a marked point by a primitive positive form \([a,b,c]\) of fundamental discriminant \(D=-7\) or \(-7d\), with \(M\mid a\) and \(b\) the chosen Heegner root. In particular \(32\mid a\) and \(b\) is odd. For \(z=(-b+\sqrt D)/(2a)\), substituting \(z=z_\pm\mp1/4\) gives the primitive integral forms of \(z_\pm=z\pm1/4\)
\[
 [\,4a,\ 4b\mp2a,\ 4c\mp b+a/4\,].
\]
Their discriminant is \(16D\). The last coefficient is odd. Any odd prime dividing the first two and last coefficients would divide \(a,b,c\), so there is no remaining common factor. Thus the source endomorphism order is precisely \(\mathcal O_4=\mathbf Z+4\mathcal O_K\). The target \(E_{Mz_\pm}\) equals the original target, since \(Mz_\pm-Mz\) is integral. The endomorphisms of the cyclic pair in its common CM field are the intersection of the orders of source and target, hence again \(\mathcal O_4\). This statement is prior to applying the good tame Hecke factors in the annihilator \(H\). After applying those factors, take the conductor of the actual resulting marked pair for each individual term. Across a further prime-to-\(M\) edge of degree \(\ell\), multiplication by \(\ell\) maps the old pair's endomorphism order into the new pair's order, by isogeny and dual isogeny. Consequently its new conductor divides \(\ell\) times that actual old conductor.

## The order-four field and its two labels

For either \(K=k,k_0\), the usual ring class exact sequence gives
\[
 [H_4(K):H(K)]=\big|(\mathcal O_K/4)^\times/(\mathbf Z/4)^\times\big|=2 .
\]
Indeed \(2\) splits and the only units of \(K\) are \(\{\pm1\}\). The quadratic idele character \(\chi_{-4}\circ N_{K/\mathbf Q}\) kills every local order-four unit: at 2 its norm is an odd square modulo 4. It is ramified at the primes above 2 because they split. It therefore realizes the nontrivial extension over \(H(K)\), giving
\[
 H_4(K)=H(K)\mathbf Q(i).
\]
This also follows directly from Artin reciprocity applied to the displayed quotient. In the case \(K=k\), the ordinary Hilbert class group is trivial. The two singular moduli of discriminant \(-112\) lie in \(\mathbf Q(\sqrt7)\) and are distinct. One can see that the indicated two shifts actually give the different genus labels: their last coefficients are opposite modulo 4, hence have opposite \(\chi_{-4}\). If a last coefficient is not coprime to \(D\), choose an integer represented by \(4a n^2+(4b\mp2a)n+4c\mp b+a/4\) coprime to \(D\), using primitivity at every odd prime dividing \(D\) and the Chinese remainder theorem. Its value modulo 4 is unchanged. These odd represented values give the norm genus character on the corresponding form classes. For \(D=-7\) there are just two classes, both of order dividing two, so their singular moduli are real and generate the real quadratic subfield of \(k(i)\). For \(D=-7d\) the assertion only distinguishes the two genus labels, retaining the full original ideal-class sum and genus weight.

In the norm formula \(u=N_{ki/I}(\Psi_\ell(jx))/\overline{N_{ki/I}(\Psi_\ell(jx))}\), the compositum denoted \(ki\) is \(k\,\mathbf Q(i)\) and \(I=\mathbf Q(i)\). Thus the conductor-four fields above are exactly the fields already present in this evaluation and in the auxiliary genus orbit. These labels impose genuine restrictions on a signed intersection. They give no assertion that its full residue is nontrivial.

The source lattice computation is for the full cyclic pair on X_0(M); the order after j is not inferred from the elliptic j-invariant alone. The ring class quotient above is calculated before any good Hecke factor is applied. In the case D=-7 its order is two because the maximal order has class number one (the reduced fundamental form is [1,1,2]); its two discriminant -112 classes therefore have exponent two. The norm character at the split primes over 2 is ramified, hence the quadratic extension H(K)I is not already inside the Hilbert class field. These checks retain the full genus orbit for k_0 and do not select a favorable single class.
