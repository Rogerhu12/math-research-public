# Height-free upper bounds for three primitive angular unit indices

Keep the actual integral source and notation of [the full torsion-coordinate theorem](R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field.md). In particular $H=h(j(E))\gg p$, $C=\mathbf F_{p^2}^\times/\{\pm1\}$, and $M_d$ is its degree-$d$ quotient field over $K$. The groups $U_d,W_d$ are the units modulo roots of unity and the subgroup from the norms of ratios of coordinate differences. Put $i_d=[U_d:W_d]$ and take the Möbius quotient $i_d^*=\prod_{e\mid d}i_{d/e}^{\mu(e)}$.

**Theorem (proved).** Uniformly for every
$$
                          d\in\{3,4,6\},\qquad d\mid p+1 ,
$$
one has
$$
                         i_d^*\ll p^4\log^2(2p).                       \tag{1}
$$
There is no height, conductor or class number on the right. More precisely, the primitive part anti-invariant under complex conjugation has rank one and the angular lattice there has index $O(p^2\log(2p))$. A generator of the full lattice in this direction has logarithmic height at least a constant times $H/(p\log(2p))$. The field $K$ and the conductor away from $p$ may vary. In particular $d=3,6$ apply for $p\equiv2\pmod3$ and $d=4$ applies for $p\equiv3\pmod4$.

The main point is to keep the complex arguments when the common real leading terms cancel. We use the standard two-logarithm lower bound only over fields of absolutely bounded degree. Roots of unity coming from the analytic marking will be removed by an exponent before applying it.

## 1. The complex estimate

Embed $M$ into $\mathbf C$ and let $c$ denote complex conjugation. Choose an origin label fixed by $c$ on the nonzero $p$-torsion, so $c$ acts by $z\mapsto z^p$ in the Cartan marking. Write $\sigma$ for a generator of $C_d$. On the label quotient complex conjugation is inversion since $d\mid p+1$.

For these $d$, the angular logarithm calculation identifies $W_d$ integrally with the full augmentation lattice $A_d'$ on $C_d$. Indeed $p-1\nmid d$ and $d<N$, so the integral lattice index in (4) of the full torsion-coordinate theorem is one. This identification respects the action of $c$, as is seen on the generators $[v+w]+[v-w]-2[v]-2[w]$ and their differences. Take the following group-ring element of $A_d'$:
$$
    a_d=\begin{cases}
          \sigma-\sigma^{-1}&d=3,4,\\
          (\sigma-\sigma^{-1})(1-\sigma^3)&d=6 .
         \end{cases}
$$
It is anti-invariant under $c$, supported spectrally on exactly the characters of order $d$, and nonzero on both. Denote the corresponding unit class by $u$ and choose a representative in $M_d$. Then $|u|=1$ at our embedding and
$$
                               h(u)\asymp pH.                       \tag{2}
$$
Indeed $c(u)u$ is a positive root of unity there. The logarithmic vector is the angular matrix applied to $a_d$ and both nontrivial singular values in this plane are $\asymp pH$ by (6) of the full torsion-coordinate theorem. In bounded degree, the height of a unit is comparable to the Euclidean norm of this vector.

Choose the standard parameter $\tau$ with $j(\tau)=j(E)$, put $q=e^{2\pi i\tau}$ and $Y=-\log|q|=H+O(e^{-H})$. Then $q$ is real for sufficiently large $p$, by the convergent real Laurent inverse at infinity. We claim that for an absolute multiple $L$ of $12p^2$, of size $O(p^2)$, one has
$$
                   |u^L-1|\ll p^3 e^{-Y/p}
         \qquad\text{when }Y\ge 10p\log(2p).                       \tag{3}
$$

Here are details ensuring that the integral group-ring expression can be used for arguments as well as absolute values. Let $\sigma_\tau(z)$ be the lattice sigma function and $\eta_\tau(z)$ the real-linear extension of its quasiperiod map. The Klein function $k(z)=e^{-z\eta_\tau(z)/2}\sigma_\tau(z)$ changes by a $2p$th root of unity on adding a period to a $p$-torsion argument, by sigma quasi-periodicity and the Legendre relation. The sigma addition identity gives, up to a constant depending only on the curve and differential,
$$
             x(v)-x(w)\ =\ \mathrm{const}\,
               \frac{k(v+w)k(v-w)}{k(v)^2 k(w)^2}.
$$
The exponential corrections cancel by the parallelogram identity. For $z=a\tau+b$, $0\le a,b<1$, the Klein function is a common constant times the Siegel product
$$
 -q^{B_2(a)/2} e^{\pi i b(a-1)}
 (1-q^ae^{2\pi i b})
 \prod_{n\ge1}(1-q^{n+a}e^{2\pi i b})(1-q^{n-a}e^{-2\pi i b}).
$$
This follows directly from the sigma product $\sigma_\tau(z)=\mathrm{const}\,e^{\eta_\tau(1)z^2/2}\sin(\pi z)\prod_{n\ge1}(1-q^ne^{2\pi iz})(1-q^ne^{-2\pi iz})$ and $\eta_\tau(\tau)=\tau\eta_\tau(1)-2\pi i$. In these products use the continuous powers $q^a=e^{2\pi i\tau a}$.

Thus each ratio has the indicated exponents on Siegel factors up to a $2p$th root of unity. Norms correspond to summation over actual label orbits. The lift of $a_d$ to the full label lattice is its transfer, constant on each fibre $C\to C_d$. For any decomposition producing $a_d$ by the integral ratios, summing over those orbits gives exactly these coefficients, regardless of the size of the decomposition. Changing representatives up to sign costs at most another $2p$th root, and the common constants cancel. The only remaining ambiguity in the actual unit class is a root of unity already in $M_d$, of order bounded absolutely since $[M_d:\mathbf Q]=2d\le12$.

The phase of the leading factor $-q^{B_2(a)/2}e^{\pi i b(a-1)}$ belongs to $\mu_{12p^2}$ as $a,b\in p^{-1}\mathbf Z$ and $\operatorname{Re}\tau=0,\pm1/2$. When $a=0$ the factor $1-e^{2\pi i b}$ has phase in $\mu_{4p}$. Each positive-exponent factor has a complex logarithm given by its convergent series, with absolute value at most $-\log(1-|q|^{k/p})$ at exponent $k/p$. Taking all labels with the bounded transferred coefficients, the sum of these absolute values is
$$
             \ll p\sum_{k\ge1}-\log(1-e^{-kY/p})\ll p e^{-Y/p}.
$$
Because $|u|=1$, after killing the leading phases only the imaginary part of that correction remains. Taking $L=12p^2$ times an absolute common multiple of the possible roots of unity in degree at most twelve gives (3). This argument does not need a unique prime over $p$.

## 2. Extracting the integral exponent

The rational order-$d$ component of $U_d$ has dimension $\varphi(d)=2$ by Dirichlet's theorem. Its $c$-negative part has dimension one, since $c$ interchanges the two conjugate eigenlines. Let $v$ generate the intersection of this negative line with $U_d$. Take the sign of the generator so that $u=v^m$ modulo roots of unity for a positive integer $m$. Then $|v|=1$ at our chosen embedding and
$$
                           m\,h(v)=h(u)\asymp pH.                  \tag{4}
$$
The height of a nontorsion unit of degree at most twelve is bounded below by a positive absolute constant by Northcott's theorem.

If $Y<10p\log(2p)$, (4) already gives $m\ll p^2\log(2p)$. Otherwise $v^{mL}=u^L\ne1$ because $u$ is nontorsion. The classical Baker–Wüstholz linear-form theorem for two logarithms, in bounded degree, gives
$$
             -\log|v^{mL}-1|\ll (1+h(v))\log(2mL).                 \tag{5}
$$
Indeed use the principal logarithm of $v$ and subtract the nearest multiple of $2\log(-1)$ from $mL\log v$. The integer coefficients are $O(mL)$, the imaginary parts of the chosen logarithms are bounded and the difference is nonzero. Its modulus is comparable to $|v^{mL}-1|$ on the reduced interval. This is the standard linear-form bound of A. Baker and G. Wüstholz, *Logarithmic forms and group varieties*, J. reine angew. Math. **442** (1993), 19–62, applied with two logarithms.

Combining (3)–(5), using the height lower bound for $v$ and absorbing the $O(\log p)$ term, gives
$$
                 H/p\ll (pH/m)\log(2mp),\qquad
                 m\ll p^2\log(2mp) .
$$
The monotonicity of $x/\log(2px)$ for $x\ge1$ gives $m\ll p^2\log(2p)$. This bounds the index of the angular lattice on this line, since $u$ lies in that lattice. It gives the asserted height lower bound for $v$ by (4).

## 3. From the line to the whole exact-order index

Write $U^{\rm pr}$ for the intersection of the rational order-$d$ plane with $U_d$ and define $W^{\rm pr}$ similarly. The two vectors $v,\sigma v$ span a sublattice of $U^{\rm pr}$ of index at most four. Indeed writing additively with $t=\zeta_d+\zeta_d^{-1}\in\{-1,0,1\}$ gives
$$
 \sigma^2 v=t\sigma v-v,\qquad cv=-v,\qquad c\sigma v=\sigma v-tv.
$$
For $w=xv+y\sigma v\in U^{\rm pr}$ the negative projections $(1-c)w$ and $(1-c)\sigma w$ have respective integral coefficients $2x+ty$ and $tx+(t^2-2)y$ on $v$. The determinant is $t^2-4$, of absolute value at most four. Since $u$ and $\sigma u$ are in $W^{\rm pr}$, this proves
$$
                    [U^{\rm pr}:W^{\rm pr}]\le4m^2 .
$$

The remaining rational direct summands are the lower levels: none for $d=3$, level two for $d=4$, and levels two and three for $d=6$. Their unit lattices lift to $U_d$, and their angular lattices lift to $W_d$ by transitivity and stability of the norms. The sum of these lower unit lattices and $U^{\rm pr}$ has bounded index in $U_d$. Indeed each projection onto a lower summand is averaging over the corresponding subgroup, since the trivial rational character is absent. Multiplication by $d$ clears all denominators, and the resulting group norms lie in the stated lower unit lattices. Thus the sum contains $dU_d$. It follows that
$$
     i_d\le d^{d-1}[U^{\rm pr}:W^{\rm pr}]
       \begin{cases}1&d=3,\\ i_2&d=4,\\ i_2i_3&d=6 .\end{cases}
$$
Dividing by the displayed lower indices is exactly the Möbius quotient since $i_1=1$. This proves (1).

## 4. Scope of the estimate

For example at $d=3$, $p\equiv2\bmod3$, $D>4$, let $F_3$ be the reflection cubic field. [The reflection regulator identity](R2119-squares-in-the-actual-dihedral-class-numbers-and-angular-unit-indices.md) gives
$$
              R(F_3)\gg H/(p\log(2p)).
$$
Indeed $R(F_3)=|\Lambda_\chi|/m_3$ by (7) of the full torsion-coordinate theorem and (1) of that identity, since $i_3 R_3=m_3^2 R(F_3)^2=|\Lambda_\chi|^2$. Moreover $m_3^2\le3i_3$. This implication works also in the possible exceptional cubic conductor branch. The bound on the index controls one of the two factors in (2) of the full torsion-coordinate calculation. It leaves the varying conductor $Q_d$ in that formula, so on its own it does not give an absolute upper bound on $p$.
