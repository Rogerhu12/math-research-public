# A single integral opposite division trace of fixed multiplicative degree recovers every digit of the original ordinary moment

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, and write $G$ for the genuine old function, with residue $r_P$ at $-P$. Let $B=f(E_1^*G+C)$ be its original [opposite Fourier companion](2026-12-13-the-native-moving-inverse-angle-is-a-forward-angle-of-the-actual-moving-derivative-with-an-exact-phase-and-a-characteristic-zero-trace-correction.md), where $C(X)=\sum_P r_PE_1^*(P)E_1^*(X+P)$. There are fixed torsion points $Q,R$, a fixed number field $F$, a positive integer $d$ and a positive-density old-trivial ray of ordinary prime generators $\pi$ with the following property. At every sufficiently large $\pi$ on the ray, every $h\ge1$ gives an algebraic integer $Z_h\in\mathcal O_F$ by a trace involving only **three factors**, each to the first power. With $p=\pi\bar\pi$, at every marked extension used below,
$$
               \min(v_\pi Z_h,h)=\min(m,h).                              \tag{1}
$$
Here $m$ is the native positive-weight valuation in the [opposite first-layer test](2026-12-13-seven-highest-antiholomorphic-levels-at-the-fixed-nonzero-old-poles-read-the-marked-ordinary-moment-to-four-digits-wholly-over-the-old-field.md), with the roles of $\pi,\bar\pi$ interchanged so that $E[\bar\pi]$ is the étale line at the testing place. More explicitly, for any generator $V$ of that line and $\theta$ the Teichmüller lift in the testing completion, the original Fourier reciprocity gives
$$
          m=v_\pi M,\qquad M=\sum_{a\in\mathbf F_p^\times}
                                     \theta(a)^{-1}\pi B([a]V).         \tag{2}
$$
In particular an infinite usual primary requires $v_\pi Z_4\ge4$. The global bound is
$$
                \max_{\tau:F\hookrightarrow\mathbf C}|\tau Z_h|
                         \ll p^{h+3/2}\log(2p^h),                       \tag{3}
$$
with absolute implied constant for the fixed data. The inverse in (2) will be implemented by permutation of point labels. The trace formula has neither moving denominators in its final integer nor powers of growing order of any value.

## A fixed translate with a unit second angular moment

Set $C_0=G$, $C_1=C$ and
$$
 C_2(X)=\sum_P r_P E_1^*(P)^2 E_1^*(X+P),\qquad
 \Phi(X)=C_2(X)+2E_1^*(X)C(X)+E_1^*(X)^2G(X).
$$
The coefficient sum for $C_2$ vanishes by pairing $P$ and $-P$, so $C_2$ is elliptic meromorphic of six-unit weight $-2$. The second antiholomorphic derivative of $\Phi$ off its poles is a nonzero constant multiple of $G$, hence $\Phi$ is nonzero on an open subset. Choose once a torsion $Q$ there of order prime to $90$, avoiding $O$ and the old poles. Such torsion is dense in the complex torus. Its completed zeta values and $\Phi(Q)\ne0$ are algebraic by the torsion zeta addition formula. Take $R$ primitive of conductor ninety. Work in a fixed old field $F$ containing all these labels, the CM field and the old coefficients. Enlarge the old ray modulus so $\pi,\bar\pi$ act trivially on the labels and satisfy the [division-pairing ray condition](2026-12-13-the-exact-weil-pairing-and-the-absolute-opposite-zeta-index-from-the-same-division-quotient-that-recovers-the-native-unit-measure.md). A rational modulus divisible by $2\cdot90^2\operatorname{ord}(Q)$ suffices for these label conditions. Discard the finitely many prime divisors of $\Phi(Q)$, fixed denominators and bad reduction. This retains positive density by the prime ideal theorem in ray classes.

For the normalized CM division function $\Psi_\alpha$ put $A_1=\partial\log(\Psi_\pi/\Psi_{\bar\pi})$. In characteristic $p$ at $\pi$ it has simple poles of residue $-1$ at $E[\bar\pi]$, and $A_1(X+V)=A_1(X)+c$ with $c\ne0$. Let $I$ be trace under $[\bar\pi]$. The [first additive moment](2026-12-13-a-unit-for-every-fixed-opposite-tautological-derivative-in-its-first-visible-class-and-the-exact-sixth-digit-of-the-true-diagonal-logarithm.md) gives $IG=\bar\pi G$ and $I(A_1G)=\bar\pi^2 C$ on this ray. Moreover,
$$
                              I(A_1^2G)=\bar\pi^3 C_2.                   \tag{4}
$$
At each $-P$, $A_1(-P)=\bar\pi E_1^*(P)$ in the residue field. The simple residues after the separable trace thus agree with (4). At $O$ the candidate double-pole coefficient is a fixed nonzero multiple of $\sum_jG([j]V)=\bar\pi G(O)=0$. There is no simple pole at $O$ because the trace is even. Weight $-2$ kills the possible constant. This proves (4). Expanding $(A_1(X+jV)-A_1(X))^2$ under the translate sum, then setting $X=Q$ and using $A_1(Q)=-\bar\pi E_1^*(Q)$, gives
$$
             c^2\sum_{j\ne0} j^2 G(Q+[j]V)
                        =\bar\pi^3\Phi(Q)\ne0\pmod{\pi}.               \tag{5}
$$
All old functions and weights in (5) are independent of $p$.

## The integral trace

Let $U$ generate $E[\bar\pi^h]$, $V=[\bar\pi^{h-1}]U$, and $\alpha=\pi^h$. Use the actual differential of the division quotient at the old label:
$$
 A_h=\partial\log(\Psi_\alpha/\Psi_{\bar\alpha}),\qquad
 D_h(T)=A_h(R+T)-A_h(R),\qquad T\in E[\bar\alpha].
$$
For $a\in\mathbf F_p^\times$ write $\widehat a$ for its Teichmüller **integer residue modulo $p^h$**. Define
$$
 \begin{split}
 Y_h(U)&=\sum_{a\ne0}D_h([\widehat a]U)\ \pi B([a^{-1}]V),\\
 Z_h&=\frac{d}{\bar\pi^h}\sum_{u\in(\mathbf Z/p^h)^\times}
                      G(Q+[u]U)\,Y_h([u]U).
 \end{split}                                                           \tag{6}
$$
Here $V$ in $Y_h([u]U)$ is also multiplied by $u$. The complete primitive sum is invariant over $F$. Its unscaled marked valuation follows from the Weil pairing. In the integral formal multiplicative coordinate of period $\Omega_p$, write $k_U$ for the primitive pairing index modulo $p^h$. The logarithmic derivative version of that pairing yields
$$
             \Omega_p D_h([w]U)\equiv w k_U\pmod{p^h}
                  \qquad(w\in(\mathbf Z/p^h)^\times).
$$
This uses the actual derivative at $R$ and so requires no torsion-zeta approximation in (6). For $u$ with residue $\bar u$, relabel the second factor by $j=\bar u/a$. Since $\widehat a\equiv\theta(\bar u)/\theta(j)\bmod p^h$, it follows that
$$
          Y_h([u]U)\equiv
                  \Omega_p^{-1}k_U u\theta(\bar u)\, M\pmod{p^h}.       \tag{7}
$$
The individual factors $\pi B([j]V)$ are marked-integral, also shown below. In the calibration multiplier on the right of (7), sum first over $u$ with specified residue $j$. The points are one fiber of $[\bar\pi^{h-1}]$ and the characteristic-zero distribution for $G$ gives
$$
  \sum_{\bar u=j}G(Q+[u]U)=\bar\pi^{h-1}G(Q+[j]V).
$$
Consequently the total multiplier modulo $\pi$, apart from units independent of $u$, is $\bar\pi^{h-1}\sum j^2G(Q+[j]V)$, a unit by (5). The denominator $\bar\pi^h$ is also a marked unit. This establishes (1) for any fixed $d$ prime to $p$.

## Finite places and the entire opposite different

After a single fixed extension the CM curve has everywhere good reduction. Changing the invariant differential or fixed rational functions to good integral models costs a fixed integer. At any finite place the horizontal zeros and poles of $\Psi_\alpha/\Psi_{\bar\alpha}$ belong to $p$-primary torsion. Both $R$ and $R+T$ retain a nonzero prime-to-$p$ old component on reduction: a primitive conductor-ninety point has components at more than one residue characteristic. At a place away from $p$, $T$ has order a power of $p$ coprime to the order of the surviving old component. At a place over $p$ the full old component survives. The division function is therefore a unit on the corresponding smooth disks after removal of a vertical constant. Its invariant logarithmic derivative is integral there. This proves uniform integrality for $D_h$ up to the fixed differential scale. Also $G(Q+[u]U)$ avoids its old poles after reduction: at places away from $p$ the $p$-component survives, and at the connected place $Q$ survives separately from all old poles.

For the other factor use, with $V'\in E[\bar\pi]\setminus O$ and $T=[\pi]^{-1}V'$ on this finite group, the exact zeta addition formula
$$
     D_1(T)=\pi\{E_1^*(V')+J(R,V')\},\qquad
 J(R,V')=E_1^*(R+V')-E_1^*(R)-E_1^*(V').
$$
As a function of $V'$, the chord $J$ is rational with at most simple poles at $O,-R$. Thus $\pi B(V')=f\{D_1(T)G(V')+\pi(C(V')-J(R,V')G(V'))\}$. At $V'$ reducing to $O$ the zero of $G$ of order six absorbs the simple pole; $C$ is regular and has a zero of order at least five by its six-unit weight. Elsewhere $V'$ misses the old poles. Enlarging $d$ once gives integrality of every individual unscaled summand in (6), at every finite place, uniformly in $p,h$. At the places over $\bar\pi$ we have the stronger bound
$$
                   v_{\bar\pi}(\pi B(V'))\ge 5/(p-1)                  \tag{8}
$$
for all sufficiently large $p$, as $V'$ is a primitive connected first-division point there. Orders of vanishing of the fixed germs and their integral coefficients give (8) directly.

At these places $F/K$ is unramified for large $p$. The complete primitive orbit is the conjugate set in the totally ramified local extension generated by $t(U)$ for an integral formal parameter $t$. Its degree is $e_h=(p-1)p^{h-1}$. Indeed the primitive division series $[\bar\pi^h](t)/[\bar\pi^{h-1}](t)$ is a unit times a monic Eisenstein polynomial of that degree, by the ordinary height-one formal group. Its derivative at $t(U)$ has valuation $h-1/(p-1)$: the numerator derivative is $\bar\pi^h$ times a unit by the invariant differential, and the denominator is $t(V)$ of valuation $1/(p-1)$. The Eisenstein generator generates the full valuation ring, so this is the valuation of the different. By trace duality (8) is more than sufficient for the trace of each product, with the sum over $a$ inside it, to be divisible by $\bar\pi^h$. This proves global integrality of (6), including its displayed division.

## Complex size

The original $B$ is bounded at all complex points away from the old labels, with a uniform bound on approaching them: its only singular principal part is a constant times $\bar z/z$, as in the [low-weight companion formula](2026-12-13-a-single-low-weight-old-companion-gives-both-hypergeometric-coefficient-truncations-of-the-rational-adjacent-critical-ratio-at-the-moving-prime.md). The exact difference $D_h(T)$ equals $\alpha(E_1^*(R+[\alpha]T)-E_1^*(R))$ on the chosen ray. The completed zeta and $G$ have at worst simple poles. On the grid $E[\bar\pi^h]$ of size $N=p^h$, a translate by a fixed old point disjoint from the poles on the grid has minimum pole distance $\gg N^{-1/2}$. Indeed multiplication by $\bar\pi^h$ fixes each old difference and expands complex distances by $\sqrt N$. Counting lattice points in rings of width $N^{-1/2}$ gives the sum-of-squares bound $O(N\log(2N))$ for each such simple-pole table. For $G(Q+T)$ the disjointness is automatic; for $E_1^*(R+T)$ use $R\ne O$. Both $[\alpha]$ and $[\widehat a]$ permute the primitive grid. Cauchy–Schwarz bounds its sum of $|G(Q+T)D_h([\widehat a]T)|$ by $O(|\alpha|N\log(2N))$ uniformly in $a$. There are $p-1$ labels, $|\pi|=\sqrt p$, and $|\bar\pi^h|=|\alpha|$, giving (3) under every embedding. The bound still permits the divisibility $v_\pi Z_4\ge4$; the arithmetic size or further cancellation needed to exclude that divisibility infinitely often remains open.
