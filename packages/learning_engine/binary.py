"""The reference algorithm owns every assessed decision. Intervals are inclusive."""
from dataclasses import dataclass
from typing import Literal

Choice = Literal["left", "right", "found"]

@dataclass(frozen=True)
class Step:
    index: int
    lo: int
    hi: int
    mid: int
    expected: Choice
    def public(self):
        return {"index": self.index, "lo": self.lo, "hi": self.hi, "mid": self.mid}

def validate(values, target):
    if not isinstance(values,(list,tuple)) or not 1 <= len(values) <= 31:
        raise ValueError("Use 1 to 31 values.")
    if any(type(v) is not int or abs(v)>999 for v in [*values,target]):
        raise ValueError("Use integers from -999 to 999.")
    if any(a>b for a,b in zip(values,values[1:])):
        raise ValueError("Sort the values in ascending order.")
    
def trace(values,target):
    validate(values,target)
    lo,hi=0,len(values)-1
    events=[]
    while lo<=hi:
        mid=(lo+hi)//2
        choice="left" if target<values[mid] else "right" if target>values[mid] else "found"
        events.append(Step(len(events),lo,hi,mid,choice))
        if choice=="found":break
        if choice=="left":hi=mid-1
        else:lo=mid+1
    return events

def contrast(values,target,index,chosen):
    """Keep the same array, previous decisions and current interval."""
    original=trace(values,target)
    if not 0<=index<len(original) or chosen not in ("left","right","found"):
        raise ValueError("Invalid decision")
    s=original[index]
    if chosen==s.expected:return None
    candidates={"found":s.mid,"left":s.mid-1,"right":s.mid+1}
    slot=candidates[chosen]
    if not s.lo<=slot<=s.hi:return None
    other=values[slot]
    path=trace(values,other)
    if len(path)<=index or path[:index]!=original[:index]:return None
    if path[index].public()!=s.public() or path[index].expected!=chosen:return None
    return {"target":other,"choice":chosen,"step":path[index].public()}
