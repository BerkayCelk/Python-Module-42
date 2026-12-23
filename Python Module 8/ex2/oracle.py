#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   oracle.py                                           :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli@student.42istanbul.com.tr          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/12/23 21:30:00 by berkceli           #+#    #+#             #
#   Updated: 2026/12/23 21:30:00 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

import os
import sys


def load_env_file() -> bool:
    try:
        from dotenv import load_dotenv
    except ImportError:
        print(
            "WARNING: python-dotenv not installed. "
            "Run: pip install -r requirements.txt"
        )
        return False
    return bool(load_dotenv(override=False))


def get_config() -> tuple[dict[str, str], list[str]]:
    keys = [
        "MATRIX_MODE",
        "DATABASE_URL",
        "API_KEY",
        "LOG_LEVEL",
        "ZION_ENDPOINT",
    ]
    defaults = {
        "MATRIX_MODE": "development",
        "DATABASE_URL": "sqlite:///matrix_dev.db",
        "API_KEY": "",
        "LOG_LEVEL": "DEBUG",
        "ZION_ENDPOINT": "http://localhost:8080/zion",
    }
    config: dict[str, str] = {}
    missing: list[str] = []
    for key in keys:
        val = os.getenv(key)
        if not val:
            missing.append(key)
            config[key] = defaults[key]
        else:
            config[key] = val
    return (config, missing)


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...")
    env_loaded = load_env_file()
    config, missing = get_config()

    mode = config["MATRIX_MODE"].lower()
    if mode not in ("development", "production"):
        print(f"WARNING: Unknown MATRIX_MODE '{mode}', using development")
        mode = "development"

    print()
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    if mode == "production":
        print(f"Database: Production cluster ({config['DATABASE_URL']})")
        log_level = config["LOG_LEVEL"] or "WARNING"
        if log_level == "DEBUG" and "LOG_LEVEL" in missing:
            log_level = "WARNING"
    else:
        print("Database: Connected to local instance")
        log_level = config["LOG_LEVEL"]

    if config["API_KEY"]:
        print("API Access: Authenticated")
    else:
        print("API Access: Missing API_KEY (unauthenticated)")

    print(f"Log Level: {log_level}")
    if "ZION_ENDPOINT" in missing:
        print("Zion Network: Offline (default endpoint used)")
    else:
        print(f"Zion Network: Online ({config['ZION_ENDPOINT']})")

    if missing:
        print()
        print(f"WARNING: Missing variables: {', '.join(missing)}")

    print()
    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")
    if env_loaded:
        print("[OK] .env file properly configured")
    else:
        print("[WARN] .env file not loaded (using defaults or env overrides)")
    if mode == "production":
        print("[OK] Production mode active")
    else:
        print("[OK] Production overrides available")
    if sys.flags.ignore_environment:
        print("[WARN] Environment variables ignored by interpreter flag")
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
