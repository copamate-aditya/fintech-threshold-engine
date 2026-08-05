from analyzer import check_breaches

def test_check_breaches():
    df = check_breaches()
    assert not df.empty
    # Ensure AUD_USD is mapped correctly
    assert df.loc[df['Pair'] == 'AUD_USD', 'Threshold'].iloc[0] == 0.64