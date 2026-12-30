from texts import *
from calculations import *
from scipy.sparse import diags
from scipy.linalg import eig_banded
def oscillator(n,m):
    x=diags(np.tile(np.sqrt(np.arange(1,m+1)/2),(2,1)),[-1,1],shape=(m+1,m+1),format='csr')
    mat=diags(np.arange(0,m+1)+.5)-x@x/2+(x**n)/n
    band=np.zeros((n+1,m-n))
    for j in range(n+1):
        band[j,:m-n-j]=mat.diagonal(-j)[:m-n-j]
    return eig_banded(band,lower=True,select='i',select_range=(0,0),eigvals_only=True)[0]
if __name__=='__main__':
    out=[]
    for row in csv.DictReader(open('results/jsp_table1.tsv'),delimiter='\t'):
        n=int(row['n'])
        # Independent check in a truncated harmonic oscillator basis without a spatial grid
        a,b=oscillator(n,128),oscillator(n,192)
        assert abs(b-float(row['E0_step_001']))<1e-5
        out.append([n,a,b,100*(float(row['E34'])/b-1)])
    write('jsp_basis','n E_128 E_192 difference_pct',out)
    print(out)
