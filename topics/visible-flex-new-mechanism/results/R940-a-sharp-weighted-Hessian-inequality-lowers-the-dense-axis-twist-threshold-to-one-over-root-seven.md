# A sharp weighted Hessian inequality lowers the dense-axis twist threshold to one over root seven

**Proved.** In the general limiting statement of the [dense station test](R940-a-dense-row-of-flat-seats-imposes-a-stricter-limit-on-the-twist-of-any-thick-completion.md) the following stronger bound holds at each interior point
$$
   7\max(\omega_0^2,\omega_1^2)-6\min(\omega_0^2,\omega_1^2)\le r^{-2}.       \tag{1}
$$
In particular a change from constant transverse normal to a rate exceeding $1/(\sqrt7\,r)$ cannot survive on any sequence of thick closed completions with a dense row and common-metric errors tending to zero. When a family of limiting rates passes continuously through zero at a fixed station, the bound applies separately from that zero to every other time at the station. The argument permits changing metrics and geometry throughout the sequence, as in the linked result.

## 1. The weighted inequality

Let $z$ be a real $C^2$ function compactly supported in the open half-plane $x>0$. With the Frobenius norm of its Hessian,
$$
   \int_{x>0}\frac{|D^2z|^2}{x}\,dx\,dy
                       \ge 14\int_{x>0}\frac{|z_y|^2}{x^3}\,dx\,dy .          \tag{2}
$$
The constant in this function inequality is optimal. Sharpness of the geometric bound (1) is not asserted.

For the proof use smooth functions first and take the Fourier transform in $y$. After setting $t=|k|x$ for a nonzero frequency $k$, both sides have the same factor $|k|^4$. The required identity on each frequency uses $m(t)=t^3 e^{-t}$ and $Z=m w$,
$$
 \int_0^\infty
    \left(\frac{|Z''|^2+2|Z'|^2+|Z|^2}{t}
                       -14\frac{|Z|^2}{t^3}\right)dt
   =\int_0^\infty\frac{m^2}{t}
                  \left(|w''|^2+\frac{10}{t}|w'|^2\right)dt.              \tag{3}
$$
Indeed
$$
      (m''/t)''-2(m'/t)'+m/t=14m/t^3 .
$$
Expand the squares and integrate by parts. The coefficient of $|w|^2$ vanishes by this equation, while the coefficient of $|w'|^2$ is
$$
        \frac{2m'^2-4mm''+2mm'/t+2m^2}{t}=10m^2/t^2 .
$$
This works for complex modes by taking real parts or treating the components separately. Parseval proves (2), and convolution gives the $C^2$ version. To verify optimality take one frequency of magnitude one with $Z=m$, smoothly cut off below $t=\epsilon$ and above $t=1/\epsilon$. The cost on the right of (3) tends to zero. At the small end even the second derivative cost is $O(\epsilon^2)$ for a transition of width $\epsilon$, and the large end has exponential decay. For each fixed cut profile multiply by $\cos y$ times a smooth compact cutoff of $y/L$ equal to one near zero. Dividing integrals by $L$ and sending $L$ to infinity gives the single-frequency ratio, by averaging the squared trigonometric factors and the vanishing contributions of cutoff derivatives. This proves the optimal constant.

## 2. The transverse Hessian budget

Use the notation of the dense station proof. The source graph is
$$
           P(x,y)=(xE_0(y)+z(x,y)N_0(y),y),\qquad
           E_0'=\omega_0 N_0,\quad N_0'=-\omega_0 E_0 .
$$
All estimates below first hold on a fixed small positive $x$ interval separated from zero and a compact inner $y$ interval, up to errors vanishing as the station mesh, station data errors and common-metric errors vanish. These $o(1)$ terms are uniform on each such rectangle. The local lift and graph estimates in the linked proof give
$$
             z=O(x^2)+o(1),\qquad |\nabla z|=O(x)+o(1).
$$
The derivative bound in $x$ also follows by taking the dot product of $P_x$ with the actual normal. The second form in the given coordinates, with suitable normal sign, differs from
$$
            \begin{pmatrix} z_{xx}&z_{xy}+\omega_0\\
                            z_{xy}+\omega_0&z_{yy}\end{pmatrix}
$$
by $O(x)+o(1)$. Indeed in each entry the corresponding second derivative of $z$ has coefficient $1+O(x^2)+o(1)$, and the remaining terms after projection have the indicated leading orders. The coordinate metric is $I+O(x^2)+o(1)$, so the curvature bound first bounds each second derivative, then gives
$$
       |D^2z|^2+4\omega_0 z_{xy}+2\omega_0^2\le 2r^{-2}+O(x)+o(1).
$$
Let $\psi$ be a fixed smooth cutoff compactly supported in the interior of the $y$ interval. Integrating the mixed term by parts in $y$ and using $z_x=O(x)+o(1)$ yields
$$
        \int\psi^2 |D^2z|^2\,dy
          \le 2\int\psi^2(r^{-2}-\omega_0^2)\,dy +O_\psi(x)+o(1).            \tag{4}
$$

## 3. Comparing energies on a logarithmic range

Fix a short inner interval $I=[u,v]$ of length $l$, with $E_1(u),E_1(v)$ at acute or zero angle, and choose $\psi=1$ on $I$. Write
$$
                 G_I=\frac{|E_1(u)-E_1(v)|^2}{l^2}
                              -\frac1l\int_I\omega_0^2\,dy .
$$
The target chord estimate (3) in the dense station proof and the source path on $x=\text{constant}$ there give
$$
               \int_I |z_y|^2\,dy
                    \ge x^2 l\,G_I-O_I(x^3)-o(1).                         \tag{5}
$$
In fact the squared target chord is at least $l^2+x^2 |E_1(u)-E_1(v)|^2-O_I(x^3)-o(1)$. The source length squared is bounded above by $l$ times the integral of $1+(x\omega_0+z_y)^2+\omega_0^2 z^2$. Integrate the cross term by parts on $I$ to get (5) from the vanishing length distortion.

Use a smooth transverse cutoff $\chi$ supported on $a\le x\le b$, equal to one for $2a\le x\le b/2$, with $0<4a<b$ small and $b$ fixed. Take $|x\chi'|+|x^2\chi''|$ uniformly bounded. Apply (2) to $\chi\psi z$. In the following bounds take the sequence limit first for fixed $a,b$. The left side of (2) is bounded above by
$$
                  2\log(b/a)\int\psi^2(r^{-2}-\omega_0^2)\,dy+O_\psi(1)
$$
by (4). Indeed the additional Hessian terms from $\psi$ cost $O_\psi(x)$ pointwise in the squared norm, and those from $\chi$ cost $O_\psi(1)$ confined to two intervals of total logarithmic length $\log4$. These bounds use the graph estimates above and are uniform as $a$ decreases after the sequence limit. The right side is at least
$$
                  14\log(b/(4a))\,l\,G_I-O_I(1)
$$
by restricting the integral to $I$ and $2a\le x\le b/2$ in (5). These comparisons use just upper and lower limits of integrals, with no passage to a differentiable limiting registration.

Divide by $\log(b/a)$, let $a$ tend to zero, then let $\psi^2$ tend boundedly to the indicator of $I$. This gives
$$
             7\,l\,G_I\le\int_I (r^{-2}-\omega_0^2)\,dy .
$$
Shrinking $I$ to any interior station gives $7\omega_1^2-6\omega_0^2\le r^{-2}$. Interchanging the two poses proves (1).
