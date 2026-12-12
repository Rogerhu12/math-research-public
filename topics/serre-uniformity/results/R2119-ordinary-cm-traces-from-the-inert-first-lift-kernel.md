# The first lift obstruction forces ordinary CM traces through a linear discriminant range

Keep $p>37$, $H$ the Hasse invariant, $J$ the classical elliptic invariant and $f\in S_{p-1}$ as in [the elliptic-point theorem](R2119-the-first-lift-trace-kernel-vanishes-at-both-elliptic-invariants.md). Suppose $U_f=(\theta f-\partial f)/\beta$ kills every inert CM trace. Put $R=f/H\in K(J)$ for $K=\overline{\mathbf F}_p$. For $(-D/p)=1$ write
$$
                t_D(R)=\sum_{[Q]} R(J(\alpha_Q))/w_Q
$$
for the ordinary CM trace after reduction, including imprimitive forms, with the reciprocal stabilizer weights for $\mathrm{PSL}_2$. The values are defined since $p$ splits and $R$ is regular at ordinary points.

**Theorem (proved).** Under these hypotheses,
$$
                        t_D(R)=0\qquad
       \left(0<D\le4\left\lfloor\frac{p-1}{4}\right\rfloor,
                                             \quad (-D/p)=1\right).      \tag{1}
$$
This holds also for primitive traces and with $f$ replaced by any good Hecke translate. In particular this is a conclusion at split discriminants from the hypothesis solely at inert discriminants.

## 1. Two projected operators

Use the triangular operators and trace identity of §1 of the elliptic-point theorem. Write $x$ for a framed source and $y=x_C$ for the quotient by a kernel of order $n$ in the normalized frame, and $X=J(x),Y=J(y)$. The elliptic-point theorem gives
$$
                        R(0)=R(1728)=0 .                              \tag{2}
$$
In particular $f$ and $\partial f$ vanish at all supersingular elliptic points, by the product rule applied to $f=HR$.

Use the following two pairs of weights and representatives, with $r+l=p+1$. In each row the representatives associated to $a=r,l$ are $u_a G_z/\beta^{e_a}$, where $G_z=H/(J-J(z))$ for an allowed special class $z$. The numbers $c_a$ are the factors in the negative of the off-diagonal entries in (3)–(4) of the elliptic-point theorem.
$$
\begin{array}{c|ccc|ccc}
(r,l)& u_r&e_r&c_r&u_l&e_l&c_l\\\hline
(p-1,2)&1&0&-1&E_4&1&1/3\\
(4,p-3)&E_6&1&1/5&E_4 E_6/\Delta&0&-1/3 .
\end{array}                                                           \tag{3}
$$
Thus the derivative in the off-diagonal entry acts on $u_aG_z$ before dividing by $\beta^{e_a}$.

The first row and its spectral separation were verified in the elliptic-point theorem. For the second row use $V_4=S_{p+5}/\beta$ since the kernel of evaluation is $H S_6=0$, and $V_{p-3}=M_{p-3}$ since $S_4=0$ in [the complementary evaluation](R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces.md). The lower systems are all ordinary, since in weight $p-3$ a nonordinary form would have a nonordinary companion of weight six. Their ordinary inertia exponents are $\{2,5\}$. The two upper blocks have ordinary exponents $\{1,6\}$ and $\{4,3\}$, so the spectra separate as before.

In the first row the allowed special classes are the nonelliptic supersingular ones. In the second row add $1728$ if supersingular. Indeed $V_4$ excludes the elliptic class $0$ and allows $1728$. The displayed representatives are diagonal interpolation bases, since each is nonzero at its indicated class and zero at the other allowed classes. For $z=1728$ supersingular, the apparent simple pole of $G_z$ in a transverse parameter is canceled by the $E_6$ factor in each $u_a$. At infinity $G_z$ cancels the possible pole of $1/\Delta$. Write $w_x=|\operatorname{Aut}(x)|/2$ for the effective automorphism order. The normalizing factor for a basis vector at $x$, to make its value one there, is
$$
             \frac{\beta_x^{e_a}}{w_x\beta_x}
                      \left(\frac{\partial J}{u_a}\right)(x).       \tag{4}
$$
This follows by taking the first nonzero terms of $J-X$, $H$ and $u_a$. In particular at the allowed elliptic class $J-X$ has order two and $u_a$ has order one, giving the factor $1/2$ in (4).

Fix $1<n<p/4$. In the projected trace identity multiply the lower idempotent by the Hecke element of index $n$. Its two lower actions are
$$
                        n A_r(n),\qquad n^r A_l(n).
$$
The two off-diagonal entries are the previous off-diagonal entries of the idempotent times the corresponding lower action, by triangular multiplication. If $n=b^2$ remove the scalar kernel of $[b]$ by subtracting $nb^r$ times the idempotent, valid on both lower blocks since $n^r b^l=nb^r$ in $K$. Keep all other kernels, including noncyclic ones. Negate the trace identity and divide by $n$. Cyclically move each lower operator to the left of its off-diagonal term. Thus each summand for a source $x$ and kernel $C$ is read by applying the off-diagonal operator to the normalized basis vector at $x$, multiplying by $f/\beta$ at $y$, and evaluating at $y$ with factor one or $n^{r-1}$ respectively. The third term is the trace of $2(\partial f/\beta)A_r(n)$, also with any scalar kernel removed. The sum of all these terms is zero.

## 2. A meromorphic differential giving the off-diagonal terms

On the tame modular correspondence of the chosen kernels form
$$
   \Omega=R(Y)\,C(x,y)\frac{dX}{Y-X},
      \quad
   C(x,y)=c_r n^{-e_r}\frac{u_r(y)}{u_r(x)}
              +c_l n^{r-1-e_l}\frac{u_l(y)}{u_l(x)} .              \tag{5}
$$
The ratios are independent of the source frame, since the quotient frame is normalized by pullback. The correspondence can be treated as the disjoint union of its kernel types, each a tame cyclic marking after removing a full torsion subgroup. We use the sum of the residue theorems on the components. Equivalently impose fine auxiliary level three on the source and divide the sum by the common number of effective auxiliary markings. Then each source class and each geometric kernel is counted with factor $1/w_x$, also when the automorphism group acts on the kernels. This follows by counting markings before quotienting by the effective source automorphisms. All the denominators are units at $p$.

At a supersingular source with $Y\ne X$ the contribution to the projected trace is exactly the weighted residue of (5). To see this first take both classes nonelliptic. In the normalized frames $H(y)=H(x)$ as a modular identity in characteristic $p$, by naturality of the Hasse invariant under separable isogeny. In particular its special first derivative in the source frame is $\beta_x$. At $y$ only the derivative of $H$ contributes when differentiating $u_aG_x$. Formula (4) and $\beta_y=n\beta_x$ yield the corresponding term
$$
        \frac{f(y)}{w_x\beta_x(Y-X)}
           \ c_a n^{b_a-e_a}\frac{u_a(y)}{u_a(x)}\partial J(x),
             \qquad b_r=0,\quad b_l=r-1.                          \tag{6}
$$
The same computation reads the residue of (5) since $R(Y)=f(y)/H(x)$. At the allowed elliptic source the quotient $\partial J/u_a$ is regular and (4) gives exactly the required automorphism weight. At excluded elliptic sources $\partial J/u_a$ vanishes, so no residue remains. At an elliptic supersingular target the trace term is zero since $f(y)=0$ and the residue is zero by (2). No pole occurs at any ordinary point with $X\ne Y$, since the possible zeros of $u_a(x)$ are canceled by $dX$.

There is no residue at the cusps. On a Tate parameter, say the pole orders of $X,Y$ are $m,m'$ respectively. The normalized weight-four and weight-six series have unit leading coefficients there. The ratio $u_l(y)/u_l(x)$ for $u_l=E_4 E_6/\Delta$ has order $m-m'$, so after multiplication by $R(Y)$ of order at least $m'$ the order is at least $m$. The logarithmic factor $dX/(Y-X)$ has order at least $-1$. Indeed the leading terms cannot cancel for these kernels. In the standard upper triangular representatives the quotient parameter is a root of unity times a rational power of the source parameter. Equal pole orders require equal diagonal entries, and a trivial root of unity would give the excluded scalar kernel. The roots have order prime to $p$. These statements apply at every cusp by changing the source basis.

## 3. Fixed points and the comparison at a supersingular fixed point

After identifying a fixed quotient with its source let $u$ be the multiplier of the resulting endomorphism on the differential, and put
$$
               t=u^2/n .
$$
Any such endomorphism outside the scalar case has integral trace $s$ with $s^2<4n$ by positivity of the degree form on the endomorphism algebra. Its two roots are distinct modulo $p$ since $4n<p$. In particular $t\ne1$, and this holds for each identification, including after composition with an elliptic automorphism. In a transverse parameter at an elliptic fixed point of effective order $w$, the ratio of the leading terms of $Y-J(x)$ and $X-J(x)$ is $t^w$. Indeed the normalized quotient has tangent multiplier $t$ after identification, by the Serre derivative quotient rule on functions in a transverse frame or by Kodaira–Spencer. The $w$ possible tangent multipliers from effective automorphisms differ by the $w$th roots of unity. Thus $t^w\ne1$. Here $C(x,y)$ is regular since the two frame factors in each ratio have identical orders. Equation (2) then gives zero residue. At a supersingular elliptic fixed point all projected trace terms vanish as well.

For a nonelliptic fixed point write $k_i$ for the weights of the entries $u_i$ in (3), $i=r,l$. Write $C_i$ for the two values of the summands of $C$ at this point. The normalized target is the source scaled by $u$, so we obtain
$$
\begin{array}{c|cc|cc}
  (r,l)& k_r&k_l & C_r&C_l\\\hline
  (p-1,2)&0&4&-1&t^2/3\\
  (4,p-3)&6&-2&n^2t^3/5&-n^2t^{-1}/3 .
\end{array}                                                         \tag{7}
$$

Now take a nonelliptic supersingular fixed point. We compute the residue in the transverse coordinate of the Serre field, using $z$ for its Taylor parameter through order two. In this calculation put $L=\partial^2 J/(2\partial J)$, $D_i=\partial u_i/u_i$, $b=b_C$ and $C=C_r+C_l$, evaluated at the fixed point as appropriate. By $u^{p+1}=n$ we have $u^{p-1}=t^{-1}$. The Serre derivative quotient rule gives
$$
\begin{split}
  H(x)&=\beta_x z+O(z^3),\\
  f(y)&=t^{-1}f(x)+\left(\partial f(x)+\frac{b}{nt} f(x)\right)z+O(z^2),\\
  C(x,y)&=C+\sum_i C_i\left((t-1)D_i-k_i b/n\right)z+O(z^2),\\
  \frac{dX}{Y-X}
       &=\frac{dz}{(t-1)z}
              \left(1+\left((1-t)L+\frac{bt}{n(t-1)}\right)z+O(z^2)\right).
\end{split}                                                        \tag{8}
$$
For the last line the first two derivatives of $Y$ in this coordinate are $t\partial J$ and $t^2\partial^2J-2bt\partial J/n$, obtained by applying the quotient rule twice. All these computations use power series only through the orders indicated, with $2$ invertible.

From the diagonal basis in §1 the projected trace summand at this kernel equals
$$
           \frac1{\beta_x}\left(
                 2u^r\partial f+\frac{f}{t}\sum_i C_i(D_i-L)\right).
                                                                    \tag{9}
$$
For example the normalized source basis has logarithmic derivative $D_i-L$ before dividing by $\beta^{e_i}$, and evaluation of the output at the target multiplies by $u^i$ in frame weight $i$. This gives the factor $C_i/t$ since $k_i+p-1=i+e_i(p+1)$.

Subtract (9) from the residue computed with (8). The difference is
$$
          \frac{A\partial f-B\theta_* f}{\beta_x},
\qquad
  A=\frac{C}{t-1}-2u^r,\qquad
  B=\frac{C}{t-1}+\sum_i(1-k_i)C_i/t,\qquad
  \theta_*=\frac{b}{n(1-t)} .                                      \tag{10}
$$
Here $\theta_*$ is precisely the lift coordinate of the unique CM lift of this endomorphism, by its fixed-lift relation. For the two rows of (7), respectively,
$$
                       A-B=t-t^{-1},\qquad
                       A-B=n^2(t^{-2}-t^2).
$$
Both change sign under the dual endomorphism. Thus the terms $(A-B)\partial f/\beta_x$ cancel in the sum, and the remaining terms are $-B U_f$ on the fixed lifts. They sum to zero by the CM hypothesis. In detail, the supersingular fixed endomorphisms have nonsquare discriminant modulo $p$ by the residue field of the quaternionic order and the distinct roots. For fixed characteristic polynomial and choice of the differential root $u$, the value of $B$ is constant. The fixed lifts run over whole CM traces for the orders containing the order generated by the endomorphism, with the usual automorphism weights, by the fixed-lift argument in §2 of [the complementary bracket theorem](R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces.md). One may include all identifications and divide by the number of effective automorphisms. The discarded elliptic terms vanish separately by (2), including in the CM traces since $f=\partial f=0$ there. Therefore the total supersingular residue equals the projected trace, which was zero.

## 4. Two independent ordinary trace sums

Only ordinary fixed points remain. At a nonelliptic such point the residue of (5) is
$$
                              R(X)\frac{C}{t-1} .
$$
The endomorphism order has split discriminant modulo $p$. The fixed points with the weights above are the ordinary reductions of all the corresponding CM endomorphisms. Here is one justification which also specifies the multiplicities. For a chosen endomorphism the separable kernel lifts uniquely on any deformation, and the resulting self-correspondence with the chosen identification has tangent $t\ne1$. Hensel lifting on the marked deformation space gives a unique fixed lift, also after extension. Its endomorphism generates the given imaginary quadratic order. Conversely all CM classes with such a scalar give fixed lifts upon reduction. The stabilizers are preserved by fixed-lift uniqueness. This is the same proof as in the supersingular case, with split distinct roots. Equivalently one may use the ordinary canonical lift. For a given trace $s$ each CM order containing the generated order of discriminant $-(4n-s^2)$ contributes its class group, corresponding to the decomposition by imprimitive forms. Each class has both scalar roots, giving $t,t^{-1}$. Passing from endomorphisms to kernels divides by the full source automorphism order. Thus, up to the common factor $1/2$ from the central sign, one sums the contributions of both roots with weight $1/w_Q$ over the proper form classes. This counts traces of both signs, and for $s=0$ one still takes the two distinct scalars before division by the automorphism order.

Write $T=s^2/n=t+2+t^{-1}$. For the first row in (7), the sum of $C/(t-1)$ for the two roots is
$$
                      \frac{T+2}{3} .
$$
For the second row it is
$$
         n^2\left(\frac{t^2+t+1+t^{-1}+t^{-2}}5+
                        \frac{t+1+t^{-1}}3\right)
                   =n^2\frac{3T^2-4T-2}{15}.
$$
The residue theorem and the supersingular cancellation therefore give the two identities
$$
     \sum_{\substack{s\in\mathbf Z,\ s^2<4n\\ ((s^2-4n)/p)=1}}
                   P(s^2/n)\,t_{4n-s^2}(R)=0,
          \quad P(T)=T+2,\quad 3T^2-4T-2 ,                        \tag{11}
$$
where the sign condition denotes the Legendre symbol.

For $n=1$ the split traces of discriminants $-3,-4$, when present, vanish by (2). Induct on $n$ through $\lfloor(p-1)/4\rfloor$. All terms with $|s|\ge2$ in (11) vanish by the earlier steps. The two remaining possible traces have indices $4n$ and $4n-1$, with the second counted twice. The determinant of the two columns at $0$ and $1/n$ is $6(1/n)(1/n-1)$, nonzero since $1<n<p$. Thus both split traces vanish whenever present. This proves (1) because every negative discriminant has one of those two shapes. Triangular removal of square divisors gives the primitive assertion. The assertion for Hecke translates follows from stability of the lifted CM annihilator.
