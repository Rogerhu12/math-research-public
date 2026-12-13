# The entire growing square of ordinary angular derivatives is reciprocal and its prime antidiagonal reads every interior critical value of one original Hecke power

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, $\Lambda=\Omega\mathcal O_K$, $A=\operatorname{area}(\mathbf C/\Lambda)/\pi_{\rm real}$. Use the original $G=\sum_P r_PE_1^*(X+P)$ with $P=T_d=\Omega d/f$ and $r_P=t(d)/f$. For a sufficiently large ordinary $p=\pi\bar\pi$ let $V$ generate $E[\bar\pi]$ at the étale place over $\pi$. Let $c$ be the nonzero actual Weil-index residue $\widetilde{\pi E_1^*([\pi]V)}$. Use the invariant derivative $\partial$ and put
$$
           S_{k,r}=\sum_{a\in\mathbf F_p^\times}a^r
                                   \widetilde{\partial^kG([a]V)}.
$$
On the **whole** square $1\le k,r\le p-2$, the entries outside $k+r\equiv0\bmod6$ vanish, and the remaining entries satisfy
$$
                         (fc)^r S_{k,r}=(fc)^k S_{r,k}.                 \tag{1}
$$
Every fixed off-diagonal pair in the permitted unit class is nonzero for all sufficiently large ordinary primes. There is a uniform reading by characteristic-zero algebraic numbers $b_{k,r}$:
$$
           c^r S_{k,r}
                 =\frac{\bar\pi^{k+r+1}}{t(\bar\pi)}
                                  \widetilde b_{k,r}.                  \tag{2}
$$
For $n=k+r+1\equiv1\bmod6$ these numbers have the exact formula
$$
 b_{k,r}=6(-1)^{k+r}k! A^{-r} f^{k-r}
              \frac{\bar\Omega^r}{\Omega^{k+1}}\,
                        L^{(f)}(\bar\psi^{\,n},k+1).                  \tag{3}
$$
The Euler convention in (3) omits all primes dividing $f$, precisely the unit restriction in the original table. In particular, along $k+r=p-1$ the actual inverse-angle readings $\sum a^{-k}\partial^kG([a]V)$ give every interior critical argument $2,\ldots,p-1$ of the same power $\bar\psi^p$. The middle entry uses the quadratic character and the central critical argument $(p+1)/2$. Formula (1) includes the [first-derivative moving inverse-angle reciprocity](2026-12-13-the-native-moving-inverse-angle-is-a-forward-angle-of-the-actual-moving-derivative-with-an-exact-phase-and-a-characteristic-zero-trace-correction.md).

## Uniform integral separation of the top principal part

Take $F_{k,r}=(E_1^*)^r\partial^kG$. In the notation of the [old principal-part spectrum](2026-12-13-the-entire-old-principal-part-spectrum-and-a-unit-on-every-fixed-positive-etale-moment-of-the-original-first-derivative-in-its-unit-class.md) its unique top antiholomorphic component $P_{k,r}$ has at $-P$ the pure principal part
$$
          (-1)^{k+r}k!r_P\,\frac{(\bar z/A)^r}{z^{k+1}}.              \tag{4}
$$
There are no other principal parts in that component: $\partial^kG$ is regular at zero and has only its leading order $k+1$ at each old pole. The chosen component is in the complement to constants for an old-trivial non-real isogeny $\delta$ and has eigenvalue $\delta^{k+1}\bar\delta^{-r}$. It is regular at $O$. Define $b_{k,r}=P_{k,r}(O)$.

Every actual polar label $(i,j)$ of $F_{k,r}$ satisfies $1\le i\le\max(r,k+1)\le p-1$, $0\le j\le r\le p-2$. Use the two actual old-trivial auxiliary isogenies with marked residue pairs $(g,1),(1,g)$ for a generator $g$ of $\mathbf F_p^\times$, as in the [two-projector integrality argument](2026-12-13-two-integral-auxiliary-isogeny-projectors-reach-the-moving-inverse-character-and-identify-its-precise-first-digit-with-the-adjacent-old-hecke-value.md). Their eigenvalues distinguish all pairs modulo $p$. The norm eigenvalues of the constant component could collide only with $(1,p-2)$. This would require $r=p-2$, where the only top label has $i=k+1\ge2$. It follows by Lagrange interpolation in the two operators that every characteristic-zero spectral projector uses coefficients integral at the testing place, throughout the square.

For clarity the evaluations of these projectors also remain integral simultaneously. At a prime-to-$p$ auxiliary division point other than $O$, disjoint from the old poles, $E_1^*$ is integral by the repeated chord addition formula; $\partial^kG$ is integral since the invariant vector field is integral and the old rational function is regular there. At $O$, the holomorphic constant term of $(E_1^*)^r\partial^kG$ requires only the first $r$ regularized coefficients of $z\zeta(z)$ and the coefficients through degree $r$ of the regular function $\partial^kG$. In an integral formal parameter the latter function has integral coefficients regardless of $k$. The inverse elliptic logarithm through degree $r+1\le p-1$ and the single integration giving the regularized zeta coefficients use no denominator divisible by $p$. Thus the constant term of every auxiliary trace, including products of the auxiliary operators, is integral. The same holds after permuting the old labels by $\bar\pi$: insert an auxiliary isogeny in its old residue class, prime to $p$, and remove its unit scalar on each component.

Take the constant term at the origin of $\pi^r I_{\bar\pi}F_{k,r}$, where $I_\alpha$ sums over the $\alpha$-fiber. Modulo $\pi$ only $P_{k,r}$ survives, with scalar $\bar\pi^{k+1}/t(\bar\pi)$. In the original sum the regularized origin drops out since $r>0$. The [absolute marked zeta coordinate](2026-12-13-the-exact-weil-pairing-and-the-absolute-opposite-zeta-index-from-the-same-division-quotient-that-recovers-the-native-unit-measure.md), or its first-layer additive form, gives $\widetilde{\pi E_1^*([a]V)}=ac/\widetilde{\bar\pi}$. Here $[\pi]$ on the opposite line reduces as the scalar $\widetilde{\bar\pi}$ in the rational label field. This proves (2) with the indicated phase. The six-unit condition follows from $\partial^kG([u]X)=u^{-k}\partial^kG(X)$, since the numerical label of the CM unit $u$ on this étale line reduces to $\bar u$ at the testing place.

## The physical lattice and its dual

For $k>r+1$ there is an absolutely convergent representation of the entire component:
$$
 P_{k,r}(z)=(-1)^{k+r}k!A^{-r}\sum_{P,\lambda\in\Lambda}^{*}
              r_P\frac{\overline{z+P+\lambda}^{\,r}}
                            {(z+P+\lambda)^{k+1}}.                    \tag{5}
$$
The star means that $P$ runs through the actual old labels and $\lambda$ through the full lattice, away from the poles of the function. Its local principal parts are (4). Rescaling the lattice under an old-trivial isogeny gives the designated eigenvalue. These two properties characterize the component: a smooth periodic polyanalytic difference is constant by Fourier expansion and the eigenvalue differs from the norm.

At all $k,r\ge1$ the same formula is valid by continuation. Insert $|z+P+\lambda|^{-2s}$ in the summand. For $v=z+P+\lambda$, write that summand as $\bar v^{\,n}|v|^{-2(k+1+s)}$, $n=k+r+1>0$. Its Mellin expression uses the translated lattice theta sum of $\bar v^{\,n}e^{-t|v|^2}$. As $t\to0$, Poisson summation has zero constant dual frequency, since the polynomial is harmonic and has positive degree. All other frequencies decay exponentially up to a power of $t$. At infinity the sum decays exponentially off the old poles. The resulting Mellin continuation is regular at $s=0$. Near an old pole subtract its one singular summand; the rest is smooth there by the same split-at-one theta integral, including after finitely many coordinate derivatives. Off the poles the $(r+1)$st antiholomorphic derivative vanishes at $s=0$: termwise differentiation in the initial half-plane includes the factor $-s$, and the differentiated lattice sum has angular degree $k>0$ with the same regular continuation. The isogeny eigenvalue specializes to the same one as in (5). Thus the continued sum is precisely $P_{k,r}$. Evaluating at zero, writing $v=\Omega d/f$ and grouping the six associates of each ideal gives (3), also at the central argument. Indeed $\bar\psi((d))^{\,n}=t(d)\bar d^{\,n}$ under the permitted unit class.

For $r>k+1$ there is a second, absolutely convergent expression. Apply $\partial_{\bar z}^{\,r+1}$ to (4) in distributions. The identity $\partial_{\bar z}(1/z)=\pi_{\rm real}\delta_0$ and $\bar z\,\partial_z^j\delta_0=0$ show that the result for the whole component is
$$
       (-1)^r\pi_{\rm real}r! A^{-r}
                    \sum_P r_P\partial_z^k\delta_{-P}.
$$
The constant Fourier coefficient of the component itself vanishes by its trace eigenvalue. In the convention $\langle z,w\rangle=\exp((z\bar w-\bar z w)/A)$, the nonzero coefficients at $w\in\Lambda$ are therefore
$$
      -r!A^{-k}\frac{\bar w^k}{w^{r+1}}
                                \sum_P r_P\langle P,w\rangle .         \tag{6}
$$
This follows using the derivative multipliers $\bar w/A,-w/A$ and $\operatorname{area}=\pi_{\rm real} A$. The coefficients are absolutely summable when $r>k+1$, and the component is continuous at every old label in that range. The [full original Gauss normalization](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md) gives $\sum_P r_P\langle P,\Omega d\rangle=-t(d)$, including the zero outside the original unit support. Comparing (6) at zero with (5) for the reversed pair gives
$$
                         b_{k,r}=f^{\,k-r} b_{r,k}                     \tag{7}
$$
in the permitted class: $k+r$ is even. If $k\ne r$ in this class, then $|k-r|\ge2$, so one of the two absolutely convergent comparisons always applies. For $k=r$ (7) is immediate. Equation (2) now proves (1) on the entire square.

For fixed $k>r+1$ the Euler product in (3), in unitary normalization, is at $(k+1-r)/2>1$ and is nonzero. For fixed $r>k+1$, apply (7). Each resulting algebraic nonzero number is a unit outside finitely many places. This proves the fixed-pair assertion. In particular $S_{4,2}$ is a unit on the original untranslated table at all sufficiently large ordinary primes. For growing pairs (2) reads the specified critical value modulo the marked prime; characteristic-zero nonvanishing away from the middle alone does not force a unit at those moving primes. The special-fiber quadratic middle reading also leaves the original usual primary infinitude question open.
