# Supersingular incidences up to every fixed exponent below one half

Use the free ratios and hypotheses of [the uniform supersingular multiplicity bound](R2119-a-uniform-logarithmic-mass-bound-for-all-nonsplit-product-primes.md). Fix $1/5\le u<1/2$. Restrict to profiles with reduced binary minimum $r\asymp p^u$, with fixed implicit constants. Count pairs of such profiles and primes $q>7$, $q\ne p$ of potentially good supersingular reduction at which, at some geometric place, the polarized threefold is a product with either of the following properties.

* Some swapped free ratio has unequal valuations.
* Two vanishing free marks have different rows and different columns, in the sense of [the common valuation theorem](R2119-a-linear-common-mass-bound-for-free-marks-with-different-repeated-and-singleton-labels.md).

**Theorem (proved).** The number of pairs is $O(p^{1+u-\delta})$ for some $\delta=\delta(u)>0$. The argument is uniform in the elliptic curve. Count the profiles of the original family once per binary equivalence class, with the same original graph operator $U$ throughout. The implied constant may depend on the fixed comparison constants in $r\asymp p^u$ and on $u$. It uses the additive energy bound of Kerr, Shkredov, Shparlinski and Zaharescu for modular roots at the single prime $p$.

This extends [the short-minimum incidence theorem](R2119-power-saving-in-supersingular-incidences-for-short-binary-minima.md). We use its notation throughout. The new steps are to keep the real component of the graph condition in addition to its imaginary component, and to count variable trace congruences by their short homogeneous directions.

## 1. Parameters

Suppose there are $p^{1+u-o(1)}$ incidences. Use §1 of the short-minimum incidence theorem up to and including the box estimates following (2). Those steps require only $0<u<1/2$. Indeed $q=p^{1-o(1)}$ gives $q>8p/r$, the fixed projection criterion used there. All remaining identities are exact. Keep (1) and (2) of that theorem as our formulas (1) and (2). One additional observation is that $c=\det Q/q$ is a rational square. If the direct sum of the two orthogonal lattices has index $I$ in the quaternion order and the centralizer has index parameter $j=[\mathcal O\cap\mathbf Q(\Pi):\mathbf Z[\Pi]]$, then
$$
                  (q/j^2)\det Q=I^2q^2/16,
                  \qquad c=(Ij/4)^2 .
$$
As there, $I,j$ are bounded powers of two.

Set
$$
          b_0=\min(2u,(1+u)/2),\qquad
          \omega=a-b_0=\max(1/2-u,u/2),\qquad
          \nu=2b_0-2u .
$$
For any subset of $p^{u-o(1)}$ roots their sumset has size at least $p^{b_0-o(1)}$. This is Cauchy–Schwarz and Kerr–Shkredov–Shparlinski–Zaharescu, [Energy bounds for modular roots and their applications](https://doi.org/10.1017/S1474748023000397), J. Inst. Math. Jussieu 24 (2025), Theorem 1.1, giving energy $\ll N^{2+o(1)}(1+N^{3/2}/\sqrt p)$ for roots of a fixed multiple of $[1,N]$. Here $N\asymp p^u$, so the energy is $\lesssim p^{4u-b_0}$.

## 2. A common progression with small loss

Use §2 of the short-minimum theorem with $\rho=10^{-4}(1/2-u)$ and $\varepsilon=\rho/1000$. In the plane case the nonzero kernel vectors have scaled length $>p^\rho$. In the line case the side is $p^{a+\rho+o(1)}$ and the minimum kernel length is $p^{1-a-\rho+o(1)}$, again sufficient. The same progression argument has the following parameters. A tuple retaining $p^{u-o(1)}$ roots now has common progression size $p^{b+o(1)}$ with $b_0\le b\le a+\rho$, by the preceding energy estimate and lattice packing. No other change is needed in choosing the anchor and steps. In detail the telescoping argument uses only $0\le b\le1$, and the determinant argument only that both kernel exponents exceed $e=\varepsilon/(j+1)$ for anchor length $j$. Thus $p^{1-o(1)}$ extension primes retain $p^{u-o(1)}$ common roots each. For step residues $t_i$, weights $N_i$, $B=\prod N_i$, we get
$$
 B\ge p^{b-4\varepsilon-o(1)},\qquad
 \det L_t=p/B,\quad \lambda_1(L_t)\gg1,\qquad
 d_0\le p^{e+o(1)}.                                             \tag{3}
$$
Here $L_t$ is the relation lattice scaled by $1/N_i$, and $d_0$ is the extension denominator. In each extension the lifts of $d_0t_i$ have weighted row lengths bounded by the corresponding side radii times $p^{2e+o(1)}$.

## 3. Counting possible planes

In this section allow losses $p^{O(\varepsilon)}$ only for the explicitly bounded changes of side lengths, indices and $B$ above. We spell out the powers in the final estimates.

We first record two simple facts.

* If $C\in\mathbf F_p$ satisfies $rC\equiv rl-sd_1\bmod p$ for $p^{u-o(1)}$ choices of $r$ and the corresponding bounded data of (1), it admits a rational representative with denominator $\lesssim1$ and numerator $\lesssim p^{1/2}$. Indeed the lattice of $(r,z)$ with $z\equiv 2Cr\bmod p$ has $p^{u-o(1)}$ distinct points in a box of side lengths $\lesssim p^u,p^{1/2+u}$. Its determinant is $p$. A rank-two intersection with this box would give $\lesssim p^{2u-1/2}$ points by successive minima, impossible since $u<1/2$. In rank one the line generator in the lattice has nonzero first coordinate $\lesssim 1$ in absolute value and second coordinate $\lesssim p^{1/2}$, by dividing the coordinate bounds by the number of points. Their ratio gives the claimed lift of $2C$. The same lifting conclusion holds for the difference of two right sides.
* At any one prime, $p^{u-o(1)}$ profiles cannot have their actual vectors $\gamma_1$ in a single rational line. Write $R$ for the real-component functional of $\gamma\mapsto\gamma U$, so that the coefficient of $\Pi$ is $(k/2)\ell$. The graph equation gives
$$
 \gamma_1 U=-\kappa_1d_1-\kappa_2(l+(k/2)\Pi),\qquad
 \kappa_1/\kappa_2=-s/r,\qquad
 R(\gamma_1)/\ell(\gamma_1)=l-s d_1/r\pmod p .
$$
On this line the last ratio is a constant $C$ because the vectors lie in the box of §1 and $\ell(\gamma_1)\ne0$. Lift it by the first fact. Then $r C=rl-s d_1$ holds exactly over $\mathbf Q$, since $u<1/2$. The ratio $d_1/r$ has denominator dividing $2\operatorname{den}(C)\gcd(r,s)\lesssim1$. Fix a common ratio $t_0=d_1/r$ by pigeonholing. The identity
$$
         r Q[\gamma_1]=n d_1(r-d_1)-(r l-s d_1)^2-r^2 q k^2/4
$$
from (1) gives $Q[\gamma_1]=r(n t_0(1-t_0)-C^2-qk^2/4)$. All the remaining minima $r$ have a common squarefree part, because $Q$ restricted to the line is a fixed positive multiple of a square. This allows only $O(p^{u/2})$ minima, a contradiction.

Apply these facts to the $d$ selected steps and their lifts on each extension. If a full $p^{1-o(1)}$ extensions have linearly independent lifts in the two-dimensional space, keep those. Otherwise, for $p^{1-o(1)}$ extensions the selected lifts span a rational line, since each step has nonzero residue. Each such extension has $p^{u-o(1)}$ common incident roots with actual vector outside this line by the second fact. Fix a single such root for $p^{1-o(1)}$ extensions by averaging and append it as one more step with $N_{d+1}=1$. Its actual lift multiplied by $d_0$ supplies the extra column, so the two-coordinate lifts now span the plane. The lower bound on the minimum of $L_t$ persists because the new coordinate is an integer without scaling.

We thus have independent integer rows $x,y$, of weighted lengths $\lesssim Xp^{2e},Yp^{2e}$ in the coordinates scaled by $N_i$. Their plane $W$ has primitive orthogonal lattice $K=W^\perp\cap\mathbf Z^d\subset L_t$ in the reciprocal scaling, with determinant
$$
                  1\ll h\lesssim p^{a+4e}/B=:H_0
$$
by the primitive orthogonal lattice formula. In the $N_i$ scaling the primitive plane lattice has determinant $Bh$, bounded by the area of the two rows. This identity follows by applying Hodge duality to the exterior product of an integral lattice basis, since the minors of a primitive basis are coprime. In particular the rows remain independent modulo $p$: every two-by-two minor has absolute value $\lesssim p^{a+4e}<p$. For each pair the two coefficients of $\ell$ are therefore determined modulo $p$ once $d_0$ is known.

We can now apply exactly the dual rank-two lattice and shear count in §3 of the short-minimum theorem, from its bound on the number of $K$ of given determinant through its transport of $Q$. These steps use only (3), $a+4e<1$, $2e<\rho$ and $X\ge Y$. In particular the dual second length is $\ll p^{2e-\rho+o(1)}$, the number of possibilities for $K$ with $h\le h_*$ is $\lesssim h_*^2$, and the number of row pairs modulo intervals of $O(X/Y)$ shears for each $K$ is $\lesssim(p^{a+4e}/(Bh))^2$. Multiplying, summing dyadically and including $d_0$, we obtain at most
$$
                   p^{2a-2b+20\varepsilon+o(1)}                   \tag{4}
$$
representative pairs with denominators. The transported $Q$ have entries bounded by $p^{s_0},p^{1/2},p^{1-s_0}$ up to $p^{o(1)}$, since $X/Y=p^{1/2-s_0+o(1)}$. The adjugate congruence (2) still holds, since the coordinate change has determinant one.

### The real component and a pencil of matrices of rank one

By (4) we can fix a representative, $d_0$, $c$ and $k$, retaining a set of at least
$$
              p^{1-2a+2b-20\varepsilon-o(1)}
                            \ge p^{\nu-20\varepsilon-o(1)}
$$
distinct primes, each with $p^{u-o(1)}$ common incidences with the anchor. Write $Q_q$ for the transported matrix at each prime. We have a single functional $\ell$ modulo $p$. Every nonzero integral kernel vector still has scaled length at least $p^{\rho-o(1)}$, because the inverse shear changes lengths by a factor at most $p^{o(1)}$. Thus for any profile common to two of these primes, the sign-normalized vector $\gamma=\pm\gamma_1$ is identical in both transported bases, since $\ell(\gamma)=t_r$ and its scaled length is at most $p^{o(1)}$.

Write $R_q$ for the real-component row of $\gamma\mapsto\gamma U$, so the coefficient of $\Pi$ is $(k/2)\ell$. Put $J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. Modulo $p$,
$$
   R_q^t R_q+(qk^2/4)\ell^t\ell=-\delta_0 Q_q,\qquad
   R_q=A\ell\operatorname{adj}(Q_q)J,\qquad A=\pm k/(2\sqrt c).
$$
Indeed the first equation comes from the norm. It makes $R_q$ and $\ell$ orthogonal for the inverse form. The second follows by evaluating on $J\ell^t$, using (2). The rational number $A$ has numerator and denominator $\lesssim1$ by the square assertion for $c$. Keep a single sign. Choose one base prime $q_0$ so that at least $p^{\nu-20\varepsilon-o(1)}$ of the primes have $p^{u-o(1)}$ profiles in common with it. This follows by Cauchy–Schwarz over the at most $p^{u+o(1)}$ profiles. By (2),
$$
 \ell\operatorname{adj}(Q_q-Q_{q_0})J=\sigma_q\ell\pmod p
$$
for a scalar $\sigma_q$. Indeed the adjugate is linear in dimension two and the left side kills $J\ell^t$. For any common profile,
$$
       r A\sigma_q\equiv (rl-s d_1)-(rl_0-s d_{1,0})\pmod p .
$$
By the first fact of §3 and the height of $A$, the scalar $\sigma_q$ therefore admits a rational representative of denominator $\lesssim 1$ and numerator $\lesssim p^{1/2}$. Take these rational representatives from now on. We may keep a common positive denominator $D_0\lesssim1$, still with at least $p^{\nu-20\varepsilon-o(1)}$ primes.

For every common profile the congruence above is now an exact equality over $\mathbf Q$ since $1/2+u<1$ and the denominators are $\lesssim 1$. Fix one profile common to $q_0$ and at least $p^{\nu-20\varepsilon-o(1)}$ primes by averaging. The possible $d_1$ for that profile lie in a single residue class modulo $r/\gcd(r,2D_0\operatorname{den}(A)s)$, by the exact equality. This modulus is $r p^{-o(1)}$ since $(r,s)\mid2$. As $d_1\le r$ we may fix $d_1$ by pigeonholing, retaining the same lower bound for the prime count. For any two of these primes $q,q'$ we have
$$
             l_q-l_{q'}=A(\sigma_q-\sigma_{q'}).
$$
The same vector $\gamma$ works over all of them.

Take an integer $D=2D_0$. Partition the possible triples of entries of $D Q_q$ and the coordinate $D\sigma_q$ into boxes of respective side lengths
$$
     p^{s_0}/20,\quad \sqrt p/20,\quad p^{1-s_0}/20,\quad\sqrt p/20 .
$$
These are $p^{o(1)}$ boxes by the entry bounds. Keep one of largest size. For any two entries let $\Delta Q=Q_q-Q_{q'}$, $\tau=\sigma_q-\sigma_{q'}$. The integral matrix
$$
       D(\operatorname{adj}(\Delta Q)J-\tau I)
$$
is killed on the left by $\ell$ modulo $p$. Its determinant $D^2(\det\Delta Q+\tau^2)$ is strictly smaller than $p$ in absolute value by the box bounds and hence zero.

Fix $q_*$ in this box. Denote by $B_q$ the displayed matrix with $q'=q_*$. These matrices are distinct because the trace determines $\tau$ and $\det Q_q=cq$. They and their pairwise differences have rank at most one over $\mathbf Q$. We show that all their columns lie in a single rational line. All first columns lie in a common line modulo $p$, and their pairwise determinants have absolute value strictly below $p$ since the two entry bounds are $\sqrt p/10$ and $p^{s_0}/20$ with $s_0\le1/2$. If some first column is nonzero, all nonzero first columns thus span a single rational line. The rank condition puts the corresponding second columns on this line. For matrices with zero first column, apply the rank condition to their difference with a matrix with nonzero first column.

It remains to handle the case where every first column is zero. Then
$$
                \Delta Q=\begin{pmatrix}0&-\tau\\-\tau&z'\end{pmatrix}.
$$
The norm identity obtained from (1) for the common profile gives
$$
   r Q_q[\gamma]=n d_1(r-d_1)-(r l_q-s d_1)^2-r^2 A^2 \det Q_q .
$$
Subtract the equation for $q_*$. The quadratic terms cancel by $\det\Delta Q+\tau^2=0$, leaving
$$
 \Delta Q[\gamma]+2A(r l_*-s d_1)\tau
             +r A^2\operatorname{tr}(\operatorname{adj}(Q_{q_*})\Delta Q)=0 .
$$
Here the coefficient of $z'$ is $\gamma_y^2+rA^2(Q_{q_*})_{11}>0$. Thus $z'$ is a fixed rational multiple of $\tau$, and all the matrices have their columns in a common rational line in this case too.

Choose an integral primitive column $w$ spanning that line. Then $\ell w=0$ modulo $p$ since some nonzero matrix entry has absolute value below $p$. Thus $L=\max(|w_1|/X,|w_2|/Y)\ge p^{\rho-o(1)}$. Write $B_q=w(c_1,c_2)$ with integer $c_i$. Comparing the entry bounds in each column with $X,Y$ gives
$$
            |c_1|\lesssim p^{(s_0-u)/2}/L,\qquad
            |c_2|\lesssim p^{(1-s_0-u)/2}/L .
$$
The resulting count is $\lesssim p^{(1-u)/2-\rho}$, since $0\le s_0\le1/2$ and $L\ge p^{\rho-o(1)}$. We have $\nu=\min(2u,1-u)\ge(1-u)/2$ and $20\varepsilon<\rho$. This contradicts the lower bound $p^{\nu-20\varepsilon-o(1)}$ for the distinct primes throughout our range of $u$.

## 4. Counting lines by the projection trace

In the line case use §2 directly. Each extension prime gives an integer row of lifts of $d_0t_i$, of weighted length at most $p^{a+\rho+2e+o(1)}$. For each such row $z$, the vector $z/p$ belongs to $L_t^*$ in the $N_i$ scaling, because the row is proportional to $(t_i)$ modulo $p$. If there are two independent rows, the dual minima estimate in §3 bounds their total number, including nonprimitive multiples, by
$$
       \lesssim(p/B)(p^{a+\rho+2e}/p)^2
                \lesssim p^{2a-1-b_0+2\rho+8\varepsilon}.
$$
If all rows are proportional the primitive row has length $\gg B$, by the primitive orthogonal formula and the minimum bound for $L_t$. Indeed each row is smaller than $p$ in every entry so dividing by its content preserves proportionality modulo $p$. There are then at most $\lesssim p^{a-b_0+\rho+6\varepsilon}$ rows. Since $a<1$, the rows and denominators $d_0$ together cost at most $\lesssim p^{\omega+2\rho+10\varepsilon}$ possibilities. They determine $\eta$ modulo $p$.

On every extension there are still $p^{u-o(1)}$ incidences with
$$
                         |z_1|\ge p^{b_0-\rho}.                    \tag{5}
$$
Indeed roots failing this condition have sumset contained in the image of an interval of length $O(p^{b_0-\rho})$ under multiplication by $\eta$, and so number at most $p^{u-\rho/4+o(1)}$ by Cauchy–Schwarz and the energy bound.

By averaging choose one fixed $r$, and then one fixed profile in its $p^{o(1)}$ possibilities, with $p^{1-o(1)}$ extensions still incident. For a fixed row and $d_0$, the residue of $D$ is fixed, nonzero. Moreover $z_1$ is fixed up to sign since $|z_1|<p/2$, and $z_2$ has at most $p^{\rho+o(1)}$ choices. To see the latter assertion the graph gives
$$
 (z_1,z_2)\equiv \tau k(\kappa_2,-\kappa_1)\pmod p,
        \qquad ZZ^t\equiv-D M\pmod p,
        \qquad Z=(z_1,z_2)^t .
$$
Here $\tau$ is the scalar in $\beta=\tau U$ modulo $p$. The congruence of matrices also follows directly from the adjugate identity. The first coordinate does not vanish modulo $p$.

Fix these data. The next argument counts integer lifts of $D$ and the possible binary Gram matrices $S$. It will bound the number of primes by (1). For the alternating form on the two-dimensional anticommuting space given by the $\Pi$ coefficient of $2\gamma\gamma'^*$, its value on $\gamma_1,\gamma_2$ is $mk$, since $\gamma_1\gamma_2^*=m f_1^*f_2$. The two-dimensional determinant identity yields
$$
              z_2\gamma_1-z_1\gamma_2=-mk\beta.
$$
Taking norms and dividing by $m$ gives $d_1z_2^2-2lz_1z_2+d_2z_1^2=mD$. Thus the integral positive matrix
$$
      K=\frac{DM+ZZ^t}{p}=\begin{pmatrix}X_1&Y_1\\Y_1&Z_1\end{pmatrix}
$$
satisfies
$$
                X_1 d_2-2Y_1 l+Z_1 d_1=2D.                       \tag{6}
$$
This uses $n=2p$ in (1). We also have, with $J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$,
$$
      \det K=D T,\quad T=\frac{nD+\operatorname{adj}(M)[Z]}{p^2},
      \qquad 2K=T M-LL^t,\quad L=MJZ/p .
$$
Both $T$ and $L$ are integral since $p\nmid D$ and $ZZ^t\equiv-DM\bmod p$. In fact
$$
        1\le T\lesssim D/p,\qquad  p^{1-o(1)}\le D\lesssim p^{1+u+2\rho}.
$$
Indeed $z_i^2\le 4\deg\beta\,d_i m/q$, $m\le n$, and $d_1\le r,d_2\le t$, imply $\operatorname{adj}(M)[Z]\lesssim D p$, since $rt\ll p$ and $q=p^{1-o(1)}$. The upper bound on $D$ follows from the line construction.

Take a dyadic range $D=p^{1+v+o(1)}$, $0\le v\le u+2\rho$. For each value of $D$, count the pairs of integers $(d_1,2l)$ in the box of radii $\ll(p^u,\sqrt p)$ satisfying
$$
                  Z_1d_1-Y_1(2l)\equiv 2D\pmod{X_1}.
$$
The remaining $d_2$ is determined by (6), so $\det S$ leaves only $p^{o(1)}$ possibilities for the prime $q$ by (1). We have $X_1\ge Dr/p\gg p^{u+v-o(1)}$. Also $T\lesssim p^v$ is injective as $D$ varies with $Z$ fixed. Write $h_0=\gcd(X_1,Y_1,Z_1)$. The homogeneous congruence lattice in these two coordinates has determinant $X_1/h_0$.

If the lattice in the doubled box has rank two, the number of pairs is
$$
                    \ll p^{u+1/2}\frac{h_0}{X_1}.
$$
For any solvable choice $h_0$ divides $2D$ and $2T$. For the second divisibility, the identity $2K=TM-LL^t$ gives $TM\equiv LL^t\bmod h_0$. At any prime $\ell$ with $v_\ell(h_0)>v_\ell(T)$ the minimum valuation of the entries of $LL^t$ equals $v_\ell(T)$ because $M$ is primitive. Dividing both matrices by $\ell^{v_\ell(T)}$ and taking determinants bounds $v_\ell(h_0)-v_\ell(T)$ by $v_\ell(2p)$, with $p\nmid h_0$ since $h_0\mid2D$. Thus $h_0\mid2T$, and $h_0\mid2 L_i^2$ for both $i$. At least one $L_i$ is nonzero and $L$ is fixed. Hence the sum of $h_0$ over $D$ is $\lesssim p^v$, by summing $\gcd(T,L_i^2)$ using the divisor bound. The total rank-two contribution is therefore $\lesssim p^{1/2}$.

If the lattice in the doubled box has rank zero, there is at most one solution per $D$. In rank one let $(d,j)$ be a primitive generator on the line in the homogeneous lattice. Group $D$ according to a dyadic number of solutions $N\ge2$. Then
$$
     |d|\ll p^u/N,\quad |j|\ll p^{1/2}/N,\qquad
     X_1\mid (rZ_1-tX_1)d-(rY_1-sX_1)j.                           \tag{7}
$$
The divisibility follows from the homogeneous congruence. Crucially the right side depends only on $d,j$, since its two coefficients are $(rz_2^2-tz_1^2)/p$ and $(rz_1z_2-sz_1^2)/p$, independent of $D$.

When the right side is nonzero, each $(d,j)$ gives at most $p^{o(1)}$ possible $X_1$ and hence $D$. Counting the vectors of (7), and also using the trivial number of $D$ in the dyadic range with its prescribed residue modulo $p$, the total number of solutions is
$$
       \lesssim \min\big(p^vN,\ p^{u+1/2}/N+p^{1/2}\big)
          \lesssim p^{1/2}+p^{(v+u+1/2)/2}.
$$
Here the axis terms account for a vector with one zero entry.

Suppose the right side in (7) vanishes. If $L_1=0$ then $2X_1=Tr$, $2Y_1=Ts$. The coefficient of $d$ in (7) is nonzero by $rt-s^2=2p$, so $d=0$. The congruence $X_1\mid Y_1j$ gives $r\mid sj$, hence $|j|\ge r/2$ and $N\ll p^{1/2-u}$. This contributes $\lesssim p^{1/2+2\rho}$.

If $L_1\ne0$, then $d\ne0$. Write $z_i=Gz_i'$ with $G$ the positive gcd. The vanishing in (7) implies $z_1'\mid rd$, by coprimality of $z_1',z_2'$. Since $p\nmid G$, the relation $G(sz_1'-rz_2')=pL_1$ also gives $G\mid L_1$ and $\gcd(r,z_1')\mid L_1/G$. Thus by (5),
$$
          |d|\ge |z_1|/|L_1|\ge p^{b_0-u-2\rho-o(1)} ,
$$
where $|L_1|\lesssim p^{u+\rho}$ follows from $|z_2|\lesssim p^{1+\rho}$ and the bound on $z_1$. Hence $N\lesssim p^{2u-b_0+2\rho}$ and the total contribution is $\lesssim p^{3u-b_0+4\rho}$.

Summing the dyadic bounds and allowing the choices of row, $d_0$ and $z_2$, the number of extension primes is at most
$$
   \lesssim p^{\omega+8\rho+10\varepsilon}
       \left(p^{1/2}+p^{u+1/4}+p^{3u-b_0}\right).
$$
For $u\le1/3$ the three exponents before losses are $1-u,3/4,1/2$. For $1/3\le u<1/2$ they are $1/2+u/2,1/4+3u/2,3u-1/2$. All remain strictly below one after the stated losses. This contradicts the required $p^{1-o(1)}$ extensions and proves the claim.

## 5. Height consequence

For every $1/4<u<1/2$, all three conclusions of [the nearly full height theorem](R2119-nearly-full-height-for-every-distinct-row-and-column-quotient-even-at-linear-height.md) now hold with some $\eta(u)>0$. Indeed the family there still has $p^{u+o(1)}$ members by the short-minimum construction. The incidence estimate just proved gives the same exceptional count $O_u(p^{u-\delta/2})$ for the cutoff $p^{1-\delta/2}$. Every other estimate in its proof uses only the power lower bound for $r$, the divisor bound for small period parameters, and $u<1/2$. Thus both each discarded mass and each relative height error have a power saving even in families of size $p^{1/2-\epsilon+o(1)}$ for arbitrarily small fixed $\epsilon>0$. The endpoint $r\asymp\sqrt p$ remains outside this conclusion.
