"""Numeric compressed SAV reader adapted from Phase 1; supports this archive layout only."""
import pathlib, struct
import pandas as pd
import numpy as np
def read_sav(path):
 b=pathlib.Path(path).read_bytes()
 layout,ncol,comp,weight,nrow,bias=struct.unpack_from('<5id',b,64)
 assert b[:4]==b'$FL2' and layout==2 and comp==1 and weight==0
 p=176; variables=[]; long={}; labels={}; last=[]
 while True:
  t,=struct.unpack_from('<i',b,p);p+=4
  if t==2:
   ty,lab,mis,pr,wr,n=struct.unpack_from('<5i8s',b,p);p+=28
   assert ty==0 and mis==0
   l=''
   if lab:
    ln,=struct.unpack_from('<i',b,p);p+=4;l=b[p:p+ln].decode();p+=(ln+3)//4*4
   variables.append((n.decode().strip(),l,pr,wr))
  elif t==3:
   n,=struct.unpack_from('<i',b,p);p+=4;last=[]
   for _ in range(n):
    val,=struct.unpack_from('<d',b,p);ln=b[p+8];last.append((val,b[p+9:p+9+ln].decode()));p+=8+((1+ln+7)//8)*8
  elif t==4:
   n,=struct.unpack_from('<i',b,p);p+=4
   for i in struct.unpack_from('<'+'i'*n,b,p):labels[variables[i-1][0]]=dict(last)
   p+=4*n
  elif t==6:
   n,=struct.unpack_from('<i',b,p);p+=4+80*n
  elif t==7:
   sub,size,n=struct.unpack_from('<3i',b,p);p+=12
   if sub==13:long=dict(x.split('=') for x in b[p:p+size*n].decode().split('\t'))
   p+=size*n
  elif t==999:p+=4;break
  else:raise ValueError(t)
 values=[]
 while len(values)<nrow*ncol:
  codes=b[p:p+8];p+=8
  for c in codes:
   if c==0:continue
   if c==252:break
   if c==253:
    v,=struct.unpack_from('<d',b,p);p+=8
   elif c==255:v=np.nan
   elif c==254:raise ValueError('unexpected string')
   else:v=c-bias
   values.append(v if v>-1e300 else np.nan)
 assert len(values)==nrow*ncol
 D=pd.DataFrame(np.array(values).reshape(nrow,ncol),columns=[long.get(v[0],v[0]) for v in variables])
 return D
