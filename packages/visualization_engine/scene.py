"""Produce trusted scene data only. No subprocess, media or AI-generated code."""
from packages.learning_engine.binary import trace
def storyboard(values,target):
    return [dict(step_id=f"s{s.index}",highlight=s.mid,interval=[s.lo,s.hi],
                 caption=f"Compare {target} with {values[s.mid]}.",transition=s.expected)
            for s in trace(values,target)]
