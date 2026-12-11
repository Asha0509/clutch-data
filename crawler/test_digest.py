from digest import interesting


def test_interesting_keeps_money_percent_and_dates_only():
    old = "Welcome\nAnnual fee Rs. 499\nReward rate 5%\nContact us"
    new = "Welcome!\nAnnual fee Rs. 999\nReward rate 5%\nEffective from 1 January 2027\nContact us"
    assert interesting(old, new) == [
        "- Annual fee Rs. 499",
        "+ Annual fee Rs. 999",
        "+ Effective from 1 January 2027",
    ]


def test_a_new_page_lists_its_lines():
    assert interesting("", "Cashback 1.5% on all spends\nThanks") == ["+ Cashback 1.5% on all spends"]
