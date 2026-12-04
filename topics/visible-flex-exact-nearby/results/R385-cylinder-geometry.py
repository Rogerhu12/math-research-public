"""Integer verification of the conditional R385 cylinder/triangle bounds."""
from fractions import Fraction as F


def q(s):
    return F(str(s))


M, T = 2048, 10**6
right_hand_side = 27*M**12*T**3


def floor_integrand(i):
    numerator = 3*M**6-3*i**3*M**3+i**6
    low, high = 0, 3*T+1
    while high-low > 1:
        mid = (low+high)//2
        if mid**3*numerator**2 <= right_hand_side:
            low = mid
        else:
            high = mid
    return low


floors = [floor_integrand(i) for i in range(M+1)]
beta_lower = F(sum(floors[:-1]), M*T)
beta_upper = F(sum(a+1 for a in floors[1:]), M*T)
assert beta_lower > q('1.766') and beta_upper < q('1.768')
A2_lower = 2*(1-q('.044')**2/2)/beta_upper
A2_upper = 2/beta_lower
assert A2_lower > q('1.129') and A2_upper < q('1.14')
J1_lower = 1+q('1.129')/3-(2-q('1.129'))/63
J3_lower = 1-9*q('1.14')/5-9*(2-q('1.129'))/55
assert J1_lower > q('1.36') and J3_lower > -q('1.20')
assert F(1, 2)+q('.60')/J1_lower < q('.942')
assert A2_lower > q('.942')+q('.05')/2
assert 1-q('.15')*(2+q('.05')*q('1.15'))/(1-q('.05')*q('1.15')) > q('.67')
assert F(333, 106)/3-2*q('.022') > q('1.003')

lam, alpha, height = q('.15'), q('.995'), q('.780')
offset = q('1.36')*lam
angle = alpha/2
held = 2*offset*(angle-angle**3/6)
assert held > q('.1945')
diameter = q('3.10')+height
assert height > diameter/5
assert held > diameter/20
assert q('.1165') > q('.03')*diameter

# One permitted marking budget; its actual C2 size is chosen by the
# already-proved stability of the full normal-ball inequality.
epsilon = F(1, 100000)
marked_diameter = diameter+2*epsilon
assert height > marked_diameter/5
assert q('.1945')-2*epsilon > marked_diameter/20
assert q('.11645') > q('.03')*marked_diameter

print('beta_lower_exact', str(beta_lower))
print('beta_upper_exact', str(beta_upper))
print('J1_lower_exact', str(J1_lower))
print('held_lower_exact', str(held))
print('conditional_old_D <= 3.10 and reach >= .1165 pay every marked geometry ratio')
