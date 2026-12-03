# R26 — The original cyclotomic normal and the central cubic as canonical global triple Massey products

Let $K=\mathbf Q(i)$, $a=137$, $b=219$, $D=ab=30003$, $F=K(\sqrt D)$, and write $\delta=\chi_D|_{G_K}$. Let $p$ be an inert prime for which the original comparisons in [R20](R20-joint-local-tate-pairing-of-the-two-original-robert-units.md) and [R23](R23-the-actual-cyclotomic-normal-derivative-of-the-mixed-tate-pairing.md) hold. Write $v=p\mathcal O_K$, $\Phi=K_v$, and $L/\Phi$ for a finite coefficient field, enlarged at a finite-order specialization as necessary. Let $S$ be the places over $2,3,73,137,p$ and infinity. Use the same two generators $\gamma_c,\gamma_-$, coordinates $C,Z$, choice of square roots at $v$, and local Tate sign as R20–23. Write $\mathcal P(C,Z)$ for their actual pairing and $Q(Z)=(\mathcal P/C)(0,Z)$.

We give a global interpretation of the pure cubic $[C^3]\mathcal P(C,0)$, of the full homogeneous term in the first possible degree, and of $Q$ at generic finite anticyclotomic characters. The target is detected at the single place $v$. The original cross-divisor unit also gives an explicit nonzero class in this target on an indicated half of the inert primes. No proportionality factor between that class and the computed cup products is prescribed here.

## 1. Coefficients and the single place

Let $\psi_1$ be the Gaussian CM character and $\psi_d=\chi_d\psi_1$. The first global class has coefficient character $\bar\psi_a$, the second has $\psi_b$, with
$$
        W=L(\bar\psi_a\psi_b)=L(1)\delta .
$$
Indeed $\psi_1\bar\psi_1=\chi_{\rm cyc}$. At $v$ both rational twisting units are squares in $\Phi$, giving exactly the identification $W_v=L(1)$ in R20. Use its original global cofactor classes and remove the smoothing by the inverse of the group-ring units in R20 (2), keeping the chosen local division generators; their localizations are the original $X_a,Y_b$. The Gaussian pro-$p$ two-variable tower is common to the two twists, as the twisting characters have order two. First and second inputs at the same evaluation of the Iwasawa pairing carry opposite universal twists. In particular the second is evaluated under the group-ring involution $\iota$, and the product coefficient is the constant $W$. We use the usual Shapiro coefficient convention in which specializing the global complex gives these two deformed representations; below $\ell$ is defined as the derivative of the actual Galois action on the first input so either equivalent convention obtains the same signed equality with the chosen parameter.

Restriction and the local invariant give an isomorphism
$$
 H^2(G_{K,S},W)\ \xrightarrow{\operatorname{res}_v}\ H^2(\Phi,W)
               \ \xrightarrow{\operatorname{inv}_v}\ L.                    \tag{1}
$$
To see surjectivity onto the sum of all local $H^2$, Poitou–Tate has cokernel dual to $H^0(K,L\delta)=0$. Its kernel is dual to the everywhere locally trivial part of $H^1(G_{K,S},L\delta)$. Restricting this last group to $F$ is injective in characteristic zero, and a class locally zero above $S$ would give an additive $L$-valued character of $G_F$ unramified everywhere. The Hilbert class group is finite. The only nonzero local target is $v$: all primes over $3,73,137$ ramify in $F/K$, while at $2$ neither $D\equiv3\bmod8$ nor $-D\equiv5\bmod8$ is a square of $\mathbf Q_2$. Hence $D$ is not square in $\mathbf Q_2(i)$. At $v$ an unramified quadratic extension of $\mathbf Q_p$ contains square roots of all rational $p$-adic units. These checks and local Tate duality prove (1). Equivalently, one can take the $\delta$-component of the Hasse–Brauer sequence over $F$, where the two places over $v$ carry opposite invariants. There is no requirement for the invariant at one chosen place to vanish.

For any of the two CM coefficient lines $V$ below, including a finite Gaussian anticyclotomic twist, one has
$$
                H^1(G_{K,S},V)=H^1(G_K,V).                                  \tag{2}
$$
Indeed at each finite $\mathfrak l\notin S$ both $V$ and $V^*(1)$ are unramified, and their arithmetic Frobenius eigenvalues have complex absolute value $\sqrt{N\mathfrak l}$, unchanged by the finite-order twist. Their $H^0$ are zero, and local duality and the local Euler characteristic for $\mathfrak l\nmid p$ give $H^1(K_{\mathfrak l},V)=0$. A global continuous cocycle therefore vanishes on all inertia outside $S$ because every local coboundary does. These inertia groups and their conjugates generate the kernel of $G_K\to G_{K,S}$ as a closed normal subgroup. This proves (2) even when no finite ramification set was imposed on the cocycle in advance. The restriction of (1) to absolute global cohomology remains injective on our target, since its composite with localization at $v$ is an isomorphism.

## 2. First derivatives as a triple product

Take $G=G_{K,S}$, two one-dimensional coefficients $V_x,V_y$ of product $W$, and actual cocycles $x,y$. Let $L_t=L[t]/(t^2)$. Suppose they lift to cohomology classes over $L_t$ with first and second coefficient actions respectively $(1+t\ell(g))g$ and $(1-t\ell(g))g$ for an additive character $\ell:G\to L$. Choose inhomogeneous cocycle lifts $x+t a,y+t b$ after choosing representatives of the fixed central classes. We use $du(g,h)=gu(h)-u(gh)+u(g)$ and $(x\cup y)(g,h)=x(g)\otimes gy(h)$. Then
$$
 da=-\ell\cup x,\qquad db=\ell\cup y,\qquad
 A(g)=a(g)-\ell(g)x(g),\qquad dA=x\cup\ell .                               \tag{3}
$$
In fact $d(\ell\cdot x)=-\ell\cup x-x\cup\ell$ for the pointwise product. Expanding the cup with its actual action on the second factor, the coefficient of $t$ is precisely
$$
                         A\cup y+x\cup b.                                    \tag{4}
$$
This is the defining cocycle for the twisted triple Massey product $\langle x,\ell,y\rangle$ with $dA=x\cup\ell$ and $db=\ell\cup y$. Altering the two primitives changes its class by
$$
 H^1(G,V_x)\cup y+x\cup H^1(G,V_y)\ \subset H^2(G,W).                        \tag{5}
$$
Every such change is allowed. Thus uniqueness below is uniqueness against all genuine global degree-one cohomology classes, including absolute global classes by (2). Changes of representatives by coboundaries give the same Massey set.

The local Tate value of (4) is the first coefficient of the actual specialized big pairing with these two lifts. For clarity, at a finite group-ring quotient the pairing of two Shapiro cochains contracts a first coefficient in the group algebra against the involution on the second and multiplies the two coefficients. The coefficient at $[\gamma]$ is consequently the sum of the local pairings between components indexed by $h$ and $h\gamma$; finite Shapiro and the trace identify this with $\langle x_n,\gamma y_n\rangle$. Passing to the inverse limit gives R20 (3) with its specified descent. Specialization commutes with this cup and trace. In particular no character conductor or orbit size is divided out in passing from the group-ring pairing to (4). We always evaluate the global $H^2$ class by the same $\operatorname{inv}_v$ as R20.

## 3. The central cubic and the whole first homogeneous form

Let $s_d$ be the actual usual Selmer corank of R20. Choose any $u,w\in\mathbf Z_p$ and take the genuine one-parameter specialization
$$
       C=(1+t)^u-1,\qquad Z=(1+t)^w-1 .                                      \tag{6}
$$
Define $\ell_{u,w}$ by the linear term of the first universal Galois twist in this specialization. Thus $\ell_{u,w}=u\ell_c+w\ell_-$ for the two original normalized projection characters; any sign from using inverse Shapiro action is included in their definition. The second coefficient action is its inverse. Let $1\le j_d\le s_d-1$. In the **one-variable** global two-term complex each coordinate of the specialized cofactor column is divisible by $t^{j_d}$ by R20, which proves componentwise membership in $(C,Z)^{s_d-1}$ before specialization. Divide this column by $t^{j_d}$. Its differential is zero because $t$ is a non-zero-divisor in $L[[t]]$. Multiplication by the fixed inverse smoothing unit commutes with this operation. This produces a genuine global class in the one-parameter complex. The second column here is specialized in the same coordinates as the first before the involution in the pairing. Write $x_{u,w}^{(j_a)}$ and $y_{u,w}^{(j_b)}$ for the constant terms of the divided columns. Taking $\iota$ for the second input leaves its constant term unchanged. These definitions use no divisibility of a global class by the nonprincipal ideal $(C,Z)$.

At the central point the full relaxed $H^1$ for each of the two original coefficient lines equals its usual Selmer space by the global complex and dimension argument in R20. Therefore the localizations of the two constant terms, and of every possible change in (5), lie in the two Bloch–Kato finite lines. These annihilate one another under the local Tate pairing. By (1) the original global cup and every class in (5) vanish. The product in (4) is therefore a singleton for these global inputs, including when one of the divided columns specializes to zero.

Write $\mathcal P_{u,w}(t)$ for (6) in $\mathcal P$, and $\iota(t)=-t/(1+t)$. The local big pairing of the divided columns equals
$$
    \frac{\mathcal P_{u,w}(t)}{t^{j_a}\iota(t)^{j_b}}
        =(-1)^{j_b}(1+t)^{j_b}\frac{\mathcal P_{u,w}(t)}{t^{j_a+j_b}} .
$$
Its constant term vanishes by finite-line orthogonality. Equations (3)–(5) thus give the actual coefficient
$$
 [t^{j_a+j_b+1}]\mathcal P_{u,w}(t)
 =(-1)^{j_b}\operatorname{inv}_v
        \langle x_{u,w}^{(j_a)},\,\ell_{u,w},\,y_{u,w}^{(j_b)}\rangle.          \tag{7}
$$
In particular, with $u=1,w=0,j_a=j_b=1$,
$$
 \boxed{\ [C^3]\mathcal P(C,0)
       =-\operatorname{inv}_v\langle x_{1,0}^{(1)},\ell_c,y_{1,0}^{(1)}\rangle.\ }     \tag{8}
$$
It follows directly from R20 that nonvanishing in (8) at any applicable prime forces both $s_a=s_b=2$, hence finiteness of both usual primary groups there. In full generality let $N=s_a+s_b-1$. R20 gives no terms below total degree $N$. Take $j_d=s_d-1$ in (7). Then the left side is the initial degree-$N$ homogeneous form of the actual two-variable $\mathcal P$, evaluated at $(u,w)$, allowing this homogeneous form to be zero. Values on $N+1$ distinct slopes recover this entire form by polynomial interpolation. Formula (7) concerns the first possible order after division. Higher coefficients following a vanishing first coefficient do not acquire singleton indeterminacy from the same argument.

## 4. The first normal at finite anticyclotomic characters

At a finite anticyclotomic character $\chi$ put $1+Z=\chi(\gamma_-)$ and $C=t$. Let $x_\chi,y_{\chi^{-1}}$ be the two actual specialized global classes, including the inverse finite-character twist on the second input. The coefficient characters again multiply to $W$. The central cup at this specialization vanishes by R23 on the whole anticyclotomic axis, together with the injection in (1).

For each of these two curves its signed Rubin element is a nonzero element of the one-variable Iwasawa algebra: the signed interpolation at characters of the permitted parity and the complex nonvanishing theorem of Rohrlich give nonzero specializations. These are precisely the original units in R23, up to the stated invertible normalizations. At all but finitely many finite-order characters both $A_a(\chi)$ and $A_b(\chi^{-1})$ are nonzero by Weierstrass preparation. The local signed generator is part of a free basis and the local complex specializes to $H^1$ at these characters as in R20 and R23. Thus the two localized cofactor classes are nonzero. In each global complex a nonzero specialization of the full cofactor column implies that the $t_0$ by $t_0+1$ differential has a nonzero $t_0$-minor and has full row rank (where $t_0$ denotes the number of rows). The global relaxed $H^1$ is therefore a line generated by the original class. The differences in (5) are multiples of the central cup, which was zero. It follows for all these $\chi$, of either parity, that
$$
      Q\bigl(\chi(\gamma_-)-1\bigr)
         =\operatorname{inv}_v\langle x_\chi,\ell_c,y_{\chi^{-1}}\rangle.      \tag{9}
$$
At opposite parity these are also the finite local specializations of the elliptic units of Burungale–Kobayashi–Ota, Theorems 1.2 and 3.16; their published statement identifies the global Mordell–Weil eigenspace generator in analytic rank one. This extra interpretation is unnecessary for uniqueness in (9). Generic nonvanishing, were it established, would still allow a zero of high order at $Z=0$.

## 5. The original cross unit in the same target

In matching local orientations [R17](R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md) gives
$$
             U=R_a(\operatorname{div}R_b)=\epsilon^{-15360},
             \qquad \epsilon=514881482+2972521\sqrt D .
$$
Its conjugate under $\operatorname{Gal}(F/K)$ is its inverse, so its Kummer class gives an element $\kappa(U)\in H^1(G_{K,S},W)$, normalized by restriction to $F$ and by a place above $v$. The first obstruction to lifting it in the cyclotomic coefficient deformation $(1+t\ell_c)W$ is
$$
                   \beta_c(U)=\ell_c\cup\kappa(U)\in H^2(G_{K,S},W).          \tag{10}
$$
Indeed the coefficient of the differential of a constant lift is $\ell_c\cup\kappa(U)$. By local Kummer reciprocity its invariant is, up to the fixed reciprocity order, $\ell_c(\operatorname{rec}_v U)$. On local principal units this is a nonzero scalar multiple of $\log_p N_{\Phi/\mathbf Q_p}U$. If $(D/p)=+1$, the chosen image of $U$ belongs to $\mathbf Q_p$, and the last expression equals $2\log_p U\ne0$. The logarithm on $\mathbf Z_p^\times$ has torsion kernel and this fixed algebraic unit is not a root of unity. Consequently (10) is an explicit basis of the one-dimensional target of (8) and (9) for this density-$1/4$ class of primes. If $(D/p)=-1$, Frobenius of $\Phi/\mathbf Q_p$ inverts $U$, so (10) vanishes. The anticyclotomic Bockstein $\ell_-\cup\kappa(U)$ is instead nonzero there: the projection of the logarithm of $U$ to the trace-zero line is its full nonzero logarithm. In the first case the anticyclotomic Bockstein vanishes. Over $K$ this complementary class is the restriction, up to the sign and generator that normalize $\ell_-$, of the genuine $\mathbf Q$-valued twisted obstruction in [#17 R17](../../Astra-ShaPair-4ec5e805-20261203/results/R17-the-global-anticyclotomic-obstruction-of-the-original-cross-unit.md): $\ell_-$ descends with character $\chi_{-1}$, while the original $U$ has character $\chi_D$. For instance at $7$, the two roots of $D$ modulo $49$ are $8,41$. They give $\epsilon\equiv44,39$ with $(\epsilon^6-1)/7\equiv6,1\bmod7$ respectively. At $11$ one has $\epsilon^{12}\equiv1+44\sqrt D\bmod121$ in $\mathcal O_\Phi$. Both $7$ and $11$ are prime to $15360$. Thus the local cyclotomic Bockstein of $U$ at $7$, and its local anticyclotomic Bockstein at $11$, are units for projection characters normalized by topological generators. These unit computations concern (10) and its complementary direction alone.

There is also a concrete nonzero cyclotomic class in the second case, using a varying $p$-unit. The imaginary quadratic $k'=\mathbf Q(\sqrt{-D})$ splits at $p$. Choose $w'|p$ and $\pi$ with $(\pi)=(w')^h$, for any positive multiple $h$ of the ideal-class order. The element $\pi/\bar\pi$ of $F$ is inverted by $\operatorname{Gal}(F/K)$, so defines a class in the same $H^1$. In the embedding $k'\hookrightarrow\mathbf Q_p$ chosen by $w'$, write $\pi=p^h u$, $u\in\mathbf Z_p^\times$. Its algebraic norm is $p^h$, hence $\bar\pi=1/u$ locally. The local norm of $\pi/\bar\pi\in\mathbf Q_p^\times$ from $\Phi$ has logarithm $4\log_p u$, which is nonzero. Otherwise $u$ would be a root of unity, contradicting the fractional ideal of $\pi/p^h$ in $k'$. The Gaussian cyclotomic logarithm kills the uniformizer, proving $\ell_c\cup\kappa(\pi/\bar\pi)\ne0$. This calculation also pinpoints a difference between two global directions: the $k'$-anticyclotomic character whose restrictions to units at $w',\bar w'$ are $+\log_p,-\log_p$ has value $-2\log_p u/h\ne0$ on a local uniformizer at $w'$, by applying it to the principal idele $\pi$. Its restriction to $F$ therefore does not equal the pure Gaussian cyclotomic direction at a whole decomposition group, even when their inertia slopes agree up to sign and scale.

Knowing a nonzero element (10) or its $p$-unit variant in the same target does not compute the scalar of (8) or (9) in that basis. In particular this argument neither identifies the two elliptic-unit Massey product with a $k'$-anticyclotomic height, nor proves that the required initial coefficients are nonzero for infinitely many research primes.

**Published source.** A. Burungale, S. Kobayashi and K. Ota, *p-adic L-functions and rational points on CM elliptic curves at inert primes*, J. Inst. Math. Jussieu 23 (2024), 1417–1460, especially §§2–3 and Theorem 1.2. [DOI](https://doi.org/10.1017/S147474802300021X).

