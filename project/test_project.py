import pytest

from project import (
    calc_el,
    calc_premium,
    simulate_claims,
    calc_avg_claim,
    load_policies,
    save_policy,
    generate_report
)

def test_calc_el():
    assert calc_el(0.10, 5000) == 500
    assert calc_el(0.50, 1000) == 500
    assert calc_el(0, 5000) == 0

    with pytest.raises(ValueError):
        calc_el(-0.1, 5000)

    with pytest.raises(ValueError):
        calc_el(1.1, 5000)

    with pytest.raises(ValueError):
        calc_el(0.1, -5000)

def test_calc_premium():
    assert calc_premium(500, 0.30) == 650
    assert calc_premium(1000, 0.20) == 1200
    assert calc_premium(500, 0) == 500

    with pytest.raises(ValueError):
        calc_premium(-500, 0.30)

    with pytest.raises(ValueError):
        calc_premium(500, -0.30)


def test_simulate_claims():
    claims = simulate_claims(0, 5000, 100)
    assert claims == [0] * 100

    claims = simulate_claims(1, 5000, 100)
    assert claims == [5000] * 100

    with pytest.raises(ValueError):
        simulate_claims(0.1, 5000, 0)

    with pytest.raises(ValueError):
        simulate_claims(0.1, 5000, -10)

def test_calc_avg_claim():
    assert calc_avg_claim([0, 5000, 0, 5000]) == 2500
    assert calc_avg_claim([100, 200, 300]) == 200
    assert calc_avg_claim([]) == 0

def test_save_policy(tmp_path):
    filename = tmp_path / "test_insurance.csv"

    policy = {
        "policy_name": "Test Auto",
        "probability": 0.10,
        "claim_amount": 5000,
        "loading": 0.30
    }

    save_policy(policy, filename)

    policies = load_policies(filename)

    assert len(policies) == 1
    assert policies[0]["policy_name"] == "Test Auto"
    assert policies[0]["probability"] == 0.10
    assert policies[0]["claim_amount"] == 5000
    assert policies[0]["loading"] == 0.30


def test_load_policies(tmp_path):
    filename = tmp_path / "test_insurance.csv"

    filename.write_text(
        "policy_name,probability,claim_amount,loading\n"
        "Basic Auto,0.10,5000,0.30\n"
        "Home Insurance,0.05,20000,0.25\n"
    )

    policies = load_policies(filename)

    assert len(policies) == 2
    assert policies[0]["policy_name"] == "Basic Auto"
    assert policies[1]["policy_name"] == "Home Insurance"



def test_generate_report_no_claims():
    policy = {
        "policy_name": "Test Auto",
        "probability": 0,
        "claim_amount": 5000,
        "loading": 0.30
    }

    report = generate_report(policy, 100)

    assert report["expected_loss"] == 0
    assert report["premium"] == 0
    assert report["actual_total_claims"] == 0
    assert report["claim_count"] == 0
    assert report["claim_frequency"] == 0
    assert report["deviation_percentage"] == 0


def test_generate_report_all_claims():
    policy = {
        "policy_name": "Test Auto",
        "probability": 1,
        "claim_amount": 5000,
        "loading": 0.30
    }

    report = generate_report(policy, 100)

    assert report["expected_loss"] == 5000
    assert report["premium"] == 6500
    assert report["expected_total_claims"] == 500000
    assert report["actual_total_claims"] == 500000
    assert report["claim_count"] == 100
    assert report["claim_frequency"] == 1
    assert report["difference"] == 0
    assert report["deviation_percentage"] == 0



def test_generate_report_no_claims():
    policy = {
        "policy_name": "Test Auto",
        "probability": 0,
        "claim_amount": 5000,
        "loading": 0.30
    }

    report = generate_report(policy, 100)

    assert report["expected_loss"] == 0
    assert report["premium"] == 0
    assert report["actual_total_claims"] == 0
    assert report["claim_count"] == 0
    assert report["claim_frequency"] == 0
    assert report["deviation_percentage"] == 0


def test_generate_report_all_claims():
    policy = {
        "policy_name": "Test Auto",
        "probability": 1,
        "claim_amount": 5000,
        "loading": 0.30
    }

    report = generate_report(policy, 100)

    assert report["expected_loss"] == 5000
    assert report["premium"] == 6500
    assert report["expected_total_claims"] == 500000
    assert report["actual_total_claims"] == 500000
    assert report["claim_count"] == 100
    assert report["claim_frequency"] == 1
    assert report["difference"] == 0
    assert report["deviation_percentage"] == 0


def test_generate_report_invalid_number():
    policy = {
        "policy_name": "Test Auto",
        "probability": 0.10,
        "claim_amount": 5000,
        "loading": 0.30
    }

    with pytest.raises(ValueError):
        generate_report(policy, 0)

    with pytest.raises(ValueError):
        generate_report(policy, -100)
