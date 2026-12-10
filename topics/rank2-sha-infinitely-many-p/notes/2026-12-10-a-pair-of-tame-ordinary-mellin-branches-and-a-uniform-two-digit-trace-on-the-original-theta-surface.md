# Two tame Mellin branches at the study prime and a two-digit Fourier formula on the original theta surface

Let $K=\mathbf Q(\sqrt{-3})$, $B=K+jK$, $j^2=-1$, and let $\varphi$ be the arithmetic CM character of $E:y^2=x^3+225$. The central character of $\mathrm{AI}_K(\varphi/|\varphi|)$ is trivial. Take the original trivial toric lines at $2,3,5$, including the ramified torus uniformizer at three, the integral spherical lines at the other good places, and the weight-two line at infinity. Denote the original ordinary unit root by $\alpha$, with $\beta=p/\alpha$.

There are infinitely many sufficiently large split primes $p$ on any prescribed fixed full old ray which are themselves positive prime values $p=x^3+30y^3$. Indeed in the affine-congruence binary cubic prime theorem used in [the one-prime construction](2026-12-10-one-moving-split-prime-for-the-positive-rank-cubic-companions-of-the-original-ordinary-period.md) take $x=1,y=0$ modulo the full fixed modulus, with $9$ included. Impose only the congruences in this sentence, with no separate local cube condition at the prime to be produced. The proof there gives $xy\ne0$ and an actual nontorsion point on $E_p:y^2=x^3+225p^2$. Now the varying ramification is **at** the study prime. We compute the change in the ordinary vectors and the physical test.

Use the Kummer character $\nu$ of $p$, trivial at the old places and with components $(\theta,\theta^{-1})$ at the study prime in the chosen order. Choose the order in which the original first inducing character $\mu_1$ has $\sqrt p\,\mu_1(p)=\alpha$. Thus $\mu_2=\mu_1^{-1}$ and $\sqrt p\,\mu_2(p)=\beta$. On units $\theta$ has order three and conductor one, and $\theta(p)=1$ since the norm of $\sqrt[3]p$ from its local cubic extension is $p$. Let $\eta$ be the cubic Dirichlet idelic character of conductor $p$ whose local unit character is $\theta^{-1}$. It is even, unramified off $p$, and $\eta_p(p)=1$. Since $p\equiv1\bmod9$, $\theta$ kills the global $\mu_6$. Write $\eta_K=\eta\circ N_{K/\mathbf Q}$. Below all character indices $a,i,k$ are in $\mathbf Z/3$.

Let $A_i$ be the anticyclotomic restriction of the original primitive Katz measure of $E$, evaluated on the finite branch $\nu^i$ and the same varying principal character. Its primitive Hecke factor is $\varphi\nu^i$. In particular $A_0$ is the native one, and $A_2$ interpolates the character of $E_p$. The finite branch is incorporated at $p$ before interpolation. The order at augmentation is denoted $d_i$, including infinity for an identically zero series. The original Selmer bound gives $d_0\ge2$, and $d_0\ge4$ when the usual $\Sha(E/\mathbf Q)[p^\infty]$ is infinite. Also $A_2(1)=0$: the infinitely many rational multiples of the above point give $L(E_p,1)=0$ by the CM analytic-rank-zero theorem, and the Katz interpolation at that finite character has a finite local factor. No rational point or rank is assumed on $E_{p^2}$.

## One ordinary vector and its two actual angular labels

For $a=1,2$ define
$$
 \sigma_a=\mathrm{AI}_K\bigl((\varphi/|\varphi|)\nu^a\bigr)^B
                      \otimes(\eta^a\circ\det),\qquad
 \Omega_{a,i}=\nu^{\,i-a}\eta_K^{-a},\qquad k=2a-i.                 \tag{1}
$$
The determinant outside the split realizations means reduced norm. The restriction of $\Omega_{a,i}$ to the rational ideles is the inverse central character of $\sigma_a$. Its two unit components at $p$ are $\theta^i,\theta^k$ and both take value one on the rational uniformizer. At the old places transport the original toric vectors by the unramified norm twist; the Kummer part at $2,3,5$ is locally trivial. At infinity use the original line. Choose a single vector $f_a$ for all $i$ in (1).

Locally at $p$ the representation is the normalized principal series with inducing characters $\mu_1,\mu_2\theta^{-2a}$. Use the Godement map
$$
 v_\Phi(g)=\mu_1(\det g)|\det g|^{1/2}
       \int_{\mathbf Q_p^\times}\Phi((0,t)g)
                  (\mu_1^2\theta^{2a})(t)|t|\,d^\times t,
 \qquad C_a(X,Y)=1_{p\mathbf Z_p}(X)1_{\mathbf Z_p^\times}(Y)\theta^a(Y).
                                                                         \tag{2}
$$
Take unit mass on $\mathbf Z_p^\times$. On the maximal compact, $v_{C_a}$ is supported on $K_0(p)$ and has value $\theta^{-2a}(d)$ there, where $d$ is the lower-right entry. Indeed the integration is then over $t\in\mathbf Z_p^\times$ and the characters of $t$ cancel. This gives the conductor-one newvector, normalized by $v(1)=1$. It has $U_p$ eigenvalue $\alpha$ in the counting convention with right matrices $\left(\begin{smallmatrix}p&b\\0&1\end{smallmatrix}\right)$. At the identity their sum gives $\sqrt p\,\mu_1(p)=\alpha$; on the other Bruhat cell the unit contributions sum a nontrivial cubic character and the remaining term evaluates to zero. In particular this vector has no spherical parent correction.

Use $t(u)=\operatorname{diag}(u,1)$ and $g_n=\left(\begin{smallmatrix}p^n&1\\0&1\end{smallmatrix}\right)$. Define the bounded measures $B_{a,i}$ by the stabilized masses $\alpha^{-n} f_a(t(u)g_n)$ on $u+p^n\mathbf Z_p$, with angular weight $\theta^i(u)$, then push to the principal unit coordinate. Multiplication of $g_n$ by the $p$ matrices above gives the children $u(1+p^n b)$, with right factor $\operatorname{diag}((1+p^nb)^{-1},1)$ fixing the test. Congruent lifts of $u$ give the same value. This proves compatibility from $n=1$ onward. The global function has finitely many values on the fixed definite class set for this $p,a$, so the measures are bounded in a discretely valued coefficient ring up to a common scale. We use full unit sums, keeping the same fixed Haar index in all branches.

For a deep primitive principal character $\chi$ these two measures have the bilinear comparison
$$
 B_{a,i}(T)\,(\iota B_{a,k})(T)
       = c_{a,i,p}[u_{a,i,p}]\,
                     A_i(T)\,(\iota A_k)(T),\qquad c_{a,i,p}\ne0.    \tag{3}
$$
Here $\iota$ inverts the principal character and the group-like factor permits a fixed change of conductor origin. The identity is of bounded measures after one scalar denominator. We give details about the ramified study test. On the dual side take $f_a^\vee=(\eta^{-2a}\circ\det) f_a$ in the contragredient, using self-duality before the Dirichlet twist. In the toric period against $\Omega_{a,i}^{-1}\chi^{-1}$ this gives the branch $k$ of the same $f_a$, since its additional unit factor on $t(u)$ is $\theta^{2a}(u)$. The dual vector has $K_0(p)$ character $\theta^{2a}$ on the *upper-left* entry. Its $U$ normalization on these cells is still $\alpha$ because $\eta_p(p)=1$. The conventional lower-right newvector of the dual representation would have the other unramified inducing character and would change the root.

For the newvector in (2), the normalized Kirillov function on diagonal arguments of nonnegative valuation is the unramified inducing character times the square root of the absolute value, and is zero on negative valuations. Equivalently its unit invariance follows from (2), its unit value from the Whittaker normalization, and its geometric nonnegative coefficients from the degree-one newvector local $L$-factor. Translation by $g_n$ contributes $\psi(t)$ and evaluates this function at $p^n t$. With unit Haar probability the Mellin integral at a character of conductor $p^n$ then reads only $v_p(t)=-n$ by unit Gauss orthogonality. At this valuation the Whittaker argument is a unit. The dual vector contributes the extra unit character $\theta^{2a}$ just computed, with the opposite additive character. Thus after the two counting indices cancel the Haar denominators, the study factors in the bilinear Waldspurger formula are
$$
              \alpha^{-2n}
                    G_n(\theta^i\chi)\,G_n(\theta^k\chi^{-1}),
 \qquad G_n(\xi)=\sum_{v\bmod p^n}^{\times}\xi(v)e^{2\pi i v/p^n}.
                                                                         \tag{4}
$$
All the characters here are even, so the sign on the dual additive character is immaterial. The global unramified-on-units parts of the two torus characters at the uniformizer cancel. The split torus bilinear local factor is the product of the two Kirillov Mellin integrals, with a fixed nonzero scalar for chosen models and Haar measures. This is the unnormalized bilinear formula; one need not divide by the pairing of the two particular translated vectors. The other local factors are the same nonzero full-old pairings as in the [original definite two-sector comparison](2026-12-09-a-definite-cm-point-and-the-quadratic-ordinary-coefficient-on-its-two-marked-sphere-sectors.md), with the inverse twists removed in the bilinear pairing. At other good primes the full spherical interpolation factors are retained.

To check (4) against Katz, take $\psi=\varphi\nu^a\eta_K^a$, $\chi_0=\Omega_{a,i}^{-1}$, and the variable $\chi'=\chi^{-1}$ in [Burungale–Disegni, proof of Lemma 2.4, (2.12)–(2.13)](https://www.numdam.org/item/10.5802/aif.3381.pdf). The primitive characters in the two factors, after conjugating the second ideal argument, are $\varphi\nu^i\chi$ and $\varphi\nu^k\chi^{-1}$. Equivalently $\psi\chi_0^{-1}=\varphi\nu^i$ and $\psi(\chi_0^c)^{-1}=\varphi\nu^k$. They meet the two self-dualities in that local-factor computation. The ordinary unramified inducing root is $\alpha$. At conductor greater than the fixed tame conductors, the two epsilon factors in (2.13) have inverse unit characters $\theta^i\chi$ and $\theta^k\chi^{-1}$ in Tate's Gauss formula. They give (4), including both conductor powers. This is why one cannot replace their product by $p^n$ in general. The period comparison is at fixed weight and for fixed $a,p$; it provides a nonzero constant, with all test-dependent scalar normalizations retained. This proves (3) on primitive characters via the bilinear toric formula, as in [the original bounded ordinary interpolation](2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md). Bounded Fourier uniqueness proves the measure identity.

## The primitive rectangle restores the normalizer after stabilization

There is an exact interchange on the actual ordinary tests:
$$
                           B_{a,i}=\iota B_{a,k}.                     \tag{5}
$$
We use the stated coordinates and conductor origins for this equality. Let $n=2m\ge2$ and $\chi$ have exact conductor $p^{2m}$ and trivial tame part. Define $c_\chi\in\mathbf F_p^\times$ by $\chi(1+p^{2m-1}v)=e^{2\pi i c_\chi v/p}$. In the sum of right translates of (2), the central scalar $p^{-m}$ leaves the vector unchanged since its central character has value one on $p$. On the determinant-unit matrix $p^{-m}t(u)g_n$ the unramified determinant prefactor equals one. The resulting row coordinates for (2) are
$$
                         (p^m uX,\ p^{-m}(uX+Y)).
$$
Sum the test over $u\bmod p^n$ with weight $\theta^i(u)\chi(u)$. As a Schwartz function the sum depends on chosen unit lifts; on $v(X)\ge1-m$ changing a lift by $p^{2m}$ changes the second row coordinate by a multiple of $p$, hence preserves its unit mask and tame character. Summation over the last digits of $u$ kills all strata with $v(X)>1-m$, since the row is then unchanged and $\chi$ is primitive. The remaining conditions imply $v(X)=v(Y)=1-m$. Write $X_0=p^{m-1}X$, $Y_0=p^{m-1}Y$, $u_c=-Y_0/X_0$. On this stratum the allowed units are $u=u_c+p^{2m-1}v$, $v\in\mathbf F_p^\times$, in the finite sum. The last-digit Gauss sum gives exactly
$$
 G_1(\theta^a)\theta^{-a}(c_\chi)
  1_{(\mathbf Z_p^\times)^2}(X_0,Y_0)\,
       \theta^{-i}(X_0)\theta^{-k}(Y_0)\chi(Y_0/X_0).               \tag{6}
$$
Indeed the second-coordinate tame factor is $\theta^a(X_0v)$ and the Gauss character from $\chi$ is $e^{2\pi i c_\chi v/(p u_c)}$. Using $i+a=-k\bmod3$ gives the two displayed powers. All the signs at $-1$ are one.

The integral matrix for $j$ exchanges the two coordinates up to one minus sign. Under this exchange (6) becomes the corresponding formula for $(k,\chi^{-1})$, since $c_{\chi^{-1}}=-c_\chi$. This is an equality of the transformed *Schwartz functions*, hence also of their images in the ordinary packet. At all other places rational transfer by $j$ preserves the good spherical data and the real Gaussian. The product sign on the three original bad toric lines is $+1$ by [the calibrated rotary symmetry](2026-12-09-the-rotary-symmetry-and-the-single-horizontal-sphere-for-the-definite-quadratic-coefficient.md); the present unramified norm twists do not change it since $\det j=1$. Rational left invariance now proves (5) at every primitive even conductor. A nonzero bounded series over a complete discretely valued ring, after division by its minimum coefficient valuation, is a unit times a distinguished polynomial by preparation. It cannot vanish at all these infinitely many distinct specializations. This establishes (5) at the full augmentation. It does not use an ordinary newvector for the opposite standard induction.

In particular (3) and (5) give
$$
                  2\operatorname{ord}_0 B_{a,i}=d_i+d_k.             \tag{7}
$$
The self branch $i=k=a$ is invariant under inversion. If it is nonzero its order is even, since inversion has derivative $-1$. Thus $d_a$ is even or infinite. In particular $d_2\ge2$ for the positive-rank companion; no information about the central value on $E_{p^2}$ is needed. For $a=1$, $i=0$ and $k=2$, both actual branches always have zero mass and first moment. If the original usual primary group is infinite, both also have zero quadratic moment. For $a=2$ the other paired labels are $0,1$ and retain the undetermined $d_1$. The $a=0$ row is the original spherical ordinary transform; its target branch and its inverse-pair branches use the original spherical parent. Spherical rotary symmetry and the same primitive comparison with the inverse characters give $2\operatorname{ord} B_{0,i}=d_i+d_{-i}$. The $a=1,2$ formula (2) for the newvector is not imposed at $a=0$.

## The fixed old theta input and the Fourier cost

Fix the positive Hermitian oscillator surface for $K+jK$ with form $|x|^2+|y|^2$, the common finite old Schwartz preimages and the archimedean Gaussian. The construction and algebraic normalization are the same as for [the one-direction trace](2026-12-10-a-uniform-ordinary-tail-and-one-cubic-division-trace-for-the-positive-rank-companion.md). Circle and finite compact source representatives suffice by principality of the split ideal ratios. Their extra character at $p$ cancels the simultaneous unit character $\theta^a$ of each complete input in (6); at other finite compact units the extra character is trivial. The target twist is already incorporated in (2). Thus in this realization the value at the identity of the full input is the fixed old theta functional $\mathcal T$ applied to that input, with the same probability and old period. Use this normalization of $f_a$ here. The identity first applies to the whole matching test; its expansion into individual modulations is taken by linearity after the source integral has been removed. Write $S(P,Q)$ for evaluation of the fixed old section of this surface in the symmetric Heisenberg frame. The two CM torsion coordinates in the next formula are the two parallel *dual* coordinates of the chosen split row polarization. This identifies the kernel without replacing it by the formal logarithm of a torsion point.

First, simultaneous dilation of a test by $z\mapsto pz$ in (2) multiplies its homogeneous vector by $p/\mu_1(p)^2=\beta^2$. This follows by substituting $pt$ for the scalar $t$ in the integral, using $\theta(p)=1$. Accordingly (6) contributes $\beta^{2m-2}$ times the unit-square test on unscaled $(X,Y)$. Second, its two ordinary additive Fourier coefficients at unit frequencies $A,B\bmod p^n$ have combined constant
$$
 p^{-2n}G_n(\theta^{-i}\chi^{-1})G_n(\theta^{-k}\chi)
        =p^{-n}\theta^a(c_\chi).                                    \tag{8}
$$
To verify it, in $G_n(\chi)$ sum along the orbits of $v\mapsto v(1+p^{n-1}b)$. Only $v\equiv-c_\chi\bmod p$ survives, so inserting a tame character $\theta^j$ multiplies the sum by $\theta^j(-c_\chi)$. For $\chi^{-1}$ the residue is $c_\chi$. Also $G_n(\chi)G_n(\chi^{-1})=p^n$. Since $-(i+k)=a\bmod3$, this proves (8). Nonunit frequencies give zero by primitivity. The factor in (8) cancels the last-digit angular character in (6).

Take $P_n$ as the physical generator given by the additive modulation of conductor $p^n$ in either identical CM coordinate. Combining these calculations, the $U$ normalization, and the full two-variable Fourier transform gives
$$
 B_{a,i}(\chi)=
  \frac{G_1(\theta^a)}{p^2}\,\alpha^{2-2n}
       \sum_{A,B\in(\mathbf Z/p^n)^\times}
         \theta^i(A)\theta^k(B)\chi(A/B)\,
                             S([A]P_n,[B]P_n),\qquad n=2m.           \tag{9}
$$
The coefficient follows from $\alpha^{-n}\beta^{n-2}p^{-n}=p^{-2}\alpha^{2-2n}$. Right multiplication by an integral unit changing the additive convention changes the torsion generators simultaneously. Formula (9) uses the explicit convention $e^{2\pi i/p^n}$ in both coordinates. The evaluation at a torsion fiber is integral in the good cubical model, even in residue characteristic $p$: the $p^{2n}$-th power of the fiber identification is rigidified by $[p^n]^*\mathcal L\simeq\mathcal L^{p^{2n}}$. This bounds the denominator in (9) by two study digits at every even depth in the common normalization. The leading tame Gauss sum has positive fractional valuation. Its exact valuation depends on the chosen embedding and is not treated as a study unit.

This gives a complete low-order question on the actual original surface with no auxiliary division prime: a nonzero quadratic coefficient on the paired branches $(a,i,k)=(1,0,2)$ forces finiteness of the usual primary group at that study prime. The nonzero rational point was used on the curve with coefficient $225p^2$. The angular tests in (9) still sum over all ordered unit pairs, and neither the common surface nor its uniform two-digit cost proves that its indicated quadratic coefficient is nonzero for infinitely many of the prime values.
