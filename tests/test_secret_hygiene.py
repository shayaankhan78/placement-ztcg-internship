# gitleaks:allow - synthetic decoy token for secret scanner verification only
DECOY_BEARER = "Bearer DECOY_TEST_TOKEN_0000000000"


def test_decoy_token_format():
    assert DECOY_BEARER.startswith("Bearer DECOY_TEST_TOKEN_")
