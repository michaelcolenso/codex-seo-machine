"""Shared domain models for the autonomous SEO arbitrage pipeline."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4


def new_id(prefix: str) -> str:
    return f"{prefix}_{uuid4().hex[:12]}"


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class CampaignStatus(str, Enum):
    drafted = "drafted"
    running = "running"
    completed = "completed"
    failed = "failed"


class DeploymentStatus(str, Enum):
    pending = "pending"
    building = "building"
    deployed = "deployed"
    failed = "failed"


@dataclass
class TestCampaign:
    opportunity_id: str
    daily_budget_usd: float = 10.0
    id: str = field(default_factory=lambda: new_id("campaign"))
    status: CampaignStatus = CampaignStatus.drafted
    impressions: int = 0
    clicks: int = 0
    conversions: int = 0
    cost_usd: float = 0.0
    started_at: datetime | None = None
    completed_at: datetime | None = None

    @property
    def ctr(self) -> float:
        return 0.0 if self.impressions == 0 else self.clicks / self.impressions

    @property
    def conversion_rate(self) -> float:
        return 0.0 if self.clicks == 0 else self.conversions / self.clicks


@dataclass
class ContentPage:
    site_id: str
    slug: str
    title: str
    target_keyword: str
    search_intent: str
    body_markdown: str = ""
    metadata: dict[str, Any] = field(default_factory=dict)
    id: str = field(default_factory=lambda: new_id("page"))
    created_at: datetime = field(default_factory=utcnow)
    updated_at: datetime = field(default_factory=utcnow)


@dataclass
class AnalyticsSnapshot:
    site_id: str
    page_slug: str
    visitors: int
    pageviews: int
    bounce_rate: float
    conversions: int
    revenue_usd: float = 0.0
    id: str = field(default_factory=lambda: new_id("analytics"))
    captured_at: datetime = field(default_factory=utcnow)


@dataclass
class SiteDeployment:
    site_id: str
    environment: str
    provider: str = "local"
    id: str = field(default_factory=lambda: new_id("deploy"))
    status: DeploymentStatus = DeploymentStatus.pending
    url: str = ""
    artifact_uri: str = ""
    commit_sha: str = ""
    created_at: datetime = field(default_factory=utcnow)
    deployed_at: datetime | None = None
