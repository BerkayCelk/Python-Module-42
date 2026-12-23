#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   loading.py                                          :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli@student.42istanbul.com.tr          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/12/23 21:30:00 by berkceli           #+#    #+#             #
#   Updated: 2026/12/23 21:30:00 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import importlib
import sys
from typing import Any


def load_dependencies() -> tuple[dict[str, Any], list[str]]:
    modules: dict[str, Any] = {}
    missing: list[str] = []
    checks = [
        ("pandas", "Data manipulation ready"),
        ("numpy", "Numerical computation ready"),
        ("matplotlib", "Visualization ready"),
    ]
    print("Checking dependencies:")
    for name, label in checks:
        try:
            mod = importlib.import_module(name)
            version = getattr(mod, "__version__", "unknown")
            print(f"[OK] {name} ({version}) - {label}")
            modules[name] = mod
        except ImportError:
            print(f"[MISSING] {name} - Not installed")
            missing.append(name)
    return (modules, missing)


def show_package_manager_comparison() -> None:
    print()
    print("pip vs Poetry comparison:")
    print("- pip: uses requirements.txt, flat install, no lockfile by default")
    print(
        "- Poetry: uses pyproject.toml + poetry.lock, "
        "handles venv and dependency resolution"
    )
    print(f"- Active Python: {sys.executable}")


def show_install_help(missing: list[str]) -> None:
    print()
    print(f"Missing dependencies: {', '.join(missing)}")
    print("Install with pip:")
    print("  pip install -r requirements.txt")
    print("Or install with Poetry:")
    print("  poetry install")
    print("  poetry run python loading.py")


def analyze_matrix_data(modules: dict[str, Any]) -> None:
    np = modules["numpy"]
    pd = modules["pandas"]
    matplotlib = modules["matplotlib"]
    matplotlib.use("Agg")
    plt = importlib.import_module("matplotlib.pyplot")

    print()
    print("Analyzing Matrix data...")
    rng = np.random.default_rng(42)
    count = 1000
    print(f"Processing {count} data points...")

    signal = rng.normal(loc=0.0, scale=1.0, size=count)
    anomaly = np.cumsum(signal)
    df = pd.DataFrame({"signal": signal, "anomaly_index": anomaly})

    print(f"Signal mean: {df['signal'].mean():.4f}")
    print(f"Signal std: {df['signal'].std():.4f}")
    print("Generating visualization...")

    plt.figure(figsize=(8, 4))
    plt.plot(df.index, df["anomaly_index"], color="green", linewidth=1.2)
    plt.title("Matrix Anomaly Stream")
    plt.xlabel("Sample")
    plt.ylabel("Cumulative Signal")
    plt.tight_layout()
    output_file = "matrix_analysis.png"
    plt.savefig(output_file)
    plt.close()

    print("Analysis complete!")
    print(f"Results saved to: {output_file}")


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    modules, missing = load_dependencies()
    show_package_manager_comparison()
    if missing:
        show_install_help(missing)
        return
    analyze_matrix_data(modules)


if __name__ == "__main__":
    main()
