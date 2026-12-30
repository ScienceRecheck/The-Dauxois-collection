"""Checks of the printed expressions. These calculations do not simulate the chain."""
from texts import write
import numpy as np
from scipy.special import zeta
from math import sin,pi,sqrt,cos
# Pair Hamiltonian, five monomials from (9), G*J = 1. Keep test states away from the cutoff.
a=np.diag(np.sqrt(np.arange(1,9)),1)
n=np.kron(a,np.eye(9))
m=np.kron(np.eye(9),a)
H=n.T@n@n@m.T + n@m.T@m.T@m + n.T@n.T@n@m + n.T@m.T@m@m - 4*n.T@n@m.T@m
assert np.max(abs(H-H.T))<1e-12
C=n@H-H@n
cols=[9*i+j for i in range(6) for j in range(6)]
checks=[]
for k in (4,2):
    Q=n@n@m.T+m.T@m@m+k*n.T@n@m-4*n@m.T@m
    z=(C-Q)[:,cols]
    checks.append([k,len(cols),np.max(abs(z)),np.linalg.norm(z),k-2])
assert checks[-1][2]<1e-12
write('commutator','factor states max_error Frobenius_norm uniform_residual',checks)
checks=[]
for d in (1,2,3):
    def omega(x):return sqrt(4*(d-1)+4*sin((pi+x)/2)**2)
    dx=.0001
    val=(omega(dx)-2*omega(0)+omega(-dx))/dx**2
    checks.append([d,1/(2*sqrt(d)),val,-1/(2*sqrt(d))])
write('curvature','d P39 P38_finite_difference P38_analytical',checks)
write('zeta','alpha n negative_zeta_printed negative_zeta_even',[[2.5,1,-zeta(1.5),-zeta(.5)]])
