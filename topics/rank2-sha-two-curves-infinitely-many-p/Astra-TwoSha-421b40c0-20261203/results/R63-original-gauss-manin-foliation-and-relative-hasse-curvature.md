# The original Gaussian primitive on the Gauss–Manin frame bundle in characteristic $p$

Fix either original $F=F_\theta$ in R23, in the algebraic Hodge frame of R37. Put $E_t:y^2=x^3-b^2x+t,\ c=27/(4b^6),\ z=ct^2$, with $b=1$ or $3$. Take the fixed fine modular cover carrying the labels and $F$, and remove its finitely many bad primes. In the Gaussian chart put $T=tU$. The defining equation for the R27 primitive is
$$
                            dI=F\,dt/((1-z)T).
$$
A value $I_*=0$ is an average at the first isogeny layer. We compute the actual characteristic-$p$ obstruction to integrating the displayed differential horizontally in two algebraic models. In both models it is nonzero even before imposing any arithmetic hypothesis on $\Sha$.

## The two-period frame

The R37 hypergeometric recursions give the Picard–Fuchs equation and normalized Wronskian
$$
 (1-ct^2)y''-2cty'-(5c/36)y=0,\qquad BT'-B'T=(1-ct^2)^{-1}.
$$
The corresponding algebraic frame variety therefore has coordinates $B,T,B',T'$ with this determinant and horizontal derivation $D$ specified by $Dt=1$ and the equation in each column. Put $g=F/((1-z)T)$ and on the affine additive extension $\widetilde D=D+g\partial_I$. In characteristic $p$, the $p$-th iterate of any derivation is a derivation, as follows by the binomial product rule. On the base-frame function field and on the generator $I$ one gets respectively
$$
                  \widetilde D^p=D^p+D^{p-1}(g)\partial_I.
$$
The $\partial_I$-coordinate is for this specific, original primitive. At the generic point of $T=0$, $DT=T'=1/((1-z)B)$ is a unit and $F\ne0$. Inductively, differentiating $h/T$ $j$ times has leading pole $(-1)^j j! h(DT)^j/T^{j+1}$ if $h$ is regular and nonzero there. Thus $D^{p-1}(g)$ has a pole of order $p$ with nonzero leading coefficient. This works for all sufficiently large primes.

The absolute frame distribution already fails to be $p$-closed. This follows from the same equation alone. At $t_0$ with $ct_0^2=1$, put $w=t-t_0,\ \delta=w\partial_w$ and use the column coordinates $y,v=w y'$. Then
$$
 \delta y=v,\qquad
 \delta v=\frac{5cw^2}{36(1-ct^2)}y+
       \left(1+\frac{2ctw}{1-ct^2}\right)v .
$$
Both coefficients in the second equation are regular at $w=0$ and vanish there. The matrix on that fiber is $N=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)$. Since $\delta^p=\delta$ on the base, the horizontal defect on the fiber is $N^p-N=-N\ne0$ up to the harmless change to dual conventions. This remains nonzero generically and after separable extension to the fine cover. Equivalently the base-frame $p$-curvature is nonzero. In the affine $t$-coordinate $D^pt=0$, so the absolute horizontal $p$-th iterate cannot be a nonzero multiple of $D$. The next calculation removes this preexisting Gauss–Manin curvature from the test.

## A horizontal algebraic period column and its intrinsic relative obstruction

Let $p\equiv3\bmod4$ be sufficiently large. Write $n=(p-1)/2$. The Hasse polynomial in this frame is the coefficient of $x^{p-1}$ in $(x^3-b^2x+t)^n$. Direct expansion gives
$$
 H_p(t)=\sum_{\substack{1\le k\le n/3\\ k\ {\rm odd}}}
 \frac{n!(-b^2)^{(n-3k)/2}}
 {((n+k)/2)!\,((n-3k)/2)!\,k!}\ t^k .
$$
Indeed the numbers of selections of $x^3,-b^2x,t$ are $(n+k)/2,(n-3k)/2,k$. All displayed coefficients are nonzero in the residue field, in particular $H_p'(0)\ne0$. The ratio of coefficients in degrees $k+2,k$ modulo $p$ is
$$
               \frac{c(k+1/6)(k+5/6)}{(k+1)(k+2)}.
$$
This follows by canceling the factorials and using $n=-1/2\bmod p$. At the last index the next coefficient is zero: with $j=(n-3k)/2\in\{0,1,2\}$, the unshortened numerator contains $j(j-1)(j-2)$. Since $2k+3<p$ for large $p$, the cancellation used for the displayed formula is allowed there too. These are exactly the coefficient equations of the Picard–Fuchs equation. Thus $y=H_p/H_p'(0)$ is a genuine polynomial horizontal period column $(y,y')$ with $y(0)=0,\ y'(0)=1$. This statement about a characteristic-$p$ horizontal algebraic solution requires no reduction of the entire characteristic-zero series $T$, whose denominators were studied in R37.

The degree $d_p$ is the largest odd integer $\le(p-1)/6$ and tends to infinity. All $d_p$ roots are distinct. Away from $1-ct^2=0$, the lowest term of the differential equation at a multiple zero of order $e\le d_p<p$ has nonzero factor $e(e-1)$. At $1-ct_0^2=0$, a zero of order $e>0$ would give a nonzero lowest coefficient proportional to $-2ct_0e^2$. Thus none of the roots is a singular parameter.

Pass to the fixed finite separable fine cover and take $p$ outside a further fixed finite set so its degree and branch data remain bounded and $F$ remains nonzero. There are $O_F(1)$ images of branch points and zeros or poles of $F$, uniformly in $p$: spread out the fixed finite morphism, rational section in its chosen frame, and their divisors after removing finitely many primes. Each remaining root of $y$ therefore yields, above it, a genuine simple pole with nonzero residue of
$$
                           \omega_p=\frac{F\,dt}{(1-ct^2)y}.
$$
If its local parameter is $t-t_0$, the residue is $F(t_0)/((1-ct_0^2)y'(t_0))$. In this algebraic period column, the horizontal base function field is the fine-cover curve field itself and $D=\partial_t$ has $D^p=0$. Indeed this derivation vanishes after its $p$-th iterate on the rational subfield and hence on its separable algebraic extension. For the additive coordinate the relative $p$-curvature is now intrinsically $D^{p-1}\big(F/((1-z)y)\big)\partial_I$; its coefficient has a pole of order $p$ at each of these points, by the preceding calculation. Equivalently the differential has nonzero Cartier image, since its nonzero simple residue survives Cartier. An algebraic gauge $I\mapsto I+u$ on this column cannot change the answer because $D^pu=0$. Hence the obstruction remains after the base period column has zero $p$-curvature.

One can use both rows on the same fixed fine cover after a fixed algebraic extension: put $t=b^3t_0,\ x=b x_0,\ y=b^{3/2} y_0$, which gives $y_0^2=x_0^3-x_0+t_0$. The two algebraic frames and each normalized column thereby differ only by fixed nonzero scalars. In a common Hodge frame the two weight-one forms are linearly independent, since their automorphic representations have different prime-to-two conductors (one ramifies at $137$, the other at $73$); passing to a higher common level preserves that independence. Independence remains true modulo all sufficiently large primes: choose two fixed coefficient functionals detecting a nonzero two-by-two determinant and spread them out. Every nonzero scalar combination in each residue field has pole divisor bounded by the same fixed degree. It has at most that many zeros, counting multiplicities. Consequently the two columns of residues on the common unramified Hasse roots have rank two for every sufficiently large inert $p$, also when the scalars of a putative relation depend on $p$.

R33 implies $I_{*,F}=0$ at each original inert prime with infinite usual primary group. R58 propagates that equality within the genuine projected tame test space. Neither assertion says that the reductions at the other supersingular parameters above vanish. The calculation shows that even on the horizontal algebraic column such an implication would contradict the relative residues for each sufficiently large inert $p$. It does not preclude a different arithmetic comparison isolating the one central average.

Internal references: R23, R27, R33 and its all-$j$ supplement, R37, R44, R58 in this directory.
