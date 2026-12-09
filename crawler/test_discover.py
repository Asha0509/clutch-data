from discover import card_links


def test_card_links_keeps_same_host_card_pages_only():
    html = '''<a href="/credit-cards/new-card">x</a><a href="/credit-cards/new-card#top">x</a>
    <a href="https://evil.example/credit-cards/x">x</a><a href="/credit-cards/apply-now">x</a>
    <a href="/credit-cards/fees-and-charges">x</a><a href="/about">x</a>
    <a href="http://www.bank.in/credit-cards/old">x</a>'''
    assert card_links("https://www.bank.in/credit-cards", html) == ["https://www.bank.in/credit-cards/new-card"]
