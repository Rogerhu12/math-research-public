# An explicit incidence saving by the large Fourier spectrum

Take the same hypotheses, notation and two types of supersingular incidence as in [the extended skew incidence theorem](R2119-a-rank-one-pencil-and-supersingular-incidences-up-to-every-fixed-exponent-below-one-half.md). Formulas (1) and (2) there are those of [the original incidence estimates](R2119-power-saving-in-supersingular-incidences-for-short-binary-minima.md). The following proof in the upper part of that range does not use the long common tuple. It uses triples of frequencies.

**Theorem (proved).** Fix $1/3\le u<1/2$, put $h=1/2-u$ and $\delta=h/500$. The number of pairs is
$$
                            O(p^{1+u-\delta}).
$$
The constants are uniform in the elliptic curve.

## 1. Sizes and spectra

Suppose there are at least $p^{1+u-\delta}$ pairs along a sequence. We use $\lesssim$ up to $p^{o(1)}$ and write $\gtrsim$ for its reverse. Each of the $\lesssim p^u$ minima has at most $p^{o(1)}$ profiles. As in §1 of the skew incidence theorem we have $q<2p$. Discard $q<p^{1-2\delta}$ and the primes of degree less than $p^{u-2\delta}$. This deletes $\lesssim p^{1+u-2\delta}$ pairs. We keep $\gtrsim p^{1-\delta}$ primes. The fixed independent row argument there applies since $q>8p/r$. In (1) now $0<|k|\ll p^\delta$. Keep a single signed $k$ at each prime, with $\gtrsim p^{u-3\delta}$ incident profiles.

The norm form $Q$ again has determinant $cq$ with $c$ from a finite set of positive rational squares, and (2) holds with the same fixed graph constant $\delta_0$. Use a reduced basis and pigeonhole dyadic sizes, passing to a subsequence. Write $Q_{11}=p^{s_0+o(1)}$, $0\le s_0\le1/2$. Thus $p^{1-s_0-2\delta-o(1)}\le Q_{22}\lesssim p^{1-s_0}$. To have the same box at every prime set
$$
    x=(1+u-s_0)/2,\quad y=(u+s_0)/2,\quad
    X=p^{x+\delta+o(1)},\quad Y=p^{y+\delta+o(1)},\qquad X\ge Y .
$$
Here $x+y=1-h$ and $y\ge h$ since $u\ge1/3$. Take the harmless subpolynomial factors large enough to contain all signed lifts of $\gamma_1$ in their boxes. Their scaled length uses the maximum of the two coordinates divided by $X,Y$.

Let $\rho=20\delta=h/25$. If the scaled minimum of $\ker(\ell\bmod p)$ in $\mathbf Z^2$ exceeds $p^\rho$, use the plane progression of (2) with side radii $X,Y$. Otherwise use the line construction of §2 of the original incidence estimates, with primitive kernel element $\beta$ of degree $\lesssim p^{1+u+2\rho+2\delta}$. Its notation gives
$$
 D=k^2\deg\beta\lesssim p^{1+u+2\rho+4\delta},\qquad
 |z_1|\lesssim p^{1-h+\rho+2\delta},\qquad |z_2|\lesssim p^{1+\rho+2\delta}.
$$
In this case the roots are in the progression $\eta z$ with side radius $H=p^{1-h+\rho+2\delta+o(1)}$, where $\eta=1/(\tau k)$ as there. Keep a case with $\gtrsim p^{1-\delta}$ primes.

Write $T$ for the set of one chosen root of $\delta_0 r$ for each of the minima under consideration. Put
$$
   b_0=(1+u)/2,\qquad \omega=u/2,\qquad 1-b_0=h+\omega .
$$
By the modular root energy estimate of Kerr, Shkredov, Shparlinski and Zaharescu used in §1 of the extended theorem, the additive energy of $T$ is $\lesssim p^{4u-b_0}$. With unnormalized Fourier transform on $\mathbf F_p$, the set
$$
      \mathcal S=\{\xi:|\widehat{1_T}(\xi)|\ge p^{u-4\delta}\}
$$
therefore has cardinality $\lesssim p^{h+\omega+16\delta}$ by the fourth moment.

For either progression with coefficient row $a=(a_i)$ and side radii $H_i$, define
$$
   \mathcal B=\{\xi\in\mathbf F_p:|a_i\xi|_p\le p/(100H_i)\text{ for all }i\},
$$
with $|\cdot|_p$ here denoting least absolute residue. Then
$$
        \#\big((\mathcal B-\mathcal B)\cap\mathcal S\big)
                  \gtrsim p^{-3\delta}\#\mathcal B .                 \tag{A}
$$
Indeed $|\mathcal B-\mathcal B|\ll|\mathcal B|$ by packing the lattice of lifted residues in a fixed dimensional box. For every incident root $t$ the phases $e_p(\xi t)$ for $\xi\in\mathcal B$ have real part at least $1/2$. Thus
$$
  p^{u-3\delta-o(1)}|\mathcal B|^2
  \ll\sum_{t\in T}\left|\sum_{\xi\in\mathcal B}e_p(\xi t)\right|^2
  \le |\mathcal B|\sum_{\xi\in\mathcal B-\mathcal B}|\widehat{1_T}(\xi)|.
$$
The frequencies outside $\mathcal S$ contribute a smaller order, and (A) follows using $|T|\lesssim p^u$.

## 2. Three frequencies determine few planes

For a plane prime the integral representatives $v=(v_1,v_2)^t$ of $\ell^t\xi$ lie in
$$
         \Lambda=\{v\in\mathbf Z^2:v\bmod p\in\mathbf F_p\ell^t\}.
$$
This has determinant $p$, and scaled determinant $p^{-h+2\delta+o(1)}$ when multiplying coordinates by $X/p,Y/p$. Its first scaled minimum is $\gg p^{-h+2\delta+\rho-o(1)}$, since rotating any such vector through a right angle gives a vector in the kernel of $\ell$ and the two lengths differ by the factor $p/(XY)$. Hence its second scaled minimum is $\lesssim p^{-\rho}$ by Minkowski. In particular $|\mathcal B|\asymp p^2/(pXY)=p^{h-2\delta+o(1)}$. By (A) there are $\gtrsim p^{h-5\delta}$ distinct nonzero vectors in the scaled unit ball representing frequencies of $\mathcal S$.

We may select $\gtrsim p^{3h-15\delta}$ ordered triples of those vectors $v_1,v_2,v_3$ with the following properties, where $e=5\delta$.

* The absolute determinant of the first two vectors in scaled coordinates is at least $p^{-2e}$.
* Their three columns generate a subgroup of $\Lambda$ of index at most $p^{2e}$.

Here is the selection argument. In a reduced basis of the scaled lattice, the two coordinate radii are $H_1',H_2'$ comparable to the inverse successive minima, both at least $p^{\rho-o(1)}$, with product $p^{h-2\delta+o(1)}$. Exclude zero and vectors of content at least $p^e$ in this basis. Summation over common divisors $d\ge p^e$ costs
$$
   \lesssim H_1'H_2' p^{-e}+H_1'+H_2'
$$
vectors by counting the two nonzero coordinates and the two axes. Also exclude the ball of radius $p^{-e}$ for the first vector. For each remaining first vector, the second vectors violating the determinant condition are in a strip of width $O(p^{-e})$. The ball and strip exclusions both cost $\lesssim H_1'H_2' p^{-e}$ points by covering with fundamental domains of diameter $\lesssim p^{-\rho}$. These exclusions are negligible since $e>3\delta$.

Divide the first vector by its content to obtain a primitive vector $v$. In lattice coordinates let $m=\det(v,v_2)\ne0$. For each divisor $d\ge p^e$ of $|m|$, exclude $v_3$ for which $d\mid\det(v,v_3)$. This is an index-$d$ sublattice by primitivity. It contributes $\lesssim H_1'H_2'/d+H_1'+H_2'$ points by successive minima, using the last two terms if the box has rank at most one in this sublattice. The divisor bound shows this exclusion is again negligible. The gcd of the two determinants using $v$ is then below $p^e$, which after restoring the content gives the claimed index bound by the minors formula.

Fix a frequency triple $(\xi_1,\xi_2,\xi_3)$ arising from this selection, and consider all two-by-three matrices $V$ of corresponding columns. The two rows have lengths $\ll p/X,p/Y$ and reduce to multiples of the frequency triple. Any determinant of three rows taken from two such matrices is divisible by $p^2$, whereas its size is
$$
       \ll (p/X)(p/Y)^2=p^{2+h-y-3\delta+o(1)}=o(p^2).
$$
Thus all the matrices have one rational row plane. The integral lattice of that plane has determinant at least $p^{h-2\delta-4e-o(1)}$. Indeed the area of the two rows is at least $p^{1+h-2\delta-2e-o(1)}$ by the selected minor, and the gcd of all minors is at most $p^{1+2e}$ by the index bound. The sublattice of rows reducing to multiples of the frequency triple has index $p$ since the plane lattice is primitive and some row has nonzero reduction. Write $D'$ for its determinant.

There are $\lesssim p^{8e}$ possibilities for row pairs up to adding $O(X/Y)$ multiples of the short row to the long one. In fact the short and long radii are $Y'=O(p/X),X'=O(p/Y)$, and the count is $\ll (X'Y'/D')^2$ by the shear argument of §3 in the two incidence theorems. Explicitly, if the smaller ball contains two independent vectors this is the direct lattice point bound. Otherwise letting $L$ be the first minimum, the smaller ball has $O(Y'/L)$ choices and the doubled larger ball $O(X'^2/D')$ choices. Divide by $\asymp X'/Y'$ consecutive shears in each interval meeting the box and use $D'/L\ll X'$. One nonzero frequency determines the coefficient row from the pair. The induced shear in the original domain changes the first coordinate by $O(X/Y)$ times the second, exactly the bounded type used there.

Summing over triples in $\mathcal S$ and using the number of good triples per prime shows that at most
$$
   \lesssim p^{3(h+\omega+16\delta)-3h+15\delta+8e}
            =p^{3\omega+103\delta}
$$
representative classes are needed in the following counting sense. The shear intervals may vary with the triple. Count incidences of prime and good triple, then fix one triple and one interval therein by averaging. This directly yields $\gtrsim p^{1-3\omega-104\delta}$ primes with a single transported row $\ell$. Fixing $c,k$ and the sign in the real component formula still leaves $\gtrsim p^{1-3\omega-105\delta}$ primes.

## 3. Losses in the rank-one argument

We detail the changes in the pencil calculation of §3 of the skew incidence theorem. Shears preserve the kernel minimum up to a constant, and $X/Y=p^{1/2-s_0+o(1)}$. Thus transported $Q_q$ have the same entry bounds there, and for each common profile the transported signed vector $\gamma$ is the same. Fix a base prime by Cauchy–Schwarz. At least $\gtrsim p^{1-3\omega-111\delta}$ primes have $\gtrsim p^{u-6\delta}$ profiles in common with the base, because each list has size $\gtrsim p^{u-3\delta}$ in a universe of size $\lesssim p^u$.

The real component multiplier is $A=\pm k/(2\sqrt c)$ and the congruence is
$$
   r A\sigma_q\equiv(rl-sd_1)-(r l_0-sd_{1,0})\pmod p .
$$
The rank-two bound $\lesssim p^{2u-1/2}=p^{u-h+o(1)}$ in the determinant-$p$ lattice is impossible. Consequently $A\sigma_q$ has a rational lift with denominator $\lesssim p^{6\delta}$ and numerator $\lesssim p^{1/2+6\delta}$. The representative of $\sigma_q$ itself can have denominator $D_0\lesssim p^{7\delta}$ and numerator $\lesssim p^{1/2+6\delta}$. The congruence is exact over the rationals since $h>7\delta$. Fix the common denominator, a common profile with the base, and $d_1$ on that profile. These cost successively $\lesssim p^{7\delta},p^{6\delta},p^{7\delta}$ by the same congruence and $(r,s)\mid2$. Thus $\gtrsim p^{1-3\omega-131\delta}$ primes remain.

After multiplying by $2D_0$, partition into the four-coordinate partition of §3 there. The three matrix coordinates cost together $\lesssim p^{21\delta}$ boxes. The scalar coordinate costs $\lesssim p^{13\delta}$ even using the crude bound on the numerator before scaling. Therefore $\gtrsim p^{1-3\omega-165\delta}$ distinct matrices remain. The exact rank-one calculation now applies unchanged. Their common primitive column has scaled length $\gg p^\rho$ and the comparison of the two column bounds with $X,Y$ still gives at most $\lesssim p^{(1-u)/2}$ matrices. This contradicts
$$
           1-3\omega-(1-u)/2=h>165\delta .
$$

## 4. A multiplicative moment for the line directions

Put $t=h-\rho-2\delta$. For $x=\eta^{-1}$, (A) gives at least $\gtrsim p^{t-3\delta}$ elements in $\mathcal S$ of the form $x m$ with $0<|m|\ll p^{t+o(1)}$. Let $\mathcal X$ be the set of these directions and $I$ that interval of nonzero multipliers. If $j=\lfloor1/t\rfloor$, then
$$
           E_\times(\mathcal X,I)\lesssim p^t|\mathcal X|^{1+1/j}.
$$
Indeed for unnormalized multiplicative transforms the average of $|\widehat{1_I}|^{2j}$ over all characters is at most $p^{jt+o(1)}$, since products of $j$ integers in this interval have absolute value at most $p^{1+o(1)}$ and the number representing any one residue is at most $p^{o(1)}$ by the divisor bound. Hölder's inequality, the supremum bound and Parseval for $\mathcal X$ prove the claim. Cauchy–Schwarz on the incidences gives
$$
     |\mathcal X|^2 p^{2t-6\delta-o(1)}
                   \le |\mathcal S| E_\times(\mathcal X,I).
$$
Consequently $|\mathcal X|\lesssim p^{\omega+h/2}$, since
$$
   \frac{\omega+\rho+24\delta}{1-1/j}
      \le(\omega+\rho+24\delta)(1+h/(1-2h))
      \le\omega+h/2 ,
$$
using $h\le1/6$, $\omega\le1/4$.

On each prime the cutoff $|z_1|\ge p^{b_0-16\delta}$ leaves $\gtrsim p^{u-3\delta}$ profiles, by the same interval and additive energy argument as (5) of the skew incidence theorem. The excluded roots number $\lesssim p^{u-4\delta}$. Fix a common profile for $\gtrsim p^{1-4\delta}$ primes by averaging. The direction determines the residue of $D$ and the two lifts $z_1,z_2$ up to signs and $\lesssim p^{\rho+2\delta}$ choices for the second lift. Allow another $\lesssim p^\delta$ for $k$.

Finally apply the integer trace count (6)–(7) of the skew incidence theorem. To check all losses, in its notation the present bounds are $T\lesssim D p^{-1+2\delta}$ and $D=p^{1+v+o(1)}$, $-2\delta\le v\le u+2\rho+4\delta$. We have $X_1\gtrsim p^{u+v}$ and $\sum_D h_0\lesssim p^{v+2\delta}$ for the rank-two count since $T$ is injective and $h_0\mid 2\gcd(T,L_i^2)$ for a nonzero fixed $L_i$. Thus rank two contributes $\lesssim p^{1/2+2\delta}$. There are at most $\lesssim p^{u+2\rho+4\delta}$ possible $D$. The nonzero divisor in (7) therefore gives $\lesssim p^{1/2}+p^{u+1/4+\rho+2\delta}$. For the vanishing divisor and $L_1=0$ the count is $\lesssim p^{1/2+2\rho+4\delta}$. Otherwise
$$
       |d|\ge |z_1|/|L_1|\gtrsim p^{b_0-u-\rho-18\delta},
$$
giving $\lesssim p^{3u-b_0+3\rho+22\delta}$ solutions. In total, the number of primes is
$$
     \lesssim p^{\omega+h/2+4\rho+25\delta}
                 \big(p^{1/2}+p^{u+1/4}+p^{3u-b_0}\big).
$$
The largest exponent after adding $\omega$ to the three inside the parentheses is $1-3h/2$ for $1/3\le u<1/2$. This is incompatible with $\gtrsim p^{1-4\delta}$ primes and proves the claim.


**Consequence for the evaluations.** For $1/3\le u<1/2$ one can take $\eta=(1/2-u)/1500$ in all three estimates of [the nearly full height theorem](R2119-nearly-full-height-for-every-distinct-row-and-column-quotient-even-at-linear-height.md) extended in §5 of the extended skew incidence theorem. Indeed the prime-count cutoff there costs $\delta/2$ in the exponent, logarithms are absorbed by decreasing to $\delta/3$, and the other losses $u/8$ and $u/2$ allow this exponent. This is a saving for every fixed $u$ in the stated interval. Uniformity as $u$ varies with $p$ does not follow from the subpower estimates here.
