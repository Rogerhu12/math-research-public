# The positive curvature required to tilt two flat circular mouths across an arbitrary middle region

**Proved.** Let a $C^2$ immersed annulus leave two round flat tangent mouths toward their interiors, with the two boundary circles traversed once, as in the [all-negative case](R940-two-round-flat-tangent-mouths-force-a-saddle-annulus-to-be-coaxial-by-rearranging-its-normal-area.md). Allow **any** middle region, including repeated curvature sign changes and no rotational metric there. Only the two end collars in the following statement have prescribed form. They are disjoint and each has coordinates measured from its own mouth with
$$
  ds^2+R_i(s)^2d\theta^2,\qquad
  R_i'(0)=-1,\qquad
  h_i=R_i''/R_i=-K>0\quad (0<s\le S_i).
$$
Use angular traversals representing the same homology class on the annulus. Assume each $R_i$ is $C^2$ and each $h_i$ is nondecreasing on its collar, locally absolutely continuous away from zero. First take both cuts at the geodesic waists $R_i'(S_i)=0$.

Let $e_i$ be the unit oriented area direction of mouth $i$, $\beta\in[0,\pi]$ their angle, and
$$
 \begin{split}
       J&=\frac1{2\pi}\int K_+\,dA,\qquad
       H_i=h_i(S_i)\int_0^{S_i}R_i(s)\,ds\ \ge1,\\
       a_i&= R_i(S_i)^2-e_i\cdot
                 \frac1{2\pi}\oint_{s=S_i}X\times dX\ \ge0,\\
       C&=\max\left\{
               H_1,\ H_2,\
               |H_1e_1-(H_2-1)e_2|,\
               |(H_1-1)e_1-H_2e_2|
                       \right\}.
 \end{split}
$$
Then
$$
  \boxed{\quad
       1-\cos(\beta/2)+\tfrac12\sum_{i=1}^2 h_i(S_i)a_i
                  \ \le\ J\big(C+\sin(\beta/2)\big).
        \quad}                                                             \tag{1}
$$
In particular if the mouths turn by a right angle and $H_i\le2$, then $J\ge(1-1/\sqrt 2)/(\sqrt 5+1/\sqrt 2)$. For oppositely directed mouths the lower bound is $J\ge1/(H_1+H_2)$. A normal tube of radius $r$ requires area at least $2\pi r^2 J$ in the positive part alone, and at least $4\pi r^2(1+J)$ in the whole annulus. The middle may have an entirely different geometry from the end collars. In a motion with fixed intrinsic metric, $J$ and $H_i$ are fixed and (1) applies at every time.

The proof gives a more general test for cuts before the waists, and an integral test keeping the actual normals of the positive region. These are necessary conditions. They do not supply an isometric filling.

## 1. The signed normal area

Give the sphere the measure $d\sigma=d\omega/(2\pi)$ of total mass two. Fix the annulus normal $N$ agreeing with $X_s\times X_\theta/R_1$ at the first collar. At the second collar the inward-coordinate normal is $-N$. Define
$$
                q_1(n)=e_1\cdot n,\qquad q_2(n)=-e_2\cdot n .
$$
For a negative portion use the image measure under $N$ of $(-K)dA/(2\pi)$, counting multiplicity. Write $\mu_i$ for these measures on the full end collars, and $\nu$ for the same measure on the negative part of the middle. Use $\lambda$ for the image measure of the positive part with weight $K\,dA/(2\pi)$, of mass $J$. The exact equality of measures is
$$
                       \mu_1+\mu_2+\nu=d\sigma+\lambda .                   \tag{2}
$$
In fact closing each boundary circle to its constant normal gives a continuous sphere map, so the signed image measure is constant times $d\sigma$ by degree and the area formula. One can work at regular values away from the two boundary images. The critical image has area zero by the area formula for the $C^1$ normal map. Gauss–Bonnet gives $\int K\,dA=-4\pi$ because both boundary geodesic curvature integrals are $2\pi$, proving the constant in (2). Equivalently in the collar frame the geodesic acceleration at either mouth is $-R_i'(0)T/R_i(0)$ pointing inward. The same equality of total masses gives the asserted area estimate under $|K|\le r^{-2}$.

## 2. Accumulation of excess area in either end collar

Allow a cut at any $S_i$ with $p_i=R_i'(S_i)\in(-1,0]$. Work on one side temporarily omitting $i$, writing $p=R'(s)$ and $\mu_s$ for its normal measure up to $s$. Its mass is $1+p$. Define
$$
    d(s)=\int q\,d\mu_s+(1-p^2)/2,\qquad
    a(s)=R(s)^2-e\cdot\frac1{2\pi}\oint_{s}X\times dX .
$$
The projected area inequality gives $a\ge0$ and $d'=-h a'/2$, by the same direct differentiation as in the all-negative case. Here $d$ can be negative. Its negative part is controlled by $\lambda$ on the sphere. Indeed
$$
       d(s)=\int(q-p)\,d\mu_s+\int(p-q)_+\,d\sigma
                 \ \ge\ -\int(p-q)_+\,d\lambda,                             \tag{3}
$$
using $\mu_s\le d\sigma+\lambda$ from (2). The integral against $d\sigma$ is $(1+p)^2/2$.

As $s\downarrow0$, both $a$ and $d/h$ tend to zero because $|d|\le 2(1+p)$ and $1+p\le s\,h(s)\max R$. Integrating $(a+2d/h)'=-2dh'/h^2$ and using (3) yields
$$
     d(S)+\tfrac12 h(S)a(S)\le\int G(q)\,d\lambda,\qquad
     G(q)=h(S)\int_0^S (p(s)-q)_+\frac{h'(s)}{h(s)^2}\,ds .                 \tag{4}
$$
In particular with $p_*=p(S)$,
$$
       0\le G(q)\le c(p_*-q)_+,\qquad
            c=\frac{h(S)\int_0^S R\,ds}{1+p_*}-1\ge0 .                      \tag{5}
$$
To check the bound, $(p(s)-q)_+/(1+p(s))$ is nondecreasing for $q\in[-1,1]$, and integration by parts gives
$$
       \int_0^S (1+p)\frac{h'}{h^2}\,ds
                  =\int_0^S R\,ds-\frac{1+p_*}{h(S)} .
$$
This also justifies integrability at the flat rim.

## 3. Both collars compete for the same normals

Use any real number $z$ and put
$$
       L_z(n)=\max\{p_1-q_1(n),\ p_2-q_2(n),\ z\}.
$$
The mass of $\nu$ is $J-p_1-p_2$. By (2) and the two representations of $d$ in (3),
$$
 \sum_i d_i(S_i)\ \ge\
       \sum_i\frac{(1+p_i)^2}{2}
        -\int L_z\,d\sigma-\int L_z\,d\lambda+z(J-p_1-p_2).
$$
Consequently (4) gives the test
$$
 \begin{split}
   \sum_i\left(\frac{(1+p_i)^2}{2}+\frac{h_i(S_i)a_i}{2}\right)
                      -\int L_z\,d\sigma-z(p_1+p_2)
   &\le\int \left(L_z-z+G_1(q_1)+G_2(q_2)\right)d\lambda\\
   &\le J \max_{|n|=1}
             \left(L_z-z+\sum_i c_i(p_i-q_i)_+\right).                     \tag{6}
 \end{split}
$$
In particular with $z=0$ the part on the left independent of the area deficits is the overlap integral
$$
             \int\min\{(p_1-q_1)_+,(p_2-q_2)_+\}\,d\sigma.
$$
The maximum in (6) needs only twelve choices, by selecting a term of $L_z$ and choosing the linear or zero branch for each positive part. The maximum of $b+v\cdot n$ is $b+|v|$.

Finally let $p_1=p_2=0$ and $z=-\sin(\beta/2)$. The maximum of $-q_1$ and $-q_2$ is bounded below by their average, whose minimum is $z$. Thus $L_z=\max(-e_1\cdot n,e_2\cdot n)$, with integral $\cos(\beta/2)$ by writing the maximum in terms of the sum and the absolute difference. Also $c_i=H_i-1$. In the last maximum in (6), select first $-q_1$ or $-q_2$. In taking the maximum over these two choices, at least one can be chosen nonnegative whenever either is nonnegative. Where both are negative the added positive parts vanish and the value before subtracting $z$ is at most zero. Thus the coefficient of the chosen nonnegative branch is increased to $H_i$, and the other coefficient is either zero or $H_{3-i}-1$. The four resulting vector norms are bounded by $C$. This proves (1).
