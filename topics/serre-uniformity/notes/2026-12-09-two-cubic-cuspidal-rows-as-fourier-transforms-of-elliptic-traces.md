# Two cubic cuspidal rows as Fourier transforms of elliptic traces

Date: 2026-12-09.

**Status: exact finite representation identities and a route reduction.** This note keeps the two different Cartan characters $1$ and $\delta$ in one fixed cubic cuspidal representation. It identifies their specified Fourier values with traces in two explicit elliptic families, including the singular fiber. It proves neither a common-unit theorem nor an exclusion of original exceptional elliptic curves.

The scalar character formula and the counterexample to a pure $3p$ norm are already recorded in [the cubic norm note](2026-12-09-an-extra-prime-in-a-cubic-cuspidal-torus-norm.md). The new part here is the exact pair of trace families and its point-count proof. [R174](../results/R174-cuspidal-norm-kernel-and-cubic-fourier-functions.md) treats a different simultaneous twist; its conclusion that that twist changes only column units does not identify the two rows below.

## 1. The fixed representation and the two rows

Let $p>3$, $p\equiv2\pmod3$, and let $D\in\mathbf F_p^\times$ be a nonsquare. Write $\eta$ for the quadratic character, extended by $\eta(0)=0$, and put

$$
G=\operatorname{PGL}_2(\mathbf F_p),\qquad
n_b=\begin{pmatrix}1&b\\0&1\end{pmatrix},\qquad
c_t=\begin{pmatrix}t&D\\1&t\end{pmatrix}.

$$
The nonsplit torus is

$$
C=\{1\}\cup\{c_t:t\in\mathbf F_p\},\qquad |C|=p+1.

$$
Let $\theta:C\to\mu_3$ be nontrivial, and let $V=V_\theta$ be its degree-$p-1$ cuspidal representation. Replacing $\theta$ by its inverse gives the same representation. Let

$$
\delta(g)=\eta(\det g),\qquad \psi(x)=\zeta_p^x.

$$
For $a\ne0$ define

$$
e_a=\frac1p\sum_b\psi(-ab)\rho(n_b),\qquad
e_{C,\epsilon}=\frac1{p+1}\sum_{c\in C}\delta(c)^\epsilon\rho(c)
\quad(\epsilon=0,1)

$$
and

$$
T_\epsilon(a)=p(p+1)\operatorname{tr}(e_a e_{C,\epsilon}).
\tag{1}

$$
The two Cartan spaces have dimension one: the restriction of $V_\theta$ to $C$ is the regular character minus $\theta$ and $\theta^{-1}$; neither $1$ nor $\delta$ is omitted. The nontrivial additive characters each occur once in $V|_{\{n_b\}}$.

Twisting the representation by $\delta$, while keeping its Cartan character trivial, gives precisely the $\epsilon=1$ expression in (1), since $\delta(n_b)=1$. In contrast, R174 §6.1 simultaneously twists the cuspidal parameter **and** the Cartan character. Its column-unit relation does not replace $T_1$ by $T_0$.

For nonscalar $g$, with determinant $d$ and trace $v$, the recorded cubic character formula can equivalently be written

$$
\chi_V(g)=1-\#\{x\in\mathbf F_p:x^3-3dx-dv=0\}.
\tag{2}

$$
Indeed, if $b^3=d$, the substitution $x=bw$ turns the cubic in the norm note into (2). Cubing on $\mathbf F_p$ is bijective. At a scalar matrix the right side needs the additional term $p$. This supplies the usual split, nonsplit, unipotent, and scalar character values.

The contribution of $c=1$ to (1) is $p$. Every $n_b c_t$ is nonscalar, with determinant $t^2-D$ and trace $2t+b$. Summing (2) against $\psi(-ab)$, and solving the cubic equation for $b$, gives

$$
\boxed{\quad
T_\epsilon(a)
=p-\sum_{t,x\in\mathbf F_p}\eta(t^2-D)^\epsilon
 \psi\!\left(a\left(2t+3x+\frac{x^3}{D-t^2}\right)\right).
\quad}
\tag{3}

$$
Here the exponent zero means the constant weight one. The denominator is always nonzero. The change $(t,x)\mapsto(-t,-x)$ shows $T_\epsilon(-a)=T_\epsilon(a)$; thus both are in $\mathbf Z[\zeta_p]^+$. Replacing $D$ by $Ds^2$ and $(t,x)$ by $(st,sx)$ replaces $a$ by $as$, with no change of the quadratic weight.

## 2. The two elliptic families

For $z\in\mathbf F_p$, consider

$$
\begin{aligned}
E_z:\quad w^2
  &=D X^3-6D X^2+9D X+z^2-4D\\
  &=D(X-1)^2(X-4)+z^2,\\
C_z:\quad v^2
  &=(z^2-4D)Y^3+9DY^2-6DY+D.
\end{aligned}
\tag{4}

$$
For $z\ne0$, these are smooth elliptic curves. Since $D$ is a nonsquare, $z^2=4D$ never occurs. Their Frobenius traces are denoted $a_E(z)$ and $a_C(z)$.

For $z=0$, both cubics are split nodal. For $E_0$ the node is $(1,0)$, with tangent slopes whose squares are $-3D$. For $C_0$,

$$
v^2=D(1-Y)^2(1-4Y),

$$
and the node $(1,0)$ has the same tangent square $-3D$. Since $p\equiv2\pmod3$, $\eta(-3)=-1$, so $\eta(-3D)=1$. A split nodal cubic has $p$ projective rational points: its normalization has $p+1$, and two rational points over the node are identified. Accordingly set

$$
a_E(0)=a_C(0)=1.
\tag{5}

$$

**Theorem.** With these normalizations, for every $a\in\mathbf F_p^\times$,

$$
\boxed{\quad
T_0(a)=p+\sum_{z\in\mathbf F_p}a_C(z)\psi(az),\qquad
T_1(a)=p+\sum_{z\in\mathbf F_p}a_E(z)\psi(az).
\quad}
\tag{6}

$$
In particular, both the additive constant $p$ and the singular-fiber trace $1$ are part of the identity.

The proof is elementary counting. No estimate, choice of a unit frequency, or shift of a prime ideal is used.

## 3. Counting the unweighted fiber

Let

$$
\begin{aligned}
N_z&=\#\left\{(t,x):2t+3x+\frac{x^3}{D-t^2}=z\right\},\\
W_z&=\sum_{\substack{(t,x)\\2t+3x+x^3/(D-t^2)=z}}\eta(t^2-D).
\end{aligned}
\tag{7}

$$
We first show

$$
N_z=p-1-a_C(z).
\tag{8}

$$

For $z\ne0$, the equation for the fiber is the affine plane cubic

$$
x^3-3(t^2-D)x-(t^2-D)(2t-z)=0.
\tag{9}

$$
Its projective closure has exactly two points at infinity, with $x/t=2,-1$. Both are rational and smooth: at the second point the derivative in the homogenizing coordinate is $z\ne0$. For completeness, an affine singularity would satisfy

$$
x^2=t^2-D,\qquad z=2(x+t),\qquad D=t(x+t).

$$
Combining the first and third equations gives $x(x+t)=0$; this forces $D=0$ or $z^2=4D$, both excluded.

A birational map to $C_z$ is

$$
Y=\frac{t^2-D}{x^2},\qquad
v=t(1-3Y)-2xY^2.
\tag{10}

$$
Substitution using (9) gives the equation in (4). Conversely,

$$
(1-3Y)x-2Yt=-zY,\qquad
-2Y^2x+(1-3Y)t=v.
\tag{11}

$$
The determinant is

$$
(1-3Y)^2-4Y^3=(1-Y)^2(1-4Y),

$$
which is not identically zero. Thus (10) is birational. The smooth projective curves are isomorphic, so deleting the two projective points at infinity of (9) gives

$$
N_z=\#C_z(\mathbf F_p)-2=p-1-a_C(z).

$$

The exceptional fiber has a direct count, avoiding any convention about birational singular models. For $z=0$, put $u=x+t$. Equation (9) becomes

$$
u^3+3Du-t(3u^2+D)=0.

$$
For each $u$ with $3u^2+D\ne0$, there is one $t$. The equation $3u^2+D=0$ has exactly two roots because $-3D$ is a square. At either root the numerator is $8Du/3\ne0$, so neither gives a point. Consequently $N_0=p-2$, precisely (8) with (5).

## 4. Counting the quadratic weight

Adjoin a variable $r$ with

$$
r^2=t^2-D.

$$
Since $D$ is nonsquare, $r$ cannot be zero at a rational solution. The number $M_z$ of triples $(t,x,r)$ over the fiber is

$$
M_z=N_z+W_z.
\tag{12}

$$
Put $y=x/r$ and $A=y^3-3y$. Equation (9) says

$$
2t=rA+z.

$$
Combining it with $r^2=t^2-D$, and setting

$$
w=\frac{r(A^2-4)+zA}{2}=tA-2r,

$$
gives the sextic

$$
H_z:\quad w^2=D(y^3-3y)^2+z^2-4D.
\tag{13}

$$
For $A^2\ne4$, the inverse is $r=(2w-zA)/(A^2-4)$, followed by $t=(rA+z)/2$ and $x=ry$. None of these points has $r=0$, since that would imply $z^2=4D$.

The four roots of $A^2=4$ are $y=1,-1,2,-2$. If $z\ne0$, each has two points $w=\pm z$ on $H_z$, and exactly one comes from a finite $r$; the other is excluded. If $z=0$, each has its single point $w=0$, and none comes from a finite $r$, since the equation for $r$ would become $-4D=0$. Hence in every case

$$
M_z=\#H_z^{\rm aff}(\mathbf F_p)-4.
\tag{14}

$$

The required relation among the three point counts can be proved without a Jacobian decomposition. Write

$$
f_z(X)=D(X-1)^2(X-4)+z^2,\qquad
g_z(Y)=Y^3 f_z(1/Y).

$$
Then $H_z$ is $w^2=f_z(y^2)$, and $g_z$ is the cubic defining $C_z$. Put

$$
S_z=\sum_X\eta(f_z(X)),\qquad
Q_z=\sum_X\eta(X)\eta(f_z(X)).

$$
The substitution $X=y^2$ gives

$$
\#H_z^{\rm aff}(\mathbf F_p)=p+S_z+Q_z.

$$
The projective cubic counts, valid also for the nodal fibers, give

$$
a_E(z)=-S_z,\qquad
a_C(z)=-\sum_Y\eta(g_z(Y))=1-Q_z.

$$
The last equality uses $g_z(0)=D$ and $\eta(D)=-1$; for $Y\ne0$, use $X=1/Y$. Therefore

$$
\#H_z^{\rm aff}(\mathbf F_p)=p+1-a_E(z)-a_C(z).
\tag{15}

$$
Equations (8), (12), (14), and (15) imply

$$
\boxed{W_z=-2-a_E(z).}
\tag{16}

$$
In particular $W_0=-3$, not an unspecified limiting value.

For $z\ne0$, (13) is a smooth genus-two curve; the two displayed elliptic maps are the quotients by $(y,w)\mapsto(-y,w)$ and by $(y,w)\mapsto(-y,-w)$. This explains (15), but its elementary count proves all the normalizations already.

Finally, (3), (7), (8), and (16), together with $\sum_z\psi(az)=0$, give (6).

## 5. The distinct families and the actual remaining algebra

Direct cubic invariants give

$$
j(E_z)=-\frac{6912D^2}{z^2(z^2-4D)},\qquad
j(C_z)=-\frac{6912D(D+2z^2)^3}{z^2(z^2-4D)^3}.
\tag{17}

$$
Their degrees as rational maps in $z$ are respectively $4$ and $8$. In particular they cannot be identified as one elliptic family. They are not generically isogenous either: after a finite base extension a prime-to-$p$ cyclic isogeny would give a map to $X_0(m)$, whose two $j$-maps have the same degree because the dual-isogeny involution interchanges them; Frobenius factors change this degree ratio by a power of $p$. The ratio $2$ is not such a power for $p>3$. This degree observation concerns the generic families, not possible accidental isogenies at individual values of $z$.

For applications to an original pole, the unresolved assertion is

$$
\left(T_0(a),T_1(a)\right)\not\subset\mathfrak q
\tag{18}

$$
for every rational prime $q\equiv\pm1\pmod p$, $q\ge2p-1$, every prime $\mathfrak q$ of $\mathbf Z[\zeta_p]^+$ over $q$, and the same nonzero frequency $a$. Equivalently, use a primitive $p$-th root in $\mathbf F_q$ when $q\equiv1$, or in the norm-one subgroup of $\mathbf F_{q^2}^\times$ when $q\equiv-1$, and test the two expressions (6) at that same root. Both values lie in $\mathbf F_q$.

The two Frobenius-trace identities alone do not prove (18). The facts that $q\nmid |G|$, that the characteristic-zero projectors are positive, or that each toric line has dimension one do not imply a nonzero reduction of the specified matrix coefficient. Likewise, two rational norms having a common prime factor would not by itself identify a common prime ideal over that factor.

The recorded $p=53,D=2$ example has an extra factor $14627\equiv-1\pmod{53}$ in the norm of $T_0$, and the second row is a unit at primes over that factor. This remains a single example, not a proof of (18). No additional original-prime scan is used in this note.

Even a proof of (18) would supply only a local coefficient input to the appropriate actual Mordell quotient argument; all its original global rank and marking hypotheses would still have to be checked. It would not by itself complete Serre uniformity.

## A fixed genus-two quotient for the two Cartan parities

This supplements the Fourier identities above. It gives an integral geometric formulation of the remaining common-unit question; it does not prove that assertion or exclude an original exceptional prime.

Let $p>3,\ p\equiv2\pmod3$, put $n=p+1=3m$, and let $D$ be a nonsquare in $\mathbf F_p$. Thus $m$ is even. Let $X$ be the smooth completion of

$$
                        x^3=y^p-y.
\tag{G1}

$$
Its genus is $p-1$: the degree-three map to the $y$-line is tamely totally ramified at the $p$ finite zeros and at infinity. The deck automorphism $x\mapsto\zeta_3x$ commutes with the following action of $G=\mathrm{PGL}_2(\mathbf F_p)$:

$$
 \begin{pmatrix}a&b\\c&d\end{pmatrix}:
 (y,x)\longmapsto
 \left(\frac{ay+b}{cy+d},
       \frac{\sqrt[3]{ad-bc}\,x}{(cy+d)^m}\right).
\tag{G2}

$$
The cube root is the unique one in $\mathbf F_p$. The identity

$$
 \left(\frac{ay+b}{cy+d}\right)^p-
 \frac{ay+b}{cy+d}
       =\frac{(ad-bc)(y^p-y)}{(cy+d)^{p+1}}

$$
proves preservation of (G1). Scalar matrices act trivially because the unique cube root of $s^2$ is $s^m$. Composition in (G2) follows from multiplicativity of the cube-root operation and the usual denominator identity. The formulas therefore extend to the indicated action on the smooth complete curve.

### The exact $C^2$-quotient and its rational descent

Choose $\tau^2=D$ in $\mathbf F_{p^2}$. Choose $a\in\mathbf F_p^\times$ with $a^3=2/D$, and put $\alpha=a\tau$. Then $\alpha^3=2\tau,\ \alpha^p=-\alpha$. In the function field put

$$
 u=\frac{y-\tau}{y+\tau},\qquad
 v=\frac{\alpha x}{(y+\tau)^m}.

$$
The equation is

$$
                         v^3=1-u^n.
\tag{G3}

$$
Indeed subtracting $(y-\tau)^{p+1}$ from $(y+\tau)^{p+1}$ gives $2\tau(y^p-y)$.

For $c_t=\left(\begin{smallmatrix}t&D\\1&t\end{smallmatrix}\right)\in C$, put
$\lambda=(t-\tau)/(t+\tau)$. The parameter $\lambda$ runs through the norm-one group $\mu_n$, with the identity supplied by $t=\infty$, and

$$
                       (u,v)\longmapsto(\lambda u,\lambda^{-m}v).
\tag{G4}

$$
For the second factor, the multiplier first obtained from (G2) is
$b=(t^2-D)^{1/3}/(t+\tau)^m$. Its cube is one and
$b^{p-1}=\lambda^{-m}$; since $p-1\equiv1\pmod3$, this is $b$.
The determinant-square character on $C$ has kernel $C^2$, as may also be checked by lifting a generator of $\mathbf F_{p^2}^\times/\mathbf F_p^\times$.

The following are $C^2$-invariants:

$$
             s=u^{n/2},\qquad w=u^m v,\qquad
             w^3=s^2(1-s^2).

$$
They generate the invariant field: once $s,w$ are fixed, $u^{n/2}=s$ and $v=w/u^m$, so the extension has degree at most $n/2$; the faithful $C^2$-action supplies the reverse inequality. With

$$
                         T=w/s,\qquad Y=2s+T^3

$$
one obtains the smooth genus-two curve

$$
                         H:\quad Y^2=T^6+4.
\tag{G5}

$$
Conversely $s=(Y-T^3)/2,\ w=sT$, so these are equal function fields. The map $X\to H=X/C^2$, over $\mathbf F_{p^2}$, has degree $n/2$.

The nontrivial element of $C/C^2$ acts by

$$
                 \iota_C:(T,Y)\longmapsto(-T,-Y).
\tag{G6}

$$
The reflection $r=\operatorname{diag}(-1,1)$, normalizing both $C$ and the translations $y\mapsto y+b$, acts on (G1) as $(y,x)\mapsto(-y,-x)$. Hence on (G3) it is
$(u,v)\mapsto(u^{-1},-v/u^m)$, and on (G5) it is

$$
                 \iota_r:(T,Y)\longmapsto(-T,Y).
\tag{G7}

$$
Their product is the hyperelliptic involution.

The same formula (G7) is also the coefficient descent datum from $\mathbf F_{p^2}$ to $\mathbf F_p$. In fact coefficient Frobenius sends

$$
 (u,v)\longmapsto(u^{-1},-v/u^m),\quad
 (s,w)\longmapsto(s^{-1},-w/s^2),

$$
because $\tau^p=-\tau,\ \alpha^p=-\alpha$; using $s^2+T^3s=1$ gives $T^\sigma=-T,\ Y^\sigma=Y$. Thus the fixed equation (G5) is not to be assigned the trivial descent on both elliptic quotients.

The quotient by $\iota_r$ is

$$
 E_4:\quad y_4^2=x_4^3+4,\qquad (x_4,y_4)=(T^2,Y).
\tag{G8}

$$
Its descent is trivial. The quotient by $\iota_C$ is

$$
 E_{16}:\quad y_{16}^2=x_{16}^3+16,\qquad
 (x_{16},y_{16})=(4/T^2,4Y/T^3).
\tag{G9}

$$
On this quotient the descent is $(x_{16},y_{16})\mapsto(x_{16},-y_{16})$. Therefore the actual $\mathbf F_p$-quotient $X/C$ is the quadratic twist $E_{16}^{(D)}$, while the determinant-odd Cartan part is $E_4$. These assertions are independent of the chosen trace-zero cube root $\alpha$.

The two degree-two quotient maps give a $(2,2)$-isogeny
$\operatorname{Jac}(H)\to E_4\times E_{16}$ over $\mathbf F_{p^2}$, and the correspondingly twisted product over $\mathbf F_p$. Here is a direct verification of the degree statement. Pullback followed by norm for either double cover is multiplication by two; the off-diagonal compositions vanish because the two images have opposite characters under $\iota_C$, and the hyperelliptic involution acts as $-1$. Consequently the two composite homomorphisms are multiplication by two. The isogeny and its dual have the same degree, and their product has degree $2^4=16$, so each has degree four. No isogeny between the two varying elliptic families $E_z,C_z$ in the Fourier identities is being asserted here: (G8)–(G9) are fixed quotients of a different curve.

### Identifying precisely the cubic cuspidal representation

Let $\ell\ne p,3$, enlarge the coefficient field to contain $\mu_3$, and take either nontrivial $\mu_3$-eigenspace

$$
                 V\subset H^1_{\mathrm{et}}(X_{\overline{\mathbf F}_p},
                                           \overline{\mathbf Q}_\ell).

$$
It has dimension $p-1$. For example the quotient by $\mu_3$ has genus zero, and the two nontrivial eigencharacters have equal multiplicity, exchanged by $\mathbf F_p$-Frobenius.

Write $N=\{y\mapsto y+b:b\in\mathbf F_p\}$. The quotient $X/N$ is the $x$-line, so $V^N=0$. The diagonal split torus normalizes $N$ and permutes transitively its $p-1$ nontrivial characters. Since $\dim V=p-1$, each such character has multiplicity one. Therefore the trace of every nonidentity element of $N$ is $-1$, and that of every nonidentity split semisimple element of $G$ is zero: it permutes these one-dimensional $N$-spaces without a fixed one.

For clarity the nonsplit trace can be calculated directly, including the missing characters of $C$. Let $c\in C,\ c\ne1$, correspond to $\lambda\in\mu_n\setminus\{1\}$. Compose its action with $v\mapsto\zeta_3^k v$. Its fixed points lie over $u=0,\infty$. There are three at $u=0$ exactly if $\zeta_3^k=\lambda^m$. Near infinity use $t=1/u,\ z=v/u^m$; there are three fixed points there exactly if $\zeta_3^k=\lambda^{2m}$. All these fixed points are transverse since the multiplier on the base parameter is $\lambda$ or $\lambda^{-1}$. The curve fixed-point formula ([Stacks Project, Theorem 64.14.4](https://stacks.math.columbia.edu/tag/03TW)), with the transverse multiplicities just checked, thus gives

$$
 \operatorname{Tr}(c\,\zeta_3^k\mid H^1)
       =2-3\,1_{\zeta_3^k=\lambda^m}
          -3\,1_{\zeta_3^k=\lambda^{2m}} .

$$
Projecting onto either nontrivial $\mu_3$-character yields

$$
                    \operatorname{Tr}(c\mid V)
                         =-\theta(c)-\theta(c)^{-1},
\tag{G10}

$$
where $\theta(c)=\lambda^m$ has order three (switching the chosen eigenspace interchanges $\theta,\theta^{-1}$). Together with the identity, split and unipotent traces, these are exactly the character values of the cubic cuspidal representation used in the Fourier identities. In particular

$$
                   V|_C=\operatorname{Reg}_C-\theta-\theta^{-1}.
\tag{G11}

$$
The two characters $1,\delta|_C$ each occur once; they give the two lines $V^{C^2}$. Thus both rows belong to the same concrete cohomology lattice, with the rational descent and parity labels fixed by (G6)–(G9).

### The integral condition that is still missing

Let $q$ be one of the proposed pole primes, $q\equiv\pm1\pmod p,\ q\ge2p-1$. In particular $q\nmid2p(p^2-1)$. Work over a finite extension of $\mathbf Q_q$ containing $\mu_{3p}$, with valuation ring $\mathcal O$, and use the above eigenspace lattice

$$
              \Lambda=e_{\mu_3}H^1_{\mathrm{et}}(X,\mathcal O).

$$
All projectors for $N,C,C^2$, and for the two indicated characters of $C$, are integral. Pullback from $H$ is a split integral inclusion, since its norm composite is $[n/2]$; the degree-four product isogeny is also a $q$-adic integral isomorphism. These facts show that the whole two-line space

$$
                      W=e_{C^2}\Lambda

$$
is a direct summand. They do not show that its projection to each one-dimensional $N$-eigenspace is nonzero modulo $q$.

One can state the missing condition exactly as an integral generation problem:

$$
 \boxed{\quad
   \sum_{b\in\mathbf F_p}\rho(n_b)\,W=\Lambda
       \quad\text{over }\mathcal O .
       \quad}
\tag{G12}

$$
Indeed $N$ has no trivial component, and its character idempotents are integral. Its span of $W$ is all of $\Lambda$ if and only if, for every $a\ne0$, at least one of the two lines $e_{C,0}\Lambda,e_{C,1}\Lambda$ has a unit projection to $e_a\Lambda$.

Here is why the last assertion is equivalent to the two trace factors in the question, rather than merely implied by a stronger unrelated condition. The lattice has a perfect $G$-invariant symmetric pairing. To obtain it from the cup product, compose one argument with the $\mathbf F_p$-Frobenius, which exchanges the two $\mu_3$-eigenspaces. On (G1) over $\mathbf F_{p^2}$ the curve is maximal: after identifying $y^p-y=\tau t$ with $t\in\mathbf F_p$, each of the $p-1$ nonzero trace-zero values is a cube in $\mathbf F_{p^2}$, giving

$$
 \#X(\mathbf F_{p^2})=p+3p(p-1)+1=3p^2-2p+1.

$$
This is $p^2+1+2(p-1)p$. Thus Frobenius squared is $[-p]$ on the Jacobian: its eigenvalues squared all equal $-p$, and Frobenius is semisimple for an abelian variety over a finite field; see [Milne, *Abelian Varieties*, Chapter II, Lemmas 1.2–1.3 and Remark 1.4](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=82). Its adjoint is its negative, so the composed pairing is symmetric and perfect at $q\ne p$. Equivalently the standard self-dual cubic cuspidal lattice can be used.

Each line $L_\epsilon=e_{C,\epsilon}\Lambda$ is a perfect rank-one summand for this pairing, since its character has square one and the averaging projector is self-adjoint. Choose a primitive generator $v_\epsilon$. The reflection $r$ in (G7) preserves $L_\epsilon$ and acts on it by a sign; it sends $e_a\Lambda$ isomorphically to $e_{-a}\Lambda$. These latter rank-one spaces pair perfectly. Therefore

$$
 \operatorname{Tr}(e_a e_{C,\epsilon})
   =\frac{\langle e_av_\epsilon,e_{-a}v_\epsilon\rangle}
          {\langle v_\epsilon,v_\epsilon\rangle}

$$
is a unit times the square of the coordinate of $e_av_\epsilon$ in a primitive generator of $e_a\Lambda$. Since $p(p+1)$ is a unit, it follows that

$$
 T_\epsilon(a)\equiv0\pmod{\mathfrak q}
       \quad\Longleftrightarrow\quad
 e_av_\epsilon\equiv0\pmod{\mathfrak q}.
\tag{G13}

$$
Consequently (G12) is exactly the absence of a simultaneous zero of the two Cartan parity rows at every primitive $p$-th Fourier character, over the specified residue field.

The norm and polarization identities have denominators supported on $2p(p+1)$, but they only split the full quotient inclusion. They do not prove (G12): a primitive rank-two subspace in a larger integral module may have zero projection onto a specified rank-one summand. Neither the fixed genus-two equation, the $(2,2)$-isogeny nor irreducibility of the full $G$-representation supplies the missing $N$-generation. This remains the precise additional input required before the geometric realization can be used as a common-unit theorem.