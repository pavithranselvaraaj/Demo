import pytest


def test_unrecognised_alias_stays_on_sign_in(login):
    login.submit("unknown")
    assert login.visible("error").text == "Use the demo alias tester."
    assert login.visible("alias").is_displayed()


@pytest.mark.parametrize("query", ["jamie chen", "  CHEN  ", "C-103"])
def test_search_by_name_or_id(profiles, query):
    assert profiles.search(query) == "Matches: 1"
    assert profiles.select("C-103") == ("Jamie Chen", "C-103")


def test_select_second_person_with_same_surname(profiles):
    assert profiles.search("Rivera") == "Matches: 2"
    assert profiles.result_ids() == ["C-101", "C-102"]
    assert profiles.select("C-102") == ("Sam Rivera", "C-102")


def test_new_search_removes_stale_profile(profiles):
    profiles.search("Rivera")
    profiles.select("C-101")
    assert profiles.search("NoSuchClient") == "No clients found"
    assert profiles.result_ids() == []
    assert not profiles.profile_visible()


def test_refuse_unlisted_client(profiles):
    profiles.search("Rivera")
    with pytest.raises(ValueError, match="found 0"):
        profiles.select("C-103")
    assert not profiles.profile_visible()
