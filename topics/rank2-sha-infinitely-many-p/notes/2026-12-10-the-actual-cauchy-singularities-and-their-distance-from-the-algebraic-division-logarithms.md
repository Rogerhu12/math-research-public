# The actual Cauchy singularities and their distance from the algebraic division logarithms

Let $p=\pi\bar\pi$ be a sufficiently large ordinary prime of $E_1:y^2=x^3+1$. Use the original section $C=\sigma^{90}R$ for $E_{225}$, the measure $\nu=\mu_C|_{\mathbf Z_p^\times}$, the Igusa period $\Omega$ with $\int e^{xz}d\mu_C=C(\Omega z)$, and $W=\Omega\pi/\bar\pi$. Put $d=90$, $\kappa=\eta_{\pi,C}/\bar\pi$, and use the original $s(P), B(P)$ on $G=E_1[\bar\pi]\setminus\{O\}$. In the Néron marking put $Z(P)=-B(P)/p$. The deformation
$$
          N(\beta)=\frac1\kappa\int_{\mathbf Z_p^\times}
                                \log_p(x-W\beta)\,d\nu(x)
                                                                    \tag{1}
$$
has at zero the original native logarithmic tangent times $\log_p(1+p)/\kappa$. In (1) the logarithm is locally evaluated on units near zero. At other arguments its differential will suffice. Use the fixed branch $\log_p p=0$ where a primitive is evaluated.

The complete derivative has a holomorphic continuation to every finite $\beta$ outside the compact set $\mathcal X=W^{-1}\mathbf Z_p^\times$. It has no meromorphic extension through any point of $\mathcal X$. In contrast all the individual centers $\beta_P=d Z(P)$ are algebraic. At each center the Taylor radius of $N'$ in the $\beta$ coordinate is exactly
$$
             p\, |J_\pi(P)|_p,\qquad
             J_\pi(P)=\pi Z([\pi]P)-pZ(P).
                                                                    \tag{2}
$$
Its value is governed by the original division logarithm for the *other* isogeny. All singularities of the correction differential, including the cancellation at each algebraic center, can be described by their residues.

## A Cauchy differential with the true cylinder residues

Differentiating on the initial disk gives
$$
 N'(\beta)\,d\beta=\frac1\kappa\int_{\mathbf Z_p^\times}
                                  \frac{d\beta}{\beta-x/W}\,d\nu(x).
                                                                    \tag{3}
$$
On the complements of finitely many small disks covering $\mathcal X$, the finite Riemann sums for the bounded measure converge uniformly on smaller complements, by expansion of the Cauchy kernel. This gives a rigid analytic differential on the stated domain. It also defines a local logarithmic primitive near any finite point of the complement: $\log_p(x-W\beta)$ is continuous and bounded as a function of $x$ on this compact set, and its local increment is given by the convergent logarithmic series. The initial normalization in (1) uses the native restricted measure.

In the coordinate $\tau=W\beta$, the residue in the annulus $p^{-h}<|\tau-u|_p<p^{1-h}$ for $u\in\mathbf Z_p^\times$ is
$$
         \frac{\nu(u+p^h\mathbf Z_p)}{\kappa}
           =\frac{\eta_{\pi,C}^{\,h}}{\kappa\bar\pi^h}
                              C_{\bar\pi}(Q'_{h,u}).                  \tag{4}
$$
Indeed the expansion about $u$ has residue one for every $x$ in the smaller disk and zero for the other $x$. The second equality is the [exact opposite-ray Fourier transform, (2)](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). For unit labels the points at level $h$ run bijectively through the points of precise order $p^h$ in the opposite étale direction. Reduction is injective on their union, including across distinct levels. The old integral section on the special fibre has a zero divisor of degree $90$. Consequently at most $90$ primitive residue disks, over **all** levels together for fixed $p$, have nonunit residue in (4). All others have a unit residue in the indicated normalization.

An analytic extension to a disk about a point of $\mathcal X$ would have residue zero in every sufficiently small annulus contained in that disk. This contradicts (4). A meromorphic extension would be analytic after omitting its isolated poles; the same argument on nearby, disjoint, sufficiently small disks gives the contradiction again. These statements concern extension of the differential by agreement on the intersection of the domains. The complements of any finite family of these disjoint disks in the projective line are connected; the resulting increasing union gives the continuation from the original germ at zero. Inside a disk the complement of its removed smaller disks is connected as well. Thus the residue obstruction also prevents a Taylor series at a nearby point from extending beyond the nearest point of $\mathcal X$.

There is a direct coefficient check at zero. For $n>0$ the $n$th coefficient of $N$ is
$$
          -\frac{W^n}{n\kappa}\int_{\mathbf Z_p^\times}x^{-n}\,d\nu(x).
$$
For every $n=(p-7)p^j$, $j\ge0$, the inverse-power moment is a unit. Indeed $x^{-n}\equiv x^6\bmod p$ on units, the omitted inner ball contributes zero modulo $p$ to the sixth moment, and the original expansion $C(z)=35z^6+\cdots$ gives $\Omega^6 35\cdot6!$. Therefore the corresponding coefficient has exact valuation $n-j$. Boundedness of the other moments gives convergence on $|\beta|_p<p$. This Taylor series diverges at every point of the boundary circle, including the algebraic centers at which (3) has a separate local expansion.

## The exact distance from each algebraic center

Arithmetic Frobenius $\sigma$ of the completed unramified extension of the study field acts by $\sigma\Omega=\bar\pi^{-1}\Omega$. For the chosen marking, the Igusa homomorphism is the map from the multiplicative formal group to the connected elliptic formal group, with linear differential $\Omega$. On the two Tate modules its character is the connected character divided by the cyclotomic character. The full elliptic determinant is the cyclotomic character. Its étale quotient has arithmetic Frobenius the unit root $\bar\pi$ in the study embedding. This proves the formula. In particular $\Omega$ is not algebraic over $\mathbf Q_p$: an algebraic element of the completed maximal unramified extension belongs to a finite unramified extension, whereas $\bar\pi$ is not a root of unity. Every element of $\mathcal X$ is therefore transcendental over $\mathbf Q_p$.

The centers $a_P=W\beta_P=-d\Omega B(P)/\bar\pi^2$ are unramified units with distinct nonzero residues as $P$ varies, by [the single-isogeny formula, (5)](2026-12-10-the-complete-native-logarithmic-tangent-at-an-ordinary-prime-from-one-opposite-isogeny.md). Arithmetic Frobenius acts on the algebraic division values by $\sigma B(P)=B([\pi]P)$. The defining identity for $J_\pi$ therefore yields
$$
                 \sigma a_P-a_P=-a_P\,J_\pi(P)/B(P).                \tag{5}
$$
For an integral element $a$ of the completed maximal unramified extension with residue in $\mathbf F_p^\times$, one has
$$
              \inf_{x\in\mathbf Z_p^\times}|a-x|_p=|\sigma a-a|_p .
$$
In fact the fixed Witt vectors modulo $p^k$ are exactly $\mathbf Z_p/p^k$; this follows digit by digit in Teichmüller coordinates. The infimum is attained by compactness. Since $a_P$ is a nonzero algebraic multiple of $\Omega$, it is outside $\mathbf Z_p^\times$. Applying this identity to (5) proves (2), including its upper bound on the Taylor radius by the local annulus argument following (4).

If $f$ is the order of $\bar\pi\bmod\pi$ in $\mathbf F_p^\times$, then $\sigma^f P=P$: at the opposite prime the scalar of Frobenius is $\pi\bmod\bar\pi$, the conjugate residue. Hence $\sigma^f a_P=\bar\pi^{-f}a_P$. Telescoping (5) gives
$$
      1\le v_\pi J_\pi(P)\le v_\pi(\bar\pi^{\,f}-1)
           =v_\pi(\bar\pi^{\,p-1}-1)\le f.                          \tag{6}
$$
The equality uses $p\nmid(p-1)/f$. For the last inequality take the positive integer norm of the nonzero $\bar\pi^f-1$, which is at most $(p^{f/2}+1)^2<p^{f+1}$. When the middle valuation equals one, every center has Taylor radius one in the $\beta$ coordinate.

## Cancellation in the Hurwitz correction

On $|\beta|_p<p$, let $t_P(\beta)=(\beta-d Z(P))^{-1}$ and use $H_k(P)$ from the complete single-isogeny formula. With $w_P=\sigma_{\bar\pi}(P)^d$ put
$$
 U(\beta)=\sum_{P\in G}w_P\sum_{k\ge1}\frac{H_k(P)t_P(\beta)^k}{k},
 \qquad
 L(\beta)=\sum_{P\in G}s(P)\log_p(\beta-dZ(P)).
$$
Here $|t_P(\beta)|_p=p^{-1}$. The true cylinder exponential is shifted by $-W\beta$, changing the center from $WdZ(P)$ to $W(dZ(P)-\beta)$ in that cylinder. Upon centering, the normalized $k$th moment is still $w_P H_k(P)$ times $(-t_P(\beta))^k$. The logarithm of the common scalar drops by $\sum_Ps(P)=0$. Hence $N=L-U$ exactly on this disk. In particular $L(0)$ is (1) of the [finite-logarithm proof](2026-12-10-a-transcendental-logarithmic-component-of-the-native-tangent-at-ordinary-primes.md) divided by $p-1$.

The finite differential $L'(\beta)d\beta=\sum_P s(P)d\beta/(\beta-dZ(P))$ has one simple pole of residue $s(P)$ at each center having nonzero weight. The centers are distinct. For all sufficiently large $p$, none of these characteristic-zero weights vanish: the fixed zero divisor of $C$ contains only finitely many nonzero torsion points and can meet a prime-order ray for only finitely many $p$. Since all centers are outside $\mathcal X$, (3) has zero residue there. It follows that the continued $U'd\beta$ has **exactly the same residue as $L'd\beta$ at every algebraic center**. On sufficiently small annuli at points of $\mathcal X$ it has the negative of the actual residue (4). In particular the finite and infinite terms do cancel pole by pole even at the good ordinary primes where $1,\log_p(1+p),L(0)$ are linearly independent over $\overline{\mathbf Q}$.

The derivative (3) cannot be a solution of any nonzero linear ordinary differential equation over $\mathbf C_p(\beta)$. If it were, take a point of $\mathcal X$ away from the finitely many singularities of the equation. The companion system at this ordinary point has an invertible analytic fundamental matrix on a sufficiently small disk: the power-series solution with identity initial condition has positive radius in characteristic zero over $\mathbf C_p$, by successive integration with the usual exponential majorant. An alleged equation for the initial germ would also hold on the connected domains of continuation described above. On a sufficiently small annulus in the ordinary disk, multiplying the solution vector by the inverse fundamental matrix gives an analytic vector of zero derivative, which is constant by the Laurent expansion. Its first coordinate before that multiplication would extend analytically to the disk and have zero differential residue after multiplication by $d\beta$, contrary to (4). The same conclusion holds for $U'$, since $L'$ is rational. This argument addresses the complete one-parameter germ and the local behavior at the actual division values. It does not determine whether the two regular values $L(0)$ and $U(0)$ coincide.
