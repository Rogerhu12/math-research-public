# Binary and rotation cubic cancellation with all true pole multiplicities

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM with actual nonsplit normalizer image at $p>37$, $3\mid p+1$, quadratic quotient $K$ and $D=|\operatorname{disc}K|$. Suppose $\mathbf Q(E[2])$ is an $S_3$-field with quadratic subfield $K$. Over $K$ write $\beta$ for a nontrivial character on the three binary lines and $\psi$ for a primitive cubic character on the rotation group of the $p$-lines, both pulled back to $G_K$. Choose either orientation of each, and assume
$$
                 \theta=\beta\psi\quad\hbox{is unramified at }p.
$$
This allows **full** $p$-inertia on the original Cartan. In particular, if both characters ramify at $p$, exactly one relative orientation works, by the uniqueness of the tame cubic quotient of inertia. Both characters are inverted by conjugation. Let $f$ be the primitive ring conductor of $\theta$ and $M=D f^2$, using $f=1$ for the trivial character. For $4M<p$ set
$$
                   R=\left\lfloor\sqrt{(p-1)/M}\right\rfloor-1 .
$$
Then for $J=j(E)$,
$$
          \log\operatorname{den}(J)^{1/p}
              \le \frac{2(p-1)\log(p+1)}{R(R+1)}
              \ll M\log p .                                        \tag{1}
$$
There is no assumption that either splitting field contains the other, or that the local Fourier sums are units.

## 1. Forms for the product character

For nontrivial $\theta$ the argument of [R66 §3](R66-cubic-conductor-nonvanishing-and-tate-primes.md) applies to this anticyclotomic cubic character. It is trivial on rational idèles and has conductor $f\mathcal O_K$ with $p\nmid Df$. Apply the [initial coefficient construction](R2119-unimodular-initial-fourier-coefficients-for-the-actual-small-inertia-cubic-period.md) to $\theta$. Its proof depends only on these character hypotheses and inertness of $p$. Thus we have $h_k$ with $a_n(h_k)=\mathbf1_{n=k}$ through $R$, integral together with $h_k|W_p$ at all primes above every $\ell>p+1$. For each supporting newform $g$ the $\theta$ and $\theta^{-1}$ components of $A_g$ over the ring class field vanish after tensoring with characteristic zero.

For clarity this interpolation also works when $\theta=1$. Take the unweighted sum of the CM classes of the maximal order as $\Theta$. For the coordinate functionals of that construction, replace $\lambda_n$ for $1\le n\le R$ by
$$
            \lambda_n-(w_{R+1}/w_n)\lambda_{R+1},
$$
where $w_i$ is half the automorphism group order at the reduction of the principal class of conductor $i$. This kills the Eisenstein vector with coordinates $1/w_x$ and preserves the first $R$ coefficient columns by separation through $R+1$. The diagonal entry for $n$ is $[\mathcal O_K^\times:\mathcal O_n^\times]$: the maximal stable lattice is still $n\mathcal O_K$ and choices of source unit give distinct kernels modulo the stabilizing target units. These entries and the $w_i$ are units at all primes in question. Inverting the triangle and applying the same spectral argument gives the asserted forms. By [Cai–Shu–Tian, Theorem 1.2](https://doi.org/10.2140/ant.2014.8.2523) and [Bertolini–Darmon, Theorem B](https://www.math.mcgill.ca/darmon/pub/Articles/Research/16.Rigid-analytic%20/paper.pdf#page=3) this time $A_g(K)$ is finite. The trivial character is primitive of conductor one, the level is the single inert prime $p$, and the toric projection is Galois compatible as in [R69 §§5–6](R69-forgetful-maps-and-unconditional-rank-zero-quotient.md). The invariant part over the Hilbert class field is precisely the group over $K$ after rationalization.

## 2. A divisor on the ordinary prime-level curve

Give the three lines $A$ at two weights $u_A$ equal to the three distinct cube roots of unity so that $u_{\sigma A}=\beta(\sigma)u_A$ for $\sigma\in G_K$. On the $p$-lines $C$ use weights $v_{\sigma C}=\psi(\sigma)v_C$ defined in the same way on their three rotation classes modulo cubes. Form the degree-zero divisor with formal coefficients in $\mathbf Z[\zeta_3]$
$$
                Z=\sum_{A,C}u_Av_C[(E/A,\operatorname{image} C)]
                          \quad\text{on }X_0(p).
$$
Only the points carry Galois action here. Thus the divisor transforms over $K$ by $\theta^{-1}$. Its two integral components in the basis $1,\zeta_3$ are defined over the fixed field of $\ker\theta$ in $\overline{\mathbf Q}$ for the character on $G_K$, of degree at most six over $\mathbf Q$. This field is Galois by the inversion action. By §1 the image on every supporting simple quotient is torsion, component by component: after rationalization the weighted point vanishes, hence so do both rational coordinates. The same holds after subtracting at each summand its actual limiting cusp by Manin–Drinfeld. Both cusps are rational.

Consequently at each true pole the sum of primitives of $h_k|W_p$ from the respective cusps vanishes, with the displayed weights. This is the abelian logarithm argument of the [ordinary cubic denominator proof, §1](R2119-a-polynomial-denominator-bound-from-all-cubic-cusp-coefficients-at-once.md), applied to the two integral components. Both the lines and Tate parameters may be split by a finite local extension.

## 3. One physical Tate basis for the three binary isogenies

Let $\ell$ be a pole. The $p$-line Tate criterion gives $\ell\equiv\pm1\bmod p$, $\ell>p+1$, $p\mid-v_\ell(J)$, and $K$ is unramified there since the residual inertia is scalar. The binary Tate inertia would be a transposition at an odd pole order, impossible by the common quadratic field. Thus for the original Tate parameter $q$ choose $t^{2p}=q$ and put $m=v_\ell(t)=-v_\ell(J)/(2p)\ge1$. Quadratic twisting affects neither line marking. With a primitive root $\zeta=\zeta_p$, the finite $p$-lines have generators $\zeta^b t^2$.

The finite binary lines give the quotients with parameters $q'=\pm t^p$, by the identity on the multiplicative uniformization. Choose their $p$th roots $\pm t$. In the quotient the same finite line has label $b/2$ since $(\pm t)^2=t^2$, and raising a generator to the inverse of two modulo $p$ is allowed. The multiplicative binary line gives the quotient by squaring, with $q'=t^{4p}$ and label $2b$ in parameter $t^4$. The distinguished $p$-line remains multiplicative throughout.

In the quadratic algebra $\mathbf F_{p^2}$ fix $\tau^2$ a rational nonsquare and a cubic character $\kappa$ trivial on scalars. Up to a common cube root and inversion, $v_b=\kappa(b+a+c\tau)$ with $a\in\mathbf F_p$, $c\in\mathbf F_p^\times$, by sending the distinguished vector to $1$. Put
$$
                 S=\sum_{b\in\mathbf F_p}\kappa(b+\tau)\zeta^b
                              \in\mathbf Q(\zeta_3,\zeta).
$$
It is nonzero because $\Phi_p$ is irreducible over $\mathbf Q(\zeta_3)$ and the coefficients are not constant. It is real: the substitutions $b\mapsto-b$ and $b+\tau\mapsto b-\tau$ invert the character, since $-1$ is scalar. For the fixed local basis write $S_i=\sum_b v_b\zeta^{ib/2}$. For $p\nmid i$ it is a root of unity times the conjugate of $S$ with $\zeta\mapsto\zeta^{ci/2}$ and a fixed choice of action on $\zeta_3$, independent of $i$.

Under Fricke the finite-line primitives at each of the three quotients are the integrals of the standard series in the quotient parameter, with the specified label. Through order $R$, for the $k$th interpolating form the entire weighted primitive is therefore
$$
       \frac1k\left((u_++(-1)^k u_-)S_k t^k+
                                   u_\infty S_{4k} t^{4k}\right)    \tag{2}
$$
modulo terms of valuation at least $(R+1)m$. Here $u_+,u_-,u_\infty$ refer to the three binary kernels. A term with $4k>R$ is harmless. Integration in the local parameter $t^4$ cancels its derivative factor four. Distinguished $p$-lines start at exponent at least $p$. All higher terms have the asserted valuation by $nm-v_\ell(n)\ge(R+1)m$ for $n>R$, as in the ordinary cubic calculation. The coefficient $u_++(-1)^ku_-$ is always an $\ell$-unit: the sum of two different cube roots is the negative of the third and their difference has norm three.

At a single prime above $\ell$ we deduce, **in descending order of $k$**,
$$
                       v_\ell(S_k)\ge(R+1-k)m
                                    \quad(1\le k\le R).             \tag{3}
$$
Indeed if $4k\le R$ the inequality already established at $4k$ makes the second term of (2) vanish at the required precision. Otherwise this follows from its exponent alone. Thus there is no loss of the small indices to the multiplicative binary quotient.

## 4. Norm over all poles

The conjugates used in (3) correspond to distinct primes above $\ell$ even up to complex conjugation since $2R<p$ and $\ell\equiv\pm1\bmod p$. Reality of $S$ supplies two contributions for a conjugate pair, or residue degree at least two if conjugation fixes the prime. Summing gives
$$
              R(R+1)\sum_{\ell\ {\rm pole}}m_\ell\log\ell
                       \le\log|N_{\mathbf Q(\zeta_{3p})/\mathbf Q} S|.
$$
For either choice of $\kappa$, the sum of the finite weights is $-1$, by adding the missing distinguished line. Additive Parseval gives sum of squares $p^2-1$ over the $p-1$ nonzero frequencies. With the two choices of action on $\zeta_3$, the mean square over all embeddings is $p+1$. The log norm is at most $(p-1)\log(p+1)$. This proves (1), since the sum on the left before multiplication by $R(R+1)$ is $\log\operatorname{den}(J)/(2p)$.
