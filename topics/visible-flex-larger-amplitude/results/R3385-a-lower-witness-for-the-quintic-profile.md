# R3385. A lower witness for the quintic profile

The true R2698 maximum over the full R3353 motion is in $(1.33384813115,1.3359651)$ ppb. The maximum occurs on the left attachment by R3361. This remains true with the R3341 and R3345 extensions.

In R3353's shoulder cell 341 from zero take local radial coordinate $.6328125$ and angle $1.101014710504919$, both rounded to binary64, and take $v=495/1000$ exactly. Write $g$ for the R2698 Gram at this point. For $u=v(1-v)$ set
$$
 E=10^9\left(\frac{G(X+uA)}{1-10^{-9}u c(v)}-g\right),\qquad
 m=\tfrac12\operatorname{tr}(g^{-1}E).
$$
[Run 49222164059](https://github.com/Rogerhu12/math-research-public/actions/runs/49222164059) evaluates the three differentiated fields at these coordinates as in R3313, using the exact R3353 waist changes and 640-bit ball arithmetic. The result gives
$$
 m>1.223691677089,\qquad
 \sqrt{m^2-\det E/\det g}>.110156454064.
$$
Their sum is the larger generalized eigenvalue and yields the lower bound. The upper bound is R3353. Report SHA-256

    6d0d7288f7d1ee8ef485fab6998bdae818ead420b04050f10de8a0895168fb33
