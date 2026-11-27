"""Investeeyy: match a startup pitch to business domains and investors."""

from .data import Investor, load_investors
from .domains import DOMAINS
from .matcher import DomainPrediction, InvestorMatch, Matcher

__all__ = ["DOMAINS", "DomainPrediction", "Investor", "InvestorMatch", "Matcher", "load_investors"]


def build_default_matcher() -> Matcher:
    """The real model + the bundled fictional dataset (downloads ~90 MB once)."""
    from .embedder import FastEmbedEmbedder

    return Matcher(FastEmbedEmbedder(), load_investors())
