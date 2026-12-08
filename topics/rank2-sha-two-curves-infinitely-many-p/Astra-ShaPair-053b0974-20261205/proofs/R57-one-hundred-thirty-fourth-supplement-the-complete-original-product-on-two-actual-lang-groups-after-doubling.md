# The complete original four-colour product on two actual Lang groups after doubling

Let $q=13\bmod24$ lie on the common ray of R57.126 and R57.128. Thus $(73/q)=-1$. Use the fixed good-prime exclusions there, also excluding $q=97$. Put $k=\mathbf F_q$, fix the original $I^2=-1$ for the split Hamilton representation, and put

$$
 E_1:\ y^2=x^3-x,\qquad E^+=\ker(\Phi-1),\qquad E^-=\ker(\Phi+1),
 \qquad n=\#E^+/8 .

$$
Here $\Phi$ is Frobenius on the **untwisted** curve $E_1$. In the notation of R57.128 its own grading is $E^+$ of order $n_-=q+1-2a$, and $E^-$ of order $n_+=q+1+2a$. The fixed nonsquare twist identifies $E^+$ with the group on $E_{219}$ over which the opposite Lang product of that paper is taken. We also use $\iota(x,y)=(-x,Iy)$ on $E_1$. Write $T_0=(0,0),T_\pm=(\pm1,0)$.

For a point $Y\in E^\pm$ outside $E_1[2]$, take the supersingular line $C_Y$ with raw projective coordinate $\ell=I x(Y)$ in the split Hamilton model below. This coordinate is rational for either sign. The label $h(C_Y)$ is the actual one of R3 and R57.124, obtained from the normalized quaternion of norm $q$, or equivalently from the characteristic-two Vélu quotient. Let $\mathbf k=ij$ denote the third Hamilton axis, distinct from the field $k$. Define actual sets of elliptic points

$$
 \mathcal K_\pm
   =\{[2]Y:Y\in E^\pm\setminus E_1[2],\ h(C_Y)=\mathbf k\}.

$$
They are disjoint, contained in $2E^\pm$ respectively, stable under $\iota$, and have combined size $n$. The unique point on a short $\langle\iota\rangle$-orbit is $T_0\in\mathcal K_+$. Put

$$
 w(Z)=-Z/(Z-1),\qquad
 G(w)=\frac{49-121w}{25-169w}
       \frac{(25+187w)^2-104^2w}{(97+187w)^2-40^2w}.

$$
For the specific root $B_*=\prod_{t\in\mathcal T_q}R(t)$ in R57.126 and R57.132, the following is an identity in $k^\times$:

$$
 B_*=-\frac{35}{97}
     \prod_{\substack{V\in(\mathcal K_+\sqcup\mathcal K_-)\setminus\{T_0\}\\
                      \text{one from each pair }\{V,-V\}}}
                    G\big(w(x(V))\big).                              \tag{1}

$$
Equivalently use one representative per full $\langle\iota\rangle$-orbit and multiply $G(w(Z))G(w(-Z))$ there, with $Z=x(V)$. Raising (1) to the 96th power gives the complete old marked product $\mathcal B_q$. The formula for $B_*$ itself retains the original sign and the actual shorter orbit.

## The Hamilton line and the two genuine isogenies

For $\beta=A+B i+C j+D\mathbf k$ use the matrix

$$
 \begin{pmatrix}A+BI&C-DI\\-C-DI&A-BI\end{pmatrix}

$$
on the supersingular $q$-torsion. Write $\ell=p_1/p_2$ for a line and $U=\ell/I$. Its homogeneous determinant for a purely imaginary $m=(B,C,D)$ at $(p_1,p_2)=(\ell,1)$ is

$$
 W_m(\ell)=-(C+DI)\ell^2-2BI\ell-(C-DI).

$$
These are the same split model and determinant as in R57.126. The matrices for $i,j,\mathbf k,v=i+j$ act on $U$, respectively, as

$$
            -U,\qquad 1/U,\qquad -1/U,\qquad (1-U)/(1+U).

$$
On the elliptic abscissa of $E_1$, these are induced by $\iota$, by $\iota$ composed with translation by $T_0$, by translation by $T_0$, and by translation by $T_-$. Indeed the abscissa after translation by a root $e$ of $F(X)=X^3-X$ is $e+F'(e)/(U-e)$. The last two translations generate all of $E_1[2]$. The Hamilton coordinate units fix all four moving labels of R57.124. This also follows from translation of its supersingular abscissa by a constant, since the half-subgroup has $(q-1)/2$ even elements. The half turn $v$ exchanges the $i,j$ labels and fixes $\mathbf k$, by the conjugation computation of R57.126. Thus these operations genuinely preserve the original selector $h=\mathbf k$; they have not replaced it with a quadratic character.

The four abscissas $U=\infty,0,\pm1$ are absent from this selector. In the raw $\ell$ coordinate these are $\infty,0,\pm I$, the two eigenlines each for $i,j$. Their normalized quaternions are the two Gaussian generators with norm $q$ on the indicated axis, with real coordinate $1\bmod4$. The imaginary coordinate is $2\bmod4$ since $q=5\bmod8$, so R57.124 (2) gives the axis itself as label. The same argument at $\ell=\pm1$, the eigenlines of $\mathbf k$, gives both lines label $\mathbf k$. Hence $U=\pm I$ really occur.

Now write

$$
 U'=U+\frac{2}{U+1}.

$$
This is Vélu's abscissa for the quotient by $T_-$. It is invariant under $U\mapsto(1-U)/(1+U)$, and the ordinate is $y(1-2/(U+1)^2)$. Substitution gives the curve $y'^2=U'^3-11U'+14$. Thus the marking agrees with this actual quotient. With the vectors $u=(1,-1,-1)$, $w=(1,-1,2)$ of R57.126, the old trace coordinate satisfies $t=1+12W_w/W_u$. Inserting $\ell=IU$ in the two determinants yields

$$
  t=\frac{(-13+23I)U'+39-23I}{(-1-I)U'+3+I},
 \qquad
 c=\frac{t-13}{t+23}=-I\,\frac{U'-1}{U'-3}.                        \tag{2}

$$
For example, $W_u=(-1-I)(U^2+U+2)+(3+I)(U+1)$, and for $W_w$ the two coefficients are $-1+2I,3-2I$. The boundary $W_u=0$ consists of the two eigenlines of the Hamilton $u$. They have label zero by R57.126, so (2) has no pole at any selected $t$.

The image of the old $T_0$ under this first quotient is $(2,0)$. The quotient of the new curve by $(2,0)$ has Vélu abscissa $U'+1/(U'-2)$. After scaling by $1/4$, it gives the abscissa $Z$ of doubling on the original curve:

$$
 Z=\frac{(U'-1)^2}{4(U'-2)}
   =\frac{(U^2+1)^2}{4U(U^2-1)}
   =x([2]Y).

$$
In particular $c^2=-Z/(Z-1)=w(Z)$. Translation by $T_0$ before doubling negates $c$; its induced action on $t$ is $(299-5t)/(t+5)$. Its two geometric fixed values are $13,-23$, corresponding to $U'=1,3$. For $U'=1$ we have $U^2=-1$, the two genuine $\mathbf k$-eigenlines already identified. Here $\chi(U^3-U)=\chi(-2U)=1$, since $\chi(2)=\chi(I)=-1$. Their four elliptic lifts lie in $E^+$, and double to $T_0$. For $U'=3$, the original abscissa solves $U^2-2U-1=0$; its discriminant $8$ is a nonsquare on the ray. Hence no rational line has $t=-23$. In particular $w(Z)$ is finite throughout (1).

## The fibres and the constant of the full product

Each rational abscissa with original colour $\mathbf k$ has two lifts, one pair $\{Y,-Y\}$ on exactly one of the two groups according to the square class of $U^3-U$. All four points $Y+E_1[2]$ are in the same group, and all four have the desired colour by the explicit actions above. These are the entire geometric fibre of $[2]$. The number of original lines of colour $\mathbf k$ is $2n$ by R57.126. Their $4n$ elliptic lifts consequently give $n$ distinct images counted across the two signs. Any common image is in $E_1[2]$, since it is rational and anti-rational. The group $2E^-$ has odd order: $q=5\bmod8,\ 8\mid n_-$ imply $n_+=4\bmod8$, and the entire rational two-torsion is contained in $E^-$. It has no nonzero point of order two. The origin is absent because none of the four branch abscissas had the selected colour. This proves disjointness. The only possible nonzero points of $E_1[2]$ in $2E^+$ are $T_0$: $n$ is odd, $2E^+$ has order $2n$, and we have found $T_0$. A point fixed by $\iota$ is fixed by $\iota^2=[-1]$. Hence the assertion about all shorter orbits follows.

Concretely $\mathcal T_q$ is obtained from those $2n$ lines by the fixed-point-free action of $v$. Negation has already been used in passing to abscissas. Thus a further pair of $t$'s under translation by $T_0$ corresponds to one pair of images $\{V,-V\}$ under doubling. Conversely all four elliptic lifts in a doubling fibre, and all the lifts in the opposite fibre, have just been accounted for. The only single $t$ is $13$, corresponding to $T_0$. The rational function appearing in the original product, in the coordinate $c$ from (2), is

$$
 R(t)=-\frac{7+11c}{5+13c}\,
          \frac{25-104c+187c^2}{97+40c+187c^2}.

$$
This follows by putting $t=(13+23c)/(1-c)$ in the full expression of R57.126. At the single point it gives $-35/97$. The product at $c,-c$ is exactly $G(c^2)$, proving (1). All evaluations in this argument are evaluations of the original nonzero factors. The apparent point at infinity of the $c$ coordinate has already been excluded. Replacing the paired values with $G(0)$ at the short orbit would square that actual contribution.

For example at $q=157$, in the same convention as R57.126, the abscissas of $\mathcal K_+$ are $0,12,36,121,145$; those of $\mathcal K_-$ are $54,62,95,103$. The corresponding point counts are 9 and 8. Directly (1) gives $B_*=88$, with short factor $66$. At $q=2293$ the abscissa counts are 61 and 80, and (1) gives $1935$. The opposite-sign contribution is part of the exact product, including in settings where its group order is prime to the study prime. The target in R57.128 uses its complete subgroup with its fixed chord. Formula (1) places the original Brandt product on explicit subsets of two true elliptic groups and leaves their comparison with that chord open.


## Independent audit and complete small-field certificate

The root and global readers independently checked the two actual isogenies, the saturation of the old colour condition by all of $E_1[2]$, the two Frobenius signs, every multiplicity and the short orbit. The root's separate exact-arithmetic certificate [r134-independent-original-doubling-lang-sets-check.mjs](../scripts/r134-independent-original-doubling-lang-sets-check.mjs) starts with the complete original $q=157$ colour set registered in R57.126. It inverts (2), recovers all $34$ raw lines and their $68$ actual elliptic lifts, tests both quotient equations and all four points in every doubling fibre, and obtains $9$ and $8$ distinct image points in the two groups. It checks every paired physical factor and the single short contribution. The resulting specified original root is $88$, with short factor $66$; no opposite-sign point is deleted. These computations audit the exact identities and do not prove an infinite-prime statement.
