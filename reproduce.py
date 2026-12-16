# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == '250e1c4827a720eae2fafe2fa7d3bf9098d946e44e5e18e96486c96d98c76eb2', 'input fingerprint')
data = json.loads(raw)
b1,bk=data['printed']
print('Slopes required by the printed positive limits',3*b1,bk)
check(3*b1>0 and bk>0,'both require a rising P(k)')
x,y=data['outputs']
check([x['model'],y['model']]==['Htext','Hflip'],'matched assumptions')
for row in [x,y]:
    check(math.isclose(float(row['C'])/float(row['Dunshift']),float(row['Runshift']),rel_tol=1e-10),'ratio')
for key,expected in [('C',18.32),('Dunshift',26.07),('Runshift',-6.14)]:
    change=100*(float(x[key])/float(y[key])-1)
    print(key,change,'percent')
    check(abs(change-expected)<0.01,key)
print('PASS: selected summary calculations')
