from packages.cli.main import main
from packages.common.config import load_settings
from packages.common.models import AnalyticsSnapshot, ContentPage, SiteDeployment, TestCampaign as CampaignModel


def test_config_loads_defaults():
    settings = load_settings()
    assert settings.chroma_url == "http://localhost:8000"
    assert settings.duckdb_path.startswith("data/")


def test_models_compute_rates():
    campaign = CampaignModel(opportunity_id="opp_1", impressions=100, clicks=5, conversions=1)
    assert campaign.ctr == 0.05
    assert campaign.conversion_rate == 0.2
    assert ContentPage(site_id="site_1", slug="a", title="A", target_keyword="k", search_intent="info").id.startswith("page_")
    assert AnalyticsSnapshot(site_id="site_1", page_slug="a", visitors=1, pageviews=1, bounce_rate=0.1, conversions=0).id.startswith("analytics_")
    assert SiteDeployment(site_id="site_1", environment="staging").id.startswith("deploy_")


def test_cli_config_command(capsys):
    assert main(["config"]) == 0
    assert "chroma_url" in capsys.readouterr().out
