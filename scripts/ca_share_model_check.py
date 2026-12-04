"""Modeller's independent geometry model of the count-area-once shares on the check decks (no engine).

Reproduces WSL A preflight §6 (task 2026-12-03-c) and adds the one-sided variant. Static rigid press to the nearest
cross pair at g = -0.01 µm, stretch 1.3, h = 2^(1/6) s, r < s activates; staged = by min partner count (p_E).
"""

import numpy as np


def run(n,fx,fy,s=1.0,lam=1.3,dp=0.01,onesided=False,order='sim'):
    L=np.array([(i,j) for i in range(n) for j in range(n)],float)*s*lam
    U=(np.array([(i,j) for i in range(n) for j in range(n)],float)+[fx,fy])*s*lam
    lat=np.linalg.norm(L[:,None,:]-U[None,:,:],axis=2)
    lmin=lat.min(); d=np.sqrt((s-dp)**2-lmin**2)
    r=np.sqrt(d**2+lat**2); P=np.argwhere(r<s)
    h=2**(1/6)*s
    def W(q):
        q=q/h; return np.where(q<1,1-1.5*q**2+0.75*q**3,np.where(q<2,0.25*(2-q)**3,0))
    phi=W(r)
    cntL=np.bincount(P[:,0],minlength=n*n); cntU=np.bincount(P[:,1],minlength=n*n)
    # stages: by min partner count (p_E ordering), descending
    stage=np.minimum(cntL[P[:,0]],cntU[P[:,1]]) if order=='staged' else np.zeros(len(P))
    BL=np.ones(n*n); BU=np.ones(n*n); alpha=np.zeros(len(P)); act=np.zeros(len(P),bool)
    for st in sorted(set(stage),reverse=True):
        new=(stage==st)
        cur=new|act
        PhL=np.bincount(P[cur,0],phi[P[cur,0],P[cur,1]],n*n); PhU=np.bincount(P[cur,1],phi[P[cur,0],P[cur,1]],n*n)
        idx=np.where(new)[0]; i,j=P[idx,0],P[idx,1]; ph=phi[i,j]
        if onesided:
            q=ph/PhL[i]; Q=np.bincount(i,q,n*n); a=q*np.minimum(1,BL[i]/Q[i])
        else:
            q=0.5*(ph/PhL[i]+ph/PhU[j]); QL=np.bincount(i,q,n*n); QU=np.bincount(j,q,n*n)
            a=q*np.minimum(1,np.minimum(BL[i]/QL[i],BU[j]/QU[j]))
        alpha[idx]=a; act|=new
        BL-=np.bincount(i,a,n*n); BU-=np.bincount(j,a,n*n)
    return len(P),(cntL>0).sum(),(cntU>0).sum(),alpha.sum()/n**2
regs={'A':(0,0),'O':(.5,.5),'R1':(.881,.045),'R2':(.175,.271),'R3':(.086,.896),'R1m':(-.119,.045),'R3m':(.086,-.104)}
for nm,(fx,fy) in regs.items():
    for n,s in ((6,1),(12,.5),(24,.25)):
        out=[run(n,fx,fy,s,order=o,onesided=os_) for os_ in (False,True) for o in ('sim','staged')]
        print(nm,s,out[0][:3],' sym sim/staged %.4f %.4f | one-sided sim/staged %.4f %.4f'%tuple(x[3] for x in out))
