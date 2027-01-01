"""Test phase syndrome decoding and the noiseless parity boundary."""
import numpy as np
from itertools import product
from scipy.special import ndtr
for n in range(3,10):
    E=np.array(list(product((0,1),repeat=n)))
    count=E.sum(1)
    checks=(E[:,1:]^E[:,0:1])
    ids=checks@(1<<np.arange(n-1))
    pairs=np.argsort(ids).reshape(-1,2)
    assert np.all(E[pairs[:,0]]+E[pairs[:,1]]==1)
    assert np.all((count[pairs[:,0]]^count[pairs[:,1]])%2==(n%2))
    # Gaussian maximum likelihood, two residual errors per syndrome.
    code=ndtr(np.abs(np.diff(count[pairs],axis=1))/2).mean()
    # Fractional list bound from numerical integration of the best half of labels.
    y=np.linspace(-9,n+9,1301)
    w=np.exp(-.5*(y[:,None]-count)**2)/np.sqrt(2*np.pi)
    bound=np.sort(w,axis=1)[:,len(E)//2:].sum()/len(E)*(y[1]-y[0])
    assert .5<code<=bound+1e-5 and bound<1
    if n==4: assert code<.9
print('Repetition syndromes, parity and Gaussian list bounds passed.')
