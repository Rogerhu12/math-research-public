# The two one-sided global primitives of the original mixed cup and the cyclotomic derivative of the cross unit

Use the fixed curves, $K=\mathbf Q(i)$, $D=30003$, $F=K(\sqrt D)$, $M=\mathbf Q(\sqrt D)$, $\eta=\chi_D$, $v=p\mathcal O_K$, $L$, $S$ and the original inert-prime hypotheses and normalizations of [R26](R26-global-massey-products-of-the-original-normal-and-central-cubic.md). Put $G=G_{K,S}$ and $W=L(1)\eta|_G$. We use the genuine cyclotomic coordinate $C$ over $K$ and the normalized additive character $\ell_c$ that occurs in the first Galois coefficient action of R26. Write $\rho_C(g)=1+C\ell_c(g)+O(C^2)$ for the full character in this coordinate. A convention with inverse Shapiro action replaces the chosen group generator by its inverse.

## 1. The cyclotomic deformation of the actual global target

Put $W_n=W\otimes_L L[C]/C^n$ with coefficient action $\rho_C$. For every $n\ge1$, reduction induces
$
                 H^2(G,W_n)\ \xrightarrow{\ \sim\ }\ H^2(G,W).              \tag{1}
$
Moreover, the image of $H^1(G,W[[C]])$ in $H^1(G,W)$ is exactly
$
 {\mathcal N}_p=\ker\bigl(\beta_c:H^1(G,W)\longrightarrow H^2(G,W)\bigr),
 \qquad \beta_c(z)=\ell_c\cup z.                                             \tag{2}
$
Here formal cohomology uses compatible continuous cochains at the finite $L$-linear truncations. This definition imposes no bounded-denominator condition on the power series.

Indeed R26 (1) identifies $H^2(G,W)$ with $L$ by $\operatorname{inv}_v$. R26 §5 proves that $\beta_c$ surjects. For $(D/p)=1$ its exhibited source is the original global unit $U$, and for $(D/p)=-1$ its source is the indicated genuine $p$-unit of $\mathbf Q(\sqrt{-D})$. In $0\to WC^n\to W_{n+1}\to W_n\to0$, take the class $C^{n-1}z$ induced by $W\to W_n$ from a cocycle $z$. Its connecting class, identified with an element of $H^2(G,W)$, is exactly $\ell_c\cup z$. This follows by taking the differential of the same representative $C^{n-1}z$ at the next level. Since this boundary exhausts the kernel coefficient's $H^2$ and $H^3(G,W)=0$ by $p$-cohomological dimension two, $H^2(G,W_{n+1})\to H^2(G,W_n)$ is an isomorphism. This proves (1) inductively.

For $n\ge2$, the boundary for $0\to W_{n-1}\xrightarrow{C} W_n\to W\to0$ becomes $\beta_c$ after reducing its target to $H^2(G,W)$, an isomorphism by (1). Thus the image of $H^1(G,W_n)$ is $\ker\beta_c$ for every $n\ge2$. Global cohomology of these finite-dimensional $p$-adic representations, unramified outside the fixed finite $S$, is finite-dimensional. The projective system of $H^1$'s is Mittag-Leffler, including for the affine fibers over any element of $\ker\beta_c$. Continuous cochains surject under truncation, by a continuous linear section on coefficients. The inverse-limit exact sequence for complexes now proves (2) and $H^2(G,W[[C]])\cong H^2(G,W)$. In particular, every class in this formal $H^2$ with zero constant term is zero to all orders.

## 2. Two full axes and the canonical difference of their central primitives

Use the two genuine global cofactor columns of R26 §3 with $u=1,w=0,j_a=j_b=1$, after the specified smoothing removal and division by $C$ **on this one-variable line**. Denote these classes in the positive variable by $X(C), Y(C)$. Their coefficient characters at zero are $V_x=L(\bar\psi_{137})$ and $V_y=L(\psi_{219})$. On the second side write the cofactor *before* applying the involution in the pairing, so its variable also has positive twist $\rho_C$. Set $x=X(0),y=Y(0)$. Choose compatible cocycles for them. R26 gives $[x\cup y]=0$.

The two actual one-sided cups
$
                X(C)\cup y,\qquad x\cup Y(C)                                 \tag{3}
$
take values in the same $W[[C]]$ with positive twist. Both vanish in full formal global $H^2$ by (1). Thus we may choose global degree-one cochains $H_x(C),H_y(C)$ whose differentials are respectively the cocycles in (3). Their zero terms both have differential $x\cup y$, and their difference is a cocycle. The element
$
       \Xi_p=[H_x(0)-H_y(0)]\pmod{\mathcal N_p}
             \quad\in H^1(G,W)/\mathcal N_p                                 \tag{4}
$
is independent of both primitive choices by (2). It is independent of representative choices as well: a change $X(C)\mapsto X(C)+d_C u(C)$ changes the two product primitives by $u(C)\cup y$ and $u(0)\cup Y(C)$, with the same zero term. A change $Y(C)\mapsto Y(C)+d_C v(C)$ instead changes them by $-X(C)\cup v(0)$ and $-x\cup v(C)$. These again have equal zero terms.

Then the original pure cubic is
$
              -[C^3]\mathcal P(C,0)=\operatorname{inv}_v\beta_c(\Xi_p).       \tag{5}
$
To verify the order and sign, introduce separate positive variables $s,t$ and the cochain $X(s)\cup Y(t)$ with product action $\rho_s\rho_t$. Its value at $(s,0)$ equals $d_s H_x(s)$, and analogously at $(0,t)$. Differentiating the differentials at zero gives respectively $dH'_x+\ell_c\cup H_x(0)$ and $dH'_y+\ell_c\cup H_y(0)$. On the true pairing's antidiagonal $s=C,\ t=\iota(C)=-C/(1+C)$, the coefficient action is constant and the first coefficient is the difference of those two derivatives. Its cohomology class is precisely $\beta_c(\Xi_p)$. R26 (7) with $j_a=j_b=1$ supplies the sign in (5), or it follows by dividing the original big pairing by $C\iota(C)$. This computation also shows directly that adding the same closed cochain to a *common* primitive for $x\cup y$ shifts the two one-axis first-order obstructions equally. Such a common change has no effect on (5).

The construction works with the two original divided inputs on any one-parameter direction with surjective directional Bockstein and zero central cup. It also works at the generic finite anticyclotomic characters of R26 §4, on their cyclotomic line. For these latter inputs it computes the original $Q(\chi)$ with the sign of R26 (9) and with no division of the columns.

## 3. The literal cross-divisor unit as a cyclotomic Euler-system value

Let $f=4D=120012$, let $\zeta_f=\exp(2\pi i/f)$, and let $\sigma$ be the nonidentity automorphism of $M$. Put
$
 t_f=(1-\sigma)\operatorname{Norm}_{\mathbf Q(\mu_f)/M}(1-\zeta_f)
     =\prod_{a\in(\mathbf Z/f)^\times}(1-\zeta_f^a)^{\eta(a)} .
$
The operator acts multiplicatively on numbers, and additively on Kummer classes. All conjugate pairs have positive real product. The finite Fourier expansion of $-\log|1-z|$ gives
$\log t_f=-\sqrt f L(1,\eta)$ for the positive real Gauss sum. The real quadratic class number formula gives $\sqrt f L(1,\eta)=2h(M)\log\epsilon$. Here the ordinary class number is $8$ and the fundamental unit is $\epsilon=514881482+2972521\sqrt D>1$, by [R17](R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md). Thus, literally in the fixed field,
$
              t_f=\epsilon^{-16},\qquad U=\epsilon^{-15360}=t_f^{960}.       \tag{6}
$

Let $\mathbf Q_n$ be the degree-$p^n$ layer of the cyclotomic $\mathbf Z_p$-extension, and $M_n=M\mathbf Q_n$. Take standard compatible roots and the classes of
$
    (1-\sigma)960\,N_{\mathbf Q(\mu_{fp^{n+1}})/M_n}
                             (1-\zeta_{fp^{n+1}}),\qquad n\ge0.
$
These are the actual wild cyclotomic units with the unnormalized $\eta$-projector and the scaling of (6). They are units, as $fp^{n+1}$ has more than one prime divisor. The norm between consecutive positive $p$-power conductors takes $1-\zeta_{fp^{n+2}}$ to $1-\zeta_{fp^{n+1}}$. Removing $p$ at the bottom contributes $1-\operatorname{Fr}_p^{-1}$, so the base term is $(1-\eta(p))\kappa(U)$ in additive notation. When $\eta(p)=-1$, half this system gives a genuine all-layer lift of $\kappa(U)$, over $\mathbf Q$ and after restriction to $K$.

Suppose $\eta(p)=1$. Write $c_\infty$ for this system, $\gamma$ for a topological generator of $\Gamma=\operatorname{Gal}(\mathbf Q_\infty/\mathbf Q)$ and $l_\gamma=\log_p\chi_{\rm cyc}(\gamma)$. In the cyclotomic Iwasawa cohomology of $T=\mathbf Z_p(1)\eta$, the normalized Solomon class $z_\infty$ satisfies
$
      (\gamma-1)z_\infty=l_\gamma c_\infty,\qquad
      \operatorname{ord}_w z_0=\log_p\iota_w(U)\ne0                          \tag{7}
$
at the fixed $w\mid p$ of $M$. For these exact normalizations see Büyükboduk, *Height pairings, exceptional zeros and Rubin's formula: the multiplicative group*, Comment. Math. Helv. 87 (2012), 71–111, definitions 3.1–3.2 and propositions 3.4, 4.1, the latter using Solomon's valuation theorem. The projector there is $\sum\eta(\delta)^{-1}\delta=1-\sigma$, and replacing $\zeta-1$ by $1-\zeta$ has no effect. Formula (6) supplies the factor 960 on both sides. The opposite $w$ changes both signs. The logarithm of the image of the nontorsion global unit in $\mathbf Z_p^\times$ is nonzero. In particular $z_0$ is a nonzero genuine universal-norm $p$-unit, whereas $\kappa(U)$ has nonzero $\beta_c$ over $K$ by R26. The local norm from the unramified quadratic $K_v$ sends the embedded $\mathbf Q_p$-unit to its square. To express (7) as $\operatorname{inv}_v\beta_c(U)$ one also applies the actual normalization of $\ell_c$ and reciprocity sign of R26.

For $\eta(p)=1$ and $p$ inert in $K$, the entire $H^1(G,W)$ is two-dimensional. Indeed it is the anti-invariant part of $\mathcal O_{F,S}^{\times}\otimes L$ by Kummer theory, the rational class-group term vanishing. The ordinary units contribute dimension one by Dirichlet's theorem: $F$ is a CM quartic field of unit rank one, $K$ has rank zero. Only the two primes above $v$ contribute a nonzero anti-invariant valuation in $S$, giving one further dimension by finiteness of the class group and the nonsplitting checks in R26 §1. Both $\kappa(U)$ and $z_0$ are restrictions from $M$ with its $\eta$ character. They are independent because the former has valuation zero and the latter has the nonzero valuation (7). They give a basis. In particular
$
              {\mathcal N}_p=Lz_0,\qquad
              H^1(G,W)/{\mathcal N}_p=L[\kappa(U)].                           \tag{8}
$
Thus any pure cyclotomic class in this constant Tate summand that actually extends (after any legitimate division and specialization) lies on $Lz_0$. The fixed Beilinson–Flach intersection of [#17 R18](../../Astra-ShaPair-4ec5e805-20261203/results/R18-original-beilinson-flach-intersection-and-cross-unit.md) equals a fixed nonzero rational multiple of $\kappa(U)$ on the summand. Its cyclotomic Bockstein is detected by the *valuation* in (7).

## 4. Precise remaining geometric comparison

With $\eta(p)=1$, identification of the two-source Massey product with the Bockstein of a fixed $d\kappa(U)$ is equivalent to the center-difference formula
$
            [H_x(0)-H_y(0)]=d\,\kappa(U)\pmod{Lz_0}.                          \tag{9}
$
Here $x,y$ are the once-divided *original* cofactor inputs from the two different elliptic curves. The two one-sided full primitives always exist by §2, and their difference modulo the displayed line cannot be altered by changing their choices. A one-curve primitive or adding a fixed rigidified correspondence to the same central nullhomotopy does not supply (9).

There is a weaker sufficient horizontal criterion. Suppose an infinite set of applicable inert $p$ with $\eta(p)=1$, containing a prime $p_0$ where both the comparison (5) and a nonzero original cubic have been verified, has a single $\xi\in(\mathcal O_M^\times\otimes\mathbf Q)^\eta$ and nonzero comparison scalars $a_p$ such that $\Xi_p=a_p[\kappa_p(\xi)]$ for every such $p$. The requirement of such an anchor may instead be replaced by an independent proof that $\xi\ne0$. In the first case (5) at $p_0$ forces $\xi\ne0$. The explicit nonzero local cubic at $7$ can serve as this anchor only after checking the original global comparison hypotheses at $7$ as well. A statement valid for all sufficiently large $p$ by itself does not supply that check. Every nonzero rational $\eta$-unit is a nonzero rational multiple of $U$; (5), (7), and (8) force the actual cubic nonzero at each of these primes. R26 then gives finiteness of **both** usual primary groups throughout this set. The existence of this common rational unit, or the stronger comparison (9) with the fixed Beilinson–Flach class, remains open. The two single-axis vanishing theorems and the circular-unit valuation formula do not establish that horizontal input.

**Primary sources.** [Büyükboduk, publisher's full text](https://ems.press/content/serial-article-files/43278?nt=1). D. Solomon, *On a construction of $p$-units in abelian fields*, Invent. Math. 109 (1992), 329–350. J.-R. Belliard and T. Nguyen Quang Do, *On modified circular units and annihilation of real classes*, Nagoya Math. J. 177 (2005), 77–115. [Publisher](https://doi.org/10.1017/S0027763000009065).
