def fifo(pages,frames):
    mem=[];faults=0
    for p in pages:
        if p not in mem:
            faults+=1
            if len(mem)>=frames: mem.pop(0)
            mem.append(p)
    return faults
def lru(pages,frames):
    mem=[];faults=0
    for i,p in enumerate(pages):
        if p in mem: mem.remove(p);mem.append(p)
        else:
            faults+=1
            if len(mem)>=frames: mem.pop(0)
            mem.append(p)
    return faults
def optimal(pages,frames):
    mem=[];faults=0
    for i,p in enumerate(pages):
        if p not in mem:
            faults+=1
            if len(mem)>=frames:
                future={m:len(pages) for m in mem}
                for m in mem:
                    for j in range(i+1,len(pages)):
                        if pages[j]==m: future[m]=j;break
                victim=max(mem,key=lambda m:future[m]);mem.remove(victim)
            mem.append(p)
    return faults
def demo():
    pages=[7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1]
    for frames in[3,4]:
        print(f"Frames={frames}: FIFO={fifo(pages,frames)}, LRU={lru(pages,frames)}, OPT={optimal(pages,frames)}")
if __name__=="__main__": demo()
