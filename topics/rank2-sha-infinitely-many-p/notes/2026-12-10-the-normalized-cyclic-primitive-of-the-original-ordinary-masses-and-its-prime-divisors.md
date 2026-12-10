# The normalized cyclic primitive of the original ordinary masses and its prime divisors

Let \(q=\pi a\), \(a=\bar\pi\), be a sufficiently large ordinary split prime for the coefficient-225 numerator \(C=\sigma^{90}P_{225}(x^3)\). Take \(s\ge2\), \(N=q^s\), \(D=q^{s-1}\), \(d=(q-1)/6\), and \(n=dD\). Work over a fixed old field containing the CM rigidifications, unramified at the study prime. Put \(m_j=\mu_{\pi,C}(j+N\mathbf Z_q)\) with its actual opposite-ray algebraic value. All six labels in a \(\mu_6\)-orbit give the same mass. Choose a generator \(G\) of the group \((\mathbf Z/N)^\times/\mu_6\). Its principal index \(u=\log\langle G\rangle/\log(1+q)\) is a unit modulo \(D\). For \(r\in\mathbf Z/n\) write \(b_r=m_{G^r}\). In the cyclic ray field of these values the automorphism \(\sigma\) induced by \(G\) sends \(b_r\) to \(b_{r+1}\). One may use the degree-\(n\) fixed field of \(\mu_6\) on the full division line, including when a particular value has a stabilizer.

## The actual common divisor of the masses

Every \(b_r\ne0\). The quotient \(b_i/b_j\) is an algebraic unit at **every** finite place. At the two study places the individual values satisfy
\[
                  v_\pi(b_r)=0,\qquad
                  v_a(b_r)=-s+6/\varphi(N).
\]
Indeed the [opposite-ray evaluation](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) identifies \(b_r=(\eta_\pi/a)^s C_a(Q_r)\) at a primitive point \(Q_r\) on \(E[a^s]\). At \(a\) the local parameter has valuation \(1/\varphi(N)\), and \(C\) has its first nonzero term \(35z^6\). At \(\pi\) the line is étale and the reduction of the primitive point avoids all six fixed kernels in the divisor of \(C\).

Here is the verification at the old places, including the places of bad reduction. Pass to a fixed field of good reduction at the chosen place. The rigidified symmetric line extends over the resulting abelian scheme, with the cubical identification and its torsion norm. Changing a fixed extension of the section contributes a common vertical multiple of the special fiber, since that fiber is irreducible. Its horizontal divisor is the sum of the six kernels [in the original sigma factorization](2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md). Their supports in the special fiber are annihilated by a fixed integer prime to \(q\). All the \(Q_r\) remain of exact order \(q^s\) when the residual characteristic differs from \(q\). Consequently none meets this divisor, and the valuation from the vertical multiple is identical for each \(r\). The torsion rigidifications have unit norm in the cubical model, by its integral multiplication isomorphism. Taking quotients and descending proves the assertion also at the old places.

There is an absolute normalization check:
\[
        \prod_{j\in(\mathbf Z/N)^\times}m_j
                  =a^6\left(\frac{\eta_\pi^s}{1296a^s}\right)^{\varphi(N)} .
\]
Indeed the product of \(C_a(Q)\) over nonzero points of \(E[a^s]\) is \(a^{6s}1296^{-(N-1)}\). Dividing by the product on \(E[a^{s-1}]\) leaves precisely the primitive points. [Full division product](2026-12-10-the-exact-product-of-the-original-additive-masses-and-a-block-law-for-the-same-hankel-determinants.md).

## The integral affine difference equation

The unit sphere has total mass zero, so \(\sum_r b_r=0\). Take its unique cyclic primitive of mean zero and divide by its own mass:
\[
       B_r=\frac1n\sum_{i=0}^{n-1} i\,b_{r+i},\qquad Y_r=B_r/b_r .
\]
Cyclic reindexing gives \(B_{r+1}-B_r=b_r\), and hence
\[
       \sigma Y_r=\frac{b_r}{b_{r+1}}(Y_r+1),\qquad
       \operatorname N(Y_r)=\operatorname N(Y_r+1).
                                                               \tag{1}
\]
The norm is to the fixed old field; the product of the multipliers in (1) is one. The two norms are nonzero: if any \(B_r\) vanished, then all its conjugates would vanish, contradicting their nonzero successive differences. At all exterior places \(dY_r\) is integral, since \(D\) is a unit there and every ratio in its defining sum is integral.

At the native place, write \(A^{(r)}_{s,u}\) for the [original single-section logarithmic approximation](2026-12-10-the-exact-opposite-prime-denominator-of-the-single-original-ordinary-tangent-approximation.md) in orientation \(g^u\), with masses reindexed by \(G^r\). Its coefficient at \(G^i\) is \([i]_D\), the representative in \([0,D-1]\). Thus one has the exact comparison
\[
      Y_r=\frac{A^{(r)}_{s,u}}{6dD\,b_r}
                 +\frac{1}{d}\sum_{i=0}^{n-1}
                            \left\lfloor\frac iD\right\rfloor
                                      \frac{b_{r+i}}{b_r}.             \tag{2}
\]
The second term is integral at both study places. The first is the original native approximation with its full tame average, including all six equal labels. Its congruence modulo \(D\) is the actual logarithmic moment \(u^{-1}m_\pi\): moving the logarithm by a constant contributes zero against the total unit mass. Since \(v_\pi(b_r)=0\), this proves
\[
          \max(0,-v_\pi(Y_r))
                        =\max(0,s-1-v_\pi(m_\pi)).                    \tag{3}
\]

At \(a\), let \(\mu,\lambda\) be the content and the residual Weierstrass degree of the nonzero opposite unit Mellin series. Write \(w(k)=k+\lceil k/(q-1)\rceil\). For \(\lambda\ge2\), \(D>w(\lambda-1)\), the first term in (2) has valuation
\[
                \mu+\frac{(q-1)w(\lambda-1)-6}{\varphi(N)}>0 .
\]
For \(\lambda=1,\ \mu=0\), it has valuation \(-6/\varphi(N)\) at the infinitely many depths specified by the opposite-denominator formula. For \(\mu\ge1\) it is integral at all sufficiently large such depths, and for \(\lambda=1\) the general lower bound \(v_a(A_{s,u}^{(r)})\ge\mu-1\) follows by applying the integral transform to \(q^{-\mu}F\). Reindexing by the old Galois action preserves these valuations, as does changing the principal generator by a unit. In particular when both genuine tangents vanish, \(\lambda\ge2\) and \(dY_r\) is an algebraic integer for every sufficiently large \(s\) and every \(r\).

Whenever \(Y_r\) is integral at \(a\), its residue there is prescribed:
\[
                        \overline{Y_r}=(\bar G^{\,6}-1)^{-1}.
                                                               \tag{4}
\]
Indeed the line extension is totally ramified at \(a\); \(\sigma\) fixes the residue and \(b_{r+1}/b_r\equiv G^6\) by the actual leading term at the origin. The order of the image of \(G\) in \(\mathbf F_q^\times/\mu_6\) is \(d>1\). Reducing (1) proves (4) for every conjugate.

## Exterior support and size

At a place above a prime outside \(qd\) the elements \(Y_r\) are integral. If the decomposition group contains \(\sigma^j\) and \(Y_r\) vanishes in its residue field, then
\[
                      \sum_{i=0}^{j-1}b_{r+i}/b_r\equiv0 .
                                                               \tag{5}
\]
In fact \(\sigma^jY_r=Y_{r+j}\) vanishes there as well. Subtract \(B_r\) from \(B_{r+j}\) and use that \(b_{r+j}/b_r\) is a unit. In particular the norm in (1) has no prime divisor outside \(qd\) whose decomposition group is the whole cyclic group. At all other exterior places (5) retains an actual partial sum of the original marked values.

For comparison, an upper bound over the complex embeddings is available for the unnormalized \(B_r\) uniformly in depth. Take every cyclic orientation \(\sigma^t,\ t\in(\mathbf Z/n)^\times\), using its own mean-zero primitive. The Fourier multiplier for a character of order \(f>1\) has squared modulus averaging to \(f\prod_{\ell\mid f}(1+1/\ell)/12\), by Möbius inversion of the exact sum over all nonidentity \(f\)-th roots. This multiplier acts on the discrete Fourier transform of \(b\) without a constant term. With the orbit average in \(r\), Parseval gives
\[
     \operatorname{avg}_{t,r}|B_{r,t}|^2
       \le \frac1{12}\prod_{\ell\mid n}(1+1/\ell)\sum_{r=0}^{n-1}|b_r|^2
       \le \frac{C_0^2}{72}\prod_{\ell\mid n}(1+1/\ell).
\]
Here the torsion model norm bounds \(|b_r|\le C_0/\sqrt N\) at every fixed old embedding. The normalized \(Y_r\) additionally contains \(1/b_r\); the full primitive product above has geometric mean modulus \(N^{-1/2}1296^{-1}|a|^{6/\varphi(N)}\). Thus integrality and the exterior restriction (5) apply to a normalized quantity with this real depth cost. The support restrictions and the two local readings do not yet force the native tangent to be nonzero for infinitely many study primes.