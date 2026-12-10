# R57, Supplement 273: the original ordinary companion and supersingular residue

**Status: proved intermediate residue formula. Both original completion targets remain open.**

Continue the fixed marked-curve construction. On the same smooth fine modular curve $X$ over a fixed number field, $G_d:X\to E_d$ is the actual sum of old modular parametrizations and rational torus rotations, $x$ the fixed Gaussian CM point, $t$ an algebraic étale parameter there, and $v=\beta/\alpha$ the normalized horizontal coordinate scaled to $v'(0)=1$. For $d=137,219$ one has
$$
 G_d^*\omega_d=f_d^{G}\ \text{in weight-two notation},\qquad
 G_d^*\omega_d=\sum c_{d,n}v^n\,dv,\quad e_x(G_d)\ge2.
$$
Thus the derivative of the formal elliptic logarithm at $x$ vanishes. Its coefficient of $v^p$ is $c_{d,p-1}/p\in\mathcal O_{L_p}$ at good primes. For the ordinary comparison primes this number is a unit if and only if the actual original integral $\Theta_d'(0)$ is a unit. The supersingular points in the following formula are in characteristic **the same ordinary study prime**. They belong to the special fiber of the entire modular curve; its marked point $x$ is ordinary. In particular they do not refer to supersingular reduction of $E_d$.

Let $\omega$ denote the modular Hodge bundle, let ${\rm KS}:\omega^2\to\Omega^1_X(\log{\rm cusps})$ be normalized by ${\rm KS}((dz/z)^2)=dq/q$ on the Tate curve, and let $\mathsf A\in H^0(X_{\bar k},\omega^{p-1})$ be the ordinary Hasse invariant with Tate expansion 1. For $F= f_d^G\in H^0(X,\omega^2(-{\rm cusps}))$ the notation means $G_d^*\omega_d={\rm KS}(F)$. Put $\bar a_p=a_p(E_d)\bmod p\ne0$. Then there exists a rational function $H_{d,p}$ on the reduced fixed curve, regular away from the supersingular locus, with at most simple poles there, satisfying
$$
 dH_{d,p}={\rm KS}\!\left(\bar F-\bar a_p\,\bar F^{\,p}/\mathsf A^2\right).
                                                                    \tag{1}
$$
It is determined up to a constant by (1) and this pole restriction. Let $v_{<p}(t)=v(t)\bmod t^p$, calculated by the fixed horizontal recurrence and reduced in characteristic $p$; its linear term is one. Choose a meromorphic differential $\eta_{p,x}$ on $X_{\bar k}$ with no poles off $x$, with principal part at $x$ that of $dv_{<p}/v_{<p}^{p+1}$. For each supersingular point $s$ choose a frame $e$ of $\omega$ and a parameter $y$ at $s$; define scalars by
$$
 \mathsf A=(h_s y+O(y^2))e^{p-1},\quad
 \bar F=(F_s+O(y))e^2,\quad
 {\rm KS}(e^2)=(k_s+O(y))\,dy,\quad
 \eta_{p,x}=(b_s+O(y))\,dy.
$$
Then the original divided digit is
$$
        \boxed{\quad c_{d,p-1}/p\bmod p
             =-\bar a_p\,\sum_{s\ {\rm supersingular}}
                               \frac{F_s^{\,p}\,k_s\,b_s}{h_s^2}.\quad}    \tag{2}
$$
All choices are made on the *same* marked $X$ for both target rows. In (2), $\eta_{p,x}$, $k_s$, $h_s$, and the index set are common; the special values of the two fixed weight-two cusp forms and the two original unit roots are retained. The support has $O_X(p)$ geometric points, since the Hasse invariant has simple zeros and its divisor has degree $(p-1)\deg\omega$. The resulting scalar is in the residue field of definition with the prescribed frames and embedding.

**The actual CM ordinary companion.** First work with the genuine new parametrization $\varphi_b:X_0(N_b)\to E_b$, normalized at infinity, and $b=a_0(\chi_D\circ N)$, the Gaussian Hecke character of $E_d$. Write $f_b=\theta_b=\sum a_m q^m$ and $\varphi_b^*\omega_d=m_b f_b\,dq/q$, where $m_b$ is the fixed rational nonzero differential normalization. Since the finite character of $\psi_1$ takes values in fourth roots of unity and $\chi_D$ is quadratic, the CM Hecke character $b^{p-2}$ has the same finite conductor as $b$ for $p\equiv1\bmod4$. Indeed $p-2\equiv-1\bmod4$, which inverts the complete finite part. Its theta form $g_{b,p}=\theta_{b^{p-2}}$ is a genuine weight $p-1$ ordinary holomorphic cusp form at the same tame level, with trivial nebentype (the restriction of the finite part to $\mathbf A_\mathbf Q^\times$ is the same quadratic character); its coefficients are integral. At every $m$ prime to $p$,
$$
                   a_m(g_{b,p})\equiv a_m(f_b)/m\pmod p .                 \tag{3}
$$
For ideals coprime to the Gaussian conductor the Gaussian numbers $b(\mathfrak a)$ are units at the chosen split embedding and $b(\mathfrak a)^{p-2}\equiv b(\mathfrak a)^{-1}$. The Gaussian norm is $N\mathfrak a=m$. Conjugating ideals leaves the conductor and the complete sum unchanged and replaces $b(\mathfrak a)^{-1}$ by $b(\mathfrak a)/m$. This proof includes $m$ divisible by a bad old prime, with the same primitive Euler convention on both sums. At $p$ put $\pi_b=b(\mathfrak p)$, $\bar\pi_b=b(\bar{\mathfrak p})$, so $v_p(\pi_b)=1$ and $\pi_b\bar\pi_b=p$. Set $\epsilon_b=\pi_b/p=\bar\pi_b^{-1}$, a $p$-unit. The unit root of $g_{b,p}$ reduces to $\bar\pi_b^{p-2}\equiv\epsilon_b$. The other root is zero modulo $p$; the full coefficient at $m p^j$ of $g_{b,p}$ consequently reduces to $\epsilon_b^{\,j}a_m/m$ if $(m,p)=1$. In particular the Artin or Gaussian root has not been replaced by a choice of sign.

**A Frobenius difference of the true morphism.** Work over the unramified completion at the split prime, with an arithmetic lift of residue Frobenius $\sigma$. On the completion of the ordinary modular curve let $\Phi:X_{\rm ord}\to X_{\rm ord}^{\sigma}$ denote quotient of the universal elliptic curve by its canonical order-$p$ connected subgroup. On the Tate object this sends $q$ to $q^p$, with the functorial Frobenius change of marking. Its reduction is relative Frobenius. The CM endomorphism $[\pi_b]$ on the ordinary constant target lifts its Frobenius: on the chosen formal group its differential is $\pi_b$, and its reduction is the purely inseparable endomorphism with the trace $a_p=\pi_b+\bar\pi_b$. This matches Frobenius rather than its unit-root Verschiebung. For the rational target models the $\sigma$-twist is identified using the given rational model. Define a function on the ordinary tube by
$$
        \Delta_{\varphi_b}
        =p^{-1}\log_{\omega_d}\left(\varphi_b^\sigma\circ\Phi
                                                   -[\pi_b]\circ\varphi_b\right).
                                                                      \tag{4}
$$
The elliptic difference reduces to zero as a morphism on the special ordinary fiber. Its local formal parameter is in $p\mathcal O$ on the integral ordinary formal scheme; the formal logarithm divided by $p$ is integral there for $p>2$. Thus its reduction is a regular algebraic function on that ordinary locus. The Tate expansion of the characteristic-zero function at infinity, where $\varphi_b(\infty)=0$, is
$$
 \Delta_{\varphi_b}(q)=\frac{m_b}{p}
 \left(\sum_{n\ge1}a_n q^{pn}/n-\pi_b\sum_{n\ge1}a_n q^n/n\right).
$$
For $p\nmid m$, the coefficient at $m p^j$ equals
$$
                   -m_b\,\epsilon_b^{\,j+1}\,\frac{a_m}{m}.
$$
For $j\ge1$ this follows from $p a_{p^{j-1}}-\pi_b a_{p^j}=-\pi_b^{j+1}$, and for $j=0$ it follows from the second summand alone. By (3) and the ordinary $p$-power coefficients, the full reduction of (4) has the same Tate expansion as the rational function $-\bar\epsilon_b\,\bar m_b\,\bar g_{b,p}/\mathsf A$. Equality follows on the connected ordinary component by the $q$-expansion principle (equivalently equality of rational functions with equal Laurent series at a smooth cusp). In particular
$$
               -\bar\epsilon_b^{-1}\,\overline{\Delta_{\varphi_b}}
                                    =\bar m_b\,\bar g_{b,p}/\mathsf A .    \tag{5}
$$
One can establish (5) first on the fine modular covering; it then descends wherever the modular parametrization does. This proof identifies the full function, including its Frobenius-constant portion, not just its first differential.

Pass now to $G=G_d$. The construction is additive in elliptic-curve maps. It respects Gaussian CM endomorphisms in the finite old sums, which commute with $[\pi_b]$ and are fixed under the chosen $\sigma$ since $p$ splits in $K$. It commutes with prime-to-$p$ modular isogeny correspondences: for each of the finitely many degeneracy maps $m_j:X\to X_0(N_b)$ associated with the fixed finite translates and rational rotations, $m_j^\sigma\circ\Phi_X=\Phi_{X_0(N_b)}\circ m_j$ on the ordinary integral formal schemes. Indeed an isogeny of degree prime to $p$ identifies their $p$-divisible groups and carries the canonical subgroup to the canonical subgroup. Any fixed translation by a point changes (4) only by an additive constant. It follows that $H_{d,p}=-\bar\epsilon_b^{-1}\overline{\Delta_G}$ is the corresponding fixed sum of pullbacks of the actual functions in (5), up to a constant. As these prime-to-$p$ maps are étale on fine integral moduli away from cusps as maps of stacks, the pullbacks have at most simple poles on the supersingular geometric points of $X$. No pole is introduced on the cusps. Alternatively their denominators are the pullbacks of $\mathsf A$, with the same simple zeros since the Hasse invariant measures ordinarity of the common $p$-divisible group. Elliptic points on a coarse moduli space do not modify the argument on the chosen fine cover.

Differentiating (4) before reduction gives
$$
 d\Delta_G=p^{-1}\Phi_X^*(G^{\sigma*}\omega_d)
                                     -\epsilon_b G^*\omega_d.
$$
The reduction of the first term is ${\rm KS}(\bar F^p/\mathsf A^2)$. To see it, on the Tate curve quotient by the canonical subgroup sends $q$ to $q^p$, and the extra pullback factor on $dq/q$ is exactly $p$; the coefficients are acted upon by $\sigma$. The Hasse invariant has Tate expansion 1 and the weight on the right equals $2p-2(p-1)=2$. Thus the two algebraic one-forms agree on the ordinary connected curve by their Tate expansions. On a fixed fine-level component choose a Tate cusp together with its image on the Frobenius-conjugate component. If the local uniformizer is $q^{1/M}$, its Frobenius image is its $p$-th power with the simultaneously transported prime-to-$p$ level marking. This yields the same statement; alternatively it follows by naturality of the ordinary divided Frobenius under each fixed degeneration. Since $\epsilon_b^{-1}\equiv a_p(E_d)$, (1) follows. Every rational function over the perfect residue field with differential zero is a $p$-th power. A $p$-th power with only possible simple poles has none. Consequently the specified rational primitive is unique up to constants on each connected proper component.

**The $p$-th coefficient and the residue.** Let $Y(v)=\log_{\omega_d}(G(t(v))-G(x))$. Then $Y$ starts in degree $e_d$ and $y_p=[v^p]Y(v)=c_{d,p-1}/p$ is integral by ramification. At $x^\sigma$ take the conjugate horizontal CM coordinate $v^\sigma$. The marked point $x$ is the Gaussian canonical lift. Its canonical quotient equals the lift at $x^\sigma$, after the transported level marking. In the Serre–Tate coordinate, quotient sends $1+U$ to $(1+U)^p$ up to an exponent which is a unit if different Tate generators were chosen. Thus in the normalized horizontal logarithm
$$
                         \Phi_X^*v^\sigma=p\,b_p\,v,\qquad b_p\in W^\times
$$
on this characteristic-zero disk. In particular this is linear in $v$ through every degree. Subtract the value of (4) at $x$. Its $v^p$-coefficient is
$$
                  p^{p-1}b_p^p\,y_p^\sigma-\epsilon_b\,y_p
                                  \equiv-\bar\epsilon_b\,\bar y_p\pmod p.  \tag{6}
$$
Reduction commutes with this coefficient calculation. To verify that subtle point, both terms in the elliptic logarithmic difference start in degree $e_d$ after subtracting the value at $x$; since $\Phi_X^*v^\sigma$ is linear, every $v$-coefficient of the difference below $e_d$ is zero in characteristic zero. The whole difference already lies in the integral local ring in the algebraic parameter $t$; after subtraction its $t$-series has the same initial order. Composing that series with $t(v)$ to degree $p$ uses only its coefficients through $p-e_d+1$, all integrally computed modulo $p$. Consequently (6) gives the actual residual identity
$$
              \bar y_p=[v_{<p}^{\,p}]
                     \left(H_{d,p}(t(v_{<p}))-H_{d,p}(x)\right).           \tag{7}
$$
The local coefficient notation means expansion in the indicated formal parameter; $\eta_{p,x}$ uses its ordinary differential. The right side is unchanged if the formal parameter is extended differently in degrees $\ge p$, because the tested function has zero linear term. The equality is a statement about the divided coefficient of the primitive. In contrast, the Cartier image of $G^*\omega_d$ already vanishes at $x$ since Cartier is natural under pullback and $G$ is ramified there.

The required principal part $dv_{<p}/v_{<p}^{p+1}$ has zero residue. The residue exact sequence or Riemann–Roch on the proper curve gives the required differential with no further poles. Such differentials differ by a holomorphic one. At a supersingular point write $H_{d,p}=C_s/y+O(1)$ using (5). Compare the coefficients of $dy/y^2$ in (1). The holomorphic first summand contributes none and the second gives $-\bar a_p F_s^p k_s/h_s^2$; hence $C_s=\bar a_p F_s^p k_s/h_s^2$. The residue of $H_{d,p}\eta_{p,x}$ at $x$ is exactly (7); the constant term of $H_{d,p}$ contributes zero since $\eta_{p,x}$ has zero residue. The product has its only other possible poles at the supersingular points. Summing the residues gives (2), independent of the allowed holomorphic ambiguity in $\eta_{p,x}$. At a vanishing $F_s$ the residue is zero; the sum includes every supersingular point and needs no choice of representatives for quaternionic orbits.

The fixed weight-two differential has only finitely many geometric zeros counted with multiplicities bounded by the fixed canonical divisor, whereas the supersingular set grows with $p$. Thus for each individual target row the coefficient function $F_s$ is nonzero at some supersingular points for all sufficiently large study primes. In fact the two columns of values are linearly independent for all sufficiently large $p$: their characteristic-zero forms are nonzero in distinct away-from-level Hecke eigensystems (one fixed split auxiliary eigenvalue distinguishes the two quadratic twists). After removing a fixed finite set this remains true modulo $p$. Any nonzero combination vanishing at every supersingular point would have more zeros than its fixed degree. This supplies genuine rank for the two evaluation columns. Equation (2) pairs both columns against one specified normalized differential; linear independence by itself does not determine either pairing. No horizontal supply of nonzero pairings or a bound for the excess in the full usual Selmer module follows from that rank.

## Primary-source priority and dependency

The fixed original maps, reference-unit normalization and exact divided jet are [R272](R57-two-hundred-seventy-second-supplement-the-fixed-ramified-morphism-and-first-ordinary-digit.md). Buium–Poonen, *Independence of points on elliptic curves arising from special points on modular and Shimura curves, II: local results*, Compositio Mathematica 145 (2009), [author text](https://math.mit.edu/~poonen/papers/local.pdf), Theorem 3.17(3), already identifies the canonical-lift reciprocity Fourier series as the ordinary CM Frobenius primitive and gives its residual Artin–Schreier equation. Their Remark 3.18 asks for a direct rational-function argument. That priority is retained here. The actual weight-(p−1) CM theta quotient above supplies the direct identification, its simple-pole information, and the stated original divided-coefficient residue with every fixed old map retained.

The standard open in their theorem initially omits j=0 and 1728. The proof here works on the fine marked model and identifies the rational function directly, so it does not invoke that initial open at the Gaussian marked point. Root checked the exact primary theorem and remark, and root/global review read this entire proof. Original draft SHA-256: d5913d26e8698443ea6701429ac63f51c7307730fb4492cf04ccf0575a4f5741.

The supersingular points are points of the modular curve in characteristic the same split ordinary study p; neither target elliptic curve is being changed to supersingular reduction. The two residue columns have rank two for large p, but their pairing against the one required differential can vanish simultaneously. No infinite-prime conclusion follows from column rank.
