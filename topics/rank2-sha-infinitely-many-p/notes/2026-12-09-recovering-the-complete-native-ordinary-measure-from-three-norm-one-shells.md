# Recovering the complete native ordinary measure from three norm-one shells

Let $f$ denote the rational definite weight-two vector of $E:y^2=x^3+225$, and $W(a,b)=f((a+jb)_{\rm old}^{-1})$ its original quaternionic table with all twelve generators per right ideal. Use the prime $\pi$ above a sufficiently large ordinary split prime $p$ on the full old normal ray of [the norm-one sphere calculation](2026-12-09-the-norm-one-logarithm-in-the-original-ordinary-sphere-and-its-fixed-norm-nineteen-coefficient.md). Thus $p=\pi\bar\pi$ and multiplication by either generator is trivial on the whole finite old table, including after taking powers and conjugating. More explicitly $W(a\pi^t,b\pi^t)$ is the old value after left multiplication of the inverse argument by $\pi_{\rm old}^{-t}$; the full normal congruence used here fixes the finite table under **left** translation as well. The same holds for $\bar\pi$. Write $\alpha$ for the ordinary unit root, $\Theta_f$ for the bounded principal measure with its terminal and parent evaluations, and $\langle\cdot\rangle$ for projection of a $p$-adic unit onto its principal part. Use the first coordinate divided by the second for a slope.

For every $s\ge0$ set $\Gamma_s=(1+p\mathbf Z_p)/(1+p^{s+1}\mathbf Z_p)$. At the positive depth $j$, sum only over $Na+Nb=p^j$ with $p\nmid NaNb$, and put
$$
  h=\frac{a\bar b}{\bar a b},\qquad r=\frac{Na}{Nb},\qquad
  E_{j,s}=\sum W(a,b)[\langle h\rangle^{1/2}]\in\mathbf Q_p[\Gamma_s],
  \qquad H_j=\sum W(a,b)\bigl(\log_p h\bigr)^2 .
$$
The square root is the unique one in the principal units. These are genuine norm-one angular elements of $K^\times$ with the original finite old markings. If $\Theta_{f,s}$ is the full image of the native measure in the finite group ring, then for every $n\ge s+2$,
$$
 12\alpha^n(\alpha-1)\Theta_{f,s}
      = E_{n+1,s}+(1-p/\alpha)E_{n,s}-(p/\alpha)E_{n-1,s}.           \tag{1}
$$
This is exact in characteristic zero. The logarithmic quadratic coefficient has the sharper bound, valid at every $n\ge2$,
$$
 48\alpha^n(\alpha-1)\int\log_p(t)^2\,d\Theta_f(t)
     \equiv H_{n+1}+(1-p/\alpha)H_n-(p/\alpha)H_{n-1}
                                                   \pmod {p^{n+1}} . \tag{2}
$$
In particular its first digit after the mandatory division by $p^2$ uses just $(H_3+H_2)/p^2\bmod p$. The factor $48\alpha^n(\alpha-1)$ is a unit at all sufficiently large split primes. Indeed $E$ has a rational point of order three $(0,15)$, so $a_p\equiv p+1\equiv2\bmod3$ at good split primes. If $\alpha\equiv1\bmod p$ then $a_p\equiv1\bmod p$ and the Hasse bound gives $a_p=1$ for large $p$, inconsistent with this congruence. As usual, finitely many primes dividing the chosen rational table scale are excluded. In the binomial-coordinate normalization the native mass and linear coefficient vanish; the second coefficient equals this log-squared moment divided by $2\log_p(\gamma)^2$ for the chosen principal generator $\gamma$. In particular the original usual primary finiteness criterion has the same coefficient here.

## Removing all common right factors in the two columns

A primitive image lattice at depth $n$ on a unit slope has twelve quaternion generators of norm $p^n$. If the first column $(a,b)$ generates it, both entries are units. If the second column $(-\bar b,\bar a)$ generates it, the same is true for that column. A column not generating this cyclic line has both entries nonunits. They cannot both fail to generate. Choose the first column when both generate, and otherwise choose the generating one. This chooses an actual algebraic unit lift of every slope for every generator. Different generators of the same lattice may supply different lifts, all in the same residue slope modulo $p^n$.

Remove the highest common right factor $\pi^t$ or $\bar\pi^t$ of $a+jb$ when one column does not generate. In fact right multiplication by a scalar of $K$ multiplies $a,b$ by that same scalar, and its conjugate acts on the two conjugate entries. After division the column formerly generating still consists of units, and the other now contains a unit entry. The lower norm is $p^{n-t}$. If $n-t\ge1$, the two columns are proportional modulo $p$ to the same unit-slope line, so the other entry is also a unit. If $t=n$, the remaining quaternion has norm one, hence lies on a coordinate axis, which cannot give the required unit slope. Conversely from every quaternion of norm $p^j$ with both columns units, $1\le j<n$, right multiplication by $\pi^{n-j}$ or $\bar\pi^{n-j}$ gives the two possibilities in the original shell. The old weights of both lifts were fixed above.

Let $B_{j,s}^+$ be the sum on this both-unit lower shell using the group element $[\langle a/b\rangle]$, and $B_{j,s}^-$ the analogous sum for $[\langle-\bar b/\bar a\rangle]$. The principal slopes can be written $\langle h\rangle^{1/2}\langle r\rangle^{1/2}$ and $\langle h\rangle^{1/2}\langle r\rangle^{-1/2}$. The total $D_{n,s}$ of the chosen generator lifts at depth $n$ is therefore
$$
 D_{n,s}=B_{n,s}^++\sum_{j<n,\;j\ge1}(B_{j,s}^++B_{j,s}^-),
 \qquad D_{n+1,s}-D_{n,s}=B_{n+1,s}^++B_{n,s}^- .
$$
On the both-unit shell at $j$ one has $r=-1+p^j/Nb$, so $\langle r\rangle=1$ in $\Gamma_s$ as soon as $j\ge s+1$. Both $B_{j,s}^\pm$ then equal $E_{j,s}$.

When $n\ge s+2$, the test for every class of $\Gamma_s$ is constant on the parent as well as the terminal ball. Summing the defining edge distribution gives the exact equality $12\alpha^n\Theta_{f,s}=D_{n,s}-(p/\alpha)D_{n-1,s}$. Indeed each parent in the unit annulus has $p$ children, and all twelve generator evaluations equal the function value at the corresponding vertex. Subtract this equality at $n$ from that at $n+1$ and use the difference of the $D$'s. The smallest remaining both-unit depth is $n-1\ge s+1$. This proves (1). The use of a square root in the angular coordinate has kept each finite character in its true ordering.

## Precision of the divided second moment at the boundary depth

For exact squared logarithms write $D_n$ for the sum over the same chosen lifts with weights $W$. Put $R_j=\sum W(\log_p r)^2$ on the both-unit shell at $j$. It belongs to $p^{2j}\mathbf Z_p$. On the generic part at fixed depth simultaneous conjugation fixes $W,r$ and inverts $h$, so the cross term $\sum W\log_p r\log_p h$ is zero. On the two lifted parts it already cancels between the two columns. Thus
$$
       D_n=\tfrac14(H_n+R_n)+\tfrac12\sum_{j<n,\;j\ge1}(H_j+R_j),
       \qquad 4(D_{n+1}-D_n)=H_{n+1}+H_n+R_{n+1}+R_n.              \tag{3}
$$

Two $p$-adic unit lifts agreeing modulo $p^n$ have squared logarithms congruent modulo $p^{n+1}$, since a unit logarithm belongs to $p\mathbf Z_p$. Bounded integral measure allows the replacement of the moment by the depth-$n$ terminal and parent sum at this precision. For the parent term one needs the same precision for the *sum* over its children. Represent the parent by a unit $t$ and take child lifts $t+k p^{n-1}$ for $0\le k<p$. The linear coefficient in the Taylor expansion of $\log_p(t+x)^2$ at $x=0$ is $2\log_p(t)/t\in p\mathbf Z_p$ and the quadratic coefficient is $(1-\log_p(t))/t^2\in\mathbf Z_p$. The extra factor $p\mid\sum k$ in the linear term and $p\mid\sum k^2$ in the quadratic term suffice: even at $n=2$ the second error has valuation $2n-2+1=n+1$. Terms of degree at least three contribute nothing modulo $p^{n+1}$ for $p>5$: modulo that precision one may expand $\log(1+x/t)$ just through degree two, since $v_p((x/t)^i/i)\ge3(n-1)$ for $i\ge3$ and $p>5$. The same conclusion holds for arbitrary chosen child lifts by the initial lift bound. It follows that
$$
   12\alpha^n\int\log_p(t)^2\,d\Theta_f(t)
         \equiv D_n-(p/\alpha)D_{n-1}\pmod {p^{n+1}}.
$$
Subtract this at $n$ from its version at $n+1$ and insert (3). All remaining radial terms vanish at the common precision, including $(p/\alpha)R_{n-1}$, whose valuation is at least $2n-1\ge n+1$. This gives (2).

The same native norm-one kernel has the independent fixed reading $-72W(\delta,4)\log_p(\lambda_7/\bar\lambda_7)^2$ on the unmarked shell of norm nineteen, with nonzero rational coefficient as proved in the cited calculation. Equations (1) and (2) remove the radial correction at all depths. Nonvanishing on the fixed shell still has to be connected to the moving difference in (2) in order to prove the assertion at infinitely many study primes.