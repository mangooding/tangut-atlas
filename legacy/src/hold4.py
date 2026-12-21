"""先封存 510 字，再在同一声母大类里整行置换音系标签。每次保留全批的最大同件同音字数。"""
from parts4 import *
def benchmark():
  bag=defaultdict(set)
  for x in sorted(rest):
    if sig3(x):
      for t in set(leaves(x)):bag[t,sig3(x)].add(x)
  gr=defaultdict(list)
  for x in sorted(F):
    if sig3(x):gr[tong(x).split('·')[0]].append(x)
  def fun(x,y):
    return max((len(bag.get((k,sig3(y)),()))for k in set(leaves(x))),default=0)
  # 完整置换标签，含两版小类和三套拟音
  mat=[[[fun(x,y) for y in a]for x in a] for a in gr.values()]
  obs=[row[i] for rows in mat for i,row in enumerate(rows)]
  assert max(obs)==8 and len(bag['𘦮',sig3('𘊚')])==8
  r=Random(2026510);peak=[];multi=[]
  for it in range(1999):
    vals=[]
    for rows in mat:
      ids=list(range(len(rows)));r.shuffle(ids)
      vals.extend(row[j]for row,j in zip(rows,ids))
    peak.append(max(vals));multi.append(sum(z>=2 for z in vals))
  print(len(obs),Counter(obs),Counter(peak),sum(z>=8 for z in peak),sum(multi)/len(multi))
  return [len(obs),max(obs),sum(z>=8 for z in peak),sum(z>=2 for z in obs),round(sum(multi)/len(multi),1),sorted(peak)[99],sorted(peak)[1899]]
if __name__=='__main__':benchmark()
