# Degree seven normal curvature at the same two endpoint ovals

**Proved.** For the [two endpoint ovals](R940-complete-position-density-through-both-poles-at-a-prescribed-moving-waist-with-607-separation.md) with intercept difference above $.607$, one can keep both endpoint *maps*, the same material labels and speed, the axis-exchange symmetry, the curvature range and the strict planar rolling margin, with a new real analytic interpolation. For this interpolation, and any smooth common Gaussian curvature $K(q)$ at the waist, there is a polynomial of degree seven in signed time for the meridian normal curvature with
$$
                  |p(a,q)\,n_{\rm poly}(a,q)-K(q)|\le
                                      2.5\cdot10^{-8}|K(q)|.                 \tag{1}
$$
Here $p$ is the actual angular curvature of the new interpolation. The earlier [degree 26 threshold](R940-a-common-fourth-jet-on-the-whole-moving-waist-and-the-sharp-cost-of-the-normal-time-polynomial.md) used angular curvature affine in time. We change the intermediate ovals themselves, hence the threshold does not apply. We make no degree-seven assertion for all coordinates or for the entire surface.

## A real factor of a degree-fourteen error

Let $\lambda\in[-.3005,.3005]$, first nonzero. Put
$$
 \epsilon=\frac{2\lambda^{14}}{1+\lambda^{28}},\qquad
 r_j=\frac{e^{ij\pi/7}+\lambda^2 e^{-ij\pi/7}}{2\lambda},
 \quad -3\le j\le3,\qquad
 Q_\lambda(a)=\sqrt{1+\epsilon}\prod_{j=-3}^{3}(1-a/r_j).
$$
Conjugate roots pair off and $|r_j|\ge(1/|\lambda|-|\lambda|)/2>1$. Thus $Q$ is real and positive on the time interval. It extends analytically at zero parameter by $Q_0=1$. Also $Q_{-\lambda}(a)=Q_\lambda(-a)$. With $T_{14}$ the Chebyshev polynomial,
$$
                 Q_\lambda(a)Q_\lambda(-a)=1-\epsilon T_{14}(a).             \tag{2}
$$
Indeed the fourteen roots on the left are the values $(w+w^{-1})/2$ for $w=e^{ij\pi/7}/\lambda$ with $j$ through all residue classes modulo fourteen. They are distinct as all $w$ have modulus above one, and $T_{14}((w+w^{-1})/2)=(w^{14}+w^{-14})/2$. The products agree at zero since $T_{14}(0)=-1$.

Choose $\lambda$ by the endpoint ratio
$$
       F(\lambda)=\frac{1+Q_\lambda(-1)}{1+Q_\lambda(1)}
                 =\frac{p_+(q)}{p_-(q)}                                   \tag{3}
$$
for the two prescribed angular curvatures at $a=1,-1$. This will give an analytic function $\lambda(q)$.

To verify invertibility take $\lambda\ge0$. With $c_j=\cos(j\pi/7)$ set
$$
 L(\lambda)=\frac{1+\lambda}{1-\lambda}
           \prod_{j=1}^3\frac{1+2\lambda c_j+\lambda^2}{1-2\lambda c_j+\lambda^2},
 \qquad m(\lambda)=\frac{1-\lambda^{14}}{\sqrt{1+\lambda^{28}}}.
$$
Then $Q(-1)=m L$ and $Q(1)=m/L$ by (2) and the identity
$(r_j+1)/(r_j-1)=((1+\lambda e^{-ij\pi/7})/(1-\lambda e^{-ij\pi/7}))^2$.
Each conjugate pair factor in $L$ increases, so $(\log L)'\ge2$. Direct differentiation gives $|(\log m)'|<.001$. Hence $F'>0$ for $\lambda\ge0$, and likewise on the negative interval since $F(-\lambda)=1/F(\lambda)$. At $.3005$ the bounds $c_1>.9009$, $c_2>.6234$, $c_3>.2225$, obtainable by the cosine Taylor formula through degree fourteen, give $L>14.478$, $m>.9999999$, and $F>14.477$. The required ratio never exceeds $4.67369/.32311<14.465$ and has the reciprocal lower bound by the integer proof in the linked fourth-jet result. This proves the analytic inversion, with $\lambda(\pi/2-q)=-\lambda(q)$.

## Pointwise pairing preserves the exact circumference

Put $\bar p=(p_++p_-)/2$, use $Q=Q_{\lambda(q)}$, and let
$$
 p(a,q)=2\bar p(q)\frac{1+Q(-a)}{2+Q(a)+Q(-a)},\qquad
 n_{\rm poly}(a,q)=\frac{K(q)}{2\bar p(q)}(1+Q(a)).
$$
The sum of the two rates at $a,-a$ is exactly $2\bar p$. They are interchanged by $q\mapsto\pi/2-q$. Thus (3) gives the required endpoints and $\int_0^{\pi/2} C p(a,q)\,dq=\pi/2$ at every time. Equation (1) follows from (2) because
$$
 \frac{p\,n_{\rm poly}-K}{K}
              =\frac{-\epsilon T_{14}(a)}{2+Q(a)+Q(-a)},\qquad
 0\le\epsilon<9.80\cdot10^{-8},\quad
 Q(a)+Q(-a)\ge 2\sqrt{1-\epsilon}.
$$
When $K=0$ both terms vanish. The exact normal curvature $K/p$ is also directly available.

To check the curvature range we show that $p(a,q)$ stays between its endpoint values. For $\lambda>0$ let $B(a)=\sqrt{Q(-a)/Q(a)}$. Each root contributes a positive derivative to $\log B$ since
$$
 \frac{d}{da}\log\frac{|r_j+a|}{|r_j-a|}
     =\frac{2\operatorname{Re}(r_j)(|r_j|^2-a^2)}{|r_j+a|^2|r_j-a|^2}>0.
$$
The real root alone gives $(\log B)'\ge1/r_0=2\lambda/(1+\lambda^2)$. On the other hand the absolute logarithmic derivative of $\sqrt{1-\epsilon T_{14}(a)}$ is at most $98\epsilon/(1-\epsilon)<.001\lambda$. Here $|T'_{14}|\le196$ follows from the sine multiple-angle inequality. Therefore $Q(-a)$ strictly increases and $Q(a)$ strictly decreases. For $\lambda<0$ reverse these monotonicities, and for $\lambda=0$ the rate is constant.

Finally define the actual normal angle by $A(q,a)=C\int_0^q p(a,v)\,dv$ and the actual position by the two integrals of the original waist prescription. All reflections hold by evenness of the rates across each axis and by the circumference identity. The bounds on planar support apply without modification. The first intercept is analytic and nonconstant by the different endpoints, so the same critical-radius argument works in any three-mirror completion satisfying the diameter requirement. The [full position spaces](R940-complete-position-density-through-both-poles-at-a-prescribed-moving-waist-with-607-separation.md) and [common fourth jet](R940-a-common-fourth-jet-on-the-whole-moving-waist-and-the-sharp-cost-of-the-normal-time-polynomial.md) may be used with this exact new $\gamma_a$ and $p$. Only the particular Taylor truncation of the former affine angle is specific to that angle. This result supplies the new data for the complete-sphere search, leaving the remaining common metric equations open.
