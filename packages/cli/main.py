"""Command line interface for SEO Arbitrage Platform v3."""
from __future__ import annotations

import argparse
import json
from typing import Sequence

from packages.common.config import load_settings


def _settings_payload() -> dict[str, str | int]:
    settings = load_settings()
    return {
        "environment": settings.environment,
        "llm_provider": settings.llm_provider,
        "llm_model": settings.llm_model,
        "chroma_url": settings.chroma_url,
        "duckdb_path": settings.duckdb_path,
        "plausible_base_url": settings.plausible_base_url,
        "deploy_provider": settings.deploy_provider,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="seo-platform", description="Autonomous SEO arbitrage platform CLI")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("config", help="Print resolved runtime configuration")

    scout = sub.add_parser("scout", help="Dataset scouting commands")
    scout_sub = scout.add_subparsers(dest="scout_command")
    scout_sub.add_parser("run", help="Discover datasets from live portals")
    eval_parser = scout_sub.add_parser("evaluate", help="Evaluate a dataset opportunity")
    eval_parser.add_argument("dataset_id")
    discover = scout_sub.add_parser("discover-url", help="Discover datasets linked from a URL")
    discover.add_argument("url")

    validate = sub.add_parser("validate-opportunity", help="Run micro-validation for a cluster")
    validate.add_argument("cluster_id")

    content = sub.add_parser("content", help="Content generation commands")
    content_sub = content.add_subparsers(dest="content_command")
    generate = content_sub.add_parser("generate", help="Generate content for a blueprint")
    generate.add_argument("blueprint_id")

    optimize = sub.add_parser("optimize", help="Optimization feedback-loop commands")
    optimize_sub = optimize.add_subparsers(dest="optimize_command")
    optimize_sub.add_parser("run")
    review = optimize_sub.add_parser("review")
    review.add_argument("site_id")

    deploy = sub.add_parser("deploy", help="Deployment commands")
    deploy_sub = deploy.add_subparsers(dest="deploy_command")
    for name in ("staging", "production"):
        p = deploy_sub.add_parser(name)
        p.add_argument("site_slug")

    marketplace = sub.add_parser("marketplace", help="Self-service marketplace commands")
    marketplace_sub = marketplace.add_subparsers(dest="marketplace_command")
    create = marketplace_sub.add_parser("create")
    create.add_argument("idea")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "config":
        print(json.dumps(_settings_payload(), indent=2, sort_keys=True))
        return 0
    if args.command is None:
        parser.print_help()
        return 0
    print(json.dumps({"status": "stub", "phase": 0, "command": vars(args)}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
