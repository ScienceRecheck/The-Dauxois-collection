"""Recalculate the linear rates in Onuki et al., Table 1, without running external code."""
from texts import write,csv
from math import sqrt
from math import cos,sin,log,pi
import numpy as np
from scipy.integrate import solve_ivp
def growth_rate(ro,e,n,t,nu,tol):
    # Time in units of 1/f. Eliminate pressure using d(k.u)/dt=0, dk/dt=-B^T k.
    r=1/(1-e)
    a=ro/(1+(1-e)**2)
    b=a*(1-e)**2
    w=sqrt(a*b)
    T=2*pi/w
    B=np.array([[0,a,0],[-b,0,0],[0,0,0.]])
    C=np.array([[0.,-1,0],[1,0,0],[0.,0,0]])
    A0=np.zeros((4,4))
    A0[:3,:3]=-B-C
    A0[2,3],A0[3,2]=n,-n
    P=A0[:3].copy()
    P[:,:3]-=B
    def fun(s,y):
        k=np.array([cos(w*s),-r*sin(w*s),t])
        A=A0.copy()
        A[:3]-=np.outer(k,k@P)/(k@k)
        return (A @ y.reshape(4,4)).ravel()
    result=solve_ivp(fun,(0,T),np.eye(4).ravel(),method='DOP853',rtol=tol,atol=tol/100)
    assert result.success
    M=result.y[:,-1].reshape(4,4)
    assert np.max(abs(np.array([1.,0,t,0])@(M-np.eye(4))))<1e-5
    kx=2*pi/(t*200)
    return log(max(abs(np.linalg.eigvals(M))))/T - nu/1e-4*kx**2*((1+r**2)/2+t**2)
def run():
    out=[]
    for row in csv.DictReader(open('results/onuki.tsv'),delimiter='\t'):
        i=int(row['id'])
        ro,e,n,t,g,tc=(float(row[k]) for k in ['Ro','e','N_over_f','published_tangent','published_growth','input_tangent'])
        nu=1.e-4 if i<3 else 1.e-6
        x=growth_rate(ro,e,n,t,nu,1.e-10)
        y=growth_rate(ro,e,n,tc,nu,1.e-10)
        z=growth_rate(ro,e,n,t,nu,1.e-8)
        out.append([i,g,x,x-g,y,y-g,abs(z-x),100*(x/g-1)])
    write('floquet','id published_rate using_table_tangent diff_table using_repository_tangent diff_repository tolerance_effect table_difference_pct',out)
    print(max(r[6] for r in out))
    for l in out:
        if l[0]<5 or abs(l[3]) >= (5e-6 if l[0] in (44,48,51,52,54) else 5e-5) or abs(l[-1])>.1:print(l)
if __name__=='__main__':run()
