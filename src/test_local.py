import sys
from pathlib import Path
from config import parse_indicators, check_indicators

content = Path(sys.argv[1]).read_text(encoding="utf-8")

indicators = parse_indicators(content)

if not check_indicators(indicators):
    sys.exit(1)