# A sharp determinant scale for the fixed rational samples before division

R57 Supplement 341. Use \(E_1,K,\Omega_1,f=8d,\eta,S_\xi\) of R337. For \(\xi=1,\eta\) write \(S_\xi(n)\) for that sum at \(k=4n+1\). Set
\[
    a_\xi(n)=\frac{S_\xi(n)}{(4n)!},\qquad
    H_{\xi,m}=\det(a_\xi(i+j+1))_{0\le i,j<m}.
\]
These sequences are at fixed old torsion, with
\(A_d(n)=a_\eta(n)/(\sqrt d\,a_1(n))\).
For each curve and each packet, arbitrarily large \(m\) have \(H_{\xi,m}\ne0\); for **every** such \(m\),
\[
       \log|H_{\xi,m}|=-2m^2\log m+O_d(m^2).                  \tag{1}
\]
The same bound holds at every complex embedding. At the level of individual reduced rational samples, with \(h\) denoting logarithmic height, there are constants \(c_d>0\) with
\[
             c_dn-O_d(1)\le h(A_d(n))\le2n\log n+O_d(n).       \tag{2}
\]
The matching leading terms for determinants use the actual supersingular denominator saving and the actual pole set. We also keep a bound for all excess finite valuations. This is not a determinant assertion about the term-by-term quotients themselves.

## Denominators of the actual torsion translates

Work in a fixed number field containing the old torsion, the two characters and square roots, with valuations normalized by \(v_\ell(\ell)=1\) and the usual local degree weights in the product formula. For every good prime \(\ell\nmid 6f\) let
\[
 D_\ell=\begin{cases}\ell-1&\ell=1\bmod4,\\
                      \ell^2-1&\ell=3\bmod4.\end{cases}
\]
At every place over it
\[
             v_\ell(4n\,a_\xi(n))\ge-\left\lfloor(4n-1)/D_\ell\right\rfloor .
                                                               \tag{3}
\]
Indeed the CM reduction is ordinary in the split case and supersingular in the inert case. In the integral parameter \(-x/y\) the multiplication series \([\ell](T)=\ell T+\sum_{r\ge2}b_r T^r\) therefore has \(b_r\in\ell\mathbf Z_\ell\) for \(2\le r<D_\ell+1\), by the respective heights one and two. Let \(e(z)=z+\sum_{j\ge2}e_jz^j\) be the formal exponential for \(dx/(2y)\). Induction gives \(v_\ell(e_j)\ge-(j-1)/D_\ell\). In fact in
\((\ell^j-\ell)e_j=[z^j]\sum_{r\ge2}b_re(z)^r\)
each product costs at most \((j-r)/D_\ell\). The loss of one from division is paid either by \(b_r\) or by \((r-1)/D_\ell\ge1\).

Each point \(\Omega_1 a/f\) in the sum has good nonidentity reduction since its order is \(f\), prime to \(\ell\). Translation by this integral point pulls \(x\) back to an integral power series in \(T\) at the origin. Composing with \(e(z)\) proves (3) by taking the coefficient in degree \(4n-1\), which after summing with weights equals \(4n\,a_\xi(n)\); the exponential coefficients here are rational and so have integral valuation, and the weights are units. At the finitely many excluded primes valuations are bounded below by \(-C_dn\): before the factorial division the repeated derivatives are integral polynomials in \(x,y\) of degree at most \(4n\), by R337's invariant differentiation formula, and the old points form a fixed finite set. The factorial only costs \(O_\ell(n)\) at such a place.

For \(H_{\xi,m}\) every determinant term has the same sum of degrees \(4m^2-m\). Only \(\ell\le8m+2\) need contribute denominators, by (3). Put
\[
  b_\ell(m)=m\lfloor\log_\ell(8m)\rfloor+
  \begin{cases}
  C'_dm^2 &\ell\mid6f,\\
  (4m^2-m)/D_\ell &\ell\nmid6f,\quad D_\ell\le8m,\\
  0&\text{otherwise}.
  \end{cases}
\]
The added floor accounts for division by each \(4n\); its total weighted cost is \(m\sum_{\ell^h\le 8m}\log\ell=O(m^2)\) by Chebyshev. With \(C'_d\) sufficiently large, at each \(v\mid\ell\) the excess \(v_\ell(H_{\xi,m})+b_\ell(m)\) is nonnegative. The classical Mertens estimate for the two residue classes modulo 4 gives
\[
 \sum_{\ell\le X,\ \ell=1\bmod4}\frac{\log\ell}{\ell-1}
        =\tfrac12\log X+O(1),\qquad
 \sum_{\ell=3\bmod4}\frac{\log\ell}{\ell^2-1}<\infty.
\]
The first estimate also follows by partial summation from the prime number theorem in fixed progressions with its classical error. Hence
\[
             \sum_\ell b_\ell(m)\log\ell=2m^2\log m+O_d(m^2).     \tag{4}
\]
For a single \(n\), applying (3) after multiplying both coordinates by \(4n\) simultaneously to the projective pair \((a_\eta(n):\sqrt d\,a_1(n))\) costs at most \(2n\log n+O_d(n)\) at finite places. This does not sum two independent costs for numerator and denominator.

## The complex determinant

At each embedding the lattice argument of R337 gives
\[
 a_\xi(n)=
    -4(f/\Omega_1)^{4n+1}
           \sum_{(\mathfrak a,f)=1}
             \xi(\mathfrak a)\,\psi_1(\mathfrak a)^{-4n-1},         \tag{5}
\]
where the sum is over nonzero integral ideals coprime to \(f\), \(\xi(\mathfrak a)=1\) or \(\chi_d(\mathrm N\mathfrak a)\), and an overall scalar of modulus one is allowed for a change of embedding. Indeed reindexing the CM torsion over \(K\) multiplies the sum by a root of unity independent of \(n\); complex conjugation preserves the real series at the reference embedding. Differentiating \(\wp\) exactly \(4n-1\) times gives the factor \(-(4n)!\), canceled up to sign by our normalization.

Thus the projective pair in (2) costs at most \(O_d(n)\) at infinity, giving its upper bound. For the lower bound, \(A_d(n)\) approaches \(1/\sqrt d\) exponentially by R337. If \(u/v=A_d(n)\) in lowest terms then \(|du^2-v^2|\ge1\). Bounding \(|d A_d(n)^2-1|\) from above by the exponential error proves (2).

In (5) list ideals by increasing norm and put
\[
   z_j=(f/\Omega_1)^4\psi_1(\mathfrak a_j)^{-4},
   \qquad a_\xi(n)=\sum_{j\ge1} w_j z_j^{n-1}.
\]
All \(w_j\ne0\), with \(|w_j|\ll_d j^{-5/2}\) and \(|z_j|\ll_d j^{-2}\), since the Gaussian lattice has \(O(R)\) ideals of norm at most \(R\). Equal fourth powers would give associate generators and hence identical ideals, so the \(z_j\)'s are distinct. The generating series of these moments continues meromorphically as \(\sum_j w_j/(1-z_jX)\), normally convergent on compact sets avoiding its poles. It has infinitely many actual poles and is not rational.

Cauchy--Binet on finite truncations and absolute convergence give
\[
 |H_{\xi,m}|\le\sum_{j_1<\cdots<j_m}
  \left(\prod_a|w_{j_a}|\right)
  \prod_{a<b}|z_{j_a}-z_{j_b}|^2 .
\]
The weights alone sum to at most \((\sum|w_j|)^m\), and each difference with \(a<b\) has size at most \(C_d a^{-2}\). Since
\(\sum_{a=1}^m(m-a)\log a=\tfrac12 m^2\log m+O(m^2)\)
by Stirling or integral comparison, this gives
\(\log|H_{\xi,m}|\le-2m^2\log m+O_d(m^2)\).

To verify nonvanishing along an unbounded sequence, let \(\mathcal L(X^j)=a_\xi(j+1)\). If the largest nonzero leading determinant has size \(r\) (allow size zero, determinant one), take its monic orthogonal polynomial \(P\) of degree \(r\), so \(\mathcal L(P X^j)=0\) for \(j<r\). If \(k\ge r\) is the first index with \(\mathcal L(P X^k)\ne0\), append \(P,XP,\ldots,X^{k-r}P\) to the first \(r\) monomials. Their cross block for the pairing \(\mathcal L(uv)\) is zero, and the appended block has zeros before the antidiagonal and constant nonzero antidiagonal \(\mathcal L(P X^k)\). Hence the leading determinant of size \(k+1\) is nonzero. Otherwise \(P\) gives an exact constant-coefficient recurrence, contradicting nonrationality.

## What the product formula leaves

For every \(m\) with nonzero determinant, the normalized sum of its archimedean logarithms is the weighted sum of its finite valuations times \(\log\ell\). By (4) and nonnegativity of each excess, this yields (1) from the complex upper bound. The archimedean absolute values agree by the CM reindexing above; alternatively one can use the uniform upper bound at all embeddings in the fixed field. More explicitly, for normalized local degree weights \(n_v\),
\[
  0\le\sum_{\ell}\sum_{v\mid\ell}n_v
      \big(v_\ell(H_{\xi,m})+b_\ell(m)\big)\log\ell\ll_d m^2.
\]
Thus a contradiction by these determinants would require sufficiently strong **additional** finite divisibility or an improvement of the archimedean bound beyond this scale. The coefficients in a determinant do not all lie in R337's designated congruence class at a given prime. We have no lower bound on the additional sum that would contradict this estimate under failure of the infinitude assertion.
