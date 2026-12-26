import argparse
import json
from engine.runner import HOME, STAGES, run

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="RevenueFlow | offline reference implementation")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--resume", action="store_true", help="Reuse successful stages after interruption")
    modes.add_argument("--rebuild", action="store_true", help="Recalculate every stage")
    modes.add_argument("--status", action="store_true", help="Summarise the last published snapshot")
    modes.add_argument("--interrupt-before", choices=STAGES, help="Simulate a failure on a fresh pass")
    args = parser.parse_args()
    if args.status:
        path = HOME / "snapshot.json"
        if not path.exists():
            parser.exit(1, "No published results. Run python main.py first.\n")
        snapshot = json.loads(path.read_text())
        print("Last published revision", snapshot["revision"][:12])
        print({k: len(v) for k,v in snapshot.items() if isinstance(v,list)})
    else:
        run(resume=args.resume, rebuild=args.rebuild or bool(args.interrupt_before),
            stop_before=args.interrupt_before)
