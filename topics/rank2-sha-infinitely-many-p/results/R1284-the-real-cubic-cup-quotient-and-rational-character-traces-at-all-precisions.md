# R1284. The real cubic cup quotient and its rational character traces at every precision

Let $E=E_{-648}$, $A=E_{-72}$ and $B=E_{-8}$, where $E_d:y^2=x^3+d$. Keep $K=\mathbf Q(\sqrt{-3})$, $s=\sqrt[3]{3}>0$ and $D=K(s)$. Fix an inert $p\ge5$, embed $s$ in $\mathbf Q_p$ by its unique $p$-adic root, and put $\Phi=K_p$, $\mathcal O=\mathcal O_\Phi$. We use the global cups and the positive and negative signed systems of the [cubic cup note](../notes/2026-12-07-the-two-e24-signed-systems-over-one-fixed-pure-cubic-field.md). We omit the finitely many primes of nonunit algebraic rank-zero central value or change of integral basis.

## A second genuine cup in precisely the same coefficient representation

The conductor of $B$ is $576$. Its displayed discriminant is $-2^{10}3^3$ and the model is minimal at both bad primes. At two, Tate's algorithm has type $\mathrm I_0^*$ since the auxiliary polynomial $T^3-1$ is separable modulo two. At three, shift $x=X+2$ to obtain $y^2=X^3+6X^2+12X$, with $a_6=0$, $v_3(b_8)=2$. The type is $\mathrm {III}$. Ogg's formula gives exponents six and two. The associated weight-two eigenform has no bad Euler factors and $a_n=0$ outside $n=1\bmod6$. Its coefficients satisfy $|a_n|\le 2n$. Direct point counts give $a_1=1,a_7=4,a_{13}=-2,a_{19}=8$. With $c=2\pi/24$ the absolute tail of the Fourier series at $i/24$ beginning at $25$ is at most
$$
 2e^{-25c}\left(\frac{25}{1-e^{-6c}}+
               \frac{6e^{-6c}}{(1-e^{-6c})^2}\right)<\frac15.
$$
For example use $c>1/4$, $e^{-6c}<1/4$, $e^{-25c}<1/500$. The first term $e^{-c}>2/3$ exceeds this tail plus $2e^{-13c}<1/10$. Hence the form does not vanish at the Fricke fixed point, and its root number is $+1$. The central Mellin formula now gives $L(B,1)=2\sum a_n e^{-cn}/n>0$, using $2e^{-7c}/(1-e^{-6c})<1/2$. The curve is [576.f3](https://www.lmfdb.org/EllipticCurve/Q/576/f/3). The CM conductor has ideal $(8\sqrt{-3})$. Inflation to $(72)$ raises only the exponent of the already bad prime over three.

Under the same choice of CM type write $\eta=\rho_A/\rho_E$, with order three. Then $\rho_B=\rho_E\eta^2$. In particular all three ordered cups
$$
 C(A,E),\qquad C(B,A),\qquad C(E,B)
$$
have coefficients $\mathcal O(1)\eta$. Here $C(X,Y)$ uses the conjugated first system $\widetilde z_X$ and the second system $z_Y$. Indeed $\rho_X\rho_Y^{-1}=\eta$ in each case. The local identifications all come from the maps between consecutive twists given by $(x,y)\mapsto(s^{-2}x,s^{-3}y)$ from $E$ to $A$ and from $A$ to $B$. They are isometries for the Weil pairing and are defined over $\mathbf Q_p$.

For all sufficiently large inert $p$, $\mathscr L_B$ is a unit in $\Lambda=\mathcal O[[\Gamma]]$. This is the rank-zero implication of Burungale–Kobayashi–Ota, *J. Inst. Math. Jussieu* **23** (2024), proof of Corollary 4.11(i), after discarding the finitely many prime divisors of the fixed nonzero algebraic central value and the normalizing periods. Alternatively it suffices for the rational-coefficient leading term to use the nonzero number $\mathscr L_B(1)$ provided by the signed interpolation at the trivial character. The rank-one $\mathscr L_A(1)$ is nonzero by the companion note. The signs for $(E,A,B)$ are $(+,-,+)$. In consequence $C(B,A)(1)$ has nonzero invariant at $p$ and $C(E,B)$ has identically zero invariant at $p$. These statements use Lemma 3.15 of BKO over the full algebra, including its same-sign isotropy.

Let $v_\pm$ be common signed generators after the above transports. If $\iota(\gamma)=\gamma^{-1}$ and $t=\gamma-1$, the local invariants of the first two cups have the form
$$
 b_{-+}\,\iota(\mathscr L_A\mathscr L_E),\qquad
 b_{+-}\,\iota(\mathscr L_B\mathscr L_A).
$$
The two $b$'s are the pairings of the common generators in the two orders. At the trivial character $b_{-+}(1)=b_{+-}(1)\ne0$. Indeed on $H^1(\Phi,V_p(E))$ the local Tate pairing obtained from the Weil pairing is symmetric because the sign of exchanging two degree-one classes cancels the alternating sign of the Weil pairing. Extend coefficients, decomposing the two CM summands. The nontrivial involution $c$ of $\Phi/\mathbf Q_p$ interchanges them, preserves the symmetric pairing and has square one on cohomology. Hence $(cx,y)=(cy,x)$ for two elements of the same summand. This is precisely the augmentation of the pairings in the two orders in BKO (2.11), (3.15). The argument uses the quotient action on cohomology, which is independent of the lift of $c$. Use the same identification of $\mathcal O(1)\eta$ for each cup, via the two isogenies just displayed. Since $t^2$ divides $\mathscr L_E$, the ratio of the original degree-two invariant to this nonzero genuine degree-zero invariant is
$$
 r_p=\frac{[t^2]\operatorname{inv}_p C(A,E)}
               {\operatorname{inv}_p C(B,A)(1)}
     =[t^2]R,\qquad R=\frac{\mathscr L_E}{\mathscr L_B}\in\Lambda.
 \tag{1}
$$
Inversion has derivative $-1$ at augmentation and preserves the leading quadratic coefficient.

## Full matched-parity values and their field of definition

Use real-compatible Betti generators transported by $j:E\to B$ as in BKO §3.1.1. Thus the ratio of the CM periods for the Néron differentials is $\Omega_B/\Omega_E=s^2$. Transport $v_+$ between the curves. Under the dual inverse of the Tate map, the corresponding invariant differential $\omega_E$ is sent to $s^{-2}\omega_B$, since $j^*\omega_B=s^2\omega_E$. BKO (2.5) and (2.9) give
$$
 \frac{\delta^B_{\theta^{-1}}(v_{+,B})}
      {\delta^E_{\theta^{-1}}(v_{+,E})}=s^{-2}
$$
for every finite character $\theta$ of matched parity. In particular this comparison is independent of the conductor. With these choices BKO Lemma 3.14 gives exactly
$$
 R(\theta)=
 \frac{L_{p\mathfrak f_E}(\overline{\varphi_E\theta},1)}
      {L_{p\mathfrak f_B}(\overline{\varphi_B\theta},1)}.
 \tag{2}
$$
In an alternative convention using a common transported differential on both sides, one places the compensating real $p$-adic algebraic change of frame in both sides of (2). Equation (1) uses transported Betti and local generators. Both Euler products in (2) omit the same primes $2,3,p$. The denominator is nonzero because $\mathscr L_B$ is a unit and the matched-parity local factor is nonzero.

Suppose $\theta$ has order $p^n$. Put $M=72p^{n+1}$ and take an auxiliary elliptic curve $E_0/\mathbf Q$ with CM by $\mathcal O_K$, lattice $\Omega_0\mathcal O_K$ and rational invariant differential. For example $E_{-1}$ suffices. Write $T=\Omega_0/M$. For each $i=E,B$, write $\varphi_i((a))=a\gamma_i(a)$. The classical lattice series for the Hecke $L$-function, grouped by residue classes modulo $M$, expresses the ratio on the right of (2) as $S_E/S_B$, where
$$
 S_i=\sum_{a\in(\mathcal O_K/M)^\times}
 \overline{\gamma_i(a)\theta((a))}\, Z^*(aT).
 \tag{3}
$$
Here $Z^*$ denotes the completed zeta function of $E_0$. For $\operatorname{Re} z>1$ this grouping is obtained by summing $\overline{\gamma_i(a)\theta((a))}\bar a/|a|^{2z}$ and dividing by six for the units. Continuing at $z=1$ gives the weight-one Eisenstein–Kronecker sum in each residue class. The lattice scaling, $M^{-1}$, and the factor one sixth are identical in numerator and denominator. At a nonzero $M$-torsion point $P$ one also has
$$
 Z^*(P)=-\frac{D\log\psi_{M+1}(P)}{M(M+1)}
$$
with $D$ the derivative dual to the invariant differential. This follows from $(M+1)^{-1}D\log\psi_{M+1}=\zeta((M+1)z)-(M+1)\zeta(z)$ and quasi-periodicity at $Mz$. Thus the values in (3) are genuinely algebraic, with the Galois equivariance of the indicated rational function.

Take $\sigma\in G_{K(\mu_{p^n})}$. It multiplies $T$ by some $b\in(\mathcal O_K/M)^\times$ and fixes the finite character values in (3). Permuting $a\mapsto ba$ gives
$$
 \frac{\sigma(S_E/S_B)}{S_E/S_B}=\gamma_E(b)/\gamma_B(b)
$$
whenever $S_E\ne0$. Equivalently this is a linear equivariance identity also when $S_E=0$. The quotient character on the right is cubic and trivial on all global units. As a character of $G_K$ acting on the torsion, it therefore has kernel cutting out $D/K$. Indeed at a good Frobenius with prime ideal $(\alpha)$ the CM torsion character is represented by $\alpha$ times a global unit, and the cubic quotient evaluates as the twist $\rho_E/\rho_B$ there. Frobenius density identifies these finite characters, up to inversion if opposite reciprocity conventions are used. It follows that $R(\theta)\in D(\mu_{p^n})$.

The two complex $L$-values in (2) are real. The terms for $\mathfrak a$ and $\bar{\mathfrak a}$ are conjugate for real $z$ in absolute convergence, because $\varphi_i(\bar{\mathfrak a})=\overline{\varphi_i(\mathfrak a)}$ and $\theta$ is anticyclotomic. Continuation proves the assertion at one. Complex conjugation acts on $D$ by fixing the real $s$ and interchanging $\omega,\bar\omega$, and sends a $p^n$-th root of unity to its inverse. At the chosen $p$-adic place $D$ completes to $\Phi$, and $\Phi$ is linearly disjoint from the totally ramified $\mathbf Q_p(\mu_{p^n})$. Thus the same action on this finite field is the product of $\sigma_\Phi\in\operatorname{Gal}(\Phi/\mathbf Q_p)$ and inversion on $\mu_{p^n}$. This argument needs no action of global complex conjugation on the whole algebraic closure at a $p$-adic place.

It follows that $\sigma_\Phi R(\theta^{-1})=R(\theta)$ in the sense that $\sigma_\Phi$ acts on the coefficients of the power series. This holds on infinitely many finite-order specializations in the matching parity. A nonzero element of $\mathcal O[[t]]$ has finitely many distinct such zeros by Weierstrass preparation. Hence
$$
 \sigma_\Phi R=\iota R.
 \tag{4}
$$
In the coordinate $Y=(\gamma-1)/(\gamma+1)$, inversion sends $Y$ to $-Y$. Consequently all even coefficients of $R$ in $Y$ lie in $\mathbf Z_p$ and all odd coefficients in $\sqrt{-3}\mathbf Z_p$. In particular $r_p\in\mathbf Q_p$ and actually $r_p\in\mathbf Z_p$ in (1). Equivalently, the two supported Brauer coordinates over the non-Galois cubic field for the genuine degree-two class lie on the single rational line determined by the nonzero degree-zero class $C(B,A)$. This follows from the local invariant and the lossless fixed-field descent in the companion note. The remaining horizontal assertion is $r_p\ne0$ at infinitely many inert $p$. Neither (4) nor the nonvanishing of the reference class gives this assertion.

[The local pairings, reciprocity and signed interpolation, BKO §§2–3](https://doi.org/10.1017/S147474802300021X).


## Rational traces at the first layer and at arbitrary finite precision

There is a single $d\in\{1,2\}$, independent of $p$ and $\theta$, such that $\alpha(\theta)=s^{-d}R(\theta)\in H_n=(K(\mu_{p^n}))^+$. Indeed the transformation character in (3) is the fixed cubic character cutting out $D/K$, whence it is a fixed power $d$ of the Kummer character of $s$. Complex conjugation fixes both $R(\theta)$ and $s$. We have $D\cap K(\mu_{p^n})=K$, since $D/\mathbf Q$ is nonabelian of degree six and its only proper nontrivial Galois subfield is $K$, whereas $K(\mu_{p^n})/\mathbf Q$ is abelian. Each automorphism of $\mathbf Q(\mu_{p^n})/\mathbf Q$ thus extends fixing $D$. If it raises $\mu_{p^n}$ to the $a$-th power, the substitution used in (3) now gives $\alpha(\theta)\mapsto\alpha(\theta^a)$. Indeed the two wild factors acquired by permuting the torsion cancel, and the tame quotient is trivial on the automorphism fixing $D$. These give all $\varphi(p^n)$ conjugate embeddings of $H_n$, counted with multiplicity even if $\alpha(\theta)$ is in a subfield. The unitary automorphic inductions of $\varphi_i\theta$ are cuspidal because the two infinity types are distinct. They have trivial central character since the initial elliptic curves do and the anticyclotomic characters of odd order restrict trivially to rational ideles. Hence they are symplectic of degree two. Theorem 1 of Lapid and Rallis gives nonnegative central values. At the primitive wild levels we use, the omitted primes $2,3,p$ are ramified for both GL(1) Hecke characters and there are no local factors to reinsert. Thus $\alpha(\theta)$ is totally nonnegative, and totally positive whenever nonzero.

Fix a generator $\gamma$ of the anticyclotomic group and let $\theta(\gamma)=\zeta_p$ at the first layer. This layer has root number $+1$ for both curves by the formula $W(\varphi_i\theta)=(-1)^{n+1}W(\varphi_i)$ for characters of order $p^n>1$. Define $Z(\zeta)=2-\zeta-\zeta^{-1}$. The following single nonnegative rational number reads the genuine cup:
$$
 T_p=\mathrm{Tr}_{H_1/\mathbf Q}
 \left(\frac{\alpha(\theta)}{Z(\zeta_p)}\right),\qquad
 T_p\in \mathbf Z_{(p)},\qquad
 T_p\equiv s^{-d}r_p\pmod p.
 \tag{5}
$$
On the right $s$ is the distinguished root in $\mathbf Q_p^\times$. In fact $Z(X)=-(X-1)^2/X$. At each conjugate with $X=\zeta_p^a$, the value $\alpha(\theta^a)/Z(X)$ is the value of the single integral power series $H(X)=-s^{-d}XR(X)/(X-1)^2$ with coefficients in $\mathcal O$. Its residue is $-s^{-d}r_p$ and belongs to $\mathbf F_p$ by (4). Summing over the $p-1$ embeddings gives (5). Positivity follows from $2-2\cos(2\pi a/p)>0$. If the numerator of $T_p$ in lowest terms is prime to $p$, then the usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite. The numerator and the denominators outside $p$ still vary with $p$.

The absence of a fixed depth cutoff can be kept in the same rational trace formulation. For $h\ge1$ put
$$
 P_h(X)=\prod_{j=1}^h\Phi_{p^{2j-1}}(X),\qquad
 w_h(\zeta)=\frac{p^h}{(1-\zeta)P_h'(\zeta)} .
$$
At each of these $h$ matched layers use the genuine value $H(\zeta)=\alpha(\theta)/Z(\zeta)$, with $\theta(\gamma)=\zeta$. Then
$$
 D_{p,h}=\sum_{\zeta:\,P_h(\zeta)=0}
       H(\zeta)\,\frac{w_h(\zeta)+w_h(\zeta^{-1})}{2}
 \ \in\mathbf Q\cap\mathbf Z_p,\qquad
 D_{p,h}\equiv -s^{-d}r_p\pmod {p^h}.
 \tag{6}
$$
To see this, divide the integral series $H(1+t)$ by the monic distinguished polynomial $P_h(1+t)$ in $\mathcal O[[t]]$. Its integral remainder is the Lagrange interpolant on these roots. Its value at $t=0$ is congruent to $H(1)$ modulo $P_h(1)=p^h$ and equals $\sum_{\zeta}H(\zeta)w_h(\zeta)$. By the Galois covariance just proved this last number is fixed by $\operatorname{Gal}(K(\mu_{p^{2h-1}})/K)$, hence is in $K$. Under complex conjugation each $H(\zeta)$ is fixed and $w_h(\zeta)$ changes to $w_h(\zeta^{-1})$. Since $p$ is inert and $H(1)\in\mathbf Z_p$, the rational real part satisfies the same congruence. This proves (6). In particular $r_p\ne0$ if and only if at least one of the rational numbers $D_{p,h}$ is nonzero modulo $p^h$. This exact reconstruction allows $h$ to depend on $p$. Its weights beyond the first layer are signed, and no archimedean height estimate for their whole trace is asserted.

[Central positivity, Lapid–Rallis, Theorem 1, pp. 891–892](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf).