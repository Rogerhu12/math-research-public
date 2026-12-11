# R1981 Exact height control and its cost for counterturns in both arms

An additional reverse arc on the long arm gives an explicit two-parameter variation upstream of the free face. Its maximum drop at fixed reverse angle occurs when the two remaining straights have the same length. The effect on the opposite polar flat has a fixed sign. We also report the measured scalar budgets in a rectangular model before the angular clipping.

## Endpoint equations

Take the R1925 constants $d=5.09,Q=.67,w=1.004/Q,L=6.14$, keep the initial long core corner $(A,C)$ and the short arm parameters $a=\arccos(-q), O,Z$. The long arm starts its positive unit turn with tangent angle $\pi-a$, in radial-height coordinates. It turns up to $\lambda$, travels straight for t, turns backwards by e to $\tau=\lambda-e$, travels straight again for $B-t$, and finishes with a positive unit turn up to $\pi$ and the flat of length m. Thus
$$
 P=L-a-m,\qquad B=P-2e,\qquad 0\le t\le B.
$$
We require $0\le e<P/2$ and admissible positive turns with $0<\tau\le\lambda<\pi$. Individual choices may fail the geometric conditions.

In interior centre coordinates the positive turns are vertices, the straights translate, and the reverse turn becomes an arc of radius two. Using complex coordinates for the two components, the displacement to the top corner satisfies
$$
 m-A+i(H-C)=e^{i\tau}\big[D+iG\big],
$$
where
$$
 D=B+2\sin e-t(1-\cos e),\qquad G=2(1-\cos e)+t\sin e .
$$
Indeed the two straight displacements have sum $e^{i\tau}(B-t+t e^{ie})$ and the arc contributes $2 e^{i\tau}(\sin e+i(1-\cos e))$. For $R^2=D^2+G^2>(A-m)^2$ the upper branch is
$$
 H=C+\sqrt{R^2-(A-m)^2},\qquad
 \tau=\arccos((m-A)/R)-\arg(D+iG).
$$
In the frame turned by $e/2$ the squared length is
$$
 R^2=\big(B\cos(e/2)+4\sin(e/2)\big)^2+
       4(t-B/2)^2\sin^2(e/2).
$$
Thus for fixed positive e the least possible algebraic length occurs at $t=B/2$. A given length within the attainable interval gives the two splits explicitly up to exchanging them. More precisely the minimum length and maximum squared length on the closed split interval are
$$
 R_{\min}=B\cos(e/2)+4\sin(e/2),\qquad
 R_{\max}^2=B^2+4B\sin e+8(1-\cos e).
$$
Their derivatives with respect to e are $-B\sin(e/2)/2$ and $-4B(1-\cos e)$. Here $P<2\pi$ and $e<\pi$. Both decrease strictly from the original values $P,P^2$. Every new admissible reverse turn lowers H at fixed m, even before imposing the limits on central widths. If $R_{\min}\le A-m$ the centre split may no longer be admissible.

Keep the short offset $\delta$ fixed and solve as in R1925 for $v=\min(T,a)-\delta$, the positive straight b and the short polar flat M. On the branch $0<v\le T<\pi,\ b>0$, differentiation gives, for $T<a$,
$$
 H'=b+4\cos(v/2)\frac{\sin((T-v)/2)}{\cos(T/2)},\qquad
 M'=-b\tan(T/2)+\frac{2(\cos T-\cos v)}{1+\cos T}.
$$
For $T>a$ only the first term in each formula remains. These derivatives are with respect to T. Consequently lowering H along this branch decreases T and **increases M**. The extra long bend alone cannot also shrink the short polar flat.

## A screen without the angular clip

Run 48788566713, job 149995226068, probes 32768 scrambled Sobol inputs at each of fifteen q values. For unit cube coordinates $(r_1,r_2,r_3,r_4)$ the inputs are
$$
 m=.006+.40r_1^2,\quad e=.006+1.75r_2,\quad
 t/B=.005+.93r_3,\quad \delta=2.5(r_4-.6)_+ .
$$
The short-root bisection takes 40 steps and requires the height residual below $10^{-6}$. Other screens include width, turn ordering and straight length. Section coefficients are evaluated at eight Gauss nodes per height interval separated by a change in either profile.

Specifically for rectangular core half-widths $x(z),y(z)$, write the increasing-height tangent angles as $\alpha,\beta$, with $x'=\cot\alpha,\ y'=\cot\beta$. The smooth wall areas per sector per height are $y/\sin\alpha$ and $x/\sin\beta$. Multiply by the corresponding profile curvatures, either $0$ or $-1/2$, for the face curvature terms. The common edge contributes
$$
 \arccos(\cos\alpha\cos\beta)\sqrt{1+x'^2+y'^2}.
$$
The remaining horizontal edges contribute their angles times the relevant widths. The reported quantities apply the formal R1937 unit parallel coefficients to this model.

A local filter tests the two incident generators along the rectangle corner. With $W=1+x'^2+y'^2$, let
$$
 U=-2\kappa_x(1-y'^2/W),\qquad V=-2\kappa_y(1-x'^2/W).
$$
These are the two costs along the unit edge tangent from the separate radius-two circular inequalities, with a zero cost for a plane. The combined test $aU+bV\le|a n_x+b n_y|$ for every $a,b\ge0$ is equivalent to
$$
 \cos\alpha\cos\beta-UV+\sqrt{(1-U^2)(1-V^2)}\ge0
$$
by squaring and testing a quadratic on the positive quadrant. The numerical filter uses a tolerance of $10^{-7}$ at the samples. It does not test the other normal cones.

| q | Geometric screen | Also local filter | Smallest area | Smallest area with $m>.15$ |
| ---: | ---: | ---: | ---: | ---: |
| .06 | 5218 | 2930 | 201.159 | 205.615 |
| .11 | 7462 | 4432 | 203.361 | 207.171 |
| .16 | 13140 | 9131 | 204.563 | 208.464 |
| .21 | 24865 | 18480 | 205.708 | 210.224 |
| .26 | 27749 | 18110 | 207.889 | 211.528 |
| .31 | 28328 | 15159 | 208.904 | 212.682 |
| .36 | 28461 | 11988 | 210.416 | 213.933 |
| .41 | 28005 | 9626 | 211.169 | 214.561 |
| .46 | 26947 | 7800 | 211.721 | 214.750 |
| .51 | 25509 | 5837 | 211.804 | 214.769 |
| .56 | 22776 | 3738 | 211.233 | 214.733 |
| .61 | 16439 | 1539 | 210.959 | 214.856 |
| .64 | 10770 | 442 | 211.193 | 214.816 |
| .655 | 6033 | 93 | 210.890 | 214.558 |
| .665 | 2107 | 3 | 211.085 | none |

The closest sampled unrestricted pair to $(204.93092,114.20490)$ at $.06$, weighting the curvature error by three before taking the Euclidean norm, was approximately $(205.13991,114.20973)$. At $.46$ this rose to $(212.25217,115.01124)$. These pairs have long flats .10830 and .00604 to five places. At $.665$ the closest surviving pair used reverse angle .00732. No continuous search or lower bound over the parameter ranges follows from the samples.

In particular these reduced-wall measurements do not account for the angular cut necessary to preserve the original ruling endpoints. They neither certify a complete sphere nor imply a bound for the clipped area. R1977 also requires any use of this freedom to address the first terminal development if the original exchanged arcs are retained.

Artifact 16524409502 contains `double_probe.npz` with SHA256 `abda87ec9c0e43915030d8b0ff88fd23547db05a1c7ef32e5a059318467f17f2`. The [manifest](../notes/r1981-131.json) restores the source using the R1839 loader.
