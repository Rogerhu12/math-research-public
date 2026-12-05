# R1162. A finite charge-prime witness and its replication to arbitrarily large theta Toda polynomials

Work on $E_1:y^2=x^3+1$ with $p=17$, $Q=289$, the R307 sections $U=\sigma^{34}f$ including the scalar $7$, and the R1160 weights $B(i)=\sum_{\nu\ge1}\lfloor i/p^{2\nu}\rfloor$, $L(i)=\sum_{\nu\ge0}\lfloor i/p^{2\nu+1}\rfloor$. Write $e_N=2\sum_{i<N}L(i)$ and $c_N=v_p(\mathrm{cont}\,A_N(f))$ for the unit model. Then
$$
 c_N\ge e_N\quad\text{for all }N,\qquad
 c_{N_0Q^a}=e_{N_0Q^a}\quad(a\ge0),\qquad
 \liminf_N c_N/N^2=17/288.                                   \tag{1}
$$
Here $N_0=17(17-r)$, where $r=\max\{0\le j<17:D^jf\ne0\text{ in }\mathbf F_{17}(E_1)\}$. In particular $17\le N_0\le289$. All statements concern the original polynomials, before applying the rational twist scaling at $17$. The proof of (1) needs no computed witness or value of $r$.

## 1. Generic lower bound and the first saturated integer order

As in the torsion translation in R1158 and R1161, choose any good geometric residue point outside $O$ and $\operatorname{div}(f)$. It lifts canonically through its prime-to-$17$ order $n$ to an unramified torsion point $P$. With the normalized translated section
$$
 V(z)=e^{-34\eta(nz_P)z}U(z_P+nz)/U(z_P),
$$
one has $V(0)=1$, and its raw $N$-square determines $A_N(x(P))$ up to the units $f(P)^N n^{-N(N-1)}$. The section is $\sigma^{d}R_P(x,y)$ with $d=34n^2$, an integral Weierstrass expansion of pole degree at most $d$. All are in the rigidification $dx/(2y)$. In the algebraic parameter $t=x^{-1/2}$, $z=\mathcal L(t)$, the ring $\mathscr H$ of R1160 has integral basis $t^i/p^{B(i)}$. The charge is $d=34n^2$, so $(\sigma(\mathcal L(t))/t)^{\pm d}$ belong to this same ring. Also $t^dR_P$ is an ordinary integral series and $\mathcal L$ is a strict automorphism of $\mathscr H$. Thus $V(z)\in\mathscr H$. With $h_j=V^{(j)}(0)$ this gives $v_p(h_j)\ge L(j)$. Superadditivity proves the raw $N$-square has valuation at least $e_N$. The permitted residue fibers are Zariski dense. The argument with a primitive coefficient polynomial in R1161 now gives the first assertion of (1), including the absence of a coefficient-extraction loss for the content.

The curve is supersingular at $17$, so $D^{17}=0$ on $K=\mathbf F_{17}(E_1)$, as follows from the sixth-order CM symmetry of its invariant differential. Also $\eta_0=-D^{16}x$ is a nonzero constant in $K$. Here $D^{16}x\in K^{17}$, and its pole bound is $18$, so nonconstancy would produce a rational function with at most one simple pole. For nonvanishing use $x=z^{-2}+\cdots$ through degree $16$. The coefficients through that degree are integral by the height-two inverse logarithm. The coefficient of $z^{16}$ is $-18\cdot17[z^{18}]\log(\sigma/z)$, a unit: in degree $18$ the R1160 unit $34[t^{18}]\log(\sigma(\mathcal L(t))/t)$ remains a unit in the Abel parameter, since the coordinate through degree $19$ and its inverse are integral and the two lower coefficients after multiplying by $34$ are divisible by $17$. The constant term of $D^{16}x$ is thus $16!$ times a unit.

Let $r$ be as above, $s=16-r$, and restrict the residue points further by $D^r f(P)\ne0$. For the translated differential computation write
$$
 W(z)=17\big(\zeta(z_P+nz)-\eta(nz_P)/n\big),\qquad
 W'=-17n\,x(P+nz).
$$
At zero $W(0)$ is algebraic and integral because $V'(0)=n Df(P)/f(P)+2nW(0)$ is integral and $f(P),n$ are units. The $i$-th derivative of $V$ is the sigma/exponential gauge times $n^i(D+2W)^i f$ evaluated at $P+nz$, with $DW=-17x$. Modulo $17$ the variable $W$ is $D$-constant. Applying this identity at zero with $i=17$ gives $V^{(17)}(0)\equiv (2nW(0))^{17}\bmod17$ since $D^{17}f=0$. R1160 gives $v(V^{(17)}(0))\ge1$, so $W(0)\equiv0$.

The formal series $x(P+nz),y(P+nz)$ have integral coefficients through degree $288$: the Weierstrass functions are regular at the chosen residue point, the formal group has integral coefficients, and the logarithm and its inverse have integral coefficients through that degree. The series $W$ is also integral there by the displayed integral of $-17nx(P+nz)$ and because a positive degree below $289$ can lose at most one power of $17$ on integration. Its first nonzero term modulo $17$ is at degree $17$, with coefficient $-n^{17}D^{16}x(P)/16!$. The normalized sigma/exponential factor in $V$ equals $f(P)V/f(P+nz)$; it is integral through degree $288$ with unit constant, since $B(i)=0$ for $i<289$.

Reduce the actual sixteenth derivative as a series through degree $17s$. All terms involving a derivative of $W$ are divisible by $17$ in this range. In the binomial expansion
$$
 \sum_{j=0}^{16}\binom{16}j(2W)^{16-j}D^jf(P+nz)
$$
the terms with $j>r$ vanish modulo $17$ since $D^j f$ vanishes identically on the special fiber. At $j=r$ the leading term is a unit at degree $17s$, and all terms with $j<r$ start later. Multiplication by the unit sigma gauge and $n^{16}/f(P)$ preserves this conclusion. Hence for $0\le k<s$ one has $h_{17k+16}/17^k\equiv0\bmod17$, and at $k=s$ this quotient is a unit; indeed $[z^{17k}]V^{(16)}=h_{17k+16}/(17k)!$, with $v((17k)!)=k$ for $k\le s<17$.

For $m=s+1$ and $N_0=17m$, divide row and column $i$ of the physical derivative square by $17^{L(i)}$. The whole matrix is integral by the first paragraph. Group indices by the lowest digit $a,d$ and write $i=17b+a$, $j=17e+d$. For these ranges $i+j<17^3$, so $L(i+j)=\lfloor(i+j)/17\rfloor$. All residual blocks with $a+d\ge17$ vanish. On $a+d=16$ the seventeen blocks are identical, with entries $h_{17(b+e)+16}/17^{b+e}$ for $0\le b,e<m$. They vanish before their antidiagonal and have a unit on it by the preceding paragraph. Both reverse-triangular determinants are units. This proves saturation at $N_0$ on every chosen translated fiber.

## 2. The complete low-variable bound in the charge-prime coefficient ring

We prove the bound needed to propagate that finite witness. Change from $t=x^{-1/2}$ to the strict integral polynomial coordinate $w$ equal to the truncation of $\mathcal L(t)$ through degree $288$. Write $t=\psi(w)$ and $\widetilde{\mathcal L}(w)=\mathcal L(\psi(w))=w+O(w^{289})$. The formal group $F(z,w)$ in this coordinate is integral, equivariant for the sixth roots, and agrees with $z+w$ below degree $289$ by its logarithm. After this coordinate change the section is
$$
 V(\widetilde{\mathcal L}(w))=(\sigma(\widetilde{\mathcal L}(w))/w)^d R(w)
$$
where $R(w)=w^dR_P(x(\widetilde{\mathcal L}(w)),y(\widetilde{\mathcal L}(w)))$ is an ordinary integral series of unit constant.

Let $\ell_m=[w^m]d\log(\sigma(\widetilde{\mathcal L}(w))/w)$. In degrees $m<288$ these are precisely the coefficients of $d\log(\sigma(z)/z)$ in the Abel variable $z$, since $\widetilde{\mathcal L}(w)=w+O(w^{289})$. They vanish unless $6\mid m$. The Weierstrass coefficients of $z^2x$ are integral in this range. Therefore $\ell_m$ is divisible by $17$ for $m<102$, apart from $m=18$, where $\kappa=\ell_{18}$ is a unit as above. Indeed $m=18$ is the only positive multiple of six below $102$ with $17\mid m(m-1)$. All coefficients through $m=1440$ are integral: R1160 proves this for $d\log(\sigma(\mathcal L(t))/t)$, and ordinary integral substitution by $\psi$ preserves the range. The other summand $d\log(\psi(w)/w)$ is likewise integral through degree $1440$. Indeed $\psi(w)/w-1$ starts in degree six, so each logarithm denominator $j$ with $6j\le1440$ is paid by $17\mid d$.

For $1441\le m<1734$ the coefficients have valuation at least $-2$ by R1160's primitive formula and the same ordinary integral substitution; the logarithm of the coordinate change loses at most $v(j)\le1$ before degree $1734$. For $m\ge1734$ the general bound
$$
           v(\ell_m)\ge1-2\log_{17}m+\log_{17}6
$$
follows from R1160's primitive formula for indices $6k\le m$, whose denominators divide the two factors $6k$ and $6i-1$, and $v_{17}(6k)\le\log_{17}(m/6)$. The additional coordinate logarithm loses at most $\log_{17}(m/6)$ before multiplication by $d$. Each bound also applies to the coefficients of the substituted logarithm at $F(z,w)$ since $F$ is ordinary integral.

Remove the axial factors $\exp(\kappa z^{18})$ and $\exp(\kappa w^{18})$ and the two mixed factors $\exp(18\kappa z^{17}w)$ and $\exp(18\kappa zw^{17})$. Apart from the ordinary integral factor $R(F)$, the remaining logarithm has coefficients $a_{ij}$, $l=i+j$, with the following properties. In degrees below $102$ all coefficients are divisible by $17$: in degree $18$ the remaining interior binomial coefficients have the factor $17$, and replacing $F$ by $z+w$ in this range is exact. Through degree $1440$ its coefficients are integral; thereafter the preceding two loss bounds hold.

Use the bivariate R1160 ring with coefficient multiplier $17^{B(i)+B(j)}$. Each logarithm monomial of valuation $v(a_{ij})<0$ actually reduces to zero along with every positive power term in its exponential. To see this, when $1441\le l<1734$,
$$
 B(i)+B(j)\ge\lfloor l/289\rfloor-1\ge3,
$$
paying the loss of at most two strictly. For $l\ge1734$ use $B(i)+B(j)\ge l/289-2$ and the preceding logarithmic bound. The resulting lower bound $l/289-1-2\log_{17} l+\log_{17}6$ is positive at $1734$ and increasing thereafter. Since the sum $B(i)+B(j)+v(a_{ij})$ is integral, it is at least one. Superadditivity then pays the $k!$ in every positive exponential term strictly.

An integral logarithm monomial of positive valuation has an ordinary integral exponential, whose image belongs to the two first variables. For a monomial of unit valuation we have $l\ge102$. In this case
$$
 B(17i)+B(17j)\ge\lfloor i/17\rfloor+\lfloor j/17\rfloor
             \ge\lfloor l/17\rfloor-1\ge5>v(17!).
$$
For $e\ge2$ the increment between $B(17^e i)+B(17^e j)$ and the corresponding expression at $e-2$ is $17^{e-2}l$, whereas the increment in $v((17^e)!)$ is $18\cdot17^{e-2}$. Thus each $17$-power repetition with $e\ge1$ has a strict valuation gain. Legendre's formula is additive across the base-$17$ digits of the repetition number for the factorial valuation, and $B$ is superadditive. Hence every repetition number at least $17$ vanishes in the reduced exponential. The surviving powers below $17$ are ordinary integral. In particular the *whole* remaining reduced factor, including $R(F)$, is a polynomial $H(X,Y)$ in just the first two physical variables $X,Y$, each truncated at degree $289$. This claim uses actual coefficient estimates throughout the tail.

## 3. Propagation by complete blocks

Use variables $X_0=X,X_1,\ldots$ of degrees $Q^j$ in the ring $\mathscr H\bmod17$; each satisfies $X_j^Q=0$. Use $Y_j$ on the other side, and write $x_{2j}=X_j$, $x_{2j+1}=X_j^p$ and similarly $y_e$. Put $\alpha=\overline{18\kappa}\in\mathbf F_{17}^\times$, and $E_0(Z)=\sum_{i<p} Z^i/i!$. After the stated two axial factors are removed, the normalized coefficient kernel is
$$
 H(X,Y)\prod_{e\ge0}
 E_0((-1)^e\alpha\,x_{e+1}y_e)\,
 E_0((-1)^e\alpha\,x_e y_{e+1}).                            \tag{2}
$$
For the pure mixed exponential this follows just as in R1161: $B(pa)+B(a)=v_p(a!)$, and Wilson's factorial unit digit formula gives the successive constants $(-1)^e\alpha$. Carries across a truncation vanish and the internal $p$-th power in a variable of order $Q$ remains. Thus (2) uses the reversed choice of alternate digits appropriate to a charge divisible by $p$. The separate substitutions $z\mapsto \widetilde{\mathcal L}(z)$ and the removed axial factors preserve all initial ordinary coefficient determinants. Multiplying back the raw factorials connects the $B$-normalized coefficient determinant to the physical derivative determinant after removal of $p^{e_N}$.

Write $S=X^p,T=Y^p$. Group the head
$$
 H(X,Y)\,E_0(\alpha S Y)\,E_0(\alpha X T)
     =\sum_{a,d<p} X^aY^d H_{ad}(S,T).
$$
This is the unique decomposition in low physical digits. Its matrix of $p^2$ polynomials has both degrees less than $p$. The remaining edges of (2) start with $S,T$ and $X_1,Y_1$; their constants alternate, starting at $-\alpha$. Thus one has a matrix-valued version of the R1161 kernel, with row and column channels $a,d$, low variables $S,T$ of truncation $p$, and all subsequent variables of truncation $Q$.

For clarity apply R1161's two-digit elimination independently to each of these $p^2$ coefficient arrays. Set $u=X_1,v=Y_1$. The changes $S\mapsto S+u^p$, $T\mapsto T+v^p$ act simultaneously in every channel. They need only be linear on the original full coefficient spaces: upon retaining the factors $X^a,Y^d$ in this unique decomposition, the substitutions are separate and triangular in physical degree, with diagonal one. The calculations with $E_0$ from R1161 do not depend on the head. The kernel becomes $E_0(-\alpha uT)E_0(-\alpha S v)$ times a channel array whose specialization at $S=T=0$ is precisely the original channel array with two fewer tail digits. Explicitly, the ratio $E_0(cu(T+v^p))E_0(-cuv^p)/E_0(cuT)$, $c=-\alpha$, has zero $u$-derivative since $T^p=v^{p^2}=0$. It therefore depends only on $u^p$, and specializes to one at $T=0$. The second ratio is symmetric. Each surviving head at $S=T=0$ is $H_{ad}(u^p,v^p)$; the tail constants recur after two edges.

For an initial square of size $p mQ$ group rows according to the first two tail digits $(b,e)$ and columns according to their swapped first two tail digits $(e',b')$. Each group contains all $p$ original channels. As in R1161, the low exponents of $u,v$ come only from these two displayed factors. Entries vanish unless $b\ge e'$ and $b'\ge e$. Ordering the finite pairs with the first coordinate increasing and the second decreasing gives a block triangular matrix. Each of its $Q$ diagonal blocks is a nonzero label scalar times the original initial $pm$-square, with the original channel order retained within each tail index. Therefore its determinant is a unit whenever the one at size $pm$ is a unit, independently of permutation signs. Apply this repeatedly to the $N_0=p(s+1)$ witness from Section 1, using the same translated section and hence the same actual fiber. This proves all equalities in (1). Legendre summation gives $e_N/N^2\to\sum_{\nu\ge0}p^{-(2\nu+1)}=17/288$. The original model with $b=17$ acquires its fixed coordinatewise homogeneity from R1152; its exponents differ across the polynomial by only $O(N)$.
