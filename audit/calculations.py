from texts import write
from math import pi,cos,cosh,tanh,sqrt,exp,log,sin,gamma
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq,minimize_scalar
from scipy.linalg import eigh_tridiagonal
from scipy.special import zeta
def integral(f):return quad(f,0,1,epsabs=1e-13,epsrel=1e-13)[0]
def energy(x,g):
    return g/x**2-integral(lambda z:cos(pi*z/2)**2/cosh(z*x)**2)
def pt(g,factor):
    # x = ell/l_p. Stationarity with or without the factor z from differentiating tanh.
    def eq(x):return x**3*integral(lambda z:(z if factor else 1)*cos(pi*z/2)**2*tanh(z*x)/cosh(z*x)**2)-g
    return brentq(eq,0.01,80,xtol=1.e-13)
def exact_n(n,dx):
    # V=x^n/n, hbar=m=a_n=1, Dirichlet conditions on [-10,10], ground state.
    x=np.arange(-10+dx,10,dx)
    D=1/dx**2+x**n/n
    return eigh_tridiagonal(D,np.full(len(x)-1,-.5/dx**2),select='i',select_range=(0,0),eigvals_only=True)[0]
def jsp():
    out=[]
    for n,pub in zip([2,4,6,8,10],[13,12,10,7.5,6]):
        rn=2*integral(lambda z:cos(pi*z/2)**2*z**n)
        x=(pi**2/(4*rn))**(1/(n+2))
        E=x**n*rn*(.5+1/n)
        q,r=exact_n(n,.002),exact_n(n,.001)
        assert abs(r-q)<2e-6
        out.append([n,pub,x,E,q,r,100*(E-r)/r])
    write('jsp_table1','n published_pct x E34 E0_step_002 E0_step_001 difference_pct',out)
    out=[]
    for g,pub in zip([.01,.1,1,5,10],[1.33,4.8,20,43,50]):
        exact=-.5*(sqrt(1+2*g/pi**2)-sqrt(2*g)/pi)**2
        a,b=pt(g,False),pt(g,True)
        Ea,Eb=energy(a,g),energy(b,g)
        opt=minimize_scalar(energy,args=(g,),bounds=(.05,70),method='bounded',options={'xatol':1.e-10})
        assert abs(Eb-opt.fun)<1e-11 and abs(opt.x-b)<1.e-5
        out.append([g,pub,exact,a,Ea,100*(Ea-exact)/exact,b,Eb,100*(Eb-exact)/exact,opt.x])
    write('jsp_table2','gamma published_pct E0 x37 E37 difference37_pct x_with_z E_with_z difference_with_z_pct x_min_direct',out)
def luzon():
    # omega, f, Nm, Nb, U, delta, H, L, h0, nu in SI units
    tab=np.array([[1.40e-4,5e-5,1.57e-2,3.65e-4,.1,100,3000,1e5,1500,1e-4],
                  [1.40e-4,5e-5,1.57e-2,1.28e-3,1,100,1500,1e4,800,1e-4],
                  [.386,.138,2.21,.0515,.00276,.02,.6,1,.3,1e-6],
                  [.386,.138,2.21,.18,.0276,.02,.3,.1,.16,1e-6]])
    pub=[2760,2760,141,141,.0276,2e-4,2e-4,1e-5,5e3,1e2]
    out=[]
    for name,p,x in zip('omega f Nm Nb U0 delta H L h0 nu'.split(),pub,tab[2]/tab[0]):
        out.append([1,'LabL/Luzon', name,p,x,p/x])
    t2=[[.5,.033,.015,43,1e8,.02,.00714,.025],
        [.53,.066,.08,12.3,1e8,2,.714,.27],
        [.50,.027,.3,42.,2760,.02,.00715,.012],
        [.53,.055,1.6,1.82,2760,2,.715,.35]]
    for label,par,actual in zip(['Luzon','Batan','LabL','LabB'],tab,t2):
        omega,f,nm,count,u,delta,h,l,h0,nu=par
        for name,p,x in zip('h* delta* h0/L N* Re* Ro* A* Lo*'.split(),actual,[h0/h,delta/h,h0/l,nm/count,u*l/nu,u/f/l,u/omega/l,u/nm/h0]):
            out.append([2,label,name,p,x,p/x])
    write('luzon','table row quantity published recalculated published_over_calculated',out)
def waves():
    out=[]
    for j,(A,nu,r,q,s,t) in enumerate([(1,1.05,230,.011,None,None),(1.5,1.20,300,.017,.285,.555),(2,1.15,420,.022,.252,.588)],1):
        om=18*2*pi/60
        out.append(['016',j,r,A*.001*.84*2*om*.076/(nu*1e-6),q,A*.001*.84/.076,t,.84-s if s else None])
    write('waves','id experiment Re calc_Re Ro calc_Ro sigma2 calc_sigma2',out)
    out=[]
    for j,(a,b,c) in enumerate([(.32,.53,1.00),(.31,.54,1.00),(.29,.62,1.07),(.23,.64,1.02)]):
        out.append(['006',j+4,a,b,c,(a+b)/.85])
    write('frequencies','id row sigma1 sigma2 ratio calculated_ratio',out)
def spin():
    out=[]
    for alpha in (1.5,2.5):
        for A,J in ((160,5),(160,15),(60,5)):
            for F in (1,.5,2):
                G=F**2/4
                a=2*J*gamma(1-alpha)*sin(pi*alpha/2)
                D=2*A*F**2-4*G*J*zeta(alpha,1)
                U=-F*a
                B=G*a
                k=(2*D*.01/(U+2*B*.01))**(1/(alpha-1))
                out.append([alpha,A,J,F,k])
    write('spin','alpha A J F kc_for_psi0_01',out)
if __name__=='__main__':jsp();luzon();waves();spin()
