# The ordinary-locus reciprocity function in the rational Cartan isogeny test

Let $E=389{\rm a}1$ and retain $\phi,q,M=p^a,F,Z_F,P_F$ from [the finite Cartan isogeny](2026-12-09-a-finite-isogeny-on-the-nonsplit-cartan-jacobian-reading-the-original-one-prime-heegner-classes.md). In this note $p$ splits in $F$ and satisfies the good-prime hypotheses of Buium–Poonen for the fixed modular parametrization. We can take all sufficiently large such ordinary primes of $E$. Complete the maximal unramified extension of $\mathbf Z_p$ to $R$. Use the differential with normalized Fourier coefficient one. Changing to the fixed minimal differential multiplies the formulas by a fixed $p$-unit.

Let $G_p$ be the integral reciprocity function of Buium–Poonen on the formal ordinary modular locus with $j=0,1728$ removed. Their Theorem 3.17 uses $X_1(N)$. We use its pullback to a choice of generator of the old cyclic structure. All evaluations on canonical lifts descend to $X_0(N)$ since the parametrization does. Equivalently the function descends on the diamond-invariant open: its exact $t$-expansion is that of a trivial-character form, or one can average over the diamonds for $p\nmid\varphi(N)$. The target $E$ has no CM, hence cannot itself be a canonical lift. In their noncanonical-lift case the exact expansion and the reduced ordinary function are
$$
       G_p(t)=\sum_{(n,p)=1}\frac{a_n(E)}n t^n,\qquad
       \overline G_p=\frac{\theta^{p-2}\overline f_E}{{\rm Ha}^{p}},
       \qquad\theta=t\,d/dt.                                                \tag{1}
$$
For the second equality one uses the Katz ordinary weight-zero trivialization or the $t$-expansion principle. The numerator has weight $2+(p-2)(p+1)=p(p-1)$. The analytic germ in (1) is a single function of the fixed newform for each $p$, independent of the auxiliary prime and the quadratic field.

For each ideal class $\mathfrak a$ of $F$ choose a lift of its marked point to the projective full $q$-frame. Let $z_{\mathfrak a,i}$ be the old modular point of the quotient by its line $\tau^i L_0$. All these elliptic curves are canonical lifts at the fixed embedding into $R$: their CM orders are prime to $p$ and split at $p$, so all endomorphisms lift. More explicitly the ordinary CM $p$-divisible group splits by the two idempotents of $\mathcal O_F\otimes\mathbf Z_p$. Their ordinary reductions have endomorphism field $F$, so for the indicated $F$ none has $j=0,1728$. The level structures are prime to $p$. We have
$$
                    U_{q,p,a}(F)=
                 \sum_{\mathfrak a}\sum_{i=0}^q i G_p(z_{\mathfrak a,i})
                       \pmod {p^aR}.                                       \tag{2}
$$
This scalar is independent of the frame lifts after fixing the Artin generator and the two orientations.

Indeed the integral arithmetic differential character $\psi:E(R)\to R$ satisfies $G_p(z)=\psi(\phi z)$ at all these canonical lifts. This is the equality in the proof of Theorem 3.5, (4.77), prior to taking reductions. Consequently (2) equals $\psi(\sum_{\mathfrak a}B(z_{\mathfrak a}))$ modulo $p^a$. Changing a lift changes its argument by an actual $p^a$-multiple over the ring class field. In particular $U_{q,p,a}(F)\ne0$ gives a nonzero original class and finiteness of $\Sha(E/\mathbf Q)[p^\infty]$. For $a=1$ one can evaluate (2) entirely on ordinary reductions using the second function in (1). For $a>1$ use the genuine integral evaluations.

There is an all-depth converse for the fixed quadratic fields and primes of [the alternating formula](2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md) satisfying the split condition here. Keep its normalization of $W_q,P,Q,\lambda_p$. Then
$$
      U_{q,p,a}(F)=\lambda_p
       \bigl(W_q(Q)\psi(P)-W_q(P)\psi(Q)\bigr)\pmod {p^aR}.                \tag{3}
$$
Restriction to the ring class field identifies the Heegner Kummer class with the Kummer class of the stated Mordell–Weil combination. Their representatives therefore differ by a $p^a$-multiple there. The field is unramified at the marked $p$, so applying the same integral $\psi$ proves (3), including when the right side is zero. For a rational point $V$ its exact value is
$$
                  \psi(V)=\frac{1-a_p(E)+p}{p}\log_E(V).                  \tag{4}
$$
To see this first take a multiple in the formal group. The order-two character there is $(\varphi^2-a_p\varphi+p)\log_E/p$, with $\varphi$ unramified Frobenius, and the input lies in $\mathbf Q_p$. Divide back in characteristic zero. Hasse's bound gives $1-a_p+p\ne0$, and either rational nontorsion point has nonzero local logarithm. Thus $t=\min(v_p\psi(P),v_p\psi(Q))$ is finite. In the finite-$h$ case choose $a>h+t$, $h=v_p(\lambda_p)$, and realize the two marked Weil coordinates to isolate the entry of valuation $t$ by the joint Kummer choice in the alternating formula. Then (2) is nonzero. Conversely if $\lambda_p=0$, all (2) vanish at every allowed depth. This proves that some scalar (2) is nonzero exactly when the usual primary group is finite in that setting, retaining all positive finite values of $h$.

The first Fourier coefficient in (1) is a unit. The sum in (2) imposes both the cyclic derivative and the complete ideal-class trace. A unit coefficient before these operations gives no lower bound for their value. The geometric isogeny and its rational Heegner subgroup identify which traces are required.

**Primary source.** Buium–Poonen, [Independence of points on elliptic curves arising from special points on modular and Shimura curves, II](https://math.mit.edu/~poonen/papers/local.pdf), Theorems 3.5 and 3.17, Lemma 4.7, and identities (4.8), (4.77)–(4.79).
