"""Reproduce values stated in Bourin-Zhang arXiv:2610.30538 to confirm the definitions used."""
import numpy as np
def psd_pow(H, t):
    w, V = np.linalg.eigh((H + H.conj().T) / 2); w = np.clip(w, 0, None)
    return (V * w**t) @ V.conj().T
def psym(X, p):
    return psd_pow((psd_pow(X.T.conj() @ X, p/2) + psd_pow(X @ X.T.conj(), p/2)) / 2, 1/p)
A = np.array([[1,-1,-1],[1,-1,-1],[1,-1,-1]], float); B = np.array([[-1,-1,1],[1,1,-1],[-1,-1,1]], float)
print("Prop 7.8: |A|sym+|B|sym =\n", np.round(psym(A,1)+psym(B,1), 12))
print("Prop 7.8: || |A+B|sym ||_inf =", np.linalg.eigvalsh(psym(A+B,1)).max(), " 2*sqrt(2) =", 2*np.sqrt(2))
rng = np.random.default_rng(0); X = rng.normal(size=(4,4)) + 1j*rng.normal(size=(4,4))
print("(6.4): || |X|qsym ||_2 =", np.linalg.norm(psym(X,2)), " ||X||_2 =", np.linalg.norm(X))
print("Tr|X|sym = Tr|X| :", np.trace(psym(X,1)).real, np.linalg.svd(X, compute_uv=False).sum())
