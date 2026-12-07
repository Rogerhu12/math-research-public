# The two Cartan orientations at every bare cubic pole, for a varying original quadratic field

Let $E/\mathbf Q$ be non-CM and let $p>37$ be one of its actual exceptional nonsplit-normalizer primes. Write $K$ for its normalizer field, $\epsilon$ for its quadratic character, $J=j(E)$ and $M=\mathbf Q(\sqrt{-3})$. Suppose $J$ is not a rational cube and is a cube in $\mathbf Q_3$. Put $H=M(\sqrt[3]J)$, let $\theta$ be either of the two nontrivial characters of $\operatorname{Gal}(H/M)$, and use the two actual anticyclotomic idele characters
$$
 \chi_+=\theta,\qquad \chi_-=\theta(\epsilon\circ N_{M/\mathbf Q}).
$$
For either character $\chi$ let $F(\chi)$ be its exact ring-class conductor away from $3p$. Equivalently its exponent at $\ell\nmid3p$ is the smallest $a\ge0$ such that $\chi_\ell$ kills the units of $\mathbf Z_\ell+\ell^a\mathcal O_{M,\ell}$. Put $f=F(\chi_+)$, $f'=F(\chi_-)$, $F=\max(f,f')$, and $D=|\operatorname{disc}K|$.

**Theorem.** For each fixed $\delta>0$, for all sufficiently large $p$ uniformly in the original curve and $K$, one has the implications
$$
 F\le p^{3/4-\delta}\quad\Longrightarrow\quad J\in\mathbf Z
 \quad\Longrightarrow\quad D^{3/4}f\ge p^{1-o(1)}.                 \tag{1}
$$
The second implication holds independently of the condition on $F$. Consequently every original point in the stated bare cubic branch, with any denominator, satisfies $fD\ge p^{3/4-o(1)}$. In particular every fixed original Cartan field satisfies $f\ge p^{3/4-o(1)}$ on this rational branch. Formula (1) uses the same original $E,p,K$ throughout. It applies to both splitting types of $p$ in $M$. It imposes no sign or upper bound on $J$, its numerator, or its denominator. There is also the exact alternative $F>p^{3/4-\delta}$ or $J$ integral and $D^{3/4}f\ge p^{1-o(1)}$.

## The involution on the original point

Use the normalization of $X_{\rm ns}(p)\times_j\{t^3=j\}$, with the actual directed Cartan structure $x^\circ$ of $E$. Its involution $w$ switches the two directed structures; $u:t\mapsto\zeta_3t$ is defined over $M$. The point $P=(x^\circ,\sqrt[3]J)$ lies in $HK$. If $K\ne M$, then $H\cap K=\mathbf Q$, since $M$ is the only quadratic subfield of the $S_3$-extension $H$. The generator $b$ of $\operatorname{Gal}(HK/H)$ acts by $w$ on $P$. A generator $\sigma$ of $\operatorname{Gal}(H/M)$ lifted to fix $K$ acts by $u$ or $u^{-1}$. These actions commute. If $K=M$, the original directed structure is already defined over $M$ and there is no extra involution in the field. In that case $\epsilon\circ N_{M/\mathbf Q}=1$.

For a principal type $V_\alpha=\operatorname{Ind}_{\rm Bor}(\alpha,\alpha^{-1})$ at $p$, $\alpha^2\ne1$, take the invariant line of the **physical nonsplit Cartan**. Its normalizer involution acts by $\alpha(-1)$: in the norm model the outside element is field conjugation with determinant $-1$. The $3$-type is the standard representation through $\operatorname{PGL}_2(\mathbf F_3)\to S_3$. The two nontrivial $u$-lines are obtained by the three deck translates of the split-stabilizer line over $M$.

These are maps to the original modular abelian variety $A_g$, up to homomorphisms tensored with the coefficient field. For clarity the cyclic-isogeny maps from the complete marking curve are defined over $\mathbf Q$: for an ordered pair of transverse projective $n$-lines ($n=3p$), take $E/L_1\to E\to E/L_2$ of cyclic degree $n^2$. Apply the usual newform quotient on $X_0(n^2)$. Translating the two lines on the full arithmetic marking scheme and taking compact subgroup averages produces exactly the indicated pullbacks. These arithmetic maps include all Weil-pairing components, and the $w$- and $u$-eigenline decompositions can then be taken over $M$ with scalar coefficients. Let $D_c=j^*(\infty)$, and $Z=[(\deg D_c)P-D_c]$. Its $u$-nontrivial components after applying such a map correspond modulo torsion to $\theta,\theta^{-1}$ by the action of $\sigma$. For $K\ne M$, its image on the chosen $p$ line is $b$-invariant for even $\alpha$ and $b$-anti-invariant for odd $\alpha$. Quadratic descent identifies the latter with the $\theta^{\pm1}$ pieces of $A_g^{\,\epsilon}(H)$ over $\mathbf Q$ up to isogeny. No rank assertion on an unrestricted $S_3\times C_2$ extension is needed.

## The two actual toric periods

For the even types use the test character $\chi_+$, and for odd types use $\chi_-$. The two characters are trivial on rational ideles, including the real place. Their unit characters at $p$ are the same: the original $\epsilon$ is unramified at $p$. If $p$ splits in $M$ its value on a noncentral uniformizer may change; it stays in the full torus period. At $3$ the norm of any integral unit of the ramified $M_3$ is a square in $\mathbf Q_3^\times$: its residue is a square and $1+3\mathbf Z_3$ consists of squares. Thus $\chi_-$ is trivial on these units as is $\chi_+$. On $\sqrt{-3}$ its possible extra value is $\epsilon_3(3)$. In the two-dimensional representation of the quaternion division algebra at $3$ the uniformizer exchanges the two faithful $C_4$ characters, squares to a central element acting trivially, and has both eigenvalues $+1,-1$. Keep its actual eigenvalue in the ideal-class sum. At $\ell\nmid 3p$ the norm of a unit of $\mathbf Z_\ell+\ell^a\mathcal O_{M,\ell}$, for $a\ge1$, is a rational-unit square times an element of $1+\ell^a\mathbf Z_\ell$. Hence $F(\chi_-)\mid\operatorname{lcm}(f,D_{(3p)'})$. More precisely put $n_\ell=\operatorname{cond}(\epsilon_\ell\circ N|_{\mathcal O_{M,\ell}^\times/\mathbf Z_\ell^\times})$ in the ring-class convention above. Then $v_\ell(f')=\max(v_\ell(f),n_\ell)$, since the cubic and quadratic characters have coprime orders. This also gives $F\le fD$.

We recall explicitly how the one-column Plancherel count applies to $\chi_-$. Work in the same class-number-one definite algebra $B_{3,\infty}=M+Mj$, $j^2=-1$. Write $a=F(\chi)$; take the genuine vertex with multiplier order $\mathbf Z_\ell+\ell^{v_\ell a}\mathcal O_{M,\ell}$ at each $\ell\mid a$. Use the faithful $3$ mark, and at $p$ the unit character $\upsilon=\chi_p|_{C_0}$ of the **test** torus $C_0$ (order $p-1$ or $p+1$ according to $M$). Its order divides three. At split $p$ take the long-orbit vector, excluding the boundedly many $\alpha^2=1$ or $\alpha^3=1$. At inert $p$ take the unique $\upsilon$-line; the same exclusions are harmless.

The full torus period gives the column $\sum_i c_i\pi_\alpha(g_i)w_\alpha$ of [R2057, Part II](../results/R2057-integrality-windows-for-the-original-cubic-conductor-and-relative-exclusion.md). Its coefficients use the actual class weights $\chi(b)$ and the faithful $3$-mark. Changing $\theta$ to $\theta(\epsilon\circ N)$ leaves their absolute values and the $\alpha$-independence of $c_i,g_i$ intact. One must retain the uniformizer contributions in the full class sum even at split $p$. Before reduction at $p$ the oriented axes are integral conjugates of $a\sqrt{-3}$ of norm $3a^2$. If $12a^2<p^2$, axes agreeing up to sign modulo $p$ agree up to sign in characteristic zero. Each of the two directions comes from at most one class after unit stabilizers. Possible reverse partners have the shape $b_0b^{-1}$ for a fixed $b_0$. For nontrivial $\upsilon$ the two opposite unit characters are orthogonal. For trivial $\upsilon$ the character descends to $\mathrm{Pic}(\mathcal O_a)$; its square has exact order three since $\chi^2=\theta^2$. Among a positive absolute fraction of classes the cubic part of $\chi(b)^2/\chi(b_0)$ is nontrivial. Their reverse partners cannot cancel them: the additional faithful-$3$ phase is a fourth root and the remaining outside factor is $\alpha(-1)$. The resulting diagonal contribution to the squared column norm is $\gg h_a$ uniformly. For $a=1$ any oriented $\mu_3$ stabilizer acts trivially by the principal-idele relation; $\upsilon=1$ cannot occur then. Keeping both uniformizer signs in the $3$-type amounts to using its full faithful two-dimensional representation; the class sum on a fixed faithful unit character already accounts for that interchange.

For convenience, the estimate on the number of bad characters uses all principal types simultaneously. In $G=\operatorname{PGL}_2(\mathbf F_p)$ put $e=|C_0|^{-1}\sum_{c\in C_0}\overline{\upsilon(c)}[c]$ and $X=\sum_{i,j}^* \bar c_i c_j[g_i^{-1}g_j]$, where the star omits both directions of coincident axes. Each retained double coset has $\gg p^2$ elements. If $m_s$ counts pairs in such a double coset, then
$$
 \|eXe\|_2^2\ll p^{-2}\sum_s m_s^2
        \ll p^{-2+o(1)}(a^2+a^4/p).
$$
The last bound counts the same underlying **integral** axes and is independent of their complex class weights. It is the one-column case $r=s=1$ of (12)–(13) of [the integral-trace and Gram estimate, §§7–8](2026-12-07-the-second-moment-of-the-toric-gram-matrix-and-the-two-thirds-cubic-conductor-window.md). Explicitly, a double-coset invariant determines the trace up to at most two residues. At fixed integer trace $t$ the nonparallel pairs are bounded by $p^{o(1)}\max\{u:u^2\mid\gcd(3a^2,t)\}$ by ELMV Proposition 3.4, applied to the fixed trace-zero quaternion norm lattice. Summing over $|t|\le6a^2$ first by $u^2\mid t$ and then by residue mod $p$ gives the stated second moment. The arithmetic column includes only bounded multiplicity of marked frames per integral axis. [ELMV, Proposition 3.4](https://ems.press/content/serial-article-files/44237#page=22).

If the column vanishes, the absolute value of its off-diagonal contribution $\langle w_\alpha,\pi_\alpha(eXe)w_\alpha\rangle$ is $\gg h_a$. Each $V_\alpha$ has dimension $p+1$, with repetition at most two. Summing the squares by finite-group Plancherel, and using $h_a=a p^{o(1)}$ in both directions, shows directly that the number of bad $\alpha$ is
$$
                         \ll p^{o(1)}(1+a^2/p).                      \tag{2}
$$
This absolute count includes either parity as desired. There is no division by the number of large-order characters.

For each good $\alpha$ the Waldspurger formula gives a genuine level-$9p^2$ form $g$ in the two prescribed types with $L(g_M\otimes\chi,1)\ne0$. For odd $\alpha$ this is exactly $L((g\otimes\epsilon)_M\otimes\theta,1)$, with all local factors. Apply Nekovář's Theorem A′ to $g$ or $g\otimes\epsilon$, respectively. Their central characters are trivial, and $H$ has just the quadratic subfield $M$. For a CM form whose CM field is different from $M$ the same A′ hypothesis therefore holds; for CM by $M$ (which may occur when $p$ splits in $M$) factor the representation tensored with $\operatorname{Ind}_M^\mathbf Q\theta$ as the sum of the two inductions of $\psi\theta$ and $\psi\theta^{-1}$ using the CM character of the chosen form, **including its quadratic twist in the odd case**. Both summands have trivial central character and weight two, and Theorem B(a) applies to both nonzero central factors. This is precisely the rank-zero statement on the two nontrivial $H/M$ parts of the abelian variety selected in the first section. The local $3$ or $p$ integral newvector is always that of the original $g$; the quadratic twist is used to prove the rank assertion for its anti-invariant points. [Nekovář, Theorems A′ and B(a)](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4).

## One pole, two parities

Suppose a pole $q$ existed in the range (1). The original Tate representation gives $q>p+1$ and $p\mid v_q(J)$. Since $q>f$, the genuine cubic character cannot ramify there, so $3p\mid v_q(J)$. The original orientation field is unramified there (on projective Tate inertia the nontrivial unipotent part is absent). A single unramified extension thus suffices for the marked point and cusp. In the full level-$3p$ local parameter $T$ one has $v_q(T)\ge1$. Manin–Drinfeld and the above rank-zero projections kill the logarithm of the image of $P-c$ in each good system. The integral first coefficient from R2057 Part II now gives in the same algebraic residue field, for all good $\alpha$ of either parity,
$$
 0=\sum_{v\in\mathbf F_p^\times}\alpha(v)^{-1}F_0(v),
 \qquad F_0(v)=\sum_{x^2=d+v}\zeta^x.                              \tag{3}
$$
Here $d$ is the one physical nonsquare and $\zeta$ is the same primitive $p$-th root for both tests. The $p$ vector is $C_{\rm ns}$-invariant for both parities, the $3$-deck keeps the same first Whittaker line, and the split-diagonal comparison Gauss constants are $q$-units because $q>p+1$. Thus (2) bounds the number $s$ of nonzero multiplicative Fourier coefficients of $F_0$ by $p^{o(1)}(1+F^2/p)$.

In fact $s^2\ge (p-3)/4$. Write $\eta$ for the Legendre symbol, take $\lambda$ nonsquare and $T_0(x)=1+\lambda x$. The set $U$ of simultaneous nonzero squares $x,T_0(x)$ has $4|U|=p-2+\eta(-1)$ by the quadratic Jacobi sum. On $U\times U$ set $A_{uv}=F_0(-du/v)$ and $B_{uv}=F_0(-dT_0(u)/T_0(v))$. Both matrices have rank at most $s$ over the very same residue field, since each multiplicative character contributes an outer product of two vectors. For $u\ne v$ the two radicands have opposite quadratic symbols: their ratio is $\lambda v/T_0(v)$ or its inverse. On the diagonal $F_0(-d)=1$. Their entrywise product is the identity. Expressing the entrywise product of sums of rank-one matrices as a sum of pairwise products proves $|U|\le s^2$ in this residue characteristic as well.

For $F\le p^{3/4-\delta}$ the two bounds contradict each other for all sufficiently large $p$, proving integrality. For an integral point apply (17) of the integral-trace and Gram estimate with the original **cubic** $\theta$ (hence $f$), together with the principal CM-period bound, to get $D^{3/4}f\ge p^{1-o(1)}$ when $f\le p^{1-\delta'}$ for a fixed power margin; the complementary range gives the same exponent statement by letting $\delta'$ decrease. Equivalently this is its stated unconditional integral consequence. Since $F\le fD$, having $fD\le p^{3/4-\delta}$ would first force integrality and then contradict $D^{3/4}f\le fD$. This proves the theorem.

## A window independent of the Cartan discriminant for each large prime

For the bare cubic character above and every fixed $\delta>0$, there is a second implication
$$
 \begin{split}
 f\le p^{\beta-\delta}&\quad\Longrightarrow\quad J\in\mathbf Z,\\
 \beta&=\begin{cases}2/3,&p\equiv1,5,7\pmod {12},\\5/8,&p\equiv11\pmod {12}.\end{cases}              \tag{4}
 \end{split}
$$
This uses only even principal types on the rational normalizer quotient. It holds uniformly in the original $K$ and does not bound $D$, $f'$ or the denominator. It includes primes outside the existing density-one exact-order window of R2057 Part III.

Work in the fixed algebraic residue field of characteristic $q>p+1$. Write $\psi(x)=\zeta^x$ and allow any common $a_0\ne0$. Set
$$
 F_0(v)=\sum_{x^2=d+v}\psi(a_0x),\qquad
 C=-d,\quad B=-a_0^2/4,\quad P(t)=Ct+B/t.
$$
Let $\eta$ be the Legendre character, $G(\alpha)=\sum_{t\ne0}\alpha(t)\psi(t)$, and $R(\alpha)=G(\alpha)/G(\alpha^{-1})$. All the Gauss factors are nonzero: $G(1)=-1$, and $G(\alpha)G(\alpha^{-1})=\alpha(-1)p$ for nontrivial $\alpha$. Since $x^2-d\ne0$ for all $x$, multiply the sum by $G(\alpha)$ and insert the elementary Gauss expansion at $x^2-d$. Completing the square in $x$ gives
$$
 \sum_{v\ne0}\alpha^{-1}(v)F_0(v)
   =\frac{G(\eta)}{G(\alpha)}
             \sum_{t\ne0}(\alpha\eta)(t)\psi(P(t)).                 \tag{5}
$$
This holds even for $\alpha=1$. Put $e=\eta(-1)$, $X(t)=\psi(P(t))$, $H_e(t)=X(t)+eX(t)^{-1}$. Since $P(-t)=-P(t)$, the number $s$ of nonzero coefficients on the left at **even** $\alpha$ is the full size of the multiplicative Fourier support of $H_e$ by (5). A Mellin coefficient throughout this section is $\sum_t\mu(t)h(t)$. Denote this support by $S$, and by $S_{\le k}$ the union of all products of up to $k$ elements of $S$, including the identity. Its cardinality is $O_k((1+s)^k)$. Dilation of the argument does not change Fourier support.

Use the integer polynomials $D_0(Z,e)=2$, $D_1(Z,e)=Z$, $D_{n+1}=ZD_n-eD_{n-1}$. Thus $D_n(H_e(t),e)=X(t)^n+e^nX(t)^{-n}$. Choose distinct positive integers $m,n$ with $mn(m^2+n^2)$ invertible modulo $p$, and let $L=(m^2+n^2)/(2m^2)$. Form the difference of
$$
 D_m(H_e(t),e)D_n(H_e(nt/m),e)
 \quad\hbox{and}\quad
 D_m(H_e(Lt),e)D_n(H_e(mLt/n),e).
$$
The two sums of phases $mP(t)+nP(nt/m)$ and $mP(Lt)+nP(mLt/n)$ coincide. The differences of phases are $a t$ and $b/t$, where
$$
 a=C(m^2-n^2)/m,\qquad b=2mB(m^2-n^2)/(m^2+n^2).
$$
Therefore the displayed difference equals $e^n(T_h(at)-T_h(b/t))$ for $h=e^{m+n}$ and $T_h(x)=\psi(x)+h\psi(-x)$. It has support in $S_{\le m+n}$. Taking the Mellin coefficient for $\mu(-1)=h$ gives
$$
 \mu\notin S_{\le m+n}\quad\Longrightarrow\quad
 R(\mu)=\mu(k_{mn}),\qquad
 k_{mn}=ab=2CB\,\frac{(m^2-n^2)^2}{m^2+n^2}.                      \tag{6}
$$
Indeed the two coefficients are $2\mu(a)^{-1}G(\mu)$ and $2\mu(b)G(\mu^{-1})$. In particular $k_{12}=18CB/5$ and $k_{13}=64CB/5$.

For a character $\omega$ of order $d_0$ the Davenport–Hasse product formula applied to $\mu$ and $\mu^{-1}$ and then divided gives
$$
 \prod_{j=0}^{d_0-1}R(\mu\omega^j)
       =\mu(d_0)^{-2d_0}R(\mu^{d_0}).                               \tag{7}
$$
This is an identity of cyclotomic algebraic numbers with only Gauss sums in denominators; it reduces in our given residue field with the prescribed roots. In the quadratic case one can also see it directly: $J(\mu,\mu)=\mu(4)^{-1}J(\mu,\eta)$ by counting preimages of $4x(1-x)$. Substitute the Gauss expressions for both Jacobi sums (the finitely many trivial products can be discarded). For $d_0=2,3$ together, the stated form of the product formula with $G(1)=-1$ is in [Fuselier–Long–Ramakrishna–Swisher–Tu, Theorem 2.7, p. 14](https://par.nsf.gov/servlets/purl/10533162#page=14).

If $p\equiv1\pmod4$, take even $\mu$ and $d_0=2$, $\omega=\eta$. The three characters $\mu,\mu\eta,\mu^2$ are even. If all three avoid $S_{\le3}$, (6) with $(1,2)$ and (7) imply $\eta(k_{12})\mu(16)=1$. A positive absolute fraction of even characters fail this condition: the evaluation at $16$ on the even-character group has order $\operatorname{ord}_{p}(16\bmod\{\pm1\})>1$ for $p>37$. The two translations of the character group are bijective, and squaring has kernel of size two. Hence $|S_{\le3}|\gg p$ and $s\gg p^{1/3}$.

If $p\equiv3\pmod4$, take odd $\mu$. The character $\mu$ has the parity $e$ selected by $(1,2)$, while $\mu\eta,\mu^2$ are even, the parity selected by $(1,3)$. If all three avoid $S_{\le4}$, (6) and (7) imply
$$
               \eta(k_{13})\,\mu(16 k_{12}/k_{13})
                    =\eta(k_{13})\,\mu(9/2)=1 .
$$
Again $9/2\not\equiv\pm1\pmod p$ for $p>37$, so a positive absolute fraction of this coset of characters fail the condition. Thus $|S_{\le4}|\gg p$ and $s\gg p^{1/4}$.

For $p\equiv7\pmod {12}$ strengthen this last bound using $d_0=3$ and either primitive cubic $\omega$. All $\mu,\mu\omega,\mu\omega^2,\mu^3$ are odd. If they all avoid $S_{\le3}$, applying (6) with $(1,2)$ to all four makes (7) imply $\mu(3^6)=1$. On the even-character subgroup evaluation at $3^6$ is nontrivial unless $3^6=\pm1\bmod p$; the finitely many exceptions can be absorbed in the absolute threshold. The same positive-fraction and bounded-preimage argument proves $s\gg p^{1/3}$ here as well.

At any pole in (4), (2) with $\chi_+=\theta$ alone gives $s\ll p^{o(1)}(1+f^2/p)$. Comparing with the lower bounds in the three cases proves (4). Therefore every original point also satisfies the alternative $f>p^{\beta-\delta}$ or $J$ integral and $D^{3/4}f\ge p^{1-o(1)}$. The one-parity argument uses the unweighted square-root fiber of the genuine bare marking.
