# Four saddle pulses turn a flat seat around a longitudinal axis without changing its axial position

**Proved.** Use world coordinates $(x,y,z)$ and let $Q_\theta$ act on the $(x,z)$ pair by
$$
                     Q_\theta(x,z)=(x\cos\theta-z\sin\theta,
                                                  x\sin\theta+z\cos\theta).
$$
Fix $0<\mu<.01$. There exist $\epsilon_0>0$, $c_0>0$ and a constant $A>0$ with the following property. For each $0<\epsilon<\epsilon_0$ take a rectangle
$$
          0\le u\le l=\epsilon(1+A\epsilon^2/2),\qquad |x|\le c_0\epsilon .
$$
A single $C^2$ metric admits $C^2$ embeddings, continuous in $C^2$ for the whole range $|\omega|\le .20$, with **exact affine ends**. In the first and last flat collars the maps are respectively
$$
                  x e_x+u e_y,\qquad
                  x Q_{\epsilon\omega}e_x+(\epsilon+u-l)e_y .              \tag{1}
$$
The entire pose change is rotation around the longitudinal axis of the two seats. Their axial separation stays exactly $\epsilon$. The absolute principal curvatures are below $.80$ and the reach of the small rectangle is at least one for all sufficiently small $\epsilon$. Four straight-ended strips occupying longitudinal fraction $1-\mu$ have strictly negative curvature in their interiors. The middle geodesic $x=0$ has length $l$, slightly greater than the axial separation.

These data permit arbitrary end-to-end repetition, including independent choices of sign on different cells. The two long sides are free. The small excess length and a sign-changing longitudinal curvature are used to vary the twist. With a straight middle geodesic at every time, the square of the mixed rate would be $-K$ all along it and continuity would fix that rate, precluding this variation.

## 1. Pulse data and two moment cancellations

Write $S=u/l$. Inside each successive quarter of $[0,1]$ use its central subinterval of length $(1-\mu)/4$. On each of these four intervals put
$$
            0\le s\le1,\qquad d=s(1-s),\qquad D=d/(d+\xi)
$$
where $s$ is the increasing affine parameter on the subinterval. Extend $D$ by zero on the gaps. Choose $\xi\in(0,.001)$ sufficiently small that $p=\int_0^1 D^3\,dS>.97$, possible by bounded convergence. Use the profiles
$$
 \begin{split}
       k_0&=c_j D^2,\qquad (c_1,c_2,c_3,c_4)=(1/6,-1/2,1/2,-1/6),\\
       g&=D^3/p,\qquad m_0=\omega g,\\
       f(S)&=\int_0^S k_0,\qquad G(S)=\int_0^S g,\qquad
             F(S)=\int_0^S f,\qquad A=\int_0^1 f^2 .
 \end{split}                                                                \tag{2}
$$
The rates are zero on the intervening open intervals. Integrals with no indicated measure here and in the endpoint equations use $dS$. The signs and weights give
$$
                         \int k_0=\int S k_0=0.
$$
Indeed the four equal shapes are symmetric about $1/8,3/8,5/8,7/8$ respectively. Thus $f(1)=F(1)=0$, $f$ is symmetric about $1/2$, and $\int f=0$. We also have
$$
                                   \int f g=0 .                             \tag{3}
$$
To see this, on a whole quarter $f$ is the sum of its midpoint value and an odd function around the midpoint. Its integral on the quarter is therefore its midpoint value divided by four. The weighted integral gives the same answer since $g$ is symmetric there with integral $1/4$.

## 2. An exact geodesic with all six prescribed end data

Choose a unit-speed curve $P$ and a frame $T,E,N$ by
$$
   P_u=T,\qquad T_u=kN,\qquad E_u=mN,\qquad N_u=-kT-mE ,
$$
starting at $P=0$ with $(T,E,N)=(e_y,e_x,e_z)$. The initial orientation here fixes our signs. The two rates $k,m$ will be close to $k_0,m_0$ and changed only inside one compact subinterval in the interior of the second pulse. Denote their primitives with respect to $S$ by $v,\tau$, both vanishing initially.

The following six rows are evaluated at $S=1$. Subscripts $x,y,z$ on the frame and position in this display mean scalar components.
$$
 \begin{array}{c|c}
                  \text{row}&\text{limit as }\epsilon\to0\\ \hline
 T_z/\epsilon &\int k\\
 (E_z-\sin(\epsilon\omega))/\epsilon& \int m-\omega\\
 P_z/\epsilon^2 & \int v\\
 (P_y-\epsilon)/\epsilon^3 &(A-\int v^2)/2\\
 T_x/\epsilon^2&-\int k\tau\\
 P_x/\epsilon^3&-\int(1-S)k\tau
 \end{array}                                                               \tag{4}
$$
The rows extend smoothly to zero in $\epsilon$ and in any finite set of smooth rate variations. Indeed in the $S$ parameter the frame equation is linear with coefficient $l$ times the rate matrix. Its integral series is analytic for linear rate variations and gives $T_z=\epsilon v+O(\epsilon^2)$, $E_z=\epsilon\tau+O(\epsilon^2)$, $N_x=-\epsilon\tau+O(\epsilon^2)$ at intermediate points. Next $T_x=-\epsilon^2\int_0^S k\tau+O(\epsilon^3)$ and $T_y=1-\epsilon^2 v^2/2+O(\epsilon^3)$, giving the table after integration.

All limiting rows vanish at the profiles (2). For the last two, use $\tau=\omega G$ and integrate by parts. The first uses (3), and the second uses
$$
            \int(1-S) k_0 G=\int fG-\int(1-S)fg=0.
$$
Both terms vanish by symmetry, since $G(1-S)=1-G(S)$.

For inversion vary $k$ and $m$ by arbitrary smooth functions of compact support in the chosen open interval. The first, third and fourth limiting rows have rank three on variations of $k$. Up to factors their weights are
$$
                 1,\qquad 1-S,\qquad \int_S^1 f .
$$
Independence follows by taking two derivatives since $f'=k_0$ is nonzero there. The second, fifth and sixth rows have rank three on variations of $m$, with weights up to sign
$$
                 1,\qquad \int_S^1 k_0,\qquad
                                     \int_S^1(1-v_1)k_0(v_1)\,dv_1 .
$$
Differentiate once for independence. Thus we can fix three smooth variations of each rate giving an invertible block triangular derivative for every $\omega$. The diagonal blocks are constant. The implicit function theorem with the compact parameter range now gives exact zeros of all six rows for sufficiently small $\epsilon>0$, with smooth coefficients $O(\epsilon)$ uniformly in $\omega$. Local solutions agree by uniqueness in a common small coefficient ball, for example by uniform contraction using the inverses at zero.

The curve therefore ends at $\epsilon e_y$ with $T=e_y$ and $E=Q_{\epsilon\omega}e_x$, since the frame is orthonormal and near the starting one. This is the full prescribed position and frame. The curve is straight on the flat collars.

## 3. Positive width with one fixed metric

On a pulse let $l_p=l(1-\mu)/4$ be its arclength, so $du=l_p\,ds$. Use the Fermi metric
$$
          H^2 du^2+dx^2,\qquad H=1+32 x^2 d^6,\qquad K=-64 d^6/H .          \tag{5}
$$
Off the pulses put $H=1$. Now $x$ is the transverse material coordinate. For clarity write $Y=x/l_p$. In the orthonormal material frame $(H^{-1}\partial_u,\partial_x)$ write the second form as $(k,m,n)$ in the order longitudinal, mixed, transverse. Let
$$
                 k=d^2 U,\qquad m=d^3 V,\qquad n=d^4 W,\qquad
                              W=(V^2-64/H)/U .
$$
At $Y=0$ take the exact rates obtained in Section 2. The resulting $U,V$ on each pulse are smooth data with uniform bounds on every fixed finite number of derivatives. Also $|U|$ has a positive lower bound, using the fixed $\xi$, the compact support of the variations and sufficiently small $\epsilon$. Negative as well as positive signs of $U$ are allowed on different pulses.

The Codazzi equations are
$$
               (Hk)_x=m_u+H_x n,\qquad (H^2m)_x=H n_u .
$$
Thus, with $H=1+32l_p^2Y^2 d^6$,
$$
 \begin{split}
   U_Y&=H^{-1}(3d' V+d V_s)+(H_Y/H)(d^2 W-U),\\
   V_Y&=H^{-1}(4d' W+d W_s)-2(H_Y/H)V .
 \end{split}                                                                \tag{6}
$$
These equations are regular up to the ends. The principal matrix is
$$
           \frac dH
           \begin{pmatrix}0&1\\ -W/U&2V/U\end{pmatrix}.
$$
The variables $(V\pm 8/\sqrt H)/U$ diagonalize it with exchanged speeds multiplied by $d/H$, exactly as in the [full-width bend](R940-a-full-width-saddle-bend-between-two-straight-flat-edges-with-exact-plate-poses-and-thirty-eight-percent-motion.md). The sign of $U$ changes only the ordering of the two distinct variables. The small-time transport proof there applies uniformly including at $l_p=0$ in (6). In detail the sources and speeds are smooth on a common compact range separated from $U=0$ and the speed factor $d$ prevents characteristics leaving $[0,1]$. Iterating with the preceding speeds and sources on a sufficiently small fixed $|Y|$ interval preserves a common bound on the first two $s$ derivatives by the differentiated transport equations. In the supremum norm successive differences contract by a constant times the interval size using the common first derivative bound. Interpolation and (6) give continuous $C^1$ solutions with continuous dependence on the data. Higher interior regularity as needed follows by the same differentiated estimates with smooth data.

At both pulse ends the full shape operator vanishes and $H=1,H_u=H_x=0$. The frame and position equations thus integrate to an immersion matching the middle data and joining to the affine flat gaps. For example integrate in $x$ from the given curve with $X_x=E$, $T_x=mN$, $E_x=nN$, $N_x=-mT-nE$. The longitudinal equations
$$
   X_u=HT,\qquad T_u=-H_x E+H kN,\qquad
                 E_u=H_x T+H mN,\qquad N_u=-H(kT+mE)
$$
hold by (5),(6) and uniqueness of the corresponding linear compatibility equations. The signs use the choice $T_u=kN$ on the middle line. The affine gaps and (1) follow at once from the station data. This proves the common-metric assertion.

For the rates, at $Y=0$ we have $|k|\le .5+o(1)$ and $|m|\le .2/.97+o(1)$. Also
$$
     |n|\le 6\left((.2/.97)^2+64(1/4+\xi)^2(1/4)^4\right)+o(1)<.36 .
$$
Here $d^6/D^2=d^4(d+\xi)^2$ and the small changes have compact support away from the ends. The row sums of the absolute shape entries are below $.72$ for small $\epsilon$. Uniform small-$Y$ bounds from (6) therefore give a common $c_0>0$ with absolute principal curvatures below $.80$ throughout $|x|\le c_0\epsilon$. The connection coefficients in $(u,x)$ are $O(\epsilon)$ and $H=1+O(\epsilon^2)$. Consequently the full second derivative norm in any unit material direction is below $.81$ for small $\epsilon$. Integration over the rectangle from the initial frame gives derivative difference $O(\epsilon)$ from a plane. Thus the chord between any two labels bounds their separation times $1-O(\epsilon)$ from below. At two nearest labels of a center of distance $b$ the one-sided derivative and Taylor's formula on the segment instead bound the squared chord by $.81 b$ times the squared label distance. This proves embedding and reach at least one, including corners.

## 4. A uniform chart for joining the sides

The following form of the estimates is useful on the small physical scale. Work in the initial Cartesian frame of the cell, use the physical $y$ as longitudinal coordinate and denote physical horizontal coordinates by $(x,z)$. Near the middle line the exact surface is a graph
$$
                         z=\epsilon^2 U_0(x/\epsilon,y/\epsilon).
$$
The choice of $U_0$ here is unrelated to the coefficient $U$ in (6). The domain contains a fixed smaller transverse window in the scaled variables and the entire axial interval, by the derivative closeness to the plane and the affine end collars, which may be continued. The scaled slopes are bounded and the scaled Hessian norm is below $.81$ for small $\epsilon$, by the curvature bound and physical slopes $O(\epsilon)$. At scaled transverse position zero,
$$
    U_0(0,S)=F(S)+O(\epsilon),\quad
    \partial_S U_0(0,S)=f(S)+O(\epsilon),\quad
    \partial_1 U_0(0,S)=\omega G(S)+O(\epsilon).                            \tag{7}
$$
Indeed (4) gives longitudinal projected coordinate $\epsilon S+O(\epsilon^3)$ and transverse projected coordinate $O(\epsilon^3)$ on the middle line. Its height is $\epsilon^2 F(S)+O(\epsilon^3)$ and the two tangent heights in the frame are $\epsilon f(S)+O(\epsilon^2)$ and $\epsilon\omega G(S)+O(\epsilon^2)$. The bounded graph Hessian permits the indicated coordinate changes. The estimates remain valid in the extended end collars with $F=f=0$ and $G=0$ or $1$ respectively.
