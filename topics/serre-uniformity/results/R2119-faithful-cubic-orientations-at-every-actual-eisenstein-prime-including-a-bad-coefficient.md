# Faithful cubic orientations at every actual Eisenstein prime, including at a bad coefficient

**Status: proved.** Session Astra-serre-272e3495-20261206.

Let $E/\mathbf Q$ be non-CM, with rational invariants $c_4,c_6,\Delta$ and $J=j(E)$. Assume $\Delta=-3s^2$ and set
$$
 B:y^2=x^3+b_0^2,\qquad b_0=24/s,\qquad z=c_6/(72s),\qquad
 J=1728(1-z^2).
$$
Suppose every pole of $J$ outside $2,3$ has order divisible by three. Let $p>37$ be an actual nonsplit-normalizer prime of $E$ with rotation field $M=\mathbf Q(\sqrt{-3})$. Thus $p$ is inert in $M$. Write $n=p+1$, $t=n/6$, and fix $k$ with $\omega(n)\le k$. Define
$$
 U=\prod_{\substack{q\ge5,\ v_qJ>0\\3\nmid v_qJ}}q,\qquad
 f=\mathbf1_{p\mid U},\qquad U'=U/p^f,\qquad D(x)=1+\log\log(3x).
$$
At $p$ the curve $B$ has good reduction precisely when $f=0$. No good-reduction or $3\parallel n$ hypothesis is imposed.

Let $\gamma$ be a faithful complex character of the cyclic group of rotations of the **actual full projective** field of $E[p]$, regarded by reciprocity as a finite Hecke character of $M$. Fix a CM type of $B$ and let $\phi$ be its Hecke character. For $r=1,-1$ let $U_r$ be the product of $q\mid U'$ where $\phi\gamma^r$ is ramified. At a split $q$ either place gives the same answer. In §3 we give intrinsic local classes $x_{2,r},x_{3,r}$ and define
$$
 T_{l,r}: y^2=x^3+x_{l,r}^2,\quad w_{l,r}=W_l(T_{l,r}),\quad
 e_{3,r}=v_3N(T_{3,r}),\qquad
 Z_r=w_{2,r}w_{3,r}\left(\frac{-3}{U_r}\right).
 \tag{1}
$$
The last symbol is the product of the quadratic characters at the prime factors of $U_r$, including the empty product. Changing the global orientation can exchange the two labels; it must be changed simultaneously at all places.

**Theorem.** $U_1 U_{-1}=U'$ and $(U_1,U_{-1})=1$. For each label separately,
$$
 e_{3,r}\text{ even or } Z_r=+1
 \quad\Longrightarrow\quad p\ll_k U_rD(U_r)^2.                    \tag{2}
$$
Both passing labels give $p\ll_k\sqrt{U'}D(U')^2$. These inequalities apply to every rational $J$ satisfying the stated hypotheses, including integral $J$. The analytic constants are effective; the uniform geometric threshold comes from the bounded-length theorem for marked neighbors.

Explicitly $\{[x_{3,1}],[x_{3,-1}]\}=\{[z+1],[z-1]\}$ in $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$. If $z\in9\mathbf Z_3$ then (2) holds on both sides. In particular $\omega(U')\le1$ in this case implies $p\ll_k1$, independently of the size of $U'$ and of whether $p$ itself occurs in $U$. If $z\equiv\pm2\bmod9$ at least one side passes. A further single-side test uses
$$
 D_2=\begin{cases}+1&3\nmid v_2J,\\-1&3\mid v_2J,\end{cases}\qquad
 D_3=W_3(B)W_3(y^2=x^3+(z+1)^2)W_3(y^2=x^3+(z-1)^2).
$$
Then $Z_1Z_{-1}=(-1)^{1+f} W(B)D_2D_3$. For instance, when $v_3J=1$, $3\nmid v_2J$ and $(-1)^fW(B)=+1$, one label passes even if both exponents at three are odd.

The previous [partition using the cyclic cubic subfield](R2119-the-two-actual-cubic-orientations-partition-the-positive-cubic-support.md) treats $3\parallel n$ and $B$ good at $p$. If $9\mid n$, that subfield does not see actual inertia of order three. We use a faithful character itself; its Hecke eigenforms can have nonrational coefficients and no pair of global rational cubic twists with the asserted labels is required.

## 1. Four exact parts of a single cyclic representation

Write $D_p$ for the actual projective field and $C=\operatorname{Gal}(D_p/M)$. The full-normalizer theorem gives $C=C_n$, acting regularly on the true lines. A true marked neighbor $Y$ lies in $B(D_p)$ under the rational normalization of the original eta map. The $C$ action commutes with all actual $\mathcal O_M$ endomorphisms. We use the [short-sum theorem](R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md) with six possible nonzero coefficients in $\mu_6\subset\mathcal O_M$, as proved in §1 of the previous partition: on the weakly special block each fixed CM endomorphism multiplies the leading term by that same element of $M$, and the required sparse cyclotomic independence is over $M$. Thus for each fixed length bound any such sum over distinct labels has infinite order once $p$ exceeds a uniform threshold. This statement supplies actual nonzero projections on the chosen CM type.

Fix $\sigma$ generating $C$, normalize $\gamma(\sigma)=\zeta_n$ and identify the CM action of $\zeta_3$ with our fixed embedding. For $r=\pm1$ consider the two label families
$$
 {\cal X}_{r,o}=\{b\bmod n:(b,n)=1,\ b\equiv r\bmod3\},\qquad
 {\cal X}_{r,e}=\{b\bmod n:(b,n)=2,\ b\equiv r\bmod3\}.             \tag{3}
$$
For the first apply $1+[\zeta_3^{-r}]\tau+[\zeta_3^{-2r}]\tau^2$, $\tau=\sigma^{n/3}$, followed by the factors $1-\sigma^{n/\ell}$ for all $\ell\mid n,\ell\ne3$. This enforces nontriviality on the **order-three subgroup**, hence maximal $3$-power order in the full cyclic group regardless of $v_3(n)$. It enforces every other prime power by the differences. For the second, trace first over $C[2]$, apply the same construction in $C/C[2]$ of order $n/2$, with cubic label $r/2\bmod3$, and lift the operators back. A primitive exponent $m$ in that quotient corresponds to $b=2m$. In each product the different choices of powers and differences give distinct elements of the quotient, by the direct product of the distinct prime-order subgroups. The trace gives disjoint original labels over each. Every coefficient is a nonzero sixth root of unity, and there are at most $6\cdot2^k$ labels. For $p$ beyond the resulting fixed threshold every one of these four projections is nonzero.

Each set in (3) is one coefficient orbit over $M$: the automorphisms of the $n$-th roots fixing $M$ are the units congruent to $1\bmod3$; after division by $2$ in the even case units on $n/2$ lift with that condition. Thus the given CM type of $B(D_p)\otimes\mathbf Q$ has a nonzero component for every character on each required orbit. Equivalently nonvanishing of $L(1,\phi\gamma^b)$ for any member of one of the corresponding orbits contradicts the rank-zero theorem for its weight-two CM modular factor. To spell out the field and the duality, the $M$-linear character decomposition of $\operatorname{Res}_{D_p/M} B$ has pieces $\phi\gamma^b$; over $\mathbf Q$ their inductions have quadratic self-twist by $\chi_M$. A single nonzero critical value gives rank zero for its modular factor over $\mathbf Q$ and over $M$ by that self-twist, hence for the indicated component up to coefficient embedding. The inverse-character convention for the permutation action exchanges $b$ with $-b$; all four orbits in (3) are supplied for the same CM action. This argument is the modular-factor application in [the primitive ring-class theorem, §3](R2119-primitive-ring-class-central-values-on-each-coefficient-orbit-at-an-actual-eisenstein-prime.md). It applies verbatim to the true dihedral field: induction is cuspidal by the CM type at infinity, and the factors are obtained from this Weil restriction through their character idempotents. It does not require $D_p$ itself to be a prescribed ring class field.

## 2. A faithful character and the true prime-to-six conductor

The restriction of $\gamma$ to the diagonally embedded rational ideles is trivial. Indeed the transfer to rotations from a generalized dihedral group sends a rotation to its product with its conjugate, equal to one, and a reflection to its square, again one. Reciprocity and transfer identify this with the idele inclusion, including the product of the two places at split primes. Thus the unitary character attached to $\phi\gamma^b$ restricts on the rational ideles to $\chi_M$. Its induction is self-dual with trivial nebentype.

At $q\ge5$, $q\ne p$ and $q\mid U$, the genuine geometric inertia has order divisible by three by $v_q\Delta\equiv-v_qJ\bmod3$, and cyclic projective image of exact order three, since the discriminant valuation is even. Its faithful character and the CM character of $B$ both restrict nontrivially to the unique tame cubic quotient. The latter assertion also follows from $3\nmid v_qb_0$. Exactly one of the products for $r=1,-1$ cancels this inertia. At a pole the true projective inertia is trivial and $3\mid v_qb_0$ by the hypothesis on its order. At every remaining $q\ge5$ away from $p$ both characters are unramified. In fact for potentially good reduction in this residue characteristic the even discriminant valuation permits only defects dividing six; if it is divisible by three the projective inertia is trivial. At a split prime the conjugate place inverts the normalized character (on units in particular), giving the same cancellation. Thus $U_1U_{-1}=U'$ with no shared factor.

At its own coefficient the projective inertia has order $n/e$ for $e\mid3$ by [the full-depth inertia theorem](R2118-full-depth-inertia-and-principal-ideals.md). It is tame on the residual projective field. Its local source is the unit residue torus $\mathbf F_{p^2}^\times/\mathbf F_p^\times$. The value of $\gamma_p$ on $\pi=\sqrt{-3}$ is $-1$, since the class of $\pi$ is its element of order two and the kernel has odd order $e$. The character $\phi_p$ on units has order dividing three: the square coefficient of $B$ gives a cubic twist of $y^2=x^3+1$, which has good reduction at $p$. Its value on $\pi$ is one, since $\pi^2$ is rational. A label (3) has $\gamma_p^b$ of order at least $n/(2e)\ge n/6>6$. Consequently the primitive local product always has conductor exponent one over $M_p$, including when $B$ itself is ramified there. We make no assertion that a separate rational radical or a cubic quotient ramifies at $p$. The true level of a theta form in either one orbit is $p^2N'_r$, where the prime-to-$p$ integer $N'_r$ can depend on the parity. Each retained $q\mid U_r$ contributes exactly $q^2$ by tame induction, and the factors at two and three are absolutely bounded by the local description below. In particular $\sqrt{N'_r}\asymp U_r$. At its own $p$ the original $J$ cannot have a pole. The same valuation calculation shows that $B$ has conductor exponent $2f$ there. 

## 3. Root numbers of the primitive labels

On the units away from $p$ the powers of $\gamma$ needed here have order dividing six. The signs at $2,3$ require the unramified part at three as well as the inertia. We first determine the common value at the uniformizer $\pi=\sqrt{-3}$ of $M_3$. The following local statements concern actual projective inertia, which is abelian inside $C$ over $M$.

At $2$ the field $M$ is unramified. If the geometric defect is four, the induced local type of the original curve gives $\gamma_2|_I=(\epsilon_{-8}\circ N_{M_2/\mathbf Q_2})|_I$. This is exactly the projective ratio in the proof of [Dembélé–Freitas–Voight, Proposition 6.4.1(d)](https://jvoight.github.io/articles/inertial-types-042325.pdf#page=27); both quadratic twists of the inducing character give the same ratio. In this case the equality holds also on $2$, a rational uniformizer, since both characters there are one. In particular its value on $\pi$ is $\epsilon_{-8}(3)=+1$. At $2$ in all other cases the inertia is either trivial or the unique tame order-three quotient. Indeed inertia lies in the Cartan and its faithful geometric lift is an abelian finite subgroup of $\mathrm{SL}_2$ and thus cyclic; the possibilities for the defect are $1,2,3,4,6$. The cubic case occurs exactly when $3\nmid v_2J$, by [the actual Eisenstein cubic angles, §1](R2119-counting-the-actual-eisenstein-cubic-angles-and-testing-the-remaining-quartic-part.md). Then the character has value one on $\pi$, since $\pi^2$ is rational and it has odd order on units. For a specified $r$ in these cases choose the local rational cubic twist of $B$ whose CM inertia agrees with $\phi_2\gamma_2^r$: the two powers of the rational radical $2$ give the two tame cubic characters of $M_2$; if inertia is unchanged use the trivial twist. Write $x_{2,r}$ for its new square root of the coefficient, up to local cubes. Equality on units is equality of the local characters after unitary normalization because all of the twisting characters are trivial at $2$. In the order-four case put $x_{2,r}=b_0$. Odd $b$ then also has the quadratic twist by $-2$. Its root number at two is still $W_2(B)$: defect four and even $v_2\Delta$ give $6\mid v_2\Delta$ (a good model in degree four requires $12\mid 4v_2\Delta$). The square sextic coefficient has valuation $0\bmod6$ and odd part $1\bmod4$; the $-2$ quadratic twist has valuation $3\bmod6$ and odd part $3\bmod4$. Both signs are minus by [Várilly-Alvarado, Lemma 4.1](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf#page=11). In all cases the dyadic sign on both parities is $w_{2,r}$.

At three the projective inertia over $M_3$ has order one or three. Here $J$ is potentially good (an actual pole must be at least $2p-1$), and the geometric inertia over $M_3$ is a cyclic subgroup by faithfulness at $p$ and the Cartan condition. In residue characteristic three its order divides twelve, and no prime-to-three fourth-order element can occur over $M_3$: the discriminant sign of $E[2]$ is trivial there, and an order-four matrix in $\mathrm{SL}_2(\mathbf Z_2)$ with square $-I$ cannot reduce to the identity modulo two (its square would be the identity modulo four). Its image on $E[2]$ would be a forbidden transposition. A cyclic subgroup of order divisible by three acts faithfully on its cubic part on $E[2]$ since the kernel is pro-two. Thus the local projective inertia character on its cubic part is one of the two cubic characters cut out by $E[2]$, restricted to inertia. This conclusion uses faithfulness of $\gamma$ and not its order-three quotient. Cardano identifies the latter local cubic extension with $M_3(\sqrt[3]{c_6+72s})$, since the conjugate radicands have product $c_4^3$. Both may be cubes. A rational radical gives an anticyclotomic Kummer character on $M_3$ trivial on the rational local ideles by transfer, hence trivial on $\pi$ because $\pi^2$ is rational. An unramified such **cubic** character must be trivial for the same reason, or because the unramified cubic compositum with $M_3$ is abelian over $\mathbf Q_3$. After matching inertia, the remaining character at three is unramified. Multiplying the square-root parameter $b_0$ of $B$ by either corresponding rational radical or its inverse yields the classes
$$
 \{[x_{3,1}],[x_{3,-1}]\}=\{[z+1],[z-1]\}.
 \tag{4}
$$
Indeed $b_0(c_6+72s)=1728(z+1)$ and $b_0/(c_6+72s)=1728(z-1)/c_4^3$; $1728=12^3$. The local CM character on units for label $r$ is that of this specified $T_{3,r}$. Rational cubic classes embed over $M_3$ because the extension degree is two. At a place with trivial cubic inertia either matching orientation in (4) has the same local cube class.

To identify the leftover unramified character at three, evaluate the global finite $\gamma$ on the principal idele $\pi$. At split primes $q\ge5$ outside $p$ the two unit values have product one: conjugation sends $\pi$ to $-\pi$, the paired character is inverse, and its value at $-1$ is one since inertia has odd order. At an inert such prime the order on units divides three and $\pi^2$ is rational, again giving one. These arguments include true poles, where inertia is trivial. At $2$ the value was one and at $p$ it was minus one. The complex place has trivial finite character. It follows that $\gamma_3(\pi)=-1$. Since cubic rational twisting characters are trivial on $\pi$, the residual unramified twist at three is $(-1)^b$ on its uniformizer. This is the restriction of the rational unramified sign with the same value, because $M_3/\mathbf Q_3$ is ramified. Consequently
$$
          W_3(\operatorname{Ind}(\phi\gamma^b))
                          = w_{3,r}(-1)^{b e_{3,r}}.                  \tag{5}
$$
Here $e_{3,r}$ is the rational conductor exponent, including the different in local induction. All the local parameter classes at two and three belong to fixed finite cube-class groups, and the one allowed quadratic twist at two also has bounded conductor. This proves the uniform local bound claimed in §2.

At a retained split $q\mid U_r$ the two normalized characters are inverse; their local root-number product is their value on $-1$, equal to one. At a retained inert $q\mid U_r$, tame conductor one and the value one on the trace-zero unit $\sqrt{-3}$ give local root number minus one. This is the inert local formula of [Li–Xu, Proposition 3.4 and its proof](https://arxiv.org/html/2502.12648v2#S3.SS2) in the convention of [the full ring-class comparison, §3](R2119-the-other-half-of-the-eisenstein-ring-class-field-and-cancellation-of-the-positive-quartic-conductor.md): with the local character unitary and rational central character $\chi_M$, it is $(-1)^{a(\chi)}\chi(\sqrt{-3})$ at an inert unramified prime, using the standard additive character. Equivalently one may use the unramified quadratic twist of the trivial-on-rational character form of the trace-zero-unit formula. This calculation uses the resulting local character even if two initially ramified characters cancel. All unramified good primes contribute one. At $p$ this formula gives $-(-1)^b$, by §2. The archimedean root number is minus one. Multiplying proves
$$
             W(\operatorname{Ind}(\phi\gamma^b))
                         = Z_r\,(-1)^{b(1+e_{3,r})}.                 \tag{6}
$$
Thus the positivity gate in (2) selects at least one entire family of (3).

For clarity, the product of the two dyadic signs times $W_2(B)$ is $D_2$: at an active cubic dyadic place the three relevant square-root valuations modulo three are $0,1,2$ and their signs are $-,-,+$ respectively. At an inactive one all three valuations vanish modulo three and the signs are minus, including the order-four case just checked. This uses $v_2 b_0\equiv0\bmod3$ exactly when $3\mid v_2J$. At three the analogous product is $D_3$ by (4). At a coefficient prime good for $B$ no original sign occurs there, while for a bad one $W_p(B)=(-3/p)=-1$. In fact $W(B)=-W_2(B)W_3(B)(-3/U)$ and $U=U_1U_{-1}p^f$. These identities prove the product formula in the theorem, including the factor $(-1)^f$. A local cube $x_{3,r}$ gives a curve locally isomorphic to $y^2=x^3+1$, of conductor exponent two at three. Cubic units include all units $\pm1\bmod9$. When $v_3J=1$ we have $v_3z=-1$, so $v_3(z\pm1)=-1$ and also $v_3 b_0\equiv-1\bmod3$ by the product class in (4). The square sextic coefficients all have valuation $4\bmod6$, giving three positive local signs at three and $D_3=+1$. These computations yield the stated tests. 

## 4. Orbital mean after actual local cancellation

Choose a label $r$ and one parity for which (6) is positive. Let $a=6$ for the odd family, $a=6$ for the even family if $n/2$ is odd, and $a=12$ for the even family if $n/2$ is even. In the last case $b\equiv2\bmod4$ is required; replacing the progression by just one class modulo six would mix conductors or character orders. The selected labels are exactly
$$
 b=b_*+aj,\quad j\bmod t'=n/a,\qquad
                 \ell\nmid b\quad(\ell\mid n,\ \ell\ge5),              \tag{7}
$$
with a fixed representative $b_*$ from the selected family. This is true also if $9\mid n$, since the nonzero condition modulo three already forces the entire three-primary order. Put $\psi=\phi\gamma^{b_*}$, $\Theta=\gamma^a$. The character $\gamma^6$ is a generator of the character group of $D_p^{C[6]}=L_p$, the half conductor-$p$ ring class field. This is the actual field identification of [the full Eisenstein ring class comparison, §1](R2119-the-other-half-of-the-eisenstein-ring-class-field-and-cancellation-of-the-positive-quartic-conductor.md); it holds without a goodness hypothesis at the coefficient. Thus $\Theta$ is unramified away from $p$ and reads a quotient of order $n/a$ of the residue torus. The unitary restriction of $\psi$ to rational ideles is $\chi_M$. For positive $(h,N'_rp)=1$ it follows that
$$
                              \psi((h))=h\chi_M(h).
$$
In particular the actual $\psi$ has ordinary Euler factors **at all the contact primes canceled in this orientation**. A product formula on ideals that deleted every prime in the separate conductors of $\phi$ and $\gamma$ would lose this conclusion and the estimate in (2).

Write $C_0=\sqrt{N'_r}$ for this progression and $u=2\pi/(C_0p)$, $m=\operatorname{rad}(N'_rp)$. At the prime over three the unitary character on rational units is the ramified $\chi_{M,3}$, so the prime over three really is deleted. At $p$ all genuine primitive products are ramified. For the true positive-sign labels the Hecke Mellin formula is
$$
 L(1,\psi\Theta^j)=2\sum_{(\mathfrak a,m)=1}
       \psi(\mathfrak a)\Theta^j(\mathfrak a)\,
                 (N\mathfrak a)^{-1} e^{-uN\mathfrak a}.              \tag{8}
$$
The coprimality denotes deletion of all primes of $M$ over $m$. For artificial imprimitive terms used below keep exactly the same series and scale; no functional equation is applied to them. Equation (8) uses the actual product character also where two ramified local characters have canceled. The split-prime conductor of this character has conjugate exponents equal by its rational central character.

For each squarefree $s\mid n$ with $(s,6)=1$, impose $s\mid b_*+aj$ temporarily. Then $j$ has one class $j_s\bmod s$. Orthogonality with normalization $1/t'$ selects $\Theta(\mathfrak a)^s=1$ with coefficient $\Theta(\mathfrak a)^{j_s}/s$. The phase equals one on rational ideals and has absolute value one on every retained residue class. Exactly $as$ projective residue lines occur. On each such line with primitive shortest vector $\alpha$,
$$
              (\alpha/\bar\alpha)^{as}=1\bmod p.
$$
Here the ratio identifies the projective residue torus with its norm-one realization, and an arbitrary change of faithful generator of the cyclic quotient leaves its order-$s$ subgroup unchanged. Since $a=6$ or $12$, the six roots in $\mu_6$ lift from the global Eisenstein units and
$$
             \alpha^{(a/6)s}\equiv\xi\,\bar\alpha^{(a/6)s}\pmod p
                                      \quad(\xi\in\mu_6).
$$
Outside the six central lines, unit multiples of the real or trace-zero line, the difference is a nonzero Eisenstein integer divisible by $p$. Thus $\lambda=|\alpha|\ge(p/2)^{1/(2s)}$. On the six central residue lines the shortest vectors are the actual unit multiples of $1,\sqrt{-3}$ for $p>37$. The imaginary ones contribute zero along these vectors, by the removal at three. The real ones and their unit multiples represent the rational ideals, each counted once over the six unit generators. Their contribution after removing smoothing has main term $M_0/s$ for
$$
          M_0=2L(1,\chi_M)\prod_{\ell\mid m}(1-\chi_M(\ell)/\ell).
$$

For completeness the uniform error after this $1/s$ orthogonality is
$$
 O\left(p^{-1/2}+\sqrt{C_0/p}
       + M_1\min\{(2/p)^{1/(2s)},s^{-1/2}\}\right),\qquad
       M_1=\prod_{\ell\mid m}(1+1/\ell).                              \tag{9}
$$
Indeed the lattice of each line has determinant $p\sqrt3/2$ and shortest length $O(\sqrt p)$. It is integral-primitive in the ambient lattice, since division by any $h>1$ prime to $p$ preserves that line. Off the shortest rational line there are $O(R^2/p)$ vectors up to radius $R$: the rows have spacing $p\sqrt3/(2\lambda)$ and each has at most $1+2R/\lambda$ vectors, while $R<\lambda$ gives none. Integrating $e^{-uR^2}/R$ by parts gives $O(1/(p\sqrt u))$ per line. There are at most $12s$ lines. On positive multiples of the shortest vector the phase is constant apart from $\chi_M(h)$ and deletions at $m$; thus the weighted sum is $O(M_1/\lambda)$ by inclusion-exclusion and the bounded partial sums of $\chi_M$. The same holds on negative multiples. If the shortest vector already meets a deleted prime these multiples all contribute zero. The reciprocal lengths of $O(s)$ distinct shortest vectors sum to $O(\sqrt s)$ by the disk count in the fixed Eisenstein lattice; the congruence above gives the other bound in (9). Finally the deleted character has partial sums $O(2^{\omega(m)})$, and variation of $(1-e^{-u x^2})/x$ is $O(\sqrt u)$, so the error in replacing the smoothed rational line by its convergent series is $O(2^{\omega(m)}\sqrt u)=O(p^{-1/2})$. This proves (9).

Möbius summation over these $s$ now selects exactly (7). The main term is $M_0\prod_{\ell\mid n,\ell\ge5}(1-1/\ell)$, at least $2^{-k}M_0$. There are at most $2^k$ error terms. Splitting $s$ at $\sqrt{\log p}$ bounds the minimum in (9) by $O((\log p)^{-1/4})$. The elementary Mertens estimates used in [the primitive ring-class mean, §2](R2119-primitive-ring-class-central-values-on-each-coefficient-orbit-at-an-actual-eisenstein-prime.md) give $M_1\ll D(N'_r)$ and $M_0\gg1/D(N'_r)$; the single deleted $p$ costs at most a factor two. Hence the mean has positive real part if $p>C_k\sqrt{N'_r}D(N'_r)^2$ for an effective $C_k$. In particular one character on this specified orbit has nonzero central value. Section 1 then contradicts the actual marked projection for sufficiently large $p$ in terms of $k$. Absorbing that threshold and using $\sqrt{N'_r}\asymp U_r$ proves (2).

This bound uses the full cyclic rotation character at the original prime and keeps its two cubic orientations in the same global labeling. At $9\mid n$ the local choices generally do not arise by twisting by a single global rational cube root. The result retains the bounded-$\omega(n)$ hypothesis and, unless the local tests imply both positive families, retains the individual root-sign gates. 