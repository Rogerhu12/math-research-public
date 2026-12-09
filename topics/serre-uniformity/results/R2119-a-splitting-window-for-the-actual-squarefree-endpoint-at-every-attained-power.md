# A splitting window and an eighth-power lower bound for the squarefree part of an original opposite endpoint

Let $p>37$ be an actual exceptional prime in the negative-square Eisenstein branch admitting the original rational half $P_-$. Write the original endpoints as $a^{2P},b^{2P}$, where $P=p^g,\ g\ge1$ is an attained endpoint power. Take the ordered factors $b=XY$ and opposite endpoint $a$ of the [simultaneous level-384 and level-768 comparisons](R2119-the-simultaneous-level-384-and-768-comparisons-of-an-original-half.md). The integers $a,X,Y$ are positive, pairwise coprime and prime to six. Interchange the endpoints for $P_+$. Let

$$
 A_0=\operatorname{sf}(a),\qquad \epsilon=(a/3),\qquad
 F=\mathbf Q(\sqrt{\epsilon a}),\qquad \lambda=\chi_F.

$$
The squarefree part of a positive integer is the positive squarefree representative modulo rational squares. [The earlier square-endpoint exclusion](R2119-the-square-opposite-endpoint-of-an-original-half-is-impossible.md) gives $A_0>1$. Every prime divisor of $A_0$ is at least $2p-1$. The proof below uses the level-384 comparison at $p$ for every $g$.

**First splitting window.** Every prime $\ell\equiv17\bmod24$ below $p^2$, and every prime $\ell\equiv19\bmod24$ below $(p-1)^2$, splits in $F$. This includes primes dividing $Y$ in the indicated windows. In particular for every $\delta>0$, uniformly in the original input,

$$
                      A_0\gg_\delta p^{\,4-\delta}.                    \tag{1}

$$
There is no restriction on $N,g,\omega(a)$, on the size of the half, or on the number of prime divisors of either endpoint. The implied constant can be ineffective. The bound concerns one actual quadratic field with varying discriminant. The result leaves open exceptional inputs with large $A_0$. Section 4 also proves these windows and the same bound with the common exponent $m=\prod p^{g_p}$ whenever the indicated Cartan depths and signed pole conditions are actually attained on the same half.

**Eighth-power theorem.** In fact every original input above satisfies $A_0\gg_\delta p^{8-\delta}$ for each $\delta>0$. Under the full common-exponent hypotheses in §4, every prime $\ell\equiv5,7\pmod{24}$ below $m^2$ also splits in the same $F$, in addition to the two windows already stated. Thus every prime $\ell>3$ with $(3/\ell)=-1$ below $(m-1)^2$ splits, and $A_0\gg_\delta m^{8-\delta}$. Section 5 proves this improvement using a common marked four-division module. The fourth-power estimate remains below as an intermediate consequence. All constants in these analytic estimates may be ineffective; no bound for arbitrary large $A_0$ is asserted.

## 1. Two marked halves of a two-torsion point

We recall the signed integral normalization needed even at divisors of $Y$. In the ordered parametrization put

$$
 A=c^2+2cd+3d^2,\quad B=c^2-2cd-5d^2,\quad L=c^2-3d^2,\quad (c,d)=1.

$$
The original equation $AB/L^2>0$ and positivity of $A$ give $B>0$. The ordered descent has $B=2^{e_2}Y^{2P}$, with $e_2=0$ or 1, and $B\equiv1\bmod3$, so $e_2=0$. For the original branch $e=0$ or 1 put $t_0=(-1)^e3^e$. Then

$$
 B=Y^{2P},\quad A=3^{2e}X^{2P},\quad L=t_0\epsilon a^P,\quad
 (8L-6B)^2+8L^2=12A^2 .

$$
For the sign, $V(L/B)=A^2/B^2=6(L/B)^2-8L/B+3$. In the $e=0$ case this yields $L/B\equiv1\bmod3$; in the $e=1$ case it gives $L/(3B)\equiv-1\bmod3$ after dividing $V$ by 3. Equivalently $\operatorname{sgn}L=(-1)^e\epsilon$. These formulas follow from the [ordered normalization](R2119-a-second-fixed-frey-curve-at-every-prime-of-the-opposite-endpoint-of-an-original-half.md).

Use $[b,c']$ for the curve $y^2=x(x^2+bx+c')$. Over $\mathbf Q$ define

$$
 {\cal B}=[8L-6B,-2L^2],\qquad {\cal B}_0=[8t_0-6,-2t_0^2].

$$
The first is the quadratic twist by $3^e$ of the integral $F_3=[2w,-2a^{2P}]$ in the level-384 theorem, where $w=4(-1)^e\epsilon a^P-3^{1-e}Y^{2P}$. The second is the same twist of $[2,-2]$ or $[-10,-2]$, respectively. Therefore ${\cal B}[p]\simeq{\cal B}_0[p]$ over $\mathbf Q$, with a common twist fixed at the start. In particular ${\cal B}$ is good away from $6aX$, also at all primes of $Y$, and ${\cal B}_0$ is good away from 6. The reference is realized by $(c,d)=(1,0)$ or $(-3,2)$, for which $B=1,L=t_0$.

Fix a prime $\ell\equiv17,19\bmod24$. Equivalently $(-2/\ell)=1,\ (3/\ell)=-1$. Write $\kappa(u)=(u/\ell)$ for units and choose $v^2=-2$ in $\mathbf F_\ell$. For now assume $\ell\nmid aX$. Since $12A^2$ is nonsquare, the point $T=(0,0)$ is the unique nonzero rational two-torsion point, and the rational 2-Sylow group of ${\cal B}$ is cyclic. The same assertions hold for the reference.

The duplication formula shows that a rational point $R$ with $2R=T$ must have $x(R)=vL$ or $-vL$. Substitution gives the corresponding two conditions

$$
                  \kappa(8L-6B+2vL)=1
        \quad\hbox{or}\quad
                  \kappa(8L-6B-2vL)=1 .

$$
Their product inside the character is $12A^2$, so exactly one label is allowed. It is the same label on ${\cal B}_0$ as on ${\cal B}$. Indeed, separately for either sign of $v$,

$$
 (8+2v)L-6B
       =(2+2v)\left(c+\frac{3d}{1+v}\right)^2 .                    \tag{2}

$$
The constant $1+v$ is nonzero since $\ell>3$, and the squared term is a unit since the product of the two left sides is nonzero. This identity also holds for the rational reference pair. Write $\sigma=\pm1$ for the common sign, so that the abscissas of the rational fourth-division points on the two curves are $\sigma vL,\sigma vt_0$.

For completeness, the squareclass map $R\mapsto[x(R)]$, with $T\mapsto[-2L^2]$ and $O\mapsto1$, has kernel the image of the dual of the two-isogeny with kernel $\{O,T\}$. One may use the elementary formula for this isogeny or the connecting homomorphism for its dual, whose Kummer coordinate is $x$. Over the finite field the image has index two because the isogenous curves have the same number of rational points and the dual has a rational kernel of order two. The image contains $2{\cal B}(\mathbf F_\ell)$, also of index two since rational two-torsion has order two. Thus the order-four point is divisible by two in the rational group exactly when its abscissa is a square. In particular both group orders are divisible by 4, and

$$
 \begin{split}
 8\mid\#{\cal B}(\mathbf F_\ell)&\iff \kappa(\sigma vL)=1,\\
 8\mid\#{\cal B}_0(\mathbf F_\ell)&\iff \kappa(\sigma vt_0)=1 .
 \end{split}                                                        \tag{3}

$$
The quotient of these two quadratic symbols is $\kappa(L/t_0)=\lambda(\ell)$, since $P$ is odd. The shared sign in (2) is needed when $\ell\equiv19\bmod24$. The identities are integral at primes of $Y$.

## 2. The entire prime interval

If $\ell\nmid aXp$ and $\lambda(\ell)=-1$, the two group orders by (3) are $0$ and $4\bmod8$ in some order. The signed traces differ by $4\bmod8$ and are congruent modulo $p$. A nonzero difference then has absolute value at least $4p$, whereas Hasse bounds its absolute value by $4\sqrt\ell$. Consequently $\ell\ge p^2$. This proof covers divisors of $Y$ as well as primes of good reduction for the original half.

No prime in either residue class divides $a$, since $\ell\mid L=c^2-3d^2$ would force $3$ square modulo $\ell$ by $(c,d)=1$. If $\ell=p$, the original pole condition $q\equiv(-3/q)\bmod p$ for every $q\mid a$ implies $a\equiv(a/3)=\epsilon\bmod p$, so $p$ splits in $F$.

Finally consider an actual $\ell\mid X$. The local multiplicative comparison (4) of the level-384 theorem, twisted by $3^e$, gives $a_\ell({\cal B}_0)\equiv\pm(\ell+1)\bmod p$. The original pole condition gives $\ell\equiv(-3/\ell)\bmod p$. The rational order-four point on the reference in §1 gives $a_\ell({\cal B}_0)\equiv\ell+1\bmod4$. For $\ell\equiv17\bmod24$ the trace is $0\bmod p,\ 2\bmod4$, of absolute value at least $2p$. For $\ell\equiv19\bmod24$ it is $\pm2\bmod p,\ 0\bmod4$, of absolute value at least $2p-2$. Hasse gives $\ell\ge p^2$ and $\ell\ge(p-1)^2$, respectively. This exhausts all primes in the asserted windows.

## 3. The varying conductor

Let $\alpha=\chi_{\mathbf Q(\sqrt{-2})}$ and $\beta=\chi_{\mathbf Q(\sqrt3)}$. Since $A_0>1$ has only prime divisors outside six, $\alpha,\beta,\lambda$ generate a group of eight primitive quadratic Dirichlet characters, including the trivial one. In its integral group ring form

$$
                           \xi=(1+\alpha)(1-\beta)(1-\lambda).

$$
Its length is eight, and the coefficient of the trivial character is one. Away from the common conductor $f$, the condition $\xi(\ell)\ne0$ is equivalent to $\ell\equiv17,19\bmod24$ and $\lambda(\ell)=-1$. Each of the positive and the negative parts of $\xi$ contains two characters involving $\lambda$ and two of conductor dividing 24. Every mixed primitive conductor divides $\operatorname{lcm}(24,|D_F|)$, where $|D_F|\le4A_0$. Hence $f\ll A_0$, and the products $W_+,W_-$ of the conductors in the two parts each satisfy $W_\pm\ll A_0^2$.

Pollack's Theorem 1.4 for linear combinations of primitive Dirichlet characters gives a prime $\ell\nmid f$ with $\xi(\ell)\ne0$ and $\ell\ll_\eta \max(W_+,W_-)^{1/4} f^\eta\ll_\eta A_0^{1/2+\eta}$ for every $\eta>0$. Its constants depend here only on $\eta$, since the exponent of the character group and the length of the form are fixed. Applying §2 gives $(p-1)^2\ll_\eta A_0^{1/2+\eta}$. Choosing $\eta$ small enough in terms of $\delta$ proves (1). [P. Pollack, *Prime splitting in abelian number fields and linear combinations of Dirichlet characters*, IJNT 10 (2014), 885–903, Definition 1.3 and Theorem 1.4](https://www.pollack-math.net/generalsplit6.pdf)

For a particular signed squarefree part one can dispense with asymptotics. Let $r$ be the least unramified prime of $F$ in these two residue classes inert in $F$. The theorem gives $p\le1+\sqrt r$, and $p\le\sqrt r$ if $r\equiv17\bmod24$. The bound is effective to check and concerns the actual signed endpoint.


## 4. The full attained exponent and simultaneous primes

The same windows and estimate hold with the full common exponent in place of a single residual prime. More precisely, let

$$
                    m=\prod_{p\in S}p^{g_p},\qquad
                    p>37,\quad 1\le g_p\le h_p ,

$$
where $S\ne\varnothing$. Assume one and the same original rational half has endpoints $a^{2m},b^{2m}$, and that each $p\in S$ is an actual Eisenstein exceptional prime with the original, attained Cartan layer $p^{h_p}$. As needed at bad primes, assume the actual signed-pole condition $q\equiv(-3/q)\bmod p^{h_p}$ for every $q\mid ab$ and $p\in S$, supplied by that original full-layer input. For a single prime this is precisely the original situation with its indicated attained depth. Then every prime $17\bmod24$ below $m^2$, and every prime $19\bmod24$ below $(m-1)^2$, splits in the *same* $F$. In particular

$$
                        \operatorname{sf}(a)\gg_\delta m^{4-\delta}.

$$
The constant depends only on $\delta>0$, even as $\#S$ varies.

To see the simultaneous normalization, split the coprime factors of $b$ using the same ordered integer forms $A,B$. For one $p$ its endpoint bases are $a^{m/p^{g_p}},b^{m/p^{g_p}}$, and its ordered bases in the split of the latter are $X^{m/p^{g_p}},Y^{m/p^{g_p}}$. Indeed the prime supports in $A,B$ away from six are disjoint; stripping the fixed powers of two and three gives the two respective full $2m$-th powers. The branch integer $e$ is the valuation at 3 of $L$, and $(a^{m/p^{g_p}}/3)=\epsilon$ since all factors are odd. In particular $a^{2m}$, $X^{4m}$, $Y^{2m}$, $w$, the two integral Weierstrass models, and the field $F$ from §1 are common to all the comparisons. The residual theorem at level 384 gives $F_3[p]\simeq E_e[p]$ and also identifies the unique exact level-384 newform class and coefficient prime giving this representation. Here is why the entire attained power lifts.

At $p$ apply the prime-power level-lowering theorem of Dahmen and Yazdani with minimal level $N_0=384$, removed squarefree factor $M_0=\operatorname{rad}(aX)$, and exponent $g_p$. By the conductor calculation in the level-384 theorem, $F_3$ has conductor $384M_0$, with $(384,M_0)=1$, and its displayed discriminant is $2^8 3^{1+2e}(aX)^{4m}$. It is minimal at 2 and 3 because the valuations are $8$ and $1+2e$, both smaller than $12$. At $q\mid M_0$ it is minimal and multiplicative: its $c_4$ is a unit, since at $q\mid a$ the coefficient $2w$ is a unit and at $q\mid X$ the reduced cubic $x(x+w)^2$ has two distinct roots. Thus $p^{g_p}$ divides every removed discriminant valuation and $p$ divides neither retained valuation. In particular this checks the nondivisibility hypothesis of their Theorem 2 at primes of $N_0$. At $p$, $F_3$ has good reduction since $p\not\mid aX$ by the signed-pole condition. The residual representation is strongly irreducible: the previously proved full $\mathrm{GL}_2(\mathbf F_p)$ on the reference gives $\mathrm{SL}_2(\mathbf F_p)$ on restriction to $\mathbf Q(\sqrt{(-1)^{(p-1)/2}p})$.

For the uniqueness hypothesis recall that the eight exact level-384 newforms have rational coefficients. At 3 the nonsplit multiplicative residual inertia is nonzero because $p\nmid1+2e$; the two possible Frobenius traces $4,-4$ on the residual semisimplification are distinct. Among the four forms with the resulting $a_3=-1$, their ordered $(a_5,a_7,a_{13})$ are

$$
 (-4,2,2),\quad(0,-2,-6),\quad(0,2,6),\quad(4,-2,-2).

$$
The two references are the first or the second of these according as $e=1$ or $0$. The triples remain distinct modulo every $p>37$. Hence there is exactly one pair consisting of a newform class and a coefficient prime, which is unramified since the coefficient field is rational. All conditions of the theorem hold, and it yields

$$
                 F_3[p^{g_p}]\simeq E_e[p^{g_p}].

$$
This lifting is a consequence of the entire integral minimal-level theorem and its uniqueness condition. [S. R. Dahmen and S. Yazdani, *Level lowering modulo prime powers and twisted Fermat equations*, Canadian Journal of Mathematics 64 (2012), 282–300, Theorem 2 and Remark 3](https://arxiv.org/pdf/1009.0284#page=3)

Twist both modules by $3^e$ and take the product over $p$ to obtain ${\cal B}[m]\simeq{\cal B}_0[m]$. At each good $\ell\nmid m$ the trace difference in §2 is now divisible by $m$. At each $\ell\mid X$ the local Frobenius semisimplification is the Tate sign of the *same* integral curve, hence one sign $\tau_\ell$ independent of $p$. Thus $a_\ell({\cal B}_0)\equiv\tau_\ell(\ell+1)\bmod m$. The hypothesis on the original $h_p$ gives one sign $\ell\equiv(-3/\ell)\bmod m$ as well. In particular a prime in the second progression gives $a_\ell({\cal B}_0)\equiv+2\bmod m$ or $-2\bmod m$; independent coordinate signs would not suffice for this assertion. For $\ell\in S$ the original pole condition everywhere on $a$ gives $\lambda(\ell)=1$ just as in §2. The same argument with the mod-4 and mod-8 conditions therefore gives both windows with $m$. The single fixed-length form of §3 completes the proof.


## 5. The other two residue classes and the eighth-power bound

In fact, for every original input of §4,

$$
                      \operatorname{sf}(a)\gg_\delta m^{\,8-\delta}
                      \qquad(\delta>0).                              \tag{5}

$$
The improvement uses the other two prime classes $5,7\bmod24$ in which $3$ is nonsquare. Every prime in those two classes below $m^2$ splits in $F$. Together with the windows of §4 this accounts for every prime $\ell>3$ inert in $\mathbf Q(\sqrt3)$ below $(m-1)^2$.

**A common identification at four.** On the smooth projective conic $u^2=1+2v+3v^2$ (in its affine chart), put $L'=1-3v^2,\ B'=1-2v-5v^2$. The conic is geometrically integral since the quadratic on the right has distinct roots. Delete $L'u=0$ and the points at infinity. On the resulting connected smooth curve $U/\mathbf Q$ take the elliptic scheme

$$
                     [8L'-6B',-2(L')^2].

$$
The actual rational specialization is $v=d/c,\ u=3^eX^m/c$. Indeed $c\ne0$, as $A=3d^2$ could not be a nonzero rational square otherwise. The reference specializations in §1 also define rational points of $U$. Restoring $c^2,c^4$ in the coefficients is a rational change of Weierstrass coordinates; all the points under consideration have the distinguished section $T=(0,0)$. The other two two-torsion abscissas are exactly

$$
               r_\pm=(-1\pm\sqrt3)(1\mp\sqrt3v)^2,\qquad
               r_+-r_-=2\sqrt3\,u^2 .

$$
Consequently, over a fixed constant number field all ordered differences of the three roots $0,r_+,r_-$ have square roots in the function field of $U$. It suffices to adjoin $\sqrt3,i$ and square roots of $-1\pm\sqrt3,2\sqrt3$. These radicals give the full four-division on the generic fiber. Explicitly, for a root $r_i$ and the other roots $r_j,r_k$, set $b^2=r_i-r_j,c_1^2=r_i-r_k$. A half of $(r_i,0)$ has coordinates

$$
          (r_i+b c_1,-b c_1(b+c_1)).

$$
The halves of two independent two-torsion points generate the full module. Thus geometric monodromy on this finite étale four-division module is trivial. Equivalently its sections over the constant extension at the generic point extend over the normal smooth open $U$, and its arithmetic action factors through $G_{\mathbf Q}$. Specialization at any two rational points therefore identifies their $G_{\mathbf Q}$-modules at four. The distinguished $T$ and the Weil pairing are sections and are preserved under parallel transport. This gives a common marked identification for ${\cal B},{\cal B}_0$.

Choose bases at eight lifting any two compatible bases at four with first vector lifting $T$ modulo two (i.e. its fourth multiple at eight is $T$). Let $g(\sigma),g_0(\sigma)$ be the two matrices. Both have the same cyclotomic determinant and agree modulo four. Form

$$
    D(\sigma)=\big(g(\sigma)g_0(\sigma)^{-1}-I\big)/4\bmod2,\qquad
    \gamma(\sigma)=(-1)^{D(\sigma)_{21}} .

$$
The additive cocycle rule for $D$ uses conjugation by the common residual matrix $\bar g$. The functional $D\mapsto D_{21}$ is invariant under this action: in the chosen basis it is the pairing of $DT$ with $T$ for the alternating form on $\mathbf F_2^2$, and the group fixes $T$. Thus $\gamma$ is an ordinary quadratic character (possibly trivial before identification). Also $\operatorname{tr}D=0$ in $\mathbf F_2$ by the common determinant. If $\beta(\sigma)=-1$, where $\beta=\chi_{\mathbf Q(\sqrt3)}$, the residual matrix is the nonidentity matrix fixing $T$, namely $\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$. The discriminant of the remaining two-torsion roots has squareclass 3 on both fibers. Therefore

$$
       \operatorname{tr}g(\sigma)-\operatorname{tr}g_0(\sigma)
         \equiv 4\operatorname{tr}(D(\sigma)\bar g(\sigma))
         =4D(\sigma)_{21}\pmod8
                           \qquad(\beta(\sigma)=-1).                   \tag{6}

$$
The bases need not identify the eight-division representations.

**Identification of the quadratic character.** For every good unramified prime $\ell$ with $\alpha(\ell)=+1,\beta(\ell)=-1$, the halving calculation (3) holds without any upper bound on $\ell$. Both orders are $0\bmod4$, and are different modulo eight exactly when $\lambda(\ell)=-1$. Thus (6) gives $\gamma(\ell)=\lambda(\ell)$ for all such primes. Apply Chebotarev to the finite multiquadratic field of $\alpha,\beta,\gamma,\lambda$. A character trivial on the entire fiber $\{\alpha=+1,\beta=-1\}$ belongs to $\{1,\alpha\}$: that fiber is a coset of $\ker(\alpha,\beta)$, on which the value of $\beta$ is $-1$. It follows that $\gamma/\lambda$ is 1 or $\alpha$.

The actual prime 5 separates the possibilities uniformly. It is good for both curves since every original pole prime is $\ge2p-1$ for a coefficient $p>37$. The signed level-384 theorem using both original Frey comparisons gives $L/B\equiv1\bmod5$ when $e=0$, and $L/B\equiv2\bmod5$ when $e=1$. These equal $t_0\bmod5$. Since $B=Y^{2m}$ is a unit square at 5, $\lambda(5)=1$. The two traces at 5 agree as integers by their residual comparison at any $p>37$ and Hasse. Now $\beta(5)=-1$, so (6) gives $\gamma(5)=1$, while $\alpha(5)=-1$. Consequently

$$
                                  \gamma=\lambda .                    \tag{7}

$$
This recovers the sign on the full inert-three fiber from the two original marked Frey curves. A comparison chosen up to unnamed quadratic twist at each auxiliary prime would not give this conclusion.

At any good prime $\ell\nmid m$ with $\beta(\ell)=\lambda(\ell)=-1$, (6)–(7) give a trace difference $4\bmod8$. The isomorphism modulo $m$ of §4 now gives $\ell\ge m^2$. In the additional classes $5,7\bmod24$ no prime can divide $a$ (since $3$ would be a square), and no prime can divide $X$ either: $A=(c+d)^2+2d^2$ and $(c,d)=1$ would force $-2$ to be a square, which fails in both classes. All primes of $Y$ are good and coefficient primes split in $F$. Thus these two additional windows contain no exceptions. The previously proved $17,19\bmod24$ bounds at multiplicative primes remain exactly as in §4.

Finally apply the same Pollack theorem to $(1-\beta)(1-\lambda)$, on the group generated by $\beta,\lambda$. The form has separate positive and negative parts $1+\beta\lambda,\ \beta+\lambda$; each now contains just one conductor varying with $A_0$. Their weights and the common conductor are $O(A_0)$. Thus the least prime with $\beta(\ell)=\lambda(\ell)=-1$ is $\ll_\eta A_0^{1/4+\eta}$ for every $\eta>0$. The proved window bounds it from below by $(m-1)^2$, which yields (5). The same prime gives the effective check $m\le1+\sqrt{\ell}$ for each specified signed $F$. No conjecture on zeros of $L$-functions enters.
