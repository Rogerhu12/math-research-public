# The entire old principal-part spectrum and a unit on every fixed positive étale moment of the original first derivative in its unit class

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, $D=\partial G$, with $G=f^{-1}\sum_d t(d)E_1^*(X+T_d)$ the [original old function](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md). Fix $r\ge5$, $r\equiv5\bmod6$. For all sufficiently large ordinary $p=\pi\bar\pi$, take a generator $T$ of $E[\pi]$ and view this line at the étale place over $\bar\pi$. Then
$$
                         \sum_{a\in\mathbf F_p^\times}a^r D([a]T)
                                      \ne0 \quad\bmod\bar\pi .         \tag{1}
$$
Equivalently the original characteristic-zero resolvent with character $\omega^{-r}$ is a unit at $\lambda^c$, where $\omega$ is tautological at $\lambda$ over $\pi$. If $(r,p-1)=1$, this is an explicitly specified conjugate of the original primitive-character value over $K$ since $-r\equiv1\bmod6$. The theorem concerns the untranslated $D$ throughout.

More precisely there is a fixed nonzero algebraic number $b_r$ determined by one old principal part. With $c\ne0$ the additive residue constant for the chosen $T$ in the [étale coordinate formula](2026-12-13-a-fixed-finite-set-of-rational-torsion-translates-gives-an-exact-connected-tame-leading-term-and-an-opposite-etale-unit-at-every-large-split-prime.md), one has
$$
      (-c)^r\sum_{a\ne0}a^r D([a]T)
        =t(\pi)^{-1}\,\widetilde{\pi}^{\,2}\,\widetilde b_r.          \tag{2}
$$
Tildes mean reduction in the residue field of $\lambda^c$.

## Simultaneous diagonalization with a fixed old endomorphism

Write $z$ for the invariant complex coordinate and $A_\Lambda=\operatorname{area}(\mathbf C/\Lambda)/\pi_{\rm real}$. Let $S=E[f]$ and consider functions of antiholomorphic degree at most $r$, polynomial in $E_1^*(X)$ with elliptic rational coefficients over $\overline{\mathbf Q}$, having poles in $S$. Bound the negative holomorphic exponents in their local expansions by a fixed integer $d$. In the expansion at $P$ use $z$ centered at $P$ and the second variable $\bar z/A_\Lambda$. The completed zeta has second-variable coefficient $-1$ and algebraic holomorphic coefficients, including its value at every old point away from zero. Thus the vector $J$ of all coefficients of $z^i(\bar z/A_\Lambda)^j$ with $-d\le i<0$, $0\le j\le r$ is algebraic. Its kernel is the constants. Indeed a kernel element extends smoothly to the entire torus and satisfies $\partial_{\bar z}^{r+1}F=0$. Its nonconstant Fourier coefficients vanish. These facts also give finite dimensionality of the space.

For an integral CM endomorphism $\alpha$ prime to $f$ put
$$
                  I_\alpha F(W)=\sum_{[\alpha]X=W}F(X).
$$
The space is stable under these commuting operators. Algebraicity follows by substituting $E_1^*(X)=\bar\alpha^{-1}(E_1^*(W)-Z_\alpha(X))$, where $Z_\alpha$ is rational by the zeta addition law, and tracing the resulting elliptic functions. The polar part at $[\alpha]P$ receives just the contribution of $P$: all other preimages are regular. Thus
$$
  J(I_\alpha F)_{[\alpha]P,i,j}
                   =\alpha^{-i}\bar\alpha^{-j}J(F)_{P,i,j}.           \tag{3}
$$
The constants have eigenvalue $\alpha\bar\alpha$. Choose one fixed $\alpha_0\equiv1\bmod f$ with distinct coprime nontrivial valuations at a split pair, for example a positive power of a generator of one split prime away from $f$ which is one modulo $f$. Then none of the principal-part eigenvalues can equal its norm, because $j\ge0$. The commuting family has a common algebraic splitting into the constants and the complement on which $J$ is injective. On this complement (3) gives its full action, including when several old poles have the same weight. In particular there is no unspecified additive constant in transferring a principal part. For $\alpha_0$ the different exponent pairs are also distinct, by the two valuations.

Apply this to $F_r=E_1^*(X)^r D(X)$, taking $d$ large enough for its old poles and $O$. At its top antiholomorphic degree the only negative exponent is $i=-2$: $D=-f^{-1}\sum_d t(d)\wp(X+T_d)$ has just the old double poles and is regular at $O$. Let $P_r$ be the $\alpha_0$-spectral projection of $F_r$ onto the weight $(i,j)=(-2,r)$, as an actual function in the common complement. Its only principal parts are
$$
          \frac{(-1)^{r+1}}{f}t(d)\,
             \frac{(\bar z/A_\Lambda)^r}{z^2}
                         \qquad\text{at }-T_d .                       \tag{4}
$$
It is regular at $O$. Put $b_r=P_r(O)$. Multiplication by $\pi$ permutes the old labels, so (3) gives $I_\pi P_r=t(\pi)^{-1}\pi^2\bar\pi^{-r}P_r$.

For fixed $r$, the other spectral projections of $F_r$ are fixed algebraic functions. Their finitely many old-label permutations lie in the same fixed algebraic space. A permutation alone preserves its corresponding principal-part subspace, by (3) after division by its nonzero scalar. Extract the coefficient with $i=j=0$ at $O$, which agrees with ordinary evaluation at regular points. After multiplication by $\bar\pi^r$ every component of smaller antiholomorphic degree vanishes modulo $\bar\pi$, including the constant component multiplied by $p$. All old algebraic values and all the finitely many projected constant coefficients are integral outside a finite set. The regularized contribution of $F_r(O)$ itself also vanishes after the same multiplication. On the other preimages $[a]T$ formula (2) for $Z_\pi$ in the cited étale coordinate gives
$$
               \widetilde{-\bar\pi E_1^*([a]T)}=ac.
$$
Indeed evaluate $Z_\pi(V+[a]T)-Z_\pi(V)$ at a noncoincident old $V$. The rational correction in the zeta addition law is integral, so multiplication by $\bar\pi$ kills it in the residue field. This proves (2).

## Nonvanishing of the fixed algebraic coefficient

The function $P_r$ is integrable, even continuous at its old singularities since $r>2$. Its average is zero: its $\alpha_0$-trace eigenvalue has modulus $|\alpha_0|^{2-r}$, whereas the integral of a trace multiplies by $|\alpha_0|^2$. In distributions $\partial_{\bar z}(1/z)=\pi_{\rm real}\delta$ and $\partial_{\bar z}(1/z^2)=-\pi_{\rm real}\partial_z\delta$. Consequently $\partial_{\bar z}^{r+1}P_r$ is a nonzero fixed scalar times $\sum_d t(d)\partial_z\delta_{-T_d}$. To see the assertion directly for the local term (4), differentiate $r$ times to obtain $r!/z^2$ as a finite-part distribution; the possible intermediate delta terms vanish since $\bar z\partial_z\delta=0$. The smooth polyanalytic remainder contributes zero. At a nonzero dual lattice frequency $w$, the coefficient of $P_r$ therefore equals a nonzero frequency-independent scalar times
$$
       \frac{\bar w}{w^{r+1}}\sum_d t(d)\langle T_d,w\rangle ,
$$
using $\langle z,w\rangle=\exp((z\bar w-\bar z w)/A_\Lambda)$ and the corresponding period lattice. Since the coefficients are $O(|w|^{-r})$, the Fourier series converges absolutely and gives the value $b_r$ by setting $X=O$.

For clarity, the finite transform introduces no possible zero of this entire sum. The Weil pairing is perfect on the old lattice quotient modulo $f$. Up to a unit change of local additive generator, the Fourier transform of the primitive finite character at a conductor prime is supported on one valuation if that prime is overpowered in the modulus. On its supported shell it is a nonzero local Gauss scalar times a unit character; this follows by summing on the kernel of reduction to the primitive modulus. At a prime of norm $Q$ where the character is unramified and the chosen modulus has exponent $a\ge1$, the transform of the unit indicator has values $-Q^{a-1}$ at valuation $a-1$, $Q^{a-1}(Q-1)$ at valuations at least $a$, and zero below. Multiplication by the remaining angular Euler variable $z$ therefore gives the factor $Q^{a-1}z^{a-1}(Qz-1)/(1-z)$, nonzero for $|z|=Q^{-r/2}$ and $r>2$. The ramified shells likewise give nonzero scalars.

Away from $f$, after writing $w=\Omega d$ the summand has radial weight $|d|^{-r}$ and angular phase $(\bar d/|d|)^{r+2}$. The finite Fourier coefficient at a unit multiple $u w$ transforms by $u$ for $u\in\mu_6$, because $t(ud)=u t(d)$ and the pairing conjugates the multiplier. Since $r+2\equiv1\bmod6$, the summands descend to ideals with six identical generators. The multiplicative unit phases away from the old modulus follow from the same change of variable in the finite transform by any residue unit. The result is a nonzero scalar times an imprimitive unitary Hecke Euler product at $s=r/2>1$, with precisely the nonzero local adjustments above. Its absolute convergence gives $b_r\ne0$. Now (2) proves (1). Taking fixed $r$ supplies arbitrarily many specified étale units while leaving the single moving exponent $r=p-2$ outside the fixed-exponent integrality argument.
