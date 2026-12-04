"""Paid judge evaluation of replayed agent traces."""
import os
import pytest
from deepeval import assert_test
from deepeval.metrics import FaithfulnessMetric, AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase
from test_contract import QUESTION, CONTEXT, agent_fixture, assert_contract

@pytest.mark.parametrize("variant", ["baseline", "paraphrase", "unsupported"])
def test_semantics(variant):
    trace = agent_fixture(variant)
    assert_contract(trace)
    case = LLMTestCase(input=QUESTION, actual_output=trace.text,
                       retrieval_context=[CONTEXT])
    model = os.environ.get("EVAL_MODEL", "gpt-4o-mini")
    assert_test(case, [
        FaithfulnessMetric(threshold=1.0, model=model),
        AnswerRelevancyMetric(threshold=0.8, model=model),
    ])
