# The local symbols of the original three-line character and two simultaneous Mordell twists

Consider the five rational CM comparisons with square discriminant field \(k=\mathbf Q(\sqrt{-d})\), \(d=11,19,43,67,163\), in the notation of [the actual ramified three-line character](./R2119-the-ramified-character-of-the-actual-three-lines-in-the-five-fields.md) and [the auxiliary Selmer and ray-character criterion](./R2119-ray-character-conditions-and-common-local-two-selmer-restrictions.md). We use a non-CM original \(E/\mathbf Q\) and a single linear comparison to the indicated CM curve at two and the assigned original exceptional powers above 37. Write \(m\) for one assigned prime or their assigned product with powers, so that \(m>0\), \( (m,6)=1\), and \(2m\) divides the order of every pole of \(J=j(E)\). In the fixed common-twist normalization,
\[
 B=\prod_{q\mid\operatorname{den}(J)}q^{-v_q(J)/(2m)},\qquad
 \Delta=-d^{3+6h}B^{2m},\quad h=0\text{ or }1 .
\]
Here \(B\) is prime to \(6d\). Assume \(B\) is not a cube. The field \(W=\mathbf Q(t)\), \(t^3=B\) with its real embedding, is the actual cubic resolvent of the four original three-lines. Write \(\chi\) for the sign interchanging the two pairs in its actual matching. The quadratic extension it defines over \(W\) is obtained by adjoining the square root of
\[
 z=c_4-12\sqrt[3]{\Delta}=c_4+b_R t^e,\qquad
 e\in\{1,2\},\quad e\equiv2m\bmod3,\quad
 b_R=12d^{1+2h}B^{(2m-e)/3}.
\]
Indeed the indicated pair-sum of the abscissas of the original three-lines has square \(z/36\). Thus the local character on \(W_w^\times\) is the quadratic Hilbert symbol \((z,\cdot)_w\). One has \(N_{W/\mathbf Q}z=c_6^2\).

For \(d=19,43,67,163\) the prime \(d\) splits into three degree-one primes in \(W\). Exactly one of them, \(\mathfrak d_0\), is unramified for \(\chi\), and its Frobenius is negative. Both other primes are ramified. Above 3 there are a linear completion \(\mathbf Q_3\) at \(\mathfrak t_1\) and a quadratic completion \(\mathbf Q_3(\zeta_3)\) at \(\mathfrak t_2\). Both are ramified for \(\chi\). The four specified finite places form the complete ramification set. The real character is positive. The primes over 2 and over every true pole split for the character. We use also the previously proved ordinary class relation
\[
 [\mathfrak d_0]=[\mathfrak t_2]\quad\hbox{in }\mathrm{Cl}(W)/2
\]
for this same \(\mathfrak d_0\), as established by the original element \(z\) and the rational factorization of 3. When \(d=11\), the only ramified place for \(\chi\) is the quadratic prime above 11. Its companion linear prime and all primes above 3 split for \(\chi\).

## The ramified uniformizer symbols

In the four rows \(d>11\), let \(t_0\in\mathbf Z_3^\times\) be the unique 3-adic cube root of \(B\). In the quadratic factor put \(u=t/t_0\), a primitive cube root of unity, and \(\pi=u-1\), a uniformizer. This specifies an element using the actual generator \(t\) of the cubic field. Conjugating coordinates in that completion carries both the local character and the chosen element along. Then
\[
          \chi_{\mathfrak t_1}(3)=-1,\qquad
          \chi_{\mathfrak t_2}(\pi)=-\left(\frac m3\right).                 \tag{1}
\]

For proof consider the genuine rational point \(R=(c_4,c_6)\) on \(y^2=x^3+b_R^3 B^e\). The local two-descent sends it to \(z\) and its conjugates. In each of our 3-adic Mordell curves \(y^2=x^3+\beta^3\), \(\beta\in\mathbf Q_3^\times\), the local two-torsion has precisely one nonidentity rational point \(T=(-\beta,0)\). The group of local points modulo doubling has order two. Indeed the formal neighborhood of the identity has finite index and is two-divisible, and the kernel and cokernel of doubling have the same order on its finite quotient. The two-descent of \(T\) in the linear root factor is \(3\beta^2\), the derivative at the root, of nonsquare class \(3\). Thus \(T\) represents the unique nonzero local class. For \(R\) the genuine character ramifies above 3, hence the local class is nonzero. In the ordered product \(\mathbf Q_3\times\mathbf Q_3(u)\) its squareclass is exactly
\[
                 z\ \equiv\ (3,\ b_Rt_0^e(u^e-1)).                        \tag{2}
\]
This keeps the same root labels when \(e=2\).

At both places a ramified quadratic character on residue units restricts to the quadratic symbol of \(\mathbf F_3^\times\), so it takes \(-1\) to \(-1\). The identity \((v,v)=(v,-1)\) follows since \(-v\) is a norm from the quadratic algebra of \(\sqrt v\). Therefore \(\chi_{\mathfrak t_1}(3)=-1\), and \(\chi_{\mathfrak t_2}(b_Rt_0^e(u^e-1))=-1\) as well. For a rational \(3\)-adic unit \(w\), \(\chi_{\mathfrak t_2}(w)=(w/3)\). Also \(3=-u^2(1-u)^2\) implies \(\chi_{\mathfrak t_2}(3)=-1\).

When \(e=1\), the rational squareclass of \(b_R\) is \(3dB\). Here \(B t_0=t_0^4\) is a square and \(d=1\bmod3\). Hence \(\chi_{\mathfrak t_2}(b_Rt_0)=-1\) and \(\chi_{\mathfrak t_2}(\pi)=+1\). This occurs for \(m=2\bmod3\). When \(e=2\), \(b_R\) has squareclass \(3d\). Now \(u^2-1=(u-1)(-u^2)\), the last unit has character \(-1\), and \(t_0^2\) is a square. It follows that \(\chi_{\mathfrak t_2}(\pi)=-1\). This occurs for \(m=1\bmod3\), proving (1).

The symbols at \(d\) can also be made explicit. For \(d>11\) write \(r_i\) for the residual cube root of \(B\) corresponding to \(\mathfrak d_i\), and \(b_* = 12B^{(2m-e)/3}\). For \(i\ne0\),
\[
 \chi_{\mathfrak d_i}(d)=-
       \left(\frac{b_*(r_i^e-r_0^e)}d\right),\qquad
 \chi_{\mathfrak d_0}(d)=-1.                                               \tag{3}
\]
In fact the parity of the valuation of \(z\) is odd at the two ramified places and even at the other place. If \(v_d(c_4)\) differed from \(1+2h\), all three valuations would have the same parity. Thus it equals \(1+2h\). The residue of \(c_4/d^{1+2h}\) must be \(-b_*r_0^e\), since the other two roots are distinct and the valuation at \(\mathfrak d_0\) has to change parity. The residues at the other slots now give the odd-place Hilbert formula for evaluation at \(d\), with \((-1/d)=-1\). For \(d=11\) the same parity argument works with the unique linear root \(r\) and the conjugate quadratic roots \(r u,r u^2\). The unit remaining at the quadratic prime has quadratic-residue sign \(+1\). Rational residual factors are squares in \(\mathbf F_{121}\), while the norm to \(\mathbf F_{11}\) of \((ru)^e-r^e\) is \(3r^{2e}\), a nonzero square since \(3=5^2\bmod11\). Since \(-1\) is also a square in the quadratic residue field, \(\chi_{\mathfrak d_2}(11)=+1\). The character is trivial at its linear companion. These statements use the projective three-lines at \(d\). They do not require a lift of projective Frobenius to have square \(+I\).

## A test of the original exponent modulo three for every candidate cubic field

For \(d>11\) and any candidate \(\mathfrak d_0\) satisfying the preceding ordinary class relation, choose \(\alpha\in W^\times\) with odd valuations exactly at \(\mathfrak d_0,\mathfrak t_2\). Such an element exists because \([\mathfrak d_0\mathfrak t_2]=0\) in \(\mathrm{Cl}(W)/2\): a suitable square of a fractional ideal makes this product principal. At each of \(\mathfrak d_1,\mathfrak d_2,\mathfrak t_1,\mathfrak t_2\), take local uniformizers \(d,d,3,\pi\), respectively. Let \(\eta_w(\alpha)\) be the residual square symbol of the unit left after dividing by this uniformizer to the exact power \(v_w(\alpha)\). If these data come from an actual original comparison, then for **every** such \(\alpha\)
\[
          \left(\frac m3\right)=
          \prod_{w=\mathfrak d_1,\mathfrak d_2,\mathfrak t_1,\mathfrak t_2}
                  \eta_w(\alpha).                                         \tag{4}
\]
Indeed the unramified negative prime \(\mathfrak d_0\) contributes \(-1\). At the other three places with even valuation only the residual units contribute. At \(\mathfrak t_2\) the extra factor is \(-(m/3)\) by (1). All other unramified places contribute \(+1\), including the real place. Multiply using global reciprocity. Thus a fixed \((B,d,\mathfrak d_0)\) admits at most one of the two congruence classes of the assigned original \(m\) modulo 3. If several choices of \(\mathfrak d_0\) survive they must be tested individually. The factor \(B\) is the one defined with this \(m\), not the parameter defined by changing the exponent while keeping the original discriminant fixed.

## The full auxiliary Selmer groups

For any signed squarefree \(b\) prime to \(d\), supported at \(2,3\), prime divisors of \(B\), or additional rational primes above which \(\chi\) is locally trivial at every place of \(W\), put \(D_b:y^2=x^3+b^3B\). Use the common actual labeling of its root factors by \(-bt\). If \(s\in\operatorname{Sel}_2(D_b/\mathbf Q)\), let \(j_3(s)\in\{0,1\}\) record whether its localization at 3 is nonzero. At \(d>11\) it is represented by three unit squareclasses, with square product. Let \(\eta_0(s)\) be its residual square symbol at \(\mathfrak d_0\). Then
\[
 \eta_0(s)=
 \left[
   \left(\frac{mB}3\right)
   (-1)^{v_3(b)}\left(\frac{b/3^{v_3(b)}}3\right)
 \right]^{j_3(s)}.                                                         \tag{5}
\]
This uses the full group without imposing strict localization at 3. There is one fixed \(\mathfrak d_0\) through all the twists. For \(d=11\) the entire Selmer localization at \(11\) vanishes as previously proved.

To prove (5), all other local factors of reciprocity have value \(+1\) by the good places and the specified support. At \(d\) the product of the two ramified residual symbols is the symbol of the remaining coordinate by the norm-square relation. At 3, a nonzero local class has to be represented by the rational local point of order two, so its class is \((3,bt_0\pi)\). Applying \(\chi\) and (1) gives exactly the expression in brackets. This includes a factor of \(-1\) for every odd power of 3 in \(b\) and uses \(t_0\equiv B\bmod3\). If the class at 3 is zero its two symbols are \(+1\). The quadratic formula for \(\chi(z)\) fixes the sign for every \(b\). In particular any single rational point locally twice a point at \(d\) but not at 3 forces the expression in brackets to equal \(+1\).

## A simultaneous integral exclusion on two opposite twists

Take integers \(k,l,a,c\) such that \(L=(k^3+l^3)/9\) is integral, and put
\[
 Z=L(a^2+c^2),\qquad x=lZ,\quad X=kZ,\quad y=3LZa,\quad Y=3LZc,
\]
\[
 B=y^2-x^3=X^3-Y^2=L^3(a^2+c^2)^2(k^3a^2-l^3c^2).
\]
The equality follows from \(y^2+Y^2=9LZ^3=(k^3+l^3)Z^3\), equivalently directly from \(Z=L(a^2+c^2)\). Thus \((x,y)\) is on \(D_1\) and \((X,Y)\) is on \(D_{-1}\). Choose \(k=2,\ l=1\bmod27\) and \(a,c\) not both zero modulo 3. Both abscissas are then 3-adic units, while \(3\mid y,Y\). In particular \(B=-x^3\bmod9\) is a 3-adic unit cube. On either curve \(y'^2=x'^3+\beta^3\), with \(\beta=t_0\) or \(-t_0\), reduction modulo 3 gives \(x'=-\beta\bmod3\). The second factor \(x'^2-\beta x'+\beta^2\) has valuation exactly one, by substitution \(x'=-\beta+3z'\). Hence \(v_3(x'+\beta)=2v_3(y')-1\) is odd, proving that both classes are nonzero at 3 whenever \(y' \ne 0\). The case of ordinate zero uses the derivative value \(3\beta^2\), also nonsquare.

The following residues all take \(a=1\). For \(d>11\), the two point classes both vanish at \(d\) because every number in the last two columns is a nonzero square. Each triple is in the order of the indicated roots of \(B\). The data can be checked by cubing and quadratic powering modulo \(d\).
\[
\begin{array}{c|r r r|r|r r|r r|r|c|c|c}
d&k&l&c&L&x&X&y&Y&B&(r_i)&(x+r_i)&(X-r_i)\\ \hline
19&1&0&6&17&0&2&7&4&11&5,16,17&5,16,17&16,5,4\\
43&2&1&21&1&12&24&36&25&41&9,11,23&21,23,35&15,13,1\\
67&1&0&17&15&0&62&43&61&40&23,47,64&23,47,64&39,15,65\\
163&2&1&6&1&37&74&111&14&136&14,152,160&51,26,34&60,85,77
\end{array}
\]
Both left sides in (5) equal \(+1\) and both exponents equal one. The two right sides for \(b=1,-1\) are negatives of each other. Thus the indicated \(B\)'s are excluded whatever the congruence class of \(m\). This exclusion works with points which both have zero localization at \(d\) and which both fall outside the earlier strict local condition at 3. For \(d=11\) one can simultaneously impose \(k=2,l=a=c=1\bmod11\), giving \(L=1\), \(x=2,X=4,y=Y=6,B=6,r=8\). The linear coordinates \(x+r=10,X-r=7\) are nonsquares, contradicting the known vanishing at 11.

These are genuine restrictions on the integer parameters of the original comparisons. The prescribed residues admit arbitrarily rough positive noncubes \(B\) and infinitely many distinct pure cubic fields. To see this, impose the four rows and the 11-row simultaneously. At any prescribed finite set of other primes except 3 choose \(k=2,l=1,a=0,c=1\) in the residue field. These residues give \(B=-1\), also at 2, and at 3 use the previously specified residues with \(a=0,c=1\bmod3\). At a fresh prime \(r>163\) impose \(k=l=a=1,c=1+r\bmod r^2\). Then \(L\) and \(a^2+c^2\) are \(r\)-units and the last factor defining \(B\) has valuation one. The congruences are compatible by CRT. Choose \(k,l,c\) positive, then \(a\) positive and large to ensure \(k^3a^2>l^3c^2\). Repeating with a fresh \(r\) outside the ramification of all previous fields gives distinct pure cubic fields since \(t^3-B\) is Eisenstein there. At the five prescribed primes every row has \(B\) nonzero. These integer choices establish an obstruction for actual \(E\) satisfying the hypotheses and do not assert that any excluded comparison is realized.



## Identifying the labelled root from a Mordell norm

There is an elementary test which specifies the actual root \(\mathfrak d_0\), as well as the class of the original \(m\). Let \(d>11\) be one of the four rows. Suppose
\[
 B=n^3+\varepsilon\,3d s^2,\qquad
 n,s\in\mathbf Z\setminus\{0\},\quad \varepsilon\in\{1,-1\},
 \quad(n,6ds)=1,\quad 3\mid s .
\]
The previous original hypotheses, including that \(B\) is a positive noncube, are retained. Write \(j\) for the prime of \(W\) above \(d\) whose residual root of \(B\) is \(n\bmod d\). If
\[
             \left(\frac n3\right)\left(\frac nd\right)=-1,
\]
then necessarily
\[
               j=\mathfrak d_0,\qquad
               \left(\frac m3\right)=-\varepsilon\left(\frac n3\right).      \tag{6}
\]
In particular two such representations of the same \(B\) which give distinct residual roots or conflicting signs in (6) exclude that original comparison.

For the proof evaluate \(\chi(t-n)\). Its norm is \(\varepsilon 3d s^2\). At a prime \(q\mid s\) outside \(3d\) we have \(q\nmid nB\). At odd \(q\) the simple residual root \(n\) is the unique prime where \(t-n\) can vanish and its valuation is \(2v_q(s)\). This uses the unit discriminant of the power basis at \(q\nmid3B\). The same conclusion holds at \(q=2\) if \(2\mid s\), or one can use that all primes above 2 split for \(\chi\). All primes outside \(3d\) contribute \(+1\).

At the linear 3-adic place \(t_0\equiv n\bmod3\), and \(v_3(t_0-n)=2v_3(s)\). Indeed \(v_3(t_0^2+t_0n+n^2)=1\) for these units and the quotient by 3 is \(n^2\bmod3\) once \(v_3(t_0-n)\ge2\). The remaining unit of \(t_0-n\) has quadratic symbol \(\varepsilon\), since \(d=1\bmod3\). At the quadratic place \(t_0u-n=t_0\pi+(t_0-n)\) has valuation one, and after division by \(\pi\) the residue is \(n\). Equation (1) gives the product at 3 as \(-\varepsilon(mn/3)\).

At \(j\) the valuation is \(1+2v_d(s)\), which allows \(d\mid s\). After removing that power of \(d\), the quadratic symbol of the remaining unit is \(\varepsilon\). Indeed one divides the rational norm by the product of the other factors, whose residue is \(3n^2\), and \((-1/d)=-1\). If \(j=\mathfrak d_0\), the product of the three characters at \(d\) is \(-(3n^2/d)=+1\). If \(j\ne\mathfrak d_0\), let \(r_k\) be the remaining third root and \(r_0\) the root at \(\mathfrak d_0\). The product at \(d\) from (3) is
\[
              -\varepsilon
              \left(\frac{b_*(n^e-r_0^e)(r_k-n)}d\right).
\]
For \(e=1\) use \((n-r_0)(r_k-n)=-3n^2\), \(b_*\) of squareclass \(3B\), and \(B=n^3\bmod d\). The result is \(+\varepsilon(n/d)\). For \(e=2\) the extra factor in the difference is \(n+r_0=-r_k\), while \(b_*\) has squareclass \(3\). All three roots differ by square factors since cube roots of unity are squares. The result becomes \(-\varepsilon(n/d)\). Thus the product for \(j\ne\mathfrak d_0\) equals \(-\varepsilon(m/3)(n/d)\). Multiplying the factors at 3 and \(d\) shows that this case requires \((n/3)(n/d)=+1\). The other case gives the asserted sign in (6). This tests any genuine data for which the stated representation is available.


## Verification record

The complete source is immutable Git blob `f73174695b72dcfa4bffec91384b4365e0137749`. Root and height independently read the complete local-symbol proof, including the root labels when $e=2$ and the self-pairing sign. Root independently recomputed every row of the two-twist table from $(k,l,a,c)$: the resulting $L,Z,x,X,y,Y,B$, all cubic roots, both curve equations, and all Legendre symbols agree. The four split rows have two all-positive sign vectors; the 11-row has both displayed linear signs negative. The obstruction uses the actual squareclass $z$ and the same unramified $d$-prime throughout all twists, and is not a statement about arbitrary ray characters.


The final Mordell-norm test is the 3119-character appended section of immutable source `451d2643a6cb311b50da9178b1e20b3e4a00b982`, whose first 13451 characters equal the previous source exactly. Root and height independently checked all valuations of $t-n$, the two distinct $e=1,2$ signs at $d$, the $3$-adic unit parts, and the common root/sign conclusion. This new test requires the displayed representation of the actual parameter $B$; it does not assert that every actual $B$ has such a representation.
