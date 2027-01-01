"""One dry run to inspect scene data. A durable queue and video rendering are future work."""
import json
from packages.visualization_engine.scene import storyboard
if __name__=="__main__":
    print(json.dumps({"dry_run":True,"scenes":storyboard([2,5,8,12,16,23,38],23)},indent=2))
