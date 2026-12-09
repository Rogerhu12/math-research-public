# Two positive periodic coordinate shears after the actual affine shape change

The input is the selected single affine-plus-local field G2 in run 48229319216, with its smooth spatial comparison tensor fixed. Its true initial diameter is at most 9.5458765665. The same two terminal material points give motion at least 2.9091338198. The image distance is at least 1.1758281588.

For each time use two consecutive maps on the marked periodic torus,
$$
(x,y)\mapsto(x+U(x,y),y)\mapsto (x+U(x,y),y+V(x+U(x,y),y)).
$$
Both scalar fields use periodic tensor-product quintic cardinal splines on a $9\times7$ grid with thirteen linear time knots. Evaluate the basis at the two actual material marks using their exact binary rational coordinates. Pick the two columns with greatest absolute nonzero determinant. Express those pivot coefficients over the rationals in terms of the other 61 coefficients. Each field vanishes at both marks. Their coordinates therefore remain fixed under the composed map, including the intermediate point at which the second shear is evaluated.

At every time knot, use rational arithmetic on the actual free binary coefficients and their exact rational pivots. Strict positivity of all $1+9(c_{i+1,j}-c_{ij})$ for the first shear ensures its first-coordinate derivative is positive. Positivity of all $1+7(d_{i,j+1}-d_{ij})$ gives the same result for the second shear along its second coordinate. These finite inequalities certify the whole torus and whole time interval since the derivative basis and time weights form nonnegative partitions of unity. Each shear has degree one on its periodic coordinate. Its inverse and both spatial derivatives vary continuously in time. Consequently all image sets, their reach, the initial diameter, and both certified material landmark trajectories are preserved.

For the velocity $v$ of the material change, the genuine first-jet variation is $\delta F_i=F_{ij}v^j+F_j\partial_i v^j$. The computation uses this variation for the maximum relative log eigenvalue and the distributed log norm. A quadratic model chooses proposals, with an independent derivative and transpose check. Each trial is assessed by evaluating the original registered physical world at the new coordinates and composing its complete six-jets with the actual two-shear map. The run retains all 121 phases, 1,612 labels, both focal signs and every potentially active rolling pair at those labels, and recomputes each sampled relative Gram tensor against the same fixed comparison metric. The independent geometry between sample stations and fixed-metric refinement remain open. The parent data and geometry bounds are recorded in [the affine result](R940-a-directed-difference-body-cover-releases-the-entire-initial-affine-shape-under-the-actual-diameter-and-landmark-limits.md).


## A true positive material coordinate change on the affine world

Run 48230976636, job 148054410326, accepted a $1/4$ step after evaluating the entire physical field at 121 phases and 1,612 relabelled materials. The maximum relative log eigenvalue declined from 0.150634918079 to 0.146654738638 and the weighted RMS from 0.048278915448 to 0.047732941203. The 1,586-coefficient model used 7,345 signed spectral rows. Its spectral and RMS derivative errors were below $1.25\cdot10^{-14}$ and $1.4\cdot10^{-17}$. Independent evaluations of the unmodified physical source six-jets agreed within $3.66\cdot10^{-11}$ in relative units.

The exact all-time lower bounds on the two one-coordinate derivatives are greater than 0.98485049 and 0.99326989. The two actual witness trajectories are fixed as rational identities. The finite focal and rolling ratios at working radius 0.955 are 0.999592695 and 0.999607827. The complete selected chart, original world registration and target are in artifact 16251325736, 27,380,981 bytes, SHA-256 `4c978bff8f8b31d114935420b50fbf2e8ae7466d924f8568a268ad4ae29e5312`.
