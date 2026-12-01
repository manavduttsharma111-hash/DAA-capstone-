import random,time
from pathlib import Path
import matplotlib.pyplot as plt
from sorting import load_parcels,merge_sort
from graph import load_graph,dijkstra

def simple_merge_sort(a):
    if len(a)<=1:return a
    m=len(a)//2;l=simple_merge_sort(a[:m]);r=simple_merge_sort(a[m:])
    out=[];i=j=0
    while i<len(l) and j<len(r):
        if l[i]<=r[j]:out.append(l[i]);i+=1
        else:out.append(r[j]);j+=1
    return out+l[i:]+r[j:]

def avg_ms(fn,data,repeats=5):
    samples=[]
    for _ in range(repeats):
        t=time.perf_counter();fn(data);samples.append((time.perf_counter()-t)*1000)
    return sum(samples)/len(samples)

def run():
    parcels=load_parcels(); graph=load_graph()
    t=time.perf_counter(); ordered=merge_sort(parcels)
    print("Merge Sort:",(time.perf_counter()-t)*1000,"ms")
    print("Sorted IDs:",[p["parcel_id"] for p in ordered])
    t=time.perf_counter(); distances,_=dijkstra(graph,"Warehouse")
    print("Dijkstra:",(time.perf_counter()-t)*1000,"ms",distances)
    sizes=[100,500,1000,2000,5000]; ms=[]; builtin=[]
    for n in sizes:
        data=[random.randint(1,100000) for _ in range(n)]
        ms.append(avg_ms(simple_merge_sort,data)); builtin.append(avg_ms(sorted,data))
    fig,ax=plt.subplots(figsize=(8,5)); ax.plot(sizes,ms,marker="o",label="Merge Sort")
    ax.plot(sizes,builtin,marker="s",label="Python sorted()")
    ax.set(title="Sorting Algorithm Performance",xlabel="Dataset size",ylabel="Average time (ms)")
    ax.grid(alpha=.25); ax.legend(); fig.tight_layout()
    out=Path(__file__).resolve().parent/"screenshots"/"performance_comparison.png"
    out.parent.mkdir(exist_ok=True); fig.savefig(out,dpi=160); plt.close(fig)
    print("Performance graph saved:",out)

if __name__=="__main__": run()
