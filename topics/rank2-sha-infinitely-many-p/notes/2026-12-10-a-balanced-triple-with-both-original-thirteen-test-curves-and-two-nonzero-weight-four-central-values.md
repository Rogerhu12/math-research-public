# A balanced triple with both original thirteen-test curves and a nonzero weight-four component

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, let $\pi=(7+\delta)/2$ and let $v$ be the CM Hecke character of $E_{37}:y^2=x^3+37$, of algebraic type $(1,0)$. Put $r=\chi_{13}\circ N_{K/\mathbf Q}$, so $vr$ is the character of $E_{81289}$. Both elliptic curves have rational Mordell–Weil rank at least two. We construct two primitive nonzero weight-four central values from the ordinary first Lie derivatives at fixed $13$-torsion points in the [thirteen-translation test](2026-12-09-an-entire-thirteen-translation-test-on-two-fixed-curves-of-rank-at-least-two.md). Here “first Lie derivative” means $d/dz$ in characteristic zero, with $dz=dx/(2y)$ on $E_1$.

A balanced triple of fixed weight-two newforms has **both** elliptic curves as its actual degree-two factors after a Tate twist. The remaining factors are one of the two nonzero weight-four components and a self-dual weight-two component of sign minus. All the identities below are between primitive Euler-complete representations or functions. No numerical calculation of a derivative of a central $L$-value is used.

## The two nonzero primitive characters at thirteen

Retain the local basis $u_t=T_{tP_0}F(\bar\pi z)$, $t\in\mathbf F_{13}$, for $F=F_1$ of degree $74$ at $37$. If $t\ne0$, the section $u_t$ has a simple zero at the origin. To verify the multiplicity, write $X=x^3$ as in the original calculation. The two opposite kernels give the separable product
$$
 J=13X^4+52X^3+1536X^2+1024X+256,
 \qquad 13Q_1=J\,W,\quad
 W=X^4-212X^3+1248X^2+3136X-512.
$$
The remaining old factors are $x(X+1)(7X^2-4X+16)$, up to a nonzero scalar. The factors $J,W$ are relatively prime. For example, modulo five the first remainder $J-3W$ is $3X^3+2X^2+X+2$, and reducing $W$ by this remainder gives $4X+2$; the cubic is nonzero at $X=2$. Also $J(-1)\ne0$ modulo five, and $J$ reduces to $X+2$ modulo $2X^2+X+1$ in $\mathbf F_5[X]$, prime to that quadratic. At the points in question $x,y\ne0$ because the points have exact order $13$. The two characteristic-zero kernel fibers are distinct, and $X$ is unramified there since $DX=6x^2y$. Translation in the bundle only multiplies the local representative by a nonvanishing factor. Multiplication by $\bar\pi$ permutes the nonzero points of $E[\pi]$, which proves the simple-zero assertion.

Use the embedding of $\mu_6$ in $\mathbf F_{13}^\times$ on $E[\pi]$. Rotating by $\zeta\in\mu_6$ gives $u_{\zeta t}(z)=u_t(\zeta^{-1}z)$ because the old section is invariant and the symmetric translation splitting is unique. The nonzero values $u_t'(0)$ on the two unit orbits are consequently tested by precisely the two characters $\chi$ of $\mathbf F_{13}^\times$ restricting to $\zeta\mapsto\zeta$ on $\mu_6$. Both have order twelve and they differ by the quadratic $\epsilon$. At least one of the two sums $\sum_{t\ne0}\chi(t)u_t'(0)$ is nonzero by Fourier inversion on the two orbits. In fact **both** are nonzero. Take an automorphism of $\overline{\mathbf Q}/K$ whose restriction to $K(i)=\mathbf Q(\mu_{12})$ sends $i$ to $-i$. It raises $\mu_{12}$ to its seventh power. It sends $P_0$ to $aP_0$ for some $a\in\mathbf F_{13}^\times$, transporting the symmetric splitting exactly and fixing the Néron variable and $F(\bar\pi z)$. The two derivative sums are thus conjugate up to nonzero character values, since $\chi^7=\chi\epsilon$.

Fix either choice of $\chi$ and write $\bar a/a\bmod\pi$ for the quotient of the two residue maps at $\pi,\bar\pi$ on integers prime to $13$. Define
$$
 U((a))=a^2\chi(\bar a/a\bmod\pi).
$$
The definition is independent of the generator: for a global unit $\zeta$, its two multipliers are $\zeta^2$ and $\zeta^{-2}$. This gives type $(2,0)$ and conductor $(13)$, with $U((n))=n^2$ on positive rational integers prime to $13$. Replacing $\chi$ by $\chi\epsilon$ multiplies $U$ by $r$, as $\epsilon(\bar a/a)=\epsilon(a\bar a)$. Its unitary normalization $U/\mathcal N$ has value one at the inert uniformizer $2$ and at the ramified uniformizer $\delta$: at $\delta$ the two factors are $-1$ and $\chi(-1)=-1$.

The two derivative sums are therefore the two first Hermite tests, up to normalization and interchange, for $vU$ and $vrU$. More explicitly their finite torus differs from the original $v$ row only by the indicated unit-orbit character at $13$. At $37$ the same ramified order-six test is retained. The two nonsplit tests are unchanged, including the $\delta$ marking just calculated. With the archimedean type raised by two and trivial unitary restriction to the rational ideles, the only two such relative characters are $U/\mathcal N$ and $rU/\mathcal N$. Indeed the split orbit and the global units determine their compact components and the archimedean component; class number one determines the resulting character. Using the conjugate complex convention conjugates ideals in the completed Hecke values. In Yang's split-axis polarization these ramified tests are the nonzero projections of the coset indicator of $1+\ell\mathbf Z_\ell$, $\ell=13,37$, onto their specified characters. Compact averaging gives the above sums, and nonunit dilations give disjoint annuli. The other finite tests are the spherical or original nonsplit tests in [the signed Selmer comparison](2026-12-10-the-signed-selmer-orders-of-the-two-curves-in-the-full-thirteen-translation-test.md). The Hermite functional at order one is the first derivative in the reduced frame. Hence the absolute theta norm implies
$$
                         L_K(vU,2)>0,\qquad L_K(vrU,2)>0.             \tag{1}
$$
Equivalently one may use the implication from a nonzero global lift to a nonzero primitive value in [Tonghai Yang, *Theta liftings and Hecke L-functions*, 1997, Theorem 0.4, §§2.2–2.3](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). The torus compact-class sum is a single class since $h_K=1$. Only nonvanishing is needed in the sequel.

## A complete tensor factorization

Define three more Hecke characters, on ideals prime to $13$, by
$$
 \mu((a))=a\,\chi(a\bmod\pi)^{-1},\qquad
 \eta((a))=a\,\chi(\bar a\bmod\pi),\qquad
 \kappa((a))=\chi^3(\bar a/a\bmod\pi).
$$
Each formula is unchanged by $a\mapsto\zeta a$. The first two characters have type $(1,0)$ and are ramified separately on the two primes over $13$. The last is a quartic ring class character, with $\kappa^c=\kappa^{-1}$ and $\kappa^2=r$ for ideal conjugation $c$. The asymmetry of the first two conductors is important. Specifically,
$$
                 \mu\eta=U,\qquad \mu^c=\mathcal N/\eta,\qquad
                 \eta^c=\mathcal N/\mu .                            \tag{2}
$$
Let $b=v$ or $vr$. Take the three holomorphic weight-two CM newforms for the inductions of
$$
                          b\kappa,\qquad\mu,\qquad\eta\kappa^{-1}.
$$
Their unitary central characters have product one. Indeed $b$ is an elliptic character, $\kappa$ is trivial on rational ideles, and the Dirichlet characters on $\mu((n))/n$ and $\eta((n))/n$ are inverse; the two quadratic induction characters also cancel. The three inductions are cuspidal by their infinity types. Write $\mathrm{AI}$ for automorphic induction from $K$ to $\mathbf Q$. The tensor of their two-dimensional Weil parameters decomposes as four inductions, by independently conjugating the last two characters and multiplying by the first. This equality holds on decomposition groups at every finite place, so it preserves the actual inertia-invariant Euler factors. Equation (2) gives the primitive equality at every complex $s$ by continuation:
$$
\begin{aligned}
 &L\bigl(\mathrm{AI}(b\kappa)\otimes\mathrm{AI}(\mu)
            \otimes\mathrm{AI}(\eta\kappa^{-1}),s\bigr)\\
 &\qquad=L_K(bU,s)\ L_K(br,s-1)\ L_K(b,s-1)\
                   L_K(br\mathcal N/U,s-1).                         \tag{3}
\end{aligned}
$$
In particular the two middle factors at the balanced center $s=2$ are precisely the original primitive $L(E_{37},1)$ and $L(E_{81289},1)$ for either choice of $b$. Equation (1) gives the nonzero first factor. The last factor corresponds to a character of type $(0,1)$ and has primitive order-twelve $13$-type. Conjugating the ideals gives the equivalent $(1,0)$ character. It need not be treated as a rational elliptic character.

Its sign is minus. Here are the finite signs without an odd-residue-characteristic exclusion. The local factor for $\mathrm{AI}(\mu)$ is principal series at every finite prime: over a split prime this is induction from the product algebra, and at a nonsplit prime $\mu$ is unramified over $K$ and invariant under the local conjugation. It extends to the Weil group of the rational local field. If its unitary local parameter is $\alpha\oplus\beta$ and the tensor of the other two parameters is $W$, the trivial central product makes the complete parameter $(\alpha W)\oplus(\alpha W)^\vee$. The product of the two root numbers is $\det(\alpha W)(-1)=1$ because $\det(\alpha W)=(\alpha/\beta)^2$. At infinity the product of three weight-two parameters is $I_3\oplus I_1^{\oplus3}$, where $I_j$ is induced from $(z/|z|)^j$. Its root number is $i^4(i^2)^3=-1$. These are the local triple-product signs in [Dipendra Prasad, *Trilinear forms for representations of GL(2) and local epsilon-factors*, 1990, §9](https://www.numdam.org/article/CM_1990__75_1_1_0.pdf).

All four induced components are self-dual in unitary normalization. The first has sign plus by (1); the two rational elliptic factors have sign plus as in the signed comparison. Thus the last has sign minus. Since each original elliptic factor has algebraic rank at least two, its central value vanishes by the analytic-rank-zero theorem, and its analytic order is at least two by its sign. The central analytic order of the triple in (3) is consequently at least five.

The tensor equality preserves the prescribed elliptic factors inside a single fixed global object. Even an independent proof of simple vanishing of the last factor would leave both orders from the rational elliptic curves. The nonzero values (1) come from a fixed order-one Lie test. They do not evaluate the original angular derivative at zero of the signed $p$-adic functions, and (3) supplies no upper bound for either usual Selmer corank as $p$ varies.
