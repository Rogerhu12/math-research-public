# R2985 — Fixed additive antiderivatives of two unary theta sections give independent elliptic logarithms at every connected division level

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-fixed-additive-antiderivatives-of-two-unary-theta-sections-give-independent-elliptic-logarithms-at-every-connected-division-level.md)。以下保留全部证明正文。

# Fixed additive antiderivatives of two unary theta sections give independent elliptic logarithms at every connected division level

Use the original coefficient $225$ and coefficient $25$ rows, denoted by $A,C$ respectively, on $E_1:y^2=x^3+1$ in the common degree $M=360$ frame. Let $S_D$ be the corresponding reduced holomorphic section, $D=A,C$. Take the **fixed** germs in the Néron parameter $t=-x/y$
$$
                 H_D(0)=0,\qquad dH_D=S_D\,\omega_1 ,
                    \qquad \omega_1=dx/(2y).                            \tag{1}
$$
Here the scalar representative is the reduced sigma one, namely $\sigma^M$ times the old elliptic function. Integration in (1) means formal integration from the origin. All Taylor coefficients belong to a fixed number field.

Take any sufficiently large ordinary prime $p=\pi\bar\pi$ on the strong ray of the [individual tensor identities](../notes/2026-12-13-the-individual-two-variable-artin-and-eisenstein-periods-are-translates-of-the-actual-physical-unary-tensor-products.md), imposing also $\pi\equiv\bar\pi\equiv1\bmod 2M$ by a fixed enlargement. Write $\omega_p$ for Teichmüller, $\gamma=1+p$. Let $P_b$ generate the connected line $E_1[\pi^b]$. The following $2p^{b-1}$ numbers at **each** $b\ge1$ are linearly independent over $\overline{\mathbf Q}$:
$$
            Z_{D,b}(j)=
            \sum_{\epsilon\in\mu_{p-1}}\epsilon^{-1}
                   H_D([\epsilon\gamma^j]P_b),\qquad
              D=A,C,\quad j\bmod p^{b-1}.                              \tag{2}
$$
Each belongs to the $\overline{\mathbf Q}$-linear span of $p$-adic elliptic logarithms of algebraic points on $E_1$. Within this span, the two rows at level $b$ generate the direct sum of the original inverse-point lines for all wild characters of conductor dividing $p^b$, including the trivial character. The spans for either row are therefore nested, even without a compatibility requirement on the generators. In particular no nonzero algebraic linear combination of (2) is algebraic.

## The connected trace scalar on the whole chart

We recall why on this ray the connected Euler calculation applies to both rows with a common nonzero algebraic scalar. In the normalization of [ordinary Euler separation](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) write
$$
       W=\pi^{-1}\operatorname{Tr}_{[\pi]}[\bar\pi]^*
            \quad\text{on }H^0(E_1,\mathcal O(M[O])).
$$
The two pullbacks use the same reduced rigidification of degree $pM$. The operator $W$ is scalar. Indeed in the complex frame with $A_\Lambda=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$ the unitary translations by $q\in M^{-1}\Lambda$ act by
$$
  T_q^M S(z)=e^{-M(\bar q z+|q|^2/2)/A_\Lambda}S(z+q).
$$
Pullback by $\alpha=\pi,\bar\pi$ intertwines $T_{\alpha q}^M$ with $T_q^{pM}$ by substitution. The former equals $T_q^M$ since $\alpha q-q\in 2\Lambda$ and $M$ is even, by the reduced quasi-period law. Trace is the adjoint of pullback up to the degree with the Gaussian metric and probability Haar measure. Thus $W$ commutes with all these translations. Their commutator on a basis of $M$-division gives a primitive $M$th root, hence an eigenvector of the first and its $M$ translates by the second form an eigenbasis with distinct eigenvalues. This proves scalarity.

To check nonvanishing, let $s=[\bar\pi]^*S$ with $S\ne0$. The orthogonal projection onto the image of $[\pi]^*$ is averaging over the kernel of $[\pi]$ with its descent action. The corresponding action of the kernel of $[\bar\pi]$ fixes $s$. The two actions on the common line have cross commutator the perfect Weil pairing of the two complementary order-$p$ lines raised to a $p$-unit power ($M$ up to sign). This follows also by substituting the translations at degree $pM$, since scalar changes to the descent lifts do not affect the commutator. Thus all the $p$ translates of $s$ in the average lie in distinct orthogonal character spaces for the other kernel. The average cannot vanish. Write $W=\eta\,\mathrm{id}$; $\eta$ is algebraic by the two algebraic rigidified pullbacks and trace.

Use a multiplicative parameter $1+T$ with $\omega_1=\Omega_p\,d\log(1+T)$ on the ordinary disk. Transport this marking also to the maximal-order common source of the two-variable periods through the fixed algebraic isomorphism. The measures $\mu_D$ with Amice transform $S_D$ in this parameter are integral. Integration in the local parameter only divides by positive integers, so (1) converges throughout the open disk. By the connected trace identity just cited,
$$
    \mu_D|_{p\mathbf Z_p}=(\eta/\bar\pi)[\pi/\bar\pi]_*\mu_D .
                                                                         \tag{3}
$$
In particular on the projected wild series $U_D$ of the unit restriction, at $X_n=\gamma^n-1$ for $p-1\mid n$, $n\ge0$,
$$
        U_D(X_n)=\Omega_p^n u_{D,n}
             (1-(\eta/\bar\pi)(\pi/\bar\pi)^n),                         \tag{4}
$$
where $u_{D,n}$ is the algebraic full Néron derivative. At every finite wild character, $U_D$ has algebraic value. Indeed on a residue class the measure is obtained by finite additive Fourier inversion from the evaluations $S_D(P)$ at connected torsion. The [three division-function calculation](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) for sigma at such points is independent of the section degree. Its rational identities apply before raising to $M$, and the elliptic factor is algebraic. The origin is evaluated directly.

## Algebraicity of the translation at inverse weight

In the tensor identities write $L_p(Z)=(1+Z)^{r_p}$. Then
$$
                         \gamma^{r_p}\in\overline{\mathbf Q}.          \tag{5}
$$
Indeed take a single positive classical $n$ of the strict progression with opposite weight zero. The undepleted algebraic reference value, converted to the Igusa frame and depleted, shows $J_C(X_n,0)\in\Omega_p^{1+n}\overline{\mathbf Q}^{\times}$. The conversion is the same $\Omega_p$ times an algebraic constant by the transported marking, and the two deletion factors are algebraic. The initial Eisenstein evaluation likewise gives $J_C(0,0)\in\Omega_p\overline{\mathbf Q}^{\times}$. All these reference values are units. By (4), $U_C(X_n)\in\Omega_p^n\overline{\mathbf Q}^{\times}$. The identity
$$
       \gamma^{nr_p}=\frac{J_C(X_n,0)U_C(0)}
                              {J_C(0,0)U_C(X_n)}
$$
now proves (5). In particular $L_p(z_\chi)$ is algebraic and nonzero for $z_\chi=\gamma^{-1}\chi(\gamma)-1$ and every finite wild character $\chi$, since the remaining factor is a power of a root of unity.

Write $R_A=B$, $R_C=C$ for the two period labels. For every auxiliary finite wild $\nu$, putting $Y_\nu=\nu(\gamma)-1$, the tensor identities and (5) give
$$
             J_{R_D}(z_\chi,Y_\nu)\ \in\
                  \overline{\mathbf Q}^{\times}\,\Omega_p U_D(z_\chi).
                                                                         \tag{6}
$$
Indeed $c_p\in\Omega_p\overline{\mathbf Q}^{\times}$ and $U_C(Y_\nu)$ is algebraic and a unit. For a given finite list choose $\nu$ deeper than all its members and of conductor at least $p^4$. The [inverse-point logarithm and disjoint character spaces](../notes/2026-12-13-every-inverse-weight-value-of-the-genuine-ordinary-point-quotient-is-transcendental-and-both-normalized-rows-are-linearly-independent.md) identify these left sides with logarithms of nonzero vectors in distinct finite-character components of the algebraic CM point space. We may take $E_1$ for the base curve there. The scalar extension uses the specified holomorphic embedding. Thus the $\Omega_p U_D(z_\chi)$ for both rows and all finite wild $\chi$ are independent over $\overline{\mathbf Q}$ and each spans the indicated point-logarithm line. They remain independent on adjoining 1. For this last assertion apply the same $p$-adic analytic subgroup theorem to a power of $E_1$ times $\mathbf G_a$, using a basis of the occurring actual points modulo torsion over the CM endomorphism field and the additive coordinate 1. Proper subgroups impose a CM relation or zero additive projection, since the two types have no common nontrivial algebraic quotient.

## Fourier transformation of the fixed primitives

Choose compatible roots $\zeta_{p^i}$ so that the multiplicative coordinate of $P_b$ is $\zeta_{p^b}$. For each wild $\chi$ at level $b$ put $\rho=\omega_p\chi$ and let $p^a$ be its exact conductor; thus $a=1$ for $\chi=1$. Write $k=b-a$, $u=\bar\pi^{-2}$ in the completion at $\pi$, and
$$
              G_a(\rho^{-1})=\sum_{v\bmod p^a}^{*}
                                 \rho^{-1}(v)\zeta_{p^a}^v .
$$
Then
$$
 \sum_{j\bmod p^{b-1}}\chi(\gamma)^{-j} Z_{D,b}(j)
  = G_a(\rho^{-1})\left(\frac{\eta}{\bar\pi}
                     \frac{\rho(u)}{u}\right)^k
                          \Omega_p U_D(z_\chi).                         \tag{7}
$$
To verify this on the whole open disk, the parameter expression for (1) is
$$
      H_D(T)=\Omega_p\int_{\mathbf Z_p}
                       \frac{(1+T)^x-1}{x}\,d\mu_D(x),
$$
using $\log(1+T)$ at zero. The coefficients $\binom{x}{j}/x=\binom{x-1}{j-1}/j$ ensure uniform convergence on every smaller closed disk, and differentiation and the initial constant prove the identity. The Fourier sum at the left of (7) is the sum over all units $v\bmod p^b$ with weight $\rho^{-1}(v)$. Its constant terms disappear. At $x=0$ the logarithm vanishes on roots of unity. For $x\ne0$ the additive character sum vanishes off $v_p(x)=k$ by primitivity. On this shell it is $p^k G_a(\rho^{-1})\rho(x/p^k)$. By iterating (3) this shell is obtained from the unit restriction by $x=p^ku^k y$ with measure factor $(\eta/\bar\pi)^k$. The $p^k$ cancels in division by $x$ and $\rho(y)/y=\chi(y)/\langle y\rangle$, proving (7).

The factors preceding $\Omega_p U_D(z_\chi)$ in (7) are nonzero algebraic numbers, including for the imprimitive characters. Ordinary finite Fourier inversion now proves all assertions concerning (2). This establishes exact independence for these fixed additive primitives at one study prime at a time. The first logarithmic moment in the original central direction is still to be shown nonzero at infinitely many primes.
