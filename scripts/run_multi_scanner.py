"""Thin runner: python scripts/run_multi_scanner.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from multi_asset_scanner import MultiAssetScanner  # noqa: E402

if __name__ == "__main__":
    MultiAssetScanner().scan_all()
