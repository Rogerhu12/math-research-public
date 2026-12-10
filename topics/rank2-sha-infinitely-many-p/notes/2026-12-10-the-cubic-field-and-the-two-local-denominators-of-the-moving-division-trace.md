# Descent and both local denominators of the moving cubic division trace

Let $E:y^2=x^3+225$ with its marked CM field $K=\mathbf Q(\sqrt{-3})$ and arithmetic Hecke character $\varphi$. Retain the ordinary prime $p$, its marked unit root $\alpha$ and $\beta=p/\alpha$, the split auxiliary prime $l=x^3+30y^3$ with $l$ a cube at $p$, and all the finite old theta data of [the one-direction trace](2026-12-10-a-uniform-ordinary-tail-and-one-cubic-division-trace-for-the-positive-rank-companion.md). The character of the reference is obtained from the arithmetic Kummer character $\nu$ of $l$. Its two local components at $l$ are $\theta,\theta^{-1}$. Use the selected split polarization and its actual dual CM torsion direction, denoted by $\mathfrak d$; write $\mathfrak d^c$ for the other prime of $K$ over $l$. The labeling of the toric inducer remains the labeling used in the one-direction trace. The following calculation over a number field keeps the Gauss factor in that trace.

Fix an even $n\ge4$. In shells $j=n,n-2$ choose rational integers $b_q$ congruent to the actual $\log_p(t_q)^2$ modulo $p^{n+1}$, with the unit-slope selection and column rule of that trace. The same $b_q$ are used at all auxiliary levels. The arithmetic ordinary roots lie in $K$. Take a fixed number field $F$ containing $K$, the CM models, the fixed old sections and the finite rigidifications, and a fixed finite exceptional set of rational primes $S$ for their integral models. We exclude $l$ in $S$ or ramified in $F$. For $h=r+1$ let $R_h$ be the chosen primitive $\mathfrak d^h$-division point in the original CM direction. The compact source integral and its fixed volume are as in the one-direction trace. In its common algebraic normalization, put
$$
 \begin{split}
 H_j(P)&=\sum_{q} b_q\,\operatorname{ev}(s_q,k_qP),
 \qquad k_q=(q/p^{j/2})^{-1},\\
 H(P)&=H_n(P)-\beta^2 H_{n-2}(P),\\
 X_r&=\frac{\tau(\theta^{-2})}{l^{r+1}}
       \sum_{B\in(\mathbf Z/l^{r+1})^\times}
                          \theta^2(-B)H([B]R_h).
 \end{split}                                                        \tag{1}
$$
Here $s_q$ is the actual finite old letter on the abelian surface and $\operatorname{ev}$ uses the canonical symmetric Heisenberg lift on the isotropic CM direction. The display defines evaluations at torsion points, so it requires no identification of line bundles of different degrees in the two shells. Each $k_q$ acts on the indicated primary subgroup; rational denominators from the study place are invertible there. If the usual primary group $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, the one-direction congruence gives
$$
                              v_p(X_r)\ge n+1.                       \tag{2}
$$
The use of integer weights in (1) preserves this congruence; the Gauss, Fourier and torsion factors are all integral at this $p$. In what follows the assertions on algebraic fields and on denominators are unconditional.

## The Galois action after retaining the Gauss sum

Let $\rho_{\mathfrak d},\rho_{\mathfrak d^c}$ denote the two $l$-adic Galois characters on the marked elliptic CM Tate module. Their product is the cyclotomic character $\kappa_l$, by the Weil pairing. This applies equally to the CM curve giving the old coordinate after choosing a fixed isogeny over $F$ and excluding its degree. Define the order-dividing-three character of $G_F$ by
$$
                   \chi_l(\sigma)=\theta^2(\rho_{\mathfrak d^c}(\sigma)\bmod l).
$$
For every $r$, $\sigma X_r=\chi_l(\sigma)X_r$. In particular $X_r$ belongs to the same at most cubic extension $F(\chi_l)$ for all $r$, $X_r^3\in F$, and any ratio of two nonzero such $X_r$ lies in $F$.

Indeed the symmetric splitting on the marked odd isotropic subgroup is canonical. Its Galois conjugate is again the symmetric splitting, so $\sigma\operatorname{ev}(s_q,k_qP)=\operatorname{ev}(s_q,k_q\sigma P)$ for $\sigma\in G_F$. Equivalently carry out the evaluation on $[l^h]^*\mathcal L$ using a lift to the isotropic $l^{2h}$ group and descend through the kernel; the resulting scalar is independent of the lift. Thus $H([B]R_h)$ goes to $H([B\rho_{\mathfrak d}(\sigma)]R_h)$. Reindexing gives the multiplier $\theta^{-2}(\rho_{\mathfrak d}(\sigma))$. On the other hand $\sigma$ fixes $\mu_3$ and sends $\zeta_l$ to $\zeta_l^{\kappa_l(\sigma)}$. In $\tau(\theta^{-2})=\sum_v\theta(v)^{-2}\zeta_l^v$ this gives $\theta^2(\kappa_l(\sigma))$. The product is the asserted character at the *opposite* CM direction.

## Integral at the connected direction at every depth

We use valuations with $v(l)=1$. For each $w\mid l$ in $F$, write $a_w\in\{(l-1)/3,2(l-1)/3\}$ for the exponent such that $\theta^{-2}(v)$ reduces to $v^{a_w}$ at $w$ on $\mathbf F_l^\times$. Then
$$
 v_w(\tau(\theta^{-2})/l)=-\frac{a_w}{l-1}.                         \tag{3}
$$
Expand the Gauss sum in powers of $\zeta_l-1$ using $\zeta_l^v=(1+(\zeta_l-1))^v$ for $1\le v\le l-1$. For $i<l-1-a_w$ the sum of $v^{a_w}\binom vi$ vanishes in the residue field. At $i=l-1-a_w$ it is $-1/i!$. The lower coefficients belong to $l$ times the unramified integers and do not affect this first nonzero term. This gives (3).

Each individual scalar in $H([B]R_h)$ is integral at every good place, including the places over $l$. For a symmetric rigidified line the integral isomorphism $[l^h]^*\mathcal L\simeq\mathcal L^{l^{2h}}$ identifies that power of the torsion fiber with the rigidified fiber at zero. Its value on an integral section is integral. The symmetric scalar has that integral power up to a root of unity, which preserves the valuation. This argument uses the good model of the line and the cubical metric, including at a connected torsion point.

At $w\mid\mathfrak d$ one gains $r$ entire digits even before (3). The opposite CM Tate character at $w$ is unramified. Make a finite unramified extension $F'_w$ killing it modulo $l^h$, so the connected character agrees with $\kappa_l$ modulo $l^h$. The field of $R_h$ is now $F'_w(\zeta_{l^h})$; the inertia image is the full unit group since $F_w/\mathbf Q_l$ was unramified and $\kappa_l$ has full unit image there. For each nonzero $B_0\bmod l$ the sum of $H([B]R_h)$ over $B\equiv B_0\bmod l$ is a relative field trace onto $F'_w(\zeta_l)$. The relative integers are free on the powers of $\zeta_{l^h}$ of degrees $0,\ldots,l^r-1$ over that base. This follows from the integral cyclotomic power basis over the unramified ring and the relation $\zeta_{l^h}^{l^r}=\zeta_l$. The trace is zero on all those powers except the constant, where it is $l^r$. Consequently each such cluster sum is divisible by $l^r$. Its angular coefficient $\theta^2(-B_0)$ is constant on the cluster.

This cancels the entire depth denominator in (1) at $w\mid\mathfrak d$. The remaining bound from (3) is strictly greater than $-1$. Since $F(\chi_l)/F$ is unramified at $w$, the valuation of $X_r$ is an integer. We have proved, also allowing $X_r=0$,
$$
 \begin{array}{ll}
       v_w(X_r)\ge0                                      & (w\mid\mathfrak d),\\
       v_w(X_r)\ge-r-a_w/(l-1)                           & (w\mid\mathfrak d^c).
 \end{array}                                                            \tag{4}
$$
The second estimate uses the integral terms and (3) directly. Outside $S$ and $l$ the quantities (1) are integral. Here the old normalization is fixed, $(p,l)=1$, and $\beta$ is an algebraic integer. The information in (4) concerns valuations in the at most cubic field, including the case where a fractional denominator occurs.

In particular take a generator $b$ of $\mathfrak d^c$ and put $e=3a_w/(l-1)\in\{1,2\}$ for $w\mid\mathfrak d^c$. All these $w$ give the same $e$ since $\mu_3\subset K$. Then
$$
                    b^{3r+e}X_r^3\in\mathcal O_F[S^{-1}].             \tag{5}
$$
Under the original infinite-primary hypothesis the specified valuation at $p$ of this fixed-field number is at least $3(n+1)$. At $r=0$ the only possible new denominator of $X_0^3$ is at the opposite prime of $K$, with exponent at most $e$. No ramification degree of a growing division field enters this assertion.

## One fixed field after an explicit cubic scaling

The new prime can also be removed from the *field* and from the denominator at once. Enlarge $S$ by the primes over $3$ and all the fixed ramified primes of $F$. There is a finite extension $F_*/F$, independent of the auxiliary prime, the study prime and the shells, such that for any choice of a cube root of the generator $b$ above,
$$
                          Y_r=b^r(\sqrt[3]b)^e X_r
                                  \in\mathcal O_{F_*}[S^{-1}].       \tag{6}
$$
Moreover $v_p(Y_r)\ge n+1$ under the hypothesis in (2). This gives a single fixed coefficient field for the integral test even before cubing.

To prove this, let $\chi_b(\sigma)=\sigma(\sqrt[3]b)/\sqrt[3]b$. At a place $w\mid\mathfrak d^c$ the tower on that CM Tate direction is the connected one, so its reduction on inertia is $\kappa_l\bmod l$. In a maximal unramified extension of $F_w$, the elements $\sqrt[3]b$ and $(\zeta_l-1)^{(l-1)/3}$ differ by a unit fixed by tame inertia up to its action on the residue. More precisely their ratio is a unit, every inertia element acts trivially on its reduction, and $\mu_3$ injects into the residue field. Thus $\chi_b$ on inertia reduces to $\bar\kappa_l^{(l-1)/3}$. The character of $X_r$ reduces there to $\bar\kappa_l^{-a_w}$. As $e(l-1)/3=a_w$, the product $\chi_b^e\chi_l$ is unramified at $w$. At $w\mid\mathfrak d$ both characters are unramified; for $\chi_b$ this follows from its being a Kummer character of a unit in residue characteristic different from three. At every other prime outside $S$, the unramifiedness of the CM Tate module of the good elliptic curve and the same unit calculation apply. Therefore the order-dividing-three character $\chi_b^e\chi_l$ is unramified outside the fixed $S$.

There are finitely many elementary cubic characters of $G_F$ unramified outside $S$. Indeed $\mu_3\subset F$ and the Kummer classes have valuations divisible by three outside $S$; their quotient by $S$-units modulo cubes embeds into the three-torsion of the $S$-ideal class group. Both groups are finite. The compositum of their fields gives a valid $F_*$. This proves the field claim in (6). Its integrality and the asserted study divisibility follow from (4), since the scaling has valuation $r+e/3$ at the opposite prime and zero at the connected prime. Changing the cube root multiplies all the readings by the same element of $\mu_3$.

## The normalized sequence consists of right translates of one vector

There is a separate exact calculation of the cost as $r$ grows, using the homogeneous split-row map itself. Write $D_0(X,Y)=1_{\mathbf Z_l}(X)1_U(Y)\theta^{-2}(Y)$ and $d_r=\operatorname{diag}(1,l^{-r})$. Then $D_r(z)=D_0(zd_r)$ is precisely the local disk input at depth $r$. In the normalized Godement section with prefactor $\alpha_l(\det g)|\det g|^{1/2}$, right translation gives the exact equality
$$
            v_{D_r}=z_*^{\,r}\,R(d_r)v_{D_0},
              \qquad z_*=\frac{\alpha_l(l)}{\sqrt l}.                 \tag{7}
$$
Here $R(d_r)v(g)=v(gd_r)$, and the other inducing character is $\alpha_l^{-1}$. To check (7), substitute $(0,t)gd_r$ in the same integral defining $v_{D_0}(gd_r)$ and take its determinant factor outside. The ratio is $\alpha_l(\det d_r)^{-1}|\det d_r|^{-1/2}=\alpha_l(l)^r l^{-r/2}$.

For $u=l$, $\theta(l)=1$: under local reciprocity a norm from $\mathbf Q_l(\sqrt[3]l)$ acts trivially on this extension, and the norm of $\sqrt[3]l$ is $l$. Thus $z_*=\mu_1(l)/\sqrt l$ is the marked arithmetic CM Euler root divided by $l$ and lies in $K$. In the disk toric ratio (3) of the one-direction trace the unramified variable at the augmentation equals this same $z_*$. With numerator and denominator cleared as in that comparison, the ratio between depth $r$ and depth zero is $z_*^r$ at the augmentation. Both the mass and first moment of the native measure are zero for all companions considered, unconditionally. The product rule therefore gives a ratio $z_*^r$ for the quadratic moments as an equality allowing zeros. Applying the even-sphere approximation in the algebraic normalization gives
$$
                        X_r-z_*^r X_0\ \in\ p^{n+1}\mathcal O_{\mathbf C_p}.
                                                                         \tag{8}
$$
Both terms use the same fixed truncations $b_q$. The scalar $z_*$ is a study unit.

For fixed $l$ the numbers $z_*^{-r}X_r$, as $r$ runs, form a finite set for each fixed study shell pair and fixed integer weights. Indeed use (7) in the globally normalized tensor with the other local factors fixed. The contribution at each generator is a value of the *one* automorphic function with local vector $v_{D_0}$ at a right-translated argument. This is a weight-two definite quaternionic function with trivial central character, invariant by an open compact subgroup at finite level and trivial on the derived real compact group. Its values form a finite set by finiteness of the definite ideal class set at that fixed level. A finite sum with the prescribed weights still ranges over a finite set. The character descent above applies term by term to (1), and $z_*\in K$. This explains why unbounded depth at a single auxiliary prime does not on its own produce infinitely many independent quadratic readings.

The expressions (2), (5) and (6) give a fixed-field algebraic integer test with an explicit moving local cost, and (8) compares the genuine read across depths without dividing by a varying automorphic period. A violation of the indicated $p$ divisibility would prove finiteness of the original usual primary group at that $p$. No such violation for infinitely many study primes follows from the valuation bounds or the finiteness of the translated alphabet.
