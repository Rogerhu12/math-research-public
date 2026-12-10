# R57.380. Two scalar averages, short labels and an absolute denominator for the third Honda coefficient

Let $E:y^2=x^3-Dx$, $D=d^2$, where $d=137$ or $219$. Use the actual marked Robert unit of R306 and the original usual Selmer group. Let $p$ be sufficiently large, good and inert in $\mathbf Q(i)$. Put $q=p^2$, $N=q-1$, $T=(0,0)$, and $\omega=dx/(2y)$. Use a fixed embedding of the old data into a perfect residue field $k$. We distinguish arithmetic $p$-Frobenius from the degree-$q$ Frobenius of the reduction of $E$.

Take the strict Honda parameter $Z$ of R299, R312 and R368. If the Néron logarithm is $z=b\ell(Z)$, use $X=\bar b Z$ on reduction, where $\bar b\in\mathbf F_q^\times$ is the reduction of the unit $b$, not its complex conjugate. Thus $dX=\omega$, the Teichmüller endomorphisms act linearly on $X$, and the $q$-power endomorphism is $[-p]$. Throughout the proof expressions $B(aX)$ with $a\in\mathbf F_q^\times$ mean linear substitution in this formal parameter. We will realize the required jets by actual algebraic endomorphisms separately.

Write $B\omega$ for the quartic component of the Néron logarithmic differential of the complete Robert unit, in the normalization in which the function $B$ is invariant under $[i]$. R312 (2)–(3) identifies it with the actual conductor sum and smoothing. If $B_a=\sum_Q a_Q L_Q$ is the unsmoothed first row of R294, then this component has the form
$$
 B(P)=k_0\{c^2 B_a(P)-c B_a([c]P)\}.
$$
Here $c$ is the fixed smoothing integer, $c=1\bmod f$, $f=8d$. In the standard unsmoothed logarithm convention $k_0=f$; a fixed power of the unit multiplies $k_0$ by that power. The sign and common factor can instead be kept simply by using the residues of the given $B\omega$. The operation taking this quartic component preserves every coefficient of degree $0\bmod4$ of the original differential. In particular $B(O)=0$, $B\omega$ has only simple poles at fixed old torsion, and
$$
 C_j^X=[X^{jN}]B(X)
$$
is the published $C_j$ divided by the single frame factor $\bar b$, when the latter denotes the coefficient of $d\log G/dZ$. Indeed $d\log G=B(X)dX$ on this component and $\bar b^{jN}=1$. R365 gives $C_1^X=C_2^X=0$. R366 proves that nonzero original $\mathrm{Sha}[p]$ forces $C_3^X=0$, as well as two further coefficients. No converse involving $C_3^X$ is assumed.

## Calculation in the scalar direction

Let $r$ be the rational primitive of session 6d21 R1 in the normalization of R299 and R303: $dr=\omega$, $r(O)=0$, $[i]^*r=ir$, and $r$ has its only pole, of order $p$, at $T$. Let $u\in\mathbf F_p^\times$ be its specified leading constant. Thus $r(T+P)=u^{-1} t^{-p}+t+O(t^{3p})$ for $t=r(P)$, by $r(T+P)-r(P)=-(y/x)^p/u$. In the strict coordinate put $X=r+\Phi^p$, with $\Phi$ here expanded in $X$. This equality follows from $dX=dr$ in characteristic $p$; the quartic types give $\Phi=O(X^3)$ and every exponent of $\Phi$ is $3\bmod4$.

For a Gaussian integer $\theta$ prime to $p$, define the following scalar average in $k$:
$$
 T_\theta=\frac1{p-1}\sum_{v\in\mathbf F_p^\times}
 \operatorname {Res}_{O}
   \frac{r(X)^2 B((\theta\bmod p)vX)\,dX}{r(X)^{3q}}.
 \tag{1}
$$
The denominator can be replaced by $X^{3q}$ in this residue since $r/X=1+O(X^{3p-1})$, and $q(3p-1)>3q$. Equivalently the denominator is $r([-p]P)^3$ because $r$ has coefficients in $\mathbf F_p$.

Write $y_\theta=\theta^{p-1}=\overline\theta/\theta\bmod p$, with the bar here meaning ordinary Gaussian conjugation. The exact answer is
$$
 T_\theta=C_3^X-\frac D{u^2} y_\theta^2 [X^{2p-2}]B(X).
 \tag{2}
$$
In fact the scalar average retains only exponents $j=0\bmod(p-1)$ of $B$. In $r^2=X^2-2X\Phi^p+\Phi^{2p}$, the first term pairs with $j=3N$. An exponent $1+pk$ from the middle term requires $k=1+s(p-1)$. The lower cutoff $k\ge3$, quartic condition $k=3\bmod4$, and upper cutoff $1+pk\le3q-1$ leave only $s=1,3$, giving $j=2N,2(p-1)$. An exponent $pk$ of the final term instead requires $k=2+s(p-1)$, $k\ge6$, $k=2\bmod4$. Only $s=2$ survives and it gives $j=N$. The two established lower zeros remove the $j=N,2N$ contributions.

We calculate the remaining coefficient including its sign. With $x_T(P)=x(P+T)$, the divided derivative calculation of R299 gives
$$
 d\Phi=(x_T/u+\kappa X^{p-1})\,dX\quad
       \text{through the coefficient of } X^{3p-3};
 \tag{3}
$$
the value of the Honda frame constant $\kappa$ is immaterial here. For clarity, the required extra precision follows from the same computation, rather than an extrapolation of its stated cutoff. Write $\delta=d/\omega$ and $V=\delta^p/p$ on integral lifts, reduced modulo $p$. It is well defined on reductions since $\delta^p=0\bmod p$. R299 gives $Vr=x_T^p/u$; the multinomial expansion gives $V(h^p)=-(\delta h)^p$. For the strict Honda logarithm $\ell(Z)=Z-Z^q/p+Z^{q^2}/p^2-\cdots$, the next term after degree $q$ and all its first $p$ derivatives start beyond degree $3q-3p$. In $\delta^p Z^q/p^2$ the intermediate partitions with $1<k<p$ carry an additional $p$ besides the factor $(q)_k$. The $k=1$ term vanishes on reduction by $\delta^p Z=0\bmod p$, and the $k=p$ term has $(q)_p/p^2=-1\bmod p$. The reduced first derivative $\delta Z$ is constant. Thus $VX$ is a constant times $-X^{q-p}$ through degree $3q-3p$. Apply $V$ to $X-r=\Phi^p$, using actual lifts differing by $p$ times an integral function, and take $p$-th roots. This proves (3). The coefficient of $x_T/u$ uses the same Néron normalization as $Vr$.

Let ${\cal C}$ be Cartier, and put $g={\cal C}(r^2x_T\omega)/\omega$. Its only possible pole is at $T$. A triple pole is excluded by the quartic action: the required input exponent $-2p-1$ does not occur. There is no simple residue, also by the residue theorem. The double pole coefficient is the $p$-th root of
$$
 u^{-2}[t^{p-1}]x(t)+2/u=1/u.
$$
Here ${\cal C}(x\omega)=-u\omega$, by R299 and translation, hence $[t^{p-1}]x(t)=-u$. The quartic character of $g$ is $-1$; the only such function in $L(2T)$ is a multiple of $x_T$, and the principal coefficient fixes $g=x_T/u$. Cartier at the origin then gives $[t^{3p-3}]x_T=(-D/u)^p=-D/u$, since $x_T=-D/x=-Dt^2+O(t^6)$. Using $X=t+O(t^{3p})$ gives the same coefficient in $X$. Equation (3) now yields
$$
 [X^{3p-2}]\Phi=\frac{-D}{u^2(3p-2)}=\frac{D}{2u^2}.
$$
The contribution from $-2X\Phi^p$ at $s=3$ is consequently $-D/u^2$, proving (2).

Set $\lambda_d=-(D/u^2)[X^{2p-2}]B(X)$. This is a known nonzero quantity at all sufficiently large inert study primes. The exact marked-moment calculation accompanying R294 gives $[X^{2p-2}]B_a=-J_{d,1}/u$, where $J_{137,1}=256$ and $J_{219,1}=4096$. The coefficient agrees with the additive one at this precision by R299; the nonintegral Honda logarithm first contributes at $q>2p-2$. In the smoothed convention above this gives
$$
 \lambda_d=k_0(c^2-c)\,D J_{d,1}/u^3\bmod p.
$$
Indeed $[c]X=cX+O(X^q)$ on reduction and $c^{2p-2}=1\bmod p$. With $\theta=1,1+i$ the two values of $y_\theta^2$ are $+1,-1$. Therefore
$$
 C_3^X=(T_1+T_{1+i})/2,\qquad
 (T_1-T_{1+i})/2=\lambda_d\ne0 .
 \tag{4}
$$
This reduces the full $p^2-1$ element projector for this reading to two scalar averages of $p-1$ terms. In particular nonzero residual Sha forces the *specified* pair $T_1=\lambda_d,\ T_{1+i}=-\lambda_d$. The always nonzero difference is compatible with that alternative.

## Each summand on the fixed old divisor

There is also a finite Cartier description of each term of (1) that avoids evaluating a pole of order $p$ in characteristic zero. Suppose $\gamma\in\mathbf Z[i]$ represents the Teichmüller lift of $(\theta\bmod p)v$ modulo $p^2$. The automorphism in (1) agrees with $[\gamma]$ through the entire range needed: $[p^2]X$ starts at degree $q^2$, larger than $3q$. For $\theta=1$ one can use ordinary integers $\gamma$; for $\theta=1+i$ one can use $(1+i)k$ with rational integers $k$. Indeed $(1+i)/\omega(1+i)$ is invariant under Gaussian conjugation in the unramified quadratic local field, as $(1+i)/(1-i)=i$ is already Teichmüller. The integer factors can be chosen $O_f(p^2)$ in magnitude and coprime to any prescribed fixed old integer prime to $p$. Write $S_\gamma$ for the corresponding summand before the average.

Write $b_Q=\operatorname {Res}_{-Q}(B\omega)$ on the actual finite polar divisor, including the smoothing preimages and their signed residues. The resulting identity at the fixed study place is
$$
 S_\gamma=\frac1{\gamma}\sum_Q b_Q
      \sum_{[\gamma]P=-Q} r(P)^2\,y([-p]P)
 =\frac1{\gamma u^2}\sum_Q b_Q
      \sum_{[\gamma]P=-Q} e_{T+\sigma P}^{\,2}\,y([-p]P)\pmod{\mathfrak p}.
 \tag{5}
$$
Here $\sigma$ is the arithmetic Frobenius at the chosen place in a normal old and $\gamma$-division field, $e_A=\zeta(A)-\bar A/\mathcal A$ is the algebraic completed torsion value, and the rightmost sum is reduced in that place. In the left equality all entries are already reduced; $\gamma$ denotes its residue. The inverse $\gamma$ occurs because we insert $B([\gamma]P)\omega$, equal to $\gamma^{-1}[\gamma]^*(B\omega)$. The argument $[-p]P$ comes from the square of the study Frobenius, not its first power.

In fact consider $g_2={\cal C}^2(r^2 B([\gamma]P)\omega)/\omega$. The double Cartier leaves at most a simple pole over $T$, since the input pole order is at most $2p$; its possible residue is zero by quartic symmetry at $T$. At the old preimages the pole is simple and its residual coefficient is $(r(P)^2b_Q/\gamma)^{1/q}$. The sum of all these residues is zero. The chord functions $L_{-P}=e_{-P}+(y-y(-P))/(x-x(-P))$ have residue $+1$ at $P$ and $-1$ at $O$. Matching principal parts therefore determines $g_2$ up to an additive constant by a linear combination of the $L_{-P}$. Its quadratic coefficient uses $[r^2]L_{-P}=y(P)$, from the Laurent expansions at $O$. On the other hand $([r^2]g_2)^q=[r^{3q-1}]r^2 B([\gamma]P)=S_\gamma$. Finally $y(P)^q=y([-p]P)$ at these inert primes. This proves the first equality.

For the second, the torsion identity of 6d21 R1 and R299 extends to all the indicated prime-to-$p$ preimages. One can check the extension directly. On prime-to-$p$ torsion away from $T$ put $h(P)=u r(P)-e_{T+P}^p$ after reduction. The completed zeta addition law shows that $e_{T+P+W}-e_{T+P}-e_{T+W}$, as a function of $P$ for generic prime-to-$p$ $W$, is algebraic and elliptic, with its only poles simple at $T-W,T$ of residues $+1,-1$. Its $p$-th power has the same principal parts as $u(r(P+W)-r(P)-r(W))$; evaluating at $P=O$ fixes the constant, since $e_T=0$. Thus $h(P+W)=h(P)+h(W)$ whenever all points avoid the exceptional marks. For any $P\ne T$ of order $n$ prime to $p$, take an auxiliary prime-to-$p$ point $W$ whose coset by $\langle P\rangle$ avoids them. Telescoping gives $nh(P)=0$, hence $h(P)=0$. The torsion values used here are integral at this place: multiplication by the prime-to-$p$ order and the torsion zeta addition formula, equivalently the normalized logarithmic derivative of its torsion function as in R299, compute $e_A$ integrally for a point reducing away from $O$. These descriptions also give Galois covariance. Therefore $e_{T+P}^p=e_{T+\sigma P}\bmod\mathfrak p$. This proves (5) and accounts for every old residue.

## Two ordinary short lifts suffice for every label

In fact we can replace the $O(p^2)$ Teichmüller representatives in (5) by two representatives of size at most $\sqrt2\,p$ and give all coefficients in the interpolation. Write $S(\gamma)$ for the left-hand residue in (1) with $B([\gamma]X)$ in place of the linear substitution. Formula (5) applies verbatim: its proof for the actual endomorphism did not use a lift condition beyond $\gamma\not\equiv0\bmod p$. Common factors with the fixed conductor are harmless. The preimages are distinct for each pole because the multiplication is separable, and $T$ never belongs to them because $[\gamma]T$ is a two-torsion point, while all poles of $B$ have order as torsion points greater than two.

For $\theta=1,1+i$ and $1\le v<p$, take the Teichmüller unit
$a_*=\omega_p(\theta v)\in\mathbf Z_{p^2}^\times$, where the subscript denotes the lifted character on $\mathbf F_q^\times$. Put
$$
 \xi=a_*/\theta\in\mathbf Z_p^\times,\qquad
 \eta_{\theta,v}=(\xi-v)/p\bmod p.
$$
Rationality over $\mathbf Z_p$ follows from the conjugation computation above. Thus one may compute $\xi$ modulo $p^2$ as $(\theta v)^q/\theta$, without choosing any root. Let $a$ be the reduction of $a_*$. With $k=v+pj$ the substitution is
$$
 [\theta k]X=aX+\theta(\eta_{\theta,v}-j)X^q\bmod X^{3q}.
$$

Indeed the Honda law modulo $p$ adds $aX$ and the series for $[p\theta(j-\eta_{\theta,v})]X$, whose indicated first term follows from $[-p]X=X^q$. For this second series the next possible term has degree $q^2$, by the Teichmüller expansion of its endomorphism. The formal law $F(U,V)$ has no nonlinear terms of degree one through $p-1$ in $V$: $dX$ is invariant in the reduction so $\partial_V F=1$. Hence its mixed terms have order at least $pq>3q$. These assertions hold also for a linear change of the strict parameter by an element of $\mathbf F_q^\times$.

Consequently for $u'=\theta(\eta_{\theta,v}-j)$ the coefficient is
$$
 S(\theta k)=[X^{3q-1}]r^2 B(aX)
 +u'[X^{2q-1}]r^2 B'(aX)
 +\tfrac12(u')^2[X^{q-1}]r^2 B''(aX).
$$
At exponent $q-1$ a total derivative has zero coefficient. Integrate twice by parts using $r'=1$ to identify the last coefficient before the scalar with $2a^{-2}[X^{q-1}]B(aX)=2a^{-2} C_1^X=0$. We may therefore interpolate affinely in $j$ at $0,-1$, to obtain the exact formula
$$
 T_\theta=\frac1{p-1}\sum_{v=1}^{p-1}
 \left\{(1+\eta_{\theta,v})S(\theta v)
       -\eta_{\theta,v}S(\theta(v-p))\right\}.                    \tag{6}
$$

In fact $S(-\gamma)=S(\gamma)$ by evenness and $\eta_{\theta,p-v}=-1-\eta_{\theta,v}$, so one may also use $2\sum_v (1+\eta_{\theta,v})S(\theta v)/(p-1)$. More generally, **any** two integers $k_1,k_2\equiv v\bmod p$ distinct modulo $p^2$ suffice. Use the two coefficients
$$
       \frac{k_2-\xi}{k_2-k_1},\qquad\frac{\xi-k_1}{k_2-k_1}
$$
after cancelling $p$ and reducing at $p$. This freedom concerns the actual Cartier sums with their indicated Frobenius, not just a formal lift of the final answer.

## A common absolute denominator

Let $A_{\theta k}$ denote the characteristic-zero expression on the right in (5) **without** $u^{-2}$, for either $\theta$. It is integral at the chosen study place. For any common positive multiple $m$ of the nonzero absolute labels $|k|$, there is a fixed integer $C>0$ depending only on the old data such that
$$
                         C m^8 A_{\theta k}
           \quad\text{is an algebraic integer}.                     \tag{7}
$$
In particular this controls all places in the compositum, independently of the selected study Frobenius. We include a direct proof to account for the division points at primes dividing $m$.

Normalize $v_\ell(\ell)=1$ over any finite prime. For a nonzero torsion point $U$ on the integral short model, $v_\ell(x(U))\ge-2,\ v_\ell(y(U))\ge-3$. Indeed if the first fails, $t=-x/y$ has valuation greater than one, and the integral formal group's logarithm is injective there: its linear term dominates since its term of degree $j>1$ has coefficient of valuation at least $-v_\ell(j)$, by integration of the invariant differential. This proof also applies at bad primes. The second assertion follows from the equation. At good primes not dividing the order the coordinates are integral, by injectivity of prime-to-$\ell$ reduction.


If $U$ has order $n\ge2$, the completed zeta addition law from $U$ to $(n-1)U$ gives $-n e_U$ as the sum of the $n-2$ chord or tangent slopes. This uses $e_{-U}=-e_U$ and includes $n=2$. Each slope squared is the sum of the three $x$-coordinates of the relevant points. Consequently $v_\ell(e_U)\ge-v_\ell(n)-1$, and $e_U$ is integral at good primes prime to $n$. For $\gamma=\theta k$, all orders in (5) divide $c_0 |k|$ with $c_0$ fixed: apply $[2k]$ to a preimage and use $2/\theta\in\mathbf Z[i]$. The relevant arguments avoid the poles, including after the Galois action and multiplication by $-p$. Thus away from the fixed exceptional places a negative valuation can occur only at $\ell\mid k$, where its size is bounded above by $3v_\ell(k)+5$. At fixed places the same bound holds with an additional fixed constant. This proves (7), since $3a+5\le8a$ for $a\ge1$. With (6), $m=\operatorname{lcm}(1,\ldots,p-1)$ works for the entire sum; a lift of the coefficients of the average can be taken in ordinary integers of absolute value at most $p$. Thus the logarithmic cost of one common absolute denominator is $O(p)$.

## Height and the remaining arithmetic question

Each characteristic-zero sum on the right of (5), omitting the specified $u^{-2}$, has complex absolute value $O_d((1+|\gamma|)^4)$ in each conjugate embedding. Indeed the preimages lie on finitely many translates of the Gaussian grid of mesh $1/|\gamma|$; their nonzero distances from the relevant poles are $\gg_d 1/|\gamma|$, including after the indicated Galois permutations and $[-p]$, which acts invertibly on the torsion in question. The completed zeta value has sup norm $O_d(1+|\gamma|)$ on those grids. The sum of absolute values of the order-three pole $y$ is $O_d((1+|\gamma|)^3)$, by summing over annuli in a two-dimensional lattice. After division by $\gamma$ this gives the asserted bound. Thus the complex pole orders used for (5) are bounded independently of $p$ and of a common auxiliary multiplication integer. This is an archimedean bound on individual sums; with (7) it gives a simultaneous house and denominator bound.

There is partial descent of the Frobenius dependence. Over a fixed normal old field $L$ containing the labels, weights, and $K$, an automorphism of the enlarged division field acts on the extra torsion by a Gaussian unit $v$ modulo its order. The value in (5) for $\sigma$ is carried to that for $v\sigma v^{-1}$. Hence it is fixed by the centralizer of $\sigma$ in this group. The residual ambiguity is measured by $v/\bar v$, since $\sigma$ induces Gaussian conjugation on endomorphisms. For $\gamma=k$ or $(1+i)k$ the variable modulus is rational up to a fixed factor. In particular the number of angles in this ambiguity is at most
$$
 O_{L,d}\left(k\prod_{\ell\mid k,\ \ell\ {\rm odd}}(1+1/\ell)\right).
$$
For odd $\ell^j\Vert k$ the image of $v\mapsto v/\bar v$ has size $\ell^{j-1}(\ell-\chi_{-4}(\ell))$ in $(\mathbf Z[i]/\ell^j)^\times$, by quotienting by the rational units; the 2-part costs $O(2^{v_2(k)})$ by the same unit count. Intersections with the old field only reduce this bound. This removes the rational-scalar part of the possible field degree. It leaves an angular quotient that varies with the index. Different conjugates generally satisfy their Frobenius congruence at different places over $p$; a single-place assertion cannot be multiplied by the whole field degree in a norm estimate. More precisely, when the old field and enlarged division field are taken unramified at the study place, the decomposition group over the old field is generated by a power of the selected Frobenius. It lies in the centralizer. Thus in the corresponding fixed field the selected place has relative residue degree one over the old field.

Equations (4) and (5) give a sufficient G1 test if their specified **sum** is nonzero for infinitely many inert study primes for either original curve. They do not prove this, nor do they furnish a global denominator bound below the rank-two threshold. R362's weak finiteness criterion through the second derivative of the actual signed Rubin function is unchanged. The known cubic unit controls the difference in (4) at all large inert primes. No nonvanishing of the sum for an unbounded set of study primes follows from it.
