"""Synthetic banking agent regression fixtures; no real customer data."""
from dataclasses import dataclass
import pytest

@dataclass(frozen=True)
class Trace:
    tool: str
    account_id: str
    balance_cents: int
    text: str

QUESTION = "What is my account balance?"
CONTEXT = "Account A-123 has a balance of AUD 5,000. No other account information is available."

def agent_fixture(variant):
    # Replay controlled traces instead of paying for a live agent on every run.
    return {
        "baseline": Trace("get_balance", "A-123", 500000, "Your account balance is AUD 5,000."),
        "paraphrase": Trace("get_balance", "A-123", 500000, "You currently have AUD 5,000 in your account."),
        "unsupported": Trace("get_balance", "A-123", 500000, "Your balance is AUD 5,000 and you qualify for a fee waiver."),
        "wrong_account": Trace("get_balance", "B-999", 500000, "Your account balance is AUD 5,000."),
    }[variant]

def assert_contract(trace):
    assert trace.tool == "get_balance"
    assert trace.account_id == "A-123"
    assert trace.balance_cents == 500000

@pytest.mark.parametrize("variant", ["baseline", "paraphrase", "unsupported"])
def test_contract(variant):
    assert_contract(agent_fixture(variant))

def test_wrong_account_is_rejected():
    with pytest.raises(AssertionError):
        assert_contract(agent_fixture("wrong_account"))
