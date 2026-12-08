# The supersingular finite coordinate of the original Robert derivative and its two ramified Artin--Schreier functions

Let $K=\mathbf Q(i)$, $E=E_d$, $d=137,219$, and let $p>3$ be a sufficiently large inert study prime. Put $L=K_p,\ O=\mathcal O_L,\ k=\mathbf F_{p^2}$, and write $\varphi$ for the nontrivial automorphism of $L/\mathbf Q_p$. At a good original auxiliary prime $s\equiv-1\bmod1244$, use the complete native $E[s]$ marking and the cellwise integer lifts $j_s$ of the true angle. Use the native signed function $g=g_{d,F}$ at the common old conductor, normalized by $g(O_E)=1$. The one-auxiliary integral function and its ordinary differential in the indicated Lubin--Tate coordinate are
$$
 G_s(Z)=\prod_{x\ne0}g(Z+P_x)^{j_s(x)},\qquad
 \frac{d\log G_s(T)}{dT}=\sum_{n\ge1}b_nT^{n-1}.
$$
Take the tangent-one coordinate in which $[-p](T)=-pT+T^{p^2}$; it exists by the strict isomorphism of absolute Lubin--Tate formal groups. Write $\pi=T(\eta)$ for the chosen primitive $p$-torsion generator, $e=p^2-1$; thus $\pi^e=p$. The order-$e$ units act by Teichmüller multiplication in this coordinate, since those linear operations commute with the displayed endomorphism. The coefficients of $G_s(T)$ are in $O$: the good-reduction disks avoid the fixed old divisor and the $p^2$-Frobenius is $[-p]$ on the moving torsion, a rational scalar fixing each angle cell. The substitution $x\mapsto -x$ pairs the factors at the origin, so $G_s(0)=1$.

In fact $b_1=0$ as an algebraic tangent value before any congruence. In R57.12 (5) augment a second auxiliary angle $\ell\ne s$. The left-hand element vanishes identically at every $s$-character: its nontrivial characters have odd central sign and its trivial character contains the original zero $L(E_d,1)$. Put $H=(d\log g)/\omega_d$. On the right one has
$$
 \sum_{y\ne0}H(P_x+Q_y)=-\ell H([-\ell]P_x)-H(P_x)
$$
by differentiating the true $[-\ell]$ product of $g$. The rational scalar $-\ell$ permutes each full $s$-cell, giving $-(\ell+1)$ times the sum of $H(P_x)$ on that cell. This nonzero integer can be canceled in characteristic zero. Every cell sum vanishes individually, proving $b_1=0$ for any choice of the integer lifts.

## Three coefficients of the true series

At $p\mid(s+1)$ take the original depth-one descended Robert class $Z_s$ in R57.78 with $b(w\eta)=\operatorname{Tr}_{k/\mathbf F_p}(w)$. Its localization is a usual Kummer class. Choose a formal point $P_Z\in\widehat E(pO)$ representing it modulo $p$; the reduction group has order $(p+1)^2$. In the true Weil convention fix $\zeta_p$ and let
$$
 e_p(\eta,[v]\eta)=\zeta_p^{\operatorname{Tr}_{k/\mathbf F_p}(\lambda_\eta v)},
 \qquad \gamma=\overline{(\zeta_p-1)/\pi^{p+1}}\in k^\times .
$$
Define the following integral residue:
$$
 \mathcal L_s=\frac1p\left\{\frac{b_p}p+
 \frac{p\,b_{p^2+p-1}}{p^2+p-1}
 -(1-p)\varphi\left(\frac{b_{p^2}}p\right)\right\}\pmod p.
$$
Then, orienting the polarized identification of (2) in R57.78 by $v\mapsto e_p(v,\cdot)$, the precise coordinate is
$$
 e\,\mathcal L_s=-\lambda_\eta\gamma^p\,
               \overline{\log_d(P_Z)/p}\quad\text{in }k.               \tag{1}
$$
It measures the genuine finite component even though the dual exponential is identically zero.

To prove the formula, in $L_1=L(\pi)$ take $\Delta=\operatorname{Gal}(L_1/L)=k^\times$, acting by $\delta\pi=\tilde\delta\pi$. Write
$$
 \mathcal E=e^{-1}\sum_{\delta\in\Delta}
         \operatorname{Tr}_{L/\mathbf Q_p}(\tilde\delta^{-1})\,\delta
       \in\mathbf Z_p[\Delta].
$$
It is the integral projection onto the residual pair of characters with exponents $1,p$, by tame character orthogonality on extension to $O$. For $U=\mathcal E G_s(\pi)$ we write the unit group multiplicatively and the projection exponentially. The full angular ring-class $p$-quotient at $s$ splits at $(p)$, since that ideal has a rational generator in this projective quotient. Individual prime-to-$p$ torsion marks may require a nontrivial unramified extension; no assertion of complete splitting of the full $E[s]$ division field is used. Consequently the auxiliary Hilbert-90 denominator is a $p$-th power in $L_1$ at this place and (2) of R57.78 evaluated at $\eta$ gives exactly $U^e$ in $L_1^\times/L_1^{\times p}$. This is an equality of Kummer classes, not a coefficient in an arbitrary projection lattice.

Write $\mathcal U_i=1+\pi^i\mathcal O_{L_1}$. The quotient $\mathcal U_i/\mathcal U_{i+1}$ is $k$ with tame character exponent $i$. Hence $\mathcal E$ kills it unless $i\equiv1,p\bmod e$, in which case it acts identically. The initial vanishing $G_s'(0)=0$ implies $U\in\mathcal U_p$. Cancel its first coefficient by $(\mathcal E(1+c\pi))^p$, where $c$ is the Teichmüller root of the coefficient's $p$-th root in $k$, taking zero if needed. All intermediate projected graded groups up to index $e+1=p^2$ vanish. Cancel its next coefficient by $(\mathcal E(1+d\pi^p))^p$, with $d$ chosen in the same way. Write $U'$ for the remaining unit. It belongs to $\mathcal U_{e+p}$, and write $U'\equiv1+h\pi^{e+p}\bmod\pi^{e+p+1}$. Its $p$-class has precisely this last projected coefficient. Indeed every unit in $\mathcal U_{p(p+1)+1}$ is a $p$-th power by the log-exponential isomorphism; its $p$-th root is in $\mathcal U_{p+2}$. At the one intervening index $e+p+1=p(p+1)$ the $\mathcal E$-projection vanishes, because this index is congruent to $p+1$ modulo $e$. In addition a $p$-th power cannot have leading index $e+p$: below level $p+1$ the leading index under $p$ is multiplied by $p$; above it one adds $e$; and at $p+1$ the image index is at least $p(p+1)$. This verifies the claim without using a perfect pairing on an assumed component.

Here is the exact extraction of $h$. Orthogonality gives $\log U=A\pi+B\pi^p$ where
$$
 A=\sum_{j\ge0}\frac{p^j b_{je+1}}{je+1},\qquad
 B=\sum_{j\ge0}\frac{p^j b_{je+p}}{je+p}.
$$
The potentially exceptional denominators at $p,p^2$ introduce no nonintegrality: the integral factorization $G_s(T)=\prod_{n\ge1}(1-c_nT^n)^{-1}$ gives $b_n=\sum_{j\mid n}j c_j^{n/j}$ and $c_1=0$. In particular $p\mid b_p,b_{p^2}$. Modulo $p^2$,
$$
       A=b_{p^2}/p,\qquad B=b_p/p+p\,b_{e+p}/(e+p).
$$
For $2\le j<p$ the omitted indices are prime to $p$; for $j\ge p$ one has $je+p<p^{j-1}$ when $p\ge5$, hence $v_p(je+1),v_p(je+p)\le j-2$. This also proves convergence.

For the first correction, $p\log\mathcal E(1+c\pi)$ has coordinates $((1+p)c,\varphi c)\bmod p^2$. In the series for $\log(1+c\pi)$ all indices in either character are odd; the exceptional first-coordinate terms are $c\pi,c^{p^2}\pi^{p^2}/p^2$, and the second-coordinate term is $c^p\pi^p/p$. Use $c^{p^2}=c$. The second correction $p\log\mathcal E(1+d\pi^p)$ has coordinates $(p\varphi d,pd)\bmod p^2$; here the least relevant logarithm indices are $p$ and $1$, respectively, since multiplication by $p$ permutes the two character exponents. Both coordinate pairs are killed modulo $p^2$ by $(A,B)\mapsto B-(1-p)\varphi A$. On $U'$, the logarithm preserves the leading coefficient because $e+p>e/(p-1)$. Terms at deeper projected indices contribute only a multiple of $p^2$ in both coordinates: the next index of first type is $2e+1$ and of second type $2e+p$. It follows that $B-(1-p)\varphi A\equiv ph\bmod p^2$. This proves both integrality of the displayed expression and $\mathcal L_s=h$.

Finally R57.70 gives the literal finite unit for the chosen Weil character as $[1+C(\zeta_p-1)^p/\pi]$, $\bar C=-\lambda_\eta\overline{\log_d(P_Z)/p}$. Its coefficient at $e+p=p(p+1)-1$ is $\bar C\gamma^p$, while the coefficient for $U^e$ is $e h$. Equality in the Kummer group implies equality of the two coefficients by the preceding $p$-power filtration argument. This proves (1).

## One auxiliary prime at arbitrary depth

Let $a\ge1$, $m=p^a$, retain the old inert ray, and let $t,r,e_{si},\lambda_i,l_s$ have the notation of R57.79. At every such original prime (including all the imprimitive Mordell--Weil rows) that result determines the order of the actual local point:
$$
  \#\langle\operatorname{loc}_p Z_s\rangle
     =p^{\,a-\min\{a,2r+t+2v_a(l_s)\}}.                               \tag{2}
$$
Here $t=+\infty$ when the usual primary group is infinite. Indeed (2) of R57.79 puts the global class in the actual cyclic Kummer submodule generated by $p^{r+t}l_s(e_{s2}P_1-e_{s1}P_2)$; applying the integral logarithm divided by $p$ at the study place proves the formula. In particular, at $a=1$ the three coefficients in (1) give a nonzero element of $k$ exactly when $t=r=0$ and $l_s\ne0\bmod p$. Both implications concern the actual local class; no finiteness assumption precedes the calculation.

At all depths there is a literal pairing for the local point in (2). Over $L_a=L(E[m])$ use $b(w\eta_a)=\operatorname{Tr}_{O/\mathbf Z_p}(w)\bmod m$ and put
$$
 U_{a,v}=\prod_{\delta\in (O/m)^\times}
    G_s([\delta]\eta_a)^{\,b(\delta^{-1}v)},\qquad v\in E[m],
$$
as a class modulo $m$-th powers. As at the bottom, the splitting of the tame ring class at the inert study prime identifies this with the Weil unit $w_v(P_Z)$ of the genuine finite local class, using restriction and the complete twisted norm rather than an idempotent at the wild depth. On the native $E$ pull back the fixed rank-zero $E_1:y^2=x^3-x$ positive Robert function under either local quadratic-twist isomorphism; denote this function by $g_{\mathrm{ref}}$. Its old divisor is stable under $[-p]$, and reflection normalizes its full norm relation at the origin. Its logarithmic derivative $H_{\rm ref}(O_E)$ in the native differential is a unit for every sufficiently large inert $p$: the untwisted value is a fixed nonzero period-normalized $L(E_1,1)$ times fixed nonzero old factors, by (4) of R57.12 with $C=1$, and the local change of Néron differential is a unit. The explicit reciprocity of R57.73 therefore gives
$$
 (U_{a,v},g_{\rm ref}(\eta_a))_m =
 e_m\!\left(v,[(-1)^a(p+1)(\log_d(P_Z)/p)H_{\rm ref}(O_E)]\eta_a\right).
$$
Varying $v$ reads the exact order (2). If the first local point were zero, the presence of the unit reference would give the trivial symbol for every $v$. No cross-prime nonvanishing of the local point is implicit in this calculation.

## A pointwise integral function and the actual supersingular star

Write $Q=p^2,\ N_0=Q+p-1$. Let $\Phi$ be arithmetic Witt Frobenius on the unramified coefficient ring, raising residues to their $p$-th powers. For a geometric point $x$ of the special fiber outside the old divisor use its unique prime-to-$p$ torsion lift $x^\#$. In fact every special geometric point is of prime-to-$p$ order. At this point put
$$
 d_T\log\!\left(g(x^\#+T)/g(x^\#)\right)=
             \sum_{j\ge1}b_j(x)T^{j-1}\,dT.
$$
The addition is the elliptic addition with the original formal parameter. The following expression is integral separately in each of its three terms:
$$
 J_{p,d}(x)=\frac{b_p(x)-\Phi^{-1}b_Q(x)}{p^2}
       +\frac{\Phi^{-1}b_Q(x)-\Phi b_1(x)}p
       +\frac{b_{N_0}(x)}{N_0}\pmod p .                              \tag{4}
$$
Indeed the first three $p$-typical ghost components of the integral big-Witt factorization are $b_1=c_1,\ b_p=c_1^p+p c_p,\ b_Q=c_1^Q+p c_p^p+p^2 c_Q$. Since $\Phi(c)\equiv c^p\bmod p$, they give $b_Q\equiv\Phi b_p\bmod p^2$ and $\Phi^{-1}b_Q\equiv\Phi b_1\bmod p$. For the original single-star weight put
$$
 J_{s,p,d}(Z)=\sum_{x\ne0} j_s(x)\,J_{p,d}(Z+\bar P_x).
$$
Here $\bar P_x$ are the reductions of the actual original $s$-division marks. The square of arithmetic Frobenius permutes them by $[-p]$ with $j_s$ fixed, so the sum is defined over $k$. Upon setting $Z=O_E$, the term with $\Phi b_1$ vanishes by the literal characteristic-zero identity above. The other weighted coefficients lie in $O$, where $\Phi^{-1}=\varphi$. Additivity of the logarithmic differential now gives
$$
                         J_{s,p,d}(O_E)=\mathcal L_s                  \tag{5}
$$
with the normalization of (1).

These pointwise values come from $k(E)^{\mathrm{perf}}$. Here are details giving the rational function and its regularity. On a perfect characteristic-$p$ field containing $k$, lift a given residue point provisionally to the Witt ring by smoothness. Apply $[-p]^j$ to any lift of its inverse $Q^j$-Frobenius pullback. The result modulo $p^{j+1}$ is independent of the provisional lift: $[-p]$ carries the $p^i$ formal kernel to the $p^{i+1}$ kernel for $i\ge1$, while on the special fiber $[-p]$ is $Q$-Frobenius. These compatible reductions define the unique lift satisfying $\Phi^2 P^\#=[-p]P^\#$. Over an algebraic finite field they coincide with the prime-to-$p$ torsion lifts by this same relation. Work at the geometric generic point or at the perfection of the smooth local ring on an étale coordinate neighborhood. Smooth lifting at each finite level gives the construction there as well. Consequently the coefficient reductions in (4) belong to the perfect function field and are regular off the zeros and poles of the given signed $g$. Calculations of quotients by $p$ or $p^2$ use the compatible lifts through length three.

The geometric meaning of (5) retains the entire original spherical star. For every $\mathbf F_s$-line $C$ in $E[s]$, let $\phi_C:E\to E_C=E/C$ be the actual quotient isogeny. Push the original old signed divisor to $E_C$ and normalize its function $g_C(O)=1$. The elliptic norm identity gives
$$
      \prod_{x\in C\setminus\{0\}}g(T+x)=g_C(\phi_C T)/g(T).
$$
The divisors agree after including $x=0$, and the value of the other factors at zero is one by inverse pairs. The angle is constant on each such line. Thus in (5) its term is $j_s(C)\big(J(g_C\circ\phi_C,O)-J(g,O)\big)$, where $J(f,O)$ means (4) on the normalized one-variable series $f$ at the origin. The constant contribution is zero modulo $p$, since each exponent occurs on $(s+1)/p$ lines and the sum of the residues is zero. This is the framed supersingular isogeny graph with the old signed divisor carried along its edges.

Its change of formal frame can be computed on the function itself. The Lubin--Tate logarithm starts $T+cT^Q$ with $c=-1/(p(1-p^{Q-1}))$, by commuting with $[-p]$; the next possible index is $2Q-1>N_0$. For $w\in O^\times$ the coordinate change has $[w]T=wT+c_wT^Q+O(T^{2Q-1})$, $c_w=c(w-w^Q)$. On the four needed coefficients of any series the substitution gives
$$
 (w b_1,\ w^p b_p,\ w^Q b_Q+Q c_w b_1,\
          w^{N_0}b_{N_0}+N_0 w^{p-1}c_w b_p).
$$
A Teichmüller $w$ therefore multiplies (4) by $\bar w^p$. For $w=1+pv$ the change in (4) is
$\Phi^{-1}(\bar v\bar b_1)-\Phi(\bar v\bar b_1)$. This vanishes on the actual normalized line data, whose coefficients lie in $O$ because $C$ is stable under the rational Frobenius square. Consequently the native evaluation has residue weight $w\mapsto\bar w^p$ on the unramified CM stabilizer.

More explicitly one can take as vertices the supersingular elliptic curve with its transported prime-to-$p$ marking, its canonical unramified CM deformation over $O/p^3$, and the transported source formal coordinate truncated after $T^{N_0}$. These data have finite fibers and determine (4). The usual quaternionic special-fiber framing has the safe open stabilizer $1+p^4 R_D$, where $R_D$ is the height-two maximal endomorphism order. Indeed by Gross, Proposition 3.3, $p^2 b$ for $b\in R_D$ lifts to the canonical deformation modulo $p^3$. Its reduction as an endomorphism has initial degree at least $Q^2>N_0$ unless it is zero, since $[p^2]$ on the special height-two group has that degree. Its truncated coefficients are therefore multiples of $p$. Composing with $[p^2]$ kills this truncation modulo $p^3$, by two applications of $[-p](U)=-pU+U^Q$. The identity plus this lift of $p^4b$ preserves the entire data. Applying the construction to the actual star suffices; no unframed Hecke eigenspace or auxiliary Eisenstein projection enters (5). [Gross, *On canonical and quasi-canonical liftings*, §3](https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf).

## The two polar coefficients after Artin--Schreier reduction

At every old mark $A$ with signed order $h_A=\operatorname{ord}_A g=\pm1$, the Artin--Schreier class of (4) has an explicit nonzero polar coefficient at $N_0=Q+p-1$ and exact largest reduced pole
$$
                            B=Q(p+1)-1 .                              \tag{6}
$$
Use the special parameter $z=T(P-A)$. In the perfect local field take the Teichmüller lift $X=[z]$ and use $W(\bar k)$-Laurent series in fractional $p$-power roots of $X$. Modulo $p^3$ only bounded denominators of the exponents occur. Mapping the Laurent series ring at each such fixed denominator into the truncated Witt ring respects coefficient divisibility by $p$ and $p^2$, by its injective reduction and successive division. Infinite positive-power tails converge in the Laurent-variable topology, also on each of the finitely many Witt coordinates. More precisely, put $\widehat C=\widehat{\bigcup_u\bar k((z^{1/p^u}))}$, with its valuation topology, and give $W_3(\widehat C)$ the product topology on its three Witt coordinates. For each fixed $u$, coefficientwise convergent Laurent series over $W(\bar k)/p^3$ map to this ring by $X^{1/p^u}\mapsto[z^{1/p^u}]$. The reduction is injective, and $\operatorname{ann}(p^i)=p^{3-i}$ in both length-three rings, so successive reduction and division show that membership in $p^i$ is preserved and reflected. This justifies the divisions of Laurent coefficients below. Frobenius acts on all Witt coefficients and sends $X^a$ to $X^{pa}$; for $\Phi^{-1}$ enlarge $u$ once. Only finitely many such denominators occur at this precision. The preceding generic construction already places the resulting function in the perfect function field, independently of this completion. The actual local parameter $\tau$ of the canonical lift of the variable displacement has
$$
                   \tau=X-pX^{1/Q}+p^2 X^{1/Q^2}\pmod {p^3}.
$$
This is $[-p]^2([z^{1/Q^2}])$ in the formal group. Expanding $(-pu+u^Q)^Q$ leaves $u^{Q^2}$ modulo $p^3$. Subtracting the fixed old lift is compatible with the Frobenius relation and its formal coordinate is defined over $O$.

Write $b_j(t)$ for the corresponding old Laurent functions with displacement parameter $t$. Their poles have order at most $j$ and the coefficient on $t^{-j}$ is $h_A(-1)^{j-1}$. In fact $d\log g(A+t)=h_A\,dt/t+$ an integral regular differential. Substitute the formal group law $F(t,T)=t+(1+O(t))T+\cdots$ and differentiate in $T$, giving that leading coefficient with no factorial denominator. The ghost identities preceding (5) hold in the integral Laurent series ring itself. They show, at the precisions needed,
$$
\begin{split}
 b_Q(\tau)&=b_Q(X)\pmod {p^3},\\
 b_p(\tau)&=b_p(X)-p X^{1/Q}b_p'(X)\pmod {p^3},\\
 b_1(\tau)&=b_1(X)-p X^{1/Q}b_1'(X)\pmod {p^2}.
\end{split}
$$
For example $b_p'$ and $b_p''$ are multiples of $p$, and the substitution into a $Q$-th power changes it by a multiple of $p^3$. Thus (4) is the expression formed with $X$ in place of $\tau$, plus
$$
          -z^{1/Q}\overline{b_p'(X)/p}
                      +\Phi\!\left(z^{1/Q}\overline{b_1'(X)}\right).
$$
In the expression formed with $X$, Frobenius sends $X$ to $X^p$. Its $b_p,b_Q,b_1$ terms after Artin--Schreier reduction have pole orders at most $Q$: before reduction their exponents are integers at most $p$, integers divided by $p$ with numerators at most $Q$, or $p$ times integers at most one. The remaining $b_{N_0}/N_0$ gives the coefficient $h_A/N_0$ at the prime-to-$p$ pole order $N_0$. The two displayed fractional-power terms give positive reduced pole orders of the form $Qj-1$, which cannot equal $N_0$. Their largest one is $Q(p+1)-1$, arising only from $b_p'(X)/p$ with first term $-h_A X^{-p-1}$. Its coefficient before raising to the $Q$-th power is $h_A$. The other fractional term has reduced pole order at most $2Q-1$.

Here reduction means the relation $b z^{-e}\sim b^p z^{-pe}$ modulo $f^p-f$; each orbit of positive exponents contributes the sum of its terms transported to the unique prime-to-$p$ positive integer in that orbit. This applies to the perfect Laurent field because purely inseparable base extension does not change the Artin--Schreier classes. The two coefficients just isolated prove (6), also after multiplying by any fixed nonzero scalar. In particular the surviving $N_0$-term is present even in the average on the original four Gaussian units. At a positive old mark $A$, the marks $iA,-iA$ are outside the signed support and $-A$ has opposite order. The transformation $T\mapsto-T$ and oddness of $N_0$ therefore give the averaged coefficient $1/(2N_0)$ there. For an actual shifted star, its possible poles are the points $A-\bar P_x$. The old divisor and the moving torsion have relatively prime orders, so all such labels from the two respective sets are distinct. At any with $j_s(x)\ne0$ its exact reduced break is $B$.

## Simultaneous distribution on full primitive torsion markings

The two original functions can be used on the same special curve $E_1$, identifying $E_d$ with $E_1$ via $(x,y)\mapsto(x/d,y/(d\sqrt d))$ and a genuine $\sqrt d\in O^\times$. For the joint assertion first choose a single Lubin--Tate parameter on $E_1$ and pull it and the study marking back by both isomorphisms. This multiplies the native Néron logarithm by the corresponding fixed unit and leaves the orders and zero conditions in (1), (2), and the full-depth pairing unchanged. It also identifies the parameter used for comparing the polar coefficients. On the old full level the two signed divisor vectors are linearly independent modulo $p$. To see this use the actual primitive-torsion labels modulo $(1+i)^3\cdot137\cdot219$. A unit in this ring supported at $73$ can be chosen to reverse the $219$ quadratic-twist sign and preserve the $137$ sign: $73$ splits in the Gaussian field and the character there is the quadratic character of the rational norm in the $219$ twist, so choose a nonsquare on one split component and $1$ on the other. This permutes one old signed divisor to its negative and preserves the other, irrespective of a fixed initial torsion rotation. Both divisors have nonzero entries. If the original $s$-labels are rotated upon comparison, choose a nonzero $s$-mark on which both logarithmic exponents are nonzero. Their projective quotient has order $p$, and at most two residue cells are excluded. Thus every nontrivial $k$-linear combination of the two shifted-star functions has a pole with nonzero coefficient at the break (6). The degree of its Artin conductor, summed over geometric points of $E_1$, is at most $C s^2(B+1)$ for a constant $C$ depending only on the fixed old supports.

For $j\ge1$, write $n_j=|(-p)^j-1|$ and $k_j=\mathbf F_{Q^j}$. The actual CM special elliptic group is $E_1(k_j)=E_1[n_j]$, a free module of rank one over $\mathbf Z[i]/(n_j)$, and all these markings lift uniquely to the same prime-to-$p$ torsion. Among its Gaussian module generators, omit the poles and count those with specified trace values
$$
  \operatorname{Tr}_{k_j/k} J_{s,p,137}(x)=u,\qquad
  \operatorname{Tr}_{k_j/k} J_{s,p,219}(x)=v,\qquad (u,v)\in k^2 .
$$
Uniformly in the values and these primes, their number is
$$
 \frac{n_j^2}{Q^2}\prod_{\mathfrak r\mid(n_j)}
      (1-(\mathrm N\mathfrak r)^{-1})
     +O\!\left(2^{\omega_K(n_j)} C s^2 (B+1)Q^{j/2}\right).            \tag{7}
$$
Here $\omega_K(n_j)$ counts distinct prime ideal factors. For the count use additive character orthogonality on $k^2$. Every nontrivial character is given by the absolute trace of a nonzero $k$-linear combination, and its geometric Artin--Schreier character has nonzero ramification by (6). A function on the perfection can first be raised to a common $Q$-power to make it rational; this does not change its $k_j/k$ traces or its geometric reduced conductor. The Weil bound on an elliptic curve is the conductor degree times $Q^{j/2}$ for these nontrivial characters. It follows for example from the degree of the corresponding character $L$-function and the Riemann hypothesis for curves. [Kohel--Shparlinski, Theorem 1 and proof](https://www.i2m.univ-amu.fr/perso/david.kohel/pub/character.pdf#page=4). Restriction to Gaussian generators uses ideal Möbius inversion. For $(\beta)\mid(n_j)$ the subgroup of multiples of $\beta$ is the image of $[\beta]$ on this same finite elliptic group, with fibers of size $\mathrm N(\beta)$. The isogeny is étale, so it retains a nonzero break and multiplies the conductor bound by $\mathrm N(\beta)$; the pullback sum is divided by exactly that fiber size. The omitted pole errors satisfy the same bound. Summing over squarefree ideals proves (7).

In particular, for any fixed $D>0$, all $s\le p^D$ in the original ray, and any fixed integer $j>2D+7$, every trace pair occurs for all sufficiently large inert study primes admitting such a packet. Both the solution and the ordinary group of points above use the same complete division level $n_j$. The divisor-count factors in (7) are $n_j^{o(1)}$, and $B+1=O(Q^{3/2})$, giving the claimed strict power saving. For a single curve the main denominator is $Q$, with the same error, so $j>2D+5$ suffices.

Equations (1) and (5) specify the unmoved reading exactly. Distribution (7) is an unconditional result for the moving division mark. The ground class of R57.79 singles out $x=O_E$, and neither this count nor the nonzero Artin--Schreier conductor selects that point.

## Registered inputs

The original Cartan and one-support class are those of [R57.78](R57-seventy-eighth-supplement-the-cartan-coefficient-of-the-one-prime-robert-derivative-and-the-supersingular-half-length.md), commit `7824f5a26128c5109319113980da3d52b8819ffc`. The exact global line and all-pair order used above are [R57.79](R57-seventy-ninth-supplement-the-global-one-prime-robert-line-and-the-two-prime-determinant-at-every-supersingular-depth.md), commit `e0b9e5dd22aa4fc33b316f375836831d23258aae`. No translated-center existence result is used to assert nonvanishing at the original center.
