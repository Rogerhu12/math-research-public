# R1820 — The connected and étale ordinary axes of the fixed rational function at every large split prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-connected-and-etale-ordinary-axes-of-the-fixed-rational-function-at-every-large-split-prime.md)。以下保留全部证明正文。

# The connected and étale ordinary axes of the fixed rational function at every large split prime

Keep the function $B$ on the rotation quotient of $E=E_{225}$ in [the integral division equation](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md). Write $G(P)=B(w(P))$. For each sufficiently large split prime $q$ of $K=\mathbf Q(\omega)$ and either marking $\mathfrak q$ put
$$
    \pi=\psi(\mathfrak q),\qquad \rho=\bar\pi,\qquad
    r_q=\operatorname{corank}_{\mathbf Z_q}\operatorname{Sel}_{q^\infty}
                                      (E/\mathbf Q).
$$
Thus $q=\pi\rho$, $v_{\mathfrak q}(\pi)=1$, and both generators have $\epsilon$-value one. We do not impose a residue class of $q$ at the old primes. In particular $q\equiv7\bmod36$ is allowed.

Use $W$, the completed unramified integers at the marked place, and a formal multiplicative coordinate for the connected group over $W$. Let $\mu$ on $\mathbf Z_q$ be the Amice measure of $G$ in that coordinate. For the other direction choose $Q_m$ primitive in $E[\rho^m]$ with $[\rho]Q_{m+1}=Q_m$. Write
$$
        \vartheta(b+q^m\mathbf Z_q)=\rho^{-m}G([b]Q_m).
$$
Then $\vartheta$ is a bounded $W$-measure. On $\mathbf Z_q^\times$ **both** measures, after pushforward by $x\mapsto\langle x\rangle$, belong to
$$
              I^{r_q}\subset W[[1+q\mathbf Z_q]],                 \tag{1}
$$
where $I$ is the augmentation ideal. This is a statement about the actual values before any depletion on the opposite axis. It gives the following two integral consequences for $a\in\mathcal O_K$.

* If $a$ topologically generates $\mathcal O_{K,\mathfrak q}^\times/\mu_6$, then $G$ in the entire connected formal ring belongs to $([a]^*-1)^{r_q}W[[\widehat E]]^{\mu_6}$.
* If $a$ topologically generates $\mathcal O_{K,\bar{\mathfrak q}}^\times/\mu_6$, the tuple of $G$ on the primitive $\rho^m$-points modulo rotations belongs to the $r_q$th difference image in the full integral permutation module, for **every** $m\ge1$.

## The simultaneous measure without an old splitting restriction

We spell out the change from [the two ordinary division directions, (1)–(4)](../notes/2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md). There the generators were one on the whole old ray. Here $\epsilon(\pi)=\epsilon(\rho)=1$ suffices. Indeed $\epsilon(v)=v^{-1}$ on $\mu_6$ and $\psi((c))=\epsilon(c)c$ at ideals prime to the old modulus. In the completed-zeta distribution the translations by $T_b$ are permuted by each generator $\alpha=\pi,\rho$ according to $b\mapsto\alpha b$. The actual weights $t(b)=\bar\epsilon(b)$ are unchanged. Consequently
$$
            \sum_{T\in E[\alpha]} G(Z+T)=\alpha G([\alpha]Z).
                                                                    \tag{2}
$$
All coefficients needed from the old translates are unramified at the marked place by good reduction and prime-to-$q$ torsion. In particular they are available over $W$ even when the individual marks do not split. The prime $q$ is nonanomalous. In fact $E$ has a rational point $(0,15)$ of order three, so $3\mid\#E(\mathbf F_q)$, whereas for large $q$ the Hasse bound would force $\#E(\mathbf F_q)=q$ if $q$ divided this order.

Choose $P_n$ in $E[\pi^n]$ compatible under $[q]$ and corresponding to $\zeta_n$ in the multiplicative coordinate. For the two variables use
$$
 \beta_{n,m}(x,b)=\frac{\rho^{-m}}{q^n}
       \sum_{a\bmod q^n}\zeta_n^{-ax}
       G([a\rho^{-m}]P_n+[b]Q_m).
                                                                    \tag{3}
$$
This formula includes $m=0$ or $n=0$ by the zero-point convention. It is integral by the Amice transformation on each translated connected disk, and compatible by (2) and additive orthogonality. The disks meet no old poles. Its marginals are precisely $\mu,\vartheta$.

For clarity the identification of the simultaneous trivial tame branch after restriction to both units still has the exact old character. On primitive principal-unit characters $\nu,\kappa$ of conductors $q^n,q^m$ with $n,m>0$, summation in $x$ gives $\tau(\nu)\nu(a)^{-1}$ on units and zero on nonunits. Write $\Lambda=\pi^n\rho^m$. With the compatible markings represented by $P_n=d_1\rho^{-n}\Omega/\pi^n$ and $Q_m=d_2\Omega/\rho^m$ in the local residue rings, the new argument has numerator $c=d_1 a\rho^{-n}+d_2 b\pi^n\bmod\Lambda$. Adding the old translate gives numerator $z$ modulo $f\Lambda$ with $z\equiv fc\bmod\Lambda$ and $z\equiv d\Lambda\bmod f$ for the old index $d$. The only change in the old character computation could be $t(\Lambda)$, which is one. The lattice regrouping in the cited calculation therefore gives, for our factor $1/f$ in (1) of the division equation,
$$
  \nu(fd_1)\kappa(fd_2)^{-1}
          \frac{6}{\Omega}\frac{\tau(\nu)}{q^n}
       \big(\pi\nu(\rho)^{-1}\kappa(\pi)^{-1}\big)^n
                            L^{(fq)}(\varphi^{-1},0),
   \quad \varphi((z))=\psi((z))\nu(z_{\mathfrak q})
                                     \kappa(z_{\bar{\mathfrak q}})^{-1}.
                                                                    \tag{4}
$$
There are six equal associated generators, and $\Lambda\rho^{-m}=\pi^n$. One can first group in the absolutely convergent half-plane and then continue. The unramified value entering the Gauss factor after stripping $\nu\circ N$ is still $\pi\nu(\rho)^{-1}\kappa(\pi)^{-1}$, since $\pi$ is the actual Hecke generator. Thus [Bannai–Kobayashi, Theorem 3.11](https://arxiv.org/pdf/math/0610163) identifies exactly the same Katz branch up to a nonzero scalar and fixed group translations, with the second character inverted on ideals. These primitive identities determine the bounded series by Fourier inversion and boundedness as in the cited two-direction proof.

The Selmer determinant argument there for (4) of that proof now gives membership of this two-unit pushforward in $(X-1,Y-1)^{r_q}$. The ordinary local invariant checks use the nontrivial CM inertia character at its ramified place and the nonanomalous condition at the other place. The old ramified characters have order prime to $q$ and are unchanged. The two unit directions are independent by class number one and the prime-to-$q$ unit group, and the CM main conjecture on this component and the square-complex specialization used there require no splitting of the individual old translates. In particular the special fibre still has degree-one dimension $r_q$. The inclusion after inverting $q$ is integral since the quotient by the stated ideal power is free over $W$. This explains why neither the interpolation nor the Selmer comparison uses a principal-generator congruence modulo $f^2$ here.

## Removing one unit restriction in each direction

Take the second variable trivial on its units. The total over all $b$ recovers $\mu$. The part $q\mid b$ at level one contributes the connected function $\rho^{-1}G([\rho^{-1}]Z)$, by taking $b=0$ in (3). Thus restriction to units in the second variable multiplies the first unit measure by
$$
                        1-\rho^{-1}[\rho^{-1}].
$$
Here the bracket acts by multiplicative pushforward using the first local embedding. Similarly summing over $q\mid x$ uses the connected kernel average. At $n=1$ and fixed $b$, it is $\rho^{-m}(\pi/q)G([\pi b]Q_m)$ by (2). Hence restriction to units in the first variable acts on the second unit measure as $1-\rho^{-1}[\pi^{-1}]$, now using the second local embedding in the bracket. Both factors have unit augmentation $1-\rho^{-1}$ by nonanomalous reduction. Axis specialization of the two-variable ideal therefore gives (1).

## From the two axes to integral powers of one difference

The measures on units are invariant under $\mu_6$ by (1) of the division equation. Their modules decompose over the prime-to-$q$ rotations of order dividing $(q-1)/6$. On every nontrivial tame character of this quotient the difference $[a]-1$ is a unit when $a$ topologically generates. On the trivial character it generates the augmentation ideal of $1+q\mathbf Z_q$. The same statements hold for inversion of the action. This proves divisibility by the asserted power on units. For the étale direction push down to each finite level and multiply by the unit $\rho^m$. Passing between orbits and invariant tuples costs only the unit six.

For the connected direction the restriction of $\mu$ to $q\mathbf Z_q$ equals $\rho^{-1}[\pi]\mu$ by the average over $E[\pi]$ in (2), in the first local embedding. The unit restriction has total zero by (1) and $r_q\ge2$. Choose an integral unit-measure preimage under the $r_q$th power of the difference and, if needed, subtract its mass at the origin in the following construction. Explicitly if $\xi$ is this preimage and $c=\int d\xi$, the bounded measure
$$
              \sum_{j\ge0} \rho^{-j}
                         [\pi^j](\xi-c\,\delta_0)
$$
on $\mathbf Z_q$ converges on every locally constant test function because each sufficiently deep term vanishes on it. All partial sums are bounded in norm by one. Applying the difference power gives the original measure on each unit shell and total mass zero, hence exactly $\mu$ since $G(0)=0$. Under the multiplicative formal coordinate pushforward by $a$ is substitution by $[a]$. This proves the connected formal assertion, including the part at zero.
