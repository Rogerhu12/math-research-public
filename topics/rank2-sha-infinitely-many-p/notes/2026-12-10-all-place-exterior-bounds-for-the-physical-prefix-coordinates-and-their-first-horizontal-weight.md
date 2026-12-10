# All-place exterior bounds for the physical prefix coordinates and their first horizontal weight

Keep a sufficiently large good inert prime $p$ unramified in the fixed old field, the full old pair $C=s_{225}$, $V=a_{5625}/a_{5625}(0)$, the fixed coefficient field $K_0$ containing the CM field, and $g=(1+p\sqrt{-3})/(1-p\sqrt{-3})$ in its marked completion. We use the [physical measure](2026-12-10-one-global-heisenberg-determinant-for-the-missing-children-in-all-physical-prefixes.md) with transform $F_p=D_C/D_V$. Fix $k\ge1$, $q=p^k$, the least odd $w>k$, $h=(w+1)/2$, a primitive $p^w$th root $\zeta$, $\eta=\zeta^q$, and $N=p^h$. All scalar valuations below have $v_p(p)=1$.

## The physical quotient at horizontal weight one

Put $r=p+1$. For horizontal weight $e=0$ or $1$ take the character of the finite norm-one units modulo $N^2$ whose principal value at $g$ is $\zeta$ and whose tame restriction in the marked completion is $\epsilon\mapsto\epsilon^{-e}$. On the degree $90N^2$ line form the two [global Heisenberg sections](2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md) using this character and the point with its required wild stabilizer phase. Then
$$
     \alpha_e=F_p(\zeta g^e-1)
        =\frac{H_e(C_\chi)}{H_e(V_\chi)}.                          \tag{1}
$$
Indeed the $e$th reduced Taylor coefficient transforms under the norm-one action by $a^e\chi(a)$. This is trivial on the tame subgroup also for $e=1$, precisely because of the chosen character. Its restriction to the original invariant module is a nonzero functional: prescribe jets at the marked wild orbit with one top coefficient surviving and the others zero, as in the global-section proof. The descent stabilizer has the same character on both slots and cyclicity of the physical reference ensures that the denominator is nonzero. Applying the group algebra identity for the original invariant pair gives (1). The first jet uses a different tame character from the value but the *same* physical measure $F_p$.

For $e=0$ set $K'=K_0$. For $e=1$ take $K'=K_0(\mu_r)$, fixing the character scalars in the chosen embedding. This field is unramified at $p$, but may have several places over $p$. Set $L_0=K'(\eta)$ and $L=K'(\zeta)$. As in the all-prefix descent, $\alpha_e\in L$, with relative conjugates $F_p(\zeta\xi g^e-1)$ for $\xi^q=1$. The descent works after fixing the tame character, since arbitrary norm-one reindexing multiplies both sections by the same character value. One should retain $K'$ when using the marked first-jet valuation in the product formula.

Here is an all-place height estimate, uniform in $p,h$, with absolute logarithmic height $H_{\log}$:
$$
          H_{\log}(\alpha_e)
       \ \le\ e\log N+\tfrac12\log(p^{h-1})+\log(p+1)+O_{C,V}(1).
                                                                    \tag{2}
$$
We give the metric details for the first jet. Pass once to a fixed number field giving the fixed CM curve good reduction at the finitely many old bad places. Use the rigidified symmetric model of the old line locally and its pullback by $[N]$. After scaling by a fixed denominator both old sections extend over these integral models. The normalized odd-order translation of the pullback line at each division point is integral after extension to its field of definition. Indeed a generic isomorphism from the translated line to the original one differs by a scalar from an integral isomorphism: a generically trivial invertible sheaf on the smooth proper elliptic model has vertical divisor an integral multiple of the whole special fiber. Composing the translation lift its odd order many times gives the identity. Its common scalar valuation must thus vanish. This argument also works at the study place. The character values are integral units. The stabilizer of a fixed primitive point on the $N$-grid has $p^h$ elements. Its terms in either section agree as sections after insertion of their phases, so divide both sums by $p^h$ by taking coset representatives. The resulting sections are integral in the indicated models, with the fixed old denominator.

To read their jets use a local symmetric generator at the rigidified origin, pulled back from the old model, and the original Néron parameter. In characteristic zero the ratio of two symmetric generators with the same value at the origin is even, so its linear coefficient is zero. This makes the evaluated first coefficient the canonical reduced first coefficient. Integral choices with at most a fixed old cost suffice: away from the old places one can take the local generator given by the even pole order and a symmetric local parameter; at the finitely many remaining places symmetrizing a local frame to first order costs at most a fixed factor of two, and any fixed change in the old rigidification or differential costs a fixed scalar. Pulling back an even frame introduces no first-order correction at the origin; the divisor-degree scale of $[N]^*\mathcal L$ is not a change of its rigidified value. In particular the two entries have a common finite-place upper bound independent of $N$, equal to one away from fixed places.

In the complex unitary metric a translated $[N]^*S$ has bounded value at the origin and first derivative bounded by $O_S(N)$, uniformly in the torsion translation. In a fundamental parallelogram for the point $R=[N]Q$, the reduced translated old function is a unitary scalar times the old function at $R+Nz$ with the usual exponential of a linear function of $Nz$. Its slope is bounded by a constant times $N|R|$. Both its value and covariant first derivative are uniformly bounded on the compact old torus before the $N$ scaling. Moving the lift back to the parallelogram uses the same fiber phase and leaves these bounds unchanged. There are $r$ terms in the tame sum, with multipliers of absolute value one also after any conjugation of the tame character.

For each fixed primitive stabilizer value there are $l=p^{h-1}$ possible principal characters. Their sums on the $l$ successive orbit representatives are a discrete Fourier transform with unit phases and the indicated tame sums as input. Consequently the mean squared size of either entry of (1) over those $l$ characters is at most $O_S(l r^2 N^{2e})$. One may use a fixed primitive point for each stabilizer value. To make this averaging with the algebraic entries and their conjugates, start with an arbitrary point/lift and transport it by the Galois action on all the primitive characters over $K'$. Within a fixed norm class any two points differ by norm-one action and lifts by descent translations. The resulting scalar is a root of unity: the reindexing contributes a character value and the lift difference contributes a Weil multiplier. Thus the absolute values in each fixed complex embedding agree with the values computed using one representative for the class. The extension $K'(\zeta)/K'$ has all primitive cyclotomic embeddings, since $K'$ is unramified at $p$. Concavity of the logarithm applied to the squared norms of the *pair* bounds its mean archimedean projective contribution by the right hand side of (2). Together with the finite-place estimates this proves (2), including the denominators of the actual reference. For fixed $p$ the coefficient of $k\log p$ in the upper bound is $1/4$ for $e=0$ and $3/4$ for $e=1$, up to an additive $O_p(1)$.

## One cost for all pole places of every multiplication minor

Use the relative integral power basis to write
$$
   \alpha_e=\sum_{a=0}^{q-1} u_a\zeta^a,\qquad
   u_a=\zeta^{-a}\int_{t\equiv a\ (q)}\zeta^t g^{et}\,d\mu(t)
      \in L_0 .
$$
Let $T$ be multiplication by $\alpha_e$ in this basis. Its entries are
$$
 T_{ij}=
 \begin{cases}
   u_{i-j},&i\ge j,\\
   \eta\,u_{q+i-j},&i<j .
 \end{cases}                                                       \tag{3}
$$
For any nonzero square minor $D$ of $T$, of any size up to $q$, we have
$$
                    H_{\log}(D)\ \le\ q\,H_{\log}(\alpha_e).        \tag{4}
$$
In particular the right hand side is not multiplied by the size of the minor.

At a finite place $v$ of $L_0$ the integral lattice in (3) is $\mathcal O_L\otimes\mathcal O_{L_0,v}$. This follows from relative Eisenstein at $p$ and finite étaleness away from $p$. The sum of the absolute values of the negative Smith exponents of $T$ equals
$$
       \operatorname{length}_{\mathcal O_{L_0,v}}
        \frac{\mathcal O_L+\alpha_e\mathcal O_L}{\mathcal O_L}
       =\operatorname{ord}_v\mathrm N_{L/L_0}
                    (\operatorname{den}_L\alpha_e)
$$
after localization. Indeed each place of $L$ contributes its residue degree times its pole order. Every minor has denominator exponent at most this length by integral Smith form, including at ramified places. Thus all exterior degrees use the relative pole norm once. At each archimedean embedding the change from the power basis to the $q$ relative embeddings is a scalar times a unitary Fourier matrix, because it is Fourier times the diagonal phases $\zeta^a$. Multiplication is therefore unitarily diagonalizable with the conjugates of $\alpha_e$ as eigenvalues. The absolute value of each minor of size $m$ is bounded by the product of the $m$ largest absolute conjugate values, by taking the exterior power. Summing the resulting positive logarithms and the preceding finite-place lengths with their local degrees proves (4). The marked implication is
$$
 v_p(D)\log p\ \le\
        \frac{[L_0:\mathbf Q]}{[L_{0,v}:\mathbf Q_p]}\,
              q\,H_{\log}(\alpha_e)
                 \qquad\text{if }v_p(D)\ge0.                        \tag{5}
$$
It uses $H_{\log}(D^{-1})=H_{\log}(D)$; the ratio of global and local degrees matters in the first-jet field.

## Nonzero norm minors on a specified prefix

For $P=p^d\mid q$ and $0\le r_0<P$, take all rows $r_0+P i$ and all columns $P j$, with $0\le i,j<q/P$. The resulting square in (3) is multiplication in $E=L_0(\zeta^P)$ by the single restricted value
$$
 \beta_{r_0}=\sum_{i=0}^{q/P-1}u_{r_0+Pi}(\zeta^P)^i
     =\zeta^{-r_0}\int_{t\equiv r_0\ (P)}\zeta^t g^{et}\,d\mu(t).
$$
Hence its determinant is exactly $\mathrm N_{E/L_0}\beta_{r_0}$. For each fixed $d,r_0$ these actual minors are nonzero at all sufficiently high $k$. More precisely let $(\mu_{r_0,d},\lambda_{r_0,d})$ be the Weierstrass invariants of the bounded transform of the original restriction in the coordinate $(t-r_0)/P$. Its measure has full support in that disk. Apart from the unit $g^{er_0}$, $\beta_{r_0}$ evaluates the transform at $\zeta^P g^{eP}-1$. For $k$ large this has valuation $1/\varphi(p^{w-d})$ in every one of its $q/P$ relative conjugates. The leading monic term of the distinguished polynomial has strictly smaller valuation than all its lower terms there. The exact marked valuation is therefore
$$
  v_p(\mathrm N_{E/L_0}\beta_{r_0})
        =(q/P)\,\mu_{r_0,d}+
                   \lambda_{r_0,d}/\varphi(p^{w-k}).                \tag{6}
$$

For $e=1$ and even $k$ the dormancy test (6) of the all-prefix source gives $v_p(u_a)\ge2(k+1)$ whenever all children of $a$ have zero mass and first moment. More generally, if all descendants of that parent at a common depth $j\ge w$ have zero mass and first moment, then $v_p(u_a)\ge 2(j+1)$. Indeed on each of those descendants the torsion weight is constant and the principal exponential can be expanded about its own center. The first two terms integrate to zero, and every remaining Taylor coefficient has valuation at least $2(j+1)$ for $p>3$. Add the integral over all descendants to obtain the bound in the original coordinate. If a square submatrix uses only such differences in (3), its determinant has valuation at least $2m(k+1)$. Whenever that determinant is nonzero, (2) and (5) give an entirely global bound for the same array. A statement that many individual indices are dormant does not ensure an invertible minor with all of its differences dormant. A single low-cost difference can occur on an entire cyclic permutation diagonal. Also the coefficient field $K_0(\mu_{p+1})$ can have other marked places whose first jets select other tame characters. The results here keep these two issues explicit and do not assert a uniform density of active disks.