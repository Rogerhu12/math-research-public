# Two real quadratic CM twists give a local plane test for classes on the untwisted factor

Take the split fundamental Eisenstein quotient with integral coefficient action as in [the five coefficients calculation](R2119-five-coefficients-on-the-binary-annulus-from-a-global-dyadic-pairing.md), keeping the map $\varphi$, the annulus lift $U(u)$ and the coordinatewise notation of §1 there. Write $\mathcal A$ for the abelian variety, $R=\mathcal O_{F_\lambda}$, $\varpi$ for a uniformizer, $e=v_\varpi(2)$, $\kappa=R/\varpi$, and $R_2=R/2$. Normalize $v(2)=1$. Here we impose **no** positive induction depth. We assume $a_3(f)$ is a unit at $\lambda$ and the following condition on the half-period.
$$
                \beta=U(2\Pi)=\Pi^m w,\qquad \Pi^2=-2,\qquad
                \beta=0\ \text{in the completed quotient}.           \tag{1}
$$
Here $w=\sqrt{C_0}/F(2)$, and zero means the image of the torus element in the abelian variety. This holds in particular outside the exceptional residual system of [the sign comparison](R2119-opposite-steinberg-signs-and-the-ramification-module-at-two.md). Indeed the point at $2\Pi$ is a ramification point by [the first coefficient calculation](R2119-the-first-and-fifth-binary-coefficients-from-the-trace-at-three.md), §1. For any conjugate $P^\sigma$ of this ramification point $P$, the difference $B(P^\sigma)-B(P)=3\varphi([P^\sigma-P])$ projects through the ramification module as in [the total slope bound](R2119-a-total-slope-bound-for-all-embeddings-over-a-fixed-fundamental-type.md), §§1–2. The image of this module vanishes outside the indicated system. Since $2B(P)=B(-4)$ has rational odd-order projection at the chosen factor, the two-primary projection of $B(P)$ is then rational and vanishes by $p$-inertia. This does not require a rational point of discriminant $-8$ when $p$ splits in $\mathbf Q(\sqrt{-2})$.

Choose bases of the split torus and period lines over $R$. In the completed coefficient component write $\beta=q^r$ with $q$ the period generator and $r\in R$. In the notation for rational squareclasses let
$$
                   [q]=n[-2]+a[-1]+b[5]\quad\text{over }R_2,
                  \qquad x=c_5\pmod 2,
$$
where $c_5$ is the fifth coefficient of $uF'/F$ projected to the chosen torus coordinate.

**Theorem.** There are two explicit classes in $\mathrm{Sha}(\mathcal A/\mathbf Q)[2]_\lambda$ obtained by forgetting the twisting signs of rational Kummer classes for the twists by $2$ and $3$. In the local toric Kummer space at two, identified with $R_2^3/R_2(n,a,b)$ in the order $[-2],[-1],[5]$, their images are
$$
              X_2=(r(n+b),\,ra+x,\,0),\qquad
              X_3=(r(n+a),\,0,\,rb+x).                              \tag{2}
$$
Put
$$
                         D=nx^2+r^2ab(n+a+b)\in R_2.                \tag{3}
$$
If $D\ne0$, the $R$-length of the image generated at two is at least $e(2-v(D))$. If $D$ is a unit it is the full local toric Kummer space. In particular the latter conclusion holds independently of $x$ if
$$
              \bar n=0,\qquad \bar r\bar a\bar b(\bar a+\bar b)\ne0 .
$$
More generally $v(D)$ in the lower bound can be replaced by the maximum of the truncated valuation of $r^2ab(n+a+b)+ny^2$ for $y\in R_2$ whenever that maximum is below one.

## 1. Two anti-invariant points

As in the first coefficient calculation the rational value $B(-4)$ vanishes on the completed $\lambda$-component and $U(-4)=\beta^2$. This only uses rational rank zero and absence of rational $\lambda$-primary torsion. By valuations $m=2r\operatorname{ord}_2 q$, so $m/2\equiv rn\bmod2$. Since $w=\beta(-2)^{-m/2}$ after projection, (2) of the five coefficients calculation gives
$$
                             A=ra,\qquad K_1=rb\quad\text{in }R_2.    \tag{4}
$$
A half of $m$ is used only **after** the coefficient projection. All identities involving nonlinear expressions in the Laurent coefficients below are first evaluated in integral torus coordinates.

Take $u_+=5+3\sqrt3$, $u_-=5-3\sqrt3$. The first point used is $B(R_+)$ from [the fixed quadratic logarithm](R2119-a-fixed-quadratic-cm-logarithm-reads-the-first-regular-coefficient-on-the-binary-annulus.md). Its sum with the conjugate is $-B(-4)$. The reverse point has parameter $-8/u_+=20-12\sqrt3$. The other two roots above this new three-line parameter are
$$
         v_\pm=-7+6\sqrt3\ \pm\ \frac92(\sqrt6-\sqrt2).
$$
Indeed their sum is $-14+12\sqrt3$ and their product is $-u_+$, by the cubic in the annulus calculation. They have valuation $1/4$. They give marked binary points over $M=\mathbf Q(\sqrt2,\sqrt3)$. The reverse marked vertex is defined over $\mathbf Q(\sqrt3)$ and the two remaining binary lines are distinguished over $M$ by their parameters. For instance the original three-line is transported under the binary quotients and the three parameters distinguish the three subgroups on the marked source. The $p$-marking is transported along the same isogenies as in the fixed quadratic calculation.

Write $v=v_+$ only in the formulas for these points, and take the trace of $B(P_v)$ to $\mathbf Q(\sqrt2)$ for the second point. The sum of the three $B$-images at a vertex is zero, and on lifts the corresponding product is one. Also $U(u)U(-8/u)=\beta^2$. Thus
$$
       N_{M/\mathbf Q(\sqrt3)}U(v)=U(u_+)/\beta^2,\qquad
       N_{M/\mathbf Q}U(v)=\beta^{-6}.
$$
Here and below the norms of lifts are products of their conjugate evaluations in the dyadic completions. Both points are therefore anti-invariant over their respective real quadratic fields after completion at $\lambda$. They define rational points with completed coefficients on the respective twists. The kernel of one plus conjugation commutes with flat completion of a finitely generated Mordell–Weil module.

Over the dyadic quadratic fields take toric lifts for the two points with norm exactly one by multiplying by the periods $\beta,\beta^3$ respectively. They are
$$
 \begin{aligned}
     t_3&= U(u_+)\beta=(u_+/u_-)^{m/2}\xi_3,
          &\xi_3&=F(u_+)\sqrt{C_0}/F(2)^2,\\
     t_2&= N_{M/\mathbf Q(\sqrt2)}U(v)\,\beta^3
                          =(L/L')^{m/2}\xi_2,
          &\xi_2&=N_{M/\mathbf Q(\sqrt2)}F(v)\,w^3/F(2)^2 .
 \end{aligned}                                                       \tag{5}
$$
Here $L=N_{M/\mathbf Q(\sqrt2)} v=-140-99\sqrt2$, $L'$ is its conjugate, and $LL'=-2$. For example the monomial part in the second line is $(L/4)^m\Pi^{3m}=(-L^2/2)^{m/2}$. Each $\xi_i$ has norm one already in individual integral coordinates.

## 2. The toric Kummer representatives

For $k=\mathbf Q_2(\sqrt d)$ with $d=2$ or $3$, a norm-one lift $t=W/W'$ gives a twisted toric Kummer class represented on the original two-torsion by $[N W]$. Indeed use the square root $W/\sqrt{N W}$ and the twisted action by inversion on the outer coset. This is independent of the choice of $W$ and extends by linearity to completed coefficients. Hence the two explicit powers of ratios in (5) each contribute $(m/2)[-2]$.

For $\xi_3=y_0+y_1\sqrt3$, the norm of its Hilbert 90 representative has squareclass in the span of $[-2],[5]$. By (6) of the five coefficients calculation its $[5]$ coefficient is $K_1+c_5$. Its $[-2]$ coefficient is $y_1\bmod2$, that is $A$ by (5) there. Indeed if $y_1$ is odd then $y_0$ is even and the norm $2+2y_0$ of $1+\xi_3$ has odd valuation. If $y_1$ is even we can negate $\xi_3$ so that $y_0\equiv1\bmod4$ and obtain even valuation. Negation does not change this bit since $\sqrt3$ has unit norm.

For $\xi_2=x_0+x_1\sqrt2$, the squareclass lies in the span of $[-2],[-1]$. Since $x_0^2-2x_1^2=1$, $x_0$ is odd and $x_1$ even. The two coefficients in this order are
$$
                           (x_0-1)/2,\qquad x_1/2\pmod2 .
$$
Indeed when $x_0\equiv1\bmod4$, use $2+2x_0=4(1+(x_0-1)/2)$ and $(x_0-1)/4\equiv x_1/2\bmod2$ by the norm equation. Negation adds $[-2]$ to the norm class, using $\sqrt2$ as representative for $-1$.

We compute these bits before projection. Use $A,B,C,D_4,E$ for the first five positive coefficients of $F$. With $T=-14-9\sqrt2$ let $P_0=2,P_1=T,P_j=TP_{j-1}-LP_{j-2}$ be the power sums of the two conjugates of $v$ over $\mathbf Q_2(\sqrt2)$. Negative powers in $F$ contribute zero modulo four since $v_2(8/v)=11/4$. Terms of total degree at least eight likewise vanish. Thus modulo four
$$
 N F(v)\equiv
     \sum_{0\le i\le3}a_i^2 L^i
       +\sum_{\substack{0\le i<j\\i+j<8}}a_i a_j L^i P_{j-i},
                         \qquad a_0=1 .
$$
Here $P_1,\ldots,P_7$ reduce respectively to $2-\sqrt2,2+2\sqrt2,2,0,2\sqrt2,0,0$ and $L\equiv\sqrt2\bmod4$. Using $w^3/F(2)^2\equiv1+2A\bmod4$ gives
$$
 \begin{aligned}
 x_0&\equiv1+2(C+AB),\\
 x_1&\equiv -A+A^2+2(B+E+C+AB+AC+AD_4+BC)\pmod4 .
 \end{aligned}
$$
By (3)–(4) of the five coefficients calculation, $C+AB\equiv K_1=\binom A2+B$ and $c_5\equiv E+AD_4+BC+AC+A$ modulo two. Thus the two bits for $\xi_2$ are $K_1,A+c_5$. Combining (4)–(5) proves (2).

## 3. Global conditions and length

The two twists have identical two-torsion to the original variety. Their Kummer classes on that module satisfy the original local conditions. At two they come from the split torus by §2. At infinity the twisting characters are trivial. At odd primes outside $3,p$ the Kummer classes are unramified. At $p$ there is no invariant $\lambda$-torsion even locally, by the inertia characters, so both twisted local Kummer groups vanish. At three the cohomology of this two-torsion component is zero since $a_3(f)$ is a unit. Frobenius minus one is invertible on the unramified module and the same holds for the tame contribution since three acts as one on the coefficients. Rational rank zero and the absence of rational $\lambda$-primary torsion identify the two classes with classes in the asserted Tate–Shafarevich group.

For the split torus the kernel of the map on local degree-one cohomology of the two-torsion is the line of the period, by the connecting homomorphism from the period quotient. This gives the local presentation in the theorem. The determinant with rows $(n,a,b),X_2,X_3$ is (3). For $D\ne0$, Smith reduction of any integral lift of the matrix shows that its image in $R_2^3$ has length $3e-e v(D)$. Quotienting by the period line removes at most $e$. If $D$ is a unit the image was the entire module. The last assertion of the theorem follows by taking a maximum over the finite ring.

## 4. What the quadratic refinement adds modulo the maximal ideal

In this section write $n,a,b,r,x$ for their reductions in $\kappa$. The original quadratic refinement cocycle, taken directly over $\kappa$, gives a class in the untwisted Selmer group with toric representative
$$
                           Q'=(\sqrt n,\sqrt a,\sqrt b).
$$
Indeed in the toric basis this is the square root of the period cocycle, up to a coboundary and a nonzero scalar from normalizing the basis. This follows directly from §§2–3 of [the refinement calculation](R2119-exponentially-many-classes-killed-by-two-on-a-fundamental-eisenstein-factor-and-two-twists.md). At infinity a residual unipotent matrix with nonzero upper-right entry has the refinement vector in the image of the matrix minus one, and for the identity the vector is zero. The residue field therefore needs no loss from scaling. The other local arguments apply unchanged.

Put $Q=(n,a,b)$, $u=\sqrt n$, $v=\sqrt a$, $w=\sqrt b$. Direct expansion gives
$$
 \det(Q,Q',X_2)=w(u+w)\sqrt D,\qquad
 \det(Q,Q',X_3)=v(u+v)\sqrt D .
$$
Thus for $Q\ne0$ these three constructions span the full local Kummer plane modulo $\varpi$ exactly when $D\ne0$. Independently of $c_5$, at least one local dimension is obtained whenever $Q$ is not proportional to a vector over $\mathbf F_2$. This last statement follows from $Q'$ alone. The residual conclusions use the ordinary coefficient reduction from two-torsion to $\varpi$-torsion, compatible with the Kummer maps. No condition in this test assumes a bound on the total size of the Tate–Shafarevich group.
