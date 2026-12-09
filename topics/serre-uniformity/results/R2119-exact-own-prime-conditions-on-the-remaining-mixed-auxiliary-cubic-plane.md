# Exact own-prime conditions on the remaining mixed auxiliary cubic plane

Let $E/\mathbf Q$ be non-CM, and let $p,\ell>37$ be distinct actual nonsplit-normalizer primes for this same curve. Suppose both normalizer quotient fields are

$$
 M=\mathbf Q(\sqrt{-3}).

$$
Put $n_r=r+1$, $D_r=\mathbf Q(\mathbf P E[r])$, and let $H_r/M$ be the unique cubic subextension of the full cyclic rotation extension $D_r/M$, for $r=p,\ell$. These fields exist because $r$ is inert in $M$, hence $3\mid n_r$. Write $J=j(E)$, let $\Delta$ be the discriminant of any rational Weierstrass equation, and put

$$
 H=M(\sqrt[3]{\Delta})=M(\sqrt[3]J).

$$
Assume that $H_p,H_\ell,H$ are three distinct lines in one $C_3^2$-extension of $M$. In particular, choose their actual cubic characters with one fixed embedding of $\mu_3$, and write

$$
 \eta=\kappa_\Delta=\alpha_p^{\,a}\alpha_\ell^{\,b},
       \qquad a,b\in\{1,-1\}.                              \tag{1}

$$
Replacing either $\alpha_r$ by its inverse changes the corresponding coefficient in (1).

This is precisely the remaining mixed plane required for a nonzero marked negative-auxiliary span in [the actual-phase theorem](R2119-the-actual-cubic-phase-excludes-a-shared-auxiliary-rotation-field.md), once both primes exceed the constants of R2054–R2055. No identification of $H_\ell$ with the field of $E[2]$ is assumed.

## 1. The necessary conditions

For $r=p,\ell$, let $\delta_r=v_r(\Delta_{\min})$. Define

$$
 h_r=(r+1)/3\bmod3,\qquad
 d_r=\begin{cases}1,&3\parallel r+1,\\0,&9\mid r+1.\end{cases}

$$
The following conclusions hold simultaneously.

**At the two coefficient primes.**

$$
 \delta_r\in\{2,4,8,10\},\quad
 v_r(J)>0,\quad 3\nmid v_r(J),\quad
 v_r(J)\in
 \begin{cases}
 1+3\mathbf Z_{\ge1},&\delta_r=2,8,\\
 2+3\mathbf Z_{\ge1},&\delta_r=4,10.
 \end{cases}                                                \tag{2}

$$
In particular the stable special fibre at each coefficient prime has $j=0$, and its minimal good-reduction ramification index is three or six.

If $9\mid s+1$, where $\{r,s\}=\{p,\ell\}$, the inertia image of $E[r]$ at $r$ is the full linear Cartan. When $3\parallel r+1$, this further specifies

$$
          \delta_r\equiv-h_r\pmod3.                         \tag{3}

$$
Consequently $r\equiv5\bmod9$ forces $\delta_r=4,10$ and $v_rJ\equiv2\bmod3$, while $r\equiv2\bmod9$ forces $\delta_r=2,8$ and $v_rJ\equiv1\bmod3$. These are the full-inertia directions; the opposite choices are exactly the small-inertia directions in R294.

**At every denominator prime.** If $v_qJ<0$, then

$$
 3p\ell\mid v_qJ,\qquad
 q\equiv(-3/q)\pmod{p\ell},\qquad q\ge2p\ell-1.              \tag{4}

$$
Thus the denominator of $J$ in lowest terms is a $3p\ell$-th power.

**At the other numerator primes.** Let $q\ge5$, $q\ne p,\ell$, and suppose $v_qJ>0$, $3\nmid v_qJ$. Restrictions to an inertia group above $q$ in $G_M$ satisfy this exact table:

$$
\begin{array}{c|c|c}
 d_p&d_\ell&\text{relation on inertia}\\ \hline
 0&0&\text{impossible}\\
 1&0&\alpha_p^a=\eta\\
 0&1&\alpha_\ell^b=\eta\\
 1&1&\alpha_p^a=\alpha_\ell^b=\eta^{-1}.
\end{array}                                                \tag{5}

$$
Each character displayed on the right of (5) is nontrivial. The same globally fixed $a,b$ from (1) occur at every such prime.

**When both rotation orders are divisible by nine.** One has, as fields,

$$
 H_p=M(\sqrt[3]p),\qquad H_\ell=M(\sqrt[3]\ell),

$$
and, as rational cube classes,

$$
 [\Delta]=[p]^u[\ell]^v,\qquad u,v\in\{1,-1\}.              \tag{6}

$$
Equivalently $J=p^c\ell^d x^3$ for $c,d\in\{1,2\}$ and $x\in\mathbf Q^\times$, with

$$
                       v_p(x),v_\ell(x)\ge1.              \tag{7}

$$
All valuations of $J$ away from $p,\ell$, including at two and three, are divisible by three. The support of its nontrivial rational cube class is exactly $\{p,\ell\}$. The extension $H/M$ is unramified at two and three; its conductor outside three is the product of the two prime ideals $(p)(\ell)$, each to exponent one.

The single-prime identification $H_r=M(\sqrt[3]r)$ when $9\mid r+1$ is already proved in [R2058, proof B, the deep-three case](R2058-integrality-and-four-residual-families-on-the-original-mixed-six-division-plane.md). It is recalled below to make explicit why its proof does not require the old two-division mixed-plane hypothesis. The new assertion here is its simultaneous application to (1), together with (2)–(5).

## 2. The precise own-prime characters

At $r$, choose the second fundamental character from $\varpi^{r^2-1}=r$, as in [R294, (294.3)–(294.7)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md). Put

$$
 T_r=r^2-1,\qquad B_r=1-\delta_rT_r/12 .

$$
The two actual linear inertia characters are
$\omega_{2,r}^{B_r},\omega_{2,r}^{rB_r}$. Choose the orientation of the global cubic rotation character $\alpha_r$ so that

$$
 \alpha_r|_{I_r}
   =\omega_{2,r}^{T_rB_r/3}
   =\kappa_{r,3}^{\,B_r},\qquad
 \eta|_{I_r}=\kappa_{r,3}^{\,\delta_r}.                      \tag{8}

$$
Here $\kappa_{r,3}$ is the actual Kummer character of $\sqrt[3]r$ on inertia. The unit part of $\Delta_{\min}$ is unramified for cubic Kummer theory since $r\ne3$; changing rational equation changes $\Delta$ by a twelfth power and does not change $\eta$. Equation (8) therefore compares the same character, not merely its order. Since $r\equiv2\bmod3$,

$$
                    B_r\equiv1-\delta_r h_r\pmod3.        \tag{9}

$$

Suppose first $3\mid\delta_r$. Then $\eta$ is unramified at $r$, whereas $B_r\equiv1$ and $\alpha_r$ is ramified. By the explicit good model in R294, the minimal good-reduction index is $12/\gcd(12,\delta_r)$, whose three-part is trivial in this case. The action of inertia on $E[s]$, $s\ne r$, factors through the resulting finite geometric automorphism group, and has no three-part. Its cubic quotient $\alpha_s$ is therefore unramified. This contradicts (1). Thus $3\nmid\delta_r$, and R294's list $\{0,2,3,4,6,8,9,10\}$ gives the first assertion of (2). Its $j=0$ depth bound $v_rJ\ge3$, combined with $v_rJ=3v_r(c_4)-\delta_r$, gives all of (2).

For this remaining case the finite prime-to-$r$ projective inertia on $E[s]$ has order three. It lies in the rotation subgroup because $M/\mathbf Q$ is unramified at $r>3$. The map from a cyclic group of order $s+1$ to its cubic quotient kills an element of order three exactly when $9\mid s+1$. Thus

$$
 \alpha_s|_{I_r}=1\quad\Longleftrightarrow\quad d_s=0.       \tag{10}

$$
If $d_s=0$, (1) and (8) require $B_r\not\equiv0$. R294 identifies the linear Cartan index with $\gcd(B_r,T_r)\in\{1,3\}$, so the inertia is full. If $h_r\ne0$, the two possible nonzero residues for $\delta_r$ are $h_r,-h_r$. The former gives $B_r=0\bmod3$, and the latter $B_r=-1\bmod3$. This proves (3).

For completeness, (8) gives the remaining signed restrictions as well. Let $a_r$ be $a$ or $b$ according as $r=p$ or $\ell$, in the orientations just chosen. If $B_r\not\equiv0$, then

$$
          a_r B_r\equiv(-1)^{d_s}\delta_r\pmod3.            \tag{11}

$$
When $d_s=1$ and $B_r=0\bmod3$, the other character alone equals $\eta$ on $I_r$. To prove (11), for $d_s=0$ use (1) directly. For $d_s=1$, both summands in (1) are nonzero in the one-dimensional $\mathbf F_3$-space of tame cubic inertia characters, and their sum is nonzero. They must be equal; each is then $-\eta$. This is the same elementary rule used in (5).

In particular, if both $9\mid p+1,\ell+1$, then $B_p=B_\ell=1\bmod3$, and (11) says $a\equiv\delta_p$, $b\equiv\delta_\ell\bmod3$ in the own-prime orientations. It imposes no contradiction: all four pairs of nonzero residues satisfy these equations with suitable coefficients in (1).

## 3. The other finite primes

At a Tate pole, the projective inertia on $E[r]$ is trivial. Indeed its nontrivial unipotent part would have order $r$, which cannot divide the nonsplit normalizer order; the remaining quadratic twisting action is scalar. This holds for both $r=p,\ell$. Hence $\alpha_p,\alpha_\ell$ are unramified and (1) makes $\eta$ unramified. Such a pole cannot lie at $p$ or $\ell$, by potential good reduction at the respective coefficient prime. Trivial projective inertia also makes the quadratic quotient $M$ unramified at a pole, excluding $q=3$. At $q=2$ the Tate eigenvalue ratio would have to be $1$ or $-1$ modulo $r$, whereas it is $2$, excluding that prime as well. Thus every pole has $q>3$. The original Tate line then gives

$$
       q\equiv(-3/q)\pmod r,\qquad r\mid v_qJ.

$$
Here a local decomposition element preserving the rational Tate line is scalar in the Cartan and has eigenvalue ratio $1$; in the other normalizer coset it has ratio $-1$. The ratio is the cyclotomic value $q\bmod r$, and the coset is measured by the same quadratic field $M$. In particular no pole lies at two or three for $r>37$. Since $q\ne3$, the unramified Kummer character $\eta$ requires $3\mid v_q\Delta=-v_qJ\bmod3$. This proves the divisibility and congruence in (4). A prime $q>3$ is odd, while $p\ell$ is odd; in $q=\pm1+k p\ell$ the positive integer $k$ is even. Hence $q\ge2p\ell-1$.

At the primes in (5), the ordinary potentially good reduction classification in residue characteristic at least five gives defect three or six and projective inertia of order three. This order is retained on both torsion modules: the kernel of reduction on the prime-to-$q$ Tate module has no torsion of order three for $p,\ell>37$, and scalar $\pm1$ does not kill that projective order. It lies in both rotation groups. Its cubic quotient is nonzero exactly for $d_r=1$. Meanwhile $\eta$ is nonzero because $3\nmid v_q\Delta=-v_qJ\bmod3$. Thus (1), in a cyclic group of order three, gives precisely (5). This includes no independent reorientation at different primes.

## 4. The two deep-three orders

Recall the proof of the old single-prime statement. For an actual $r>37$ with rotation field $M$ and $9\mid r+1$, the lowest cubic rotation is unramified at every finite prime away from $r$. At a pole this was just proved. At a potentially good place, the finite geometric automorphism group has three-part at most three, including residue characteristics two and three. Over $M$, projective inertia lies in the cyclic rotation group, and its three-part is killed by the quotient exponent $(r+1)/3$. At a good place inertia is trivial.

The resulting cyclic cubic extension of $M$ is anticyclotomic. Its Kummer class is invariant under the nontrivial automorphism of $M/\mathbf Q$: conjugation inverts both the cyclic character and $\mu_3$. Restriction and norm, with degree two invertible modulo three, give a rational representative. At every rational $q\ne r$, its valuation is divisible by three, since the ramification index of $M/\mathbf Q$ is at most two and a Kummer class of nonzero valuation modulo three is ramified. Thus the representative is $r$ or $r^2$ modulo rational cubes; it is nontrivial. This proves $H_r=M(\sqrt[3]r)$. The argument has not used $E[2]$, integrality of $J$, or any relation with $H$.

Apply it to both primes in (1). Distinctness of the three lines forces both coefficients nonzero, giving (6). The cube map on $\mathbf Q^\times$ has no extra kernel on extension to $M$, by the same degree-two norm argument, so (6) is a statement about rational cube classes. Since $J=c_4^3/\Delta$, it yields (7), with the own-prime valuation lower bounds supplied by (2).

Each of $p,\ell$ is $8\bmod9$, hence is a cube in $\mathbf Q_3^\times$; each is an odd unit and therefore a cube in $\mathbf Q_2^\times$. The rational cube class in (6) is consequently locally trivial at two and three. At $p,\ell$ it is tamely ramified of order three with conductor exponent one over $M$; at all other places it is unramified. This proves the asserted conductor.

## 5. Scope for the actual auxiliary points

The earlier phase theorem shows that, even on this plane, the three bare auxiliary orbits provide at most one descended $M$-line for each original $p$-label. Equations (2)–(11) are further necessary conditions on that same actual input. They do not prove that the descended line is nonzero, nor that its component in an actual CM character is independent of the original neighbor component.

In particular the deep-three case (6) survives the exact own-prime formulas. Its two finite conductor primes vary with the two actual exceptional primes. One cannot treat them as a fixed conductor, and no uniform bound on $p,\ell$ follows from (6) alone. No two-division hypothesis, favorable root number, or independence of specialized Mordell points has been inserted.
