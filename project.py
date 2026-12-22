"""Individual measurement control chart."""
import statistics

def solve(data):
    baseline, observations = data
    if len(baseline) < 2:
        raise ValueError("Need at least two baseline readings")
    center = statistics.mean(baseline)
    sigma = statistics.stdev(baseline)
    low, high = center-3*sigma, center+3*sigma
    return {"lower":low,"upper":high,"out_of_control":[i for i,x in enumerate(observations) if x < low or x > high]}

if __name__ == "__main__":
    import json, sys
    from pathlib import Path
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("demo.json")
    print(json.dumps(solve(json.loads(path.read_text(encoding="utf-8"))), indent=2))
