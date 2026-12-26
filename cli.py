import argparse
import json
from pathlib import Path
from tool import check

def main():
    parser=argparse.ArgumentParser(description="Offline demo; explicit local JSON only")
    parser.add_argument("input",type=Path)
    args=parser.parse_args()
    try:
        with args.input.open("r",encoding="utf-8-sig") as f:
            d=json.load(f)
        if not isinstance(d,dict):
            raise ValueError("Input must be a JSON object")
        result=check(d["events"])
        print(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False))
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as exc:
        parser.exit(2,"Invalid input or unavailable file: "+str(exc)+"\n")
if __name__=="__main__":
    main()
