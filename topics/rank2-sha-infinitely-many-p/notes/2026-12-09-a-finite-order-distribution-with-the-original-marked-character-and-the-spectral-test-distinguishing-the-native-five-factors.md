# A finite-order distribution with the original marked character, its exact height, and the spectral test distinguishing the native five factors

Use the curve, differential, lattice $\Lambda=\Omega\mathcal O_K$, area $A=A_\Lambda$, primitive $\chi$, and $w_B=\chi(b)/6$ at $B=\Omega b/90$ of [the native fivefold comparison](2026-12-09-the-exact-double-pole-of-the-five-native-fourier-factors-and-the-double-zero-on-their-unit-coordinates.md). Write $Z(z)=\zeta(z)-\bar z/A$ and $G(z)=\sum_B w_B Z(z+B)$. The following comparison retains this whole character and recovers this specific $G$ by differentiation.

Set $\Theta(z,w)=\sigma(z+w)/(\sigma(z)\sigma(w))$. For $z$ outside the lattice define
$$
 F_b^{\,c}(z)=[w^{b-1}]e^{-w\bar z/A}\Theta(z,w),\qquad
 T(z)=\partial_z^2\sum_B w_B F_4^{\,c}(z+B).                        \tag{1}
$$
The weight-two correction in the reduced theta function is zero for this hexagonal lattice. These are periodic completed values, with $\partial_z$ the Wirtinger derivative. In particular $F_1^{\,c}=Z$ and
$$
 (-A\partial_{\bar z})^3T=\partial_z^2G,\qquad T(vz)=vT(z)
                            \quad(v\in\mu_6).                        \tag{2}
$$
The differential identity holds on the complement of the old marks. Under $v$ the kernel $\Theta(vz,vw)$ gains $v^{-1}$, while the completion is invariant upon changing the two variables together. The two derivatives and $\chi(v)=v$ give (2). The poles and residues of the fixed $G$ are recovered from $\partial_z^2G$; its additive constant is fixed by $G(0)=0$. They give the same nonzero second radial period in [the original analytic rank certificate](2026-12-09-the-complex-analytic-rank-of-the-curve-with-coefficient-225-and-the-second-radial-period-of-its-native-fourier-kernel.md).

For every $\rho\in\mathcal O_K$ prime to $90$ the distribution relation of Bannai–Furusho–Kobayashi, Proposition 3.10, gives
$$
 \sum_{P\in E[\rho]}T(z+P)
     =\chi(\rho)^{-1}(\rho/\bar\rho)^3 T(\rho z).                    \tag{3}
$$
Indeed their factor before differentiation for $b=4$ is $\rho\bar\rho^{-3}$. Two holomorphic derivatives supply $\rho^2$, and multiplication by $\rho$ permutes the complete old marks. The local completed and translated conventions are related by their Definition 3.3; one takes the two derivatives in the germ with the translate fixed. See [the primary paper, §§3.1–3.2](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf).

The function $T$ is bounded on the punctured complex torus. Around a pole $z=0$ of the untranslated kernel write $\Theta(z,w)=1/z+R(z,w)$, where $R$ has a $1/w$ term and a jointly holomorphic remainder. The only contribution to $F_4^{\,c}$ that is singular before the two derivatives is $-\bar z^3/(6 A^3 z)$. Its two holomorphic derivatives have bounded absolute value as well. Translation and summation give the assertion at every marked pole. Values at the finitely many punctures are immaterial as distributions.

## What the original sieve and the trace characterize

Index complex Fourier characters by $a\in\mathcal O_K$ using a fixed generator of the dual lattice, so $e_a(\rho z)=e_{\bar\rho a}(z)$. The primitive old translation sum in (1) kills frequencies with $(a,90)\ne1$, including zero. To check primitivity for this pairing, on the $90$-grid the Fourier argument is obtained from $a$ by conjugation and a fixed unit after choosing a generator of the inverse different. The additive pairing is perfect with the marked dual lattice. At any nonprimitive frequency the local kernel of the additive phase contains an old-unit subgroup on which the primitive multiplicative character is nontrivial. At primitive frequencies the Gauss transform is nonzero. This is the same primitive DFT underlying the original function.

Let $V$ be any distribution on $E(\mathbf C)$ with this Fourier support and satisfying (3) for all such $\rho$. Its coefficients satisfy
$$
      \widehat V(\bar\rho a)
          =\chi(\rho)^{-1}\rho^2\bar\rho^{-4}\widehat V(a).          \tag{4}
$$
Translation on the left supplies the factor $N\rho$ on the surviving frequencies. Scalar pullback on the right renumbers them by $\bar\rho$. Since $\mathcal O_K$ is principal, (4) from $a=1$ fixes every allowed coefficient. In fact this argument works in distributions of arbitrary finite order, and on the compact torus Fourier coefficients determine the distribution. The nonzero $T$ in (1) realizes the line, by (2) and the marked poles of $G$. This is a uniqueness theorem for an actual single complex distribution satisfying all the isogeny equations at once.

## The algebraic values and both ordinary places

Take a sufficiently large split prime $p=\rho\bar\rho$ with $5\nmid p-1$, opposite connected ideal $(\rho)$ and marked ideal $(\bar\rho)$. Fix primitive $Q_m\in E[\rho^m]$ with $[\rho]Q_{m+1}=Q_m$. For $u\bmod p^m$ a unit let $s^5=u\bmod p^m$, with unique root $s$. Set
$$
 X_m(u)=\chi(\rho)^m(\bar\rho/\rho)^{3m}T([s]Q_m).                  \tag{5}
$$
These values are algebraic. The trace of $X_{m+1}$ over the $p$ unit lifts of $u$ is $X_m(u)$ by (3), since the lifted fifth roots constitute one full $\rho$-division fiber. Over $K$ the Galois argument of $X_m(u)$ changes by the fifth power of the scalar on $E[\rho^m]$. To check descent, the connection functions $L_i=[w^{i-1}]\exp(-\zeta(z)w)\Theta(z,w)$ are rational on the curve, by Proposition 3.7 of the cited paper. One has
$$
       F_4^{\,c}(z)=\sum_{i=0}^4 L_i(z) Z(z)^{4-i}/(4-i)! .         \tag{6}
$$
At torsion $S$ of order $M_S$ the value $Z(S)$ belongs to its coordinate field: take an integer $n>1$ congruent to one modulo $M_S$ and use $(1-n)Z(S)=n^{-1}D\log\psi_n(S)$, with $\psi_n$ the division function in the fixed differential. Equations (6) and $\partial_z Z=-\wp$ give the same assertion for its derivatives. Galois acts on the old $B$ through $\ker\eta$ and hence fixes their weights. In particular all the claimed reindexings use actual algebraic values.

There is a fixed finite set of bad primes outside of which the following estimates hold. At the opposite place $T$ has an integral germ on the connected origin disc reading the values in (5). In each summand $(6)$ use the old translated ordinary $Z$-germ and the rational connection functions at $B$. The ordinary sigma divided by its formal parameter is an integral unit, and its $Z$-pole cancels in translation to the nonzero prime-to-$p$ mark by the zeta addition formula. The invariant derivative preserves the integer ring. Translation to actual formal $p$-power points agrees by the division identity above, or Bannai–Furusho–Kobayashi Lemma 3.12 and Corollary 3.13. These assertions are also the translated ordinary sigma calculation in [the opposite comparison](2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md).

This integral germ is nonzero. Its holomorphic additive expansion is obtained by holding the antiholomorphic coordinate at zero in all of (1), including the fixed old translates. Before the two derivatives its principal part at a lift $s=\Omega x/90$ is
$$
                       \frac{r_s\bar s^3}{6A^3(z-s)},
                     \qquad r_s=-\chi(x)/6 .                         \tag{7}
$$
Translation of $\Theta$ to that lift multiplies the residue by $\exp(w\bar s/A)$ after including the fixed mark's exponential. On the edges of expanding fundamental-lattice parallelograms kept away from the old marks this holomorphic representative before the derivatives is $O(1+|z|^4)$ by the completion formula (6). Therefore for each $j\ge7$, $j\equiv1\bmod6$, Cauchy's formula yields
$$
 [z^j]T^{\rm hol}(z)
       =-\frac{(j+1)(j+2)}{6A^3}
           \sum_s\frac{r_s\bar s^3}{s^{j+3}}\ne0.                   \tag{8}
$$
The absolute sum has the convergent Hecke Euler product of the generator-independent ideal character after normalization, since individual terms have size $O(|s|^{-j})$. The fixed germ has a first nonzero coefficient of degree $j_0>0$ by (2) and rotation, algebraic in the local curve coordinate by (6). For all sufficiently large ordinary primes that coefficient is a unit. Consequently the opposite valuation of (5) is exactly $-3m+j_0/\varphi(p^m)$ for sufficiently large $m$ with $v_p(p)=1$.

At the marked place the étale point $P=[s]Q_m$ reduces to order $p^m$, so it avoids every old point after reduction. In $T(P)$ use $Z(P+B)=Z(P)+Z(B)+\text{rational addition term}$. The coefficient of $Z(P)^4$ in the undifferentiated sum is zero because $L_0=1$ and $\sum w_B=0$. Differentiation preserves the degree bound three in $Z(P)$, since $\partial_z Z(P)$ is rational. All its rational coefficients are integral at $P$ outside fixed exceptional primes. For $n=1+90p^m$ the division identity gives $v_p Z(P)\ge-m$: $n$ is a unit and both $P,[n]P=P$ reduce away from the identity, so $D\log\psi_n(P)$ is integral. For this last assertion, on the good smooth integral model the horizontal zeros and poles of the division function are the kernel of $[n]$ and the zero section; a local vertical scalar has zero logarithmic derivative. Thus the factor $(\bar\rho/\rho)^{3m}$ in (5) pays for the entire marked denominator. This argument does not assume that the unscaled étale value of $Z$ has bounded height.

At a fixed finite place away from $p$ pass to a good model after a fixed field extension if necessary; the curve has potential good reduction everywhere. The prime-to-residue-characteristic point $P$ retains its order and avoids the finitely many sections where the rational coefficients have poles. Their values have a uniform lower valuation there, and are integral away from a fixed set. For $Z(P)$ one can choose $n=1+t\,90p^m$ locally, such that $n$ is a unit and $v(n-1)$ is bounded by a fixed constant independent of $p,m$. The same division logarithmic derivative has a uniform lower valuation in the fixed original differential. Division functions in good coordinates differ by the change of differential and a constant, or equivalently one can compute the logarithmic derivative as that of their divisors on the good model. This gives fixed bounds at the exceptional places. Finally the multiplier in (5) has complex modulus one and the archimedean function $T$ is bounded, also after conjugation. It follows in the usual absolute Weil height that
$$
               h_{\rm abs}([1:X_m(u)])
                         =\tfrac32 m\log p+O(1).                     \tag{9}
$$
The constant may be taken uniform for sufficiently large $p,m$. Thus even a distribution on the original primitive character from which the original $G$ can be recovered has a trace-compatible family at the lower height scale.

## The discriminating Fourier data of the genuine product

Formula (8) at $j=5d$, $d\equiv5\bmod6$, compares the same angular degrees as the stationary-phase fifth-root observation. In that formula $\bar x^3/x^{5d+3}=N(x)^2\bar x/x^{5(d+1)}$. After the displayed derivative, sign and lattice factors have been removed, its ideal array for the character $\mathfrak n=(n)\mapsto n^{-(d+1)}$ is supported on exact fifth powers:
$$
       b_1(\mathfrak a^5)=N\mathfrak a^2\,\bar\psi(\mathfrak a),
              \qquad \sum b_1(\mathfrak n)N\mathfrak n^{-w}
                        =L(E,5w-2).                                 \tag{10}
$$
At $w=1$ the latter is regular and nonzero, by absolute convergence at $3$. The actual five-factor array instead has the double pole proved in [the native radial comparison](2026-12-09-the-exact-double-pole-of-the-five-native-fourier-factors-and-the-double-zero-on-their-unit-coordinates.md). The angular degree, primitive character, isogeny trace, and recovery of the rank-two first source do not suppress this difference. A deduction from low heights via (4) would require the arithmetic arrays at varying primes to define one finite-order complex distribution with these very support and full trace properties, together with an identification of its angular data. Local trace identities within individual division towers alone establish neither of these requirements.
