# The original anticyclotomic normal as the valuation of a canonical global imaginary-quadratic $p$-unit

Take the two original curves, $K=\mathbf Q(i)$, $D=137\cdot219=30003$, $M=\mathbf Q(\sqrt D)$, $J=\mathbf Q(\sqrt{-D})$, $F=KM=KJ$, and $\eta=\chi_D$. Use the set $S$, coefficient field $L$, and the actual primitive global cofactor columns and local Tate normalizations of [R20](R20-joint-local-tate-pairing-of-the-two-original-robert-units.md), [R23](R23-the-actual-cyclotomic-normal-derivative-of-the-mixed-tate-pairing.md) and [R26](R26-global-massey-products-of-the-original-normal-and-central-cubic.md). Throughout, $p$ is an applicable inert study prime of $K$ with $\eta(p)=-1$. Thus $p$ is inert in $M$, splits as $\mathfrak q\bar{\mathfrak q}$ in $J$, and $K_v=\Phi=\mathbf Q_{p^2}$. Choose the embedding $F\hookrightarrow\Phi$ above $v=p\mathcal O_K$ as in the original local pairing. It specifies $\mathfrak q$ and an embedding $J\hookrightarrow\mathbf Q_p$. Retain the original coordinates $C,Z$ with $C$ cyclotomic and $Z$ anticyclotomic, and put
$$
       Q_p(T)=\left.(\mathcal P(C,T)/C)\right|_{C=0}\in L[[T]] .
$$
The two input curves, their two coefficient characters, and the usual Selmer implication of R20–23 remain the original ones.

**Theorem.** The two one-sided deformations of the actual global cofactor classes, allowing the moving source to vary in *both* Gaussian variables, define a unique central difference
$$
            \Xi_p(T)\in H^1(G_{K,S},L(1)\eta)[[T]] .
$$
This is an actual cohomology class coefficientwise, defined without taking a quotient by a universal-norm line. Every coefficient comes by restriction from the anti-invariant $p$-unit line of $J$. Let $h$ be the class number of $J$, and choose $(\pi)=\mathfrak q^h$. The class
$$
   e_{\mathfrak q}=\frac1h\,\kappa(\pi/\bar\pi),\qquad
   \operatorname{ord}_{\mathfrak q}(e_{\mathfrak q})=1
$$
is independent of the choice of generator; one can equivalently use any positive multiple of the order of $\mathfrak q$ in the class group. With $\beta_c=\ell_c\cup-$ for the original first positive coefficient action, put $b_{p,\mathfrak q}=\operatorname{inv}_v\beta_c(e_{\mathfrak q})$. Then
$$
 \Xi_p(T)=e_{\mathfrak q}\,\nu_p(T),\qquad
 \nu_p(T)=\operatorname{ord}_{\mathfrak q}\Xi_p(T),\qquad
                    Q_p(T)=b_{p,\mathfrak q}\,\nu_p(T),\quad
                         b_{p,\mathfrak q}\ne0 .                         \tag{1}
$$
The valuation notation uses restriction to the chosen place of $F$ and the normalized valuation there; $F/J$ is unramified at $\mathfrak q$. In particular the formal divisor in $J$ is $\nu_p(T)([\mathfrak q]-[\bar{\mathfrak q}])$. This precise valuation target admits a test using relative geometry: the first six valuation coefficients need to be nonzero as a vector at infinitely many study primes for the R23 sufficient criterion on this branch.

## 1. Two independent global Bocksteins

Write $G=G_{K,S}$ and $W=L(1)\eta|_G$. R26 (1) gives $H^2(G,W)\simeq L$ via the chosen local invariant. Restriction to $F$ identifies $H^1(G,W)$ with the anti-invariant part, for $F/K$, of $\mathcal O_{F,S}^{\times}\otimes_{\mathbf Z}L$. Indeed restriction and idempotent projection are inverse up to the invertible degree two, by inflation–restriction, and Kummer theory gives the description by $S$-units after the finite class group is removed. The CM quartic $F$ has ordinary unit rank one; $K$ has rank zero. Above $2,3,73,137$, each prime of $K$ has only one extension to $F$, by the local calculations of R26 §1. Above $v$ there are exactly two extensions, exchanged by $F/K$. The divisor map on $S$-units has finite cokernel on the $S$-divisor lattice. The anti-invariant $S$-unit space therefore has dimension two, with basis
$$
     u=\kappa(U),\qquad e_{\mathfrak q},\qquad
     U=\epsilon^{-15360},\quad\epsilon=514881482+2972521\sqrt D .
                                                                    \tag{2}
$$
Here $U\in M$ is the original global unit from R17, nontorsion, while $e_{\mathfrak q}$ comes from $J$ and has the asserted two valuations. Units of $J$ are roots of unity, proving independence of $\pi$ and of the allowed $h$ after the displayed normalization. In (2) we use the fixed $\eta$ identification from restriction to $F$.

Let $\beta_-=\ell_-\cup-$, where $\ell_-$ is defined by the anticyclotomic variable in the same positive action. The matrix of $(\operatorname{inv}_v\beta_c,\operatorname{inv}_v\beta_-)$ on $(u,e_{\mathfrak q})$ has zero diagonal and two nonzero off-diagonal entries. To check this, local class field theory identifies the pairing, up to the fixed reciprocity sign, with evaluation of the given character on the local number. The cyclotomic character is a nonzero scalar multiple of $\log_p N_{\Phi/\mathbf Q_p}$, with $\log_p p=0$. Since $U$ is inverted by Frobenius of $\Phi/\mathbf Q_p$, it has norm one. Its trace-zero logarithm is nonzero: $U$ is a unit and is not a root of unity. The Gaussian anticyclotomic character is nonzero on this trace-zero principal-unit line (R26 §5). Indeed it is anti-invariant under $\operatorname{Gal}(\Phi/\mathbf Q_p)$; it cannot be unramified at $v$, as the global Gaussian anticyclotomic extension is unramified away from $v$ and a number field has finite class group. In particular this character kills *all* of $\mathbf Q_p^\times\subset\Phi^\times$, uniformizers included. The local image of $\pi/\bar\pi$ is in $\mathbf Q_p^\times$, so $\beta_-(e_{\mathfrak q})=0$. Finally write $\pi=p^h u_p$ at $\mathfrak q$, with $u_p\in\mathbf Z_p^\times$. Since $N_{J/\mathbf Q}(\pi)=p^h$, the local value of $\bar\pi$ is $u_p^{-1}$. Thus $b_{p,\mathfrak q}$ is $4\log_p(u_p)/h$ multiplied by the nonzero scalar of the normalized cyclotomic reciprocity character. If this logarithm were zero, the global element $\pi/p^h$ would be a root of unity, contradicting its fractional ideal $\bar{\mathfrak q}^{-h}$. We have proved
$$
              \ker\beta_- = L e_{\mathfrak q},\qquad
              \ker\beta_c = L u .                                      \tag{3}
$$
In particular a contribution consisting only of a power of the fixed real quadratic $U$ has zero $\mathfrak q$-valuation as well as zero cyclotomic Bockstein on this branch.

## 2. The full two-variable global target

For independent *positive* variables $c,z$ let $R=L[[c,z]]$, $\mathfrak m=(c,z)$, and put $\mathcal W=W\otimes R(\rho_{c,z})$. Here $\rho$ is the actual Gaussian universal character with linear term $c\ell_c+z\ell_-$. Formal cohomology denotes inverse limits of continuous cochains at the finite $L$-linear truncations. We claim
$$
       H^2(G,\mathcal W)\xrightarrow{\sim}H^2(G,W),\qquad
       H^1(G,\mathcal W)\longrightarrow H^1(G,W)\ \text{is zero}.       \tag{4}
$$

One can see the global complex behind (4). The global Iwasawa complex for this rank-one character unramified outside $S$, completed at the characteristic-zero augmentation of the Gaussian two-variable group algebra, is perfect and specializes to the central global complex. This is the usual global continuous-cochain base-change construction of Nekovář, *Selmer complexes*, §§8.5–8.10, used here with full local conditions at $S$. Equivalently the assertions about its cohomology in (4) follow directly from finite-truncation cochains as checked below. The central dimensions in degrees one and two are $2,1$ by §1, $H^0=0$ by nontriviality of $W$, and $H^{>2}=0$ by $p$-cohomological dimension. The minimal complex over $R$ therefore has the shape $R^2\xrightarrow{(f_1,f_2)}R$ in degrees one and two. Its linear differential in a lifted basis (2) is the connecting homomorphism for $R/\mathfrak m^2$, namely $c\beta_c+z\beta_-$. By (3) the linear parts of $f_1,f_2$ form a basis of $\mathfrak m/\mathfrak m^2$; hence $(f_1,f_2)=\mathfrak m$. The two elements are a regular system of parameters. Their relation module is generated by $(-f_2,f_1)$, so its reduction *in the central degree-one cohomology* is zero. This proves (4); the reduction of the free relation module itself modulo $\mathfrak m$ is a line, and these two reductions should be distinguished.

For a direct cochain proof, set $W_n=\mathcal W/\mathfrak m^n\mathcal W$. The degree-$n$ kernel of $W_{n+1}\to W_n$ is $W\otimes\operatorname{Sym}^n L^2$ with trivial parameter action. If $m$ is homogeneous of degree $n-1$ and $x$ is a central degree-one cocycle, then $mx$ gives a cocycle at level $n$, with boundary $m(c\beta_c(x)+z\beta_-(x))$ at level $n+1$. By (3) these span all of $H^2(G,W)\otimes\operatorname{Sym}^n L^2$. The long exact sequence and cohomological dimension two give $H^2(G,W_{n+1})\simeq H^2(G,W_n)$ for every $n$. Already the image in $H^1(G,W)$ at level two lies in $\ker\beta_c\cap\ker\beta_-=0$. Cohomology at each finite level is finite-dimensional, giving the Mittag–Leffler property; the finite cochain truncations have surjective transitions by continuous linear sections on coefficients. Passing to formal cochains proves (4). We may adjoin a formal coefficient $T$ on which the product coefficient character is constant. Cochains then identify coefficientwise in $T$ after inverse limits of finite truncations, and (4) holds over $A=L[[T]]$ as well. This argument requires no uniform integral bound on the denominators of choices of primitives.

## 3. Two actual inputs along the entire anticyclotomic axis

Denote the original positive-variable global columns by $X(C,Z),Y(C,Z)$, including the coefficient identifications and inverse smoothing units of R20, R26. In the actual pairing the second column is evaluated at the inverse character. Write $x\oplus y=x+y+xy$ and $\iota(x)=-x/(1+x)$ for this group-law convention. Use the undivided columns and base classes
$$
          x_0(T)=X(0,T),\qquad y_0(T)=Y(0,\iota(T)).
$$
Their product coefficient is $W[[T]]$ with constant action in $T$, as the two base character twists are inverse. Their global cup is zero. Indeed its localization is $\mathcal P(0,T)=0$ by R23, and R26 (1) is an isomorphism coefficientwise. The same cochain compatibility of the genuine Iwasawa pairing with global cup, the group-ring involution, and local invariant is used here as in R26 §§1–3.

Vary just one source at a time by two *positive* parameters. The actual two one-sided cup cocycles are
$$
 X(c,T\oplus z)\cup y_0(T),\qquad
 x_0(T)\cup Y(c,\iota(T)\oplus z).
$$
Both have precisely the same coefficient $\mathcal W[[T]]$ and the same central cup. By (4) their classes are zero over the full $(c,z)$-disk formally along $T$. Choose degree-one global continuous formal cochains $H_x(c,z;T),H_y(c,z;T)$ with these differentials. Their central difference
$$
              \Xi_p(T)=[H_x(0,0;T)-H_y(0,0;T)]
                      \in H^1(G,W)[[T]]                                \tag{5}
$$
is a cocycle class. Any two separate primitive choices differ by a closed cochain on the corresponding full disk. Its central cohomology class is zero by the second half of (4). Thus (5) is unique without any quotient. Changes of compatible representative for $X$ by $da$ add $a(c,T\oplus z)\cup y_0$ and $a(0,T)\cup Y(c,\iota(T)\oplus z)$ to the two primitives, which have equal central terms. Changing $Y$ by $db$ adds $-X(c,T\oplus z)\cup b(0,\iota(T))$ and $-x_0\cup b(c,\iota(T)\oplus z)$, again with equal central terms. Thus (5) depends on the original normalized classes and coordinates alone.

Use independent positive pairs of variables for the two source columns. In the cyclotomic direction restrict these pairs to $(c,0),(\iota(c),0)$. At the center, the derivative of the first one-sided differential is $dH'_x+\ell_c\cup H_x(0,0;T)$. The positive derivative of the other is $dH'_y+\ell_c\cup H_y(0,0;T)$, and the antidiagonal subtracts this one because $\iota'(0)=-1$. The product coefficient on the antidiagonal is constant, so the first coefficient of the cup is $\beta_c(\Xi_p(T))$. After taking the local invariant it is $[C]\mathcal P(C,T)=Q_p(T)$. No $C\,\iota(C)$ was divided out here. This explains the difference in sign and order from the once-divided pure-cubic formula in R31.

For the anticyclotomic derivative use $(0,z),(0,\iota(z))$. The resulting cup localizes to $\mathcal P(0,T\oplus z)$, since $\iota(T)\oplus\iota(z)=\iota(T\oplus z)$. This whole series is zero. The identical calculation with $\ell_-$ gives $\operatorname{inv}_v\beta_-(\Xi_p(T))=0$. By injectivity of the invariant on the global target and (3), each coefficient of (5) lies in $L e_{\mathfrak q}$. Taking the normalized valuation now gives (1).

## 4. Scope of the valuation test

Because $b_{p,\mathfrak q}\ne0$ in characteristic zero for every applicable $p$, ordinary finite estimates on its $p$-adic valuation are unnecessary. For $0\le r\le5$ one has
$$
        [T^r]Q_p(T)\ne0\quad\Longleftrightarrow\quad
        \operatorname{ord}_{\mathfrak q}([T^r]\Xi_p(T))\ne0 .
$$
Either nonzero coefficient forces at least one of the two original usual primary groups to be finite by R23. The remaining horizontal assertion is such nonvanishing for infinitely many research primes. Formula (1) puts the calculation on the two vertical primes of the fixed field $J$. A proposed motivic or Gersten calculation must represent the *difference of the two full positive-disk primitives* in (5) and produce its $[\mathfrak q]-[\bar{\mathfrak q}]$ divisor. A common central boundary or a power of the horizontal real-quadratic unit $U$ does not compute that divisor. None of (1)–(5) proves that its initial coefficients are nonzero at infinitely many primes.


## 5. Finite local primitives and the correction by the $J$-Artin character

The valuation in (1) can already be extracted from *local* one-sided primitives modulo first order in the moving variables. Put $B=L[T]/(T^6)$, $\mathfrak n=(c,z)$, and restrict the two actual cup cochains of §3 to $G_\Phi$, with coefficients in $B\otimes_L L[c,z]/\mathfrak n^2$. Retain the original positive coefficient action on both one-sided deformations, the same compatible central cochain representatives for the two factors, and their specified two-variable derivatives in $c,z$. Let $h_x,h_y$ be any local degree-one cochains over this ring whose differentials equal these two restricted cup cochains, respectively. Such primitives exist by restriction and truncation of §3. Their central difference is a cocycle; write $d=[h_x(0,0)-h_y(0,0)]\in H^1(\Phi,L(1))\otimes_L B$, where $\eta$ has been trivialized at the chosen place as in §1. Set $\lambda_J=\ell_{J,\mathfrak q}\circ N_{\Phi/\mathbf Q_p}$ on $\Phi^\times$, with $\ell_J$ the nonzero idele character of the anticyclotomic $\mathbf Z_p$-extension of $J$. Use the same notation for the resulting $L$-linear functional on local Kummer classes, and extend it coefficientwise to $B$. Then
$$
 \operatorname{loc}_v(\Xi_p(T)\bmod T^6)
        =d-\kappa(p)\frac{\lambda_J(d)}{\lambda_J(\kappa(p))},
 \qquad
 Q_p(T)\bmod T^6
     = b_{p,\mathfrak q}
       \left(\operatorname{ord}_v d-
                    \frac{\lambda_J(d)}{\lambda_J(\kappa(p))}\right).        \tag{6}
$$
All projectors and choices of representatives here are over $L$. No $p$-adic unit condition on the denominator is required.

For the proof, change any one local primitive by a closed degree-one cochain modulo $\mathfrak n^2$. Its central class $z_0$ lifts to that first-order deformation. The exact sequence for the square-zero coefficient extension says
$$
                  \ell_c\cup z_0=\ell_-\cup z_0=0.
$$
The assertion holds over $B$ coefficientwise. Local Tate duality and Kummer theory identify these two scalar tests, up to the compatible Artin sign, with evaluation of the two Gaussian characters on $\Phi^\times\widehat\otimes L$. Both vanish on the uniformizer $p$. On principal units, under $\log_p$, their restrictions span the dual of the two-dimensional $L$-space $(\Phi,+)\otimes_{\mathbf Q_p}L$: the cyclotomic character is a nonzero trace and the Gaussian anticyclotomic one its independent anti-invariant counterpart. Thus their common kernel is exactly $L\kappa(p)$. Comparing $h_x,h_y$ with the restrictions of the full global primitives in (5) gives
$$
             d-\operatorname{loc}_v(\Xi_p\bmod T^6)\in B\kappa(p).
$$

Next $\lambda_J$ kills both vectors in the localized global space (2). For $u=\kappa(U)$, the norm of the local unit $U\in M\subset\Phi$ is its rational norm, equal to $1$ or $-1$. For $e_{\mathfrak q}$, the global anti-$p$-unit $\pi/\bar\pi\in J$ has no valuations away from the two primes over $p$. In its zero global Artin sum the two local summands agree by anticyclotomic symmetry, because complex conjugation sends the element to its inverse. They both vanish in characteristic zero. Local pullback to $\Phi$ multiplies this value by two. Finally write $\pi/p^h=t\in\mathbf Z_p^\times$ and normalize $\ell_{J,\mathfrak q}$ on units as $k\log_p$ for $k\ne0$. The principal idele $\pi$ gives $\ell_{J,\mathfrak q}(p)=-(2k/h)\log_p(t)$ and hence
$$
                   \lambda_J(\kappa(p))=-(4k/h)\log_p(t)\ne0.
$$
As in §1, a zero logarithm would make $\pi/p^h$ a global root of unity despite its nonzero divisor at $\bar{\mathfrak q}$. Equations (1) and $\operatorname{ord}_v(p)=1$ now prove (6). Since the restrictions of $u$ and $e_{\mathfrak q}$ have distinct valuations and $u$ has nonzero logarithm, they span precisely the local plane killed by $\lambda_J$; the displayed correction is projection along $L\kappa(p)$ onto that plane.

Thus to apply the six-coefficient test it suffices to exhibit *both* local primitives for the actual one-sided cup cocycles with the stated finite coefficients, compute their central difference, and apply (6). An arbitrary central primitive without both moving first derivatives does not meet this finite condition. Formula (6) does not by itself supply the required nonzero valuation for infinitely many $p$.
